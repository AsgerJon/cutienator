"""
MethodType is the enumerating class of 'QQmlSA::MethodType' of Qt, which Qt
writes in the namespace 'QQmlSA'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class MethodType(CuteNum, scoped=True, inside='QQmlSA'):
  """
  The enum 'QQmlSA::MethodType' of Qt, with the 4 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  Signal = Kee[int](0)
  Slot = Kee[int](1)
  Method = Kee[int](2)
  StaticMethod = Kee[int](3)
