"""
The 1 enums Qt writes at the top of QtGraphs, inside no class and no
namespace, each a class here.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.TopEnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class GradientType(CuteNum, scoped=True):
  """
  The enum 'GradientType' of Qt, with the 3 names Qt gives in it. C++ keeps
  these names inside the enum, so the class that holds the enum does not have
  them.
  """

  Base = Kee[int](0)
  Single = Kee[int](1)
  Multi = Kee[int](2)
