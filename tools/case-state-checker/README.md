# Case State Checker

Status: in use. `check_case_state.py` validates a compact Markdown case-state file: facts, user statements, reports, unconfirmed items, decisions, and AI judgments stay in separate sections, evidence sources are deduplicated by `src=`, and AI judgments carry status and scope.

```text
python3 check_case_state.py <case-state.md>
```
