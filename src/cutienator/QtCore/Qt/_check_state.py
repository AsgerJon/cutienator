"""
CheckState is the enumerating class of 'Qt::CheckState' of Qt, which Qt
writes in the namespace 'Qt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class CheckState(CuteNum, inside='Qt'):
  """The enum 'Qt::CheckState' of Qt, with the 3 names Qt gives in it."""

  Unchecked = Kee[int](0)
  PartiallyChecked = Kee[int](1)
  Checked = Kee[int](2)
