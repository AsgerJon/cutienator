"""
The namespace 'QOpcUa' of Qt, a package of 'cutienator.QtOpcUa': what Qt
writes inside it, under the names C++ has for it.

  from cutienator.QtOpcUa import QOpcUa
  QOpcUa.AccessLevelBit

A class is brought in the first time it is asked for.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.PackageGenerator. Changes made here are
#  lost.
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'AccessLevelBit',
    'AccessLevel',
    'AccessLevelExBit',
    'AccessLevelEx',
    'AxisScale',
    'ErrorCategory',
    'EventNotifierBit',
    'EventNotifier',
    'IsAbstract',
    'NodeAttribute',
    'NodeAttributes',
    'NodeClass',
    'NodeClasses',
    'ReferenceTypeId',
    'TimestampsToReturn',
    'Types',
    'UaStatusCode',
    'WriteMaskBit',
    'WriteMask',
    'Boolean',
    'Int32',
    'UInt32',
    'Double',
    'Float',
    'String',
    'LocalizedText',
    'DateTime',
    'UInt16',
    'Int16',
    'UInt64',
    'Int64',
    'Byte',
    'SByte',
    'ByteString',
    'XmlElement',
    'NodeId',
    'Guid',
    'QualifiedName',
    'StatusCode',
    'ExtensionObject',
    'Range',
    'EUInformation',
    'ComplexNumber',
    'DoubleComplexNumber',
    'AxisInformation',
    'XV',
    'ExpandedNodeId',
    'Argument',
    'StructureDefinition',
    'StructureField',
    'EnumDefinition',
    'EnumField',
    'DiagnosticInfo',
    'SimpleAttributeOperand',
    'AttributeOperand',
    'LiteralOperand',
    'ElementOperand',
    'RelativePathElement',
    'ContentFilterElement',
    'EventFilter',
    'Undefined',
    'Good',
    'Uncertain',
    'Bad',
    'BadUnexpectedError',
    'BadInternalError',
    'BadOutOfMemory',
    'BadResourceUnavailable',
    'BadCommunicationError',
    'BadEncodingError',
    'BadDecodingError',
    'BadEncodingLimitsExceeded',
    'BadRequestTooLarge',
    'BadResponseTooLarge',
    'BadUnknownResponse',
    'BadTimeout',
    'BadServiceUnsupported',
    'BadShutdown',
    'BadServerNotConnected',
    'BadServerHalted',
    'BadNothingToDo',
    'BadTooManyOperations',
    'BadTooManyMonitoredItems',
    'BadDataTypeIdUnknown',
    'BadCertificateInvalid',
    'BadSecurityChecksFailed',
    'BadCertificatePolicyCheckFailed',
    'BadCertificateTimeInvalid',
    'BadCertificateIssuerTimeInvalid',
    'BadCertificateHostNameInvalid',
    'BadCertificateUriInvalid',
    'BadCertificateUseNotAllowed',
    'BadCertificateIssuerUseNotAllowed',
    'BadCertificateUntrusted',
    'BadCertificateRevocationUnknown',
    'BadCertificateIssuerRevocationUnknown',
    'BadCertificateRevoked',
    'BadCertificateIssuerRevoked',
    'BadCertificateChainIncomplete',
    'BadUserAccessDenied',
    'BadIdentityTokenInvalid',
    'BadIdentityTokenRejected',
    'BadSecureChannelIdInvalid',
    'BadInvalidTimestamp',
    'BadNonceInvalid',
    'BadSessionIdInvalid',
    'BadSessionClosed',
    'BadSessionNotActivated',
    'BadSubscriptionIdInvalid',
    'BadRequestHeaderInvalid',
    'BadTimestampsToReturnInvalid',
    'BadRequestCancelledByClient',
    'BadTooManyArguments',
    'BadLicenseExpired',
    'BadLicenseLimitsExceeded',
    'BadLicenseNotAvailable',
    'GoodSubscriptionTransferred',
    'GoodCompletesAsynchronously',
    'GoodOverload',
    'GoodClamped',
    'BadNoCommunication',
    'BadWaitingForInitialData',
    'BadNodeIdInvalid',
    'BadNodeIdUnknown',
    'BadAttributeIdInvalid',
    'BadIndexRangeInvalid',
    'BadIndexRangeNoData',
    'BadDataEncodingInvalid',
    'BadDataEncodingUnsupported',
    'BadNotReadable',
    'BadNotWritable',
    'BadOutOfRange',
    'BadNotSupported',
    'BadNotFound',
    'BadObjectDeleted',
    'BadNotImplemented',
    'BadMonitoringModeInvalid',
    'BadMonitoredItemIdInvalid',
    'BadMonitoredItemFilterInvalid',
    'BadMonitoredItemFilterUnsupported',
    'BadFilterNotAllowed',
    'BadStructureMissing',
    'BadEventFilterInvalid',
    'BadContentFilterInvalid',
    'BadFilterOperatorInvalid',
    'BadFilterOperatorUnsupported',
    'BadFilterOperandCountMismatch',
    'BadFilterOperandInvalid',
    'BadFilterElementInvalid',
    'BadFilterLiteralInvalid',
    'BadContinuationPointInvalid',
    'BadNoContinuationPoints',
    'BadReferenceTypeIdInvalid',
    'BadBrowseDirectionInvalid',
    'BadNodeNotInView',
    'BadNumericOverflow',
    'BadServerUriInvalid',
    'BadServerNameMissing',
    'BadDiscoveryUrlMissing',
    'BadSempahoreFileMissing',
    'BadRequestTypeInvalid',
    'BadSecurityModeRejected',
    'BadSecurityPolicyRejected',
    'BadTooManySessions',
    'BadUserSignatureInvalid',
    'BadApplicationSignatureInvalid',
    'BadNoValidCertificates',
    'BadIdentityChangeNotSupported',
    'BadRequestCancelledByRequest',
    'BadParentNodeIdInvalid',
    'BadReferenceNotAllowed',
    'BadNodeIdRejected',
    'BadNodeIdExists',
    'BadNodeClassInvalid',
    'BadBrowseNameInvalid',
    'BadBrowseNameDuplicated',
    'BadNodeAttributesInvalid',
    'BadTypeDefinitionInvalid',
    'BadSourceNodeIdInvalid',
    'BadTargetNodeIdInvalid',
    'BadDuplicateReferenceNotAllowed',
    'BadInvalidSelfReference',
    'BadReferenceLocalOnly',
    'BadNoDeleteRights',
    'UncertainReferenceNotDeleted',
    'BadServerIndexInvalid',
    'BadViewIdUnknown',
    'BadViewTimestampInvalid',
    'BadViewParameterMismatch',
    'BadViewVersionInvalid',
    'UncertainNotAllNodesAvailable',
    'GoodResultsMayBeIncomplete',
    'BadNotTypeDefinition',
    'UncertainReferenceOutOfServer',
    'BadTooManyMatches',
    'BadQueryTooComplex',
    'BadNoMatch',
    'BadMaxAgeInvalid',
    'BadSecurityModeInsufficient',
    'BadHistoryOperationInvalid',
    'BadHistoryOperationUnsupported',
    'BadInvalidTimestampArgument',
    'BadWriteNotSupported',
    'BadTypeMismatch',
    'BadMethodInvalid',
    'BadArgumentsMissing',
    'BadNotExecutable',
    'BadTooManySubscriptions',
    'BadTooManyPublishRequests',
    'BadNoSubscription',
    'BadSequenceNumberUnknown',
    'GoodRetransmissionQueueNotSupported',
    'BadMessageNotAvailable',
    'BadInsufficientClientProfile',
    'BadStateNotActive',
    'BadAlreadyExists',
    'BadTcpServerTooBusy',
    'BadTcpMessageTypeInvalid',
    'BadTcpSecureChannelUnknown',
    'BadTcpMessageTooLarge',
    'BadTcpNotEnoughResources',
    'BadTcpInternalError',
    'BadTcpEndpointUrlInvalid',
    'BadRequestInterrupted',
    'BadRequestTimeout',
    'BadSecureChannelClosed',
    'BadSecureChannelTokenUnknown',
    'BadSequenceNumberInvalid',
    'BadProtocolVersionUnsupported',
    'BadConfigurationError',
    'BadNotConnected',
    'BadDeviceFailure',
    'BadSensorFailure',
    'BadOutOfService',
    'BadDeadbandFilterInvalid',
    'UncertainNoCommunicationLastUsableValue',
    'UncertainLastUsableValue',
    'UncertainSubstituteValue',
    'UncertainInitialValue',
    'UncertainSensorNotAccurate',
    'UncertainEngineeringUnitsExceeded',
    'UncertainSubNormal',
    'GoodLocalOverride',
    'BadRefreshInProgress',
    'BadConditionAlreadyDisabled',
    'BadConditionAlreadyEnabled',
    'BadConditionDisabled',
    'BadEventIdUnknown',
    'BadEventNotAcknowledgeable',
    'BadDialogNotActive',
    'BadDialogResponseInvalid',
    'BadConditionBranchAlreadyAcked',
    'BadConditionBranchAlreadyConfirmed',
    'BadConditionAlreadyShelved',
    'BadConditionNotShelved',
    'BadShelvingTimeOutOfRange',
    'BadNoData',
    'BadBoundNotFound',
    'BadBoundNotSupported',
    'BadDataLost',
    'BadDataUnavailable',
    'BadEntryExists',
    'BadNoEntryExists',
    'BadTimestampNotSupported',
    'GoodEntryInserted',
    'GoodEntryReplaced',
    'UncertainDataSubNormal',
    'GoodNoData',
    'GoodMoreData',
    'BadAggregateListMismatch',
    'BadAggregateNotSupported',
    'BadAggregateInvalidInputs',
    'BadAggregateConfigurationRejected',
    'GoodDataIgnored',
    'BadRequestNotAllowed',
    'BadRequestNotComplete',
    'BadTransactionPending',
    'BadTicketRequired',
    'BadTicketInvalid',
    'BadLocked',
    'GoodEdited',
    'GoodPostActionFailed',
    'UncertainDominantValueChanged',
    'GoodDependentValueChanged',
    'BadDominantValueChanged',
    'UncertainDependentValueChanged',
    'BadDependentValueChanged',
    'GoodEdited_DependentValueChanged',
    'GoodEdited_DominantValueChanged',
    'GoodEdited_DominantValueChanged_DependentValueChanged',
    'BadEdited_OutOfRange',
    'BadInitialValue_OutOfRange',
    'BadOutOfRange_DominantValueChanged',
    'BadEdited_OutOfRange_DominantValueChanged',
    'BadOutOfRange_DominantValueChanged_DependentValueChanged',
    'BadEdited_OutOfRange_DominantValueChanged_DependentValueChanged',
    'GoodCommunicationEvent',
    'GoodShutdownEvent',
    'GoodCallAgain',
    'GoodNonCriticalTimeout',
    'BadInvalidArgument',
    'BadConnectionRejected',
    'BadDisconnect',
    'BadConnectionClosed',
    'BadInvalidState',
    'BadEndOfStream',
    'BadNoDataAvailable',
    'BadWaitingForResponse',
    'BadOperationAbandoned',
    'BadExpectedStreamToBlock',
    'BadWouldBlock',
    'BadSyntaxError',
    'BadMaxConnectionsReached',
    'UncertainTransducerInManual',
    'UncertainSimulatedValue',
    'UncertainSensorCalibration',
    'UncertainConfigurationError',
    'GoodCascadeInitializationAcknowledged',
    'GoodCascadeInitializationRequest',
    'GoodCascadeNotInvited',
    'GoodCascadeNotSelected',
    'GoodFaultStateActive',
    'GoodInitiateFaultState',
    'GoodCascade',
    'BadDataSetIdInvalid',
    'NodeIds',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._access_level_bit import AccessLevelBit
  from ._access_level_bit import AccessLevel
  from ._access_level_ex_bit import AccessLevelExBit
  from ._access_level_ex_bit import AccessLevelEx
  from ._axis_scale import AxisScale
  from ._error_category import ErrorCategory
  from ._event_notifier_bit import EventNotifierBit
  from ._event_notifier_bit import EventNotifier
  from ._is_abstract import IsAbstract
  from ._node_attribute import NodeAttribute
  from ._node_attribute import NodeAttributes
  from ._node_class import NodeClass
  from ._node_class import NodeClasses
  from ._reference_type_id import ReferenceTypeId
  from ._timestamps_to_return import TimestampsToReturn
  from ._types import Types
  from ._ua_status_code import UaStatusCode
  from ._write_mask_bit import WriteMaskBit
  from ._write_mask_bit import WriteMask
  from . import NodeIds

  Boolean = Types.Boolean
  Int32 = Types.Int32
  UInt32 = Types.UInt32
  Double = Types.Double
  Float = Types.Float
  String = Types.String
  LocalizedText = Types.LocalizedText
  DateTime = Types.DateTime
  UInt16 = Types.UInt16
  Int16 = Types.Int16
  UInt64 = Types.UInt64
  Int64 = Types.Int64
  Byte = Types.Byte
  SByte = Types.SByte
  ByteString = Types.ByteString
  XmlElement = Types.XmlElement
  NodeId = Types.NodeId
  Guid = Types.Guid
  QualifiedName = Types.QualifiedName
  StatusCode = Types.StatusCode
  ExtensionObject = Types.ExtensionObject
  Range = Types.Range
  EUInformation = Types.EUInformation
  ComplexNumber = Types.ComplexNumber
  DoubleComplexNumber = Types.DoubleComplexNumber
  AxisInformation = Types.AxisInformation
  XV = Types.XV
  ExpandedNodeId = Types.ExpandedNodeId
  Argument = Types.Argument
  StructureDefinition = Types.StructureDefinition
  StructureField = Types.StructureField
  EnumDefinition = Types.EnumDefinition
  EnumField = Types.EnumField
  DiagnosticInfo = Types.DiagnosticInfo
  SimpleAttributeOperand = Types.SimpleAttributeOperand
  AttributeOperand = Types.AttributeOperand
  LiteralOperand = Types.LiteralOperand
  ElementOperand = Types.ElementOperand
  RelativePathElement = Types.RelativePathElement
  ContentFilterElement = Types.ContentFilterElement
  EventFilter = Types.EventFilter
  Undefined = Types.Undefined
  Good = UaStatusCode.Good
  Uncertain = UaStatusCode.Uncertain
  Bad = UaStatusCode.Bad
  BadUnexpectedError = UaStatusCode.BadUnexpectedError
  BadInternalError = UaStatusCode.BadInternalError
  BadOutOfMemory = UaStatusCode.BadOutOfMemory
  BadResourceUnavailable = UaStatusCode.BadResourceUnavailable
  BadCommunicationError = UaStatusCode.BadCommunicationError
  BadEncodingError = UaStatusCode.BadEncodingError
  BadDecodingError = UaStatusCode.BadDecodingError
  BadEncodingLimitsExceeded = UaStatusCode.BadEncodingLimitsExceeded
  BadRequestTooLarge = UaStatusCode.BadRequestTooLarge
  BadResponseTooLarge = UaStatusCode.BadResponseTooLarge
  BadUnknownResponse = UaStatusCode.BadUnknownResponse
  BadTimeout = UaStatusCode.BadTimeout
  BadServiceUnsupported = UaStatusCode.BadServiceUnsupported
  BadShutdown = UaStatusCode.BadShutdown
  BadServerNotConnected = UaStatusCode.BadServerNotConnected
  BadServerHalted = UaStatusCode.BadServerHalted
  BadNothingToDo = UaStatusCode.BadNothingToDo
  BadTooManyOperations = UaStatusCode.BadTooManyOperations
  BadTooManyMonitoredItems = UaStatusCode.BadTooManyMonitoredItems
  BadDataTypeIdUnknown = UaStatusCode.BadDataTypeIdUnknown
  BadCertificateInvalid = UaStatusCode.BadCertificateInvalid
  BadSecurityChecksFailed = UaStatusCode.BadSecurityChecksFailed
  BadCertificatePolicyCheckFailed = (
      UaStatusCode.BadCertificatePolicyCheckFailed)
  BadCertificateTimeInvalid = UaStatusCode.BadCertificateTimeInvalid
  BadCertificateIssuerTimeInvalid = (
      UaStatusCode.BadCertificateIssuerTimeInvalid)
  BadCertificateHostNameInvalid = UaStatusCode.BadCertificateHostNameInvalid
  BadCertificateUriInvalid = UaStatusCode.BadCertificateUriInvalid
  BadCertificateUseNotAllowed = UaStatusCode.BadCertificateUseNotAllowed
  BadCertificateIssuerUseNotAllowed = (
      UaStatusCode.BadCertificateIssuerUseNotAllowed)
  BadCertificateUntrusted = UaStatusCode.BadCertificateUntrusted
  BadCertificateRevocationUnknown = (
      UaStatusCode.BadCertificateRevocationUnknown)
  BadCertificateIssuerRevocationUnknown = (
      UaStatusCode.BadCertificateIssuerRevocationUnknown)
  BadCertificateRevoked = UaStatusCode.BadCertificateRevoked
  BadCertificateIssuerRevoked = UaStatusCode.BadCertificateIssuerRevoked
  BadCertificateChainIncomplete = UaStatusCode.BadCertificateChainIncomplete
  BadUserAccessDenied = UaStatusCode.BadUserAccessDenied
  BadIdentityTokenInvalid = UaStatusCode.BadIdentityTokenInvalid
  BadIdentityTokenRejected = UaStatusCode.BadIdentityTokenRejected
  BadSecureChannelIdInvalid = UaStatusCode.BadSecureChannelIdInvalid
  BadInvalidTimestamp = UaStatusCode.BadInvalidTimestamp
  BadNonceInvalid = UaStatusCode.BadNonceInvalid
  BadSessionIdInvalid = UaStatusCode.BadSessionIdInvalid
  BadSessionClosed = UaStatusCode.BadSessionClosed
  BadSessionNotActivated = UaStatusCode.BadSessionNotActivated
  BadSubscriptionIdInvalid = UaStatusCode.BadSubscriptionIdInvalid
  BadRequestHeaderInvalid = UaStatusCode.BadRequestHeaderInvalid
  BadTimestampsToReturnInvalid = UaStatusCode.BadTimestampsToReturnInvalid
  BadRequestCancelledByClient = UaStatusCode.BadRequestCancelledByClient
  BadTooManyArguments = UaStatusCode.BadTooManyArguments
  BadLicenseExpired = UaStatusCode.BadLicenseExpired
  BadLicenseLimitsExceeded = UaStatusCode.BadLicenseLimitsExceeded
  BadLicenseNotAvailable = UaStatusCode.BadLicenseNotAvailable
  GoodSubscriptionTransferred = UaStatusCode.GoodSubscriptionTransferred
  GoodCompletesAsynchronously = UaStatusCode.GoodCompletesAsynchronously
  GoodOverload = UaStatusCode.GoodOverload
  GoodClamped = UaStatusCode.GoodClamped
  BadNoCommunication = UaStatusCode.BadNoCommunication
  BadWaitingForInitialData = UaStatusCode.BadWaitingForInitialData
  BadNodeIdInvalid = UaStatusCode.BadNodeIdInvalid
  BadNodeIdUnknown = UaStatusCode.BadNodeIdUnknown
  BadAttributeIdInvalid = UaStatusCode.BadAttributeIdInvalid
  BadIndexRangeInvalid = UaStatusCode.BadIndexRangeInvalid
  BadIndexRangeNoData = UaStatusCode.BadIndexRangeNoData
  BadDataEncodingInvalid = UaStatusCode.BadDataEncodingInvalid
  BadDataEncodingUnsupported = UaStatusCode.BadDataEncodingUnsupported
  BadNotReadable = UaStatusCode.BadNotReadable
  BadNotWritable = UaStatusCode.BadNotWritable
  BadOutOfRange = UaStatusCode.BadOutOfRange
  BadNotSupported = UaStatusCode.BadNotSupported
  BadNotFound = UaStatusCode.BadNotFound
  BadObjectDeleted = UaStatusCode.BadObjectDeleted
  BadNotImplemented = UaStatusCode.BadNotImplemented
  BadMonitoringModeInvalid = UaStatusCode.BadMonitoringModeInvalid
  BadMonitoredItemIdInvalid = UaStatusCode.BadMonitoredItemIdInvalid
  BadMonitoredItemFilterInvalid = UaStatusCode.BadMonitoredItemFilterInvalid
  BadMonitoredItemFilterUnsupported = (
      UaStatusCode.BadMonitoredItemFilterUnsupported)
  BadFilterNotAllowed = UaStatusCode.BadFilterNotAllowed
  BadStructureMissing = UaStatusCode.BadStructureMissing
  BadEventFilterInvalid = UaStatusCode.BadEventFilterInvalid
  BadContentFilterInvalid = UaStatusCode.BadContentFilterInvalid
  BadFilterOperatorInvalid = UaStatusCode.BadFilterOperatorInvalid
  BadFilterOperatorUnsupported = UaStatusCode.BadFilterOperatorUnsupported
  BadFilterOperandCountMismatch = UaStatusCode.BadFilterOperandCountMismatch
  BadFilterOperandInvalid = UaStatusCode.BadFilterOperandInvalid
  BadFilterElementInvalid = UaStatusCode.BadFilterElementInvalid
  BadFilterLiteralInvalid = UaStatusCode.BadFilterLiteralInvalid
  BadContinuationPointInvalid = UaStatusCode.BadContinuationPointInvalid
  BadNoContinuationPoints = UaStatusCode.BadNoContinuationPoints
  BadReferenceTypeIdInvalid = UaStatusCode.BadReferenceTypeIdInvalid
  BadBrowseDirectionInvalid = UaStatusCode.BadBrowseDirectionInvalid
  BadNodeNotInView = UaStatusCode.BadNodeNotInView
  BadNumericOverflow = UaStatusCode.BadNumericOverflow
  BadServerUriInvalid = UaStatusCode.BadServerUriInvalid
  BadServerNameMissing = UaStatusCode.BadServerNameMissing
  BadDiscoveryUrlMissing = UaStatusCode.BadDiscoveryUrlMissing
  BadSempahoreFileMissing = UaStatusCode.BadSempahoreFileMissing
  BadRequestTypeInvalid = UaStatusCode.BadRequestTypeInvalid
  BadSecurityModeRejected = UaStatusCode.BadSecurityModeRejected
  BadSecurityPolicyRejected = UaStatusCode.BadSecurityPolicyRejected
  BadTooManySessions = UaStatusCode.BadTooManySessions
  BadUserSignatureInvalid = UaStatusCode.BadUserSignatureInvalid
  BadApplicationSignatureInvalid = (
      UaStatusCode.BadApplicationSignatureInvalid)
  BadNoValidCertificates = UaStatusCode.BadNoValidCertificates
  BadIdentityChangeNotSupported = UaStatusCode.BadIdentityChangeNotSupported
  BadRequestCancelledByRequest = UaStatusCode.BadRequestCancelledByRequest
  BadParentNodeIdInvalid = UaStatusCode.BadParentNodeIdInvalid
  BadReferenceNotAllowed = UaStatusCode.BadReferenceNotAllowed
  BadNodeIdRejected = UaStatusCode.BadNodeIdRejected
  BadNodeIdExists = UaStatusCode.BadNodeIdExists
  BadNodeClassInvalid = UaStatusCode.BadNodeClassInvalid
  BadBrowseNameInvalid = UaStatusCode.BadBrowseNameInvalid
  BadBrowseNameDuplicated = UaStatusCode.BadBrowseNameDuplicated
  BadNodeAttributesInvalid = UaStatusCode.BadNodeAttributesInvalid
  BadTypeDefinitionInvalid = UaStatusCode.BadTypeDefinitionInvalid
  BadSourceNodeIdInvalid = UaStatusCode.BadSourceNodeIdInvalid
  BadTargetNodeIdInvalid = UaStatusCode.BadTargetNodeIdInvalid
  BadDuplicateReferenceNotAllowed = (
      UaStatusCode.BadDuplicateReferenceNotAllowed)
  BadInvalidSelfReference = UaStatusCode.BadInvalidSelfReference
  BadReferenceLocalOnly = UaStatusCode.BadReferenceLocalOnly
  BadNoDeleteRights = UaStatusCode.BadNoDeleteRights
  UncertainReferenceNotDeleted = UaStatusCode.UncertainReferenceNotDeleted
  BadServerIndexInvalid = UaStatusCode.BadServerIndexInvalid
  BadViewIdUnknown = UaStatusCode.BadViewIdUnknown
  BadViewTimestampInvalid = UaStatusCode.BadViewTimestampInvalid
  BadViewParameterMismatch = UaStatusCode.BadViewParameterMismatch
  BadViewVersionInvalid = UaStatusCode.BadViewVersionInvalid
  UncertainNotAllNodesAvailable = UaStatusCode.UncertainNotAllNodesAvailable
  GoodResultsMayBeIncomplete = UaStatusCode.GoodResultsMayBeIncomplete
  BadNotTypeDefinition = UaStatusCode.BadNotTypeDefinition
  UncertainReferenceOutOfServer = UaStatusCode.UncertainReferenceOutOfServer
  BadTooManyMatches = UaStatusCode.BadTooManyMatches
  BadQueryTooComplex = UaStatusCode.BadQueryTooComplex
  BadNoMatch = UaStatusCode.BadNoMatch
  BadMaxAgeInvalid = UaStatusCode.BadMaxAgeInvalid
  BadSecurityModeInsufficient = UaStatusCode.BadSecurityModeInsufficient
  BadHistoryOperationInvalid = UaStatusCode.BadHistoryOperationInvalid
  BadHistoryOperationUnsupported = (
      UaStatusCode.BadHistoryOperationUnsupported)
  BadInvalidTimestampArgument = UaStatusCode.BadInvalidTimestampArgument
  BadWriteNotSupported = UaStatusCode.BadWriteNotSupported
  BadTypeMismatch = UaStatusCode.BadTypeMismatch
  BadMethodInvalid = UaStatusCode.BadMethodInvalid
  BadArgumentsMissing = UaStatusCode.BadArgumentsMissing
  BadNotExecutable = UaStatusCode.BadNotExecutable
  BadTooManySubscriptions = UaStatusCode.BadTooManySubscriptions
  BadTooManyPublishRequests = UaStatusCode.BadTooManyPublishRequests
  BadNoSubscription = UaStatusCode.BadNoSubscription
  BadSequenceNumberUnknown = UaStatusCode.BadSequenceNumberUnknown
  GoodRetransmissionQueueNotSupported = (
      UaStatusCode.GoodRetransmissionQueueNotSupported)
  BadMessageNotAvailable = UaStatusCode.BadMessageNotAvailable
  BadInsufficientClientProfile = UaStatusCode.BadInsufficientClientProfile
  BadStateNotActive = UaStatusCode.BadStateNotActive
  BadAlreadyExists = UaStatusCode.BadAlreadyExists
  BadTcpServerTooBusy = UaStatusCode.BadTcpServerTooBusy
  BadTcpMessageTypeInvalid = UaStatusCode.BadTcpMessageTypeInvalid
  BadTcpSecureChannelUnknown = UaStatusCode.BadTcpSecureChannelUnknown
  BadTcpMessageTooLarge = UaStatusCode.BadTcpMessageTooLarge
  BadTcpNotEnoughResources = UaStatusCode.BadTcpNotEnoughResources
  BadTcpInternalError = UaStatusCode.BadTcpInternalError
  BadTcpEndpointUrlInvalid = UaStatusCode.BadTcpEndpointUrlInvalid
  BadRequestInterrupted = UaStatusCode.BadRequestInterrupted
  BadRequestTimeout = UaStatusCode.BadRequestTimeout
  BadSecureChannelClosed = UaStatusCode.BadSecureChannelClosed
  BadSecureChannelTokenUnknown = UaStatusCode.BadSecureChannelTokenUnknown
  BadSequenceNumberInvalid = UaStatusCode.BadSequenceNumberInvalid
  BadProtocolVersionUnsupported = UaStatusCode.BadProtocolVersionUnsupported
  BadConfigurationError = UaStatusCode.BadConfigurationError
  BadNotConnected = UaStatusCode.BadNotConnected
  BadDeviceFailure = UaStatusCode.BadDeviceFailure
  BadSensorFailure = UaStatusCode.BadSensorFailure
  BadOutOfService = UaStatusCode.BadOutOfService
  BadDeadbandFilterInvalid = UaStatusCode.BadDeadbandFilterInvalid
  UncertainNoCommunicationLastUsableValue = (
      UaStatusCode.UncertainNoCommunicationLastUsableValue)
  UncertainLastUsableValue = UaStatusCode.UncertainLastUsableValue
  UncertainSubstituteValue = UaStatusCode.UncertainSubstituteValue
  UncertainInitialValue = UaStatusCode.UncertainInitialValue
  UncertainSensorNotAccurate = UaStatusCode.UncertainSensorNotAccurate
  UncertainEngineeringUnitsExceeded = (
      UaStatusCode.UncertainEngineeringUnitsExceeded)
  UncertainSubNormal = UaStatusCode.UncertainSubNormal
  GoodLocalOverride = UaStatusCode.GoodLocalOverride
  BadRefreshInProgress = UaStatusCode.BadRefreshInProgress
  BadConditionAlreadyDisabled = UaStatusCode.BadConditionAlreadyDisabled
  BadConditionAlreadyEnabled = UaStatusCode.BadConditionAlreadyEnabled
  BadConditionDisabled = UaStatusCode.BadConditionDisabled
  BadEventIdUnknown = UaStatusCode.BadEventIdUnknown
  BadEventNotAcknowledgeable = UaStatusCode.BadEventNotAcknowledgeable
  BadDialogNotActive = UaStatusCode.BadDialogNotActive
  BadDialogResponseInvalid = UaStatusCode.BadDialogResponseInvalid
  BadConditionBranchAlreadyAcked = (
      UaStatusCode.BadConditionBranchAlreadyAcked)
  BadConditionBranchAlreadyConfirmed = (
      UaStatusCode.BadConditionBranchAlreadyConfirmed)
  BadConditionAlreadyShelved = UaStatusCode.BadConditionAlreadyShelved
  BadConditionNotShelved = UaStatusCode.BadConditionNotShelved
  BadShelvingTimeOutOfRange = UaStatusCode.BadShelvingTimeOutOfRange
  BadNoData = UaStatusCode.BadNoData
  BadBoundNotFound = UaStatusCode.BadBoundNotFound
  BadBoundNotSupported = UaStatusCode.BadBoundNotSupported
  BadDataLost = UaStatusCode.BadDataLost
  BadDataUnavailable = UaStatusCode.BadDataUnavailable
  BadEntryExists = UaStatusCode.BadEntryExists
  BadNoEntryExists = UaStatusCode.BadNoEntryExists
  BadTimestampNotSupported = UaStatusCode.BadTimestampNotSupported
  GoodEntryInserted = UaStatusCode.GoodEntryInserted
  GoodEntryReplaced = UaStatusCode.GoodEntryReplaced
  UncertainDataSubNormal = UaStatusCode.UncertainDataSubNormal
  GoodNoData = UaStatusCode.GoodNoData
  GoodMoreData = UaStatusCode.GoodMoreData
  BadAggregateListMismatch = UaStatusCode.BadAggregateListMismatch
  BadAggregateNotSupported = UaStatusCode.BadAggregateNotSupported
  BadAggregateInvalidInputs = UaStatusCode.BadAggregateInvalidInputs
  BadAggregateConfigurationRejected = (
      UaStatusCode.BadAggregateConfigurationRejected)
  GoodDataIgnored = UaStatusCode.GoodDataIgnored
  BadRequestNotAllowed = UaStatusCode.BadRequestNotAllowed
  BadRequestNotComplete = UaStatusCode.BadRequestNotComplete
  BadTransactionPending = UaStatusCode.BadTransactionPending
  BadTicketRequired = UaStatusCode.BadTicketRequired
  BadTicketInvalid = UaStatusCode.BadTicketInvalid
  BadLocked = UaStatusCode.BadLocked
  GoodEdited = UaStatusCode.GoodEdited
  GoodPostActionFailed = UaStatusCode.GoodPostActionFailed
  UncertainDominantValueChanged = UaStatusCode.UncertainDominantValueChanged
  GoodDependentValueChanged = UaStatusCode.GoodDependentValueChanged
  BadDominantValueChanged = UaStatusCode.BadDominantValueChanged
  UncertainDependentValueChanged = (
      UaStatusCode.UncertainDependentValueChanged)
  BadDependentValueChanged = UaStatusCode.BadDependentValueChanged
  GoodEdited_DependentValueChanged = (
      UaStatusCode.GoodEdited_DependentValueChanged)
  GoodEdited_DominantValueChanged = (
      UaStatusCode.GoodEdited_DominantValueChanged)
  GoodEdited_DominantValueChanged_DependentValueChanged = (
      UaStatusCode.GoodEdited_DominantValueChanged_DependentValueChanged)
  BadEdited_OutOfRange = UaStatusCode.BadEdited_OutOfRange
  BadInitialValue_OutOfRange = UaStatusCode.BadInitialValue_OutOfRange
  BadOutOfRange_DominantValueChanged = (
      UaStatusCode.BadOutOfRange_DominantValueChanged)
  BadEdited_OutOfRange_DominantValueChanged = (
      UaStatusCode.BadEdited_OutOfRange_DominantValueChanged)
  BadOutOfRange_DominantValueChanged_DependentValueChanged = (
      UaStatusCode.BadOutOfRange_DominantValueChanged_DependentValueChanged)
  BadEdited_OutOfRange_DominantValueChanged_DependentValueChanged = (
      UaStatusCode.BadEdited_OutOfRange_DominantValueChanged_DependentValueChanged)
  GoodCommunicationEvent = UaStatusCode.GoodCommunicationEvent
  GoodShutdownEvent = UaStatusCode.GoodShutdownEvent
  GoodCallAgain = UaStatusCode.GoodCallAgain
  GoodNonCriticalTimeout = UaStatusCode.GoodNonCriticalTimeout
  BadInvalidArgument = UaStatusCode.BadInvalidArgument
  BadConnectionRejected = UaStatusCode.BadConnectionRejected
  BadDisconnect = UaStatusCode.BadDisconnect
  BadConnectionClosed = UaStatusCode.BadConnectionClosed
  BadInvalidState = UaStatusCode.BadInvalidState
  BadEndOfStream = UaStatusCode.BadEndOfStream
  BadNoDataAvailable = UaStatusCode.BadNoDataAvailable
  BadWaitingForResponse = UaStatusCode.BadWaitingForResponse
  BadOperationAbandoned = UaStatusCode.BadOperationAbandoned
  BadExpectedStreamToBlock = UaStatusCode.BadExpectedStreamToBlock
  BadWouldBlock = UaStatusCode.BadWouldBlock
  BadSyntaxError = UaStatusCode.BadSyntaxError
  BadMaxConnectionsReached = UaStatusCode.BadMaxConnectionsReached
  UncertainTransducerInManual = UaStatusCode.UncertainTransducerInManual
  UncertainSimulatedValue = UaStatusCode.UncertainSimulatedValue
  UncertainSensorCalibration = UaStatusCode.UncertainSensorCalibration
  UncertainConfigurationError = UaStatusCode.UncertainConfigurationError
  GoodCascadeInitializationAcknowledged = (
      UaStatusCode.GoodCascadeInitializationAcknowledged)
  GoodCascadeInitializationRequest = (
      UaStatusCode.GoodCascadeInitializationRequest)
  GoodCascadeNotInvited = UaStatusCode.GoodCascadeNotInvited
  GoodCascadeNotSelected = UaStatusCode.GoodCascadeNotSelected
  GoodFaultStateActive = UaStatusCode.GoodFaultStateActive
  GoodInitiateFaultState = UaStatusCode.GoodInitiateFaultState
  GoodCascade = UaStatusCode.GoodCascade
  BadDataSetIdInvalid = UaStatusCode.BadDataSetIdInvalid
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = 'QOpcUa'
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {}
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {
      'AccessLevelBit': '_access_level_bit',
      'AccessLevel': '_access_level_bit',
      'AccessLevelExBit': '_access_level_ex_bit',
      'AccessLevelEx': '_access_level_ex_bit',
      'AxisScale': '_axis_scale',
      'ErrorCategory': '_error_category',
      'EventNotifierBit': '_event_notifier_bit',
      'EventNotifier': '_event_notifier_bit',
      'IsAbstract': '_is_abstract',
      'NodeAttribute': '_node_attribute',
      'NodeAttributes': '_node_attribute',
      'NodeClass': '_node_class',
      'NodeClasses': '_node_class',
      'ReferenceTypeId': '_reference_type_id',
      'TimestampsToReturn': '_timestamps_to_return',
      'Types': '_types',
      'UaStatusCode': '_ua_status_code',
      'WriteMaskBit': '_write_mask_bit',
      'WriteMask': '_write_mask_bit',
  }
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {
      'Boolean': 'Types',
      'Int32': 'Types',
      'UInt32': 'Types',
      'Double': 'Types',
      'Float': 'Types',
      'String': 'Types',
      'LocalizedText': 'Types',
      'DateTime': 'Types',
      'UInt16': 'Types',
      'Int16': 'Types',
      'UInt64': 'Types',
      'Int64': 'Types',
      'Byte': 'Types',
      'SByte': 'Types',
      'ByteString': 'Types',
      'XmlElement': 'Types',
      'NodeId': 'Types',
      'Guid': 'Types',
      'QualifiedName': 'Types',
      'StatusCode': 'Types',
      'ExtensionObject': 'Types',
      'Range': 'Types',
      'EUInformation': 'Types',
      'ComplexNumber': 'Types',
      'DoubleComplexNumber': 'Types',
      'AxisInformation': 'Types',
      'XV': 'Types',
      'ExpandedNodeId': 'Types',
      'Argument': 'Types',
      'StructureDefinition': 'Types',
      'StructureField': 'Types',
      'EnumDefinition': 'Types',
      'EnumField': 'Types',
      'DiagnosticInfo': 'Types',
      'SimpleAttributeOperand': 'Types',
      'AttributeOperand': 'Types',
      'LiteralOperand': 'Types',
      'ElementOperand': 'Types',
      'RelativePathElement': 'Types',
      'ContentFilterElement': 'Types',
      'EventFilter': 'Types',
      'Undefined': 'Types',
      'Good': 'UaStatusCode',
      'Uncertain': 'UaStatusCode',
      'Bad': 'UaStatusCode',
      'BadUnexpectedError': 'UaStatusCode',
      'BadInternalError': 'UaStatusCode',
      'BadOutOfMemory': 'UaStatusCode',
      'BadResourceUnavailable': 'UaStatusCode',
      'BadCommunicationError': 'UaStatusCode',
      'BadEncodingError': 'UaStatusCode',
      'BadDecodingError': 'UaStatusCode',
      'BadEncodingLimitsExceeded': 'UaStatusCode',
      'BadRequestTooLarge': 'UaStatusCode',
      'BadResponseTooLarge': 'UaStatusCode',
      'BadUnknownResponse': 'UaStatusCode',
      'BadTimeout': 'UaStatusCode',
      'BadServiceUnsupported': 'UaStatusCode',
      'BadShutdown': 'UaStatusCode',
      'BadServerNotConnected': 'UaStatusCode',
      'BadServerHalted': 'UaStatusCode',
      'BadNothingToDo': 'UaStatusCode',
      'BadTooManyOperations': 'UaStatusCode',
      'BadTooManyMonitoredItems': 'UaStatusCode',
      'BadDataTypeIdUnknown': 'UaStatusCode',
      'BadCertificateInvalid': 'UaStatusCode',
      'BadSecurityChecksFailed': 'UaStatusCode',
      'BadCertificatePolicyCheckFailed': 'UaStatusCode',
      'BadCertificateTimeInvalid': 'UaStatusCode',
      'BadCertificateIssuerTimeInvalid': 'UaStatusCode',
      'BadCertificateHostNameInvalid': 'UaStatusCode',
      'BadCertificateUriInvalid': 'UaStatusCode',
      'BadCertificateUseNotAllowed': 'UaStatusCode',
      'BadCertificateIssuerUseNotAllowed': 'UaStatusCode',
      'BadCertificateUntrusted': 'UaStatusCode',
      'BadCertificateRevocationUnknown': 'UaStatusCode',
      'BadCertificateIssuerRevocationUnknown': 'UaStatusCode',
      'BadCertificateRevoked': 'UaStatusCode',
      'BadCertificateIssuerRevoked': 'UaStatusCode',
      'BadCertificateChainIncomplete': 'UaStatusCode',
      'BadUserAccessDenied': 'UaStatusCode',
      'BadIdentityTokenInvalid': 'UaStatusCode',
      'BadIdentityTokenRejected': 'UaStatusCode',
      'BadSecureChannelIdInvalid': 'UaStatusCode',
      'BadInvalidTimestamp': 'UaStatusCode',
      'BadNonceInvalid': 'UaStatusCode',
      'BadSessionIdInvalid': 'UaStatusCode',
      'BadSessionClosed': 'UaStatusCode',
      'BadSessionNotActivated': 'UaStatusCode',
      'BadSubscriptionIdInvalid': 'UaStatusCode',
      'BadRequestHeaderInvalid': 'UaStatusCode',
      'BadTimestampsToReturnInvalid': 'UaStatusCode',
      'BadRequestCancelledByClient': 'UaStatusCode',
      'BadTooManyArguments': 'UaStatusCode',
      'BadLicenseExpired': 'UaStatusCode',
      'BadLicenseLimitsExceeded': 'UaStatusCode',
      'BadLicenseNotAvailable': 'UaStatusCode',
      'GoodSubscriptionTransferred': 'UaStatusCode',
      'GoodCompletesAsynchronously': 'UaStatusCode',
      'GoodOverload': 'UaStatusCode',
      'GoodClamped': 'UaStatusCode',
      'BadNoCommunication': 'UaStatusCode',
      'BadWaitingForInitialData': 'UaStatusCode',
      'BadNodeIdInvalid': 'UaStatusCode',
      'BadNodeIdUnknown': 'UaStatusCode',
      'BadAttributeIdInvalid': 'UaStatusCode',
      'BadIndexRangeInvalid': 'UaStatusCode',
      'BadIndexRangeNoData': 'UaStatusCode',
      'BadDataEncodingInvalid': 'UaStatusCode',
      'BadDataEncodingUnsupported': 'UaStatusCode',
      'BadNotReadable': 'UaStatusCode',
      'BadNotWritable': 'UaStatusCode',
      'BadOutOfRange': 'UaStatusCode',
      'BadNotSupported': 'UaStatusCode',
      'BadNotFound': 'UaStatusCode',
      'BadObjectDeleted': 'UaStatusCode',
      'BadNotImplemented': 'UaStatusCode',
      'BadMonitoringModeInvalid': 'UaStatusCode',
      'BadMonitoredItemIdInvalid': 'UaStatusCode',
      'BadMonitoredItemFilterInvalid': 'UaStatusCode',
      'BadMonitoredItemFilterUnsupported': 'UaStatusCode',
      'BadFilterNotAllowed': 'UaStatusCode',
      'BadStructureMissing': 'UaStatusCode',
      'BadEventFilterInvalid': 'UaStatusCode',
      'BadContentFilterInvalid': 'UaStatusCode',
      'BadFilterOperatorInvalid': 'UaStatusCode',
      'BadFilterOperatorUnsupported': 'UaStatusCode',
      'BadFilterOperandCountMismatch': 'UaStatusCode',
      'BadFilterOperandInvalid': 'UaStatusCode',
      'BadFilterElementInvalid': 'UaStatusCode',
      'BadFilterLiteralInvalid': 'UaStatusCode',
      'BadContinuationPointInvalid': 'UaStatusCode',
      'BadNoContinuationPoints': 'UaStatusCode',
      'BadReferenceTypeIdInvalid': 'UaStatusCode',
      'BadBrowseDirectionInvalid': 'UaStatusCode',
      'BadNodeNotInView': 'UaStatusCode',
      'BadNumericOverflow': 'UaStatusCode',
      'BadServerUriInvalid': 'UaStatusCode',
      'BadServerNameMissing': 'UaStatusCode',
      'BadDiscoveryUrlMissing': 'UaStatusCode',
      'BadSempahoreFileMissing': 'UaStatusCode',
      'BadRequestTypeInvalid': 'UaStatusCode',
      'BadSecurityModeRejected': 'UaStatusCode',
      'BadSecurityPolicyRejected': 'UaStatusCode',
      'BadTooManySessions': 'UaStatusCode',
      'BadUserSignatureInvalid': 'UaStatusCode',
      'BadApplicationSignatureInvalid': 'UaStatusCode',
      'BadNoValidCertificates': 'UaStatusCode',
      'BadIdentityChangeNotSupported': 'UaStatusCode',
      'BadRequestCancelledByRequest': 'UaStatusCode',
      'BadParentNodeIdInvalid': 'UaStatusCode',
      'BadReferenceNotAllowed': 'UaStatusCode',
      'BadNodeIdRejected': 'UaStatusCode',
      'BadNodeIdExists': 'UaStatusCode',
      'BadNodeClassInvalid': 'UaStatusCode',
      'BadBrowseNameInvalid': 'UaStatusCode',
      'BadBrowseNameDuplicated': 'UaStatusCode',
      'BadNodeAttributesInvalid': 'UaStatusCode',
      'BadTypeDefinitionInvalid': 'UaStatusCode',
      'BadSourceNodeIdInvalid': 'UaStatusCode',
      'BadTargetNodeIdInvalid': 'UaStatusCode',
      'BadDuplicateReferenceNotAllowed': 'UaStatusCode',
      'BadInvalidSelfReference': 'UaStatusCode',
      'BadReferenceLocalOnly': 'UaStatusCode',
      'BadNoDeleteRights': 'UaStatusCode',
      'UncertainReferenceNotDeleted': 'UaStatusCode',
      'BadServerIndexInvalid': 'UaStatusCode',
      'BadViewIdUnknown': 'UaStatusCode',
      'BadViewTimestampInvalid': 'UaStatusCode',
      'BadViewParameterMismatch': 'UaStatusCode',
      'BadViewVersionInvalid': 'UaStatusCode',
      'UncertainNotAllNodesAvailable': 'UaStatusCode',
      'GoodResultsMayBeIncomplete': 'UaStatusCode',
      'BadNotTypeDefinition': 'UaStatusCode',
      'UncertainReferenceOutOfServer': 'UaStatusCode',
      'BadTooManyMatches': 'UaStatusCode',
      'BadQueryTooComplex': 'UaStatusCode',
      'BadNoMatch': 'UaStatusCode',
      'BadMaxAgeInvalid': 'UaStatusCode',
      'BadSecurityModeInsufficient': 'UaStatusCode',
      'BadHistoryOperationInvalid': 'UaStatusCode',
      'BadHistoryOperationUnsupported': 'UaStatusCode',
      'BadInvalidTimestampArgument': 'UaStatusCode',
      'BadWriteNotSupported': 'UaStatusCode',
      'BadTypeMismatch': 'UaStatusCode',
      'BadMethodInvalid': 'UaStatusCode',
      'BadArgumentsMissing': 'UaStatusCode',
      'BadNotExecutable': 'UaStatusCode',
      'BadTooManySubscriptions': 'UaStatusCode',
      'BadTooManyPublishRequests': 'UaStatusCode',
      'BadNoSubscription': 'UaStatusCode',
      'BadSequenceNumberUnknown': 'UaStatusCode',
      'GoodRetransmissionQueueNotSupported': 'UaStatusCode',
      'BadMessageNotAvailable': 'UaStatusCode',
      'BadInsufficientClientProfile': 'UaStatusCode',
      'BadStateNotActive': 'UaStatusCode',
      'BadAlreadyExists': 'UaStatusCode',
      'BadTcpServerTooBusy': 'UaStatusCode',
      'BadTcpMessageTypeInvalid': 'UaStatusCode',
      'BadTcpSecureChannelUnknown': 'UaStatusCode',
      'BadTcpMessageTooLarge': 'UaStatusCode',
      'BadTcpNotEnoughResources': 'UaStatusCode',
      'BadTcpInternalError': 'UaStatusCode',
      'BadTcpEndpointUrlInvalid': 'UaStatusCode',
      'BadRequestInterrupted': 'UaStatusCode',
      'BadRequestTimeout': 'UaStatusCode',
      'BadSecureChannelClosed': 'UaStatusCode',
      'BadSecureChannelTokenUnknown': 'UaStatusCode',
      'BadSequenceNumberInvalid': 'UaStatusCode',
      'BadProtocolVersionUnsupported': 'UaStatusCode',
      'BadConfigurationError': 'UaStatusCode',
      'BadNotConnected': 'UaStatusCode',
      'BadDeviceFailure': 'UaStatusCode',
      'BadSensorFailure': 'UaStatusCode',
      'BadOutOfService': 'UaStatusCode',
      'BadDeadbandFilterInvalid': 'UaStatusCode',
      'UncertainNoCommunicationLastUsableValue': 'UaStatusCode',
      'UncertainLastUsableValue': 'UaStatusCode',
      'UncertainSubstituteValue': 'UaStatusCode',
      'UncertainInitialValue': 'UaStatusCode',
      'UncertainSensorNotAccurate': 'UaStatusCode',
      'UncertainEngineeringUnitsExceeded': 'UaStatusCode',
      'UncertainSubNormal': 'UaStatusCode',
      'GoodLocalOverride': 'UaStatusCode',
      'BadRefreshInProgress': 'UaStatusCode',
      'BadConditionAlreadyDisabled': 'UaStatusCode',
      'BadConditionAlreadyEnabled': 'UaStatusCode',
      'BadConditionDisabled': 'UaStatusCode',
      'BadEventIdUnknown': 'UaStatusCode',
      'BadEventNotAcknowledgeable': 'UaStatusCode',
      'BadDialogNotActive': 'UaStatusCode',
      'BadDialogResponseInvalid': 'UaStatusCode',
      'BadConditionBranchAlreadyAcked': 'UaStatusCode',
      'BadConditionBranchAlreadyConfirmed': 'UaStatusCode',
      'BadConditionAlreadyShelved': 'UaStatusCode',
      'BadConditionNotShelved': 'UaStatusCode',
      'BadShelvingTimeOutOfRange': 'UaStatusCode',
      'BadNoData': 'UaStatusCode',
      'BadBoundNotFound': 'UaStatusCode',
      'BadBoundNotSupported': 'UaStatusCode',
      'BadDataLost': 'UaStatusCode',
      'BadDataUnavailable': 'UaStatusCode',
      'BadEntryExists': 'UaStatusCode',
      'BadNoEntryExists': 'UaStatusCode',
      'BadTimestampNotSupported': 'UaStatusCode',
      'GoodEntryInserted': 'UaStatusCode',
      'GoodEntryReplaced': 'UaStatusCode',
      'UncertainDataSubNormal': 'UaStatusCode',
      'GoodNoData': 'UaStatusCode',
      'GoodMoreData': 'UaStatusCode',
      'BadAggregateListMismatch': 'UaStatusCode',
      'BadAggregateNotSupported': 'UaStatusCode',
      'BadAggregateInvalidInputs': 'UaStatusCode',
      'BadAggregateConfigurationRejected': 'UaStatusCode',
      'GoodDataIgnored': 'UaStatusCode',
      'BadRequestNotAllowed': 'UaStatusCode',
      'BadRequestNotComplete': 'UaStatusCode',
      'BadTransactionPending': 'UaStatusCode',
      'BadTicketRequired': 'UaStatusCode',
      'BadTicketInvalid': 'UaStatusCode',
      'BadLocked': 'UaStatusCode',
      'GoodEdited': 'UaStatusCode',
      'GoodPostActionFailed': 'UaStatusCode',
      'UncertainDominantValueChanged': 'UaStatusCode',
      'GoodDependentValueChanged': 'UaStatusCode',
      'BadDominantValueChanged': 'UaStatusCode',
      'UncertainDependentValueChanged': 'UaStatusCode',
      'BadDependentValueChanged': 'UaStatusCode',
      'GoodEdited_DependentValueChanged': 'UaStatusCode',
      'GoodEdited_DominantValueChanged': 'UaStatusCode',
      'GoodEdited_DominantValueChanged_DependentValueChanged':
          'UaStatusCode',
      'BadEdited_OutOfRange': 'UaStatusCode',
      'BadInitialValue_OutOfRange': 'UaStatusCode',
      'BadOutOfRange_DominantValueChanged': 'UaStatusCode',
      'BadEdited_OutOfRange_DominantValueChanged': 'UaStatusCode',
      'BadOutOfRange_DominantValueChanged_DependentValueChanged':
          'UaStatusCode',
      'BadEdited_OutOfRange_DominantValueChanged_DependentValueChanged':
          'UaStatusCode',
      'GoodCommunicationEvent': 'UaStatusCode',
      'GoodShutdownEvent': 'UaStatusCode',
      'GoodCallAgain': 'UaStatusCode',
      'GoodNonCriticalTimeout': 'UaStatusCode',
      'BadInvalidArgument': 'UaStatusCode',
      'BadConnectionRejected': 'UaStatusCode',
      'BadDisconnect': 'UaStatusCode',
      'BadConnectionClosed': 'UaStatusCode',
      'BadInvalidState': 'UaStatusCode',
      'BadEndOfStream': 'UaStatusCode',
      'BadNoDataAvailable': 'UaStatusCode',
      'BadWaitingForResponse': 'UaStatusCode',
      'BadOperationAbandoned': 'UaStatusCode',
      'BadExpectedStreamToBlock': 'UaStatusCode',
      'BadWouldBlock': 'UaStatusCode',
      'BadSyntaxError': 'UaStatusCode',
      'BadMaxConnectionsReached': 'UaStatusCode',
      'UncertainTransducerInManual': 'UaStatusCode',
      'UncertainSimulatedValue': 'UaStatusCode',
      'UncertainSensorCalibration': 'UaStatusCode',
      'UncertainConfigurationError': 'UaStatusCode',
      'GoodCascadeInitializationAcknowledged': 'UaStatusCode',
      'GoodCascadeInitializationRequest': 'UaStatusCode',
      'GoodCascadeNotInvited': 'UaStatusCode',
      'GoodCascadeNotSelected': 'UaStatusCode',
      'GoodFaultStateActive': 'UaStatusCode',
      'GoodInitiateFaultState': 'UaStatusCode',
      'GoodCascade': 'UaStatusCode',
      'BadDataSetIdInvalid': 'UaStatusCode',
  }
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = (
      'NodeIds',
  )
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {}


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtOpcUa.QOpcUa import AccessLevelBit'. Python calls this
    for a name the package does not hold yet. A class is brought in with its
    file, which brings in the files that class needs and no others. A
    namespace is a package of its own. A member of an enumerating class is
    taken from that class: C++ has it as a name of the package itself. What
    this gives is kept here for the next time.

    Raises
    ------

    AttributeError
      The package has nothing of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
    elif name in __class_files__:
      fileName = __class_files__[name]
      module = importlib.import_module('.%s' % fileName, __name__)
      value = getattr(module, name)
    elif name in __enumerating_files__:
      fileName = __enumerating_files__[name]
      module = importlib.import_module('.%s' % fileName, __name__)
      value = getattr(module, name)
    elif name in __member_classes__:
      value = getattr(__getattr__(__member_classes__[name]), name)
    else:
      #  The same namespace in another part may hold it.
      for other in __also_in__:
        space = importlib.import_module(other, __name__)
        if name in space.__dir__():
          value = getattr(space, name)
          break
      else:
        infoSpec = """module '%s' has no attribute '%s'"""
        raise AttributeError(infoSpec % (__name__, name)) from None
    globals()[name] = value
    return value


  def __dir__() -> List[str]:
    """Names everything of the package, brought in or not."""
    return [*__all__]
