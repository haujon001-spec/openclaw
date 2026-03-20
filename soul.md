# soul.md — Universal Project Constitution (OpenClaw)
**Author:** John Hau
**Purpose:** Universal rules, structure, naming conventions, QA requirements, security policies, VS Code templates, and automation scripts for OpenClaw agent infrastructure.
**Scope:** Applies to all agent gateway, memory integration, and task coordination code.
**Created:** 2026-03-17

---

## 1. Universal Folder Structure

```
/OpenClaw (project root)
  soul.md
  /data_raw            ← raw agent logs, task definitions
  /data_processed      ← indexed tasks, execution history
  /etl                 ← agent task processing scripts
  /models              ← trained decision models, agent personas
  /dashboards          ← agent activity and performance dashboards
  /reports_html        ← agent execution reports
  /qa                  ← agent test cases, execution validation
  /scripts             ← gateway helpers, automation
  /logs                ← agent logs (gitignored)
  /config              ← agent configurations, prompts
  /docs                ← documentation
    /docs/setup        ← agent setup and deployment guides
    /docs/guides       ← agent prompts and behavior runbooks
    /docs/status       ← agent health, performance reports
    /docs/architecture ← gateway design, agent communication flow
    /docs/api          ← agent API contracts
    /docs/project      ← project README, agent registry
  /secrets             ← agent credentials (gitignored)
  .gitignore
  .pre-commit-config.yaml
  .vscode/
```

---

## 2. Naming Conventions

- Scripts: `snake_case`
- Dashboards: `dashboard_<name>_YYYYMMDD.html`
- Agent logs: `agent_<name>_YYYYMMDD.log`
- Task definitions: `task_<domain>_YYYYMMDD.json`
- Docs: `DOCUMENTNAME_DDMMMYYYY.md`

---

## 3. QA & Testing Required

Before merging:
1. Agent gateway starts without errors
2. Agent tasks execute and complete
3. Memory integration passes (all 3 tiers accessible)
4. Task dashboard reflects current activity
5. Performance report generated
6. Health check passes

---

## 4. Security & Secrets

- Agent API keys → `/secrets/` (gitignored)
- Agent prompts never expose internal state
- Use environment variables for credentials

---

## 5. Peacock Color

**Orange** — `#FF6F00`

---

## 6. 3-Tier Memory Integration

This gateway MUST support all 3 memory tiers:
- Tier 1 (User): Cross-workspace persistence
- Tier 2 (Session): Current task context
- Tier 3 (Repo): Agent-scoped facts

---

## 9. Universal Principles

- Reproducibility over convenience
- Structure over improvisation
- QA over speed
- Security over shortcuts
- Clarity over cleverness

---

## 10. Amendments

| Date | Change |
|------|--------|
| 2026-03-17 | Initial soul.md created |
