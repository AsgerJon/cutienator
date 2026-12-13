"""
Location is the enumerating class of 'QSql::Location' of Qt, which Qt writes
in the namespace 'QSql'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class Location(CuteNum, inside='QSql'):
  """The enum 'QSql::Location' of Qt, with the 2 names Qt gives in it."""

  BeforeFirstRow = Kee[int](-1)
  AfterLastRow = Kee[int](-2)
