#!/usr/bin/env python3
"""
ABOUTME: Automated setup verification script for LangGraph K8s Troubleshooting Agent
ABOUTME: Checks all dependencies, API keys, and environment configuration for course readiness
"""

import sys
import os
from pathlib import Path
from shutil import which


def check_python_version():
    """Check if Python version is 3.10 or higher."""
    print("🔍 Checking Python version...")
    if sys.version_info < (3, 10):
        print(f"❌ Python 3.10+ required, found {sys.version_info.major}.{sys.version_info.minor}")
        return False
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
    return True


def check_core_imports():
    """Check if all core dependencies can be imported."""
    print("\n🔍 Checking core dependencies...")
    errors = []

    # LangGraph
    try:
        import langgraph
        try:
            print(f"✅ LangGraph {langgraph.__version__}")
        except AttributeError:
            print("✅ LangGraph")
    except ImportError as e:
        errors.append(f"❌ LangGraph not installed: {e}")

    # LangChain
    try:
        from langchain_openai import ChatOpenAI
        print("✅ LangChain OpenAI")
    except ImportError as e:
        errors.append(f"❌ langchain-openai not installed: {e}")

    try:
        import langchain
        print(f"✅ LangChain {langchain.__version__}")
    except ImportError as e:
        errors.append(f"❌ LangChain not installed: {e}")

    # Tavily
    try:
        from tavily import TavilyClient
        print("✅ Tavily Python SDK")
    except ImportError as e:
        errors.append(f"❌ tavily-python not installed: {e}")

    # Python-dotenv
    try:
        import dotenv
        print("✅ python-dotenv")
    except ImportError as e:
        errors.append(f"❌ python-dotenv not installed: {e}")

    # Pydantic
    try:
        import pydantic
        print(f"✅ Pydantic {pydantic.__version__}")
    except ImportError as e:
        errors.append(f"❌ pydantic not installed: {e}")

    # Tiktoken
    try:
        import tiktoken
        print(f"✅ Tiktoken {tiktoken.__version__}")
    except ImportError as e:
        errors.append(f"❌ tiktoken not installed: {e}")

    return errors


def check_optional_imports():
    """Check optional dependencies and warn if missing."""
    print("\n🔍 Checking optional dependencies...")
    warnings = []

    # LangSmith
    try:
        import langsmith
        print(f"✅ LangSmith {langsmith.__version__}")
    except ImportError:
        warnings.append("⚠️  langsmith not installed (needed for Section 60+)")

    # Pytest
    try:
        import pytest
        print(f"✅ Pytest {pytest.__version__}")
    except ImportError:
        warnings.append("⚠️  pytest not installed (needed for running tests)")

    return warnings


def check_langgraph_cli():
    """Check if langgraph CLI is installed."""
    print("\n🔍 Checking LangGraph CLI...")
    if which("langgraph"):
        # Try to get version
        import subprocess
        try:
            result = subprocess.run(
                ["langgraph", "--version"],
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                version = result.stdout.strip()
                print(f"✅ LangGraph CLI ({version})")
                return True, []
            else:
                return False, ["⚠️  langgraph CLI found but version check failed"]
        except Exception as e:
            return False, [f"⚠️  langgraph CLI found but error checking version: {e}"]
    else:
        return False, ["⚠️  langgraph CLI not found (needed for Section 40+)"]


def check_env_file():
    """Check if .env file exists and has required keys."""
    print("\n🔍 Checking .env configuration...")
    errors = []
    warnings = []

    # Check if .env exists
    env_path = Path(".env")
    if not env_path.exists():
        errors.append("❌ .env file missing (copy from .env.example)")
        return errors, warnings

    print("✅ .env file exists")

    # Load environment variables
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except Exception as e:
        errors.append(f"❌ Error loading .env file: {e}")
        return errors, warnings

    # Check OpenAI API key
    openai_key = os.getenv("OPENAI_API_KEY")
    if openai_key and openai_key.startswith("sk-"):
        print("✅ OpenAI API key configured")
    elif openai_key and openai_key != "your_openai_api_key_here":
        warnings.append("⚠️  OpenAI API key format looks unusual (should start with 'sk-')")
    else:
        errors.append("❌ OPENAI_API_KEY missing or not set in .env")

    # Check Tavily API key
    tavily_key = os.getenv("TAVILY_API_KEY")
    if tavily_key and tavily_key.startswith("tvly-"):
        print("✅ Tavily API key configured")
    elif tavily_key and tavily_key != "your_tavily_api_key_here":
        warnings.append("⚠️  Tavily API key format looks unusual (should start with 'tvly-')")
    else:
        errors.append("❌ TAVILY_API_KEY missing or not set in .env")

    # Check LangSmith (optional but recommended)
    langsmith_key = os.getenv("LANGCHAIN_API_KEY")
    langsmith_tracing = os.getenv("LANGCHAIN_TRACING_V2")

    if langsmith_key and langsmith_key.startswith("lsv2_"):
        print("✅ LangSmith API key configured")
        if langsmith_tracing == "true":
            print("✅ LangSmith tracing enabled")
        else:
            warnings.append("⚠️  LangSmith key set but LANGCHAIN_TRACING_V2 not 'true'")
    else:
        warnings.append("⚠️  LangSmith not configured (optional, but recommended for Section 60+)")

    return errors, warnings


def print_summary(all_errors, all_warnings):
    """Print final summary of verification."""
    print("\n" + "="*70)

    if all_errors:
        print(f"❌ {len(all_errors)} ERROR(S) FOUND:\n")
        for error in all_errors:
            print(f"  {error}")
        print("\n📖 Fix these issues before starting:")
        print("   - See docs/setup-guide.md for detailed instructions")
        print("   - See section_10/README.md for step-by-step setup")
        print("   - Check .env.example for environment variable template")
        return 1

    if all_warnings:
        print(f"⚠️  {len(all_warnings)} WARNING(S):\n")
        for warning in all_warnings:
            print(f"  {warning}")
        print("\n✅ Core setup complete! You can start with Section 20.")
        print("   Install optional tools before Sections 40 and 60.")
        print("\n📚 Next steps:")
        print("   1. Review section_10/README.md for course overview")
        print("   2. Start coding: cd section_20/solution && python agent.py")
        print("   3. Install langgraph CLI before Section 40:")
        print("      uv pip install 'langgraph-cli[inmem]'")
        print("   4. Configure LangSmith before Section 60 (optional)")
        return 0

    print("🎉 PERFECT! All systems ready!\n")
    print("✅ All dependencies installed")
    print("✅ Environment configured correctly")
    print("✅ API keys validated")
    print("✅ Ready for all sections (10-80)")
    print("\n📚 Next steps:")
    print("   1. Review: section_10/README.md (course overview)")
    print("   2. Start:  cd section_20/solution && python agent.py")
    print("   3. Test:   uv run python -m pytest tests/test_section_20.py -v")
    print("\n🚀 Happy learning!")
    return 0


def main():
    """Run all verification checks."""
    print("="*70)
    print("🔍 LangGraph K8s Troubleshooting Agent - Setup Verification")
    print("="*70)

    all_errors = []
    all_warnings = []

    # 1. Check Python version
    if not check_python_version():
        all_errors.append("❌ Python version too old")

    # 2. Check core dependencies
    import_errors = check_core_imports()
    all_errors.extend(import_errors)

    # 3. Check optional dependencies
    import_warnings = check_optional_imports()
    all_warnings.extend(import_warnings)

    # 4. Check LangGraph CLI
    cli_ok, cli_messages = check_langgraph_cli()
    if cli_ok:
        pass  # Already printed success
    else:
        all_warnings.extend(cli_messages)

    # 5. Check .env file
    env_errors, env_warnings = check_env_file()
    all_errors.extend(env_errors)
    all_warnings.extend(env_warnings)

    # 6. Print summary
    return print_summary(all_errors, all_warnings)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n\n⚠️  Verification interrupted by user")
        sys.exit(130)
    except Exception as e:
        print(f"\n\n❌ Unexpected error during verification: {e}")
        print("   Please report this issue on GitHub")
        sys.exit(1)
