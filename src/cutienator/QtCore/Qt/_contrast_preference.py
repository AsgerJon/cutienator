"""
ContrastPreference is the enumerating class of 'Qt::ContrastPreference' of
Qt, which Qt writes in the namespace 'Qt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class ContrastPreference(CuteNum, scoped=True, inside='Qt'):
  """
  The enum 'Qt::ContrastPreference' of Qt, with the 2 names Qt gives in it.
  C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  NoPreference = Kee[int](0)
  HighContrast = Kee[int](1)
