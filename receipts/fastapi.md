# FastAPI Docs/Code Drift Audit

**Date:** 2026-04-30
**Repo:** tiangolo/fastapi (shallow clone at /tmp/audit/fastapi)
**Branch audited:** main (shallow)

---

## Finding: `maximum_length` does not exist — parameter is `max_length`

### Claim in docs

**File:** `docs/en/docs/index.md`, **line 441**

```markdown
* How to set **validation constraints** as `maximum_length` or `regex`.
```

### Reality in source

The actual parameter name in both `fastapi/params.py` and `fastapi/param_functions.py` is `max_length`, not `maximum_length`. `maximum_length` does not appear anywhere in the Python source, docs_src examples, or tests.

**Evidence (params.py, line 46):**
```python
max_length: int | None = None,
```

**Evidence (param_functions.py, line 150):**
```python
max_length: Annotated[
    int | None,
    ...
```

Every runnable example in `docs_src/query_params_str_validations/` correctly uses `max_length=50`, making `index.md:441` the lone discrepancy.

### Bonus: `regex` is also deprecated in the same bullet

The same line promotes `regex` as a current constraint. Since FastAPI 0.100.0 / Pydantic v2, `regex` is formally deprecated in favor of `pattern`:

**param_functions.py, lines 173-175:**
```python
deprecated(
    "Deprecated in FastAPI 0.100.0 and Pydantic v2, use `pattern` instead."
),
```

The tutorial docs (`query-params-str-validations.md`, lines 443-444) correctly list `max_length` and `pattern`. Only the README/index landing page lags.

---

## Other checks performed (clean)

| Claim | Verdict |
|---|---|
| `uv sync --extra all` (contributing.md) | Valid — `all` extra defined in pyproject.toml:97 |
| `bash scripts/format.sh` (contributing.md) | Valid — file exists, runs ruff |
| `on_event` listed in reference/fastapi.md | Present in source but `@deprecated` — not a phantom, just undisclosed deprecation in the reference page |
| `Query`, `Path`, `Body` signatures in reference/parameters.md | Accurate |

---

## Verdict

**Primary finding:** `index.md:441` names `maximum_length` — a parameter that does not exist in source. The real parameter is `max_length`. Secondary: `regex` on the same line has been deprecated since v0.100.0.
