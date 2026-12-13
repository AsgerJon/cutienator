"""
GuardValues is the enumerating class of 'QtGlobalStatic::GuardValues' of Qt,
which Qt writes in the namespace 'QtGlobalStatic'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class GuardValues(CuteNum, inside='QtGlobalStatic'):
  """
  The enum 'QtGlobalStatic::GuardValues' of Qt, with the 4 names Qt gives in
  it.
  """

  Destroyed = Kee[int](-2)
  Initialized = Kee[int](-1)
  Uninitialized = Kee[int](0)
  Initializing = Kee[int](1)
