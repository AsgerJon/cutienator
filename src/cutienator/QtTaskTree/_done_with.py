"""
DoneWith is the enumerating class of 'QtTaskTree::DoneWith' of Qt, which Qt
writes in the namespace 'QtTaskTree'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class DoneWith(CuteNum, scoped=True, inside='QtTaskTree'):
  """
  The enum 'QtTaskTree::DoneWith' of Qt, with the 3 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  Success = Kee[int](0)
  Error = Kee[int](1)
  Cancel = Kee[int](2)
