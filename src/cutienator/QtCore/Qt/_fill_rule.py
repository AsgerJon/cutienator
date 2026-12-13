"""
FillRule is the enumerating class of 'Qt::FillRule' of Qt, which Qt writes in
the namespace 'Qt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class FillRule(CuteNum, inside='Qt'):
  """The enum 'Qt::FillRule' of Qt, with the 2 names Qt gives in it."""

  OddEvenFill = Kee[int](0)
  WindingFill = Kee[int](1)
