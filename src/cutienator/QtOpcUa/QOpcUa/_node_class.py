"""
NodeClass is the enumerating class of 'QOpcUa::NodeClass' of Qt, which Qt
writes in the namespace 'QOpcUa'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ...cute import CuteFlags


class NodeClass(CuteFlags, scoped=True, inside='QOpcUa'):
  """
  The flags enum 'QOpcUa::NodeClass' of Qt, with the 9 names Qt gives in it.
  Qt names the type of its combinations 'QOpcUa::NodeClasses'. C++ keeps
  these names inside the enum, so the class that holds the enum does not have
  them.
  """

  Undefined = 0x0
  Object = 0x1
  Variable = 0x2
  Method = 0x4
  ObjectType = 0x8
  VariableType = 0x10
  ReferenceType = 0x20
  DataType = 0x40
  View = 0x80


#  The name Qt has for the combinations of NodeClass, 'QOpcUa::NodeClasses'.
NodeClasses = NodeClass
