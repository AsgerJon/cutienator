"""Starts Cute IDE, on a folder if one is named:

  PYTHONPATH=src python -m examples.cute_ide [FOLDER]
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys

from . import main

if __name__ == '__main__':
  sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else None))
