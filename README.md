# planning-poker-python-lib

Shared pure Python modules for `planning-poker-jira-service` and `planning-poker-voting-service`.

## Install

```bash
pip install "planning-poker-common @ git+https://github.com/shulzpavel/planning-poker-python-lib@v0.1.0"
```

## Modules

| Package | Contents |
|---|---|
| `planning_poker_common.jira.text` | ADF/plain text helpers |
| `planning_poker_common.jira.role_contributors` | Role attribution helpers |
| `planning_poker_common.scope.domain` | Scope board pure domain |
| `planning_poker_common.ports.jira_client` | JiraClient ABC |

## Tests

```bash
pip install -e ".[dev]"
pytest -q
```
