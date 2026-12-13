"""
PropertyFlags is the enumerating class of 'QtMocConstants::PropertyFlags' of
Qt, which Qt writes in the namespace 'QtMocConstants'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class PropertyFlags(CuteNum, inside='QtMocConstants'):
  """
  The enum 'QtMocConstants::PropertyFlags' of Qt, with the 17 names Qt gives
  in it.
  """

  Invalid = Kee[int](0)
  Readable = Kee[int](1)
  Writable = Kee[int](2)
  Resettable = Kee[int](4)
  EnumOrFlag = Kee[int](8)
  Alias = Kee[int](16)
  Virtual = Kee[int](32)
  Override = Kee[int](64)
  StdCppSet = Kee[int](256)
  Constant = Kee[int](1024)
  Final = Kee[int](2048)
  Designable = Kee[int](4096)
  Scriptable = Kee[int](16384)
  Stored = Kee[int](65536)
  User = Kee[int](1048576)
  Required = Kee[int](16777216)
  Bindable = Kee[int](33554432)
