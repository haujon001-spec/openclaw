# Documentation Folder Structure Control
**Owner:** John Hau  
**Effective Date:** 2026-03-10  
**Version:** 1.0  

---

## Purpose

This document establishes the **strict folder structure** for OpenClaw project documentation. It ensures consistency, predictability, and alignment with the local memory_management project standards.

---

## Approved Folder Structure

All documentation in `/docs/` must follow this hierarchy:

```
docs/
├── setup/          ← Installation, configuration, and deployment guidance
├── guides/         ← How-to guides, tutorials, and walkthroughs
├── status/         ← Deployment status reports, operational health, progress
├── architecture/   ← Technical specifications, system design, planning documents
├── api/            ← API reference, endpoint documentation, protocol specs
├── project/        ← Project-level documentation, checklists, roadmaps
└── README.md       ← Root-level navigation and overview (optional)
```

---

## Folder Definitions

### 1. setup/
**Purpose:** Installation, environment setup, and initial deployment guidance  
**Contents:**
- VPS provisioning guides
- Python environment setup instructions
- Dependency installation procedures
- Directory structure creation guides
- SSH/Tailscale configuration

**Naming Convention:** `SETUP_<description>_<DATE>.md`  
**Example:** `SETUP_PYTHON_ENVIRONMENT_10MAR2026.md`

**Current Files:**
- (None in Phase 1)

---

### 2. guides/
**Purpose:** How-to guides, step-by-step tutorials, and operational procedures  
**Contents:**
- Memory tier operation guides
- Backup and restore procedures
- Health check execution guides
- Telegram integration tutorials
- X integration walkthroughs
- QA test suite execution

**Naming Convention:** `GUIDE_<topic>_<DATE>.md`  
**Example:** `GUIDE_MEMORY_TIER_INDEXING_10MAR2026.md`

**Current Files:**
- (None in Phase 1)

---

### 3. status/
**Purpose:** Deployment status, operational metrics, and progress reports  
**Contents:**
- Deployment completion reports
- Health check results and logs
- Phase completion summaries
- Operational metrics and performance data
- Issue logs and resolutions
- Progress tracking documents

**Naming Convention:** `STATUS_<component>_<DATE>.md`  
**Example:** `STATUS_PHASE_7_COMPLETE_10MAR2026.md`

**Current Files:**
- ✅ `DEPLOYMENT_COMPLETE_10MAR2026.md` (comprehensive Phase 1-7 status)
- (Additional status reports added as deployment progresses)

---

### 4. architecture/
**Purpose:** Technical specifications, system design, and planning documents  
**Contents:**
- Project plan and architecture documentation
- System design specifications
- Technical requirement documents
- Memory tier specifications
- Script architecture and design patterns
- Integration architecture documents

**Naming Convention:** `<DocumentType>_<DATE>.md` (e.g., `PROJECTPLAN_<DATE>.md`, `ARCHITECTURE_<component>_<DATE>.md`)  
**Example:** `PROJECTPLAN_10MAR2026.md`

**Current Files:**
- ✅ `PROJECTPLAN_10MAR2026.md` (comprehensive project plan with Phase 1-7 updates)

---

### 5. api/
**Purpose:** API reference documentation and protocol specifications  
**Contents:**
- Memory tier API endpoints
- REST API documentation
- Webhook specifications
- Integration protocol documentation
- Telegram bot API integration guide
- X API integration specification

**Naming Convention:** `API_<endpoint>_<DATE>.md` or `REFERENCE_<topic>_<DATE>.md`  
**Example:** `API_MEMORY_TIERS_10MAR2026.md`

**Current Files:**
- (None in Phase 1)

---

### 6. project/
**Purpose:** Project-level documentation, checklists, and roadmaps  
**Contents:**
- Project roadmap and milestones
- Phase checklists and RACI matrices
- Team responsibilities and contact info
- External dependencies and integrations
- Known issues and workarounds

**Naming Convention:** `PROJECT_<topic>_<DATE>.md`  
**Example:** `PROJECT_ROADMAP_PHASES_1_TO_12_10MAR2026.md`

**Current Files:**
- (None in Phase 1)

---

## Naming Conventions

### File Naming Standards

**Format:** `<PREFIX>_<TOPIC>_<DATE>.md`

**Components:**
- **PREFIX:** Category identifier (SETUP, GUIDE, STATUS, ARCHITECTURE, API, PROJECT, PROJECTPLAN, REFERENCE)
- **TOPIC:** Concise description (PYTHON_ENVIRONMENT, MEMORY_TIER_INDEXING, PHASE_7_COMPLETE)
- **DATE:** 10MAR2026 format (uppercase month, lowercase suffix omitted)

**Examples:**
- ✅ `PROJECTPLAN_10MAR2026.md`
- ✅ `DEPLOYMENT_COMPLETE_10MAR2026.md`
- ✅ `SETUP_PYTHON_ENVIRONMENT_10MAR2026.md`
- ✅ `GUIDE_MEMORY_INDEXING_10MAR2026.md`
- ❌ `projectplan.md` (no date suffix)
- ❌ `PROJECTPLAN_20260310.md` (wrong date format)

### Directory Naming
- All folders use **lowercase** with **hyphens** for multi-word names
- Reserved names: setup, guides, status, architecture, api, project
- **NO** other folders permitted in `/docs/` without explicit approval

---

## Update Policy

### When Adding New Documents
1. Choose the appropriate folder based on content purpose
2. Apply date suffix in format `DDMMMYYYY` (e.g., `10MAR2026`)
3. Add appropriate prefix matching folder category
4. Ensure date suffix matches creation or last-updated date

### When Updating Existing Documents
- If minor editorial updates: Keep original date
- If substantial content changes: Update date to current date and create new file
- **Do not** overwrite files from previous phases; maintain historical record

### When Deprecating Documents
- Move to `archive/` subfolder (create if needed)
- Rename with `DEPRECATED_` prefix
- Add deprecation note to document header
- Keep for historical reference

---

## Strict Enforcement

**Non-Compliance Rules:**
- ❌ No files with dates in YYYYMMDD format (must use DDMMMYYYY)
- ❌ No files without date suffixes
- ❌ No folders outside the 6 approved categories
- ❌ No markdown files in root `/docs/` except README.md
- ❌ No subdirectories within approved folders without explicit approval
- ❌ No files missing PREFIX identifiers

**Violations:** If encountered, files will be renamed/moved to compliance during next documentation review.

---

## Alignment with memory_management Project

This structure mirrors the Windows local project at:
```
C:\Users\haujo\projects\DEV\memory_management\docs\
```

Consistency across both the local Windows development and VPS production environments ensures:
- ✅ Predictable file locations
- ✅ Familiar navigation for all agents and humans
- ✅ Automated documentation processing
- ✅ Clear categorization and discovery

---

## Examples

### Correct Structure
```
docs/
├── setup/
│   └── (future: SETUP_*.md files)
├── guides/
│   └── (future: GUIDE_*.md files)
├── status/
│   └── DEPLOYMENT_COMPLETE_10MAR2026.md ✅
├── architecture/
│   └── PROJECTPLAN_10MAR2026.md ✅
├── api/
│   └── (future: API_*.md files)
├── project/
│   └── (future: PROJECT_*.md files)
└── FOLDER_STRUCTURE_CONTROL_10MAR2026.md ✅
```

### Incorrect Structure (Will Not Be Permitted)
```
docs/
├── projectplan.md                    ❌ No date suffix
├── deployment_status.md              ❌ No date suffix, wrong format
├── DEPLOYMENT_COMPLETE.md            ❌ No date suffix
├── configuration/                    ❌ Not an approved folder
│   └── memory_config.md
├── PROJECTPLAN_2026-03-10.md        ❌ Wrong date format (should be 10MAR2026)
└── scripts_documentation/            ❌ Not an approved folder
```

---

## Contact & Escalation

**Folder Structure Authority:** John Hau  
**Questions/Modifications:** Contact before creating non-compliant files  
**Override Process:** Document deviation + approval in PROJECT folder  

---

## Revision History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-03-10 | Initial structure definition for Phase 1 VPS deployment |

---

**Document Version:** 1.0  
**Effective Phase:** 1 onwards  
**Last Updated:** 2026-03-10  
**Status:** ✅ Active
