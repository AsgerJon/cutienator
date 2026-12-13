"""
WriteMaskBit is the enumerating class of 'QOpcUa::WriteMaskBit' of Qt, which
Qt writes in the namespace 'QOpcUa'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ...cute import CuteFlags


class WriteMaskBit(
    CuteFlags, number='unsigned int', scoped=True, inside='QOpcUa'):
  """
  The flags enum 'QOpcUa::WriteMaskBit' of Qt, with the 27 names Qt gives in
  it. Qt names the type of its combinations 'QOpcUa::WriteMask'. C++ keeps
  these names inside the enum, so the class that holds the enum does not have
  them.
  """

  NULL = 0x0
  AccessLevel = 0x1
  ArrayDimensions = 0x2
  BrowseName = 0x4
  ContainsNoLoops = 0x8
  DataType = 0x10
  Description = 0x20
  DisplayName = 0x40
  EventNotifier = 0x80
  Executable = 0x100
  Historizing = 0x200
  InverseName = 0x400
  IsAbstract = 0x800
  MinimumSamplingInterval = 0x1000
  NodeClass = 0x2000
  NodeId = 0x4000
  Symmetric = 0x8000
  UserAccessLevel = 0x10000
  UserExecutable = 0x20000
  UserWriteMask = 0x40000
  ValueRank = 0x80000
  WriteMask = 0x100000
  ValueForVariableType = 0x200000
  DataTypeDefinition = 0x400000
  RolePermissions = 0x800000
  AccessRestrictions = 0x1000000
  AccessLevelEx = 0x2000000


#  The name Qt has for the combinations of WriteMaskBit,
#  'QOpcUa::WriteMask'.
WriteMask = WriteMaskBit
