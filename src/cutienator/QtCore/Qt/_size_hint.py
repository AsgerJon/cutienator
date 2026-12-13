"""
SizeHint is the enumerating class of 'Qt::SizeHint' of Qt, which Qt writes in
the namespace 'Qt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class SizeHint(CuteNum, inside='Qt'):
  """The enum 'Qt::SizeHint' of Qt, with the 5 names Qt gives in it."""

  MinimumSize = Kee[int](0)
  PreferredSize = Kee[int](1)
  MaximumSize = Kee[int](2)
  MinimumDescent = Kee[int](3)
  NSizeHints = Kee[int](4)
