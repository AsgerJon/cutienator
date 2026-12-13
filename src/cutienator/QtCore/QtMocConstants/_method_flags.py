"""
MethodFlags is the enumerating class of 'QtMocConstants::MethodFlags' of Qt,
which Qt writes in the namespace 'QtMocConstants'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class MethodFlags(CuteNum, inside='QtMocConstants'):
  """
  The enum 'QtMocConstants::MethodFlags' of Qt, with the 14 names Qt gives in
  it.
  """

  AccessPrivate = Kee[int](0)
  AccessProtected = Kee[int](1)
  AccessPublic = Kee[int](2)
  AccessMask = Kee[int](3)
  MethodMethod = Kee[int](0)
  MethodSignal = Kee[int](4)
  MethodSlot = Kee[int](8)
  MethodConstructor = Kee[int](12)
  MethodTypeMask = Kee[int](12)
  MethodCompatibility = Kee[int](16)
  MethodCloned = Kee[int](32)
  MethodScriptable = Kee[int](64)
  MethodRevisioned = Kee[int](128)
  MethodIsConst = Kee[int](256)
