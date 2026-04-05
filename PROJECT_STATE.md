# PROJECT_STATE.md — Senior Review Remediation

## Context
Senior review (2026-04-06) graded B-. This plan remediates all critical/high/medium findings.
GitHub: peopleforrester

## Current Versions (April 2026)
| Package | Pinned | Latest | Target |
|---------|--------|--------|--------|
| langgraph | >=1.0.0,<2.0.0 | 1.1.4 | >=1.0.0,<2.0.0 |
| langchain | >=0.2.0 | 1.2.15 | >=1.0.0,<2.0.0 |
| langchain-core | >=0.2.0 | 1.2.26 | >=1.0.0,<2.0.0 |
| langchain-community | >=0.2.0 | 0.4.1 | >=0.4.0,<1.0.0 |
| langchain-openai | >=0.1.0 | 1.1.10 | >=1.0.0,<2.0.0 |
| langchain-tavily (NEW) | — | 0.2.17 | >=0.2.0,<1.0.0 |
| tavily-python | >=0.3.0 | 0.7.23 | >=0.5.0,<1.0.0 |
| langsmith | >=0.4.0 | 0.7.25 | >=0.7.0,<1.0.0 |
| pydantic | >=2.0.0 | 2.12.5 | >=2.0.0,<3.0.0 |
| ruff (NEW dev) | — | 0.15.9 | >=0.15.0 |
| pytest | >=7.0.0 | 9.0.2 | >=8.0.0 |
| mypy | >=1.0.0 | 1.20.0 | >=1.10.0 |
| setup-uv GHA | v3 | v5 | v5 |

## Plan Phases

### Phase 1: Critical CI + Tavily Migration
- [x] 1a. CI: Change `runs-on` from `langgraph-k8s-runners` to `ubuntu-latest`
- [x] 1b. CI: Change fake API keys to non-pattern-matching values
- [x] 1c. CI: Update `astral-sh/setup-uv` from v3 to v5
- [x] 1d. Replace `TavilySearchResults` → `TavilySearch` from `langchain-tavily` in all solution files
- [x] 1e. Update starter files (commented imports + TODO hints) to reference `langchain_tavily`
- [x] 1f. Update README/docs references to new Tavily import (background agent)
- [x] 1g. Add `langchain-tavily` to pyproject.toml dependencies

### Phase 2: Dependency + Tooling Modernization
- [x] 2a. Tighten dependency lower bounds in pyproject.toml
- [x] 2b. Replace flake8/black with ruff in dev dependencies
- [x] 2c. Update CI lint job from flake8 to ruff
- [x] 2d. Regenerated requirements.txt to match pyproject.toml
- [x] 2e. Add Python 3.13 to classifiers

### Phase 3: CLAUDE.md + Type Safety
- [x] 3a. Fix CLAUDE.md mypy command (src/ → section_*/solution/)
- [x] 3b. Fix `.content.startswith("VALID")` type errors (str coercion) in sections 50-80
- [x] 3c. Fix 3-line ABOUTME comments (sections 30, 40, 70/__init__, 80)
- [x] 3d. Update CI lint to use ruff for formatting check

### Phase 4: Test Infrastructure
- [x] 4a. Add tests/__init__.py
- [x] 4b. Add tests/conftest.py with shared fixtures

### Phase 5: Lock File Refresh
- [x] 5a. Run `uv lock --upgrade` — all deps upgraded to April 2026 latest
- [x] 5b. Run full test suite — 80/80 tests pass
- [x] 5c. Ruff lint — all checks passed

## Branch
Working on: staging

## Last Completed Step
All phases complete. Ready to commit.

## Next Step
Commit to staging and merge to main.
