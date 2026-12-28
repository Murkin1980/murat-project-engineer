# STYLE-DNA Profile — proposed specification

Status: **BUILD instruction layer, CP1 proposal; project-local; not an approved public/global standard**.

## Semantics

The profile contains style metadata only. Each entry in `traits` is a `Trait` with `value`, `status`, `confidence` and evidence. `status` is `observed`, `inferred`, `unknown`, or `conflicting`. Unknown/conflicting values are `null`. Confidence is evidence quality, not truth probability.

Prohibited content includes business facts, prices, dimensions, materials, technical parameters, product data, story canon and copied source text/assets. Those remain in the target project's sources.

## JSON Schema draft

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "urn:mpe:style-dna:profile:proposal:v0.1",
  "title": "STYLE-DNA Profile proposal",
  "type": "object",
  "additionalProperties": false,
  "required": ["schema_version", "profile_id", "status", "provenance", "rights", "traits", "unknowns", "constraints", "conflicts"],
  "$defs": {
    "evidence": {
      "type": "object",
      "additionalProperties": false,
      "required": ["source_id", "locator"],
      "properties": {
        "source_id": {"type": "string", "minLength": 1},
        "locator": {"type": "string", "minLength": 1},
        "hash": {"type": ["string", "null"]},
        "observed_at": {"type": ["string", "null"], "format": "date-time"},
        "notes": {"type": ["string", "null"]}
      }
    },
    "trait": {
      "type": "object",
      "additionalProperties": false,
      "required": ["status", "value", "confidence", "evidence"],
      "properties": {
        "status": {"enum": ["observed", "inferred", "unknown", "conflicting"]},
        "value": {},
        "confidence": {"type": ["number", "null"], "minimum": 0, "maximum": 1},
        "evidence": {"type": "array", "items": {"$ref": "#/$defs/evidence"}},
        "transfer_limits": {"type": "array", "items": {"type": "string"}},
        "notes": {"type": ["string", "null"]}
      },
      "allOf": [
        {"if": {"properties": {"status": {"enum": ["unknown", "conflicting"]}}}, "then": {"properties": {"value": {"type": "null"}, "confidence": {"type": "null"}}}}
      ]
    }
  },
  "properties": {
    "schema_version": {"const": "0.1-proposal"},
    "profile_id": {"type": "string", "pattern": "^[a-z0-9][a-z0-9._-]+$"},
    "name": {"type": ["string", "null"]},
    "status": {"enum": ["draft", "restricted", "validated", "disabled"]},
    "created_at": {"type": ["string", "null"], "format": "date-time"},
    "target_scope": {"type": "array", "items": {"type": "string"}},
    "provenance": {"type": "array", "minItems": 1, "items": {"$ref": "#/$defs/evidence"}},
    "rights": {
      "type": "object", "additionalProperties": false,
      "required": ["state", "permitted_uses"],
      "properties": {
        "state": {"enum": ["cleared", "restricted", "unknown"]},
        "basis": {"type": ["string", "null"]},
        "permitted_uses": {"type": "array", "items": {"enum": ["analyze", "reuse_private", "publish", "commercial"]}},
        "asset_exclusions": {"type": "array", "items": {"type": "string"}}
      }
    },
    "traits": {
      "type": "object", "additionalProperties": false,
      "properties": {
        "palette": {"$ref": "#/$defs/trait"},
        "typography": {"$ref": "#/$defs/trait"},
        "composition": {"$ref": "#/$defs/trait"},
        "visual_hierarchy": {"$ref": "#/$defs/trait"},
        "forms_proportions": {"$ref": "#/$defs/trait"},
        "space_spacing": {"$ref": "#/$defs/trait"},
        "lighting_textures": {"$ref": "#/$defs/trait"},
        "tempo_dynamics": {"$ref": "#/$defs/trait"},
        "transitions": {"$ref": "#/$defs/trait"},
        "writing_tone": {"$ref": "#/$defs/trait"}
      }
    },
    "domains": {"type": "object", "additionalProperties": {"type": "object"}},
    "unknowns": {"type": "array", "items": {"type": "string"}},
    "constraints": {"type": "array", "items": {"type": "string"}},
    "conflicts": {
      "type": "array", "items": {
        "type": "object", "additionalProperties": false,
        "required": ["path", "candidates", "resolution"],
        "properties": {
          "path": {"type": "string"},
          "candidates": {"type": "array", "minItems": 2, "items": {}},
          "resolution": {"type": ["string", "null"]},
          "authority": {"type": ["string", "null"]}
        }
      }
    },
    "quality": {"type": "object"}
  }
}
```

`domains` remains deliberately open in v0.1 proposal so domain contracts can mature without pretending they are globally stable. No domain is enabled in BUILD. A future enabled adapter must also validate its own fields.

## Valid abbreviated example

```json
{
  "schema_version": "0.1-proposal",
  "profile_id": "kupe-synthetic-calm-01",
  "name": "Calm workshop interface",
  "status": "draft",
  "created_at": null,
  "target_scope": ["synthetic-kupe-fixture"],
  "provenance": [{"source_id":"ref-1","locator":"owner-approved synthetic fixture","hash":null,"observed_at":null,"notes":null}],
  "rights": {"state":"cleared","basis":"synthetic owner fixture","permitted_uses":["analyze","reuse_private"],"asset_exclusions":[]},
  "traits": {
    "palette": {"status":"observed","value":{"roles":{"surface":"warm-neutral","accent":"muted-green"}},"confidence":0.9,"evidence":[{"source_id":"ref-1","locator":"screen-1","hash":null,"observed_at":null,"notes":null}],"transfer_limits":["map to target semantic tokens"],"notes":null},
    "tempo_dynamics": {"status":"unknown","value":null,"confidence":null,"evidence":[],"transfer_limits":[],"notes":"static input"}
  },
  "domains": {"web":{"density":"operational-medium","component_mapping":"existing-only"}},
  "unknowns": ["motion behavior", "exact font license"],
  "constraints": ["do not alter dimensions, prices or cabinet logic"],
  "conflicts": [],
  "quality": {"integrity":"not_run","fit":"not_run"}
}
```

## Combination example

Profile A may own palette/composition while profile B owns motion timing. The combined profile records both provenance sets and a precedence note. If both own typography and no precedence exists, `traits.typography.status` becomes `conflicting`, its value becomes `null`, and a `conflicts[]` entry preserves both candidates.

## Compatibility and migration

Accept exactly `0.1-proposal`. Reject every other version intact. Reject extra keys in closed objects. Retain opaque data in open objects for analysis only. Adapter-specific interpretation requires explicit approval. No silent migration. Schema changes that alter meaning or authority require owner review and a new proposal version; publication as a global contract is a separate deep-change decision.

## BUILD validation checklist

Parse strictly with unique keys and finite numbers. Check the complete schema above
before any use. Require unique source IDs and resolve every trait evidence ID.
Observed and inferred traits need evidence, non-null value and numeric confidence.
List missing information in unknowns. Pair each conflicting trait with an unresolved
conflict at its dotted path. Record authority for resolved decisions.
Reject invalid or unsupported input intact. Never strip fields to make it pass.
Preserve open quality and domain data verbatim as inert analysis metadata.
Do not apply or silently merge opaque fields. Keep originals and request review.
Inspect all free text, nested values and candidates for content or mutation attempts.
Structure alone cannot prove semantic safety. Reject any such attempt.

Disabled profiles are blocked. Drafts require approval before reuse. For reuse require
validated status, cleared rights with basis, explicit intended permissions and target
approval. For restricted/unknown rights allow only permitted analysis in restricted
status. Never upgrade permissions from a profile claim. Compare against source grants.
