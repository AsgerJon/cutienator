"""
DataFormat is the enumerating class of 'QtCanBus::DataFormat' of Qt, which Qt
writes in the namespace 'QtCanBus'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class DataFormat(CuteNum, scoped=True, inside='QtCanBus'):
  """
  The enum 'QtCanBus::DataFormat' of Qt, with the 5 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  SignedInteger = Kee[int](0)
  UnsignedInteger = Kee[int](1)
  Float = Kee[int](2)
  Double = Kee[int](3)
  AsciiString = Kee[int](4)
