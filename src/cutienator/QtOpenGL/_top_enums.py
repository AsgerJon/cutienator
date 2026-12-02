"""
The 1 enums Qt writes at the top of QtOpenGL, inside no class and no
namespace, each a class here.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.TopEnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class EngineMode(CuteNum):
  """The enum 'EngineMode' of Qt, with the 5 names Qt gives in it."""

  ImageDrawingMode = Kee[int](0)
  TextDrawingMode = Kee[int](1)
  BrushDrawingMode = Kee[int](2)
  ImageArrayDrawingMode = Kee[int](3)
  ImageOpacityArrayDrawingMode = Kee[int](4)
