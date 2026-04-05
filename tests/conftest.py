# ABOUTME: Shared pytest fixtures for all test sections
# ABOUTME: Provides common mock objects and test state configurations

import os

# Ensure test environment has mock API keys to prevent import-time failures
os.environ.setdefault("OPENAI_API_KEY", "test-openai-key-not-real")
os.environ.setdefault("TAVILY_API_KEY", "test-tavily-key-not-real")
os.environ.setdefault("LANGCHAIN_TRACING_V2", "false")
