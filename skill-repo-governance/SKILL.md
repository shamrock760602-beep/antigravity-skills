---
name: skill-repo-governance
description: >-
  Use when auditing local Antigravity skills for health, broken links, or semantic
  ghost references, refactoring SKILL.md decoupling, or committing and pushing
  ~/.gemini/config/skills/ to the private GitHub backup repository. Do NOT use
  for general application repo Git operations outside ~/.gemini/config/skills/.
---

# Skill Repository Governance & Safe Backup

## 1. Semantic & Path Integrity Audit (Zero Ghost References)
- Verify valid YAML frontmatter (`name`, `description`) and relative `./references/*.md` paths.
- Scan all remaining custom skills for dangling mentions of deleted/moved skill names.
- Use **capability-based descriptions** (e.g., "lightweight Serverless API") instead of hardcoding external plugins.
- Always write full absolute script paths (e.g., `C:\Users\User\.gemini\config\skills\...\script.py`) so workflows run cleanly from external project folders.

## 2. Pre-Commit Quality Gate (All-Green Required)
- Run `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\tests\test_v21_gate.py"` (`EXIT_CODE=0`).
- If a policy test fails, inspect `git log`/`git diff` first to distinguish accidental deletion from intentional slimming; never fabricate journal AI policies.

## 3. Secret Scan & Private GitHub Sync
- Scan git history for leaked secrets (`AIza`, `ghp_`, `sk-`, `PRIVATE KEY`) and personal/research files (`.env`, `.pdf`, `.docx`, audio).
- Ensure `.gitignore` covers `__pycache__/`, `*.pyc`, `.pytest_cache/`, `.env`, `*.tmp`, `output.txt`, `Thumbs.db`.
- Push only via `gh` keyring / SSH (never embed plaintext tokens in remote URLs) to the `PRIVATE` backup repo (`origin/master` + tags).
