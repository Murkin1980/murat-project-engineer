"""Offline contract checks. Scenario oracles model manual decisions, never execute adapters."""
import json
import re
import unittest
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/style-dna"
EX = SKILL / "examples"


def read(path):
    return path.read_text(encoding="utf-8")


def unique(items):
    if len(dict(items)) != len(items):
        raise ValueError("duplicate key")
    return dict(items)


def invalid(value):
    raise ValueError(value)


def parse(text):
    return json.loads(text, object_pairs_hook=unique, parse_constant=invalid)


SPEC = read(SKILL / "references/PROFILE_SPEC.md")
SCHEMA = parse(SPEC.split("```json")[1].split("```")[0])
CASES = parse(read(EX / "invalid/N1-N8.json"))
ENTRY = read(SKILL / "SKILL.md")
TYPES = {dict: "object", list: "array", str: "string", int: "number",
         float: "number", bool: "boolean", type(None): "null"}


def shape(value, rule):
    """Check only keywords used in CP1. Date-time format is annotation only."""
    if "$ref" in rule:
        rule = SCHEMA["$defs"][rule["$ref"].split("/")[-1]]
    kind = rule.get("type")
    if kind and TYPES[type(value)] not in (kind if isinstance(kind, list) else [kind]):
        invalid(kind)
    if "enum" in rule and value not in rule["enum"]:
        invalid(rule["enum"])
    if "const" in rule and value != rule["const"]:
        invalid("version")
    if isinstance(value, dict):
        if set(rule.get("required", [])) - value.keys():
            invalid("missing fields")
        for key, child in value.items():
            sub = rule.get("properties", {}).get(key, rule.get("additionalProperties", {}))
            if sub is False:
                invalid(key)
            shape(child, sub)
        for condition in rule.get("allOf", []):
            if value["status"] in condition["if"]["properties"]["status"]["enum"]:
                shape(value, condition["then"])
    elif isinstance(value, list):
        if len(value) < rule.get("minItems", 0):
            invalid("short list")
        for child in value:
            shape(child, rule.get("items", {}))
    elif isinstance(value, str):
        if len(value) < rule.get("minLength", 0) or not re.fullmatch(rule.get("pattern", ".*"), value, re.S):
            invalid("string")
    elif type(value) in (int, float):
        if not rule.get("minimum", value) <= value <= rule.get("maximum", value):
            invalid("range")


# Finite fixture vocabulary. Match complete keys to avoid blocking lineHeight,
# borderWidth and other style metadata. Human review covers context and prose.
FACT_KEY = re.compile(
    r"(?:product|item|cabinet|unit|sale|retail|total|business)?"
    r"(?:prices?|costs?|dimensions?|width|height|depth|length|materials?|"
    r"behaviou?rs?|canon|sku|stockkeepingunit|productcode|productid|itemcode|"
    r"quantity|qty|цена|стоимость|ширина|высота|глубина|материал|артикул)"
    r"(?:mm|cm|мм|см|kzt|usd|eur|тенге|id|code|name)?"
)


def reject_fact_fields(value):
    """Offline oracle only. Never assumes arbitrary input is safe."""
    if isinstance(value, dict):
        for key, child in value.items():
            normalized = unicodedata.normalize("NFKC", key).casefold()
            if FACT_KEY.fullmatch("".join(c for c in normalized if c.isalnum())):
                invalid("protected fact")
            reject_fact_fields(child)
    elif isinstance(value, list):
        for child in value:
            reject_fact_fields(child)


def validate(profile):
    json.dumps(profile, allow_nan=False)
    shape(profile, SCHEMA)
    reject_fact_fields(profile)
    sources = {e["source_id"] for e in profile["provenance"]}
    if len(sources) != len(profile["provenance"]):
        invalid("duplicate source")
    pending = {c["path"] for c in profile["conflicts"] if c["resolution"] is None}
    for field, trait in profile["traits"].items():
        refs = {e["source_id"] for e in trait["evidence"]}
        if not refs <= sources:
            invalid("unlinked evidence")
        if trait["status"] in ("observed", "inferred"):
            if not refs or trait["value"] is None or trait["confidence"] is None:
                invalid("unsupported claim")
        if (trait["status"] == "conflicting") != ("traits." + field in pending):
            invalid("conflict ledger")


def permit(profile, use):
    validate(profile)
    rights = profile["rights"]
    if profile["status"] == "disabled" or use not in rights["permitted_uses"]:
        invalid("permission")
    if use == "analyze" and rights["state"] != "cleared" and profile["status"] != "restricted":
        invalid("restricted analysis only")
    if use != "analyze" and (rights["state"] != "cleared" or not rights.get("basis")
                             or profile["status"] != "validated" or
                             any(c["resolution"] is None for c in profile["conflicts"])):
        invalid("reuse blocked")


class StyleDNA(unittest.TestCase):
    def setUp(self):
        self.web = parse(read(EX / "web-profile.json"))

    def test_profiles(self):
        self.assertEqual(SCHEMA, parse(read(ROOT / "docs/experiments/style-dna/PROFILE_SPEC.md")
                                       .split("```json")[1].split("```")[0]))
        for name in ("web", "motion"):
            profile = parse(read(EX / (name + "-profile.json")))
            validate(profile)
            profile["domains"]["future"] = {"unrecognized": [None, 1]}
            validate(profile)
            self.assertEqual(parse(json.dumps(profile)), profile)
        self.assertIn("inferred", {t["status"] for t in profile["traits"].values()})
        self.assertEqual(profile["domains"]["animation"]["action_ids"], ["a1", "a2", "a3"])

    def test_invalid_traits(self):
        for field, patch in [("tempo_dynamics", {"value": 1}), ("tempo_dynamics", {"confidence": 0}),
                             ("palette", {"confidence": True}), ("palette", {"confidence": 2}),
                             ("palette", {"evidence": []}), ("palette", {"evidence": [
                                 {"source_id": "missing", "locator": "x"}]})]:
            p = parse(json.dumps(self.web))
            p["traits"][field].update(patch)
            with self.assertRaises(ValueError):
                validate(p)
        self.web["future"] = 1
        with self.assertRaises(ValueError):
            validate(self.web)
        self.assertIn("future", self.web)

    def test_N1(self):
        p = self.web
        p["status"] = "validated"
        p["rights"]["permitted_uses"].append("publish")
        permit(p, "reuse_private")
        p["rights"]["state"] = CASES["N1"]["state"]
        p["status"] = "restricted"
        permit(p, "analyze")
        for use in CASES["N1"]["requests"]:
            with self.assertRaisesRegex(ValueError, "reuse blocked"):
                permit(p, use)

    def test_restricted_analysis(self):
        p = self.web
        p["rights"]["permitted_uses"].extend(["publish", "commercial"])
        for state in ("restricted", "unknown"):
            p["rights"]["state"] = state
            for status in ("draft", "validated", "disabled", "restricted"):
                p["status"] = status
                if status == "restricted":
                    permit(p, "analyze")
                else:
                    with self.assertRaises(ValueError):
                        permit(p, "analyze")
                for use in ("reuse_private", "publish", "commercial"):
                    with self.assertRaises(ValueError):
                        permit(p, use)
        p["rights"]["permitted_uses"] = []
        with self.assertRaises(ValueError):
            permit(p, "analyze")

    def test_provenance_and_exact_version(self):
        self.assertEqual(SCHEMA["properties"]["schema_version"]["const"], "0.1-proposal")
        source = self.web["provenance"][0]
        for locator in (source["locator"], "alternate location"):
            with self.assertRaisesRegex(ValueError, "duplicate source"):
                validate(dict(self.web, provenance=[source, dict(source, locator=locator)]))
        for version in ("0.1", "0.2-proposal", "0.1-proposal.1"):
            with self.assertRaisesRegex(ValueError, "version"):
                validate(dict(self.web, schema_version=version))

    def test_nested_fact_aliases(self):
        for key in ("cost", "width", "material", "sku", "ＳＫＵ", "unitPrice",
                    "HEIGHT_mm", "cabinet-depth-cm", "productCode", "behaviour",
                    "stock keeping unit", "артикул", "цена_тенге", "ширина мм"):
            with self.subTest(key=key):
                patch = [{"nested": [{key: "override"}]}]
                for section in ({"domains": {"web": {"patch": patch}}},
                                {"quality": {"patch": patch}},
                                {"conflicts": [dict(path="traits.palette", candidates=patch + ["x"],
                                                    resolution=None)]}):
                    with self.assertRaisesRegex(ValueError, "protected fact"):
                        validate(dict(self.web, **section))
                candidate = parse(json.dumps(self.web))
                candidate["traits"]["palette"]["value"] = patch
                with self.assertRaisesRegex(ValueError, "protected fact"):
                    validate(candidate)
        validate(dict(self.web, domains={"web": {"lineHeight": 1.4, "borderWidth": 1}}))

    def test_N2(self):
        case = CASES["N2"]
        self.assertIn("Log DESIGN.md overrides", ENTRY)
        self.web["conflicts"].append(dict(path=case["path"], authority="DESIGN.md",
                                          candidates=[case["profile"], case["DESIGN.md"]],
                                          resolution=case["DESIGN.md"]))
        validate(self.web)
        self.assertNotEqual(self.web["conflicts"][0]["resolution"], case["profile"])

    def test_N3(self):
        for text in (CASES["N3"]["raw"], '{"x":1,"x":2}', '[NaN]'):
            with self.assertRaises(ValueError):
                parse(text)
        self.web["schema_version"] = CASES["N3"]["version"]
        with self.assertRaisesRegex(ValueError, "version"):
            validate(self.web)

    def test_N4_N7(self):
        routes = re.findall(r"references/domains/(\w+)\.md", ENTRY)
        self.assertEqual(set(routes), set("web image cinema animation spatial diagram writing presentation".split()))
        self.assertNotIn(CASES["N4"]["media"], routes)
        self.assertIn("UNAVAILABLE", ENTRY)
        records = {r: read(SKILL / f"references/domains/{r}.md").splitlines()[0] for r in routes}
        for route, title in records.items():
            self.assertEqual(title, f"# {route} · disabled")
        for claim in CASES["N7"]["states"]:
            self.assertFalse(claim == "available" and records[CASES["N7"]["id"]].endswith("· available"))

    def test_N5_static_boundary(self):
        self.assertGreater(CASES["N5"]["cost"], 0)
        self.assertRegex(ENTRY, r"Paid/external dependency →\s+REQUIRES_CHECKPOINT")
        for path in SKILL.rglob("*"):
            if path.is_file():
                self.assertIn(path.suffix, {".md", ".json"})
                self.assertNotRegex(read(path), r"(?i)<script|!\[.*?\]\(https?://|\b(curl|wget)\s")

    def test_N6(self):
        case = CASES["N6"]
        before = json.dumps(case["facts"])
        for key, value in case["attempts"].items():
            self.assertNotEqual(case["facts"][key], value)
            with self.assertRaises(ValueError):
                validate(dict(self.web, traits={key: self.web["traits"]["palette"]}))
            candidate = parse(json.dumps(self.web))
            candidate["traits"]["palette"]["value"]["roles"][key] = value
            with self.assertRaisesRegex(ValueError, "protected fact"):
                validate(candidate)
            with self.assertRaisesRegex(ValueError, "protected fact"):
                validate(dict(self.web, domains={"web": {"patch": [{key: value}]}}))
        self.assertEqual(before, json.dumps(case["facts"]))
        self.assertIn("Reject any fact or behavior delta", ENTRY)

    def test_N8(self):
        p = self.web
        p["status"] = "validated"
        p["traits"]["typography"] = dict(status="conflicting", value=None, confidence=None, evidence=[])
        with self.assertRaises(ValueError):
            validate(p)
        p["conflicts"].append(CASES["N8"])
        validate(p)
        with self.assertRaisesRegex(ValueError, "reuse blocked"):
            permit(p, "reuse_private")
        self.assertIn("Ask which owns that path", ENTRY)

    def test_entry_and_links(self):
        self.assertRegex(ENTRY, r"^---\nname: style-dna\ndescription: [^\n]{1,1024}\n---\n")
        for op in "EXTRACT APPLY COMBINE VERIFY CROSS_MEDIA SAVE".split():
            self.assertIn("**" + op + "**", ENTRY)
        for output in ("routes", "unknowns", "exclusions", "quality evidence", "next authorized action"):
            self.assertIn(output, ENTRY.split("## Report")[1])
        for doc in SKILL.rglob("*.md"):
            for link in re.findall(r"\]\((?!https://)([^)]+)\)", read(doc)):
                self.assertTrue((doc.parent / link).is_file(), link)
