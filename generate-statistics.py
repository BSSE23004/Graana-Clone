#!/usr/bin/env python3
"""Backward-compatible entry point for the CSV-backed analysis."""

from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).resolve().parent / "scripts" / "analyze-results.py"), run_name="__main__")
