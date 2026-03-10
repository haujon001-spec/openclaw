# OpenClaw VPS Deployment & 3‑Tier Memory Architecture  
**Owner:** John Hau  
**Environment:** Hostinger VPS + Tailscale private network  
**Last Updated:** 2026‑03‑10

---

## 1. Goals

- Deploy a secure OpenClaw gateway on the VPS, reachable only through Tailscale.
- Validate Telegram and X integrations.
- Implement a QA‑driven checkout system with automated health verification.
- Establish a strict scripts folder structure with naming conventions and timestamped output.
- Deploy a 3‑tier memory architecture leveraging the existing VS Code memory backend.

---

## 2. Current State Summary

- VPS and laptop both visible in Tailscale admin panel and connected to the same tailnet.
- OpenClaw dashboard confirmed running on the VPS (*"Dashboard URL: http://127.0.0.1:18790/"*).
- Tailscale login confirmed (*"Your device srv1468404 is logged in to the haujon001@gmail.com tailnet."*).
- Telegram bot created; X account created; X Developer API pending.
- **Phase 1 VPS Deployment: COMPLETE** (Python environment, directory structure, memory tiers, automation scripts, cron scheduling)

---

## 3. Scripts Folder Structure

A predictable structure ensures agents and humans can run, audit, and extend scripts safely.

```
/srv/openclaw/
│
├── scripts/
│   ├── checkout/
│   │   ├── oc-check-core.sh
│   │   ├── oc-check-telegram.sh
│   │   ├── oc-check-x.sh
│   │   ├── oc-check-memory.sh
│   │   └── oc-check-all.sh
│   │
│   ├── qa/
│   │   ├── qa-run-suite.sh
│   │   ├── qa-tests/
│   │   │   ├── test-telegram-basic.json
│   │   │   ├── test-x-basic.json
│   │   │   ├── test-memory-recall.json
│   │   │   └── test-openclaw-session.json
│   │   └── qa-reports/
│   │       └── (auto-generated *.report.YYYYMMDD-HHMM.txt)
│   │
│   ├── maintenance/
│   │   ├── rotate-logs.sh
│   │   ├── backup-memory.sh
│   │   ├── index-memory.sh
│   │   └── backup-openclaw.sh
│   │
│   └── utils/
│       ├── lib-colors.sh
│       ├── lib-logging.sh
│       ├── lib-date.sh
│       └── lib-api.sh
│
└── memory/
    ├── agents/main/memory/
    │   ├── global/ (Tier 1)
    │   └── domains/{trading, data_science, infrastructure}/
    ├── workspaces/{trading}/memory/ (Tier 3a)
    └── semantic/{trading}/ (Tier 3b)
```

---

## 4. Naming Conventions for Scripts & Outputs

### 4.1 Script Naming
- Prefix with **oc-** for OpenClaw‑related scripts.
- Use **kebab-case**.
- Use **functional grouping**:
  - `oc-check-*` for health checks.
  - `oc-qa-*` for QA automation.
  - `oc-backup-*` for backups.

Examples:
- `oc-check-all.sh`
- `oc-check-telegram.sh`
- `oc-backup-memory.sh`

### 4.2 Output / Report Naming
All generated reports follow:

```
<component>.<type>.YYYYMMDD-HHMM.txt
```

Examples:
- `checkout.full.20260310-2110.txt`
- `qa.telegram.20260310-2135.txt`
- `backup.memory.20260310-0200.txt`

This ensures:
- Chronological sorting
- Easy diffing
- Agent-friendly parsing

---

## 5. Checkout System with QA Agents

### 5.1 Purpose
A single command that verifies the entire OpenClaw stack, then runs QA tests to ensure behavior is correct across channels and memory tiers.

### 5.2 Core Checkout Script (`oc-check-all.sh`)
This script orchestrates all subsystem checks:

```
oc-check-core.sh
oc-check-telegram.sh
oc-check-x.sh
oc-check-memory.sh
```

### 5.3 What Each Check Does

#### oc-check-core.sh
- Validate systemd service status.
- Confirm OpenClaw ports are listening.
- Verify Tailscale connectivity.
- Confirm dashboard reachable via SSH tunnel.

#### oc-check-telegram.sh
- Call Telegram Bot API `getMe`.
- Send a test message using a test harness.
- Validate OpenClaw receives and responds.

#### oc-check-x.sh
- Call X API `account/verify_credentials`.
- Send a test DM or mention.
- Validate OpenClaw response.

#### oc-check-memory.sh
- Validate Tier 1, Tier 2, Tier 3 directories.
- Run embedding + retrieval test.
- Validate memory index integrity.

### 5.4 QA Suite (`qa-run-suite.sh`)
Runs scripted conversations and expected outputs:

- Telegram basic conversation
- X DM conversation
- Memory recall test
- Session summarization test

Each test file (`*.json`) defines:
- Input messages
- Expected agent responses
- Expected memory writes
- Expected retrieval behavior

### 5.5 QA Reports
Each QA run outputs:

```
qa.<channel>.YYYYMMDD-HHMM.txt
```

Containing:
- PASS/FAIL summary
- Detailed logs
- Memory deltas
- Retrieval confidence scores

---

## 6. Backup Strategy with Timestamped Output

### 6.1 Memory Backups
`backup-memory.sh`:
- Compress Tier 1, Tier 2, Tier 3a, and Tier 3b directories.
- Store in `/srv/openclaw/backups/`.
- Filename:
  ```
  memory.backup.YYYYMMDD-HHMM.tar.gz
  ```
- Retention: 7-day rolling window

### 6.2 OpenClaw Config Backups
`backup-openclaw.sh`:
- Backup `openclaw.json`, `.env`, and systemd unit.
- Filename:
  ```
  openclaw.config.YYYYMMDD-HHMM.tar.gz
  ```

### 6.3 Automated Daily Operations
- Memory indexing (Tier 3b population) at 02:00 UTC daily
- Backup runs at 03:00 UTC daily
- Health checks every 6 hours
- Logs stored in:
  ```
  /srv/openclaw/logs/
  ```

---

## 7. 3‑Tier Memory Architecture (Implemented)

### Tier 1 — Global Session Memory
- Universal facts and knowledge.
- Location: `/srv/openclaw/memory/agents/main/memory/global/`
- Format: JSON
- Status: ✅ Initialized and operational

### Tier 2 — Domain Workspace Memory
- Domain-specific facts (trading, data_science, infrastructure).
- Location: `/srv/openclaw/memory/agents/main/memory/domains/{domain}/`
- Format: JSON
- Status: ✅ Initialized for trading domain; Phase 1 focused on trading only

### Tier 3a — Workspace Index Memory
- Project-level memory index.
- Location: `/srv/openclaw/memory/workspaces/{project}/memory/`
- Format: JSON index files
- Status: ✅ Initialized for trading workspace

### Tier 3b — Semantic Vector Memory
- Vector embeddings via ChromaDB (sentence-transformers all-MiniLM-L6-v2).
- Location: `/srv/openclaw/memory/semantic/{project}/`
- Chunking: 500 characters with 50-character overlap
- Status: ✅ Structure created; awaiting indexing (Phase 8)

---

## 8. Implementation Status

### Completed (Phase 1-7)
- ✅ VPS Linux environment provisioned
- ✅ Python 3.12.3 + pip installed
- ✅ Virtual environment configured at `/srv/openclaw/python/venv/`
- ✅ All dependencies installed (sentence-transformers, chromadb, pandas, numpy, etc.)
- ✅ Directory structure created and organized
- ✅ Memory Tiers 1-3a initialized with JSON files
- ✅ Bash automation scripts created (checkout, indexing, backup, utilities)
- ✅ Cron scheduling configured (02:00 indexing, 03:00 backup, 0/6h health checks)
- ✅ Configuration files created (memory_config.json, projects.json)
- ✅ Health check script tested; Tiers 1-3a confirmed operational
- ✅ OpenClaw gateway running on port 18789 via systemd service

### Pending (Phase 8+)
- ⏳ Phase 8: Memory indexing (Tier 3b population from trading domain documents)
- ⏳ Phase 9: GitHub documentation organization (IN PROGRESS)
- ⏳ Phase 10: Telegram QA testing with OpenClaw integration
- ⏳ Phase 11: X integration launch
- ⏳ Phase 12: Additional project domains (data_science, infrastructure)

---

## 9. Next Steps

1. ✅ Complete documentation organization with date suffixes (Phase 9a).
2. ✅ Push documentation to GitHub (Phase 9b).
3. ⏳ Run `oc-index-memory.sh` to populate Tier 3b embeddings.
4. ⏳ Implement `oc-check-telegram.sh` and Telegram QA suite.
5. ⏳ Finalize X Developer API integration.
6. ⏳ Deploy and test full QA suite across channels.
7. ⏳ Establish daily automated health checks and reporting.

---

## 10. Contact & References

- **VPS SSH:** root@145.79.8.22 (Hostinger)
- **Tailscale IP:** 100.106.78.33
- **OpenClaw Gateway Port:** 18789
- **Memory API Port:** 19000
- **Memory Backend:** `/srv/openclaw/python/` (Python 3.12.3)
- **Configuration:** `/srv/openclaw/config/`

---

**Document Version:** 1.0  
**Phase:** VPS Deployment Complete (Phase 1-7)  
**Last Deployment:** 2026-03-10  
**Next Review:** After Phase 8 (Memory Indexing)
