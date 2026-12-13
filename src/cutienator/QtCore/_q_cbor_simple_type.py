"""
QCborSimpleType is the enumerating class of 'QCborSimpleType' of Qt, which Qt
writes at the top of QtCore, in no class and no namespace.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class QCborSimpleType(CuteNum, scoped=True):
  """
  The enum 'QCborSimpleType' of Qt, with the 4 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  FALSE = Kee[int](20)
  TRUE = Kee[int](21)
  Null = Kee[int](22)
  Undefined = Kee[int](23)
