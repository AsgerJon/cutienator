"""
WireTypes is the enumerating class of 'QtProtobuf::WireTypes' of Qt, which Qt
writes in the namespace 'QtProtobuf'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class WireTypes(CuteNum, scoped=True, inside='QtProtobuf'):
  """
  The enum 'QtProtobuf::WireTypes' of Qt, with the 7 names Qt gives in it.
  C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  Unknown = Kee[int](-1)
  Varint = Kee[int](0)
  Fixed64 = Kee[int](1)
  LengthDelimited = Kee[int](2)
  StartGroup = Kee[int](3)
  EndGroup = Kee[int](4)
  Fixed32 = Kee[int](5)
