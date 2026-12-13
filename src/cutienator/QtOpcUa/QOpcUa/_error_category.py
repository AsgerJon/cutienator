"""
ErrorCategory is the enumerating class of 'QOpcUa::ErrorCategory' of Qt,
which Qt writes in the namespace 'QOpcUa'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class ErrorCategory(CuteNum, scoped=True, inside='QOpcUa'):
  """
  The enum 'QOpcUa::ErrorCategory' of Qt, with the 8 names Qt gives in it.
  C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  NoError = Kee[int](0)
  NodeError = Kee[int](1)
  AttributeError = Kee[int](2)
  PermissionError = Kee[int](3)
  ArgumentError = Kee[int](4)
  TypeError = Kee[int](5)
  ConnectionError = Kee[int](6)
  UnspecifiedError = Kee[int](7)
