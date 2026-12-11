"""
The example programs of cutienator, each a package run from the root
of the repository, once the target files of the parts it uses are built
on the machine:

  PYTHONPATH=src python -m examples.cute_paint
  PYTHONPATH=src python -m examples.cute_video
  PYTHONPATH=src python -m examples.cutie_py [FOLDER]
  PYTHONPATH=src python -m examples.rain_work [FILE.rain]

- 'cute_paint': a painting program with layers, tools and filters.
- 'cute_video': a video editor with a timeline.
- 'cutie_py': an editor of Python with the tools of an IDE: analysis
  as you type, navigation, find in files, runs, a debugger, git's
  changes, a style of code with reformat, and actions on save.
- 'rain_work': RainWork, a plotter of curves, regions, integrals,
  direction fields and complex maps, whose parameters play as
  animations; it needs numpy.
- 'cute_kit': what the first three are built of, which works without
  signals: the menus and their commands, the theme, a bar setting a
  number, a row of icon buttons, the history of steps to undo, lists of
  rows that draw themselves, and a field of text that tells of its
  keys.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations
