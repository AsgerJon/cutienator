"""
ScopeType is the enumerating class of 'QQmlSA::ScopeType' of Qt, which Qt
writes in the namespace 'QQmlSA'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class ScopeType(CuteNum, scoped=True, inside='QQmlSA'):
  """
  The enum 'QQmlSA::ScopeType' of Qt, with the 8 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  JSFunctionScope = Kee[int](0)
  JSLexicalScope = Kee[int](1)
  QMLScope = Kee[int](2)
  GroupedPropertyScope = Kee[int](3)
  AttachedPropertyScope = Kee[int](4)
  EnumScope = Kee[int](5)
  BindingFunctionScope = Kee[int](6)
  SignalHandlerFunctionScope = Kee[int](7)
