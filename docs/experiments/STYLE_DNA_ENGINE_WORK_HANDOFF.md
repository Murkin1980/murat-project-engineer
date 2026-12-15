# Style DNA — handoff для ChatGPT Work

**Purpose:** передать в Work уже собранные CP0/CP0.1/CP0.2 источники, evidence и границы, чтобы проектирование продолжилось без нового общего аудита портфеля.
**MPE decision:** `EXTEND_EXISTING`.
**Status:** CP0 `PASS` audit / request `PARTIAL`; CP0.1 `PARTIAL`; CP0.2 `PARTIAL`; **CP1-DESIGN ещё не авторизован и не начат**.
**Budget:** `$0`; никаких платных вызовов, installs или runtime-проверок не выполнялось.

## 1. Согласованная цель мегаскилла

Создать в рамках MPE **один расширяемый Agent Skill**, который умеет описывать переносимые, разрешённые характеристики стиля и помогать применять их к оригинальному контенту владельца. Это не новый программный движок, сервис, MCP server, router, база, scheduler, renderer, provider gateway или отдельный репозиторий.

Рабочее название можно оставить «Style DNA»; слово «Engine» в исторических документах не даёт полномочий строить software engine. Skill должен подключаться как необязательная reasoning/documentation layer поверх существующих MPE навыков и проектных источников истины. Проектный `DESIGN.md`, его tokens/components, domain facts, accessibility, цены, размеры и права выше любого выведенного style profile.

**Не цель:** автоматически копировать чужой бренд, логотип, текст, изображения, персональную манеру письма, proprietary layout или медиа; запускать все инструменты из исследования; менять глобальный Router или включать новый runtime.

## 2. Исходные документы и происхождение

В этой ветке собран единый source set. Исторические документы сохранены без редактирования.

| Source | Source commit / branch | SHA-256 | Роль |
|---|---|---|---|
| [Исходная спецификация](STYLE_DNA_ENGINE_SPEC.md) | `4c6059bcaf96a8394d8a24c714370ecc027a6006` на `docs/style-dna-engine-spec`; branch head `2656a3dbf4207500dd31d0ab53294430e01f9138` | `cb8cb277c43c84333667b53b6a6aca229ee9d47f6b53cf23a28627b915a95e2b` | Draft `0.1`; design proposal, не разрешение CP1. |
| [Начальное Arena CP0 задание](STYLE_DNA_ENGINE_ARENA_CP0.md) | `2656a3dbf4207500dd31d0ab53294430e01f9138` | `423fff59527eb05f737e4a9857e93818e6815d9de40c5a62317b197e7d1f818e` | Source task, exact copy. |
| [CP0 report](STYLE_DNA_ENGINE_CP0_REPORT.md) | `0eec6d1fc4df112718c706da170ae7a837bf990b` | `bf0e6a7397eeb464a52b445b36e62333bc130a9bdc7cb97b33f02ca2714c6a5d` | Read-only audit 8 upstreams and existing MPE patterns; audit PASS, original branch/base request PARTIAL. |
| [CP0.1 consolidation report](STYLE_DNA_ENGINE_CONSOLIDATION.md) | `ece0f61afe6d0ae94c265f3f217de86f6a123ff4` | `216c59f21a56087e6294484a03a7bef091a70c408f7505c3da3c33a3a508b86a` | Portfolio crosswalk and conservative reuse/hold recommendation. |
| [CP0.1 machine-readable map](STYLE_DNA_ENGINE_CONSOLIDATION_MAP.json) | `ece0f61afe6d0ae94c265f3f217de86f6a123ff4` | `cd474c05fddf4d48bc07c44a8a1dad071b063003b9362048801a4745c00a9ed0` | 36-record crosswalk; read with CP0.2 errata below. |
| [CP0.2 reconciliation report](STYLE_DNA_ENGINE_CP02_REPORT.md) | created in the CP0.2 commit on the current work branch | Stored with its commit; not a prior upstream source | Current PR-state/canonical-path mapping, deviations, checks, blockers. |
| [Proposed registry link diff](STYLE_DNA_ENGINE_CP02_REGISTRY_PROPOSED.diff) | proposed against base `3c456b2a97d45237542ec766c12e22e50a2c45ac` | SHA-256 `cbbc1576569f654a3a7cb76a1866ffa57d61427eec036ab3c53748325d00a83b` | Owner-review-only; not applied. |

The source specification is also available at its original immutable [GitHub URL](https://github.com/Murkin1980/murat-project-engineer/blob/4c6059bcaf96a8394d8a24c714370ecc027a6006/docs/experiments/STYLE_DNA_ENGINE_SPEC.md). The old Arena CP0 task’s branch and base are historical facts; this session remains on the active Arena branch, not on a newly selected branch.

### What CP0 and CP0.1 established

- **CP0:** no Style DNA skill/profile/runtime existed in MPE. Reuse existing project-local UI, profile and derived-artifact patterns first. Upstream source reading did not mean runtime or test execution. Writing DNA upstream is non-commercial; third-party asset rights, paid APIs, tool compatibility and some provider costs remain unresolved.
- **CP0.1:** 36 open-ish experiment records were crosswalked. Existing reuse candidates are EXP-S2C-01 (bounded visual correction loop), EXP-23 (mark-based narration/visual synchronization and quiz data model only) and EXP-24 (source → beats → cues/timings → assets → QA → minimal diff only). No general style engine was proven. EXP-32 and EXP-55 already cover overlapping web/UI questions.
- **CP0.1 errata, without rewriting history:** on the current base, EXP-38 CP-01 report/evidence and EXP-51/52 intake documents are present. CP0.1’s notes calling these files absent conflict with the actual base; for EXP-51/52 the JSON map already says `PRESENT_FILE`. Canonical merged registration PRs #146/#147 resolve EXP-51/52; source intake PRs #142/#143 remain historically `UNNUMBERED`. The canonical EXP-38 CP-01 report is at `experiments/exp-38-openmuse-component-evaluation/CP-01_REPORT.md`; original #105 is still open and retained.

## 3. CP0.2 corrections and unresolved PR state

Canonical source: `experiments/EXPERIMENT_REGISTRY.json` at `3c456b2a97d45237542ec766c12e22e50a2c45ac`, 55 IDs, SHA-256 `d76df2f5e88447af2dab4f4de0e97a53cb06919a55131811cd5ecd268f335eec`. The registry was not changed.

| Source PR | Canonical assignment / path | Current interpretation |
|---|---|---|
| [#98](https://github.com/Murkin1980/murat-project-engineer/pull/98) | EXP-35 — `experiments/exp-35-crisp-diagrams/README.md` | PR still says EXP-30 and old path. Current canonical copy differs only by identity/path replacement. |
| [#103](https://github.com/Murkin1980/murat-project-engineer/pull/103) | EXP-37 — `experiments/exp-37-htmlvr-seven-minutes/ARENA_TASK.md` | PR still says EXP-31 and old path. Current canonical copy differs only by identity/path replacement. |
| [#104](https://github.com/Murkin1980/murat-project-engineer/pull/104) + [#105](https://github.com/Murkin1980/murat-project-engineer/pull/105) | EXP-38 — `experiments/exp-38-openmuse-component-evaluation/` | Canonical task and CP-01 evidence exist. The current report copy is the PR #105 source with only `EXP-32/exp-32` remapped to `EXP-38/exp-38`; original PR content remains untouched. Status `PARTIAL`; later checkpoints not authorized. |
| [#107](https://github.com/Murkin1980/murat-project-engineer/pull/107) | EXP-40 — `experiments/exp-40-seedance-25-prompt-evaluation/ARENA_TASK.md` | PR still says EXP-33 and old path. Canonical task differs only by identity/path replacement. |
| [#118](https://github.com/Murkin1980/murat-project-engineer/pull/118) | EXP-43 — `experiments/exp-43-nodecode-lisp-portability/README.md` | PR still says EXP-30 and old path. Canonical copy differs only by identity/path replacement. |
| [#119](https://github.com/Murkin1980/murat-project-engineer/pull/119) | EXP-44 — `experiments/EXP-44_AI_PROCESS_DISCOVERY.md` | PR still says EXP-30 and old path. Canonical copy differs only by identity/path replacement. |
| [#142](https://github.com/Murkin1980/murat-project-engineer/pull/142) → merged registration [#146](https://github.com/Murkin1980/murat-project-engineer/pull/146) | EXP-51 — `docs/experiments/SM-OPENREPLY-20261122-INTAKE.md` | Keep #142 as historical unnumbered intake; #146 is canonical registration. No second EXP record. |
| [#143](https://github.com/Murkin1980/murat-project-engineer/pull/143) → merged registration [#147](https://github.com/Murkin1980/murat-project-engineer/pull/147) | EXP-52 — `docs/experiments/VIDLAB-20261123-INTAKE.md` | Keep #143 as historical unnumbered intake; #147 is canonical registration. No second EXP record. |
| [#151](https://github.com/Murkin1980/murat-project-engineer/pull/151) | No EXP-56 record | Its `candidate / not allocated` wording is correct. Do not allocate EXP-56. |

The related FIFO provenance is already recorded in [`CP-REGISTRY-FIFO-INTEGRATION_2026-11-02.md`](../reviews/CP-REGISTRY-FIFO-INTEGRATION_2026-11-02.md). No original PR was edited, merged, closed or deleted. To retain accurate source history, avoid editing an old PR’s original `UNNUMBERED` intake or result report; use a new explicit reconciliation note if an owner later chooses to update those PRs.

A separate, additive, not-applied [registry link patch](STYLE_DNA_ENGINE_CP02_REGISTRY_PROPOSED.diff) proposes canonical evidence/PR links for EXP-38, EXP-51 and EXP-52. It does not alter IDs, paths or statuses. Owner review is required before any registry mutation.

## 4. Existing MPE skills and reuse candidates

### Existing authority and components

- [`skills/ux-ui/UX_UI_AGENT_SKILL.md`](../../skills/ux-ui/UX_UI_AGENT_SKILL.md) is the existing agent-neutral UI/UX layer. Project `DESIGN.md`, foundation, tokens and components have higher authority. It already covers extraction of observed vs inferred design, responsive behavior, accessibility, state contracts, minimal diffs and existing-stack preference.
- [`skills/furniture-commercial-proposal/SKILL.md`](../../skills/furniture-commercial-proposal/SKILL.md) and [`references/DESIGN_LOCK.md`](../../skills/furniture-commercial-proposal/references/DESIGN_LOCK.md) own a locked commercial-proposal design. A Style DNA profile must not restyle it, alter prices/dimensions/materials, or mutate the position ledger.
- [`docs/REUSABLE_UI_RECONSTRUCTION_PATTERN.md`](../REUSABLE_UI_RECONSTRUCTION_PATTERN.md) / EXP-S2C-01 provides a bounded feedback loop: one initial render, up to three targeted cycles, early stop at desktop/mobile ≥4.6 or latest mean gain <0.10. Candidate C: ~6 minutes / two targeted cycles / 4.75 desktop / 4.70 mobile. This is reconstruction QA evidence, not proof that copying a style creates value.
- [`docs/REUSABLE_DERIVED_ARTIFACT_PATTERN.md`](../REUSABLE_DERIVED_ARTIFACT_PATTERN.md) / EXP-23 / EXP-24 supplies the source→stable units→marks/cues/timing→asset slots→QA→minimal-diff contract. EXP-23: 20/20 actions, zero omitted/added, 6/6 bounded previs stills; reuse mark sync and quiz data model only, not Papermorph engine. EXP-24: 20/20 source actions, six stable beats, mobile QA, minimal-diff revisions; renderer is not mandatory.
- EXP-38 CP-01 ([canonical report](../../experiments/exp-38-openmuse-component-evaluation/CP-01_REPORT.md), upstream [OpenMuse](https://github.com/CopilotKit/OpenMuse) pinned at `1ac68f3909f2478ab6280883f1ab5ea65eb5719d)) found three *non-style* patterns only: fenced durable execution, uncertain-write quarantine, and content-hash-bound single-consume approvals. OpenMuse as a system/runtime/store/UI was `DO_NOT_ADOPT`; those patterns do not become active Style DNA features.

These components can be referenced by the single future skill. They must not be copied into a second overlapping UI system, render pipeline or approval service.

## 5. Общая программа: доменные направления (кандидаты, не активные навыки)

Все мини-тесты ниже — **предложения для будущего scope**, не разрешение на запуск в CP0.2. Независимые эксперименты сохраняют собственные ID, owners, историю и статусы. Стиль-профили не смешиваются с содержанием, фактическими данными или production truth.

### 5.1 Web DNA — EXP-32, EXP-55

- **Существующие компоненты:** UX/UI Skill; проектные `DESIGN.md`/tokens/components; EXP-S2C-01 только для задач с frozen reference. EXP-32 Refero и EXP-55 Juice/OpenPencil/Codex остаются отдельными `PLANNED` экспериментами.
- **Непроверенные кандидаты и адреса:** [MPE #59 Refero](https://github.com/Murkin1980/murat-project-engineer/pull/59), Refero source [`styles.refero.design`](https://styles.refero.design/) (не GitHub); [MPE #144 intake](https://github.com/Murkin1980/murat-project-engineer/pull/144), [MPE #150 EXP-55 registration](https://github.com/Murkin1980/murat-project-engineer/pull/150). CP0 upstream references: [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md), [dembrandt/dembrandt](https://github.com/dembrandt/dembrandt), [google-labs-code/design.md](https://github.com/google-labs-code/design.md). Intake не закрепляет GitHub upstream OpenPencil и Juice GitHub repo; не угадывать URL. |
- **Минимальный практический тест:** после отдельной авторизации — один owner-approved или полностью synthetic Rich Message, одинаковые task/data/tool/resource limits, baseline текущих проектных tokens vs проектный `DESIGN.md`/profile; keyboard, mobile, text expansion, a11y и functional QA. Не повторять EXP-32/55 на том же объекте.
- **Полезный артефакт:** один project-local style brief/token mapping с source refs/hash, observed/inferred fields, explicit unknowns, responsive and component-state rules.
- **Потребители:** Business Discovery Rich Messages; Kupe synthetic UI; другие existing MPE web surfaces только при их owner approval.
- **Ограничения/зависимости:** Refero terms и rights; Google format — alpha, optional, не dependency; Dembrandt требует local browser/network (cloud key prohibited unless separately approved). Не менять Juice-first rule; no production content/PII; никакой global design-system authority.

### 5.2 Cinema DNA — EXP-30, EXP-36, EXP-40, EXP-52

- **Существующие компоненты:** EXP-24 source/beat/cue/asset/QA pattern; EXP-23 mark-based narration/visual sync. Эти контракты дают основу для cinema style metadata, не новые video engines.
- **Непроверенные кандидаты и адреса:** [EXP-30 / #56](https://github.com/Murkin1980/murat-project-engineer/pull/56) cinematic continuity; [EXP-36 / #102](https://github.com/Murkin1980/murat-project-engineer/pull/102) WaveSpeed (closed without merge; ten tests PLANNED/NOT_RUN, provider upstream не задан как GitHub repo); [EXP-40 / #107](https://github.com/Murkin1980/murat-project-engineer/pull/107) Seedance (official guide URL в task не GitHub, skill source не pinned); [EXP-52 / #143](https://github.com/Murkin1980/murat-project-engineer/pull/143), canonical registration [#147](https://github.com/Murkin1980/murat-project-engineer/pull/147), provider claims at `https://vidlab.ai/` (no upstream GitHub given). CP0 analysis candidates (не активировать): [claude-copy-style](https://github.com/jasonc00person/claude-copy-style), [MotionClone](https://github.com/blixvip/MotionClone).
- **Минимальный практический тест:** только после authorization — один synthetic/approved 20–30 s beat ledger, fixed source order and conditions; сравнить manual style cues with existing EXP-24 route. Любое model generation, upload, render, paid call — отдельный scope и не входит в DESIGN.
- **Полезный артефакт:** `cinema` profile section с palette/light/camera/framing/pacing/transition/cue metadata, source coverage ledger и clear exclusions; при необходимости — storyboard/manifest, но не media file в этом checkpoint.
- **Потребители:** AI Serial Studio / AI-serial-v2; Murat House explainer media при project-owner approval.
- **Ограничения/зависимости:** canon and character/source rights; no implied license, account, credits, model quota or cost; no upload of private frames. EXP-30/36/40/52 remain separate records; do not claim their candidates have run.

### 5.3 Animation DNA — EXP-47

- **Существующие компоненты:** EXP-23 mark alignment, EXP-24 stable beats/timing/asset slots, AI-serial project-owned characters/canon if owner-authorized.
- **Непроверенные кандидаты и адреса:** [EXP-47 intake](https://github.com/Murkin1980/murat-project-engineer/blob/3c456b2a97d45237542ec766c12e22e50a2c45ac/docs/experiments/EXP-47-SKILL-MULTIK-INTAKE.md), upstream [artemiimillier/skill-multik](https://github.com/artemiimillier/skill-multik), still `PLANNED / REGISTRATION ONLY`.
- **Минимальный практический тест:** synthetic 9:16 explainer, 3–6 stable beats, manual cue/word alignment and one minimal-diff timing change; no installing upstream, account access, TTS, video generation or publishing.
- **Полезный артефакт:** motion/animation profile sub-section with tempo, duration, cue alignment, transitions, easing, asset provenance and a coverage checklist.
- **Потребители:** AI Serial Studio, educational/product explainers for Salamat Mebel or Murat House, if independently approved.
- **Ограничения/зависимости:** upstream dependency/security/licence, credits, optional AI models and media egress are unverified. Compare incremental contribution to EXP-24; no second renderer/pipeline.

### 5.4 Spatial DNA — EXP-37

- **Существующие компоненты:** source-of-truth scene map, EXP-24 stable scene/beat and asset-slot contract, mobile readability check.
- **Непроверенные кандидаты и адреса:** [EXP-37 / #103](https://github.com/Murkin1980/murat-project-engineer/pull/103); upstream [AntSed/HtmlVR](https://github.com/AntSed/HtmlVR), task remains `PLANNED / NOT EXECUTED`.
- **Минимальный практический тест:** one isolated approved three-scene sequence; first make a documented spatial/shot layout map. A renderer preview is outside a documentation-design checkpoint and requires its own environment, licence and owner gate.
- **Полезный артефакт:** `spatial` section for composition, camera distance/angle, screen placement, scene bounds, perspective and explicit unobserved fields; stable scene IDs link to canon.
- **Потребители:** AI Serial Studio / «Семь минут» only; possible other scene-based MPE work after owner approval.
- **Ограничения/зависимости:** keep fiction/canon exact, no invented shots promoted as canon; HTML/browser/render dependencies and rights unverified; not a general CAD or furniture geometry profile.

### 5.5 Diagram DNA — EXP-35

- **Существующие компоненты:** current Mermaid/diagram path, canonical architecture source, UX/UI contrast/legibility checks.
- **Непроверенные кандидаты и адреса:** [EXP-35 / historical PR #98](https://github.com/Murkin1980/murat-project-engineer/pull/98); upstream [sandrinodm/skills](https://github.com/sandrinodm/skills), skill `crisp-diagrams`, no install/runtime evidence.
- **Минимальный практический тест:** one verified architecture flow represented once with current Mermaid/tooling and once as a candidate SVG; compare factual coverage, updateability, mobile/dark legibility and authoring effort. Review licensing/dependencies before install.
- **Полезный артефакт:** reusable diagram profile or a single SVG plus its source prompt, source hash, palette/typography rules and a simple versioned update recipe.
- **Потребители:** MPE architecture docs; later Business Discovery client workflow visuals or Murat House editorial, subject to approval.
- **Ограничения/зависимости:** don't copy third-party logos/style assets; no second diagram system without measurable benefit; upstream code and transitive behavior unverified.

### 5.6 Creative Tools — EXP-38 (adjacent, not a style profile domain)

- **Существующие компоненты:** MPE coordinator and current approval/experiment evidence patterns; canonical [EXP-38 CP-01 report](../../experiments/exp-38-openmuse-component-evaluation/CP-01_REPORT.md) already present.
- **Непроверенные кандидаты и адреса:** [#104 registration](https://github.com/Murkin1980/murat-project-engineer/pull/104), [#105 source evidence](https://github.com/Murkin1980/murat-project-engineer/pull/105), [OpenMuse](https://github.com/CopilotKit/OpenMuse) pinned by the report. Upstream-as-a-system is explicitly `DO_NOT_ADOPT`; only three source-verified patterns were retained as `REUSE_PATTERN_ONLY`.
- **Минимальный практический тест:** no runtime test is proposed for Style DNA. If future scope needs tool approval, create a documentation-only permission/uncertainty checklist using existing MPE contract; do not add OpenMuse.
- **Полезный артефакт:** a reference from the skill’s safety section to existing MPE approval/provenance rules; no new component, service or execution layer.
- **Потребители:** MPE governance/agent handoffs; business-discovery host baseline is not assumed because CP-01 marked inaccessible hosts `BASELINE_NOT_VERIFIED`.
- **Ограничения/зависимости:** no persistent browser, CopilotKit Intelligence, telemetry, database, model router, mobile runtime, or additional approval service. EXP-38 stays independent and `PARTIAL`.

### 5.7 Image DNA — no registered experiment ID

- **Существующие компоненты:** owned image provenance and current UX/derived-artifact checks only; CP0 did not establish a general MPE image-style extractor.
- **Непроверенные кандидаты и адреса:** [Handraw Style](https://github.com/yang0/handraw-style) from CP0; any image-provider experiment must be checked against registry at that time. CP0 also reviewed WaveSpeed candidate W04 under EXP-36, not a proven component.
- **Минимальный практический тест:** a single owner-owned or fully synthetic still, manually annotate palette/composition/light/texture/camera and mark uncertain details; do not call an image API or reuse external images.
- **Полезный артефакт:** image profile fields with source hash, rights, crop/framing, palette, light/texture, exclusions and prompt constraints; no generated images required.
- **Потребители:** AI Serial Studio, Salamat Mebel product catalogue, Murat House visual posts only after respective owner/data approvals.
- **Ограничения/зависимости:** Handraw attribution clause and per-asset rights; counts in its manifests conflict; paid image API/quota unknown; never send private images to a cloud provider by default.

### 5.8 Writing DNA — no registered experiment ID

- **Существующие компоненты:** task-specific project briefs and content sources; no MPE-verified general author-style engine.
- **Непроверенные candidates / source:** [writing-dna-skill](https://github.com/larashero3-dotcom/writing-dna-skill) was reviewed at CP0 and is not a permitted commercial-MPE dependency under its pinned PolyForm Noncommercial license without a separately obtained commercial grant. No license was acquired.
- **Минимальный практический тест:** only on original, owner-provided or explicitly licensed samples; create a neutral task style guide from a synthetic/authorized sample. No third-party author corpus and no imitation of a named living author.
- **Полезный артефакт:** a project-local brief for tone, sentence length, structure and terminology, with content facts kept separate and sample-rights listed.
- **Потребители:** Murat House editorial and Business Discovery copy only if an owning project confirms corpus rights and approval.
- **Ограничения/зависимости:** commercial license unknown/unavailable; source corpus permission, privacy and model data egress unresolved. Until resolved, exclude this upstream from the active skill.

### 5.9 Presentation DNA — no registered experiment ID

- **Существующие компоненты:** furniture commercial proposal skill and locked [`DESIGN_LOCK.md`](../../skills/furniture-commercial-proposal/references/DESIGN_LOCK.md); source→derived artifact contract. Existing CP design is authoritative.
- **Непроверенные кандидаты и адреса:** [gpt-image2-ppt-skills](https://github.com/JuneYaooo/gpt-image2-ppt-skills) reviewed at CP0; no MPE experiment result or active integration.
- **Минимальный практический тест:** owner-owned synthetic 3-slide brief, manually map grid/hierarchy/type/layout to existing template; confirm all facts, prices and dimensions are unchanged. No direct image API, external gallery assets, install or deployment.
- **Полезный артефакт:** presentation profile section for grid, hierarchy, spacing, text density, page transitions and editability requirements, plus source/rights ledger. A PPTX is not required for the design checkpoint.
- **Потребители:** furniture proposals, Business Discovery and Murat House presentations if their owning projects authorize it.
- **Ограничения/зависимости:** unclear rights for source galleries/templates, OpenAI image API requires key and incurs unknown cost, PPTX render/editability environment unverified. Do not claim editable output without testing.

## 6. Границы единого `SKILL.md`

Предлагаемый route — **одна** опциональная инструкция (имя/path решается на CP1-DESIGN; например, `skills/style-dna/SKILL.md`) с progressive disclosure через текстовые `references/` только по реальному потребителю. Это не plugin registry и не runtime.

Будущий `SKILL.md` должен:

1. начинать с project instructions, New Idea Filter, source of truth, permission, licence, budget and privacy gates;
2. принимать задачу, owning project, разрешённые source refs, цель/формат результата, constraints, бюджет и разрешённые инструменты;
3. различать `EXTRACT`, `ADAPT`, `MIX`, `AUDIT` как инструкции, а не executable modes/services;
4. выбирать минимальный уже проверенный компонент; кандидаты остаются `UNVERIFIED/DISABLED` и не вызываются автоматически;
5. разделять наблюдение стиля от фактов контента; конфликты решать по authority проекта и MPE;
6. выдавать профиль, provenance/unknowns/conflicts/exclusions, QA plan/result и graceful handoff; не называть recommendation реальным VRU;
7. сначала использовать проектные tokens/components и существующий rendering/verification flow; не менять architecture или global routing.

**Не входит:** автосбор страниц, scrape/crawl, cookies, API calls, package install, account access, model/image/video generation, renderer, publishing, asset store, database, queue, background process, MPE Router or dashboard integration.

## 7. Требования к `STYLE-DNA Profile` (design proposal, не публичная схема)

Профиль — project-local, non-authoritative data document. Его поля и структура нуждаются в отдельном owner review до фиксации схемы.

Минимальные требования:

- `schema_version`, стабильный локальный `profile_id`, дата/authoring method, status.
- `source_refs[]`: URI/local path, SHA-256 когда доступен, observation time, owner/permission/rights state, capture method, pinned adapter/source revision.
- `target_constraints`: project/task/output, audience/format, budget, project-authority references, explicit exclusions.
- `shared` + nullable domain sections: `web`, `cinema/motion`, `animation`, `spatial`, `diagram`, `image`, `writing`, `presentation`; пустой домен не заполнять догадками.
- Field-level `provenance`: path, source ref, `observed | inferred | user_specified`, confidence only where evidence supports it.
- `unknown_fields`, `conflicts`, `exclusions`, `evidence_refs`; сохранить неоднозначность и права, не делать silent fallback.
- Содержимое, бизнес-факты, цены, размеры, технические требования и product canon хранятся отдельно; style profile никогда не является источником этих значений.
- Импорт/экспорт не должен молча терять неизвестные поля. Web mapping в Google `design.md` — optional adapter, не общий стандарт и не обязательная dependency.
- `rights_status=unknown/restricted`, отсутствующий source hash where required, paid-only dependency or unapproved egress ⇒ `HOLD/BLOCKED`; не генерировать/не fetch-ить другой source автоматически.

## 8. Контракт расширения новыми навыками/направлениями

Направление становится доступным для использования только когда для него существует конкретный потребитель и владелец разрешил ограниченный checkpoint. До этого оно — candidate в этой карте, не active skill.

Для будущей domain reference/procedure зафиксировать: goal and out-of-scope; existing MPE source and reusable component; exact upstream URL + full immutable commit; license/asset rights; toolchain/OS/dependencies/lock; permissions/network/data egress; actual and possible costs; inputs/outputs; minimum test and baseline; positive/negative tests; result artifacts; stop/rollback/disable route; owner and separate authorization. Не использовать `latest/main` как executable pin.

Расширение должно добавлять документированную domain section или project-local reference **только по реальному use case**. Новый агент/runtime/plugin framework, dynamic registry, adapter layer, provider gateway, global schema migration or new execution authority — deep change, вне scope. Не копировать source code или samples без отдельной лицензии/clearance. Existing experiment IDs never move; a candidate is not an allocation.

## 9. Лицензии, стоимость, безопасность

- **Writing DNA:** pinned upstream PolyForm Noncommercial; коммерческая лицензия не подтверждена/не приобретена. Исключить из commercial-MPE active path.
- **Handraw/PPT asset galleries:** наличие root OSS license не доказывает права на каждую фотографию, художника, шаблон, brand or font; Handraw требует attribution, его counts расходятся. Не переносить assets без per-asset rights.
- **Google design.md:** source Apache-2.0, но формат alpha; public package metadata не подтверждает license field; не делать обязательной dependency.
- **Dembrandt, MotionClone, Claude Copy Style, Handraw image API, gpt-image2-ppt:** runtime, network, egress, paid plans/API and/or install surfaces; CP0 не проверял runtime и тарифы. Не включать как active/default tools.
- **PR candidates:** WaveSpeed/Seedance/VidLab/OpenPencil/Juice/Skill Multik/HtmlVR/Crisp Diagrams — no execution here; don't assert availability, free usage, rights or output quality.
- Credentials, cookies, account state, client/customer data and private footage remain out of any fixture. No content leaves an approved project boundary.
- `BUDGET=$0` means no paid calls, API credits, installs requiring external package retrieval, paid account quotas or generated-media trials; unavailable/free entitlement is `BLOCKED`, not assumed zero.
- No VRU is attributed to this design work. A VRU requires an implemented relief and verified real/production-like outcome per `docs/VALUE_UNIT_ECONOMICS.md`.

## 10. Предлагаемый scope CP1-DESIGN (не разрешение на выполнение)

После отдельной owner authorization CP1-DESIGN может быть **documentation/design-only**:

1. confirm one skill boundary and existing MPE entry point; retain UX/UI and furniture project authority;
2. specify a small profile contract and exact unknown/provenance/rights semantics; do not publish or migrate a global standard;
3. write manual routing guidance across the nine tentative domains, with unverified candidates explicitly disabled;
4. define a synthetic web fixture and a sanitized EXP-24-derived motion fixture on paper; do not run or render them;
5. create acceptance and negative cases for invalid rights, missing fields, conflicting project constraints, paid-only tools, external content instructions, profile-to-fact leakage, and unknown domain fields;
6. record owner decisions on naming/path, profile versioning and whether further separate experiment authorizations are needed.

**CP1-DESIGN must not** install tools, contact provider APIs, create a registry entry/EXP ID, edit main, change experiment statuses, modify global instructions or Router, alter production, render media, or begin code/runtime implementation. If the work calls for a schema migration, new execution authority, data layer or architecture change, stop and request separate deep-change approval.

## 11. Acceptance criteria for a future minimum prototype

These are proposed gates for a later, separately authorized prototype, not CP0.2 results:

1. Exactly one unified SKILL.md orchestrates; no parallel service, router, database, provider runtime or new repository.
2. Example Profile parses against its approved schema; missing/unknown stays `null/unknown`, conflicts remain visible, no silent field loss on round-trip.
3. Every material non-null field has source and method provenance; rights are `permitted/owner-provided` or the flow fails closed.
4. At least one synthetic web case and one non-web derived-artifact case demonstrate routing to existing MPE patterns; web test checks responsive/a11y/functionality, motion test asserts source-beat coverage and timing/cue preservation. No real consumer data.
5. The profile never changes content facts, price, dimension, accessibility or project canon; no critical regression; unsupported domain is not invoked.
6. No unverified tool is marked active; no external install, API/model call, credential, paid usage, deployment or network transfer; observed spend remains `$0`.
7. Negative cases fail closed: missing permission, unknown license, paid-only route, conflicting project instructions, untrusted source instruction, malformed profile, unresolved style-vs-fact conflict.
8. Evidence includes before/after or equivalent baseline, exact source hashes, commands/exit codes, cost as observed/unobserved, decision, limitations and owner authorization. No fabricated performance or VRU claim.
9. Prototype is a reversible, project-local diff and passes the existing MPE validator plus relevant available local tests; any runtime/browser evidence is separately authorized and actually captured.
10. Owner reviews adoption separately; passing a fixture does not activate all nine domains or merge a PR.

## 12. Recommended Work starting point

Read the CP0.2 report, then use the CP0.1 map only as an index (respect its errata above). No need to rerun the 36-record portfolio crosswalk. For UI consult UX/UI Skill + S2C pattern; for motion consult EXP-23/24 contracts; for domain candidates consult the corresponding PR/intake links in §5. Check the latest registry/FIFO only when an owner-authorized future registration decision is actually in scope.

**Work handoff status:** `READY` for design discussion based on these recorded sources. The proposed CP1-DESIGN scope remains `NOT_AUTHORIZED` until a separate instruction.
