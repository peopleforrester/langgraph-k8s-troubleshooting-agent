#!/bin/bash
# ABOUTME: Install git hooks for API key protection
# ABOUTME: Run this once after cloning the repository to enable security checks

set -e

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}🔧 Installing git hooks...${NC}"
echo ""

# Get the repository root
REPO_ROOT=$(git rev-parse --show-toplevel 2>/dev/null)

if [ -z "$REPO_ROOT" ]; then
    echo "Error: Not in a git repository"
    exit 1
fi

HOOKS_DIR="$REPO_ROOT/.git/hooks"
SOURCE_HOOKS_DIR="$REPO_ROOT/scripts/hooks"

# Check if source hooks exist
if [ ! -d "$SOURCE_HOOKS_DIR" ]; then
    echo "Error: Source hooks directory not found: $SOURCE_HOOKS_DIR"
    exit 1
fi

# Install pre-commit hook
if [ -f "$SOURCE_HOOKS_DIR/pre-commit" ]; then
    echo "Installing pre-commit hook..."
    cp "$SOURCE_HOOKS_DIR/pre-commit" "$HOOKS_DIR/pre-commit"
    chmod +x "$HOOKS_DIR/pre-commit"
    echo "  ✓ pre-commit hook installed"
else
    echo "Warning: pre-commit hook not found in $SOURCE_HOOKS_DIR"
fi

echo ""
echo -e "${GREEN}✅ Git hooks installed successfully!${NC}"
echo ""
echo "The pre-commit hook will now:"
echo "  • Scan staged files for API keys and secrets"
echo "  • Block commits containing hardcoded credentials"
echo "  • Help prevent accidental credential leaks"
echo ""
echo "To test it, try committing a file with an API key pattern."
echo ""
