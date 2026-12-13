"""
ReferenceTypeId is the enumerating class of 'QOpcUa::ReferenceTypeId' of Qt,
which Qt writes in the namespace 'QOpcUa'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class ReferenceTypeId(CuteNum, scoped=True, inside='QOpcUa'):
  """
  The enum 'QOpcUa::ReferenceTypeId' of Qt, with the 68 names Qt gives in it.
  C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  Unspecified = Kee[int](0)
  References = Kee[int](31)
  NonHierarchicalReferences = Kee[int](32)
  HierarchicalReferences = Kee[int](33)
  HasChild = Kee[int](34)
  Organizes = Kee[int](35)
  HasEventSource = Kee[int](36)
  HasModellingRule = Kee[int](37)
  HasEncoding = Kee[int](38)
  HasDescription = Kee[int](39)
  HasTypeDefinition = Kee[int](40)
  GeneratesEvent = Kee[int](41)
  Aggregates = Kee[int](44)
  HasSubtype = Kee[int](45)
  HasProperty = Kee[int](46)
  HasComponent = Kee[int](47)
  HasNotifier = Kee[int](48)
  HasOrderedComponent = Kee[int](49)
  FromState = Kee[int](51)
  ToState = Kee[int](52)
  HasCause = Kee[int](53)
  HasEffect = Kee[int](54)
  HasHistoricalConfiguration = Kee[int](56)
  HasSubStateMachine = Kee[int](117)
  HasArgumentDescription = Kee[int](129)
  HasOptionalInputArgumentDescription = Kee[int](131)
  AlwaysGeneratesEvent = Kee[int](3065)
  HasTrueSubState = Kee[int](9004)
  HasFalseSubState = Kee[int](9005)
  HasCondition = Kee[int](9006)
  HasPubSubConnection = Kee[int](14476)
  DataSetToWriter = Kee[int](14936)
  HasGuard = Kee[int](15112)
  HasDataSetWriter = Kee[int](15296)
  HasDataSetReader = Kee[int](15297)
  HasAlarmSuppressionGroup = Kee[int](16361)
  AlarmGroupMember = Kee[int](16362)
  HasEffectDisable = Kee[int](17276)
  HasDictionaryEntry = Kee[int](17597)
  HasInterface = Kee[int](17603)
  HasAddIn = Kee[int](17604)
  HasEffectEnable = Kee[int](17983)
  HasEffectSuppressed = Kee[int](17984)
  HasEffectUnsuppressed = Kee[int](17985)
  HasWriterGroup = Kee[int](18804)
  HasReaderGroup = Kee[int](18805)
  AliasFor = Kee[int](23469)
  IsDeprecated = Kee[int](23562)
  HasStructuredComponent = Kee[int](24136)
  AssociatedWith = Kee[int](24137)
  UsesPriorityMappingTable = Kee[int](25237)
  HasLowerLayerInterface = Kee[int](25238)
  IsExecutableOn = Kee[int](25253)
  Controls = Kee[int](25254)
  Utilizes = Kee[int](25255)
  Requires = Kee[int](25256)
  IsPhysicallyConnectedTo = Kee[int](25257)
  RepresentsSameEntityAs = Kee[int](25258)
  RepresentsSameHardwareAs = Kee[int](25259)
  RepresentsSameFunctionalityAs = Kee[int](25260)
  IsHostedBy = Kee[int](25261)
  HasPhysicalComponent = Kee[int](25262)
  HasContainedComponent = Kee[int](25263)
  HasAttachedComponent = Kee[int](25264)
  IsExecutingOn = Kee[int](25265)
  HasPushedSecurityGroup = Kee[int](25345)
  AlarmSuppressionGroupMember = Kee[int](32059)
  HasReferenceDescription = Kee[int](32679)
