"""
The 'cutienator.QtQml' package provides the cute classes of the part of
Qt named QtQml, under the name PySide6 has for it.

  from cutienator.QtQml import QQmlListProperty, QJSListForInIterator

A class is brought in the first time it is asked for, with the files it
needs and no others. So bringing in the package costs nothing, and a
program pays for the classes it uses.

'QQmlListProperty' is written by hand on 2026-12-07, its file whole and
its name here, in '__all__', the imports for the type checker and
'__class_files__': Qt's QQmlListProperty is a pattern for classes, which
PackageGenerator does not name. So are, on 2026-12-16,
'QQmlComponentAttached', a class of a header ClassGenerator reads no
class of, and 'qmlAttachedPropertiesObject', a function of Qt that belongs
to no class, which is brought in as a class is.

Qt's functions that belong to no class, as 'qmlRegisterType' and
'qmlContext', are written by hand on 2026-12-16, each in a file of its
own, and brought in as a class is; 'qmlRegisterUncreatableMetaObject' on
2026-12-22.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'QQmlListProperty',
    'QQmlComponentAttached',
    'qmlAttachedPropertiesObject',
    'QJSListForInIterator',
    'QJSListForOfIterator',
    'QJSListIndexClamp',
    'QJSNumberCoercion',
    'QJSPrimitiveNull',
    'QJSPrimitiveUndefined',
    'QQmlIncubationController',
    'QQmlModuleRegistration',
    'QQmlParserStatus',
    'QQmlTriviallyDestructibleDebuggingEnabler',
    'QQmlTypesExtensionInterface',
    'QQmlDebuggingEnabler',
    'QQmlAbstractUrlInterceptor',
    'QJSPrimitiveValue',
    'QQmlError',
    'QQmlImageProviderBase',
    'QQmlIncubator',
    'QQmlInfo',
    'QQmlNetworkAccessManagerFactory',
    'QQmlPropertyMap',
    'QQmlTypeNotAvailable',
    'QQmlContext',
    'QQmlProperty',
    'QJSValue',
    'QJSEngine',
    'QQmlEngine',
    'QQmlComponent',
    'QJSManagedValue',
    'QQmlEngineExtensionInterface',
    'QQmlExtensionInterface',
    'QJSValueIterator',
    'QQmlApplicationEngine',
    'QQmlEngineExtensionPlugin',
    'QQmlExtensionPlugin',
    'QQmlFile',
    'QQmlFileSelector',
    'QQmlListReference',
    'QQmlPropertyValueSource',
    'QQmlScriptString',
    'QQmlExpression',
    'QJSValueList',
    'qmlEngine',
    'qmlInfo',
    'qmlWarning',
    'qmlDebug',
    'qmlContext',
    'qjsEngine',
    'qmlRegisterType',
    'qmlRegisterSingletonType',
    'qmlRegisterSingletonInstance',
    'qmlRegisterUncreatableType',
    'qmlRegisterUncreatableMetaObject',
    'qmlRegisterAnonymousType',
    'qmlRegisterTypeNotAvailable',
    'qmlTypeId',
    'qmlProtectModule',
    'qmlRegisterModule',
    'qmlRegisterModuleImport',
    'qmlUnregisterModuleImport',
    'qmlClearTypeRegistrations',
    'QQmlModuleImportSpecialVersions',
    'QQmlModuleImportModuleAny',
    'QQmlModuleImportLatest',
    'QQmlModuleImportAuto',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_qml_list_property import QQmlListProperty
  from ._q_qml_component_attached import QQmlComponentAttached
  from ._qml_attached_properties_object import qmlAttachedPropertiesObject
  from ._q_j_s_list_for_in_iterator import QJSListForInIterator
  from ._q_j_s_list_for_of_iterator import QJSListForOfIterator
  from ._q_j_s_list_index_clamp import QJSListIndexClamp
  from ._q_j_s_number_coercion import QJSNumberCoercion
  from ._q_j_s_primitive_null import QJSPrimitiveNull
  from ._q_j_s_primitive_undefined import QJSPrimitiveUndefined
  from ._q_qml_incubation_controller import QQmlIncubationController
  from ._q_qml_module_registration import QQmlModuleRegistration
  from ._q_qml_parser_status import QQmlParserStatus
  from ._q_qml_trivially_destructible_debugging_enabler import (
      QQmlTriviallyDestructibleDebuggingEnabler)
  from ._q_qml_types_extension_interface import QQmlTypesExtensionInterface
  from ._q_qml_debugging_enabler import QQmlDebuggingEnabler
  from ._q_qml_abstract_url_interceptor import QQmlAbstractUrlInterceptor
  from ._q_j_s_primitive_value import QJSPrimitiveValue
  from ._q_qml_error import QQmlError
  from ._q_qml_image_provider_base import QQmlImageProviderBase
  from ._q_qml_incubator import QQmlIncubator
  from ._q_qml_info import QQmlInfo
  from ._q_qml_network_access_manager_factory import (
      QQmlNetworkAccessManagerFactory)
  from ._q_qml_property_map import QQmlPropertyMap
  from ._q_qml_type_not_available import QQmlTypeNotAvailable
  from ._q_qml_context import QQmlContext
  from ._q_qml_property import QQmlProperty
  from ._q_j_s_value import QJSValue
  from ._q_j_s_engine import QJSEngine
  from ._q_qml_engine import QQmlEngine
  from ._q_qml_component import QQmlComponent
  from ._q_j_s_managed_value import QJSManagedValue
  from ._q_qml_engine_extension_interface import QQmlEngineExtensionInterface
  from ._q_qml_extension_interface import QQmlExtensionInterface
  from ._q_j_s_value_iterator import QJSValueIterator
  from ._q_qml_application_engine import QQmlApplicationEngine
  from ._q_qml_engine_extension_plugin import QQmlEngineExtensionPlugin
  from ._q_qml_extension_plugin import QQmlExtensionPlugin
  from ._q_qml_file import QQmlFile
  from ._q_qml_file_selector import QQmlFileSelector
  from ._q_qml_list_reference import QQmlListReference
  from ._q_qml_property_value_source import QQmlPropertyValueSource
  from ._q_qml_script_string import QQmlScriptString
  from ._q_qml_expression import QQmlExpression
  from ._q_j_s_value import QJSValueList
  from ._qml_engine import qmlEngine
  from ._qml_info import qmlInfo
  from ._qml_warning import qmlWarning
  from ._qml_debug import qmlDebug
  from ._qml_context import qmlContext
  from ._qjs_engine import qjsEngine
  from ._qml_register_type import qmlRegisterType
  from ._qml_register_singleton_type import qmlRegisterSingletonType
  from ._qml_register_singleton_instance import (
      qmlRegisterSingletonInstance)
  from ._qml_register_uncreatable_type import qmlRegisterUncreatableType
  from ._qml_register_uncreatable_meta_object import (
      qmlRegisterUncreatableMetaObject)
  from ._qml_register_anonymous_type import qmlRegisterAnonymousType
  from ._qml_register_type_not_available import (
      qmlRegisterTypeNotAvailable)
  from ._qml_type_id import qmlTypeId
  from ._qml_protect_module import qmlProtectModule
  from ._qml_register_module import qmlRegisterModule
  from ._qml_register_module_import import qmlRegisterModuleImport
  from ._qml_unregister_module_import import qmlUnregisterModuleImport
  from ._qml_clear_type_registrations import qmlClearTypeRegistrations
  from ._q_qml_module_import_special_versions import (
      QQmlModuleImportSpecialVersions)

  QQmlModuleImportModuleAny = (
      QQmlModuleImportSpecialVersions.QQmlModuleImportModuleAny)
  QQmlModuleImportLatest = (
      QQmlModuleImportSpecialVersions.QQmlModuleImportLatest)
  QQmlModuleImportAuto = QQmlModuleImportSpecialVersions.QQmlModuleImportAuto
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QQmlListProperty': '_q_qml_list_property',
      'QQmlComponentAttached': '_q_qml_component_attached',
      'qmlAttachedPropertiesObject': '_qml_attached_properties_object',
      'QJSListForInIterator': '_q_j_s_list_for_in_iterator',
      'QJSListForOfIterator': '_q_j_s_list_for_of_iterator',
      'QJSListIndexClamp': '_q_j_s_list_index_clamp',
      'QJSNumberCoercion': '_q_j_s_number_coercion',
      'QJSPrimitiveNull': '_q_j_s_primitive_null',
      'QJSPrimitiveUndefined': '_q_j_s_primitive_undefined',
      'QQmlIncubationController': '_q_qml_incubation_controller',
      'QQmlModuleRegistration': '_q_qml_module_registration',
      'QQmlParserStatus': '_q_qml_parser_status',
      'QQmlTriviallyDestructibleDebuggingEnabler':
          '_q_qml_trivially_destructible_debugging_enabler',
      'QQmlTypesExtensionInterface': '_q_qml_types_extension_interface',
      'QQmlDebuggingEnabler': '_q_qml_debugging_enabler',
      'QQmlAbstractUrlInterceptor': '_q_qml_abstract_url_interceptor',
      'QJSPrimitiveValue': '_q_j_s_primitive_value',
      'QQmlError': '_q_qml_error',
      'QQmlImageProviderBase': '_q_qml_image_provider_base',
      'QQmlIncubator': '_q_qml_incubator',
      'QQmlInfo': '_q_qml_info',
      'QQmlNetworkAccessManagerFactory':
          '_q_qml_network_access_manager_factory',
      'QQmlPropertyMap': '_q_qml_property_map',
      'QQmlTypeNotAvailable': '_q_qml_type_not_available',
      'QQmlContext': '_q_qml_context',
      'QQmlProperty': '_q_qml_property',
      'QJSValue': '_q_j_s_value',
      'QJSEngine': '_q_j_s_engine',
      'QQmlEngine': '_q_qml_engine',
      'QQmlComponent': '_q_qml_component',
      'QJSManagedValue': '_q_j_s_managed_value',
      'QQmlEngineExtensionInterface': '_q_qml_engine_extension_interface',
      'QQmlExtensionInterface': '_q_qml_extension_interface',
      'QJSValueIterator': '_q_j_s_value_iterator',
      'QQmlApplicationEngine': '_q_qml_application_engine',
      'QQmlEngineExtensionPlugin': '_q_qml_engine_extension_plugin',
      'QQmlExtensionPlugin': '_q_qml_extension_plugin',
      'QQmlFile': '_q_qml_file',
      'QQmlFileSelector': '_q_qml_file_selector',
      'QQmlListReference': '_q_qml_list_reference',
      'QQmlPropertyValueSource': '_q_qml_property_value_source',
      'QQmlScriptString': '_q_qml_script_string',
      'QQmlExpression': '_q_qml_expression',
      'QJSValueList': '_q_j_s_value',
      'qmlEngine': '_qml_engine',
      'qmlInfo': '_qml_info',
      'qmlWarning': '_qml_warning',
      'qmlDebug': '_qml_debug',
      'qmlContext': '_qml_context',
      'qjsEngine': '_qjs_engine',
      'qmlRegisterType': '_qml_register_type',
      'qmlRegisterSingletonType': '_qml_register_singleton_type',
      'qmlRegisterSingletonInstance': '_qml_register_singleton_instance',
      'qmlRegisterUncreatableType': '_qml_register_uncreatable_type',
      'qmlRegisterUncreatableMetaObject':
          '_qml_register_uncreatable_meta_object',
      'qmlRegisterAnonymousType': '_qml_register_anonymous_type',
      'qmlRegisterTypeNotAvailable': '_qml_register_type_not_available',
      'qmlTypeId': '_qml_type_id',
      'qmlProtectModule': '_qml_protect_module',
      'qmlRegisterModule': '_qml_register_module',
      'qmlRegisterModuleImport': '_qml_register_module_import',
      'qmlUnregisterModuleImport': '_qml_unregister_module_import',
      'qmlClearTypeRegistrations': '_qml_clear_type_registrations',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {
      'QQmlModuleImportSpecialVersions':
          '_q_qml_module_import_special_versions',
  }
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {
      'QQmlModuleImportModuleAny': 'QQmlModuleImportSpecialVersions',
      'QQmlModuleImportLatest': 'QQmlModuleImportSpecialVersions',
      'QQmlModuleImportAuto': 'QQmlModuleImportSpecialVersions',
  }
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = ()
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_q_qml_context',
       'QQmlContext.PropertyPair'):
          'QQmlContext.PropertyPair',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtQml import QQmlListProperty'. Python calls this for a
    name the package does not hold yet. A class is brought in with its file,
    which brings in the files that class needs and no others. A namespace is
    a package of its own. A member of an enumerating class is taken from that
    class: C++ has it as a name of the package itself. What this gives is
    kept here for the next time.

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
