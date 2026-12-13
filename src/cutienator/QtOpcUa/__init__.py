"""
The 'cutienator.QtOpcUa' package provides the cute classes of the part
of Qt named QtOpcUa, under the name PySide6 has for it.

  from cutienator.QtOpcUa import QOpcUaComplexNumber

A class is brought in the first time it is asked for, with the files it
needs and no others. So bringing in the package costs nothing, and a
program pays for the classes it uses.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'QOpcUaComplexNumber',
    'QOpcUaConnectionSettings',
    'QOpcUaContentFilterElementResult',
    'QOpcUaDoubleComplexNumber',
    'QOpcUaElementOperand',
    'QOpcUaErrorState',
    'QOpcUaRange',
    'QOpcUaX509Extension',
    'QOpcUaXValue',
    'QOpcUaEventFilterResult',
    'QOpcUaX509ExtensionBasicConstraints',
    'QOpcUaX509ExtensionExtendedKeyUsage',
    'QOpcUaX509ExtensionKeyUsage',
    'QOpcUaBrowseRequest',
    'QOpcUaDiagnosticInfo',
    'QOpcUaExpandedNodeId',
    'QOpcUaExtensionObject',
    'QOpcUaHistoryEvent',
    'QOpcUaPkiConfiguration',
    'QOpcUaQualifiedName',
    'QOpcUaReadItem',
    'QOpcUaWriteResult',
    'QOpcUaX509DistinguishedName',
    'QOpcUaX509ExtensionSubjectAlternativeName',
    'QOpcUaAddReferenceItem',
    'QOpcUaBinaryDataEncoding',
    'QOpcUaBrowsePathTarget',
    'QOpcUaDeleteReferenceItem',
    'QOpcUaRelativePathElement',
    'QOpcUaSimpleAttributeOperand',
    'QOpcUaAttributeOperand',
    'QOpcUaAuthenticationInformation',
    'QOpcUaDataValue',
    'QOpcUaHistoryReadRawRequest',
    'QOpcUaKeyPair',
    'QOpcUaLiteralOperand',
    'QOpcUaLocalizedText',
    'QOpcUaMultiDimensionalArray',
    'QOpcUaPlugin',
    'QOpcUaProvider',
    'QOpcUaReadResult',
    'QOpcUaUserTokenPolicy',
    'QOpcUaVariant',
    'QOpcUaWriteItem',
    'QOpcUaApplicationDescription',
    'QOpcUaArgument',
    'QOpcUaContentFilterElement',
    'QOpcUaEUInformation',
    'QOpcUaEnumField',
    'QOpcUaHistoryData',
    'QOpcUaNodeCreationAttributes',
    'QOpcUaReferenceDescription',
    'QOpcUaStructureField',
    'QOpcUaX509CertificateSigningRequest',
    'QOpcUaAddNodeItem',
    'QOpcUaApplicationIdentity',
    'QOpcUaApplicationRecordDataType',
    'QOpcUaAxisInformation',
    'QOpcUaEndpointDescription',
    'QOpcUaEnumDefinition',
    'QOpcUaStructureDefinition',
    'QOpcUaGdsClient',
    'QOpcUaGenericStructValue',
    'QOpcUaHistoryReadEventRequest',
    'QOpcUaMonitoringParameters',
    'QOpcUaClient',
    'QOpcUaNode',
    'QOpcUaHistoryReadResponse',
    'QOpcUaGenericStructHandler',
    'QOpcUa',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_opc_ua_complex_number import QOpcUaComplexNumber
  from ._q_opc_ua_connection_settings import QOpcUaConnectionSettings
  from ._q_opc_ua_content_filter_element_result import (
      QOpcUaContentFilterElementResult)
  from ._q_opc_ua_double_complex_number import QOpcUaDoubleComplexNumber
  from ._q_opc_ua_element_operand import QOpcUaElementOperand
  from ._q_opc_ua_error_state import QOpcUaErrorState
  from ._q_opc_ua_range import QOpcUaRange
  from ._q_opc_ua_x509_extension import QOpcUaX509Extension
  from ._q_opc_ua_x_value import QOpcUaXValue
  from ._q_opc_ua_event_filter_result import QOpcUaEventFilterResult
  from ._q_opc_ua_x509_extension_basic_constraints import (
      QOpcUaX509ExtensionBasicConstraints)
  from ._q_opc_ua_x509_extension_extended_key_usage import (
      QOpcUaX509ExtensionExtendedKeyUsage)
  from ._q_opc_ua_x509_extension_key_usage import QOpcUaX509ExtensionKeyUsage
  from ._q_opc_ua_browse_request import QOpcUaBrowseRequest
  from ._q_opc_ua_diagnostic_info import QOpcUaDiagnosticInfo
  from ._q_opc_ua_expanded_node_id import QOpcUaExpandedNodeId
  from ._q_opc_ua_extension_object import QOpcUaExtensionObject
  from ._q_opc_ua_history_event import QOpcUaHistoryEvent
  from ._q_opc_ua_pki_configuration import QOpcUaPkiConfiguration
  from ._q_opc_ua_qualified_name import QOpcUaQualifiedName
  from ._q_opc_ua_read_item import QOpcUaReadItem
  from ._q_opc_ua_write_result import QOpcUaWriteResult
  from ._q_opc_ua_x509_distinguished_name import QOpcUaX509DistinguishedName
  from ._q_opc_ua_x509_extension_subject_alternative_name import (
      QOpcUaX509ExtensionSubjectAlternativeName)
  from ._q_opc_ua_add_reference_item import QOpcUaAddReferenceItem
  from ._q_opc_ua_binary_data_encoding import QOpcUaBinaryDataEncoding
  from ._q_opc_ua_browse_path_target import QOpcUaBrowsePathTarget
  from ._q_opc_ua_delete_reference_item import QOpcUaDeleteReferenceItem
  from ._q_opc_ua_relative_path_element import QOpcUaRelativePathElement
  from ._q_opc_ua_simple_attribute_operand import (
      QOpcUaSimpleAttributeOperand)
  from ._q_opc_ua_attribute_operand import QOpcUaAttributeOperand
  from ._q_opc_ua_authentication_information import (
      QOpcUaAuthenticationInformation)
  from ._q_opc_ua_data_value import QOpcUaDataValue
  from ._q_opc_ua_history_read_raw_request import QOpcUaHistoryReadRawRequest
  from ._q_opc_ua_key_pair import QOpcUaKeyPair
  from ._q_opc_ua_literal_operand import QOpcUaLiteralOperand
  from ._q_opc_ua_localized_text import QOpcUaLocalizedText
  from ._q_opc_ua_multi_dimensional_array import QOpcUaMultiDimensionalArray
  from ._q_opc_ua_plugin import QOpcUaPlugin
  from ._q_opc_ua_provider import QOpcUaProvider
  from ._q_opc_ua_read_result import QOpcUaReadResult
  from ._q_opc_ua_user_token_policy import QOpcUaUserTokenPolicy
  from ._q_opc_ua_variant import QOpcUaVariant
  from ._q_opc_ua_write_item import QOpcUaWriteItem
  from ._q_opc_ua_application_description import QOpcUaApplicationDescription
  from ._q_opc_ua_argument import QOpcUaArgument
  from ._q_opc_ua_content_filter_element import QOpcUaContentFilterElement
  from ._q_opc_ua_e_u_information import QOpcUaEUInformation
  from ._q_opc_ua_enum_field import QOpcUaEnumField
  from ._q_opc_ua_history_data import QOpcUaHistoryData
  from ._q_opc_ua_node_creation_attributes import (
      QOpcUaNodeCreationAttributes)
  from ._q_opc_ua_reference_description import QOpcUaReferenceDescription
  from ._q_opc_ua_structure_field import QOpcUaStructureField
  from ._q_opc_ua_x509_certificate_signing_request import (
      QOpcUaX509CertificateSigningRequest)
  from ._q_opc_ua_add_node_item import QOpcUaAddNodeItem
  from ._q_opc_ua_application_identity import QOpcUaApplicationIdentity
  from ._q_opc_ua_application_record_data_type import (
      QOpcUaApplicationRecordDataType)
  from ._q_opc_ua_axis_information import QOpcUaAxisInformation
  from ._q_opc_ua_endpoint_description import QOpcUaEndpointDescription
  from ._q_opc_ua_enum_definition import QOpcUaEnumDefinition
  from ._q_opc_ua_structure_definition import QOpcUaStructureDefinition
  from ._q_opc_ua_gds_client import QOpcUaGdsClient
  from ._q_opc_ua_generic_struct_value import QOpcUaGenericStructValue
  from ._q_opc_ua_history_read_event_request import (
      QOpcUaHistoryReadEventRequest)
  from ._q_opc_ua_monitoring_parameters import QOpcUaMonitoringParameters
  from ._q_opc_ua_client import QOpcUaClient
  from ._q_opc_ua_node import QOpcUaNode
  from ._q_opc_ua_history_read_response import QOpcUaHistoryReadResponse
  from ._q_opc_ua_generic_struct_handler import QOpcUaGenericStructHandler
  from . import QOpcUa
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QOpcUaComplexNumber': '_q_opc_ua_complex_number',
      'QOpcUaConnectionSettings': '_q_opc_ua_connection_settings',
      'QOpcUaContentFilterElementResult':
          '_q_opc_ua_content_filter_element_result',
      'QOpcUaDoubleComplexNumber': '_q_opc_ua_double_complex_number',
      'QOpcUaElementOperand': '_q_opc_ua_element_operand',
      'QOpcUaErrorState': '_q_opc_ua_error_state',
      'QOpcUaRange': '_q_opc_ua_range',
      'QOpcUaX509Extension': '_q_opc_ua_x509_extension',
      'QOpcUaXValue': '_q_opc_ua_x_value',
      'QOpcUaEventFilterResult': '_q_opc_ua_event_filter_result',
      'QOpcUaX509ExtensionBasicConstraints':
          '_q_opc_ua_x509_extension_basic_constraints',
      'QOpcUaX509ExtensionExtendedKeyUsage':
          '_q_opc_ua_x509_extension_extended_key_usage',
      'QOpcUaX509ExtensionKeyUsage': '_q_opc_ua_x509_extension_key_usage',
      'QOpcUaBrowseRequest': '_q_opc_ua_browse_request',
      'QOpcUaDiagnosticInfo': '_q_opc_ua_diagnostic_info',
      'QOpcUaExpandedNodeId': '_q_opc_ua_expanded_node_id',
      'QOpcUaExtensionObject': '_q_opc_ua_extension_object',
      'QOpcUaHistoryEvent': '_q_opc_ua_history_event',
      'QOpcUaPkiConfiguration': '_q_opc_ua_pki_configuration',
      'QOpcUaQualifiedName': '_q_opc_ua_qualified_name',
      'QOpcUaReadItem': '_q_opc_ua_read_item',
      'QOpcUaWriteResult': '_q_opc_ua_write_result',
      'QOpcUaX509DistinguishedName': '_q_opc_ua_x509_distinguished_name',
      'QOpcUaX509ExtensionSubjectAlternativeName':
          '_q_opc_ua_x509_extension_subject_alternative_name',
      'QOpcUaAddReferenceItem': '_q_opc_ua_add_reference_item',
      'QOpcUaBinaryDataEncoding': '_q_opc_ua_binary_data_encoding',
      'QOpcUaBrowsePathTarget': '_q_opc_ua_browse_path_target',
      'QOpcUaDeleteReferenceItem': '_q_opc_ua_delete_reference_item',
      'QOpcUaRelativePathElement': '_q_opc_ua_relative_path_element',
      'QOpcUaSimpleAttributeOperand': '_q_opc_ua_simple_attribute_operand',
      'QOpcUaAttributeOperand': '_q_opc_ua_attribute_operand',
      'QOpcUaAuthenticationInformation':
          '_q_opc_ua_authentication_information',
      'QOpcUaDataValue': '_q_opc_ua_data_value',
      'QOpcUaHistoryReadRawRequest': '_q_opc_ua_history_read_raw_request',
      'QOpcUaKeyPair': '_q_opc_ua_key_pair',
      'QOpcUaLiteralOperand': '_q_opc_ua_literal_operand',
      'QOpcUaLocalizedText': '_q_opc_ua_localized_text',
      'QOpcUaMultiDimensionalArray': '_q_opc_ua_multi_dimensional_array',
      'QOpcUaPlugin': '_q_opc_ua_plugin',
      'QOpcUaProvider': '_q_opc_ua_provider',
      'QOpcUaReadResult': '_q_opc_ua_read_result',
      'QOpcUaUserTokenPolicy': '_q_opc_ua_user_token_policy',
      'QOpcUaVariant': '_q_opc_ua_variant',
      'QOpcUaWriteItem': '_q_opc_ua_write_item',
      'QOpcUaApplicationDescription': '_q_opc_ua_application_description',
      'QOpcUaArgument': '_q_opc_ua_argument',
      'QOpcUaContentFilterElement': '_q_opc_ua_content_filter_element',
      'QOpcUaEUInformation': '_q_opc_ua_e_u_information',
      'QOpcUaEnumField': '_q_opc_ua_enum_field',
      'QOpcUaHistoryData': '_q_opc_ua_history_data',
      'QOpcUaNodeCreationAttributes': '_q_opc_ua_node_creation_attributes',
      'QOpcUaReferenceDescription': '_q_opc_ua_reference_description',
      'QOpcUaStructureField': '_q_opc_ua_structure_field',
      'QOpcUaX509CertificateSigningRequest':
          '_q_opc_ua_x509_certificate_signing_request',
      'QOpcUaAddNodeItem': '_q_opc_ua_add_node_item',
      'QOpcUaApplicationIdentity': '_q_opc_ua_application_identity',
      'QOpcUaApplicationRecordDataType':
          '_q_opc_ua_application_record_data_type',
      'QOpcUaAxisInformation': '_q_opc_ua_axis_information',
      'QOpcUaEndpointDescription': '_q_opc_ua_endpoint_description',
      'QOpcUaEnumDefinition': '_q_opc_ua_enum_definition',
      'QOpcUaStructureDefinition': '_q_opc_ua_structure_definition',
      'QOpcUaGdsClient': '_q_opc_ua_gds_client',
      'QOpcUaGenericStructValue': '_q_opc_ua_generic_struct_value',
      'QOpcUaHistoryReadEventRequest':
          '_q_opc_ua_history_read_event_request',
      'QOpcUaMonitoringParameters': '_q_opc_ua_monitoring_parameters',
      'QOpcUaClient': '_q_opc_ua_client',
      'QOpcUaNode': '_q_opc_ua_node',
      'QOpcUaHistoryReadResponse': '_q_opc_ua_history_read_response',
      'QOpcUaGenericStructHandler': '_q_opc_ua_generic_struct_handler',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {}
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {}
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = (
      'QOpcUa',
  )
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_q_opc_ua_monitoring_parameters',
       'QOpcUaMonitoringParameters.DataChangeFilter'):
          'QOpcUaMonitoringParameters.DataChangeFilter',
      ('_q_opc_ua_monitoring_parameters',
       'QOpcUaMonitoringParameters.EventFilter'):
          'QOpcUaMonitoringParameters.EventFilter',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtOpcUa import QOpcUaComplexNumber'. Python calls this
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
