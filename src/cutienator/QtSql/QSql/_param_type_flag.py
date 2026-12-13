"""
ParamTypeFlag is the enumerating class of 'QSql::ParamTypeFlag' of Qt, which
Qt writes in the namespace 'QSql'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ...cute import CuteFlags


class ParamTypeFlag(CuteFlags, inside='QSql'):
  """
  The flags enum 'QSql::ParamTypeFlag' of Qt, with the 4 names Qt gives in
  it. Qt names the type of its combinations 'QSql::ParamType'.
  """

  In = 0x1
  Out = 0x2
  InOut = 0x3
  Binary = 0x4


#  The name Qt has for the combinations of ParamTypeFlag, 'QSql::ParamType'.
ParamType = ParamTypeFlag
