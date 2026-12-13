"""
Types is the enumerating class of 'QOpcUa::Types' of Qt, which Qt writes in
the namespace 'QOpcUa'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class Types(CuteNum, inside='QOpcUa'):
  """The enum 'QOpcUa::Types' of Qt, with the 42 names Qt gives in it."""

  Boolean = Kee[int](0)
  Int32 = Kee[int](1)
  UInt32 = Kee[int](2)
  Double = Kee[int](3)
  Float = Kee[int](4)
  String = Kee[int](5)
  LocalizedText = Kee[int](6)
  DateTime = Kee[int](7)
  UInt16 = Kee[int](8)
  Int16 = Kee[int](9)
  UInt64 = Kee[int](10)
  Int64 = Kee[int](11)
  Byte = Kee[int](12)
  SByte = Kee[int](13)
  ByteString = Kee[int](14)
  XmlElement = Kee[int](15)
  NodeId = Kee[int](16)
  Guid = Kee[int](17)
  QualifiedName = Kee[int](18)
  StatusCode = Kee[int](19)
  ExtensionObject = Kee[int](20)
  Range = Kee[int](21)
  EUInformation = Kee[int](22)
  ComplexNumber = Kee[int](23)
  DoubleComplexNumber = Kee[int](24)
  AxisInformation = Kee[int](25)
  XV = Kee[int](26)
  ExpandedNodeId = Kee[int](27)
  Argument = Kee[int](28)
  StructureDefinition = Kee[int](29)
  StructureField = Kee[int](30)
  EnumDefinition = Kee[int](31)
  EnumField = Kee[int](32)
  DiagnosticInfo = Kee[int](33)
  SimpleAttributeOperand = Kee[int](34)
  AttributeOperand = Kee[int](35)
  LiteralOperand = Kee[int](36)
  ElementOperand = Kee[int](37)
  RelativePathElement = Kee[int](38)
  ContentFilterElement = Kee[int](39)
  EventFilter = Kee[int](40)
  Undefined = Kee[int](4294967295)
