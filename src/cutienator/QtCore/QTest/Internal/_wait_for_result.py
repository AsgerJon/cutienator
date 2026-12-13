"""
WaitForResult is the enumerating class of 'QTest::Internal::WaitForResult' of
Qt, which Qt writes in the namespace 'QTest::Internal'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ....cute import CuteNum


class WaitForResult(CuteNum, scoped=True, inside='QTest::Internal'):
  """
  The enum 'QTest::Internal::WaitForResult' of Qt, with the 3 names Qt gives
  in it. C++ keeps these names inside the enum, so the class that holds the
  enum does not have them.
  """

  Failed = Kee[int](-1)
  NotYet = Kee[int](0)
  Done = Kee[int](1)
