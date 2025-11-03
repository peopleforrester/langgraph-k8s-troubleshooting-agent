# Contributing to LangGraph K8s Troubleshooting Agent

Thank you for your interest in contributing! This project is designed as an educational resource for learning LangGraph, and we welcome contributions that improve the learning experience.

## Ways to Contribute

### 1. Bug Reports
If you find a bug in the code or documentation:
- Check if the issue already exists in [GitHub Issues](https://github.com/michaelrishiforrester/langgraph-k8s-troubleshooting-agent/issues)
- Open a new issue with:
  - Clear description of the problem
  - Steps to reproduce
  - Expected vs actual behavior
  - Python version and relevant environment details

### 2. Documentation Improvements
- Fix typos or clarify explanations
- Add more examples or troubleshooting tips
- Improve README sections
- Add diagrams or visual aids

### 3. Code Improvements
- Fix bugs in starter or solution code
- Improve error messages
- Add helpful comments
- Optimize performance

### 4. Additional Content
- Add new test cases
- Create alternative examples
- Add integration with other tools
- Suggest new sections or topics

## Development Setup

```bash
# Fork and clone the repository
git clone https://github.com/YOUR_USERNAME/langgraph-k8s-troubleshooting-agent.git
cd langgraph-k8s-troubleshooting-agent

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your API keys

# Run tests
python -m unittest discover -s tests
```

## Contribution Guidelines

### Code Style
- Follow existing code formatting (4 spaces, PEP 8)
- Add docstrings to new functions
- Include type hints where appropriate
- Keep functions focused and concise

### Testing
- Add tests for new features
- Ensure all existing tests pass
- Test both starter and solution code

### Documentation
- Update README if adding major features
- Update section READMEs for section-specific changes
- Keep ABOUTME comments at the top of files

### Terminology Standards

**Consistent terminology is critical for educational content.** Follow these guidelines:

**Required Reading:**
- `section_10/README.md` - Student-facing terminology guide
- `docs/terminology-standards.md` - Editorial standards and rules

**Key Rules:**

1. **Capitalize properly:**
   - "LangGraph" (not "langgraph" or "Langgraph")
   - "LangSmith" (not "langsmith")
   - "Studio" (after first mention of "LangGraph Studio")
   - "Section 20" (not "section 20")

2. **Use acronyms consistently:**
   - HITL (all caps, not "hitl" or "Hitl")
   - API, LLM, CNCF (all caps)
   - K8s (prefer over "Kubernetes")

3. **Concept vs code distinction:**
   - Prose: "The Node function processes State"
   - Code: `def search_node(state):`

4. **Progressive disclosure:**
   - First mention: "LangGraph Studio is a debugging tool..."
   - Later: "Studio shows execution flow..."

5. **Check before submitting:**
   - Run terminology audit from `docs/terminology-standards.md`
   - Verify Section/section capitalization
   - Check LangGraph/LangSmith casing
   - Confirm HITL is all-caps

**Common mistakes to avoid:**
- ❌ "langgraph" in prose → ✅ "LangGraph"
- ❌ "section 20" → ✅ "Section 20"
- ❌ "hitl" → ✅ "HITL"
- ❌ "node" as concept → ✅ "Node"

See `docs/terminology-standards.md` for complete reference including find/replace patterns and context-specific rules.

### Commit Messages
- Use clear, descriptive commit messages
- Start with a verb (Add, Fix, Update, Remove)
- Keep first line under 72 characters
- Add detailed description if needed

Example:
```
Add retry logic to search function

Implements exponential backoff for Tavily API calls to handle
transient failures. Includes tests for retry behavior.
```

## Pull Request Process

1. **Create a Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make Changes**
   - Follow the guidelines above
   - Test thoroughly
   - Update documentation

3. **Commit Changes**
   ```bash
   git add .
   git commit -m "Your descriptive message"
   ```

4. **Push to Your Fork**
   ```bash
   git push origin feature/your-feature-name
   ```

5. **Open Pull Request**
   - Go to GitHub and create a PR
   - Fill out the PR template
   - Link related issues
   - Wait for review

## Review Process

- Maintainers will review your PR
- Address any feedback or requested changes
- Once approved, your PR will be merged
- Your contribution will be acknowledged

## Educational Focus

Remember that this project is for learning:
- Prioritize clarity over cleverness
- Add explanatory comments
- Keep examples simple and focused
- Think about what a beginner would need to understand

## Code of Conduct

- Be respectful and constructive
- Help others learn
- Assume good intentions
- Focus on what's best for learners

## Questions?

- Open a [GitHub Discussion](https://github.com/michaelrishiforrester/langgraph-k8s-troubleshooting-agent/discussions)
- Ask in [GitHub Issues](https://github.com/michaelrishiforrester/langgraph-k8s-troubleshooting-agent/issues)

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for helping make this learning resource better! 🚀
