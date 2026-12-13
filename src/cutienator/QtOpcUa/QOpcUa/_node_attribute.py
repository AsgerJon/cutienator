"""
NodeAttribute is the enumerating class of 'QOpcUa::NodeAttribute' of Qt,
which Qt writes in the namespace 'QOpcUa'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ...cute import CuteFlags


class NodeAttribute(CuteFlags, scoped=True, inside='QOpcUa'):
  """
  The flags enum 'QOpcUa::NodeAttribute' of Qt, with the 28 names Qt gives in
  it. Qt names the type of its combinations 'QOpcUa::NodeAttributes'. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  NULL = 0x0
  NodeId = 0x1
  NodeClass = 0x2
  BrowseName = 0x4
  DisplayName = 0x8
  Description = 0x10
  WriteMask = 0x20
  UserWriteMask = 0x40
  IsAbstract = 0x80
  Symmetric = 0x100
  InverseName = 0x200
  ContainsNoLoops = 0x400
  EventNotifier = 0x800
  Value = 0x1000
  DataType = 0x2000
  ValueRank = 0x4000
  ArrayDimensions = 0x8000
  AccessLevel = 0x10000
  UserAccessLevel = 0x20000
  MinimumSamplingInterval = 0x40000
  Historizing = 0x80000
  Executable = 0x100000
  UserExecutable = 0x200000
  DataTypeDefinition = 0x400000
  RolePermissions = 0x800000
  UserRolePermissions = 0x1000000
  AccessRestrictions = 0x2000000
  AccessLevelEx = 0x4000000


#  The name Qt has for the combinations of NodeAttribute,
#  'QOpcUa::NodeAttributes'.
NodeAttributes = NodeAttribute
