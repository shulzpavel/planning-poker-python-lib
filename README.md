# planning-poker-python-lib

**Status:** optional upstream sandbox. Production code lives in `vendor/planning-poker-common/` inside `planning-poker-jira-service` and `planning-poker-voting-service`.

**Import path:** `planning_poker_common`  
Pure stdlib modules — no I/O, no FastAPI.

## Role

Edit shared domain here (or directly in a service `vendor/`), then sync to both backends:

```bash
cd planning-poker-dev
./scripts/sync-vendor-common.sh
make backend-test
```

Policy: [planning-poker-dev/docs/architecture/PYTHON-LIB.md](https://github.com/shulzpavel/planning-poker-dev/blob/main/docs/architecture/PYTHON-LIB.md)

## Modules

| Package | Contents |
|---|---|
| `planning_poker_common.jira.text` | ADF / plain text helpers |
| `planning_poker_common.jira.role_contributors` | Role attribution helpers |
| `planning_poker_common.scope.domain` | Scope board pure domain |
| `planning_poker_common.scope.team_questions` | Team open questions |
| `planning_poker_common.ports.jira_client` | `JiraClient` ABC |

## Local development (this repo only)

```bash
pip install -e ".[dev]"
pytest -q
```

## Archive?

This GitHub repo is **not required** for clone, CI, Docker or production deploy after vendoring. You may archive it on GitHub when convenient, or keep it as a scratchpad for domain work.
