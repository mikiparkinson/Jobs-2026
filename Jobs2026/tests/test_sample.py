import os
import sys

# Ensure src is importable when running tests from the project root
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from jobs2026 import greet


def test_greet():
    assert greet("Alice") == "Hello, Alice from Jobs2026!"
