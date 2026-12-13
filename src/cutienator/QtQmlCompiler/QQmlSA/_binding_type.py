"""
BindingType is the enumerating class of 'QQmlSA::BindingType' of Qt, which Qt
writes in the namespace 'QQmlSA'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class BindingType(CuteNum, scoped=True, inside='QQmlSA'):
  """
  The enum 'QQmlSA::BindingType' of Qt, with the 14 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  Invalid = Kee[int](0)
  BoolLiteral = Kee[int](1)
  NumberLiteral = Kee[int](2)
  StringLiteral = Kee[int](3)
  RegExpLiteral = Kee[int](4)
  Null = Kee[int](5)
  Translation = Kee[int](6)
  TranslationById = Kee[int](7)
  Script = Kee[int](8)
  Object = Kee[int](9)
  Interceptor = Kee[int](10)
  ValueSource = Kee[int](11)
  AttachedProperty = Kee[int](12)
  GroupProperty = Kee[int](13)
