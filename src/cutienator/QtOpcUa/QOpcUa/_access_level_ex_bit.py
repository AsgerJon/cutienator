"""
AccessLevelExBit is the enumerating class of 'QOpcUa::AccessLevelExBit' of
Qt, which Qt writes in the namespace 'QOpcUa'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ...cute import CuteFlags


class AccessLevelExBit(
    CuteFlags, number='unsigned int', scoped=True, inside='QOpcUa'):
  """
  The flags enum 'QOpcUa::AccessLevelExBit' of Qt, with the 14 names Qt gives
  in it. Qt names the type of its combinations 'QOpcUa::AccessLevelEx'. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  NULL = 0x0
  CurrentRead = 0x1
  CurrentWrite = 0x2
  HistoryRead = 0x4
  HistoryWrite = 0x8
  SemanticChange = 0x10
  StatusWrite = 0x20
  TimestampWrite = 0x40
  NonatomicRead = 0x100
  NonatomicWrite = 0x200
  WriteFullArrayOnly = 0x400
  NoSubDataTypes = 0x800
  NonVolatile = 0x1000
  Constant = 0x2000


#  The name Qt has for the combinations of AccessLevelExBit,
#  'QOpcUa::AccessLevelEx'.
AccessLevelEx = AccessLevelExBit
