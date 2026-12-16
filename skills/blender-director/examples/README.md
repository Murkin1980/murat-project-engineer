# Synthetic contract fixtures

`smoke_job.json` and `preview_job.json` are valid schema examples for the procedural two-placeholder test scene. They contain no external assets and do not represent any real project or character.

`manifest_prepared_fixture.json` is a `PREPARED` manifest shape with all host measurements/version checks explicitly unknown. The fixed timestamps are illustrative fixture values, not a measured run.

`handoff_proposed_fixture.json` is deliberately `PROPOSED_NOT_VALIDATED`, contains no frame files, and makes no Blender/Wan/VACE/Kaggle compatibility claim. Its `source_contract_sha256` is the hash of the bundled `smoke_job.json` example and must be regenerated if that example changes.

`production_locked.json` is a negative fixture: its 1920×1080/24 FPS settings match the requested profile, but its gate is disabled and it must be rejected by both JSON Schema and semantic preflight. It is not an executable production job. A valid production job requires a real local benchmark, its SHA-256, an approval ID, and the launcher's separate opt-in.

No render images or videos are included because none has been run.
