"""
MultiplexState is the enumerating class of 'QtCanBus::MultiplexState' of Qt,
which Qt writes in the namespace 'QtCanBus'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class MultiplexState(CuteNum, scoped=True, inside='QtCanBus'):
  """
  The enum 'QtCanBus::MultiplexState' of Qt, with the 4 names Qt gives in it.
  C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  NULL = Kee[int](0)
  MultiplexorSwitch = Kee[int](1)
  MultiplexedSignal = Kee[int](2)
  SwitchAndSignal = Kee[int](3)
