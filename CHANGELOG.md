# Changelog

All notable changes to the LangGraph K8s Troubleshooting Agent project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added
- Comprehensive terminology standards and guide (Priority 2.2)
- Cross-references between all sections (Priority 2.4)
- GitHub issue and PR templates (Priority 2.3)
- "First Time Here" navigation section in main README (Priority 2.1)
- Concept reference map in Section 10

---

## [1.0.0] - 2025-10-31

### Added
- Complete curriculum with 8 sections (Sections 10-80)
- 80 comprehensive tests covering all sections
- Setup verification script (`scripts/verify_setup.py`)
- Testing guide (`tests/README.md`) with 722 lines
- Expanded Section 30 README (381→885 lines) with routing deep-dive
- Terminology standards document (`docs/terminology-standards.md`)
- GitHub community templates (bug report, feature request, PR, Code of Conduct)
- Cross-references and "Building On" sections throughout

### Changed
- Moved `langsmith` to main dependencies (required from Section 60)
- Removed `langgraph-studio` from requirements.txt (pydantic conflict)
- Added `langgraph-cli[inmem]` to dependencies
- Added `tiktoken` to main dependencies
- Updated CONTRIBUTING.md with terminology guidelines

### Fixed
- Dependency inconsistencies between pyproject.toml and requirements.txt
- AttributeError with langgraph version checking in verification script

### Removed
- Curriculum development artifacts from repository

---

## [0.8.0] - 2025-10-29

### Added
- Section 80: Production-Ready K8s Troubleshooter with advanced debugging
- Comprehensive action plan (ACTION_PLAN.md)
- Initial TODO tracking (TODO.md)

---

## [0.7.0] - 2025-10-29

### Added
- Section 70: Human-in-the-Loop Troubleshooter with interrupts
- HITL patterns and approval workflows

---

## [0.6.0] - 2025-10-28

### Added
- Section 60: Persistent Troubleshooter with Checkpointing
- LangSmith integration for production tracing
- Session persistence and thread management

---

## [0.5.0] - 2025-10-27

### Added
- Section 50: Conversational Troubleshooter with Memory
- Streaming responses for better UX
- Conversation history with message reducers

---

## [0.4.0] - 2025-10-26

### Added
- Section 40: Self-Correcting Troubleshooter
- State reducers for advanced state management
- Validation loops and iterative refinement
- LangGraph Studio integration

---

## [0.3.0] - 2025-10-25

### Added
- Section 30: Routing & Tools - Smart Documentation Search
- Conditional routing with branching logic
- Tavily search integration
- LLM-powered answer generation

---

## [0.2.0] - 2025-10-24

### Added
- Section 20: Foundation - Simple K8s Q&A Agent
- Basic StateGraph implementation
- Node functions and edges
- Graph visualization

---

## [0.1.0] - 2025-10-23

### Added
- Section 10: Course Introduction and Setup
- Initial project structure
- Environment setup instructions
- Prerequisites and learning objectives
- Documentation framework

---

## Version Naming Convention

This project uses semantic versioning:
- **Major version (1.x.x)**: Complete curriculum with all core features
- **Minor version (x.1.x)**: New sections or major features added
- **Patch version (x.x.1)**: Bug fixes, documentation updates, minor improvements

### Curriculum Versions
- **v0.1 (Section 20)**: Simple Q&A with hardcoded responses
- **v0.2 (Section 30)**: Smart routing + documentation search
- **v0.3 (Section 40)**: Self-correction with validation loops
- **v0.4 (Section 50)**: Conversation memory + streaming
- **v0.5 (Section 60)**: Session persistence + user context
- **v0.6 (Section 70)**: Human-in-the-loop approval flows
- **v1.0 (Section 80)**: Production-ready with full error handling

---

## How to Update This Changelog

When making changes:

1. **Add to [Unreleased]** section first
2. **Categorize changes**:
   - `Added`: New features or sections
   - `Changed`: Modifications to existing features
   - `Deprecated`: Features marked for removal
   - `Removed`: Features removed
   - `Fixed`: Bug fixes
   - `Security`: Security-related changes

3. **When releasing**:
   - Move [Unreleased] items to new version section
   - Add date: `## [X.Y.Z] - YYYY-MM-DD`
   - Create new empty [Unreleased] section

4. **Reference issues/PRs**: Include issue/PR numbers when applicable
   - Example: `Fixed dependency conflicts (#123)`

---

## Links
- [Keep a Changelog](https://keepachangelog.com/)
- [Semantic Versioning](https://semver.org/)
- [GitHub Repository](https://github.com/michaelrishiforrester/langgraph-k8s-troubleshooting-agent)
