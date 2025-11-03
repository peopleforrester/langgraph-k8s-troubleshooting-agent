---
name: Bug Report
about: Report a bug in the code or documentation
title: '[BUG] '
labels: bug
assignees: ''
---

## Bug Description

**A clear and concise description of the bug.**

## Which Section?

- [ ] Section 10 (Setup)
- [ ] Section 20 (Foundation)
- [ ] Section 30 (Routing & Tools)
- [ ] Section 40 (State Management)
- [ ] Section 50 (Memory & Streaming)
- [ ] Section 60 (Persistence)
- [ ] Section 70 (HITL)
- [ ] Section 80 (Production)
- [ ] Main README / Documentation
- [ ] Tests
- [ ] Other (specify below)

## Environment

**Python Version:**
```
python --version
# Output here
```

**Dependencies:**
```bash
pip list | grep -E "langgraph|langchain"
# Output here
```

**Operating System:**
- [ ] macOS
- [ ] Linux
- [ ] Windows
- [ ] WSL2
- [ ] Other:

## Steps to Reproduce

**Provide detailed steps to reproduce the bug:**

1. Go to '...'
2. Run command '...'
3. See error '...'

**Code snippet (if applicable):**
```python
# Paste your code here
```

## Expected Behavior

**What did you expect to happen?**

## Actual Behavior

**What actually happened?**

**Error message or output:**
```
# Paste error message or unexpected output here
```

## Screenshots

**If applicable, add screenshots to help explain the problem.**

## Additional Context

**Any other information about the problem:**
- Are you using the starter or solution code?
- Have you made any modifications?
- Does the problem occur with the provided solution code?
- Have you run the setup verification script? (`python scripts/verify_setup.py`)
- Have all tests passed? (`python -m unittest discover -s tests`)

## Possible Solution

**If you have ideas on how to fix this, please share.**

---

**Checklist before submitting:**
- [ ] I have checked existing issues to avoid duplicates
- [ ] I have provided all requested information
- [ ] I have tested with the latest version from main branch
- [ ] I have run the verification script and tests
