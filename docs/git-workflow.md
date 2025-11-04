# Git Workflow Guide

This guide explains how to use Git effectively while working through the LangGraph K8s Troubleshooting Agent course.

## Table of Contents

1. [Branch Structure](#branch-structure)
2. [Starting a New Section](#starting-a-new-section)
3. [Checking Your Progress](#checking-your-progress)
4. [Comparing with Solution](#comparing-with-solution)
5. [When to Commit](#when-to-commit)
6. [Resetting and Starting Over](#resetting-and-starting-over)
7. [Common Git Commands](#common-git-commands)
8. [Troubleshooting](#troubleshooting)

---

## Branch Structure

This course uses a structured branching strategy to help you learn progressively:

### Branch Naming Convention

```
main                    - Latest complete code (v1.0)
section-XX-start        - Starting point for section XX
section-XX-complete     - Solution code for section XX
```

**Example branches:**
- `section-20-start` - Empty starter code for Section 20
- `section-20-complete` - Completed Section 20 implementation
- `section-30-start` - Starter code for Section 30
- `section-30-complete` - Completed Section 30 implementation

### Understanding the Branches

**`main` branch:**
- Contains the complete, production-ready agent (v1.0)
- All sections implemented
- Use as final reference only
- Don't start your learning here!

**`section-XX-start` branches:**
- Your starting point for each section
- Contains:
  - Empty or partially implemented files
  - TODO comments marking what you need to implement
  - Tests (that will initially fail)
  - README with instructions
- This is where you write your code

**`section-XX-complete` branches:**
- Reference solution for each section
- Contains:
  - Fully working implementation
  - All tests passing
  - Complete documentation
- Use for comparison or when stuck

---

## Starting a New Section

### Step 1: Check Out the Starter Branch

When beginning a new section (e.g., Section 20):

```bash
# Check out the starter branch
git checkout section-20-start

# Create your own working branch (recommended)
git checkout -b my-section-20

# Verify you're on the right branch
git branch
```

**Why create your own branch?**
- Keeps your work separate from the starter code
- Easy to reset if needed
- Can experiment without affecting starter branch

### Step 2: Verify Starter Code

```bash
# List files in the section
ls section_20/starter/

# Read the README
cat section_20/README.md

# Check the tests (they should fail initially)
python -m unittest tests.test_section_20 -v
```

**Expected output:** Tests should fail with messages indicating what needs to be implemented.

### Step 3: Start Coding

Open the starter files and look for TODO comments:

```python
# Example from section_20/starter/agent.py

def answer_k8s_question(state: AgentState) -> dict:
    """
    TODO: Implement question answering logic

    Your task:
    1. Extract question from state
    2. Match keywords
    3. Return appropriate answer
    """
    # YOUR CODE HERE
    pass
```

---

## Checking Your Progress

### Running Tests

After implementing each feature, run tests to verify:

```bash
# Run all tests for current section
python -m unittest tests.test_section_20 -v

# Run specific test
python -m unittest tests.test_section_20.TestSection20.test_graph_compiles -v

# Run all tests (all sections)
python -m unittest discover -s tests -v
```

**Interpreting test results:**
```
test_graph_compiles ... ok           ✅ This test passes
test_node_function ... FAIL          ❌ This test fails
test_state_structure ... ERROR       ⚠️  This test has an error
```

### Checking Your Code

```bash
# See what files you've modified
git status

# See your changes (diff)
git diff section_20/starter/agent.py

# See all changes at once
git diff
```

---

## Comparing with Solution

When you're stuck or want to verify your approach:

### Option 1: View Solution in Another Terminal

```bash
# In a new terminal window
cd /path/to/course
git checkout section-20-complete

# View the solution
cat section_20/solution/agent.py
```

**Don't modify solution branch!** It's for reference only.

### Option 2: Compare Files Directly

```bash
# From your working branch
git diff section-20-complete -- section_20/solution/agent.py

# Or use a visual diff tool
git difftool section-20-complete -- section_20/solution/agent.py
```

### Option 3: See Specific Function Implementation

```bash
# Show just the function you need help with
git show section-20-complete:section_20/solution/agent.py | grep -A 20 "def answer_k8s_question"
```

### Understanding the Differences

**Starter vs Solution structure:**

```
section_20/
├── starter/
│   ├── agent.py          # TODO comments, empty functions
│   └── __init__.py
├── solution/
│   ├── agent.py          # Complete implementation
│   └── __init__.py
└── README.md             # Instructions and concepts
```

**Key files:**
- **starter/agent.py**: Where you write your code
- **solution/agent.py**: Reference implementation
- **README.md**: Conceptual explanations and instructions

---

## When to Commit

### Recommended Commit Strategy

**Commit frequently during learning!** Here's a good rhythm:

#### 1. After Completing Each TODO

```bash
# You just implemented answer_k8s_question()
git add section_20/starter/agent.py
git commit -m "Section 20: Implement answer_k8s_question with keyword matching"
```

#### 2. After Each Test Passes

```bash
# All Section 20 tests now pass
git add section_20/
git commit -m "Section 20: Complete - all tests passing"
```

#### 3. Before Major Refactoring

```bash
# Current code works, but you want to try a different approach
git commit -am "Section 30: Working search implementation (before refactoring)"

# Now you can experiment safely
```

#### 4. After Each Section Completion

```bash
git add .
git commit -m "Complete Section 40: Self-correcting troubleshooter with validation loops"
git tag section-40-done  # Optional: mark milestone
```

### Commit Message Conventions

**Good commit messages:**
```bash
git commit -m "Section 20: Implement answer_k8s_question with keyword matching"
git commit -m "Section 30: Add Tavily search integration"
git commit -m "Section 40: Fix validation loop exit condition"
git commit -m "Section 50: Add conversation memory with message reducer"
```

**Follow this format:**
```
Section XX: [What you did]
```

**Be specific:**
- ✅ "Section 30: Add conditional routing to choose search vs direct answer"
- ❌ "Fixed stuff"
- ❌ "Updates"

---

## Resetting and Starting Over

### Scenario 1: Discard All Changes and Start Fresh

If you want to completely reset a section:

```bash
# Discard all uncommitted changes
git checkout section_20/starter/agent.py

# Or discard all changes in section
git checkout section_20/starter/

# Or reset entire working directory
git reset --hard HEAD
```

**⚠️  WARNING:** This deletes all uncommitted work! Commit first if you want to save anything.

### Scenario 2: Go Back to Last Commit

```bash
# See your recent commits
git log --oneline -5

# Go back to specific commit
git reset --hard <commit-hash>

# Or go back one commit
git reset --hard HEAD~1
```

### Scenario 3: Start Section Over (Keep Other Work)

```bash
# You're on my-section-20 and want to restart Section 20 only
# First, commit any other work you want to keep
git commit -am "Checkpoint: saving other sections"

# Delete your section 20 work
rm -rf section_20/starter/*

# Get fresh starter code
git checkout section-20-start -- section_20/starter/

# Now you have clean Section 20 starter code
```

### Scenario 4: Create a Backup Before Experimenting

```bash
# Create a backup branch
git branch backup-section-30
git checkout backup-section-30
git checkout my-section-30

# Now experiment on my-section-30
# If it goes wrong, switch back:
git checkout backup-section-30
```

---

## Common Git Commands

### Checking Status

```bash
# See modified files
git status

# See what changed in a file
git diff section_20/starter/agent.py

# See what changed in staged files
git diff --staged
```

### Branch Management

```bash
# List all branches
git branch -a

# Switch to a branch
git checkout section-30-start

# Create and switch to new branch
git checkout -b my-section-30

# Delete a branch
git branch -d my-section-20
```

### Viewing History

```bash
# See commit history
git log

# See compact history
git log --oneline -10

# See history for specific file
git log section_20/starter/agent.py

# See what changed in a commit
git show <commit-hash>
```

### Comparing Versions

```bash
# Compare your code to starter
git diff section-20-start

# Compare your code to solution
git diff section-20-complete

# Compare specific file
git diff section-20-complete -- section_20/solution/agent.py
```

### Stashing Work

```bash
# Save uncommitted work temporarily
git stash

# See stashed work
git stash list

# Restore stashed work
git stash pop

# Discard stashed work
git stash drop
```

---

## Troubleshooting

### Problem: "I'm on the wrong branch!"

**Solution:**
```bash
# Check current branch
git branch

# Switch to correct branch
git checkout section-20-start

# Or create your working branch
git checkout -b my-section-20
```

### Problem: "I have uncommitted changes and can't switch branches"

**Solution:**
```bash
# Option 1: Commit your changes
git commit -am "WIP: checkpoint before switching branches"

# Option 2: Stash your changes
git stash

# Now you can switch branches
git checkout other-branch

# Later, restore your changes
git stash pop
```

### Problem: "I accidentally committed to the wrong branch"

**Solution:**
```bash
# See recent commits
git log --oneline -3

# Move last commit to a new branch
git branch my-correct-branch
git reset --hard HEAD~1
git checkout my-correct-branch
```

### Problem: "Tests are failing and I don't know why"

**Solution:**
```bash
# Compare your code with solution
git diff section-20-complete -- section_20/solution/agent.py

# Check if you're missing imports
grep "^import\|^from" section_20/solution/agent.py

# Run individual test with verbose output
python -m unittest tests.test_section_20.TestSection20.test_answer_pod -v
```

### Problem: "I want to see solution but stay on my branch"

**Solution:**
```bash
# View solution file content without switching branches
git show section-20-complete:section_20/solution/agent.py

# Or open solution in a separate folder
git worktree add ../solution-reference section-20-complete
```

### Problem: "Git says I have merge conflicts"

**Solution:**
You shouldn't normally get merge conflicts if following this workflow, but if you do:

```bash
# See conflicted files
git status

# Open the file and look for conflict markers:
# <<<<<<< HEAD
# Your changes
# =======
# Other changes
# >>>>>>> branch-name

# Edit the file to resolve conflicts
# Then:
git add <file>
git commit -m "Resolve merge conflict"
```

### Problem: "I want to reset everything to course start"

**Solution:**
```bash
# Nuclear option - reset to clean state
git fetch origin
git reset --hard origin/main

# Or for a specific section
git reset --hard section-20-start
```

---

## Workflow Examples

### Example 1: Starting Section 20

```bash
# Start fresh
git checkout section-20-start
git checkout -b my-section-20

# Verify starting point
python -m unittest tests.test_section_20 -v  # Should fail

# Read instructions
cat section_20/README.md

# Implement feature 1
# ... edit section_20/starter/agent.py ...
python -m unittest tests.test_section_20.test_graph_compiles -v  # Pass!
git commit -am "Section 20: Implement graph compilation"

# Implement feature 2
# ... edit section_20/starter/agent.py ...
python -m unittest tests.test_section_20 -v  # All pass!
git commit -am "Section 20: Complete - all tests passing"

# Tag completion
git tag section-20-done
```

### Example 2: Section 30 with Experimentation

```bash
# Start section
git checkout section-30-start
git checkout -b my-section-30

# Implement first approach
# ... code ...
git commit -am "Section 30: Initial search implementation"

# Try different approach
git checkout -b my-section-30-experiment

# If experiment works
git checkout my-section-30
git merge my-section-30-experiment

# If experiment fails
git checkout my-section-30
git branch -D my-section-30-experiment
```

### Example 3: Comparing Your Solution

```bash
# You completed your implementation
git commit -am "Section 40: My validation loop implementation"

# Check differences
git diff section-40-complete -- section_40/solution/agent.py

# See just the validate_answer function
git show section-40-complete:section_40/solution/agent.py | grep -A 30 "def validate_answer"

# If you want to adopt solution's approach
git checkout section-40-complete -- section_40/solution/agent.py
git commit -am "Section 40: Adopt reference solution for validation"
```

---

## Best Practices

### ✅ Do:

1. **Create your own working branch** for each section
   ```bash
   git checkout -b my-section-20
   ```

2. **Commit frequently** - after each working feature
   ```bash
   git commit -am "Section 20: Implement pod question handling"
   ```

3. **Run tests before committing**
   ```bash
   python -m unittest tests.test_section_20 -v
   git commit -am "Section 20: Complete implementation"
   ```

4. **Use descriptive commit messages**
   ```bash
   git commit -m "Section 30: Add Tavily search with error handling"
   ```

5. **Reference solution when stuck**
   ```bash
   git diff section-30-complete -- section_30/solution/agent.py
   ```

### ❌ Don't:

1. **Don't commit to starter/solution branches**
   - Always work on your own branch

2. **Don't skip tests**
   - Tests verify your understanding

3. **Don't copy-paste solution without understanding**
   - Type it out and understand each line

4. **Don't delete starter branches**
   - You might need to start over

5. **Don't push to course repository**
   - This is your personal learning repo

---

## Quick Reference

```bash
# Start new section
git checkout section-XX-start
git checkout -b my-section-XX

# Check your work
git status
git diff

# Run tests
python -m unittest tests.test_section_XX -v

# Commit progress
git commit -am "Section XX: [what you did]"

# Compare with solution
git diff section-XX-complete

# Reset if needed
git reset --hard HEAD

# View solution without switching
git show section-XX-complete:section_XX/solution/agent.py
```

---

## Additional Resources

- **Git Documentation**: https://git-scm.com/doc
- **Git Cheat Sheet**: https://education.github.com/git-cheat-sheet-education.pdf
- **Pro Git Book**: https://git-scm.com/book/en/v2

---

**Remember:** Git is a tool to help you learn. Commit often, experiment freely, and don't be afraid to reset and try again!
