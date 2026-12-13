"""
NumericalPrecisionPolicy is the enumerating class of
'QSql::NumericalPrecisionPolicy' of Qt, which Qt writes in the namespace
'QSql'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class NumericalPrecisionPolicy(CuteNum, inside='QSql'):
  """
  The enum 'QSql::NumericalPrecisionPolicy' of Qt, with the 4 names Qt gives
  in it.
  """

  LowPrecisionInt32 = Kee[int](1)
  LowPrecisionInt64 = Kee[int](2)
  LowPrecisionDouble = Kee[int](4)
  HighPrecision = Kee[int](0)
