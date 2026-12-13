"""
AccessSemantics is the enumerating class of 'QQmlSA::AccessSemantics' of Qt,
which Qt writes in the namespace 'QQmlSA'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class AccessSemantics(CuteNum, scoped=True, inside='QQmlSA'):
  """
  The enum 'QQmlSA::AccessSemantics' of Qt, with the 4 names Qt gives in it.
  C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  Reference = Kee[int](0)
  Value = Kee[int](1)
  NULL = Kee[int](2)
  Sequence = Kee[int](3)
