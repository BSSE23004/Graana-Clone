#!/usr/bin/env python3
"""Calculate Assignment 3 results from actual JMeter CSV output."""

from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).resolve().parent / "scripts" / "analyze-results.py"), run_name="__main__")
