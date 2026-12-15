# Style DNA Engine — CP0.1: консолидация MPE и аудит портфеля

**Дата проверки:** 2026-12-15 (UTC)<br>
**Режим:** read-only; только документы CP0.1<br>
**MPE-позиция:** `REUSE_COMPONENT` — только уже проверенные project-local контракты и паттерны<br>
**Бюджет дополнительных расходов:** `$0`<br>
**CP0.1 audit result:** `PARTIAL` — все 36 открытых/нефинальных записей реестра сопоставлены с доступными task/evidence/PR; недоступные и конфликтующие источники явно оставлены блокерами.<br>
**Consolidation decision:** `HOLD / NO NEW ENGINE` — общего Style DNA skill, профиля, runtime или маршрутизатора в MPE нет; создавать их в этом checkpoint не разрешено.<br>
**CP1:** `NOT_STARTED / NOT_AUTHORIZED`.

## 1. Итог для владельца

1. Style DNA следует консолидировать **как карту reuse и границ**, а не как новый исполнительный слой. Проектные `DESIGN.md`, токены, доменные контракты и locked design остаются источниками истины; профиль стиля не вправе менять факты, цены, размеры, требования доступности, продуктовую идентичность или канон.
2. В MPE уже есть два подтверждённых пути, которые не следует дублировать:
   - UI: `skills/ux-ui/UX_UI_AGENT_SKILL.md`, project-local дизайн-токены и `docs/REUSABLE_UI_RECONSTRUCTION_PATTERN.md` / EXP-S2C-01;
   - медиа: EXP-23 mark-based narration↔visual sync и EXP-24 source→beats→marks/cues/timings→asset slots→QA→minimal-diff.
3. Текущие прямые конкурирующие очереди — **EXP-32 Refero → один Business Discovery Rich Message** (PR #59, открыт) и **EXP-55 Juice/OpenPencil/Codex на синтетическом Kupe UI** (PR #144 влит, регистрация PLANNED). Они не доказывают готовность Style DNA, но уже занимают ближайшие web-design вопросы. Не регистрировать параллельный эксперимент и не заменять Juice-first правило.
4. Motion/visual инициативы EXP-30, EXP-36, EXP-37, EXP-40, EXP-47 и EXP-52 остаются планами/очередью; завершённое доказательство пока задаёт EXP-24, не эти незапущенные кандидаты.
5. Реестр на активной ветке содержит 55 записей, включая 36 `PLANNED/HOLD/READY_TO_TEST/PARTIAL` (27/6/1/2). Нумерация заканчивается на EXP-55. Открытый PR #151 называет EXP-56 только кандидатом, **не выделяет** его. Никакой новый ID в CP0.1 не назначен.
6. Есть существенные stale/unmerged PR-конфликты: несколько черновиков продолжают использовать старые EXP-30/31/32/33 IDs и пути, уже занятые в каноническом реестре другими задачами. Не считать их содержимое влитым и не использовать для нового FIFO без отдельной сверки.
7. Два внешних источника — Murat AI Orchestrator PR #12 и Murat House PR #23 — недоступны из текущей GitHub integration (403). Их task/results нельзя подтвердить; это блокеры, а не отсутствие результата.

**Никаких upstream-пакетов, скриптов, моделей, browser/render, API или тестовых наборов не запускалось.** В этом checkpoint не изменялись registry, STATUS, policy, код, dependencies, production, тестовые фикстуры или другие experiment-файлы. Создаются только этот отчёт и `STYLE_DNA_ENGINE_CONSOLIDATION_MAP.json`.

## 2. Идентичность аудита, метод и authority

- Активная ветка: `arena/f7827bc6-murat-project-engineer`; HEAD `0eec6d1fc4df112718c706da170ae7a837bf990b`; base и текущий `origin/main` на момент проверки `3c456b2a97d45237542ec766c12e22e50a2c45ac`. Ветку не переключал и не создавал новую.
- Канонический снимок реестра: `experiments/EXPERIMENT_REGISTRY.json`, `updated_at=2026-12-08`, 55 записей, SHA-256 `d76df2f5e88447af2dab4f4de0e97a53cb06919a55131811cd5ecd268f335eec`.
- Исходная оценка CP0: `docs/experiments/STYLE_DNA_ENGINE_CP0_REPORT.md` (SHA-256 `bf0e6a7397eeb464a52b445b36e62333bc130a9bdc7cb97b33f02ca2714c6a5d`). CP0 зафиксировал аудит восьми upstream и уже существующие MPE patterns; CP0.1 не повторяет их полный лицензонный/runtime аудит.
- Спецификация `STYLE_DNA_ENGINE_SPEC.md` — отдельный draft на `docs/style-dna-engine-spec` (`DRAFT / implementation HOLD`), не каноническое разрешение на CP1. Из CP0 сохраняется branch/base deviation; работа продолжается только на активной ветке Arena.
- Выполнено: полный inventory 55 registry entries, фильтр 36 open-ish entries, проверка локального наличия task/evidence путей, чтение доступных task/results, проверка GitHub PR queue и сопоставление unmerged PR branches. Содержимое PR учитывается только как **предложенное/не влитое** evidence.
- Для EXP-29 построен временный `EXP-29/CP-09` пакет вне checkout и проверен: `FRESH`, 9/9 проверок true, 8 source refs. В репозиторий пакет не публиковался. Полные project tests не запускались.
- При конфликте приоритет имеют текущий канонический registry/task/results в checkout и влитые источники; PR diff/текст — только отдельное, неканоническое evidence. `FRESH` bootstrap подтверждает согласованность производного пакета с указанными источниками, но **не** авторизует эксперимент, не делает экспериментальный PR каноническим и не означает, что выполнен CP.

## 3. Реестр: аудит всех 36 PLANNED / HOLD / READY_TO_TEST / PARTIAL

Статусы PR — снимок GitHub на 2026-12-15. `OPEN`/`CLOSED` без `merged_at` не равны влитому evidence; таблица не повышает ни один registry status.

| ID / статус реестра | Task / results / evidence — что подтверждено | Связанный PR / состояние | Отношение к Style DNA и решение |
|---|---|---|---|
| `EXP-ALEXANDRIA` / PLANNED | Указанный `docs/experiments/alexandria/README.md` отсутствует в checkout; локальный result отсутствует. В реестре — только план пяти задач. | Murat-AI-Orchestrator #12: репозиторий/PR недоступен через интеграцию (403); статус PR не подтверждён. | Не относится к стилю. Блокер внешнего evidence; содержание не предполагать. |
| `EXP-RANKCONTROL` / PLANNED | `src/content/experiments/rankcontrol-ai-visibility.md` отсутствует; реестр говорит, что измерений нет. | Murat-house #23: внешний репозиторий/PR вернул 403; статус не подтверждён. | Не относится к стилю. Не делать выводов о live baseline или результате. |
| `EXP-09` / HOLD | Контракт, исторические RUN-09 отчёт/record и recovery map/hash прочитаны. `SOURCE_OF_TRUTH_MISSING`, `REPRODUCIBLE: NO`; RUN-09 исторически `REWORK`; implementation, 12 inputs, state и per-case outputs не восстановлены. | #44 MERGED — закрывает boundary findings, не восстанавливает утраченные материалы. | Не относится к стилю. Запрещено реконструировать отсутствующий эксперимент. |
| `EXP-10` / HOLD | Munder evaluation и RUN-10 report: адаптер Windows завершился до исполнения, 0/3 ролей дошли до терминала; только pattern analysis. | PR не указан. | Не относится к стилю; retry только после отдельного scoped remedy. |
| `EXP-13` / READY_TO_TEST | Канонический harness/контракт прочитаны. Открытый #43 содержит attempt: 18/18 pre-execution entries просмотрены, 15 blocked без real `USAGE_RECORD`, 3 T-008 остановлены `HUMAN_REVIEW_REQUIRED`, **0 execution**; стоимость и usage не выдумывались. | #43 OPEN/DIRTY; #90 OPEN `NO_SUPPORTED_SECRET_MECHANISM`; #92 OPEN `CLOUDFLARE_AUTH_MISSING`, Arena egress к `api.cloudflare.com` и `*.workers.dev` blocked, provider endpoint/auth unknown. Всё это unmerged. | Не относится к стилю. Текущий registry next action не следует считать доказанным после этих незлитых blockers; Pilot Batch 1 не повторять/не запускать без нового реального usage evidence и разрешения. |
| `EXP-COMPUTE-BUDGET` / HOLD | `COMPUTE_BUDGET_VALIDATION_REPORT.md` и `validation_runs.json`: 0 observed, 5/5 выбранных исторических runs unobserved; диапазонная точность не измерена. В каталогe `experiments/compute-budget/` локально найден только JSON dataset. | #3 OPEN/DRAFT/DIRTY. | Не относится к стилю; не использовать estimates как фактические model costs. |
| `EXP-STAGE3-SYNTHETIC` / HOLD | Документ явно откладывает Stage 3 до EXP-12 prospective target и Stage-2 review; исполненных Stage-3 evidence нет. | PR не указан. | Не относится к стилю. Не начинать ранее roadmap gates. |
| `EXP-17` / HOLD | Recon findings подтверждают публичные routes/product flow; точный network/API trace заблокирован, без auth обхода/изменения состояния. | PR не указан. | Не относится к Style DNA. Не превращать UI-наблюдения в подтверждённую API/архитектуру. |
| `EXP-21` / PLANNED | README/SUBTASKS задают SketchUp/EasyKitchen recon и Windows bench; реальная automation/licensing/fixture работа ещё не подтверждена результатами. | PR не указан. | Только соседний furniture domain. Style profile не заменяет геометрию, BOM, production authority или MebelFlow state. |
| `EXP-22` / HOLD | CP-01…03 уже исполнены: structural path 66/66 HTTP 200, 22/22 deterministic; качество на released weights не измерено из-за отсутствующего checkpoint. Следующий шаг — bounded quality run, CP-01…03 не повторять. | PR не указан. | Не относится к стилю; pattern quality нельзя считать доказательством Style DNA. |
| `EXP-26` / PARTIAL | Закрытое component comparison на 4 EXP-15 cases; узкий `ADOPT_WITH_CHANGES` для read-only memory patterns, но не production integration. `RESULTS.md`/`COMPONENT_MAP.md` прочитаны. | PR не указан. | Не относится к стилю; reuse ограничен memory patterns. |
| `EXP-30` / PLANNED | `TASK.md`: cinematic continuity A/B proposal для AI-serial, 5 shots; no result/run. | #56 OPEN/DIRTY. | Соседняя motion/style область; использовать как очередной контроль, не как выполненную оценку и не как общий профиль. |
| `EXP-31` / PLANNED | Text-to-CAD brief задаёт Subaru flat-pack brazier и проверку manufacturing DXF/CAM; статус QUEUED/NOT EXECUTED. | #58 OPEN/DIRTY. | Геометрия/manufacturing, не переносимый стиль. Не заменять размеры/kerf/production checks style heuristics. |
| `EXP-32` / PLANNED | Refero Styles → один Business Discovery Rich Message; локальный README описывает project-local `DESIGN.md`, A/B, mobile/accessibility QA; результатов нет. | #59 OPEN/CLEAN. | **Прямое пересечение web-profile идеи.** Не запускать второй Style DNA CP на тот же объект; дождаться/сверить owner decision и результат этой очереди. |
| `EXP-33` / PLANNED | REA intake — read-only lawful capture только при отдельном разрешении; no capture/result. | #60 OPEN/DRAFT/DIRTY. | Не относится к стилю. |
| `EXP-35` / PLANNED | Crisp Diagrams — registration only; сравнение с Mermaid/текущим diagram path не выполнено. | #98 OPEN/DRAFT/DIRTY; branch registry всё ещё называет задачу EXP-30 и каталог `exp-30-crisp-diagrams`, а текущий registry — EXP-35/`exp-35-crisp-diagrams`. | Соседний diagram-style use case, но отдельный scope. Не считать PR ветку канонической и не копировать assets до правовой проверки. |
| `EXP-36` / PLANNED | WaveSpeed README содержит 10 гипотез W01–W10, все PLANNED/NOT_RUN; runtime, цена и качества не проверены. | #102 CLOSED без merge (2026-11-20). | Смежная media tooling очередь; никаких доказательств Style DNA/extraction. Не выводить бесплатность из маркетинга. |
| `EXP-37` / PLANNED | Канонический checkout содержит HtmlVR task, PLANNED/NOT EXECUTED; comparison должен быть относительно EXP-24. | #103 OPEN/DRAFT/DIRTY; draft branch registry называет HtmlVR EXP-31 и использует `exp-31` path, тогда как текущая запись — EXP-37/`exp-37`. | Соседняя motion assembly; сохранять EXP-24 control, не добавлять второй pipeline. |
| `EXP-38` / PARTIAL | Каноническая запись говорит CP-01 read-only audit PASS, CP-02…05 `NOT_AUTHORIZED`; локальный каталог содержит README, но не сам CP-01 evidence report. | #104 OPEN/DRAFT/DIRTY и #105 OPEN/CLEAN. #105 report находится в незлитой ветке под `exp-32-openmuse...`; #104 также использует старую EXP-32, сейчас занятую Refero. | Interactive/orchestration, не Style DNA. Незлитый CP-01 report можно цитировать только как unmerged evidence; не объявлять adoption или выполнение CP-02+. |
| `EXP-39` / PLANNED | Parent coding-quality series, 5 дорожек/18 checkpoints; локально прочитан первый task, execution results отсутствуют. | #106 OPEN/DRAFT/CLEAN. | Не относится к стилю. |
| `EXP-40` / PLANNED | Seedance prompt task задаёт read-only CP-01/no generation; no run. | #107 OPEN/DRAFT/DIRTY; draft branch registry использует EXP-33 и `exp-33` path, а текущий registry — EXP-40. | Соседняя video prompt/style область; не смешивать prompt guide с измеренной генерацией. |
| `EXP-41` / PLANNED | Harness² plan — proposed design, strict isolation and protected evaluation; no execution. | #113 OPEN/DRAFT/CLEAN. | Не относится к стилю. |
| `EXP-42` / PLANNED | Registry/PR #116 называют OpenViking candidate; README одновременно говорит `not registered as an active experiment`; benchmark не запускался. | #116 OPEN/DRAFT/CLEAN. | Не относится к стилю; зафиксировать несогласованность registry vs README, не использовать retrieval как утверждённый runtime. |
| `EXP-43` / PLANNED | Nodecode Lisp Cells portability plan, no install/run. | #118 OPEN/DRAFT/DIRTY; его branch registry по-прежнему использует EXP-30/`exp-30-nodecode...`, конфликтуя с текущей нумерацией. | Не относится к стилю. PR identity/path требуется reconcile прежде merge. |
| `EXP-44` / PLANNED | AI Process Discovery планирует read-only anonymized workflow evidence; результатов нет. | #119 OPEN/DRAFT/DIRTY; branch path/title используют EXP-30, текущий registry — EXP-44. | Не относится к стилю. PR identity/path требуется reconcile. |
| `EXP-45` / PLANNED | MCC bounded-agents document прямо запрещает исполнение до отдельного разрешения; tests/deploys не выполнялись. | #120 CLOSED без merge (2026-11-20). | Не относится к стилю. Открытый/закрытый intake PR не даёт runtime authority. |
| `EXP-46` / PLANNED | HackerTube intake только предлагает исследование до десяти источников; execution/data collection отсутствуют. | #125 OPEN/DRAFT/CLEAN. | Не относится к стилю. |
| `EXP-47` / PLANNED | Skill Multik — registration only; прямо требует сравнить с EXP-23/24 и EXP-30/40; CP-01 не запускался. | PR не связан в registry. | Соседняя motion/explainer area. Держать downstream composition, не создавать параллельный pipeline и не брать credits/assets без отдельного разрешения. |
| `EXP-48` / PLANNED | Checkout содержит README/ARENA_TASK и bootstrap packet, но нет merged results. PR #140 сообщает `PARTIAL`, 16/16 видимых фактов, однако запрос/тайминг/locale/client evidence неполны; это не whole-experiment result. | #134 OPEN/DRAFT/CLEAN, #140 OPEN/CLEAN. #140 — не влитый CP-01 evidence diff. | HTML→Markdown extraction — только соседняя content-format проверка, не style profile. Не считать результатом Style DNA. |
| `EXP-49` / PLANNED | Checkout содержит исходный intake. PR #141 подготовил 50 синтетических сценариев, 32 условных числовых примера и 18 отрицательных, но статус `PARTIAL / NOT RUN`; коммерческий тариф и владелец ещё не утвердили использование, Arena telemetry не доказана. PR-branch bootstrap `FRESH` не является разрешением запуска. | #134 OPEN/DRAFT/CLEAN, #141 OPEN/DRAFT/CLEAN. | Не относится к стилю; факты цен/материалов остаются отдельным domain source, никогда не выводятся из style profile. |
| `EXP-50` / PLANNED | Локальный intake по citations/business value; измерений и runs нет. | #134 OPEN/DRAFT/CLEAN. | Не относится к стилю. |
| `EXP-51` / PLANNED | Registry указывает task path, но файл отсутствует в текущем checkout; draft PR #142 доступен только по ветке и всё ещё маркирует себя `UNNUMBERED`, candidate EXP-51. | #142 OPEN/DRAFT/CLEAN. | Не относится к стилю. Registry ID/path vs незлитый draft — blocker для регистрации/мержа, не evidence измерения. |
| `EXP-52` / PLANNED | Registry task path отсутствует в checkout; draft #143 маркирует себя unnumbered/candidate EXP-52, benchmark not run. | #143 OPEN/DRAFT/CLEAN. | Только соседний video-provider scope; draft сам перечисляет EXP-23/24/30/36/40/47; не считать сравнением качества. |
| `EXP-53` / PLANNED | Fabivo intake доступен локально; synthetic sheet-cut benchmark только proposal, no run. | #144 MERGED (2026-12-07). | Не относится к стилю; manufacturing cut geometry. |
| `EXP-54` / PLANNED | Blender/Forma intake доступен локально; размерный 3D comparison только proposal, no run. | #144 MERGED. | Соседняя 3D geometry область, не Style DNA outcome; manufacturing authority не менять. |
| `EXP-55` / PLANNED | Juice/OpenPencil vs Codex synthetic Kupe UI benchmark зарегистрирован; trials/tests ещё не запускались, Juice-first rule остаётся. | #144 MERGED. | **Прямое пересечение UI/style-assistance.** Сначала owner checkpoint и baseline; не дублировать эксперимент под Style DNA. |

Полный машинно-читаемый crosswalk task/evidence/PR/relevance находится в [`STYLE_DNA_ENGINE_CONSOLIDATION_MAP.json`](STYLE_DNA_ENGINE_CONSOLIDATION_MAP.json).

## 4. Существенные blockers и несогласованности

### 4.1 Внешние/private источники

`EXP-ALEXANDRIA` и `EXP-RANKCONTROL` нельзя проверить до конца: `gh pr view` для Murat-AI-Orchestrator #12 и Murat-house #23 возвращает `Resource not accessible by integration` (403), `git ls-remote` также не предоставляет содержимое. Зафиксированы только текущие записи MPE registry. Не утверждать, что эти планы выполнены, отменены или не имеют других evidence.

### 4.2 PR-only evidence и расхождение реестра

- **EXP-13:** текущий registry в checkout всё ещё `READY_TO_TEST` и ссылается на следующий Cloudflare preflight. Незлитый PR #43 уже содержит корректный `HOLD/BLOCKED` attempt report: 15 run entries не имеют real usage, 3 T-008 требуют human review, 0 прошли execution. #90 фиксирует отсутствие поддерживаемого secret injection; #92 фиксирует отсутствие Cloudflare auth и blocked egress. Все три PR остаются открытыми и не являются текущим каноническим registry state. Поэтому **не повторять Pilot Batch 1**, не подменять usage нулями и не воспринимать старое `next_action` как снятый blocker.
- **EXP-38:** каноническая запись ссылается на CP-01 PASS, но основной CP-01 report доступен в открытом PR #105 под старым EXP-32 path; PR #104 также регистрирует OpenMuse как EXP-32. Текущий EXP-32 — Refero. До reconciliation этот report остаётся branch evidence, не вложенным локальным доказательством EXP-38.
- **EXP-48/49:** PR #140 и #141 открыты, не влиты. #140 — `PARTIAL` с протокольными gaps, #141 — подготовка/`NOT RUN`. Канонические registry строки остаются PLANNED. Ни одно из них не является доказательством Style DNA.
- **EXP-51/52:** registry уже содержит PLANNED IDs, но два локальных task paths отсутствуют, а #142/#143 продолжают называться unnumbered candidates. Устранение противоречия выходит за scope этого аудита.

### 4.3 Stale IDs/paths в открытых регистрационных branches

Наиболее важные branch-level переиспользования старых номеров (branch snapshots сверены с текущим registry):

| Unmerged PR | ID/path в его branch registry | Текущая canonical assignment в checkout |
|---|---|---|
| #98 Crisp Diagrams | EXP-30, `exp-30-crisp-diagrams` | EXP-35, `exp-35-crisp-diagrams`; EXP-30 — Cinematic Scene Continuity |
| #103 HtmlVR | EXP-31, `exp-31-htmlvr-seven-minutes` | EXP-37, `exp-37-htmlvr-seven-minutes`; EXP-31 — Text-to-CAD |
| #104/#105 OpenMuse | EXP-32, `exp-32-openmuse-component-evaluation` | EXP-38; EXP-32 — Refero Styles |
| #107 Seedance | EXP-33, `exp-33-seedance-25-prompt-evaluation` | EXP-40; EXP-33 — REA reconnaissance |
| #118 Nodecode | EXP-30, `exp-30-nodecode-lisp-portability` | EXP-43 |
| #119 AI Process Discovery | EXP-30, `EXP-30_AI_PROCESS_DISCOVERY.md` | EXP-44 |

Эти ветки открыты/dirty или draft, за исключением закрытых #102/#120; конфликт не разрешается простым принятием старой нумерации. Не cherry-pick/merge, не назначать эксперименту новый ID и не считать PR title доказательством canonical ID. PR #144 — MERGED и содержит registrations EXP-53…55. PR #151 — OPEN/DRAFT: `EXP-56` назван candidate/not reserved.

### 4.4 Completed reuse baseline (не входит в список 36)

| Канонический результат | Подтверждённый минимальный reuse | Что не следует выводить |
|---|---|---|
| EXP-S2C-01 `PASS / REUSE_COMPONENT` — `experiments/exp-s2c-01/RESULTS.md` | 1 initial render + до 3 targeted cycles; ранняя остановка при desktop/mobile ≥4.6 либо последнем среднем gain <0.10. Candidate C: ~6 минут/2 цикла, desktop 4.75, mobile 4.70. | Это bounded reconstruction feedback loop, не target для копирования чужого pixel style и не доказательство универсального Style DNA value. |
| EXP-23 `PASS / REUSE_COMPONENT` — `experiments/exp-23-papermorph-interactive-artifact/FINDINGS.md` | Только mark-based narration↔visual sync contract и quiz data model; Papermorph engine не принят. | Не переносить двигатель/платформу и не заявлять production integration. |
| EXP-24 `PASS / REUSE_COMPONENT` — `experiments/exp-24-hyperframes-pr-video/RESULTS.md` | Source→stable beats→marks/cues/timings→asset slots→mobile QA→minimal-diff revisions; CP-13 был ограничен owner-supplied sanitized fixture. | HyperFrames/Remotion не становится обязательным; результат не подтверждает остальные провайдеры/очередные эксперименты. |
| `skills/ux-ui/UX_UI_AGENT_SKILL.md`; `skills/furniture-commercial-proposal/SKILL.md` + `references/DESIGN_LOCK.md` | Проектная дизайн-авторитетность, existing tokens/components, доступность и locked коммерческий стиль. | Никакой глобальный Style DNA файл не может переопределять project source, цены, факты или locked layout. |

## 5. Карта консолидации по доменам

| Домен | Канонический первый путь | Что допустимо переиспользовать | Что пока HOLD/исключено |
|---|---|---|---|
| Web/UI | Project-local `DESIGN.md`, tokens/components, UX/UI skill; для одного bounded trial уже есть EXP-32 Refero и более широкий синтетический EXP-55. | Evidence/provenance, явные `unknown`, ручной profile→project-token mapping, existing S2C visual QA budget. | Новый global design system, дублирующий EXP-32/55 A/B, обязательный Google `design.md` dependency, запуск по реальному Kupe/Business Discovery без владельца/fixture clearance. |
| Motion/video | EXP-24 derived-artifact contract; EXP-23 mark-based sync для narration/visual. | Stable source/beat IDs, cues/timings/assets, coverage ledger, 360px QA и минимальные изменения. | Второй pipeline/renderer; считать EXP-30/36/37/40/47/52 результатами до исполнения; платить/передавать приватный media без согласия. |
| Image/illustration | В MPE нет завершённого доказательства общего image-style component в этом inventory. | Только авторские/разрешённые материалы и обезличенные признаки с provenance — после отдельного checkpoint. | Handraw/PPT gallery assets и индивидуальные styles без per-asset clearance; image API/paid account как будто `$0`. |
| Writing | Существующий project-local brief и собственные разрешённые примеры; содержание отдельно от style. | Нейтральные task-level признаки, когда владелец даст письменное разрешение и source rights ясны. | Writing DNA upstream: CP0 зафиксировал PolyForm Noncommercial и неустановленную коммерческую лицензию; имитация автора/чужие корпуса не допускается. |
| Slides | Сначала owning-project template, locked style и structured content facts. | Только source hash/layout metadata в будущем bounded adapter, если появится конкретный потребитель. | Платный image API, неразрешённые template/gallery assets, claims о редактируемом PPTX без runtime proof. |
| Mixed/cross-media | Отдельные nullable domain sections и source refs, если после разрешения будет реальный consumer. | Разделить content facts, style observations, inferred values, rights state и conflicts; отсутствие поля сохранять как `unknown/null`. | Универсальный runtime/plugin framework/registry/DB, automatic fallback, общая cross-media authority или экспериментальный ID прямо сейчас. |

### Вывод по профилю

CP0 предлагал schema как **proposal**, не как утверждённый контракт. CP0.1 не превращает её в public schema и не добавляет поля/версии. Если owner позднее отдельно разрешит работу, минимальный формат должен быть project-local/non-authoritative, с `source_refs`/hash/rights, field-level provenance, explicit `unknown/null`, conflicts/exclusions и запретом писать содержание/коммерческие факты в style layer. Web adapter — только optional mapping; motion — reuse EXP-24 contract. До этого достаточно данной consolidation map.

## 6. Решение о CP1 и последовательность

- **Не начинать CP1.** Не создать `skills/style-dna-engine/SKILL.md`, schema, tests, fixtures, adapter, package, registration entry, UI, router или runtime.
- Не выделять EXP-56 или иной ID. Сначала требуется закрыть/сверить stale registration branches и сравнить текущий registry с PR FIFO; #151 сам говорит, что EXP-56 лишь candidate.
- Сначала owner review настоящих прямых перекрытий EXP-32 и EXP-55 и статуса их fixtures/authorization. Не дублировать один Rich Message или synthetic Kupe checkout под другим именем.
- Если появится отдельная авторизация на CP1, выполнить новый scope check: конкретный owning project/owner-approved synthetic task, rights, cost/quota, актуальные registry/PR/FIFO, test baseline и stop rule. CP1 — только минимальный контракт/fixtures/negative cases; runtime/provider trials требуют собственных checkpoints.

## 7. CP0.1 handoff

**STATE:** read-only inventory завершён на доступном MPE checkout; 36/36 записей проверены на уровне registry path, доступных task/results/evidence и linked/related PR branches.<br>
**EVIDENCE:** `STYLE_DNA_ENGINE_CP0_REPORT.md`; текущий `experiments/EXPERIMENT_REGISTRY.json`; cited task/results paths в таблице; as-of GitHub PR state; `STYLE_DNA_ENGINE_CONSOLIDATION_MAP.json`; временный EXP-29/CP-09 verify = `FRESH`.<br>
**CHANGES:** только этот файл и JSON map. Нет registry/policy/production/code/test/dependency изменений.<br>
**RESULT:** CP0.1 audit `PARTIAL` из-за недоступных внешних репозиториев, unmerged evidence и ID/path/state mismatches. Consolidation = `REUSE_COMPONENT` только для уже принятых MPE patterns; отдельного Style DNA engine нет и adoption не заявляется.<br>
**BLOCKER:** external repo access 403; незлитые PR не являются каноническими; прямые planned overlaps EXP-32/55; branch-level stale IDs; неопределённые third-party asset rights/paid access из CP0; no owner authorization for CP1.<br>
**NEXT ACTION:** остановиться после CP0.1 и передать карту владельцу на review; дальнейшее исполнение только по отдельному разрешению.<br>
**HANDOFF:** не запускать CP1, не назначать EXP-56, не переснимать EXP-13 batch, не сливать PR и не менять production. Любые новый test или integration требуют отдельного bounded checkpoint и re-check актуального registry/PR queue.
