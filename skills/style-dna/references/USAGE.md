# Project-local use

From the MPE root ask the agent to read skills/style-dna/SKILL.md explicitly.
For optional discovery expose that whole directory as style-dna under one project
directory below, keeping references and examples together. Use a project-local copy
only in an authorized checkout. Keep the original MPE root available for linked rules.
Check discovery in a fresh session and request a read-only example. If unavailable,
supply the entry path explicitly. Remove only the added copy to disconnect.

- [Codex](https://developers.openai.com/codex/skills/) — .agents/skills/
- [Claude Code](https://code.claude.com/docs/en/skills) — .claude/skills/
- [OpenCode](https://opencode.ai/docs/skills/) — .opencode/skills/
- [Agent Skills](https://agentskills.io/specification) — select the client's documented project skill root.

Documentation and static format checks only. No host installation or live discovery tested.

Example prompts with paths relative to this skill directory

- VERIFY examples/web-profile.json against the supplied DESIGN.md. List evidence gaps. Do not edit.
- COMBINE examples/web-profile.json and examples/motion-profile.json for analysis only.
  Web owns palette and animation owns tempo. Preserve unknowns and report scope conflicts.
- EXTRACT from supplied notes only. Rights unknown. Return restricted analysis without saving.
