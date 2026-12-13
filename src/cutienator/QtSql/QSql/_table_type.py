"""
TableType is the enumerating class of 'QSql::TableType' of Qt, which Qt
writes in the namespace 'QSql'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class TableType(CuteNum, inside='QSql'):
  """The enum 'QSql::TableType' of Qt, with the 4 names Qt gives in it."""

  Tables = Kee[int](1)
  SystemTables = Kee[int](2)
  Views = Kee[int](4)
  AllTables = Kee[int](255)
