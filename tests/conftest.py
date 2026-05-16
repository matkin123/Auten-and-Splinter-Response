"""Shared pytest fixtures and path setup."""
import sys
from pathlib import Path

# Allow tests to import from src/ at the repo root.
REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))
