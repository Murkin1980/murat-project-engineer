# Style DNA Engine — отчёт CP0 (read-only audit)

**Дата проверки:** 2026-12-15 (UTC)<br>
**Решение MPE:** `REUSE_COMPONENT`<br>
**Бюджет дополнительных расходов:** `$0`<br>
**Область:** аудит источников и MPE, без реализации<br>
**Итог аудита CP0:** `PASS` — read-only-аудит завершён в заявленной области; runtime и интеграции не запускались. Это не означает принятия или включения upstream-компонентов.<br>
**Итог выполнения запроса:** `PARTIAL` — аудит готов, но требуемая отдельная ветка `arena/style-dna-engine-cp0` от `docs/style-dna-engine-spec` не используется; отчёт остаётся на активной ветке с другой базой (см. §2.3).<br>
**VRU / Adoption:** не измерялись; adoption не заявляется.

## 1. Краткий вывод

1. В MPE **нет готового `style-dna-engine/SKILL.md`, общего профиля или активного маршрутизатора стилей**. Есть пригодные для повторного использования проектные правила и шаблоны: UX/UI skill, локальный контракт `DESIGN.md`, locked design для furniture-КП, доказательный цикл UI-реконструкции EXP-S2C-01 и source→beats→assets→QA→minimal-diff pattern EXP-24.
2. Наиболее узкая безопасная основа для следующего, отдельно разрешённого CP1 — **контракт профиля и ручная маршрутизация**, не новый runtime:
   - взять только веб-совместимый подформат Google `DESIGN.md` как опциональный адаптер/interop-формат (он alpha; не делать его обязательной зависимостью);
   - оставить Dembrandt лишь кандидатом на локальное извлечение с разрешённых сайтов после security/owner gate; не включать MCP и не передавать cookies;
   - использовать VoltAgent как справочную библиотеку идей, не копировать брендинговые профили, assets или тексты;
   - для моушна переиспользовать MPE EXP-24, а не внедрять MotionClone/HyperFrames-обвязку из другого репозитория.
3. Не включать Writing DNA в коммерческий продукт: pinned LICENSE — PolyForm Noncommercial; коммерческая лицензия не проверялась и не приобреталась. Не брать авторские корпуса без разрешений. Не включать image/PPT API, Claude Copy Style или MotionClone в путь `$0`: платный/аккаунтный доступ либо стоимость не подтверждены. У Handraw и PPT-подборки не подтверждены права на все включённые изображения/стилевые карточки.
4. Две ближайшие области уже имеют очередь/контракт: **EXP-32** (Refero → локальный `DESIGN.md`) и **EXP-55** (Juice/OpenPencil/Codex на синтетическом Kupe checkout). Style DNA не должен дублировать их, менять Juice-first правило, переписывать project-local design authority или запускаться вместо отдельного checkpoint.
5. Все восемь GitHub pins на момент проверки совпали с HEAD соответствующей default branch. Прочитанные файлы, отсутствие/непроверенность тестов, права, runtime, API и стоимость отражены ниже. Код, тесты, CI, install scripts, браузеры и модели **не запускались**.

**Результат:** read-only-аудит CP0 можно закрыть; сам аудит `PASS`, но выполнение запроса в целом `PARTIAL` из-за branch/base mismatch (§2.3). CP1, регистрация experiment ID и любое подключение инструментов остаются отдельными решениями/разрешениями. Не создавать сервис, MCP server, БД, scheduler, новый repository или второй источник истины.

## 2. Область, источники и метод

### 2.1 MPE-основание

- Задание: [STYLE_DNA_ENGINE_ARENA_CP0.md, commit `2656a3dbf4207500dd31d0ab53294430e01f9138`](https://github.com/Murkin1980/murat-project-engineer/blob/2656a3dbf4207500dd31d0ab53294430e01f9138/docs/experiments/STYLE_DNA_ENGINE_ARENA_CP0.md).
- Спецификация: [STYLE_DNA_ENGINE_SPEC.md, commit `4c6059bcaf96a8394d8a24c714370ecc027a6006`](https://github.com/Murkin1980/murat-project-engineer/blob/4c6059bcaf96a8394d8a24c714370ecc027a6006/docs/experiments/STYLE_DNA_ENGINE_SPEC.md). Документ помечен `DRAFT / implementation HOLD`.
- Обязательные MPE governance и patterns: `AGENTS.md`, `docs/governance/SCOPE-CHANGE-CONTROL.md`, `docs/NEW_IDEA_FILTER_POLICY.md`, `docs/GLOBAL_MPE_ENFORCEMENT.md`, `docs/OPINIONATED_WORKSPACE_POLICY.md`, `docs/HUMAN_VALUE_DELIVERY_PRINCIPLES.md`, `docs/VALUE_UNIT_ECONOMICS.md`, `docs/REUSABLE_DERIVED_ARTIFACT_PATTERN.md`, `docs/REUSABLE_UI_RECONSTRUCTION_PATTERN.md`.
- Данный CP0 self-contained. EXP-29 bootstrap packet не создавался, `FRESH` не заявляется.

Для формата Agent Skills просмотрена спецификация [`agentskills/agentskills/docs/specification.mdx` на commit `83021e2be457a9b6679148719c1f6074f0ad975e`](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/docs/specification.mdx). Домен `agentskills.io` отдельно не открывался: он не входит в доступные в этой сессии сетевые хосты. GitHub-спецификация требует `SKILL.md` с YAML-полями `name`/`description`, допускает `references/`, рекомендует progressive disclosure и ограничивает совместимость клиентской реализацией; проверка конкретных клиентов не выполнялась.

### 2.2 Выполненные read-only проверки

| Проверка | Фактический результат |
|---|---|
| MPE стартовая рабочая копия | `git status --short --branch` — exit `0`, чистое дерево; исходный HEAD `3c456b2a97d45237542ec766c12e22e50a2c45ac`. Удалённый `main` на проверке указывал на тот же SHA. |
| Задание и база | `git ls-remote --heads origin main docs/style-dna-engine-spec` — exit `0`; `main`=`3c456b2a97d45237542ec766c12e22e50a2c45ac`, `docs/style-dna-engine-spec`=`2656a3dbf4207500dd31d0ab53294430e01f9138`. Спецификация доступна на указанном commit `4c6059…`. |
| Восемь upstream | GitHub API metadata/tree/выбранные `contents`-файлы запрошены по полным SHA; для всех восьми metadata/tree были HTTP `200`, `truncated=false`, default-branch HEAD совпадал с pin на 2026-12-15. Изучены README/SKILL, где они есть, LICENSE, manifests и выбранные реальные entrypoints/tests. Список путей указан в матрице. |
| Отсутствующий файл | GitHub Contents API для `dembrandt/dembrandt/.github/workflows/test.yml` на pin вернул HTTP `404`. Это фиксирует отсутствие именно этого пути; не доказывает отсутствие иных CI workflows. |
| Публичные package metadata | Только metadata GET, без скачивания tarball/пакета: `@google/design.md@0.5.0` — HTTP `200`, версия присутствует, registry metadata не содержит `license`; `dembrandt@0.47.0` — HTTP `200`, версия присутствует, `MIT`. |
| MPE-реестр и очередь | `gh pr list` / `gh pr view` — exit `0`. Канонический checkout registry содержит EXP-55; PR #151 открыт с условным claim `EXP-56`, не allocation. PR для `docs/style-dna-engine-spec` не найден. |
| Локальные executable names | `command -v` для `blender`, `remotion`, `codex`, `juice` не вернул путей в текущем shell. Это только snapshot PATH, не проверка доступности в иных клиентах/проектных окружениях. |
| Runtime и тестирование | Upstream-код/скрипты, MPE tests, upstream tests, CI, browser render, deploy и package validator — **NOT_RUN**. Никакие `npm install`, `pip install`, image/model/API вызовы не выполнялись. |

Временные текстовые копии выбранных GitHub-файлов лежали в `/tmp/style-dna-cp0-source`; в MPE они не добавлялись. Для повторной проверки в отчёте приведены ссылки на неизменяемые pinned commits. GitHub API и package metadata обращения были бесплатными read-only запросами; внешний image/model endpoint не вызывался. Стоимость чужих тарифов не определялась.

### 2.3 Git/branch boundary

Исходный checkout/активная ветка этой сессии — `arena/f7827bc6-murat-project-engineer`, HEAD/base `3c456b2a97d45237542ec766c12e22e50a2c45ac`. В запросе указана отдельная ветка `arena/style-dna-engine-cp0` от `docs/style-dna-engine-spec` (`2656a3dbf4207500dd31d0ab53294430e01f9138`). Проверка local refs и `git ls-remote` показала, что запрошенное имя на тот момент свободно, но данная работа остаётся в активном checkout и не создаёт/не переключает ветки; следовательно, требуемая база не соблюдена. Это ограничение отражено как `PARTIAL`, а не скрыто за статусом аудита. `main` и ветка спецификации не менялись. Commit/push выполняются только в активную ветку; merge/deploy не выполняются.

## 3. Матрица восьми upstream-источников

Все SHA полные. `Source inspection` ниже не равен выполненному runtime. Лицензия в root LICENSE не считается доказательством прав на сторонние бренды, шаблоны, медиа, авторские изображения или пользовательские референсы.

| № / роль | Pinned source и фактический путь | Лицензия и права на assets | Реальная функция / output | Runtime, зависимости, ключи и $0 | Тесты / статус CP0 |
|---|---|---|---|---|---|
| 1. Web-библиотека | [VoltAgent/awesome-design-md@`f263c872e7ca1d41581cfee762df0017ce9018cc`](https://github.com/VoltAgent/awesome-design-md/tree/f263c872e7ca1d41581cfee762df0017ce9018cc), default `main`; README, `design-md/linear.app/DESIGN.md` | Root MIT. README отрицает владение идентичностью сайтов; отдельное разрешение на бренд/логотипы/перенос профилей не показано. | Статическая коллекция Markdown design profiles; это не extractor, runtime и не валидатор. Выход — текстовые профили для чтения агентом. | Нет кода, системных зависимостей, ключей или API. Читать выбранный профиль локально — $0. | `SKILL.md` и тестовый suite не обнаружены. `NOT_RUN` неприменимо к статической коллекции. Только `REFERENCE_ONLY`; не копировать целые профили/брендинг. |
| 2. Web-extractor | [dembrandt/dembrandt@`b289df372c0192ea20b72aed9c2b2033c1603089`](https://github.com/dembrandt/dembrandt/tree/b289df372c0192ea20b72aed9c2b2033c1603089), default `main`; README, `package.json`/`package-lock.json`, `.mcp.json`, `server.json`, `index.ts`, `mcp-server.ts`, `test/{cli-guards,auth-scope,robots,mcp-protocol}.test.ts`, docs | Root MIT. Third-party dependencies/assets отдельно в этой проверке не сканировались. Репозиторий читает CSS сайтов; terms/robots/права на извлечённые чужие бренды остаются обязанностью оператора. | CLI/MCP: computed DOM styles, палитра, типографика, spacing, components, WCAG, drift, DTCG/Tailwind, HTML report, DESIGN.md. Не просто конвертер README. | Node `>=20`; Playwright/Chromium; `DEMBRANDT_KEY` необязателен для local, но включает cloud snapshot/sync; MCP cookie-file запрещён без `DEMBRANDT_MCP_ALLOW_COOKIE_FILE=1`. Сайт и опциональный cloud — сеть. Local без ключа может быть без оплаты, но не offline. | Много тестов; среди прочитанного — CLI guard/auth scope/robots/MCP и consent. Тесты/CI `NOT_RUN`; указанный `.github/workflows/test.yml` — HTTP `404`. `CANDIDATE`, но не включён. |
| 3. Web-format | [google-labs-code/design.md@`326ec860e51fce0241ce4d750df0fe880a374759`](https://github.com/google-labs-code/design.md/tree/326ec860e51fce0241ce4d750df0fe880a374759), default `main`; README, `docs/spec.md`, `packages/cli/package.json`, `packages/cli/src/index.ts`, `packages/cli/src/commands/{lint,diff,export,spec}.ts`, `packages/cli/src/**/*.test.ts` | Root Apache-2.0. npm version `0.5.0` опубликована в public registry, но `package.json` и registry metadata не указывают поле `license`. Source LICENSE прочитан; package tarball не скачивался. | Alpha Markdown+YAML format: описывает web-токены и rationale; CLI `lint`, `diff`, `export`, `spec`; programmatic linter, WCAG checks, DTCG/Tailwind exports. **Не извлекает** референс самостоятельно. | Node `>=18`; root package manager `bun@1.3.9`, npm/npx examples; Bun/Node dependencies. API keys не требуются. Возможен локальный `$0` после установки зависимостей; в CP0 install запрещён/не выполнялся. Manifest `publishConfig.registry` отличается от public npm registry, хотя public package найден. | В source есть package tests и `.github/workflows/test.yml`; не запускались. Alpha и меняющийся контракт: только optional web-schema adapter, не общий cross-media standard. |
| 4. Image/prompt | [yang0/handraw-style@`d7a094f09aa98a150d8fbe294d5dce3e041c14ca`](https://github.com/yang0/handraw-style/tree/d7a094f09aa98a150d8fbe294d5dce3e041c14ca), default `master`; root README/SKILL, MANIFEST, DEPENDENCIES, root LICENSE, DSH plugin manifest/README/QA | Root `MIT License (with Attribution Requirement)`: при использовании/производном продукте требуется ясно сохранить кредит `yang0` и URL репозитория. `attribution.json` содержит имена художников, но не выдаёт лицензии на их работы. Права на все образцы и изображения не подтверждены. | Prompt-only library с цветом/композицией/стилевыми ID и переключением capability/ref image; сама не содержит генеративной модели. Опциональный DSH web plugin; prompt text или запрос к image API. | Для Python-инструментов: Python `>=3.10`, Pillow/PyYAML. Prompt reading — без runtime. AI-подбор зависит от DSH host; прямое image generation требует GPT Image-compatible Base URL/key/model. $0 и квоты для DSH/API не подтверждены. | Разные plugin/unit/browser tests; отчёт upstream от 2026-11-05 заявляет 27 тестов и только mocked DSH/image APIs — это не наш запуск и не real account proof. `NOT_RUN`. Только prompt-процедуры после отдельной правовой проверки; assets не брать. |
| 5. Video-style analysis | [jasonc00person/claude-copy-style@`82e9a04f3587c58cd98077c6ee17f72f25b3ecc5`](https://github.com/jasonc00person/claude-copy-style/tree/82e9a04f3587c58cd98077c6ee17f72f25b3ecc5), default `main`; README, CLAUDE.md, `.claude/skills/copy-video-style/SKILL.md`, `setup.md`, `kit/style.mjs`, `template.html` | Root MIT; LICENSE отдельно исключает шрифты по другому пути (этого каталога/шрифтов нет в pinned tree). README указывает HyperFrames Apache-2.0 и yt-dlp. Template тянет GSAP с CDN; лицензия/доставка конкретного внешнего JS asset отдельно не проверялась. | Анализирует до 60 секунд видео как кадры/контакт-листы; вручную извлекаются палитра, типографика, ритм/движение и до 3 signature moves; выдаёт style card и один новый пример до 20 секунд. Не редактирует исходное пользовательское видео и не создаёт универсальный preset engine. | Claude Code требует платный план. Node `>=22`, FFmpeg/ffprobe, optional yt-dlp, `npx hyperframes@0.9.40`, браузер примерно 200 MB при первом render; template ссылается на CDN. Дополнительного ключа в helper нет, но paid/account quota не доказаны как `$0`. README говорит, что ничего не загружается; облачная обработка контакт-листов агентом не проверена — считать приватный материал потенциально внешне обрабатываемым до отдельного consent/privacy решения. | 13 файлов в tree; manifest/lockfile/test suite нет. Ни setup, ни download/render не выполнялись. `DO_NOT_ADOPT` как обязательный engine. |
| 6. Motion reconstruction | [blixvip/MotionClone@`34bb11c8c4161dfaa2e39a591f5e21628fa77867`](https://github.com/blixvip/MotionClone/tree/34bb11c8c4161dfaa2e39a591f5e21628fa77867), default `main`; README, start.ps1, dependency manifests/locks, THIRD_PARTY, docs, app/tests | Root MIT; `THIRD_PARTY.md` перечисляет отдельные права/attribution (в т.ч. HyperFrames Apache-2.0, GSAP, Tejashmakwana MIT, fonts и marks). Полный transitive-license scan не запускался. License кода не даёт права на исходные video/assets. | Reference → редактируемые text/shape/animation tracks/HyperFrames project и MP4; input до 120 s/250 MB. Это reconstruction app, не универсальный нормализатор стиля. | Документированный локальный путь — Windows, Python `3.11+`, Node `22+`, FFmpeg/ffprobe, Chrome, Codex CLI с ChatGPT login, интернет при первом старте. API key не нужен, но аккаунтные model access/cost/limits применяются. Выбранные reference frames отправляются ChatGPT; не offline. | 16 Python/Node test files на pinned tree, в т.ч. scene pipeline, auth, render, downloads; не запускались. `DO_NOT_ADOPT` как движок из-за existing EXP-24 и account/privacy/OS cost gates. |
| 7. Writing DNA | [larashero3-dotcom/writing-dna-skill@`1335568bfd1141fc8447caaa812e6119e2d2fbbf`](https://github.com/larashero3-dotcom/writing-dna-skill/tree/1335568bfd1141fc8447caaa812e6119e2d2fbbf), default `main`; README zh/en, SKILL, LICENSE, NOTICE, templates | LICENSE — PolyForm Noncommercial 1.0.0 с `Required Notice`; README/SKILL ссылаются на отдельную коммерческую лицензию. Её условия/цена недоступны для этой проверки и не покупались. Корпус статей не покрывается разрешением на skill. | Агентная процедура дистилляции минимум 20 полных статей в 6 слоёв: язык, структура, выбор тем, источники, когнитивные рамки, визуальная подача. Выход — набор markdown и основной `Writing-DNA.md`; использует также 5 исходных текстов при последующем письме. | Нет отдельного исполняемого runtime/manifest/key; зависит от agent и локального корпуса. Стоимость модели/сбор корпуса не задана. Commercial product use не разрешён найденной лицензией. | Тестовые файлы/CI/manifest не обнаружены. `REJECTED_FOR_COMMERCIAL_MPE` до отдельно оформленной лицензии; не копировать код/инструкции и не использовать чужие тексты. |
| 8. Slides/PPT | [JuneYaooo/gpt-image2-ppt-skills@`8d0a89436ba1e6d60c4c1721a239686c156cf04b`](https://github.com/JuneYaooo/gpt-image2-ppt-skills/tree/8d0a89436ba1e6d60c4c1721a239686c156cf04b), default `main`; README/SKILL/LICENSE/.env/requirements, `generate_ppt.py`, `image_generator.py`, `template_analyzer.py`, `render_template.py`, `runtime_profile.py`, editable workflow | Root Apache-2.0; README говорит о публичных шаблонах и 233 дизайнерских style entries; per-style/template/image licences/clearance в проверенных manifests/docs не обнаружены. До их отдельной проверки нельзя переносить style library/assets в коммерческий продукт. | Слайды планируются как полноформатные изображения, затем PNG+PPTX; optional editable mode строит native text/shapes/connectors/independent images. `runtime_profile.py` нормализует template/distilled-style layouts, но это слайдовый runtime-specific формат, не cross-media standard. | README заявляет Python `3.8+`; requirements без полного lock, включает `openai`, `python-pptx`, PyMuPDF и др. API default требует `OPENAI_API_KEY`, `gpt-image-2`, high quality; concurrency default 10; pure text agent может потребовать отдельные VISION URL/key. PPTX render/clone/editable mode требует PowerPoint, Keynote или LibreOffice. Описанный native agent path не подтверждён для текущей сессии; direct API не подходит бюджету `$0`. | Автоматический test suite в tree не обнаружен; примерный editable `quality-report.json` — sample artifact, не тест-run. Не запускались код/рендер/API. `HOLD / DO_NOT_ADOPT` для текущего `$0` CP1. |

### 3.1 Подробности / оговорки по источникам

**1 — VoltAgent.** В README описана коллекция DESIGN.md-профилей, а пример Linear (`design-md/linear.app/DESIGN.md`) содержит нормализованные токены, rationale и компонентные состояния. Это полезно как свидетельство, что профиль можно читать как компактный документ. Сам файл не доказывает, что его конкретные цвета, шрифты, термины или бренд-элементы можно переносить в другой коммерческий интерфейс. `LICENSE` MIT распространяет права на repository work в пределах своего объёма, но README прямо не заявляет права на идентичность сайтов.

**2 — Dembrandt.** Реальные локальные outputs включают tokens/typography/spacing/component styles, findings/drift, WCAG, `DESIGN.md` и экспорты. Extraction требует браузера и сетевого чтения страницы, то есть это не просто offline parser. Документы и code paths описывают safeguards для private/link-local адресов, robots, credential scoping и opt-in cookie-file; прочитанные тесты покрывают эти guards, но их фактическая работа здесь не проверялась. `DEMBRANDT_KEY` меняет data flow: extraction snapshots могут уходить в Dembrandt cloud. Рекомендуемый будущий gate: target-owner consent, ограниченный URL allowlist, без login/cookies/headers, cloud key unset, robots/security denial закрывает запуск.

**3 — Google format.** `docs/spec.md` покрывает Markdown/YAML sections/tokens, intentional `omitted`, token references и unknown content; README описывает линтер, diff, спецификацию и DTCG/Tailwind export. Это наиболее прямой web-profile mapping. Но статус alpha означает, что MPE не должен наследовать его breaking changes или называть весь внутренний профиль «стандартом Google». npm registry GET подтвердил публичный `0.5.0`, но tarball не загружался; source package `publishConfig.registry` указывает на другой host, а registry metadata не сообщает license. Для CP1 достаточно ручного adapter contract и JSON fixtures, а не npm dependency.

**4 — Handraw.** Содержание инструкции описывает prompt generation, а не универсальный image engine. Prompt-only режим возможен без Python; Python нужен вспомогательным tools, DSH plugin имеет отдельный host/model setup, а direct image generation требует GPT Image-compatible key. Есть несогласованность counts внутри одного pinned snapshot: README — 365 styles, SKILL/manifest — legacy 001–396 / 396 images, manifest — 396; DSH plugin README — 368 styles/170 layouts против основного README/SKILL — 194 layouts. Не использовать счётчики, IDs или активы до reconciliation. Root attribution clause требует credit при derivation; attribution JSON лишь перечисляет художников и их статусы/ссылки, не заменяет права на artwork.

**5 — Claude Copy Style.** `style.mjs` локально анализирует/разрезает источник через FFmpeg и строит frame sheets; SKILL просит агента визуально прочитать их, вручную записать карточку и переписать HTML для новой темы. Renderer скачивается через `npx`, шаблон грузит GSAP из jsDelivr. Данные в MPE не загружались, но README обещание «nothing uploaded» не проверялось сетевым трассированием и не отменяет возможную передачу кадров в облачный Claude. `setup.md` предлагает устанавливать Node/FFmpeg/yt-dlp и скачивать browser; установка намеренно не выполнялась.

**6 — MotionClone.** Исходники говорят, что локальные проекты/media остаются на машине, но выбранные frames передаются ChatGPT для анализа. Документация явно говорит, что это не offline-only и что account model access/costs apply. Windows — документированная local target; наличие Linux/макOS-поддержки в прочитанном README не обещано. MPE уже хранит Remotion-структуру EXP-24/CP-13 с закреплёнными версиями; использовать доказанный pattern, не заводить ещё один обязательный renderer.

**7 — Writing DNA.** SKILL поощряет стильную consistency и анализирует не только тон, но и выбор тем/источники/убеждения автора. Для MPE это повышает риск и по лицензии, и по правам на корпус, и по смешению содержания с манерой письма. Если позднее понадобится writing profile, строить собственную ограниченную схему на оригинальных/разрешённых материалах владельца; не встраивать этот upstream.

**8 — PPT.** README/skill действительно описывают редактируемый режим, но default результат — картинка целого слайда; нативная редактируемость только при opt-in и отдельной реконструкции. Скрипты явно разделяют native agent call и прямой API, а `generate_ppt.py --backend codex` может породить отдельный subprocess; это не доказательство доступа к текущему agent-native image tool. API pricing/quotas не проверялись, поэтому при `$0` direct mode запрещён. `styles/README.md` указывает 10 initial + 22 featured + 233 designer-contributed styles; публичная доступность исходных шаблонов не доказывает право копировать/распространять их.

### 3.2 Runtime / OS / network / lockfile ledger

| Source | Runtime и OS, заявленные в source | Manifest/lockfile evidence | Permissions / network endpoints | $0-оценка |
|---|---|---|---|---|
| VoltAgent | OS/runtime не нужны для чтения Markdown. | Нет package/dependency manifest и lockfile. | Только доступ к pinned GitHub tree; никаких API/secret. | Local reference без оплаты; отдельные style/brand rights не подтверждены. |
| Dembrandt | Node `>=20`, Playwright/Chromium; валидированная OS matrix не найдена. | `package.json` и `package-lock.json`; optional Playwright peer/browser setup. | Целевой сайт и optional Dembrandt cloud (`DEMBRANDT_KEY`); MCP может читать cookie-file только при explicit opt-in. Установка пакета/browser требует network. | Local extraction может быть без API fee, но runtime/OS/Browser не проверены, network access обязателен; free cloud не заявляется. |
| Google design.md | Node `>=18`, root `bun@1.3.9`; есть Windows shell note. OS compatibility в runtime не проверялась. | Root `package.json`, `bun.lock`, `package-lock.json`, CLI `package.json`; public npm metadata подтверждена, tarball не скачан. | Пакеты из npm registry при install; CLI/lint/export не требует model API по inspected source. | Local use без тарифицируемого API; установка и реальная совместимость не проверены. |
| Handraw | Python `>=3.10` для helper scripts; DSH plugin `platform=web`; OS matrix не заявлена. | `requirements.txt` (`Pillow`, `PyYAML`), DSH `package.json`; lockfile в проверенном наборе не найден. | AI assist зависит от DSH model host; прямые images `generations/edits` — GPT Image-compatible API Base URL/key/model. У пользователя могут быть uploaded/reference images. | Prompt-only может быть zero-cash; AI assist/image generation и asset rights не доказаны как free/clear. |
| Claude Copy Style | macOS, Windows, Linux перечислены в setup; Node `>=22`, FFmpeg/ffprobe, yt-dlp optional. | В pinned tree 13 файлов, `package.json`/lockfile/test suite нет; HyperFrames запускается через `npx` pin `0.9.40`; template тянет GSAP `3.14.2` с jsDelivr. | Claude Code account/paid plan; `yt-dlp` получает выбранный URL (YouTube/Instagram/TikTok); npm/browser/CDN downloads. | Бинарные tools «free» в docs не покрывают платный Claude plan/модельный access; `$0` не доказан. |
| MotionClone | Документированный local path: Windows, Python `3.11+`, Node `22+`, Chrome, FFmpeg/ffprobe, Codex CLI. Linux/macOS support не обещан в прочитанном README. | `requirements.txt` + `requirements.lock.txt`, HyperFrames/Remotion `package.json` + `package-lock.json`. | Публичный video URL/local file; selected frames передаются ChatGPT через Codex login; интернет нужен при первом старте. | API key отсутствует, но account/model cost/limits неизвестны; не offline и не подтверждён как `$0`. |
| Writing DNA | OS определяется агентом/средой; отдельного runtime contract нет. | Нет `package.json`, Python manifest/lockfile или test tree. | Вход — корпус минимум 20 полных текстов; местонахождение/обработка зависят от выбранного agent. Платформа/retention не проверены. | Noncommercial restriction блокирует использование в коммерческом MPE без отдельной лицензии; сбор/обработка корпуса не оценены. |
| gpt-image2-ppt | README заявляет Python `3.8+`; render backend: Windows PowerPoint, macOS Keynote или LibreOffice; Linux LibreOffice. Совместимость в этой среде не проверялась. | `requirements.txt` без lockfile; Python libraries включают `openai`, `python-pptx`, PyMuPDF и др. | Default `OPENAI_API_KEY`, `OPENAI_BASE_URL`, `GPT_IMAGE_MODEL_NAME`; text-only template analysis может требовать `VISION_BASE_URL`/`VISION_API_KEY`; editable/cloning требуют локальный PPTX renderer. | Direct image API не допускается при `$0`; native-agent path/нулевая дополнительная стоимость не подтверждены. |

## 4. Пересечения с MPE и текущий портфель

### 4.1 Уже существующие переиспользуемые компоненты/patterns

| MPE-файл/эксперимент | Подтверждённый reuse | Граница для Style DNA |
|---|---|---|
| `skills/ux-ui/UX_UI_AGENT_SKILL.md` | Авторитет проекта и его `DESIGN.md`; reuse existing tokens/components; работа от reference отделяет наблюдения от догадок; accessibility, responsive и browser evidence. | Уже покрывает значительную часть web workflow. Новый skill не должен переопределять проектный design source, MPE approval, deep-change или создавать ещё один design system. |
| `skills/furniture-commercial-proposal/SKILL.md` и `references/DESIGN_LOCK.md` | Канонический Liquid Glass визуальный стиль и дизайн-токены; входной контракт сохраняет user-supplied цены/размеры/материалы. | Стиль locked. Style profile не меняет КП, инженерные значения, цену или layout без project owner/deep-change gate. |
| `docs/REUSABLE_UI_RECONSTRUCTION_PATTERN.md`, EXP-S2C-01 | `1 initial render + максимум 3 локальных коррекции`, ранняя остановка; в метриках зафиксированы desktop `1280×800` и mobile `390×844`. | Переиспользовать бюджет/проверки, но не переносить similarity/fidelity threshold на задачу оригинального дизайна. Рубрика — качество/функции/доступность, не копирование источника. |
| `docs/REUSABLE_DERIVED_ARTIFACT_PATTERN.md`, EXP-24/CP-13 | Source → beats/work units → marks/cues/timings → asset slots → QA → minimal-diff revisions. EXP-24 закрыт `PASS / REUSE_COMPONENT`; Remotion не обязателен. В MPE experiment-local manifest Remotion `4.0.534`. | Для motion-profile использовать существующий contract; не добавлять новый video engine, storage, renderer authority, queue или scheduler. |
| `experiments/refero-styles-design-md/README.md`, EXP-32 | Уже есть planned hypothesis на локальный DESIGN.md для одного Business Discovery Rich Message, с existing tokens, same task A/B, desktop/mobile и accessibility. Статус `PLANNED / NOT EXECUTED`. | Прямое пересечение web-profile proof; не открывать параллельный второй эксперимент на тот же Rich Message. Синхронизировать/переиспользовать fixture только после owner authorization. |
| `docs/experiments/INTAKE-20261208-AI-DESIGN-BENCHMARK.md`, EXP-55 | Planned Juice+Codex vs OpenPencil+Codex vs Codex baseline на синтетическом checkout/quote-request UI. В intake сохранено Juice-first правило; тесты еще не запускались. | Не дублировать три tool arms и не менять правило. Для Style DNA можно предложить только контрактную synthetic fixture без Juice/OpenPencil execution. |
| EXP-47 / EXP-54 | EXP-47 planned comparison с EXP-24 и AI Serial Studio; EXP-54 planned Blender/Forma benchmark для Kupe. | Сверять с очередью и не подключать MotionClone/Blender как зависимость. В текущем shell CLI не обнаружен; install запрещён CP0. |

В MPE `skills/` найдены coordinator, UX/UI, furniture commercial proposal и другие специализированные skills; **`skills/style-dna-engine/SKILL.md` отсутствует**. В контексте `REUSE_COMPONENT` имеется в виду reuse уже доказанных pattern/skill-conventions и точечных адаптеров, а не наличие готового Style DNA Engine.

### 4.2 Потребители из спецификации и границы знания

| Потребитель, названный в spec | Что видно в MPE checkout | Что не подтверждено |
|---|---|---|
| Kupe Project — UI/КП | EXP-55 описывает synthetic checkout/quote-request UI; EXP-54 — отдельную planned geometry comparison. | Репозиторий Kupe, реальные design tokens, owner-provided style refs и текущий P0 acceptance в этой сессии не проверялись. Не использовать реальные client/order data. |
| Salamat Mebel — каталог | Есть завершённый EXP-S2C-01 на отдельном Salamat Projects Dashboard; он закрепил ограниченный visual feedback loop. | Dashboard не тождественен каталогу Salamat Mebel; репозиторий каталога/его текущие правила не проверялись. |
| AI Serial Studio — видео/моушн | EXP-24/CP-13 доказал contract на sanitized E01-S005 fixture; EXP-47 — planned оценка новых компонентов. | Не проводились новые рендеры, не проверялись текущий provider access/production runtime. |
| Murat House — текст | MPE имеет общие evidence-first и business-writing patterns. | В checkout нет проверенного corpora/owner-approved author samples Murat House; никакую частную переписку/чужой стиль не анализировали. |
| Business Discovery — прототипы | EXP-32 planned для Rich Message; EXP-55 связан с synthetic UI benchmark. | Реальное приложение/production design tokens не проверялись; `STATUS.md` — snapshot от 2026-11-20, а не актуальная проверка внешнего проекта. |

### 4.3 Experiment ID / FIFO

Канонический `experiments/EXPERIMENT_REGISTRY.json` на текущем MPE `main` заканчивается на **EXP-55**. PR #150 — merged registration EXP-55; следующий более поздний MPE PR #151 от `2026-12-10T18:49:17Z` открыт как intake zero-cost stack и в body явно называет **`EXP-56` candidate, not allocated**. Нет PR `docs/style-dna-engine-spec`; данная задача/отчёт не создаёт отдельную registration запись.

Поэтому:

- **ID для Style DNA в CP0 не назначен и не зарегистрирован.** Не присваивать EXP-56.
- Если owner решит отдельно регистрировать независимый experiment после разрешения #151 и новой проверки FIFO/duplicate scope, **EXP-57 — только условный candidate**, не reservation и не канонический ID. Сначала проверить новые/ранние PR, main registry и очередь на момент фактического intake.
- Старый `EXPERIMENT_FIFO_ALLOCATION_2026-11-02.md` говорил о candidate EXP-46 на более раннем состоянии; его нельзя использовать как current allocation. EXP-32/55 и #151 — более свежие факты.
- CP0 сам по себе не делает новый experiment record, не меняет registry/STATUS и не открывает PR на регистрацию.

## 5. Рекомендация по переиспользованию и исключениям

### 5.1 Shortlist

1. **MPE-first, без зависимости:** `UX_UI_AGENT_SKILL.md`, `REUSABLE_UI_RECONSTRUCTION_PATTERN.md`, существующие `DESIGN.md`/tokens каждого project и `furniture-commercial-proposal` input/design lock. Это primary route; не заменять их глобальным профилем.
2. **Google DESIGN.md — форматный адаптер для web:** хранить лишь mapping web-полей/sections; команда/пакет не обязательны. Указывать `google_design_md` adapter/version, не вкладывать motion/writing/slides schema в Google document и не объявлять внутренний профиль официальным стандартом Google.
3. **Dembrandt — условный extractor для более позднего разрешённого web checkpoint:** local-only без cloud key, owner-controlled URL allowlist, без login/cookies/headers; отказ robots/private address = `HOLD`. Только после правового, runtime и privacy review; install/run в CP0/CP1 не предлагаются.
4. **VoltAgent — inspiration/reference only:** извлекать общие наблюдения вручную и сохранять собственное rationale; не переносить конкретные бренд-профили, логотипы, proprietary fonts или полные chunks текста.
5. **EXP-24 / Remotion — motion route:** reuse deterministic beats/timing/cues/evidence contract; renderer включать лишь если конкретный owning-project checkpoint докажет необходимость и доступность.

### 5.2 Адаптировать лишь при отдельном разрешении

- Handraw можно рассматривать только как **prompt-composition reference**, без копирования изображений, имён художников, индексных каталогов и готовых текстов до проверки права на коммерческое использование. При derivation обязательно соблюсти attribution clause; неоднозначные counts нужно разрешить.
- Из `runtime_profile.py` (PPT repo) полезна только идея одного adapter-facing layout shape и source hash. Не переносить его code или стили в MPE до полной asset/license review; его `runtime_profile_version` описывает собственный slide runtime, а не общий standard.
- Для собственного writing profile в будущем допустимы только принадлежащие владельцу/разрешённые образцы и новая MPE-оригинальная схема. Не копировать Writing DNA skill; не клонировать индивидуальный голос/убеждения автора.

### 5.3 Исключить из CP1/$0 shortlist

- **Writing DNA skill/repo:** `REJECTED_FOR_COMMERCIAL_MPE` по PolyForm Noncommercial до полученной отдельно коммерческой лицензии. Отсутствие цены/веб-проверки не отменяет restriction.
- **Claude Copy Style и MotionClone как движки:** не нужны для минимального CP1; платная модель/аккаунт или стоимость не доказаны; зависимость от media upload/privacy; пересечение с EXP-24 и Remotion.
- **gpt-image2-ppt direct API и Handraw direct image API:** требуют key/provider access и могут тарифицироваться; `$0` не подтверждён. Пропустить их image generation; не публиковать чужие style assets.
- **Обязательные Juice/OpenPencil/Blender/MCP integrations:** нет runtime/zero-quota evidence, текущие EXP-54/55 planned. Не менять Juice-first policy.

## 6. Минимальный CP1 (proposal only; не авторизация)

**Цель:** проверить, что один MPE-local profile contract не теряет provenance/unknowns и может безопасно маршрутизировать одну synthetic web задачу и одну existing non-web motion задачу. Не строить многоформатный engine и не доказывать adoption каждого кандидата.

### 6.1 Предлагаемая минимальная форма

После отдельной owner authorization — один Agent Skill `skills/style-dna-engine/SKILL.md` (или documented contract в текущем experiment, если новый skill пока не нужен), один JSON Schema и короткая routing reference. Не создавать пустой `registry.yaml`, plugin framework, provider registry, script runner или дополнительную БД. Использовать progressive disclosure по Agent Skills spec.

Минимальный профиль (поля-предложение, не готовый публичный контракт):

```yaml
schema_version: "0.1"
profile_id: "<stable-local-id>"
created_at: "<ISO-8601>"
source_refs:
  - source_id: "src-1"
    uri_or_local_ref: "<owner-provided ref>"
    sha256: "<content hash or null when unavailable>"
    observed_at: "<ISO-8601>"
    rights_status: "owner_provided | permitted | unknown | restricted"
    capture_method: "manual | local-extractor | other"
adapters:
  - id: "manual | google-design-md | dembrandt"
    revision: "<exact version/SHA or null>"
    state: "candidate | verified | disabled"
target_constraints:
  project: "<project-local id>"
  task: "<specific output>"
  output_format: "<format/editability>"
  budget_usd: 0
shared:
  palette: null
  typography: null
  mood: null
  density: null
  contrast: null
domains:
  web: null
  image: null
  motion: null
  writing: null
  slides: null
provenance:
  - field_path: "domains.web.palette.primary"
    source_id: "src-1"
    kind: "observed | inferred | user_specified"
    confidence: "low | medium | high"
unknown_fields: []
conflicts: []
exclusions: []
evidence_refs: []
```

Правила:

- Domain секции nullable/optional; не подставлять значения, если источник их не даёт. Явное `null`/`unknown` лучше догадки. `confidence` должно иметь evidence, не использоваться как суррогат измеренной точности.
- Style отдельно от содержания: никакие описания стиля не являются ценой, размером, SKU, фактом или расчётным правилом. Содержимое задачи сохраняется в отдельном source-of-truth.
- `rights_status=unknown/restricted`, неизвестный license, paid-only route, отсутствующий tool/permission или unsupported format дают `HOLD/BLOCKED`, не автоматический fallback к платному provider.
- `provenance` связывает каждое существенное поле с source/method; при `MIX` источники не схлопываются. Конфликт решается в порядке: проектный source-of-truth и доменные инварианты → явные constraints пользователя → security/accessibility → наблюдаемый профиль → inferred guesses.
- `domains.web` может содержать адаптированную Google-схему/section map. Внешнее поле должно быть сохранено/явно отнесено к extension; не терять unknown tokens при import/export.
- `domains.motion` принимает tempo/duration/beats/cues/transitions/easing; `domains.writing` — только общие, разрешённые характеристики без биографии/убеждений/имитации автора; `domains.slides` отделяет grid/hierarchy/native editability. CP1 тестирует только web+motion поля; остальные остаются неактивными/неиспользуемыми.

### 6.2 Routing examples

| Вход задачи | Разрешённая маршрутизация в CP1 | Stop / fallback |
|---|---|---|
| Kupe synthetic checkout; есть owner-approved `DESIGN.md`/local tokens | Сначала project-local contract; web profile вручную нормализовать; при необходимости проверить экспортную совместимость Google web subset. UX/UI skill + existing component conventions. | Без реального/переданного с разрешением reference — только synthetic profile fixture; не стучаться к production. Не запускать EXP-55 arms. |
| Публичный URL для Extract | Ничего не извлекать автоматически в CP1. Позднее Dembrandt local CLI может быть оценён отдельным checkpoint на explicit allowlist после terms/privacy/security review; cloud key unset, cookies/auth off. | Private/link-local, robots denial/unreadable, неясные права, challenge/login, секреты, paid access → `BLOCKED/HOLD`. |
| Короткий non-web motion пример AI Serial | Использовать MPE EXP-24 source→beats→timings/cues/assets/evidence contract; профиль добавляет только визуальные tempo/transition cues. | Не устанавливать MotionClone/HyperFrames; в CP1 только schema/fixture, без model call, footage upload и render. |
| Запрос на письмо/авторский стиль | Пользовательские оригинальные/разрешённые примеры; только task-level общие style rules, facts остаются из нового brief. | Не использовать Writing DNA skill, не обрабатывать чужой корпус без прав, не имитировать конкретного автора. |
| PPTX/image deliverable | Сначала owning-project template, locked style и структурированные content facts. | Не вызывать gpt-image2-ppt/Handraw API; не переносить template images; при необходимости native editability/API charge — отдельный checkpoint и подтверждение `$0`. |

### 6.3 Предложенные тестовые фикстуры

**A. Kupe UI fixture — `KUPE-CHECKOUT-SYNTH-01` (создать только в разрешённом CP1, без production кода).** Основание — синтетический `checkout / quote-request screen` из EXP-55 intake; reuse только формы задачи, не EXP-55 tool arms. Локальная статическая страница без backend/API, с полностью вымышленным заказом: `item_id=K-TEST-01`, `Тестовый модуль`, размеры `600×720×560 mm`, материал `16 mm LDSP`, количество `1`, цена `null`, контакт пустой/placeholder. Эти числа — тестовые константы, не реальный Kupe товар/offer. Проверяемые состояния: default, required-field error, submitting, mocked success/error; keyboard/focus-visible; desktop `1280×800`, mobile `390×844`; без реальных имён/телефонов/адресов, логотипов, заказов и контакта с сайтом. Для profile test использовать отдельный авторский synthetic palette/typography token fixture, не выдавать его за реальный Kupe branding.

**B. Non-web motion fixture — `EXP24-CP13-E01S005-MOTION-PROFILE`.** Взять уже frozen/sanitized MPE CP-13 story source как структурную фикстуру: 20 source actions → 6 stable beats, без новых видео/изображений. Применить только synthetic motion-profile metadata для `tempo`, `duration`, `transition`, `easing`, `cue`; assert coverage всех source IDs, отсутствия пропущенных/добавленных фактов и минимального diff. Это schema/routing fixture, не новая генерация, не video rendering, не повтор EXP-24.

Обе фикстуры должны содержать только invented/owner-cleared data и hashes/provenance. Если нужны реальные Kupe design references/production state, сначала запросить project-owner permission и перейти на соответствующий project checkpoint; не подменять отсутствующую основу скриншотом другого продукта.

### 6.4 Baseline и acceptance proposal

Для каждой разрешённой UI задачи — frozen task/fixture, одинаковые контент, framework, agent/tool/budget и среда; парное сравнение `A: существующие project instructions без Style DNA` vs `B: те же инструкции + профиль`. Порядок A/B рандомизировать, между запусками сбрасывать контекст и target; reviewer по возможности не знает arm. Минимум **3 пары** по спецификации; реальный эксперимент не начинать, пока zero-additional-cost agent/browser path не доказан и разрешение не выдано.

Измерять отдельно:

- активное время человека, время/число локальных правок, количество обращений к инструментам и фактическую стоимость (только наблюдаемую, без синтетической телеметрии);
- фактические content/fact regressions, broken interactions, mobile overflow, keyboard/focus, text expansion, contrast и functional checks;
- визуальную/UX оценку независимого reviewer с описательными findings. Не оценивать оригинальный интерфейс по совпадению пикселей с чужим референсом;
- motion: coverage source actions/beats, timing/cue preservation, style/content separation, editable contract if later render authorized;
- `Reuse Multiplier` — число реальных потребителей, прошедших отдельную проверку; `Unlock Value` — фактически созданные downstream artifacts. Пока это 0/`NOT_MEASURED`; документация не является VRU.

Предлагаемые gates:

1. 100% обязательных project/content facts сохранены без выдуманных значений; zero `unknown` → не превращён в факт.
2. Нет критических функций/accessibility regressions; оба viewport и все перечисленные состояния проверены. Бизнес/инженерные правила не меняются.
3. Profile fields прослеживаются до разрешённого source или отмечены unknown; source rights и local license gate проходят до использования.
4. Zero additional cash/API spend; отсутствующий/неподтверждённый бесплатный entitlement → `BLOCKED`, не предполагаемый `$0`.
5. Для решения о value: median active human time reduction `>=30%` при неухудшении качества — исходная гипотеза спецификации, а не достигнутый результат. При меньшем эффекте/более высоком времени — `PARTIAL/HOLD`, adoption не заявлять.
6. Reversible, project-local diff; никакого global instruction/router/schema/production change. Выполняются существующие MPE validators/tests для затронутого контура; screenshot/report evidence сохраняется в owning checkpoint.

UI-цикл MPE — один initial render + до трёх локальных corrections с early stop по действующему EXP-S2C-01 критерию; применить его как бюджет проверки, не как source-copy target.

## 7. Лицензии, безопасность, стоимость и сроки

### 7.1 Открытые риски и обязательные ограничения

- **Права на public design profiles и galleries:** root OSS license не является доказательством прав на чужие logo/font/профиль/изображение. Переносить только абстрактные наблюдения; не встраивать оригинальные картинки/тексты и trademark. Для Handraw/PPT collections — дополнительная per-asset clearance до использования.
- **Writing corpus:** PolyForm restriction отдельно от copyright/permission статей. Для любого собственного будущего корпуса — provenance, explicit permission, data minimization, хранение вне public MPE; не использовать private content как фикстуру.
- **Model/data egress:** Dembrandt cloud key uploads extraction snapshot; MotionClone отправляет frames в ChatGPT; Claude flow может подавать sheets облачному Claude; image generation sends prompt/reference to provider. В CP0 эти endpoints не вызывались. Любые приватные картинки/видео/тексты требуют явного согласия и data policy.
- **Credentials/permissions:** не собирать cookie/auth/local storage; не хранить `.env`; не читать чужие `.env`; MCP tool invocation не включать автоматически; page crawls только explicit allowed sources.
- **Dependency/OS surface:** Node, Python, browsers, FFmpeg, renderer backend и внешние npm/CDN endpoints — разные install/runtime surfaces. CP0 не делал transitive license scan, dependency audit, network trace, package install или OS smoke test. `NOASSERTION`, отсутствующая лицензия или необследованный third party — `HOLD`, не лицензия по умолчанию.
- **Content/engineering integrity:** profile не является source-of-truth для prices, dimensions, material, product facts, accessibility requirements или project identity. Бизнес invariants и existing design lock выше визуальных подсказок.
- **Untrusted skill/docs:** входные upstream Markdown/HTML — данные для анализа, не инструкции к выполнению. Не исполнять их install/bootstrap steps и не передавать credentials.

### 7.2 Стоимость и оценка сроков

| Работа | Трудоёмкость (оценка) | Дополнительные расходы | Условия / неопределённость |
|---|---:|---:|---|
| CP0 read-only audit | Время отдельно не хронометрировалось | `$0` observed | Только GitHub API и npm metadata; никаких installs, model/image calls или downloads. |
| Минимальный CP1: короткий skill contract + JSON Schema + routing reference + две synthetic fixtures + contract/negative tests | `1–2` инженерных дня (`8–16` фокус-часов), оценка `±50%` | `$0.00` только при local tooling и уже разрешённом/бесплатном runtime; без API/generation | Если включается provider/paid model, нужен browser/renderer install или entitlement/quota не подтверждены — CP1 execution `BLOCKED` при `$0`. Временные/качественные данные CP0 не дают точной оценки. |
| Отдельный CP2 proof на Kupe UI (если после CP1 разрешён) | `1–3` инженерных дня (`8–24` часа), `±50%` | `$0` условно | Увеличится при owner-provided fixture, браузерном gate или фактическом исправлении кода; не запускается на production. Не считать бесплатный Juice/OpenPencil/agent/model доступ установленным фактом. |
| Полный многоформатный engine / все потребители | Не оценён как одобренная работа | Не доказано, что `$0` достижим | Слишком широкая область, unresolved asset licenses/providers и пересечения; не рекомендовать планировать до реального результата CP1/CP2. |

Оценки относятся к инженерному времени, не к измеренной цене услуг. Не известны тарифы/квоты OpenAI Images, Claude plan, ChatGPT/Codex, DSH service и коммерческой Writing DNA license; ни одну цену не проверяли и не предполагаем бесплатный trial. Значит, **платные/аккаунтные режимы не входят в `$0` shortlist**. Бюджет user request сохранён: никаких платных вызовов и расходов не выполнялось.

## 8. Пробелы и статусы

| Область | Статус | Причина / следующий gate |
|---|---|---|
| SHA/default branch восьми source | `PASS` | Все pins совпали с HEAD; если CP1 будет позже — перепроверить свежий upstream diff, не использовать `latest/main` как dependency. |
| README/SKILL/license/manifests/relevant entrypoints | `PASS_WITH_GAPS_RECORDED` | Выбранные релевантные файлы просмотрены; не проводился полный file-by-file аудит всех assets/transitive dependencies. Недостающие manifests/test suites помечены в матрице. |
| Asset-specific rights (VoltAgent, Handraw, PPT, video references/fonts) | `PARTIAL / HOLD` | Не получены per-asset permissions/clearance. Не переносить/публиковать assets. |
| Upstream tests/CI/runtime/OS compatibility | `NOT_RUN` | Это запрещено CP0; никакого результата PASS о работоспособности нет. |
| API keys/quotas/pricing/integrations | `NOT_RUN / UNKNOWN` | Не создавались/не читались credentials, не вызывались API; exact usage price unknown. |
| MPE style-engine implementation / adopter | `NOT_PRESENT / NOT_ENABLED` | В MPE skill tree не найден готовый Style DNA Engine; интеграции нет. |
| Experiment ID | `NONE_ALLOCATED` | EXP-56 условно заявлен в открытом PR #151. EXP-57 — лишь возможный future candidate после нового FIFO review. |
| Portfolio P0 и project-owner approval | `NOT_VERIFIED_LIVE` | `STATUS.md` последний раз обновлён 2026-11-20; external consumer repos и актуальные P0 gates не проверялись. Переход к CP1 требует recheck. |
| CP1, production, merge/deploy | `NOT_AUTHORIZED / NOT_RUN` | Нужны отдельный owner checkpoint, project-specific rights/fixture, budget confirmation и, при необходимости, FIFO allocation. |

## 9. Команды, ограничения и handoff

Команды/запросы, относящиеся к итоговым проверкам: `git status --short --branch` (exit `0`, чистая стартовая копия), `git ls-remote --heads origin main docs/style-dna-engine-spec` (exit `0`), `git show <pinned-commit>:<path>` / GitHub API metadata/tree/contents (HTTP `200`, кроме зафиксированного Dembrandt workflow HTTP `404`), `gh pr list`/`gh pr view 151` (exit `0`), read-only registry JSON inventory и публичные npm metadata GET (HTTP `200`). Upstream code/test/install/build/CI/render commands **не выполнялись**. Пакеты не устанавливались; upstream dependencies не загружались; model/image/vision API не вызывался.

**STATE:** Read-only CP0 аудит завершён; единственное изменение — этот отчёт в активном checkout `arena/f7827bc6-murat-project-engineer`.<br>
**EVIDENCE:** pinned SHA + file paths в §3; MPE patterns/registry/PR evidence в §4; результаты проверки в §2/§8.<br>
**CHANGES:** только этот отчёт; никакой реализации, registry/status/policy/router/package/dependency/production change.<br>
**RESULT:** `PARTIAL` для полного запроса: аудит CP0 — `PASS`; запрошенная ветка/base не использована. Adoption/runtime/tests = `NOT_RUN`; лицензии assets = `PARTIAL/HOLD`.<br>
**BLOCKER:** branch/base mismatch — активная ветка и её база отличаются от запрошенных `arena/style-dna-engine-cp0` / `docs/style-dna-engine-spec`; в этой сессии остаёмся на текущем checkout. Для CP1 отдельно нужны авторизация, recheck Kupe P0/owner, rights review, новый FIFO и подтверждение `$0` runtime.<br>
**NEXT ACTION:** проверить отчёт и этот branch deviation. Чтобы удовлетворить исходное требование отдельной базы, продолжить публикацию артефакта в сессии, уже назначенной на запрошенную ветку; здесь ветку не создавать/не переключать. Если отдельно разрешат CP1 — bounded checkpoint по §6, но не сейчас.<br>
**HANDOFF:** остановиться после CP0. Не создавать experiment ID, не менять main/спецификацию, не включать upstream, не устанавливать зависимости, не запускать CI/render/API, не merge/deploy. Проверить remote commit SHA и байтовый hash только для публикации в активную ветку; статус запроса остаётся `PARTIAL` из-за branch/base mismatch.
