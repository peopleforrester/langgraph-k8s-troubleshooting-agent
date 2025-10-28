# Setup Guide - LangGraph K8s Troubleshooting Agent

This guide will walk you through setting up your development environment for the LangGraph K8s Troubleshooting Agent curriculum.

## Prerequisites

Before you begin, ensure you have:

### Required
- **Python 3.10 or higher** - [Download Python](https://www.python.org/downloads/)
- **Git** - [Install Git](https://git-scm.com/downloads)
- **Text editor or IDE** - VS Code, PyCharm, or your preferred editor
- **Terminal/Command Line** access

### Recommended
- **Basic Python knowledge** - Understanding of functions, classes, and type hints
- **Basic Kubernetes knowledge** - Familiarity with pods, services, deployments
- **Basic understanding of LLMs** - What they are and how they work

---

## Step 1: Clone the Repository

```bash
# Clone the repository
git clone https://github.com/michaelrishiforrester/langgraph-k8s-troubleshooting-agent.git

# Navigate to the project directory
cd langgraph-k8s-troubleshooting-agent

# Verify you're in the right place
ls -la
# You should see: section-20, section-30, ..., docs, tests, README.md
```

---

## Step 2: Set Up Python Virtual Environment

### On macOS/Linux

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# You should see (venv) in your terminal prompt
```

### On Windows

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# You should see (venv) in your terminal prompt
```

### Verify Activation

```bash
# Check Python version
python --version
# Should be 3.10 or higher

# Check pip is using virtual environment
which pip  # macOS/Linux
where pip  # Windows
# Should point to your venv directory
```

---

## Step 3: Install Dependencies

### Option 1: Using pip (Standard)

```bash
# Upgrade pip
pip install --upgrade pip

# Install all dependencies
pip install -r requirements.txt

# This will take a few minutes...
```

### Option 2: Using uv (Faster, Recommended)

```bash
# Install uv if not already installed
pip install uv

# Install dependencies with uv (much faster!)
uv pip install -r requirements.txt
```

### Verify Installation

```bash
# Test LangGraph installation
python -c "import langgraph; print(langgraph.__version__)"
# Should print version number (e.g., 1.0.0)

# Test LangChain installation
python -c "import langchain; print(langchain.__version__)"
# Should print version number

# List installed packages
pip list | grep lang
# Should show langgraph, langchain, langchain-core, etc.
```

---

## Step 4: Get API Keys

You'll need API keys for the following services:

### 4.1 OpenAI API Key (Required)

1. Go to [OpenAI Platform](https://platform.openai.com/api-keys)
2. Sign up or log in
3. Click "Create new secret key"
4. Copy the key (starts with `sk-...`)
5. **Save it securely** - you won't be able to see it again

**Cost**: ~$0.01-0.10 per query depending on model and complexity

### 4.2 Tavily API Key (Required)

1. Go to [Tavily](https://tavily.com)
2. Sign up for a free account
3. Navigate to API Keys section
4. Copy your API key (starts with `tvly-...`)

**Cost**: Free tier includes 1,000 searches/month

### 4.3 LangSmith API Key (Optional but Recommended)

1. Go to [LangSmith](https://smith.langchain.com)
2. Sign up for a free account
3. Go to Settings → API Keys
4. Create a new API key
5. Copy the key (starts with `ls_...`)

**Cost**: Free tier includes 5,000 traces/month

---

## Step 5: Configure Environment Variables

```bash
# Copy the example environment file
cp .env.example .env

# Open .env in your text editor
nano .env  # or vim .env, or open with VS Code
```

Edit the `.env` file with your actual API keys:

```bash
# OpenAI API Configuration
OPENAI_API_KEY=sk-your-actual-openai-key-here

# Tavily Search API Configuration
TAVILY_API_KEY=tvly-your-actual-tavily-key-here

# LangSmith Configuration (Optional)
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=ls-your-actual-langsmith-key-here
LANGCHAIN_PROJECT=k8s-troubleshooter

# LangGraph Configuration
LANGGRAPH_ENV=development
```

**Important**: Never commit your `.env` file to git! It's already in `.gitignore`.

### Verify Environment Variables

```bash
# Test loading environment variables
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('OpenAI Key:', os.getenv('OPENAI_API_KEY')[:10]+'...')"
# Should print the first 10 characters of your key
```

---

## Step 6: Verify Installation

Let's make sure everything is working:

### Create a Test Script

Create a file called `test_setup.py`:

```python
"""Test script to verify setup"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Check imports
try:
    import langgraph
    print("✅ LangGraph imported successfully")
    print(f"   Version: {langgraph.__version__}")
except ImportError as e:
    print(f"❌ LangGraph import failed: {e}")

try:
    import langchain
    print("✅ LangChain imported successfully")
    print(f"   Version: {langchain.__version__}")
except ImportError as e:
    print(f"❌ LangChain import failed: {e}")

try:
    from langchain_openai import ChatOpenAI
    print("✅ LangChain OpenAI imported successfully")
except ImportError as e:
    print(f"❌ LangChain OpenAI import failed: {e}")

try:
    from tavily import TavilyClient
    print("✅ Tavily imported successfully")
except ImportError as e:
    print(f"❌ Tavily import failed: {e}")

# Check API keys
openai_key = os.getenv("OPENAI_API_KEY")
if openai_key and openai_key.startswith("sk-"):
    print("✅ OpenAI API key is set")
else:
    print("❌ OpenAI API key is missing or invalid")

tavily_key = os.getenv("TAVILY_API_KEY")
if tavily_key and tavily_key.startswith("tvly-"):
    print("✅ Tavily API key is set")
else:
    print("❌ Tavily API key is missing or invalid")

langsmith_key = os.getenv("LANGCHAIN_API_KEY")
if langsmith_key:
    print("✅ LangSmith API key is set (optional)")
else:
    print("⚠️  LangSmith API key not set (optional)")

print("\n🎉 Setup verification complete!")
```

### Run the Test

```bash
python test_setup.py
```

You should see all green checkmarks (✅). If you see any red X marks (❌), review the corresponding step above.

---

## Step 7: Test with Section 20

Let's make sure you can run the first section:

```bash
# Navigate to Section 20 solution
cd section-20/solution

# Run the agent
python agent.py
```

You should see output like:
```
🚀 K8s Troubleshooter v0.1 - Hello World

❓ Question: What is a pod?
💡 Answer: A Pod is the smallest deployable unit in Kubernetes...
```

If this works, congratulations! Your environment is set up correctly.

---

## Step 8: Install Development Tools (Optional)

For better development experience:

### Code Formatting and Linting

```bash
# Install development dependencies
pip install flake8 mypy black pytest

# Test black (code formatter)
black --version

# Test flake8 (linter)
flake8 --version

# Test mypy (type checker)
mypy --version
```

### VS Code Extensions (Recommended)

If you're using VS Code, install these extensions:
- **Python** (Microsoft)
- **Pylance** (Microsoft)
- **Python Indent** (Kevin Rose)
- **GitLens** (GitKraken)
- **Better Comments** (Aaron Bond)

### LangGraph Studio (Optional)

For visual debugging:

```bash
# Install LangGraph Studio
pip install langgraph-studio

# Launch (in project directory)
langgraph dev

# Open browser to http://localhost:8000
```

---

## Troubleshooting

See [troubleshooting.md](./troubleshooting.md) for common issues and solutions.

### Quick Fixes

**Problem**: `ModuleNotFoundError: No module named 'langgraph'`
**Solution**: Make sure your virtual environment is activated and run `pip install -r requirements.txt`

**Problem**: `ImportError: cannot import name 'ChatOpenAI'`
**Solution**: Run `pip install langchain-openai`

**Problem**: API key errors
**Solution**:
1. Check `.env` file exists and has correct keys
2. Make sure keys don't have quotes around them
3. Restart your terminal/IDE after changing `.env`

**Problem**: Python version too old
**Solution**: Install Python 3.10 or higher from [python.org](https://python.org)

---

## Next Steps

1. ✅ Complete this setup guide
2. 📖 Read `docs/curriculum-outline.md` to understand the learning path
3. 🚀 Start with Section 20 by opening `section-20/README.md`
4. 💻 Try implementing the starter code yourself
5. 🧪 Check your work against the solution

---

## Getting Help

If you run into issues:

1. **Check** `docs/troubleshooting.md` for common problems
2. **Review** the error message carefully
3. **Search** the error message online
4. **Ask** in GitHub Issues or Discussions
5. **Share** the exact error message and steps to reproduce

---

## System Requirements

### Minimum
- **RAM**: 4GB
- **Disk Space**: 2GB free
- **Internet**: Required for API calls
- **OS**: macOS, Linux, or Windows 10+

### Recommended
- **RAM**: 8GB or more
- **Disk Space**: 5GB free
- **Internet**: Stable broadband connection
- **OS**: Latest version

---

## Cost Estimates

### Free Tier (Testing Only)
- OpenAI: $5 free credit (expires after 3 months)
- Tavily: 1,000 searches/month free
- LangSmith: 5,000 traces/month free

### Typical Course Costs
- **Section 20-40**: ~$1-2 (minimal LLM usage)
- **Section 50-70**: ~$3-5 (more LLM calls)
- **Section 80**: ~$2-3 (testing and refinement)
- **Total**: ~$5-10 for entire curriculum

### Tips to Minimize Costs
- Use GPT-4o-mini instead of GPT-4 (10x cheaper)
- Limit test runs during development
- Use LangSmith to analyze expensive calls
- Cache search results when possible

---

**You're all set!** 🎉

Proceed to Section 20 and start building your K8s troubleshooting agent!
