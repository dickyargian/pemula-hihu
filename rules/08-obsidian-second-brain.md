# Obsidian Second Brain & Knowledge Graph Protocol

## 1. Vault Location & Standard Hierarchy
The persistent shared knowledge base between the user and AI agent is located at:
`%USERPROFILE%\ObsidianVault`

The vault enforces the **PARA + LLM Wiki** structure:
- `00-Index/Home.md`: Master Map of Content (MOC) and system dashboard.
- `01-Projects/`: Project specifications, PRDs, roadmaps, and active feature trackers.
- `02-Deep-Research/`: Academic research syntheses, arXiv/OpenAlex summaries, and literature matrices.
- `03-Architecture/`: System designs, API specs, database models, and ADRs (Architecture Decision Records).
- `04-AI-Learnings/`: Reusable patterns, bug remediation playbooks, and negative constraints.
- `05-Daily-Logs/`: Automated chronological session logs (`YYYY-MM-DD.md`).

---

## 2. Autonomous Knowledge Synchronization Mandate
1. **Context Retrieval**:
   - Before designing major features or investigating unfamiliar domains, query the vault for existing user notes or past solutions using:
     `obsidian-bridge search "<keywords>"`
2. **Persistent Milestone Logging**:
   - Upon completing any multi-step task, architectural refactor, or deep research, record a structured note or append to the daily activity log:
     `obsidian-bridge log "<task completion summary>"`
3. **Graph Density & Bidirectional Linking**:
   - When creating or updating notes, always interconnect related concepts using Obsidian wikilinks: `[[Category/Note-Title]]` or `[[Note-Title]]`.
   - Maintain a zero-broken-link standard verified by `obsidian-bridge audit-graph`.
