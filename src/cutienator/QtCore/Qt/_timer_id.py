"""
TimerId is the enumerating class of 'Qt::TimerId' of Qt, which Qt writes in
the namespace 'Qt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class TimerId(CuteNum, scoped=True, inside='Qt'):
  """
  The enum 'Qt::TimerId' of Qt, with the 1 names Qt gives in it. C++ keeps
  these names inside the enum, so the class that holds the enum does not have
  them.
  """

  Invalid = Kee[int](0)
