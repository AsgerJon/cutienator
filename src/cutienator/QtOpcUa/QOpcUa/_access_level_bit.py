"""
AccessLevelBit is the enumerating class of 'QOpcUa::AccessLevelBit' of Qt,
which Qt writes in the namespace 'QOpcUa'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ...cute import CuteFlags


class AccessLevelBit(
    CuteFlags, number='unsigned char', scoped=True, inside='QOpcUa'):
  """
  The flags enum 'QOpcUa::AccessLevelBit' of Qt, with the 8 names Qt gives in
  it. Qt names the type of its combinations 'QOpcUa::AccessLevel'. C++ keeps
  these names inside the enum, so the class that holds the enum does not have
  them.
  """

  NULL = 0x0
  CurrentRead = 0x1
  CurrentWrite = 0x2
  HistoryRead = 0x4
  HistoryWrite = 0x8
  SemanticChange = 0x10
  StatusWrite = 0x20
  TimestampWrite = 0x40


#  The name Qt has for the combinations of AccessLevelBit,
#  'QOpcUa::AccessLevel'.
AccessLevel = AccessLevelBit
