# merge-test-repo

A test repository for **MergeAgent** — contains intentional merge conflicts for end-to-end testing.

## Conflict branches

| Branch | Files in conflict | Description |
|--------|-------------------|-------------|
| `conflicts/test-case-1` | `app/validator.py`, `app/processor.py` | Validation approach conflict: exceptions vs logging |
| `conflicts/test-case-2` | `app/logger.py` | Logging approach conflict: JSON stdout vs file |

## How to use with MergeAgent

```bash
git clone https://github.com/TiagoMJFlores/merge-test-repo
cd merge-test-repo
git checkout conflicts/test-case-1

# Run MergeAgent on the conflicting files
mergeagent run app/validator.py
mergeagent run app/processor.py
```
