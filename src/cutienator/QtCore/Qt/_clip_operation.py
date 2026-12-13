"""
ClipOperation is the enumerating class of 'Qt::ClipOperation' of Qt, which Qt
writes in the namespace 'Qt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class ClipOperation(CuteNum, inside='Qt'):
  """The enum 'Qt::ClipOperation' of Qt, with the 3 names Qt gives in it."""

  NoClip = Kee[int](0)
  ReplaceClip = Kee[int](1)
  IntersectClip = Kee[int](2)
