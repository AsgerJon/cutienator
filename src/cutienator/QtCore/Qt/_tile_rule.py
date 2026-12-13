"""
TileRule is the enumerating class of 'Qt::TileRule' of Qt, which Qt writes in
the namespace 'Qt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class TileRule(CuteNum, inside='Qt'):
  """The enum 'Qt::TileRule' of Qt, with the 3 names Qt gives in it."""

  StretchTile = Kee[int](0)
  RepeatTile = Kee[int](1)
  RoundTile = Kee[int](2)
