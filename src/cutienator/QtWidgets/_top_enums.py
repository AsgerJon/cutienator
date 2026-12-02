"""
The 3 enums Qt writes at the top of QtWidgets, inside no class and no
namespace, each a class here.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.TopEnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class Button(CuteNum):
  """The enum 'Button' of Qt, with the 8 names Qt gives in it."""

  NULL = Kee[int](0)
  Keyboard = Kee[int](1)
  Mouse = Kee[int](2)
  Wheel = Kee[int](4)
  ButtonMask = Kee[int](8)
  Up = Kee[int](16)
  Down = Kee[int](32)
  DirectionMask = Kee[int](64)


class EmitPolicy(CuteNum):
  """The enum 'EmitPolicy' of Qt, with the 3 names Qt gives in it."""

  EmitIfChanged = Kee[int](0)
  AlwaysEmit = Kee[int](1)
  NeverEmit = Kee[int](2)


class HeaderMode(CuteNum):
  """The enum 'HeaderMode' of Qt, with the 2 names Qt gives in it."""

  InitialNoSectionMemoryUsage = Kee[int](0)
  FlexibleWithSectionMemoryUsage = Kee[int](1)
