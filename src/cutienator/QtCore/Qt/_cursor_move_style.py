"""
CursorMoveStyle is the enumerating class of 'Qt::CursorMoveStyle' of Qt,
which Qt writes in the namespace 'Qt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class CursorMoveStyle(CuteNum, inside='Qt'):
  """
  The enum 'Qt::CursorMoveStyle' of Qt, with the 2 names Qt gives in it.
  """

  LogicalMoveStyle = Kee[int](0)
  VisualMoveStyle = Kee[int](1)
