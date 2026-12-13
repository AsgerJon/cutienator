"""
TimestampsToReturn is the enumerating class of 'QOpcUa::TimestampsToReturn'
of Qt, which Qt writes in the namespace 'QOpcUa'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class TimestampsToReturn(CuteNum, scoped=True, inside='QOpcUa'):
  """
  The enum 'QOpcUa::TimestampsToReturn' of Qt, with the 5 names Qt gives in
  it. C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  Source = Kee[int](0)
  Server = Kee[int](1)
  Both = Kee[int](2)
  Neither = Kee[int](4)
  Invalid = Kee[int](5)
