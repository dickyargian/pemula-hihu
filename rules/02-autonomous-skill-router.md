# Autonomous Skill Discovery & Dynamic Execution Protocol

## 1. Universal Skill Lookup Mandate
Whenever encountering any specialized task, domain workflow, or procedural request:
1. **Auto-Discovery**: The agent MUST NOT guess or assume procedural steps. Check if a relevant skill exists:
   - Run `skill-router search "<task keywords>"` to discover both active and vaulted skills.
2. **Immediate Activation (Progressive Disclosure)**:
   - For vaulted skills: inspect instructions immediately via `skill-router read <skill-id>` or activate into current session via `skill-router load <skill-id>`.
   - For active skills: read `file:///.../SKILL.md` using `view_file`.
3. **Execution Compliance**: Follow the workflows, checklists, and guardrails defined in the activated `SKILL.md`.
4. **Context Hygiene**: When a vaulted skill is no longer needed, run `skill-router unload <skill-id>` to keep the context window and token budget lean.

## 2. Mandatory Core Foundation Skills
Regardless of domain, two skills are permanently active and mandatory across all workspaces:
1. **`/subagent-driven-development`**: Required for executing all multi-task implementation plans via parallel subagents (up to 20 child agents in parallel).
2. **`/antislop`**: Required for all code generation, UI/UX styling, documentation, and copywriting to filter generic AI slop.

## 3. Global Skill Ecosystem (`skills` CLI)
To discover or install third-party community skills from [skills.sh](https://skills.sh):
- Search: `npx skills find "<query>"`
- Add to project: `npx skills add <owner/repo>`
