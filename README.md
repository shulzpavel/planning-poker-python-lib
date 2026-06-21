# planning-poker-python-lib

Shared **stdlib-only** Python modules consumed by `planning-poker-voting-service` and `planning-poker-jira-service`.

**Import path:** `planning_poker_common`  
**Current release:** `v0.1.2`

## Role in the stack

Pure domain and port definitions — no I/O, no FastAPI, no env vars. Keeps scope/Jira text logic in one place instead of copy-paste between services.

Delivery policy: [planning-poker-dev/docs/architecture/PYTHON-LIB.md](https://github.com/shulzpavel/planning-poker-dev/blob/main/docs/architecture/PYTHON-LIB.md)

## Modules

| Package | Contents |
|---|---|
| `planning_poker_common.jira.text` | ADF / plain text helpers |
| `planning_poker_common.jira.role_contributors` | Role attribution helpers |
| `planning_poker_common.scope.domain` | Scope board pure domain |
| `planning_poker_common.ports.jira_client` | `JiraClient` ABC |

## Install

**In service repos** (`requirements.txt` — used by Docker):

```text
planning-poker-common @ https://github.com/shulzpavel/planning-poker-python-lib/archive/refs/tags/v0.1.2.tar.gz
```

**Local editable** (lib development):

```bash
pip install -e ".[dev]"
```

**Do not** use `git+https://` in Dockerfiles or production requirements — slim images have no `git` binary.

## Release process

1. Merge to `main`, run `pytest`.
2. Tag `v0.x.y` on GitHub.
3. Bump tarball URL in **both** backend services in the same release train when domain changes.

## Tests

```bash
pip install -e ".[dev]"
pytest -q
```

## Related repos

- [planning-poker-voting-service](https://github.com/shulzpavel/planning-poker-voting-service)
- [planning-poker-jira-service](https://github.com/shulzpavel/planning-poker-jira-service)
- [planning-poker-dev](https://github.com/shulzpavel/planning-poker-dev) — pinning docs & compose
