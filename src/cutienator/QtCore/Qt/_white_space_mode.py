"""
WhiteSpaceMode is the enumerating class of 'Qt::WhiteSpaceMode' of Qt, which
Qt writes in the namespace 'Qt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class WhiteSpaceMode(CuteNum, inside='Qt'):
  """The enum 'Qt::WhiteSpaceMode' of Qt, with the 4 names Qt gives in it."""

  WhiteSpaceNormal = Kee[int](0)
  WhiteSpacePre = Kee[int](1)
  WhiteSpaceNoWrap = Kee[int](2)
  WhiteSpaceModeUndefined = Kee[int](-1)
