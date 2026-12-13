"""
AnchorPoint is the enumerating class of 'Qt::AnchorPoint' of Qt, which Qt
writes in the namespace 'Qt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class AnchorPoint(CuteNum, inside='Qt'):
  """The enum 'Qt::AnchorPoint' of Qt, with the 6 names Qt gives in it."""

  AnchorLeft = Kee[int](0)
  AnchorHorizontalCenter = Kee[int](1)
  AnchorRight = Kee[int](2)
  AnchorTop = Kee[int](3)
  AnchorVerticalCenter = Kee[int](4)
  AnchorBottom = Kee[int](5)
