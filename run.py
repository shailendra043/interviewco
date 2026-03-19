#!/usr/bin/env python3
"""
InterviewHelperAI - Main entry point
Real-time AI interview assistant
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.cli import main

if __name__ == "__main__":
    main()
