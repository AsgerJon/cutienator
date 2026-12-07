"""
The 'cutienator.QtQml' package provides the cute classes of the part of
Qt named QtQml, under the name PySide6 has for it.

  from cutienator.QtQml import AliasToRequiredInfo, DeferredQPropertyBinding

A class is brought in the first time it is asked for, with the files it
needs and no others. So bringing in the package costs nothing, and a
program pays for the classes it uses.

'QQmlListProperty' is written by hand on 2026-12-07, its file whole and
its name here, in '__all__', the imports for the type checker and
'__class_files__': Qt's QQmlListProperty is a pattern for classes, which
PackageGenerator does not name.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'QQmlListProperty',
    'AliasToRequiredInfo',
    'DeferredQPropertyBinding',
    'ParserStatus',
    'QInheritedListNode',
    'QIntrusiveListNode',
    'QJSListForInIterator',
    'QJSListForOfIterator',
    'QJSListIndexClamp',
    'QJSNumberCoercion',
    'QJSPrimitiveNull',
    'QJSPrimitiveUndefined',
    'QQmlComponentAndAliasResolverBase',
    'QQmlEnumData',
    'QQmlFinalizerHook',
    'QQmlImportRef',
    'QQmlIncubationController',
    'QQmlModuleRegistration',
    'QQmlObjectCreatorSharedState',
    'QQmlParserStatus',
    'QQmlProfilerDefinitions',
    'QQmlPropertyCacheMethodArguments',
    'QQmlPropertyIndex',
    'QQmlRefCount',
    'QQmlTriviallyDestructibleDebuggingEnabler',
    'QQmlTypeLoaderConfiguredData',
    'QQmlTypeLoaderNetworkAccessManagerData',
    'QQmlTypeLoaderSharedData',
    'QQmlTypeLoaderThreadData',
    'QQmlTypesExtensionInterface',
    'QQmlVME',
    'QRecursionNode',
    'QmltcTypeData',
    'RequiredProperties',
    'RequiredPropertyInfo',
    'SelfDeletable',
    'QHashedCStringRef',
    'QQmlInstantiationInterrupt',
    'QQmlProfilerData',
    'QQmlListMetaTypeInterface',
    'QQmlMetaTypeInterface',
    'QQmlThread',
    'QHashedString',
    'QHashedStringRef',
    'QQmlDebuggingEnabler',
    'QQmlDirParser',
    'QQmlEnumValue',
    'QQmlPropertyResolver',
    'QQmlSignalNames',
    'QQmlSourceLocation',
    'QQmlTranslation',
    'QQmlAbstractUrlInterceptor',
    'QQmlBindingInstantiationContext',
    'DayOfWeekList',
    'QAbstractAnimationJob',
    'QAnimationJobChangeListener',
    'QBoolStdVectorForeign',
    'QDoubleStdVectorForeign',
    'QFloatStdVectorForeign',
    'QIntStdVectorForeign',
    'QJSPrimitiveValue',
    'QQmlAbstractProfilerAdapterFactory',
    'QQmlAnyStringViewForeign',
    'QQmlApplicationPrivate',
    'QQmlBoolForeign',
    'QQmlCharForeign',
    'QQmlColorProvider',
    'QQmlComponentAttached',
    'QQmlComponentForeign',
    'QQmlDateForeign',
    'QQmlDebugConnectorFactory',
    'QQmlDebugServerConnectionFactory',
    'QQmlDebugServiceFactory',
    'QQmlDoubleForeign',
    'QQmlEasing',
    'QQmlError',
    'QQmlFileSelectorPrivate',
    'QQmlFloatForeign',
    'QQmlGuardImpl',
    'QQmlGuiProvider',
    'QQmlImageProviderBase',
    'QQmlIncubator',
    'QQmlInfo',
    'QQmlInt16TForeign',
    'QQmlInt32TForeign',
    'QQmlInt64TForeign',
    'QQmlInt8TForeign',
    'QQmlIntForeign',
    'QQmlLocaleValueType',
    'QQmlLoggingCategoryBase',
    'QQmlLongForeign',
    'QQmlMarginsFValueType',
    'QQmlMarginsValueType',
    'QQmlMetaObjectPointer',
    'QQmlNetworkAccessManagerFactory',
    'QQmlNullForeign',
    'QQmlPlatform',
    'QQmlPointFValueType',
    'QQmlPointValueType',
    'QQmlPropertyCacheCreatorBase',
    'QQmlPropertyData',
    'QQmlPropertyMap',
    'QQmlQByteArrayForeign',
    'QQmlQByteArrayListForeign',
    'QQmlQCharForeign',
    'QQmlQDateForeign',
    'QQmlQJSValueForeign',
    'QQmlQJsonArrayForeign',
    'QQmlQJsonObjectForeign',
    'QQmlQJsonValueForeign',
    'QQmlQListQObjectForeign',
    'QQmlQObjectListForeign',
    'QQmlQRealForeign',
    'QQmlQStringListForeign',
    'QQmlQTimeForeign',
    'QQmlQVariantHashForeign',
    'QQmlQVariantListForeign',
    'QQmlQVariantMapForeign',
    'QQmlQint16Foreign',
    'QQmlQint32Foreign',
    'QQmlQint64Foreign',
    'QQmlQint8Foreign',
    'QQmlQlonglongForeign',
    'QQmlQtObjectForeign',
    'QQmlQuint16Foreign',
    'QQmlQuint32Foreign',
    'QQmlQuint64Foreign',
    'QQmlQuint8Foreign',
    'QQmlQulonglongForeign',
    'QQmlRectFValueType',
    'QQmlRectValueType',
    'QQmlRegexpForeign',
    'QQmlScriptStringForeign',
    'QQmlShortForeign',
    'QQmlSizeFValueType',
    'QQmlSizeValueType',
    'QQmlStringForeign',
    'QQmlTypeNotAvailable',
    'QQmlUcharForeign',
    'QQmlUint16TForeign',
    'QQmlUint32TForeign',
    'QQmlUint64TForeign',
    'QQmlUint8TForeign',
    'QQmlUintForeign',
    'QQmlUlongForeign',
    'QQmlUrlForeign',
    'QQmlUshortForeign',
    'QQmlV4ExecutionEnginePtrForeign',
    'QQmlV4FunctionPtrForeign',
    'QQmlVMEResolvedList',
    'QQmlVarForeign',
    'QQmlVoidForeign',
    'QQmltcObjectCreationHelper',
    'QRealListForeign',
    'QRealStdVectorForeign',
    'QStringHashBase',
    'QStringHashNode',
    'QStringStdVectorForeign',
    'QUrlStdVectorForeign',
    'RequiredPropertiesAndTarget',
    'QAnimationGroupJob',
    'QPauseAnimationJob',
    'QQmlAnimationTimer',
    'QQmlApplication',
    'QQmlCppBinding',
    'QQmlEasingValueType',
    'QQmlFileSelectorInterceptor',
    'QQmlIRLoader',
    'QQmlMetaObject',
    'QQmlProxyMetaObject',
    'QQmlTranslationPropertyBindingFunctorBase',
    'QQmlTypeLoaderQmldirContent',
    'QQmlValueType',
    'QStringHashData',
    'RequiredPropertyKey',
    'QContinuingAnimationGroupJob',
    'QParallelAnimationGroupJob',
    'QQmlObjectOrGadget',
    'QQmlPropertyBindingBase',
    'QQmlTranslationPropertyBinding',
    'QQmlTranslationPropertyBindingFunctor',
    'QQmlTranslationPropertyTranslationDataFunctor',
    'QSequentialAnimationGroupJob',
    'QQmlOpenMetaObjectType',
    'QQmlOpenMetaObject',
    'QQmlTypeLoader',
    'QQmlType',
    'QQmlContext',
    'QQmlContextData',
    'QQmlDataBlob',
    'QQmlImportNamespace',
    'QQmlProperty',
    'QJSValue',
    'QJSEngine',
    'QQmlEngine',
    'QQmlAbstractBinding',
    'QQmlComponent',
    'QQmlData',
    'QQmlImportInstance',
    'QQmlImports',
    'QQmlIncubatorPrivate',
    'QQmlTypeNameCache',
    'QQmlTypePrivate',
    'QQmlMetaType',
    'QJSEnginePrivate',
    'QQmlEnginePrivate',
    'QJSManagedValue',
    'QQmlContextPrivate',
    'QQmlEngineExtensionInterface',
    'QQmlExtensionInterface',
    'QQmlJavaScriptExpression',
    'QQmlBoundSignalExpression',
    'QQmlPropertyPrivate',
    'QQmlObjectCreator',
    'QQmlNotifier',
    'QQmlNotifierEndpoint',
    'QQmlProfiler',
    'QQmlComponentPrivate',
    'QQmlNotifyingBlob',
    'QQmlScriptBlob',
    'QQmlQmldirData',
    'QQmlTypeData',
    'LoadHelper',
    'ObjectInCreationGCAnchorList',
    'QJSManagedValuePrivate',
    'QJSValueIterator',
    'QJSValueIteratorPrivate',
    'QJSValuePrivate',
    'QPropertyChangeTrigger',
    'QQmlApplicationEngine',
    'QQmlApplicationEnginePrivate',
    'QQmlBoundSignal',
    'QQmlCustomParser',
    'QQmlDateExtension',
    'QQmlDebugService',
    'QQmlDebugStatesDelegate',
    'QQmlDelayedCallQueue',
    'QQmlDelayedError',
    'QQmlEngineExtensionPlugin',
    'QQmlExtensionPlugin',
    'QQmlFile',
    'QQmlFileSelector',
    'QQmlGadgetPtrWrapper',
    'QQmlGuardedContextData',
    'QQmlJavaScriptExpressionGuard',
    'QQmlListReference',
    'QQmlLocale',
    'QQmlNotifyList',
    'QQmlNumberExtension',
    'QQmlObjectCreationProfiler',
    'QQmlObjectCreatorRecursionWatcher',
    'QQmlPluginImporter',
    'QQmlProfilerHelper',
    'QQmlPropertyBindingJS',
    'QQmlPropertyObserver',
    'QQmlPropertyToBindablePropertyBinding',
    'QQmlPropertyToPropertyBinding',
    'QQmlPropertyToUnbindablePropertyBinding',
    'QQmlPropertyValidator',
    'QQmlPropertyValueInterceptor',
    'QQmlPropertyValueSource',
    'QQmlScriptData',
    'QQmlScriptString',
    'QQmlTypeCompiler',
    'QQmlTypeLoaderLockedData',
    'QQmlTypeLoaderNetworkReplyProxy',
    'QQmlTypeLoaderThread',
    'QQmlTypeModule',
    'QQmlV4Function',
    'QQmlVMEGuard',
    'QQmlValueTypeProvider',
    'QQmlValueTypeProxyBinding',
    'QQmlVmeProfiler',
    'QV4Include',
    'QtObject',
    'TranslationBindingInformation',
    'QDebugMessageService',
    'QQmlAbstractProfilerAdapter',
    'QQmlProfilerService',
    'QQmlAnyBinding',
    'QQmlBindableToBindablePropertyBinding',
    'QQmlBindableToUnbindablePropertyBinding',
    'QQmlBindingProfiler',
    'QQmlCompilePass',
    'QQmlCompilingProfiler',
    'QQmlCppOnAssignmentHelper',
    'QQmlDebugConnector',
    'QQmlDebugTranslationService',
    'QQmlEngineControlService',
    'QQmlEngineDebugService',
    'QQmlExpression',
    'QQmlExpressionPrivate',
    'QQmlExtensionPluginPrivate',
    'QQmlHandlingSignalProfiler',
    'QQmlInterceptorMetaObject',
    'QQmlListReferencePrivate',
    'QQmlMetaTypeData',
    'QQmlNativeDebugService',
    'QQmlNetworkAccessManagerFactoryPtr',
    'QQmlObjectCompletionProfiler',
    'QQmlPropertyBindingJSForBoundFunction',
    'QQmlScriptStringPrivate',
    'QQmlTypeModuleVersion',
    'QQmlUnbindableToBindablePropertyBinding',
    'QQmlUnbindableToUnbindablePropertyBinding',
    'QQuickEventReplayService',
    'QV4DebugService',
    'TriggerList',
    'QQmlAliasAnnotator',
    'QQmlBinding',
    'QQmlCustomParserScriptIndexer',
    'QQmlDebugServer',
    'QQmlDeferredAndCustomParserBindingScanner',
    'QQmlEnumTypeResolver',
    'QQmlInspectorService',
    'QQmlPropertyBinding',
    'QQmlScriptStringScanner',
    'QQmlVMEMetaObject',
    'SignalHandlerResolver',
    'QQmlDebugServerConnection',
    'QQmlPropertyCache',
    'QQmlVMEVariantQObjectPtr',
    'QQmlPropertyCacheVector',
    'QQmlPropertyCapture',
    'QQmlPendingGroupPropertyBindings',
    'QQmlProperties',
    'QJSValueList',
    'QQmlModuleImportSpecialVersions',
    'OverrideSemantics',
    'QQml',
    'QQmlDebugTranslation',
    'QQmlImport',
    'QQmlJS',
    'QQmlPrivate',
    'QSOperator',
    'QV4',
    'QmlIR',
    'icutils',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_qml_list_property import QQmlListProperty
  from ._alias_to_required_info import AliasToRequiredInfo
  from ._deferred_q_property_binding import DeferredQPropertyBinding
  from ._parser_status import ParserStatus
  from ._q_inherited_list_node import QInheritedListNode
  from ._q_intrusive_list_node import QIntrusiveListNode
  from ._q_j_s_list_for_in_iterator import QJSListForInIterator
  from ._q_j_s_list_for_of_iterator import QJSListForOfIterator
  from ._q_j_s_list_index_clamp import QJSListIndexClamp
  from ._q_j_s_number_coercion import QJSNumberCoercion
  from ._q_j_s_primitive_null import QJSPrimitiveNull
  from ._q_j_s_primitive_undefined import QJSPrimitiveUndefined
  from ._q_qml_component_and_alias_resolver_base import QQmlComponentAndAliasResolverBase
  from ._q_qml_enum_data import QQmlEnumData
  from ._q_qml_finalizer_hook import QQmlFinalizerHook
  from ._q_qml_import_ref import QQmlImportRef
  from ._q_qml_incubation_controller import QQmlIncubationController
  from ._q_qml_module_registration import QQmlModuleRegistration
  from ._q_qml_object_creator_shared_state import QQmlObjectCreatorSharedState
  from ._q_qml_parser_status import QQmlParserStatus
  from ._q_qml_profiler_definitions import QQmlProfilerDefinitions
  from ._q_qml_property_cache_method_arguments import QQmlPropertyCacheMethodArguments
  from ._q_qml_property_index import QQmlPropertyIndex
  from ._q_qml_ref_count import QQmlRefCount
  from ._q_qml_trivially_destructible_debugging_enabler import QQmlTriviallyDestructibleDebuggingEnabler
  from ._q_qml_type_loader_configured_data import QQmlTypeLoaderConfiguredData
  from ._q_qml_type_loader_network_access_manager_data import QQmlTypeLoaderNetworkAccessManagerData
  from ._q_qml_type_loader_shared_data import QQmlTypeLoaderSharedData
  from ._q_qml_type_loader_thread_data import QQmlTypeLoaderThreadData
  from ._q_qml_types_extension_interface import QQmlTypesExtensionInterface
  from ._q_qml_v_m_e import QQmlVME
  from ._q_recursion_node import QRecursionNode
  from ._qmltc_type_data import QmltcTypeData
  from ._required_properties import RequiredProperties
  from ._required_property_info import RequiredPropertyInfo
  from ._self_deletable import SelfDeletable
  from ._q_hashed_c_string_ref import QHashedCStringRef
  from ._q_qml_instantiation_interrupt import QQmlInstantiationInterrupt
  from ._q_qml_profiler_data import QQmlProfilerData
  from ._q_qml_list_meta_type_interface import QQmlListMetaTypeInterface
  from ._q_qml_meta_type_interface import QQmlMetaTypeInterface
  from ._q_qml_thread import QQmlThread
  from ._q_hashed_string import QHashedString
  from ._q_hashed_string_ref import QHashedStringRef
  from ._q_qml_debugging_enabler import QQmlDebuggingEnabler
  from ._q_qml_dir_parser import QQmlDirParser
  from ._q_qml_enum_value import QQmlEnumValue
  from ._q_qml_property_resolver import QQmlPropertyResolver
  from ._q_qml_signal_names import QQmlSignalNames
  from ._q_qml_source_location import QQmlSourceLocation
  from ._q_qml_translation import QQmlTranslation
  from ._q_qml_abstract_url_interceptor import QQmlAbstractUrlInterceptor
  from ._q_qml_binding_instantiation_context import QQmlBindingInstantiationContext
  from ._day_of_week_list import DayOfWeekList
  from ._q_abstract_animation_job import QAbstractAnimationJob
  from ._q_animation_job_change_listener import QAnimationJobChangeListener
  from ._q_bool_std_vector_foreign import QBoolStdVectorForeign
  from ._q_double_std_vector_foreign import QDoubleStdVectorForeign
  from ._q_float_std_vector_foreign import QFloatStdVectorForeign
  from ._q_int_std_vector_foreign import QIntStdVectorForeign
  from ._q_j_s_primitive_value import QJSPrimitiveValue
  from ._q_qml_abstract_profiler_adapter_factory import QQmlAbstractProfilerAdapterFactory
  from ._q_qml_any_string_view_foreign import QQmlAnyStringViewForeign
  from ._q_qml_application_private import QQmlApplicationPrivate
  from ._q_qml_bool_foreign import QQmlBoolForeign
  from ._q_qml_char_foreign import QQmlCharForeign
  from ._q_qml_color_provider import QQmlColorProvider
  from ._q_qml_component_attached import QQmlComponentAttached
  from ._q_qml_component_foreign import QQmlComponentForeign
  from ._q_qml_date_foreign import QQmlDateForeign
  from ._q_qml_debug_connector_factory import QQmlDebugConnectorFactory
  from ._q_qml_debug_server_connection_factory import QQmlDebugServerConnectionFactory
  from ._q_qml_debug_service_factory import QQmlDebugServiceFactory
  from ._q_qml_double_foreign import QQmlDoubleForeign
  from ._q_qml_easing import QQmlEasing
  from ._q_qml_error import QQmlError
  from ._q_qml_file_selector_private import QQmlFileSelectorPrivate
  from ._q_qml_float_foreign import QQmlFloatForeign
  from ._q_qml_guard_impl import QQmlGuardImpl
  from ._q_qml_gui_provider import QQmlGuiProvider
  from ._q_qml_image_provider_base import QQmlImageProviderBase
  from ._q_qml_incubator import QQmlIncubator
  from ._q_qml_info import QQmlInfo
  from ._q_qml_int16_t_foreign import QQmlInt16TForeign
  from ._q_qml_int32_t_foreign import QQmlInt32TForeign
  from ._q_qml_int64_t_foreign import QQmlInt64TForeign
  from ._q_qml_int8_t_foreign import QQmlInt8TForeign
  from ._q_qml_int_foreign import QQmlIntForeign
  from ._q_qml_locale_value_type import QQmlLocaleValueType
  from ._q_qml_logging_category_base import QQmlLoggingCategoryBase
  from ._q_qml_long_foreign import QQmlLongForeign
  from ._q_qml_margins_f_value_type import QQmlMarginsFValueType
  from ._q_qml_margins_value_type import QQmlMarginsValueType
  from ._q_qml_meta_object_pointer import QQmlMetaObjectPointer
  from ._q_qml_network_access_manager_factory import QQmlNetworkAccessManagerFactory
  from ._q_qml_null_foreign import QQmlNullForeign
  from ._q_qml_platform import QQmlPlatform
  from ._q_qml_point_f_value_type import QQmlPointFValueType
  from ._q_qml_point_value_type import QQmlPointValueType
  from ._q_qml_property_cache_creator_base import QQmlPropertyCacheCreatorBase
  from ._q_qml_property_data import QQmlPropertyData
  from ._q_qml_property_map import QQmlPropertyMap
  from ._q_qml_q_byte_array_foreign import QQmlQByteArrayForeign
  from ._q_qml_q_byte_array_list_foreign import QQmlQByteArrayListForeign
  from ._q_qml_q_char_foreign import QQmlQCharForeign
  from ._q_qml_q_date_foreign import QQmlQDateForeign
  from ._q_qml_q_j_s_value_foreign import QQmlQJSValueForeign
  from ._q_qml_q_json_array_foreign import QQmlQJsonArrayForeign
  from ._q_qml_q_json_object_foreign import QQmlQJsonObjectForeign
  from ._q_qml_q_json_value_foreign import QQmlQJsonValueForeign
  from ._q_qml_q_list_q_object_foreign import QQmlQListQObjectForeign
  from ._q_qml_q_object_list_foreign import QQmlQObjectListForeign
  from ._q_qml_q_real_foreign import QQmlQRealForeign
  from ._q_qml_q_string_list_foreign import QQmlQStringListForeign
  from ._q_qml_q_time_foreign import QQmlQTimeForeign
  from ._q_qml_q_variant_hash_foreign import QQmlQVariantHashForeign
  from ._q_qml_q_variant_list_foreign import QQmlQVariantListForeign
  from ._q_qml_q_variant_map_foreign import QQmlQVariantMapForeign
  from ._q_qml_qint16_foreign import QQmlQint16Foreign
  from ._q_qml_qint32_foreign import QQmlQint32Foreign
  from ._q_qml_qint64_foreign import QQmlQint64Foreign
  from ._q_qml_qint8_foreign import QQmlQint8Foreign
  from ._q_qml_qlonglong_foreign import QQmlQlonglongForeign
  from ._q_qml_qt_object_foreign import QQmlQtObjectForeign
  from ._q_qml_quint16_foreign import QQmlQuint16Foreign
  from ._q_qml_quint32_foreign import QQmlQuint32Foreign
  from ._q_qml_quint64_foreign import QQmlQuint64Foreign
  from ._q_qml_quint8_foreign import QQmlQuint8Foreign
  from ._q_qml_qulonglong_foreign import QQmlQulonglongForeign
  from ._q_qml_rect_f_value_type import QQmlRectFValueType
  from ._q_qml_rect_value_type import QQmlRectValueType
  from ._q_qml_regexp_foreign import QQmlRegexpForeign
  from ._q_qml_script_string_foreign import QQmlScriptStringForeign
  from ._q_qml_short_foreign import QQmlShortForeign
  from ._q_qml_size_f_value_type import QQmlSizeFValueType
  from ._q_qml_size_value_type import QQmlSizeValueType
  from ._q_qml_string_foreign import QQmlStringForeign
  from ._q_qml_type_not_available import QQmlTypeNotAvailable
  from ._q_qml_uchar_foreign import QQmlUcharForeign
  from ._q_qml_uint16_t_foreign import QQmlUint16TForeign
  from ._q_qml_uint32_t_foreign import QQmlUint32TForeign
  from ._q_qml_uint64_t_foreign import QQmlUint64TForeign
  from ._q_qml_uint8_t_foreign import QQmlUint8TForeign
  from ._q_qml_uint_foreign import QQmlUintForeign
  from ._q_qml_ulong_foreign import QQmlUlongForeign
  from ._q_qml_url_foreign import QQmlUrlForeign
  from ._q_qml_ushort_foreign import QQmlUshortForeign
  from ._q_qml_v4_execution_engine_ptr_foreign import QQmlV4ExecutionEnginePtrForeign
  from ._q_qml_v4_function_ptr_foreign import QQmlV4FunctionPtrForeign
  from ._q_qml_v_m_e_resolved_list import QQmlVMEResolvedList
  from ._q_qml_var_foreign import QQmlVarForeign
  from ._q_qml_void_foreign import QQmlVoidForeign
  from ._q_qmltc_object_creation_helper import QQmltcObjectCreationHelper
  from ._q_real_list_foreign import QRealListForeign
  from ._q_real_std_vector_foreign import QRealStdVectorForeign
  from ._q_string_hash_base import QStringHashBase
  from ._q_string_hash_node import QStringHashNode
  from ._q_string_std_vector_foreign import QStringStdVectorForeign
  from ._q_url_std_vector_foreign import QUrlStdVectorForeign
  from ._required_properties_and_target import RequiredPropertiesAndTarget
  from ._q_animation_group_job import QAnimationGroupJob
  from ._q_pause_animation_job import QPauseAnimationJob
  from ._q_qml_animation_timer import QQmlAnimationTimer
  from ._q_qml_application import QQmlApplication
  from ._q_qml_cpp_binding import QQmlCppBinding
  from ._q_qml_easing_value_type import QQmlEasingValueType
  from ._q_qml_file_selector_interceptor import QQmlFileSelectorInterceptor
  from ._q_qml_i_r_loader import QQmlIRLoader
  from ._q_qml_meta_object import QQmlMetaObject
  from ._q_qml_proxy_meta_object import QQmlProxyMetaObject
  from ._q_qml_translation_property_binding_functor_base import QQmlTranslationPropertyBindingFunctorBase
  from ._q_qml_type_loader_qmldir_content import QQmlTypeLoaderQmldirContent
  from ._q_qml_value_type import QQmlValueType
  from ._q_string_hash_data import QStringHashData
  from ._required_property_key import RequiredPropertyKey
  from ._q_continuing_animation_group_job import QContinuingAnimationGroupJob
  from ._q_parallel_animation_group_job import QParallelAnimationGroupJob
  from ._q_qml_object_or_gadget import QQmlObjectOrGadget
  from ._q_qml_property_binding_base import QQmlPropertyBindingBase
  from ._q_qml_translation_property_binding import QQmlTranslationPropertyBinding
  from ._q_qml_translation_property_binding_functor import QQmlTranslationPropertyBindingFunctor
  from ._q_qml_translation_property_translation_data_functor import QQmlTranslationPropertyTranslationDataFunctor
  from ._q_sequential_animation_group_job import QSequentialAnimationGroupJob
  from ._q_qml_open_meta_object_type import QQmlOpenMetaObjectType
  from ._q_qml_open_meta_object import QQmlOpenMetaObject
  from ._q_qml_type_loader import QQmlTypeLoader
  from ._q_qml_type import QQmlType
  from ._q_qml_context import QQmlContext
  from ._q_qml_context_data import QQmlContextData
  from ._q_qml_data_blob import QQmlDataBlob
  from ._q_qml_import_namespace import QQmlImportNamespace
  from ._q_qml_property import QQmlProperty
  from ._q_j_s_value import QJSValue
  from ._q_j_s_engine import QJSEngine
  from ._q_qml_engine import QQmlEngine
  from ._q_qml_abstract_binding import QQmlAbstractBinding
  from ._q_qml_component import QQmlComponent
  from ._q_qml_data import QQmlData
  from ._q_qml_import_instance import QQmlImportInstance
  from ._q_qml_imports import QQmlImports
  from ._q_qml_incubator_private import QQmlIncubatorPrivate
  from ._q_qml_type_name_cache import QQmlTypeNameCache
  from ._q_qml_type_private import QQmlTypePrivate
  from ._q_qml_meta_type import QQmlMetaType
  from ._q_j_s_engine_private import QJSEnginePrivate
  from ._q_qml_engine_private import QQmlEnginePrivate
  from ._q_j_s_managed_value import QJSManagedValue
  from ._q_qml_context_private import QQmlContextPrivate
  from ._q_qml_engine_extension_interface import QQmlEngineExtensionInterface
  from ._q_qml_extension_interface import QQmlExtensionInterface
  from ._q_qml_java_script_expression import QQmlJavaScriptExpression
  from ._q_qml_bound_signal_expression import QQmlBoundSignalExpression
  from ._q_qml_property_private import QQmlPropertyPrivate
  from ._q_qml_object_creator import QQmlObjectCreator
  from ._q_qml_notifier import QQmlNotifier
  from ._q_qml_notifier_endpoint import QQmlNotifierEndpoint
  from ._q_qml_profiler import QQmlProfiler
  from ._q_qml_component_private import QQmlComponentPrivate
  from ._q_qml_notifying_blob import QQmlNotifyingBlob
  from ._q_qml_script_blob import QQmlScriptBlob
  from ._q_qml_qmldir_data import QQmlQmldirData
  from ._q_qml_type_data import QQmlTypeData
  from ._load_helper import LoadHelper
  from ._object_in_creation_g_c_anchor_list import ObjectInCreationGCAnchorList
  from ._q_j_s_managed_value_private import QJSManagedValuePrivate
  from ._q_j_s_value_iterator import QJSValueIterator
  from ._q_j_s_value_iterator_private import QJSValueIteratorPrivate
  from ._q_j_s_value_private import QJSValuePrivate
  from ._q_property_change_trigger import QPropertyChangeTrigger
  from ._q_qml_application_engine import QQmlApplicationEngine
  from ._q_qml_application_engine_private import QQmlApplicationEnginePrivate
  from ._q_qml_bound_signal import QQmlBoundSignal
  from ._q_qml_custom_parser import QQmlCustomParser
  from ._q_qml_date_extension import QQmlDateExtension
  from ._q_qml_debug_service import QQmlDebugService
  from ._q_qml_debug_states_delegate import QQmlDebugStatesDelegate
  from ._q_qml_delayed_call_queue import QQmlDelayedCallQueue
  from ._q_qml_delayed_error import QQmlDelayedError
  from ._q_qml_engine_extension_plugin import QQmlEngineExtensionPlugin
  from ._q_qml_extension_plugin import QQmlExtensionPlugin
  from ._q_qml_file import QQmlFile
  from ._q_qml_file_selector import QQmlFileSelector
  from ._q_qml_gadget_ptr_wrapper import QQmlGadgetPtrWrapper
  from ._q_qml_guarded_context_data import QQmlGuardedContextData
  from ._q_qml_java_script_expression_guard import QQmlJavaScriptExpressionGuard
  from ._q_qml_list_reference import QQmlListReference
  from ._q_qml_locale import QQmlLocale
  from ._q_qml_notify_list import QQmlNotifyList
  from ._q_qml_number_extension import QQmlNumberExtension
  from ._q_qml_object_creation_profiler import QQmlObjectCreationProfiler
  from ._q_qml_object_creator_recursion_watcher import QQmlObjectCreatorRecursionWatcher
  from ._q_qml_plugin_importer import QQmlPluginImporter
  from ._q_qml_profiler_helper import QQmlProfilerHelper
  from ._q_qml_property_binding_j_s import QQmlPropertyBindingJS
  from ._q_qml_property_observer import QQmlPropertyObserver
  from ._q_qml_property_to_bindable_property_binding import QQmlPropertyToBindablePropertyBinding
  from ._q_qml_property_to_property_binding import QQmlPropertyToPropertyBinding
  from ._q_qml_property_to_unbindable_property_binding import QQmlPropertyToUnbindablePropertyBinding
  from ._q_qml_property_validator import QQmlPropertyValidator
  from ._q_qml_property_value_interceptor import QQmlPropertyValueInterceptor
  from ._q_qml_property_value_source import QQmlPropertyValueSource
  from ._q_qml_script_data import QQmlScriptData
  from ._q_qml_script_string import QQmlScriptString
  from ._q_qml_type_compiler import QQmlTypeCompiler
  from ._q_qml_type_loader_locked_data import QQmlTypeLoaderLockedData
  from ._q_qml_type_loader_network_reply_proxy import QQmlTypeLoaderNetworkReplyProxy
  from ._q_qml_type_loader_thread import QQmlTypeLoaderThread
  from ._q_qml_type_module import QQmlTypeModule
  from ._q_qml_v4_function import QQmlV4Function
  from ._q_qml_v_m_e_guard import QQmlVMEGuard
  from ._q_qml_value_type_provider import QQmlValueTypeProvider
  from ._q_qml_value_type_proxy_binding import QQmlValueTypeProxyBinding
  from ._q_qml_vme_profiler import QQmlVmeProfiler
  from ._q_v4_include import QV4Include
  from ._qt_object import QtObject
  from ._translation_binding_information import TranslationBindingInformation
  from ._q_debug_message_service import QDebugMessageService
  from ._q_qml_abstract_profiler_adapter import QQmlAbstractProfilerAdapter
  from ._q_qml_profiler_service import QQmlProfilerService
  from ._q_qml_any_binding import QQmlAnyBinding
  from ._q_qml_bindable_to_bindable_property_binding import QQmlBindableToBindablePropertyBinding
  from ._q_qml_bindable_to_unbindable_property_binding import QQmlBindableToUnbindablePropertyBinding
  from ._q_qml_binding_profiler import QQmlBindingProfiler
  from ._q_qml_compile_pass import QQmlCompilePass
  from ._q_qml_compiling_profiler import QQmlCompilingProfiler
  from ._q_qml_cpp_on_assignment_helper import QQmlCppOnAssignmentHelper
  from ._q_qml_debug_connector import QQmlDebugConnector
  from ._q_qml_debug_translation_service import QQmlDebugTranslationService
  from ._q_qml_engine_control_service import QQmlEngineControlService
  from ._q_qml_engine_debug_service import QQmlEngineDebugService
  from ._q_qml_expression import QQmlExpression
  from ._q_qml_expression_private import QQmlExpressionPrivate
  from ._q_qml_extension_plugin_private import QQmlExtensionPluginPrivate
  from ._q_qml_handling_signal_profiler import QQmlHandlingSignalProfiler
  from ._q_qml_interceptor_meta_object import QQmlInterceptorMetaObject
  from ._q_qml_list_reference_private import QQmlListReferencePrivate
  from ._q_qml_meta_type_data import QQmlMetaTypeData
  from ._q_qml_native_debug_service import QQmlNativeDebugService
  from ._q_qml_network_access_manager_factory_ptr import QQmlNetworkAccessManagerFactoryPtr
  from ._q_qml_object_completion_profiler import QQmlObjectCompletionProfiler
  from ._q_qml_property_binding_j_s_for_bound_function import QQmlPropertyBindingJSForBoundFunction
  from ._q_qml_script_string_private import QQmlScriptStringPrivate
  from ._q_qml_type_module_version import QQmlTypeModuleVersion
  from ._q_qml_unbindable_to_bindable_property_binding import QQmlUnbindableToBindablePropertyBinding
  from ._q_qml_unbindable_to_unbindable_property_binding import QQmlUnbindableToUnbindablePropertyBinding
  from ._q_quick_event_replay_service import QQuickEventReplayService
  from ._q_v4_debug_service import QV4DebugService
  from ._trigger_list import TriggerList
  from ._q_qml_alias_annotator import QQmlAliasAnnotator
  from ._q_qml_binding import QQmlBinding
  from ._q_qml_custom_parser_script_indexer import QQmlCustomParserScriptIndexer
  from ._q_qml_debug_server import QQmlDebugServer
  from ._q_qml_deferred_and_custom_parser_binding_scanner import QQmlDeferredAndCustomParserBindingScanner
  from ._q_qml_enum_type_resolver import QQmlEnumTypeResolver
  from ._q_qml_inspector_service import QQmlInspectorService
  from ._q_qml_property_binding import QQmlPropertyBinding
  from ._q_qml_script_string_scanner import QQmlScriptStringScanner
  from ._q_qml_v_m_e_meta_object import QQmlVMEMetaObject
  from ._signal_handler_resolver import SignalHandlerResolver
  from ._q_qml_debug_server_connection import QQmlDebugServerConnection
  from ._q_qml_property_cache import QQmlPropertyCache
  from ._q_qml_v_m_e_variant_q_object_ptr import QQmlVMEVariantQObjectPtr
  from ._q_qml_property_cache_vector import QQmlPropertyCacheVector
  from ._q_qml_property_capture import QQmlPropertyCapture
  from ._q_qml_pending_group_property_bindings import QQmlPendingGroupPropertyBindings
  from ._q_qml_property import QQmlProperties
  from ._q_j_s_value import QJSValueList
  from ._top_enums import QQmlModuleImportSpecialVersions
  from . import OverrideSemantics
  from . import QQml
  from . import QQmlDebugTranslation
  from . import QQmlImport
  from . import QQmlJS
  from . import QQmlPrivate
  from . import QSOperator
  from . import QV4
  from . import QmlIR
  from . import icutils
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
  __class_files__ = {
      'QQmlListProperty': '_q_qml_list_property',
      'AliasToRequiredInfo': '_alias_to_required_info',
      'DeferredQPropertyBinding': '_deferred_q_property_binding',
      'ParserStatus': '_parser_status',
      'QInheritedListNode': '_q_inherited_list_node',
      'QIntrusiveListNode': '_q_intrusive_list_node',
      'QJSListForInIterator': '_q_j_s_list_for_in_iterator',
      'QJSListForOfIterator': '_q_j_s_list_for_of_iterator',
      'QJSListIndexClamp': '_q_j_s_list_index_clamp',
      'QJSNumberCoercion': '_q_j_s_number_coercion',
      'QJSPrimitiveNull': '_q_j_s_primitive_null',
      'QJSPrimitiveUndefined': '_q_j_s_primitive_undefined',
      'QQmlComponentAndAliasResolverBase': '_q_qml_component_and_alias_resolver_base',
      'QQmlEnumData': '_q_qml_enum_data',
      'QQmlFinalizerHook': '_q_qml_finalizer_hook',
      'QQmlImportRef': '_q_qml_import_ref',
      'QQmlIncubationController': '_q_qml_incubation_controller',
      'QQmlModuleRegistration': '_q_qml_module_registration',
      'QQmlObjectCreatorSharedState': '_q_qml_object_creator_shared_state',
      'QQmlParserStatus': '_q_qml_parser_status',
      'QQmlProfilerDefinitions': '_q_qml_profiler_definitions',
      'QQmlPropertyCacheMethodArguments': '_q_qml_property_cache_method_arguments',
      'QQmlPropertyIndex': '_q_qml_property_index',
      'QQmlRefCount': '_q_qml_ref_count',
      'QQmlTriviallyDestructibleDebuggingEnabler': '_q_qml_trivially_destructible_debugging_enabler',
      'QQmlTypeLoaderConfiguredData': '_q_qml_type_loader_configured_data',
      'QQmlTypeLoaderNetworkAccessManagerData': '_q_qml_type_loader_network_access_manager_data',
      'QQmlTypeLoaderSharedData': '_q_qml_type_loader_shared_data',
      'QQmlTypeLoaderThreadData': '_q_qml_type_loader_thread_data',
      'QQmlTypesExtensionInterface': '_q_qml_types_extension_interface',
      'QQmlVME': '_q_qml_v_m_e',
      'QRecursionNode': '_q_recursion_node',
      'QmltcTypeData': '_qmltc_type_data',
      'RequiredProperties': '_required_properties',
      'RequiredPropertyInfo': '_required_property_info',
      'SelfDeletable': '_self_deletable',
      'QHashedCStringRef': '_q_hashed_c_string_ref',
      'QQmlInstantiationInterrupt': '_q_qml_instantiation_interrupt',
      'QQmlProfilerData': '_q_qml_profiler_data',
      'QQmlListMetaTypeInterface': '_q_qml_list_meta_type_interface',
      'QQmlMetaTypeInterface': '_q_qml_meta_type_interface',
      'QQmlThread': '_q_qml_thread',
      'QHashedString': '_q_hashed_string',
      'QHashedStringRef': '_q_hashed_string_ref',
      'QQmlDebuggingEnabler': '_q_qml_debugging_enabler',
      'QQmlDirParser': '_q_qml_dir_parser',
      'QQmlEnumValue': '_q_qml_enum_value',
      'QQmlPropertyResolver': '_q_qml_property_resolver',
      'QQmlSignalNames': '_q_qml_signal_names',
      'QQmlSourceLocation': '_q_qml_source_location',
      'QQmlTranslation': '_q_qml_translation',
      'QQmlAbstractUrlInterceptor': '_q_qml_abstract_url_interceptor',
      'QQmlBindingInstantiationContext': '_q_qml_binding_instantiation_context',
      'DayOfWeekList': '_day_of_week_list',
      'QAbstractAnimationJob': '_q_abstract_animation_job',
      'QAnimationJobChangeListener': '_q_animation_job_change_listener',
      'QBoolStdVectorForeign': '_q_bool_std_vector_foreign',
      'QDoubleStdVectorForeign': '_q_double_std_vector_foreign',
      'QFloatStdVectorForeign': '_q_float_std_vector_foreign',
      'QIntStdVectorForeign': '_q_int_std_vector_foreign',
      'QJSPrimitiveValue': '_q_j_s_primitive_value',
      'QQmlAbstractProfilerAdapterFactory': '_q_qml_abstract_profiler_adapter_factory',
      'QQmlAnyStringViewForeign': '_q_qml_any_string_view_foreign',
      'QQmlApplicationPrivate': '_q_qml_application_private',
      'QQmlBoolForeign': '_q_qml_bool_foreign',
      'QQmlCharForeign': '_q_qml_char_foreign',
      'QQmlColorProvider': '_q_qml_color_provider',
      'QQmlComponentAttached': '_q_qml_component_attached',
      'QQmlComponentForeign': '_q_qml_component_foreign',
      'QQmlDateForeign': '_q_qml_date_foreign',
      'QQmlDebugConnectorFactory': '_q_qml_debug_connector_factory',
      'QQmlDebugServerConnectionFactory': '_q_qml_debug_server_connection_factory',
      'QQmlDebugServiceFactory': '_q_qml_debug_service_factory',
      'QQmlDoubleForeign': '_q_qml_double_foreign',
      'QQmlEasing': '_q_qml_easing',
      'QQmlError': '_q_qml_error',
      'QQmlFileSelectorPrivate': '_q_qml_file_selector_private',
      'QQmlFloatForeign': '_q_qml_float_foreign',
      'QQmlGuardImpl': '_q_qml_guard_impl',
      'QQmlGuiProvider': '_q_qml_gui_provider',
      'QQmlImageProviderBase': '_q_qml_image_provider_base',
      'QQmlIncubator': '_q_qml_incubator',
      'QQmlInfo': '_q_qml_info',
      'QQmlInt16TForeign': '_q_qml_int16_t_foreign',
      'QQmlInt32TForeign': '_q_qml_int32_t_foreign',
      'QQmlInt64TForeign': '_q_qml_int64_t_foreign',
      'QQmlInt8TForeign': '_q_qml_int8_t_foreign',
      'QQmlIntForeign': '_q_qml_int_foreign',
      'QQmlLocaleValueType': '_q_qml_locale_value_type',
      'QQmlLoggingCategoryBase': '_q_qml_logging_category_base',
      'QQmlLongForeign': '_q_qml_long_foreign',
      'QQmlMarginsFValueType': '_q_qml_margins_f_value_type',
      'QQmlMarginsValueType': '_q_qml_margins_value_type',
      'QQmlMetaObjectPointer': '_q_qml_meta_object_pointer',
      'QQmlNetworkAccessManagerFactory': '_q_qml_network_access_manager_factory',
      'QQmlNullForeign': '_q_qml_null_foreign',
      'QQmlPlatform': '_q_qml_platform',
      'QQmlPointFValueType': '_q_qml_point_f_value_type',
      'QQmlPointValueType': '_q_qml_point_value_type',
      'QQmlPropertyCacheCreatorBase': '_q_qml_property_cache_creator_base',
      'QQmlPropertyData': '_q_qml_property_data',
      'QQmlPropertyMap': '_q_qml_property_map',
      'QQmlQByteArrayForeign': '_q_qml_q_byte_array_foreign',
      'QQmlQByteArrayListForeign': '_q_qml_q_byte_array_list_foreign',
      'QQmlQCharForeign': '_q_qml_q_char_foreign',
      'QQmlQDateForeign': '_q_qml_q_date_foreign',
      'QQmlQJSValueForeign': '_q_qml_q_j_s_value_foreign',
      'QQmlQJsonArrayForeign': '_q_qml_q_json_array_foreign',
      'QQmlQJsonObjectForeign': '_q_qml_q_json_object_foreign',
      'QQmlQJsonValueForeign': '_q_qml_q_json_value_foreign',
      'QQmlQListQObjectForeign': '_q_qml_q_list_q_object_foreign',
      'QQmlQObjectListForeign': '_q_qml_q_object_list_foreign',
      'QQmlQRealForeign': '_q_qml_q_real_foreign',
      'QQmlQStringListForeign': '_q_qml_q_string_list_foreign',
      'QQmlQTimeForeign': '_q_qml_q_time_foreign',
      'QQmlQVariantHashForeign': '_q_qml_q_variant_hash_foreign',
      'QQmlQVariantListForeign': '_q_qml_q_variant_list_foreign',
      'QQmlQVariantMapForeign': '_q_qml_q_variant_map_foreign',
      'QQmlQint16Foreign': '_q_qml_qint16_foreign',
      'QQmlQint32Foreign': '_q_qml_qint32_foreign',
      'QQmlQint64Foreign': '_q_qml_qint64_foreign',
      'QQmlQint8Foreign': '_q_qml_qint8_foreign',
      'QQmlQlonglongForeign': '_q_qml_qlonglong_foreign',
      'QQmlQtObjectForeign': '_q_qml_qt_object_foreign',
      'QQmlQuint16Foreign': '_q_qml_quint16_foreign',
      'QQmlQuint32Foreign': '_q_qml_quint32_foreign',
      'QQmlQuint64Foreign': '_q_qml_quint64_foreign',
      'QQmlQuint8Foreign': '_q_qml_quint8_foreign',
      'QQmlQulonglongForeign': '_q_qml_qulonglong_foreign',
      'QQmlRectFValueType': '_q_qml_rect_f_value_type',
      'QQmlRectValueType': '_q_qml_rect_value_type',
      'QQmlRegexpForeign': '_q_qml_regexp_foreign',
      'QQmlScriptStringForeign': '_q_qml_script_string_foreign',
      'QQmlShortForeign': '_q_qml_short_foreign',
      'QQmlSizeFValueType': '_q_qml_size_f_value_type',
      'QQmlSizeValueType': '_q_qml_size_value_type',
      'QQmlStringForeign': '_q_qml_string_foreign',
      'QQmlTypeNotAvailable': '_q_qml_type_not_available',
      'QQmlUcharForeign': '_q_qml_uchar_foreign',
      'QQmlUint16TForeign': '_q_qml_uint16_t_foreign',
      'QQmlUint32TForeign': '_q_qml_uint32_t_foreign',
      'QQmlUint64TForeign': '_q_qml_uint64_t_foreign',
      'QQmlUint8TForeign': '_q_qml_uint8_t_foreign',
      'QQmlUintForeign': '_q_qml_uint_foreign',
      'QQmlUlongForeign': '_q_qml_ulong_foreign',
      'QQmlUrlForeign': '_q_qml_url_foreign',
      'QQmlUshortForeign': '_q_qml_ushort_foreign',
      'QQmlV4ExecutionEnginePtrForeign': '_q_qml_v4_execution_engine_ptr_foreign',
      'QQmlV4FunctionPtrForeign': '_q_qml_v4_function_ptr_foreign',
      'QQmlVMEResolvedList': '_q_qml_v_m_e_resolved_list',
      'QQmlVarForeign': '_q_qml_var_foreign',
      'QQmlVoidForeign': '_q_qml_void_foreign',
      'QQmltcObjectCreationHelper': '_q_qmltc_object_creation_helper',
      'QRealListForeign': '_q_real_list_foreign',
      'QRealStdVectorForeign': '_q_real_std_vector_foreign',
      'QStringHashBase': '_q_string_hash_base',
      'QStringHashNode': '_q_string_hash_node',
      'QStringStdVectorForeign': '_q_string_std_vector_foreign',
      'QUrlStdVectorForeign': '_q_url_std_vector_foreign',
      'RequiredPropertiesAndTarget': '_required_properties_and_target',
      'QAnimationGroupJob': '_q_animation_group_job',
      'QPauseAnimationJob': '_q_pause_animation_job',
      'QQmlAnimationTimer': '_q_qml_animation_timer',
      'QQmlApplication': '_q_qml_application',
      'QQmlCppBinding': '_q_qml_cpp_binding',
      'QQmlEasingValueType': '_q_qml_easing_value_type',
      'QQmlFileSelectorInterceptor': '_q_qml_file_selector_interceptor',
      'QQmlIRLoader': '_q_qml_i_r_loader',
      'QQmlMetaObject': '_q_qml_meta_object',
      'QQmlProxyMetaObject': '_q_qml_proxy_meta_object',
      'QQmlTranslationPropertyBindingFunctorBase': '_q_qml_translation_property_binding_functor_base',
      'QQmlTypeLoaderQmldirContent': '_q_qml_type_loader_qmldir_content',
      'QQmlValueType': '_q_qml_value_type',
      'QStringHashData': '_q_string_hash_data',
      'RequiredPropertyKey': '_required_property_key',
      'QContinuingAnimationGroupJob': '_q_continuing_animation_group_job',
      'QParallelAnimationGroupJob': '_q_parallel_animation_group_job',
      'QQmlObjectOrGadget': '_q_qml_object_or_gadget',
      'QQmlPropertyBindingBase': '_q_qml_property_binding_base',
      'QQmlTranslationPropertyBinding': '_q_qml_translation_property_binding',
      'QQmlTranslationPropertyBindingFunctor': '_q_qml_translation_property_binding_functor',
      'QQmlTranslationPropertyTranslationDataFunctor': '_q_qml_translation_property_translation_data_functor',
      'QSequentialAnimationGroupJob': '_q_sequential_animation_group_job',
      'QQmlOpenMetaObjectType': '_q_qml_open_meta_object_type',
      'QQmlOpenMetaObject': '_q_qml_open_meta_object',
      'QQmlTypeLoader': '_q_qml_type_loader',
      'QQmlType': '_q_qml_type',
      'QQmlContext': '_q_qml_context',
      'QQmlContextData': '_q_qml_context_data',
      'QQmlDataBlob': '_q_qml_data_blob',
      'QQmlImportNamespace': '_q_qml_import_namespace',
      'QQmlProperty': '_q_qml_property',
      'QJSValue': '_q_j_s_value',
      'QJSEngine': '_q_j_s_engine',
      'QQmlEngine': '_q_qml_engine',
      'QQmlAbstractBinding': '_q_qml_abstract_binding',
      'QQmlComponent': '_q_qml_component',
      'QQmlData': '_q_qml_data',
      'QQmlImportInstance': '_q_qml_import_instance',
      'QQmlImports': '_q_qml_imports',
      'QQmlIncubatorPrivate': '_q_qml_incubator_private',
      'QQmlTypeNameCache': '_q_qml_type_name_cache',
      'QQmlTypePrivate': '_q_qml_type_private',
      'QQmlMetaType': '_q_qml_meta_type',
      'QJSEnginePrivate': '_q_j_s_engine_private',
      'QQmlEnginePrivate': '_q_qml_engine_private',
      'QJSManagedValue': '_q_j_s_managed_value',
      'QQmlContextPrivate': '_q_qml_context_private',
      'QQmlEngineExtensionInterface': '_q_qml_engine_extension_interface',
      'QQmlExtensionInterface': '_q_qml_extension_interface',
      'QQmlJavaScriptExpression': '_q_qml_java_script_expression',
      'QQmlBoundSignalExpression': '_q_qml_bound_signal_expression',
      'QQmlPropertyPrivate': '_q_qml_property_private',
      'QQmlObjectCreator': '_q_qml_object_creator',
      'QQmlNotifier': '_q_qml_notifier',
      'QQmlNotifierEndpoint': '_q_qml_notifier_endpoint',
      'QQmlProfiler': '_q_qml_profiler',
      'QQmlComponentPrivate': '_q_qml_component_private',
      'QQmlNotifyingBlob': '_q_qml_notifying_blob',
      'QQmlScriptBlob': '_q_qml_script_blob',
      'QQmlQmldirData': '_q_qml_qmldir_data',
      'QQmlTypeData': '_q_qml_type_data',
      'LoadHelper': '_load_helper',
      'ObjectInCreationGCAnchorList': '_object_in_creation_g_c_anchor_list',
      'QJSManagedValuePrivate': '_q_j_s_managed_value_private',
      'QJSValueIterator': '_q_j_s_value_iterator',
      'QJSValueIteratorPrivate': '_q_j_s_value_iterator_private',
      'QJSValuePrivate': '_q_j_s_value_private',
      'QPropertyChangeTrigger': '_q_property_change_trigger',
      'QQmlApplicationEngine': '_q_qml_application_engine',
      'QQmlApplicationEnginePrivate': '_q_qml_application_engine_private',
      'QQmlBoundSignal': '_q_qml_bound_signal',
      'QQmlCustomParser': '_q_qml_custom_parser',
      'QQmlDateExtension': '_q_qml_date_extension',
      'QQmlDebugService': '_q_qml_debug_service',
      'QQmlDebugStatesDelegate': '_q_qml_debug_states_delegate',
      'QQmlDelayedCallQueue': '_q_qml_delayed_call_queue',
      'QQmlDelayedError': '_q_qml_delayed_error',
      'QQmlEngineExtensionPlugin': '_q_qml_engine_extension_plugin',
      'QQmlExtensionPlugin': '_q_qml_extension_plugin',
      'QQmlFile': '_q_qml_file',
      'QQmlFileSelector': '_q_qml_file_selector',
      'QQmlGadgetPtrWrapper': '_q_qml_gadget_ptr_wrapper',
      'QQmlGuardedContextData': '_q_qml_guarded_context_data',
      'QQmlJavaScriptExpressionGuard': '_q_qml_java_script_expression_guard',
      'QQmlListReference': '_q_qml_list_reference',
      'QQmlLocale': '_q_qml_locale',
      'QQmlNotifyList': '_q_qml_notify_list',
      'QQmlNumberExtension': '_q_qml_number_extension',
      'QQmlObjectCreationProfiler': '_q_qml_object_creation_profiler',
      'QQmlObjectCreatorRecursionWatcher': '_q_qml_object_creator_recursion_watcher',
      'QQmlPluginImporter': '_q_qml_plugin_importer',
      'QQmlProfilerHelper': '_q_qml_profiler_helper',
      'QQmlPropertyBindingJS': '_q_qml_property_binding_j_s',
      'QQmlPropertyObserver': '_q_qml_property_observer',
      'QQmlPropertyToBindablePropertyBinding': '_q_qml_property_to_bindable_property_binding',
      'QQmlPropertyToPropertyBinding': '_q_qml_property_to_property_binding',
      'QQmlPropertyToUnbindablePropertyBinding': '_q_qml_property_to_unbindable_property_binding',
      'QQmlPropertyValidator': '_q_qml_property_validator',
      'QQmlPropertyValueInterceptor': '_q_qml_property_value_interceptor',
      'QQmlPropertyValueSource': '_q_qml_property_value_source',
      'QQmlScriptData': '_q_qml_script_data',
      'QQmlScriptString': '_q_qml_script_string',
      'QQmlTypeCompiler': '_q_qml_type_compiler',
      'QQmlTypeLoaderLockedData': '_q_qml_type_loader_locked_data',
      'QQmlTypeLoaderNetworkReplyProxy': '_q_qml_type_loader_network_reply_proxy',
      'QQmlTypeLoaderThread': '_q_qml_type_loader_thread',
      'QQmlTypeModule': '_q_qml_type_module',
      'QQmlV4Function': '_q_qml_v4_function',
      'QQmlVMEGuard': '_q_qml_v_m_e_guard',
      'QQmlValueTypeProvider': '_q_qml_value_type_provider',
      'QQmlValueTypeProxyBinding': '_q_qml_value_type_proxy_binding',
      'QQmlVmeProfiler': '_q_qml_vme_profiler',
      'QV4Include': '_q_v4_include',
      'QtObject': '_qt_object',
      'TranslationBindingInformation': '_translation_binding_information',
      'QDebugMessageService': '_q_debug_message_service',
      'QQmlAbstractProfilerAdapter': '_q_qml_abstract_profiler_adapter',
      'QQmlProfilerService': '_q_qml_profiler_service',
      'QQmlAnyBinding': '_q_qml_any_binding',
      'QQmlBindableToBindablePropertyBinding': '_q_qml_bindable_to_bindable_property_binding',
      'QQmlBindableToUnbindablePropertyBinding': '_q_qml_bindable_to_unbindable_property_binding',
      'QQmlBindingProfiler': '_q_qml_binding_profiler',
      'QQmlCompilePass': '_q_qml_compile_pass',
      'QQmlCompilingProfiler': '_q_qml_compiling_profiler',
      'QQmlCppOnAssignmentHelper': '_q_qml_cpp_on_assignment_helper',
      'QQmlDebugConnector': '_q_qml_debug_connector',
      'QQmlDebugTranslationService': '_q_qml_debug_translation_service',
      'QQmlEngineControlService': '_q_qml_engine_control_service',
      'QQmlEngineDebugService': '_q_qml_engine_debug_service',
      'QQmlExpression': '_q_qml_expression',
      'QQmlExpressionPrivate': '_q_qml_expression_private',
      'QQmlExtensionPluginPrivate': '_q_qml_extension_plugin_private',
      'QQmlHandlingSignalProfiler': '_q_qml_handling_signal_profiler',
      'QQmlInterceptorMetaObject': '_q_qml_interceptor_meta_object',
      'QQmlListReferencePrivate': '_q_qml_list_reference_private',
      'QQmlMetaTypeData': '_q_qml_meta_type_data',
      'QQmlNativeDebugService': '_q_qml_native_debug_service',
      'QQmlNetworkAccessManagerFactoryPtr': '_q_qml_network_access_manager_factory_ptr',
      'QQmlObjectCompletionProfiler': '_q_qml_object_completion_profiler',
      'QQmlPropertyBindingJSForBoundFunction': '_q_qml_property_binding_j_s_for_bound_function',
      'QQmlScriptStringPrivate': '_q_qml_script_string_private',
      'QQmlTypeModuleVersion': '_q_qml_type_module_version',
      'QQmlUnbindableToBindablePropertyBinding': '_q_qml_unbindable_to_bindable_property_binding',
      'QQmlUnbindableToUnbindablePropertyBinding': '_q_qml_unbindable_to_unbindable_property_binding',
      'QQuickEventReplayService': '_q_quick_event_replay_service',
      'QV4DebugService': '_q_v4_debug_service',
      'TriggerList': '_trigger_list',
      'QQmlAliasAnnotator': '_q_qml_alias_annotator',
      'QQmlBinding': '_q_qml_binding',
      'QQmlCustomParserScriptIndexer': '_q_qml_custom_parser_script_indexer',
      'QQmlDebugServer': '_q_qml_debug_server',
      'QQmlDeferredAndCustomParserBindingScanner': '_q_qml_deferred_and_custom_parser_binding_scanner',
      'QQmlEnumTypeResolver': '_q_qml_enum_type_resolver',
      'QQmlInspectorService': '_q_qml_inspector_service',
      'QQmlPropertyBinding': '_q_qml_property_binding',
      'QQmlScriptStringScanner': '_q_qml_script_string_scanner',
      'QQmlVMEMetaObject': '_q_qml_v_m_e_meta_object',
      'SignalHandlerResolver': '_signal_handler_resolver',
      'QQmlDebugServerConnection': '_q_qml_debug_server_connection',
      'QQmlPropertyCache': '_q_qml_property_cache',
      'QQmlVMEVariantQObjectPtr': '_q_qml_v_m_e_variant_q_object_ptr',
      'QQmlPropertyCacheVector': '_q_qml_property_cache_vector',
      'QQmlPropertyCapture': '_q_qml_property_capture',
      'QQmlPendingGroupPropertyBindings': '_q_qml_pending_group_property_bindings',
      'QQmlProperties': '_q_qml_property',
      'QJSValueList': '_q_j_s_value',
      'QQmlModuleImportSpecialVersions': '_top_enums',
  }
  #  The namespaces of the part, each a package of its own.
  __space_packages__ = ('OverrideSemantics', 'QQml', 'QQmlDebugTranslation', 'QQmlImport', 'QQmlJS', 'QQmlPrivate', 'QSOperator', 'QV4', 'QmlIR', 'icutils',)
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_icutils__node', 'Node'): 'icutils.Node',
      ('_q_abstract_animation_job',
       'QAbstractAnimationJob.ChangeListener'):
          'QAbstractAnimationJob.ChangeListener',
      ('_q_j_s_primitive_value',
       'QJSPrimitiveValue.AddOperators'):
          'QJSPrimitiveValue.AddOperators',
      ('_q_j_s_primitive_value',
       'QJSPrimitiveValue.DivOperators'):
          'QJSPrimitiveValue.DivOperators',
      ('_q_j_s_primitive_value',
       'QJSPrimitiveValue.MulOperators'):
          'QJSPrimitiveValue.MulOperators',
      ('_q_j_s_primitive_value',
       'QJSPrimitiveValue.QJSPrimitiveValuePrivate'):
          'QJSPrimitiveValue.QJSPrimitiveValuePrivate',
      ('_q_j_s_primitive_value',
       'QJSPrimitiveValue.SubOperators'):
          'QJSPrimitiveValue.SubOperators',
      ('_q_qml_abstract_binding',
       'QQmlAbstractBinding.RefCount'):
          'QQmlAbstractBinding.RefCount',
      ('_q_qml_component_private',
       'QQmlComponentPrivate.AnnotatedQmlError'):
          'QQmlComponentPrivate.AnnotatedQmlError',
      ('_q_qml_component_private',
       'QQmlComponentPrivate.ConstructionState'):
          'QQmlComponentPrivate.ConstructionState',
      ('_q_qml_context',
       'QQmlContext.PropertyPair'):
          'QQmlContext.PropertyPair',
      ('_q_qml_context_data',
       'QQmlContextData.ContextGuard'):
          'QQmlContextData.ContextGuard',
      ('_q_qml_data', 'QQmlData.DeferredData'): 'QQmlData.DeferredData',
      ('_q_qml_data_blob',
       'QQmlDataBlob.SourceCodeData'):
          'QQmlDataBlob.SourceCodeData',
      ('_q_qml_data_blob',
       'QQmlDataBlob.ThreadData'):
          'QQmlDataBlob.ThreadData',
      ('_q_qml_debug_translation__code_marker',
       'CodeMarker'):
          'QQmlDebugTranslation.CodeMarker',
      ('_q_qml_debug_translation__qml_element',
       'QmlElement'):
          'QQmlDebugTranslation.QmlElement',
      ('_q_qml_debug_translation__qml_state',
       'QmlState'):
          'QQmlDebugTranslation.QmlState',
      ('_q_qml_debug_translation__translation_issue',
       'TranslationIssue'):
          'QQmlDebugTranslation.TranslationIssue',
      ('_q_qml_delayed_call_queue',
       'QQmlDelayedCallQueue.DelayedFunctionCall'):
          'QQmlDelayedCallQueue.DelayedFunctionCall',
      ('_q_qml_dir_parser',
       'QQmlDirParser.Component'):
          'QQmlDirParser.Component',
      ('_q_qml_dir_parser', 'QQmlDirParser.Import'): 'QQmlDirParser.Import',
      ('_q_qml_dir_parser', 'QQmlDirParser.Plugin'): 'QQmlDirParser.Plugin',
      ('_q_qml_dir_parser', 'QQmlDirParser.Script'): 'QQmlDirParser.Script',
      ('_q_qml_engine_private',
       'QQmlEnginePrivate.Incubator'):
          'QQmlEnginePrivate.Incubator',
      ('_q_qml_engine_private',
       'QQmlEnginePrivate.SingletonInstances'):
          'QQmlEnginePrivate.SingletonInstances',
      ('_q_qml_imports',
       'QQmlImports.CompositeSingletonReference'):
          'QQmlImports.CompositeSingletonReference',
      ('_q_qml_imports',
       'QQmlImports.ScriptReference'):
          'QQmlImports.ScriptReference',
      ('_q_qml_j_s__a_s_t__argument_list',
       'ArgumentList'):
          'QQmlJS.AST.ArgumentList',
      ('_q_qml_j_s__a_s_t__array_member_expression',
       'ArrayMemberExpression'):
          'QQmlJS.AST.ArrayMemberExpression',
      ('_q_qml_j_s__a_s_t__array_pattern',
       'ArrayPattern'):
          'QQmlJS.AST.ArrayPattern',
      ('_q_qml_j_s__a_s_t__base_visitor',
       'BaseVisitor'):
          'QQmlJS.AST.BaseVisitor',
      ('_q_qml_j_s__a_s_t__base_visitor',
       'BaseVisitor.RecursionDepthCheck'):
          'QQmlJS.AST.BaseVisitor.RecursionDepthCheck',
      ('_q_qml_j_s__a_s_t__binary_expression',
       'BinaryExpression'):
          'QQmlJS.AST.BinaryExpression',
      ('_q_qml_j_s__a_s_t__block', 'Block'): 'QQmlJS.AST.Block',
      ('_q_qml_j_s__a_s_t__bound_name', 'BoundName'): 'QQmlJS.AST.BoundName',
      ('_q_qml_j_s__a_s_t__bound_names',
       'BoundNames'):
          'QQmlJS.AST.BoundNames',
      ('_q_qml_j_s__a_s_t__break_statement',
       'BreakStatement'):
          'QQmlJS.AST.BreakStatement',
      ('_q_qml_j_s__a_s_t__call_expression',
       'CallExpression'):
          'QQmlJS.AST.CallExpression',
      ('_q_qml_j_s__a_s_t__case_block', 'CaseBlock'): 'QQmlJS.AST.CaseBlock',
      ('_q_qml_j_s__a_s_t__case_clause',
       'CaseClause'):
          'QQmlJS.AST.CaseClause',
      ('_q_qml_j_s__a_s_t__case_clauses',
       'CaseClauses'):
          'QQmlJS.AST.CaseClauses',
      ('_q_qml_j_s__a_s_t__catch', 'Catch'): 'QQmlJS.AST.Catch',
      ('_q_qml_j_s__a_s_t__class_declaration',
       'ClassDeclaration'):
          'QQmlJS.AST.ClassDeclaration',
      ('_q_qml_j_s__a_s_t__class_element_list',
       'ClassElementList'):
          'QQmlJS.AST.ClassElementList',
      ('_q_qml_j_s__a_s_t__class_expression',
       'ClassExpression'):
          'QQmlJS.AST.ClassExpression',
      ('_q_qml_j_s__a_s_t__comma_expression',
       'CommaExpression'):
          'QQmlJS.AST.CommaExpression',
      ('_q_qml_j_s__a_s_t__computed_property_name',
       'ComputedPropertyName'):
          'QQmlJS.AST.ComputedPropertyName',
      ('_q_qml_j_s__a_s_t__conditional_expression',
       'ConditionalExpression'):
          'QQmlJS.AST.ConditionalExpression',
      ('_q_qml_j_s__a_s_t__continue_statement',
       'ContinueStatement'):
          'QQmlJS.AST.ContinueStatement',
      ('_q_qml_j_s__a_s_t__debugger_statement',
       'DebuggerStatement'):
          'QQmlJS.AST.DebuggerStatement',
      ('_q_qml_j_s__a_s_t__default_clause',
       'DefaultClause'):
          'QQmlJS.AST.DefaultClause',
      ('_q_qml_j_s__a_s_t__delete_expression',
       'DeleteExpression'):
          'QQmlJS.AST.DeleteExpression',
      ('_q_qml_j_s__a_s_t__do_while_statement',
       'DoWhileStatement'):
          'QQmlJS.AST.DoWhileStatement',
      ('_q_qml_j_s__a_s_t__e_s_module', 'ESModule'): 'QQmlJS.AST.ESModule',
      ('_q_qml_j_s__a_s_t__elision', 'Elision'): 'QQmlJS.AST.Elision',
      ('_q_qml_j_s__a_s_t__empty_statement',
       'EmptyStatement'):
          'QQmlJS.AST.EmptyStatement',
      ('_q_qml_j_s__a_s_t__export_clause',
       'ExportClause'):
          'QQmlJS.AST.ExportClause',
      ('_q_qml_j_s__a_s_t__export_declaration',
       'ExportDeclaration'):
          'QQmlJS.AST.ExportDeclaration',
      ('_q_qml_j_s__a_s_t__export_specifier',
       'ExportSpecifier'):
          'QQmlJS.AST.ExportSpecifier',
      ('_q_qml_j_s__a_s_t__exports_list',
       'ExportsList'):
          'QQmlJS.AST.ExportsList',
      ('_q_qml_j_s__a_s_t__expression_node',
       'ExpressionNode'):
          'QQmlJS.AST.ExpressionNode',
      ('_q_qml_j_s__a_s_t__expression_statement',
       'ExpressionStatement'):
          'QQmlJS.AST.ExpressionStatement',
      ('_q_qml_j_s__a_s_t__false_literal',
       'FalseLiteral'):
          'QQmlJS.AST.FalseLiteral',
      ('_q_qml_j_s__a_s_t__field_member_expression',
       'FieldMemberExpression'):
          'QQmlJS.AST.FieldMemberExpression',
      ('_q_qml_j_s__a_s_t__finally', 'Finally'): 'QQmlJS.AST.Finally',
      ('_q_qml_j_s__a_s_t__for_each_statement',
       'ForEachStatement'):
          'QQmlJS.AST.ForEachStatement',
      ('_q_qml_j_s__a_s_t__for_statement',
       'ForStatement'):
          'QQmlJS.AST.ForStatement',
      ('_q_qml_j_s__a_s_t__formal_parameter_list',
       'FormalParameterList'):
          'QQmlJS.AST.FormalParameterList',
      ('_q_qml_j_s__a_s_t__from_clause',
       'FromClause'):
          'QQmlJS.AST.FromClause',
      ('_q_qml_j_s__a_s_t__function_declaration',
       'FunctionDeclaration'):
          'QQmlJS.AST.FunctionDeclaration',
      ('_q_qml_j_s__a_s_t__function_expression',
       'FunctionExpression'):
          'QQmlJS.AST.FunctionExpression',
      ('_q_qml_j_s__a_s_t__identifier_expression',
       'IdentifierExpression'):
          'QQmlJS.AST.IdentifierExpression',
      ('_q_qml_j_s__a_s_t__identifier_property_name',
       'IdentifierPropertyName'):
          'QQmlJS.AST.IdentifierPropertyName',
      ('_q_qml_j_s__a_s_t__if_statement',
       'IfStatement'):
          'QQmlJS.AST.IfStatement',
      ('_q_qml_j_s__a_s_t__import_clause',
       'ImportClause'):
          'QQmlJS.AST.ImportClause',
      ('_q_qml_j_s__a_s_t__import_declaration',
       'ImportDeclaration'):
          'QQmlJS.AST.ImportDeclaration',
      ('_q_qml_j_s__a_s_t__import_specifier',
       'ImportSpecifier'):
          'QQmlJS.AST.ImportSpecifier',
      ('_q_qml_j_s__a_s_t__imports_list',
       'ImportsList'):
          'QQmlJS.AST.ImportsList',
      ('_q_qml_j_s__a_s_t__initializer_expression',
       'InitializerExpression'):
          'QQmlJS.AST.InitializerExpression',
      ('_q_qml_j_s__a_s_t__j_s_visitor',
       'JSVisitor'):
          'QQmlJS.AST.JSVisitor',
      ('_q_qml_j_s__a_s_t__labelled_statement',
       'LabelledStatement'):
          'QQmlJS.AST.LabelledStatement',
      ('_q_qml_j_s__a_s_t__left_hand_side_expression',
       'LeftHandSideExpression'):
          'QQmlJS.AST.LeftHandSideExpression',
      ('_q_qml_j_s__a_s_t__name_space_import',
       'NameSpaceImport'):
          'QQmlJS.AST.NameSpaceImport',
      ('_q_qml_j_s__a_s_t__named_imports',
       'NamedImports'):
          'QQmlJS.AST.NamedImports',
      ('_q_qml_j_s__a_s_t__nested_expression',
       'NestedExpression'):
          'QQmlJS.AST.NestedExpression',
      ('_q_qml_j_s__a_s_t__new_expression',
       'NewExpression'):
          'QQmlJS.AST.NewExpression',
      ('_q_qml_j_s__a_s_t__new_member_expression',
       'NewMemberExpression'):
          'QQmlJS.AST.NewMemberExpression',
      ('_q_qml_j_s__a_s_t__node', 'Node'): 'QQmlJS.AST.Node',
      ('_q_qml_j_s__a_s_t__not_expression',
       'NotExpression'):
          'QQmlJS.AST.NotExpression',
      ('_q_qml_j_s__a_s_t__null_expression',
       'NullExpression'):
          'QQmlJS.AST.NullExpression',
      ('_q_qml_j_s__a_s_t__numeric_literal',
       'NumericLiteral'):
          'QQmlJS.AST.NumericLiteral',
      ('_q_qml_j_s__a_s_t__numeric_literal_property_name',
       'NumericLiteralPropertyName'):
          'QQmlJS.AST.NumericLiteralPropertyName',
      ('_q_qml_j_s__a_s_t__object_pattern',
       'ObjectPattern'):
          'QQmlJS.AST.ObjectPattern',
      ('_q_qml_j_s__a_s_t__pattern', 'Pattern'): 'QQmlJS.AST.Pattern',
      ('_q_qml_j_s__a_s_t__pattern_element',
       'PatternElement'):
          'QQmlJS.AST.PatternElement',
      ('_q_qml_j_s__a_s_t__pattern_element_list',
       'PatternElementList'):
          'QQmlJS.AST.PatternElementList',
      ('_q_qml_j_s__a_s_t__pattern_property',
       'PatternProperty'):
          'QQmlJS.AST.PatternProperty',
      ('_q_qml_j_s__a_s_t__pattern_property_list',
       'PatternPropertyList'):
          'QQmlJS.AST.PatternPropertyList',
      ('_q_qml_j_s__a_s_t__post_decrement_expression',
       'PostDecrementExpression'):
          'QQmlJS.AST.PostDecrementExpression',
      ('_q_qml_j_s__a_s_t__post_increment_expression',
       'PostIncrementExpression'):
          'QQmlJS.AST.PostIncrementExpression',
      ('_q_qml_j_s__a_s_t__pre_decrement_expression',
       'PreDecrementExpression'):
          'QQmlJS.AST.PreDecrementExpression',
      ('_q_qml_j_s__a_s_t__pre_increment_expression',
       'PreIncrementExpression'):
          'QQmlJS.AST.PreIncrementExpression',
      ('_q_qml_j_s__a_s_t__program', 'Program'): 'QQmlJS.AST.Program',
      ('_q_qml_j_s__a_s_t__property_name',
       'PropertyName'):
          'QQmlJS.AST.PropertyName',
      ('_q_qml_j_s__a_s_t__reg_exp_literal',
       'RegExpLiteral'):
          'QQmlJS.AST.RegExpLiteral',
      ('_q_qml_j_s__a_s_t__return_statement',
       'ReturnStatement'):
          'QQmlJS.AST.ReturnStatement',
      ('_q_qml_j_s__a_s_t__statement', 'Statement'): 'QQmlJS.AST.Statement',
      ('_q_qml_j_s__a_s_t__statement_list',
       'StatementList'):
          'QQmlJS.AST.StatementList',
      ('_q_qml_j_s__a_s_t__string_literal',
       'StringLiteral'):
          'QQmlJS.AST.StringLiteral',
      ('_q_qml_j_s__a_s_t__string_literal_property_name',
       'StringLiteralPropertyName'):
          'QQmlJS.AST.StringLiteralPropertyName',
      ('_q_qml_j_s__a_s_t__super_literal',
       'SuperLiteral'):
          'QQmlJS.AST.SuperLiteral',
      ('_q_qml_j_s__a_s_t__switch_statement',
       'SwitchStatement'):
          'QQmlJS.AST.SwitchStatement',
      ('_q_qml_j_s__a_s_t__tagged_template',
       'TaggedTemplate'):
          'QQmlJS.AST.TaggedTemplate',
      ('_q_qml_j_s__a_s_t__template_literal',
       'TemplateLiteral'):
          'QQmlJS.AST.TemplateLiteral',
      ('_q_qml_j_s__a_s_t__this_expression',
       'ThisExpression'):
          'QQmlJS.AST.ThisExpression',
      ('_q_qml_j_s__a_s_t__throw_statement',
       'ThrowStatement'):
          'QQmlJS.AST.ThrowStatement',
      ('_q_qml_j_s__a_s_t__tilde_expression',
       'TildeExpression'):
          'QQmlJS.AST.TildeExpression',
      ('_q_qml_j_s__a_s_t__true_literal',
       'TrueLiteral'):
          'QQmlJS.AST.TrueLiteral',
      ('_q_qml_j_s__a_s_t__try_statement',
       'TryStatement'):
          'QQmlJS.AST.TryStatement',
      ('_q_qml_j_s__a_s_t__type', 'Type'): 'QQmlJS.AST.Type',
      ('_q_qml_j_s__a_s_t__type_annotation',
       'TypeAnnotation'):
          'QQmlJS.AST.TypeAnnotation',
      ('_q_qml_j_s__a_s_t__type_expression',
       'TypeExpression'):
          'QQmlJS.AST.TypeExpression',
      ('_q_qml_j_s__a_s_t__type_of_expression',
       'TypeOfExpression'):
          'QQmlJS.AST.TypeOfExpression',
      ('_q_qml_j_s__a_s_t__ui_annotation',
       'UiAnnotation'):
          'QQmlJS.AST.UiAnnotation',
      ('_q_qml_j_s__a_s_t__ui_annotation_list',
       'UiAnnotationList'):
          'QQmlJS.AST.UiAnnotationList',
      ('_q_qml_j_s__a_s_t__ui_array_binding',
       'UiArrayBinding'):
          'QQmlJS.AST.UiArrayBinding',
      ('_q_qml_j_s__a_s_t__ui_array_member_list',
       'UiArrayMemberList'):
          'QQmlJS.AST.UiArrayMemberList',
      ('_q_qml_j_s__a_s_t__ui_enum_declaration',
       'UiEnumDeclaration'):
          'QQmlJS.AST.UiEnumDeclaration',
      ('_q_qml_j_s__a_s_t__ui_enum_member_list',
       'UiEnumMemberList'):
          'QQmlJS.AST.UiEnumMemberList',
      ('_q_qml_j_s__a_s_t__ui_header_item_list',
       'UiHeaderItemList'):
          'QQmlJS.AST.UiHeaderItemList',
      ('_q_qml_j_s__a_s_t__ui_import', 'UiImport'): 'QQmlJS.AST.UiImport',
      ('_q_qml_j_s__a_s_t__ui_inline_component',
       'UiInlineComponent'):
          'QQmlJS.AST.UiInlineComponent',
      ('_q_qml_j_s__a_s_t__ui_object_binding',
       'UiObjectBinding'):
          'QQmlJS.AST.UiObjectBinding',
      ('_q_qml_j_s__a_s_t__ui_object_definition',
       'UiObjectDefinition'):
          'QQmlJS.AST.UiObjectDefinition',
      ('_q_qml_j_s__a_s_t__ui_object_initializer',
       'UiObjectInitializer'):
          'QQmlJS.AST.UiObjectInitializer',
      ('_q_qml_j_s__a_s_t__ui_object_member',
       'UiObjectMember'):
          'QQmlJS.AST.UiObjectMember',
      ('_q_qml_j_s__a_s_t__ui_object_member_list',
       'UiObjectMemberList'):
          'QQmlJS.AST.UiObjectMemberList',
      ('_q_qml_j_s__a_s_t__ui_parameter_list',
       'UiParameterList'):
          'QQmlJS.AST.UiParameterList',
      ('_q_qml_j_s__a_s_t__ui_pragma', 'UiPragma'): 'QQmlJS.AST.UiPragma',
      ('_q_qml_j_s__a_s_t__ui_pragma_value_list',
       'UiPragmaValueList'):
          'QQmlJS.AST.UiPragmaValueList',
      ('_q_qml_j_s__a_s_t__ui_program', 'UiProgram'): 'QQmlJS.AST.UiProgram',
      ('_q_qml_j_s__a_s_t__ui_property_attributes',
       'UiPropertyAttributes'):
          'QQmlJS.AST.UiPropertyAttributes',
      ('_q_qml_j_s__a_s_t__ui_public_member',
       'UiPublicMember'):
          'QQmlJS.AST.UiPublicMember',
      ('_q_qml_j_s__a_s_t__ui_qualified_id',
       'UiQualifiedId'):
          'QQmlJS.AST.UiQualifiedId',
      ('_q_qml_j_s__a_s_t__ui_required',
       'UiRequired'):
          'QQmlJS.AST.UiRequired',
      ('_q_qml_j_s__a_s_t__ui_script_binding',
       'UiScriptBinding'):
          'QQmlJS.AST.UiScriptBinding',
      ('_q_qml_j_s__a_s_t__ui_source_element',
       'UiSourceElement'):
          'QQmlJS.AST.UiSourceElement',
      ('_q_qml_j_s__a_s_t__ui_version_specifier',
       'UiVersionSpecifier'):
          'QQmlJS.AST.UiVersionSpecifier',
      ('_q_qml_j_s__a_s_t__unary_minus_expression',
       'UnaryMinusExpression'):
          'QQmlJS.AST.UnaryMinusExpression',
      ('_q_qml_j_s__a_s_t__unary_plus_expression',
       'UnaryPlusExpression'):
          'QQmlJS.AST.UnaryPlusExpression',
      ('_q_qml_j_s__a_s_t__variable_declaration_list',
       'VariableDeclarationList'):
          'QQmlJS.AST.VariableDeclarationList',
      ('_q_qml_j_s__a_s_t__variable_statement',
       'VariableStatement'):
          'QQmlJS.AST.VariableStatement',
      ('_q_qml_j_s__a_s_t__visitor', 'Visitor'): 'QQmlJS.AST.Visitor',
      ('_q_qml_j_s__a_s_t__void_expression',
       'VoidExpression'):
          'QQmlJS.AST.VoidExpression',
      ('_q_qml_j_s__a_s_t__while_statement',
       'WhileStatement'):
          'QQmlJS.AST.WhileStatement',
      ('_q_qml_j_s__a_s_t__with_statement',
       'WithStatement'):
          'QQmlJS.AST.WithStatement',
      ('_q_qml_j_s__a_s_t__yield_expression',
       'YieldExpression'):
          'QQmlJS.AST.YieldExpression',
      ('_q_qml_j_s__diagnostic_message',
       'DiagnosticMessage'):
          'QQmlJS.DiagnosticMessage',
      ('_q_qml_j_s__directives', 'Directives'): 'QQmlJS.Directives',
      ('_q_qml_j_s__engine', 'Engine'): 'QQmlJS.Engine',
      ('_q_qml_j_s__managed', 'Managed'): 'QQmlJS.Managed',
      ('_q_qml_j_s__memory_pool', 'MemoryPool'): 'QQmlJS.MemoryPool',
      ('_q_qml_j_s__source_location',
       'SourceLocation'):
          'QQmlJS.SourceLocation',
      ('_q_qml_j_s__source_location',
       'SourceLocation.LocationInfo'):
          'QQmlJS.SourceLocation.LocationInfo',
      ('_q_qml_java_script_expression',
       'QQmlJavaScriptExpression.DeleteWatcher'):
          'QQmlJavaScriptExpression.DeleteWatcher',
      ('_q_qml_meta_object_pointer',
       'QQmlMetaObjectPointer.SharedHolder'):
          'QQmlMetaObjectPointer.SharedHolder',
      ('_q_qml_meta_type_data',
       'QQmlMetaTypeData.CompositeMetaTypes'):
          'QQmlMetaTypeData.CompositeMetaTypes',
      ('_q_qml_meta_type_data',
       'QQmlMetaTypeData.Type'):
          'QQmlMetaTypeData.Type',
      ('_q_qml_meta_type_data',
       'QQmlMetaTypeData.VersionedUri'):
          'QQmlMetaTypeData.VersionedUri',
      ('_q_qml_notifying_blob',
       'QQmlNotifyingBlob.Callback'):
          'QQmlNotifyingBlob.Callback',
      ('_q_qml_private__a_o_t_compiled_context',
       'AOTCompiledContext'):
          'QQmlPrivate.AOTCompiledContext',
      ('_q_qml_private__a_o_t_compiled_function',
       'AOTCompiledFunction'):
          'QQmlPrivate.AOTCompiledFunction',
      ('_q_qml_private__a_o_t_lookup_validation__enum_key_signature',
       'EnumKeySignature'):
          'QQmlPrivate.AOTLookupValidation.EnumKeySignature',
      ('_q_qml_private__a_o_t_lookup_validation__lookup',
       'Lookup'):
          'QQmlPrivate.AOTLookupValidation.Lookup',
      ('_q_qml_private__a_o_t_lookup_validation__method_signature',
       'MethodSignature'):
          'QQmlPrivate.AOTLookupValidation.MethodSignature',
      ('_q_qml_private__a_o_t_lookup_validation__property_signature',
       'PropertySignature'):
          'QQmlPrivate.AOTLookupValidation.PropertySignature',
      ('_q_qml_private__a_o_t_lookup_validation__type',
       'Type'):
          'QQmlPrivate.AOTLookupValidation.Type',
      ('_q_qml_private__a_o_t_tracked_locals_storage',
       'AOTTrackedLocalsStorage'):
          'QQmlPrivate.AOTTrackedLocalsStorage',
      ('_q_qml_private__cached_qml_unit',
       'CachedQmlUnit'):
          'QQmlPrivate.CachedQmlUnit',
      ('_q_qml_private__register_auto_parent',
       'RegisterAutoParent'):
          'QQmlPrivate.RegisterAutoParent',
      ('_q_qml_private__register_composite_singleton_type',
       'RegisterCompositeSingletonType'):
          'QQmlPrivate.RegisterCompositeSingletonType',
      ('_q_qml_private__register_composite_type',
       'RegisterCompositeType'):
          'QQmlPrivate.RegisterCompositeType',
      ('_q_qml_private__register_interface',
       'RegisterInterface'):
          'QQmlPrivate.RegisterInterface',
      ('_q_qml_private__register_qml_unit_cache_hook',
       'RegisterQmlUnitCacheHook'):
          'QQmlPrivate.RegisterQmlUnitCacheHook',
      ('_q_qml_private__register_sequential_container',
       'RegisterSequentialContainer'):
          'QQmlPrivate.RegisterSequentialContainer',
      ('_q_qml_private__register_sequential_container_and_revisions',
       'RegisterSequentialContainerAndRevisions'):
          'QQmlPrivate.RegisterSequentialContainerAndRevisions',
      ('_q_qml_private__register_singleton_type',
       'RegisterSingletonType'):
          'QQmlPrivate.RegisterSingletonType',
      ('_q_qml_private__register_singleton_type_and_revisions',
       'RegisterSingletonTypeAndRevisions'):
          'QQmlPrivate.RegisterSingletonTypeAndRevisions',
      ('_q_qml_private__register_type',
       'RegisterType'):
          'QQmlPrivate.RegisterType',
      ('_q_qml_private__register_type_and_revisions',
       'RegisterTypeAndRevisions'):
          'QQmlPrivate.RegisterTypeAndRevisions',
      ('_q_qml_private__singleton_functor',
       'SingletonFunctor'):
          'QQmlPrivate.SingletonFunctor',
      ('_q_qml_private__singleton_instance_functor',
       'SingletonInstanceFunctor'):
          'QQmlPrivate.SingletonInstanceFunctor',
      ('_q_qml_profiler', 'QQmlProfiler.Location'): 'QQmlProfiler.Location',
      ('_q_qml_profiler',
       'QQmlProfiler.RefLocation'):
          'QQmlProfiler.RefLocation',
      ('_q_qml_property_binding_base',
       'QQmlPropertyBindingBase.TargetData'):
          'QQmlPropertyBindingBase.TargetData',
      ('_q_qml_property_cache',
       'QQmlPropertyCache.ConstPtr'):
          'QQmlPropertyCache.ConstPtr',
      ('_q_qml_property_cache_creator_base',
       'QQmlPropertyCacheCreatorBase.IncrementalResult'):
          'QQmlPropertyCacheCreatorBase.IncrementalResult',
      ('_q_qml_property_data',
       'QQmlPropertyData.Flags'):
          'QQmlPropertyData.Flags',
      ('_q_qml_property_private',
       'QQmlPropertyPrivate.ResolvedAlias'):
          'QQmlPropertyPrivate.ResolvedAlias',
      ('_q_qml_proxy_meta_object',
       'QQmlProxyMetaObject.ProxyData'):
          'QQmlProxyMetaObject.ProxyData',
      ('_q_qml_qmldir_data',
       'QQmlQmldirData.PrioritizedImport'):
          'QQmlQmldirData.PrioritizedImport',
      ('_q_qml_script_blob',
       'QQmlScriptBlob.ScriptReference'):
          'QQmlScriptBlob.ScriptReference',
      ('_q_qml_thread', 'QQmlThread.Message'): 'QQmlThread.Message',
      ('_q_qml_translation',
       'QQmlTranslation.QsTrData'):
          'QQmlTranslation.QsTrData',
      ('_q_qml_translation',
       'QQmlTranslation.QsTrIdData'):
          'QQmlTranslation.QsTrIdData',
      ('_q_qml_type',
       'QQmlType.SingletonInstanceInfo'):
          'QQmlType.SingletonInstanceInfo',
      ('_q_qml_type_data',
       'QQmlTypeData.ScriptReference'):
          'QQmlTypeData.ScriptReference',
      ('_q_qml_type_data',
       'QQmlTypeData.TypeReference'):
          'QQmlTypeData.TypeReference',
      ('_q_qml_type_loader', 'QQmlTypeLoader.Blob'): 'QQmlTypeLoader.Blob',
      ('_q_qml_type_loader',
       'QQmlTypeLoader.Blob.PendingImport'):
          'QQmlTypeLoader.Blob.PendingImport',
      ('_q_qml_type_loader_thread_data',
       'QQmlTypeLoaderThreadData.QmldirInfo'):
          'QQmlTypeLoaderThreadData.QmldirInfo',
      ('_q_qml_type_name_cache',
       'QQmlTypeNameCache.Result'):
          'QQmlTypeNameCache.Result',
      ('_q_qml_type_private',
       'QQmlTypePrivate.EnumInfo'):
          'QQmlTypePrivate.EnumInfo',
      ('_q_qml_type_private',
       'QQmlTypePrivate.Enums'):
          'QQmlTypePrivate.Enums',
      ('_q_qml_type_private',
       'QQmlTypePrivate.ProxyMetaObjects'):
          'QQmlTypePrivate.ProxyMetaObjects',
      ('_q_qml_type_private',
       'QQmlTypePrivate.QQmlCppTypeData'):
          'QQmlTypePrivate.QQmlCppTypeData',
      ('_q_qml_type_private',
       'QQmlTypePrivate.QQmlSingletonTypeData'):
          'QQmlTypePrivate.QQmlSingletonTypeData',
      ('_q_qml_type_private',
       'QQmlTypePrivate.extraData'):
          'QQmlTypePrivate.extraData',
      ('_q_sequential_animation_group_job',
       'QSequentialAnimationGroupJob.AnimationIndex'):
          'QSequentialAnimationGroupJob.AnimationIndex',
      ('_q_v4__arguments_object', 'ArgumentsObject'): 'QV4.ArgumentsObject',
      ('_q_v4__array_buffer', 'ArrayBuffer'): 'QV4.ArrayBuffer',
      ('_q_v4__array_buffer_ctor', 'ArrayBufferCtor'): 'QV4.ArrayBufferCtor',
      ('_q_v4__array_buffer_prototype',
       'ArrayBufferPrototype'):
          'QV4.ArrayBufferPrototype',
      ('_q_v4__array_ctor', 'ArrayCtor'): 'QV4.ArrayCtor',
      ('_q_v4__array_data', 'ArrayData'): 'QV4.ArrayData',
      ('_q_v4__array_element_less_than',
       'ArrayElementLessThan'):
          'QV4.ArrayElementLessThan',
      ('_q_v4__array_iterator_object',
       'ArrayIteratorObject'):
          'QV4.ArrayIteratorObject',
      ('_q_v4__array_iterator_prototype',
       'ArrayIteratorPrototype'):
          'QV4.ArrayIteratorPrototype',
      ('_q_v4__array_object', 'ArrayObject'): 'QV4.ArrayObject',
      ('_q_v4__array_prototype', 'ArrayPrototype'): 'QV4.ArrayPrototype',
      ('_q_v4__array_v_table', 'ArrayVTable'): 'QV4.ArrayVTable',
      ('_q_v4__arrow_function', 'ArrowFunction'): 'QV4.ArrowFunction',
      ('_q_v4__atomics', 'Atomics'): 'QV4.Atomics',
      ('_q_v4__bit_vector', 'BitVector'): 'QV4.BitVector',
      ('_q_v4__block_allocator', 'BlockAllocator'): 'QV4.BlockAllocator',
      ('_q_v4__boolean_ctor', 'BooleanCtor'): 'QV4.BooleanCtor',
      ('_q_v4__boolean_object', 'BooleanObject'): 'QV4.BooleanObject',
      ('_q_v4__boolean_prototype',
       'BooleanPrototype'):
          'QV4.BooleanPrototype',
      ('_q_v4__bound_constructor',
       'BoundConstructor'):
          'QV4.BoundConstructor',
      ('_q_v4__bound_function', 'BoundFunction'): 'QV4.BoundFunction',
      ('_q_v4__call_context', 'CallContext'): 'QV4.CallContext',
      ('_q_v4__call_data', 'CallData'): 'QV4.CallData',
      ('_q_v4__capabilities_executor_wrapper',
       'CapabilitiesExecutorWrapper'):
          'QV4.CapabilitiesExecutorWrapper',
      ('_q_v4__chunk', 'Chunk'): 'QV4.Chunk',
      ('_q_v4__compilation_unit_mapper',
       'CompilationUnitMapper'):
          'QV4.CompilationUnitMapper',
      ('_q_v4__compilation_unit_runtime_data',
       'CompilationUnitRuntimeData'):
          'QV4.CompilationUnitRuntimeData',
      ('_q_v4__compiled_data__alias', 'Alias'): 'QV4.CompiledData.Alias',
      ('_q_v4__compiled_data__binding',
       'Binding'):
          'QV4.CompiledData.Binding',
      ('_q_v4__compiled_data__block', 'Block'): 'QV4.CompiledData.Block',
      ('_q_v4__compiled_data__class', 'Class'): 'QV4.CompiledData.Class',
      ('_q_v4__compiled_data__code_offset_to_line_and_statement',
       'CodeOffsetToLineAndStatement'):
          'QV4.CompiledData.CodeOffsetToLineAndStatement',
      ('_q_v4__compiled_data__compilation_unit',
       'CompilationUnit'):
          'QV4.CompiledData.CompilationUnit',
      ('_q_v4__compiled_data__compilation_unit',
       'CompilationUnit.FunctionIterator'):
          'QV4.CompiledData.CompilationUnit.FunctionIterator',
      ('_q_v4__compiled_data__compilation_unit',
       'CompilationUnit.IdToObjectMap'):
          'QV4.CompiledData.CompilationUnit.IdToObjectMap',
      ('_q_v4__compiled_data__enum', 'Enum'): 'QV4.CompiledData.Enum',
      ('_q_v4__compiled_data__enum_value',
       'EnumValue'):
          'QV4.CompiledData.EnumValue',
      ('_q_v4__compiled_data__export_entry',
       'ExportEntry'):
          'QV4.CompiledData.ExportEntry',
      ('_q_v4__compiled_data__function',
       'Function'):
          'QV4.CompiledData.Function',
      ('_q_v4__compiled_data__import', 'Import'): 'QV4.CompiledData.Import',
      ('_q_v4__compiled_data__import_entry',
       'ImportEntry'):
          'QV4.CompiledData.ImportEntry',
      ('_q_v4__compiled_data__inline_component',
       'InlineComponent'):
          'QV4.CompiledData.InlineComponent',
      ('_q_v4__compiled_data__inline_component_data',
       'InlineComponentData'):
          'QV4.CompiledData.InlineComponentData',
      ('_q_v4__compiled_data__j_s_class',
       'JSClass'):
          'QV4.CompiledData.JSClass',
      ('_q_v4__compiled_data__j_s_class_member',
       'JSClassMember'):
          'QV4.CompiledData.JSClassMember',
      ('_q_v4__compiled_data__location',
       'Location'):
          'QV4.CompiledData.Location',
      ('_q_v4__compiled_data__lookup', 'Lookup'): 'QV4.CompiledData.Lookup',
      ('_q_v4__compiled_data__method', 'Method'): 'QV4.CompiledData.Method',
      ('_q_v4__compiled_data__object', 'Object'): 'QV4.CompiledData.Object',
      ('_q_v4__compiled_data__parameter',
       'Parameter'):
          'QV4.CompiledData.Parameter',
      ('_q_v4__compiled_data__parameter_type',
       'ParameterType'):
          'QV4.CompiledData.ParameterType',
      ('_q_v4__compiled_data__property',
       'Property'):
          'QV4.CompiledData.Property',
      ('_q_v4__compiled_data__qml_unit',
       'QmlUnit'):
          'QV4.CompiledData.QmlUnit',
      ('_q_v4__compiled_data__reg_exp', 'RegExp'): 'QV4.CompiledData.RegExp',
      ('_q_v4__compiled_data__required_property_extra_data',
       'RequiredPropertyExtraData'):
          'QV4.CompiledData.RequiredPropertyExtraData',
      ('_q_v4__compiled_data__resolved_type_reference_map',
       'ResolvedTypeReferenceMap'):
          'QV4.CompiledData.ResolvedTypeReferenceMap',
      ('_q_v4__compiled_data__saveable_unit_pointer',
       'SaveableUnitPointer'):
          'QV4.CompiledData.SaveableUnitPointer',
      ('_q_v4__compiled_data__signal', 'Signal'): 'QV4.CompiledData.Signal',
      ('_q_v4__compiled_data__string', 'String'): 'QV4.CompiledData.String',
      ('_q_v4__compiled_data__template_object',
       'TemplateObject'):
          'QV4.CompiledData.TemplateObject',
      ('_q_v4__compiled_data__translation_data',
       'TranslationData'):
          'QV4.CompiledData.TranslationData',
      ('_q_v4__compiled_data__type_reference',
       'TypeReference'):
          'QV4.CompiledData.TypeReference',
      ('_q_v4__compiled_data__type_reference_map',
       'TypeReferenceMap'):
          'QV4.CompiledData.TypeReferenceMap',
      ('_q_v4__compiled_data__unit', 'Unit'): 'QV4.CompiledData.Unit',
      ('_q_v4__compiler__class', 'Class'): 'QV4.Compiler.Class',
      ('_q_v4__compiler__class',
       'Class.Method'):
          'QV4.Compiler.Class.Method',
      ('_q_v4__compiler__codegen', 'Codegen'): 'QV4.Compiler.Codegen',
      ('_q_v4__compiler__codegen',
       'Codegen.Arguments'):
          'QV4.Compiler.Codegen.Arguments',
      ('_q_v4__compiler__codegen',
       'Codegen.ObjectPropertyValue'):
          'QV4.Compiler.Codegen.ObjectPropertyValue',
      ('_q_v4__compiler__codegen',
       'Codegen.OptionalChainState'):
          'QV4.Compiler.Codegen.OptionalChainState',
      ('_q_v4__compiler__codegen',
       'Codegen.RValue'):
          'QV4.Compiler.Codegen.RValue',
      ('_q_v4__compiler__codegen',
       'Codegen.Reference'):
          'QV4.Compiler.Codegen.Reference',
      ('_q_v4__compiler__codegen',
       'Codegen.RegisterScope'):
          'QV4.Compiler.Codegen.RegisterScope',
      ('_q_v4__compiler__codegen',
       'Codegen.Result'):
          'QV4.Compiler.Codegen.Result',
      ('_q_v4__compiler__codegen',
       'Codegen.TailCallBlocker'):
          'QV4.Compiler.Codegen.TailCallBlocker',
      ('_q_v4__compiler__codegen',
       'Codegen.VolatileMemoryLocations'):
          'QV4.Compiler.Codegen.VolatileMemoryLocations',
      ('_q_v4__compiler__codegen_warning_interface',
       'CodegenWarningInterface'):
          'QV4.Compiler.CodegenWarningInterface',
      ('_q_v4__compiler__context', 'Context'): 'QV4.Compiler.Context',
      ('_q_v4__compiler__context',
       'Context.KeyValuePair'):
          'QV4.Compiler.Context.KeyValuePair',
      ('_q_v4__compiler__context',
       'Context.Member'):
          'QV4.Compiler.Context.Member',
      ('_q_v4__compiler__context',
       'Context.PropertyDependencyMap'):
          'QV4.Compiler.Context.PropertyDependencyMap',
      ('_q_v4__compiler__context',
       'Context.ResolvedName'):
          'QV4.Compiler.Context.ResolvedName',
      ('_q_v4__compiler__context',
       'Context.SourceLocationTable'):
          'QV4.Compiler.Context.SourceLocationTable',
      ('_q_v4__compiler__context',
       'Context.SourceLocationTable.Entry'):
          'QV4.Compiler.Context.SourceLocationTable.Entry',
      ('_q_v4__compiler__control_flow',
       'ControlFlow'):
          'QV4.Compiler.ControlFlow',
      ('_q_v4__compiler__control_flow',
       'ControlFlow.UnwindTarget'):
          'QV4.Compiler.ControlFlow.UnwindTarget',
      ('_q_v4__compiler__control_flow_block',
       'ControlFlowBlock'):
          'QV4.Compiler.ControlFlowBlock',
      ('_q_v4__compiler__control_flow_catch',
       'ControlFlowCatch'):
          'QV4.Compiler.ControlFlowCatch',
      ('_q_v4__compiler__control_flow_finally',
       'ControlFlowFinally'):
          'QV4.Compiler.ControlFlowFinally',
      ('_q_v4__compiler__control_flow_loop',
       'ControlFlowLoop'):
          'QV4.Compiler.ControlFlowLoop',
      ('_q_v4__compiler__control_flow_unwind',
       'ControlFlowUnwind'):
          'QV4.Compiler.ControlFlowUnwind',
      ('_q_v4__compiler__control_flow_unwind_cleanup',
       'ControlFlowUnwindCleanup'):
          'QV4.Compiler.ControlFlowUnwindCleanup',
      ('_q_v4__compiler__control_flow_with',
       'ControlFlowWith'):
          'QV4.Compiler.ControlFlowWith',
      ('_q_v4__compiler__export_entry',
       'ExportEntry'):
          'QV4.Compiler.ExportEntry',
      ('_q_v4__compiler__import_entry',
       'ImportEntry'):
          'QV4.Compiler.ImportEntry',
      ('_q_v4__compiler__j_s_unit_generator',
       'JSUnitGenerator'):
          'QV4.Compiler.JSUnitGenerator',
      ('_q_v4__compiler__j_s_unit_generator',
       'JSUnitGenerator.MemberInfo'):
          'QV4.Compiler.JSUnitGenerator.MemberInfo',
      ('_q_v4__compiler__module', 'Module'): 'QV4.Compiler.Module',
      ('_q_v4__compiler__scan_functions',
       'ScanFunctions'):
          'QV4.Compiler.ScanFunctions',
      ('_q_v4__compiler__string_table_generator',
       'StringTableGenerator'):
          'QV4.Compiler.StringTableGenerator',
      ('_q_v4__compiler__template_object',
       'TemplateObject'):
          'QV4.Compiler.TemplateObject',
      ('_q_v4__complex_string', 'ComplexString'): 'QV4.ComplexString',
      ('_q_v4__console_object', 'ConsoleObject'): 'QV4.ConsoleObject',
      ('_q_v4__constructor_function',
       'ConstructorFunction'):
          'QV4.ConstructorFunction',
      ('_q_v4__cpp_stack_frame', 'CppStackFrame'): 'QV4.CppStackFrame',
      ('_q_v4__cpp_stack_frame_base',
       'CppStackFrameBase'):
          'QV4.CppStackFrameBase',
      ('_q_v4__data_view', 'DataView'): 'QV4.DataView',
      ('_q_v4__data_view_ctor', 'DataViewCtor'): 'QV4.DataViewCtor',
      ('_q_v4__data_view_prototype',
       'DataViewPrototype'):
          'QV4.DataViewPrototype',
      ('_q_v4__date', 'Date'): 'QV4.Date',
      ('_q_v4__date_ctor', 'DateCtor'): 'QV4.DateCtor',
      ('_q_v4__date_object', 'DateObject'): 'QV4.DateObject',
      ('_q_v4__date_prototype', 'DatePrototype'): 'QV4.DatePrototype',
      ('_q_v4__debugging__debugger', 'Debugger'): 'QV4.Debugging.Debugger',
      ('_q_v4__default_class_constructor_function',
       'DefaultClassConstructorFunction'):
          'QV4.DefaultClassConstructorFunction',
      ('_q_v4__dynamic_function_object',
       'DynamicFunctionObject'):
          'QV4.DynamicFunctionObject',
      ('_q_v4__e_s_table', 'ESTable'): 'QV4.ESTable',
      ('_q_v4__e_s_table',
       'ESTable.ShiftObserver'):
          'QV4.ESTable.ShiftObserver',
      ('_q_v4__encode', 'Encode'): 'QV4.Encode',
      ('_q_v4__engine_base', 'EngineBase'): 'QV4.EngineBase',
      ('_q_v4__error_ctor', 'ErrorCtor'): 'QV4.ErrorCtor',
      ('_q_v4__error_object', 'ErrorObject'): 'QV4.ErrorObject',
      ('_q_v4__error_prototype', 'ErrorPrototype'): 'QV4.ErrorPrototype',
      ('_q_v4__eval_error_ctor', 'EvalErrorCtor'): 'QV4.EvalErrorCtor',
      ('_q_v4__eval_error_object', 'EvalErrorObject'): 'QV4.EvalErrorObject',
      ('_q_v4__eval_error_prototype',
       'EvalErrorPrototype'):
          'QV4.EvalErrorPrototype',
      ('_q_v4__eval_function', 'EvalFunction'): 'QV4.EvalFunction',
      ('_q_v4__executable_allocator',
       'ExecutableAllocator'):
          'QV4.ExecutableAllocator',
      ('_q_v4__executable_allocator',
       'ExecutableAllocator.Allocation'):
          'QV4.ExecutableAllocator.Allocation',
      ('_q_v4__executable_allocator',
       'ExecutableAllocator.ChunkOfPages'):
          'QV4.ExecutableAllocator.ChunkOfPages',
      ('_q_v4__executable_compilation_unit',
       'ExecutableCompilationUnit'):
          'QV4.ExecutableCompilationUnit',
      ('_q_v4__executable_compilation_unit',
       'ExecutableCompilationUnit.ResolveSetEntry'):
          'QV4.ExecutableCompilationUnit.ResolveSetEntry',
      ('_q_v4__executable_compilation_unit',
       'ExecutableCompilationUnit.TranslationDataIndex'):
          'QV4.ExecutableCompilationUnit.TranslationDataIndex',
      ('_q_v4__execution_context',
       'ExecutionContext'):
          'QV4.ExecutionContext',
      ('_q_v4__execution_engine', 'ExecutionEngine'): 'QV4.ExecutionEngine',
      ('_q_v4__execution_engine',
       'ExecutionEngine.Deletable'):
          'QV4.ExecutionEngine.Deletable',
      ('_q_v4__execution_engine',
       'ExecutionEngine.ScarceResourceData'):
          'QV4.ExecutionEngine.ScarceResourceData',
      ('_q_v4__for_in_iterator_object',
       'ForInIteratorObject'):
          'QV4.ForInIteratorObject',
      ('_q_v4__for_in_iterator_prototype',
       'ForInIteratorPrototype'):
          'QV4.ForInIteratorPrototype',
      ('_q_v4__function', 'Function'): 'QV4.Function',
      ('_q_v4__function',
       'Function.AOTCompiledFunction'):
          'QV4.Function.AOTCompiledFunction',
      ('_q_v4__function',
       'Function.JSTypedFunction'):
          'QV4.Function.JSTypedFunction',
      ('_q_v4__function_ctor', 'FunctionCtor'): 'QV4.FunctionCtor',
      ('_q_v4__function_data', 'FunctionData'): 'QV4.FunctionData',
      ('_q_v4__function_object', 'FunctionObject'): 'QV4.FunctionObject',
      ('_q_v4__function_prototype',
       'FunctionPrototype'):
          'QV4.FunctionPrototype',
      ('_q_v4__g_c_data', 'GCData'): 'QV4.GCData',
      ('_q_v4__g_c_iterator_storage',
       'GCIteratorStorage'):
          'QV4.GCIteratorStorage',
      ('_q_v4__g_c_state_machine', 'GCStateMachine'): 'QV4.GCStateMachine',
      ('_q_v4__g_c_state_machine',
       'GCStateMachine.GCStateInfo'):
          'QV4.GCStateMachine.GCStateInfo',
      ('_q_v4__g_c_state_machine',
       'GCStateMachine.StepTiming'):
          'QV4.GCStateMachine.StepTiming',
      ('_q_v4__generator_function',
       'GeneratorFunction'):
          'QV4.GeneratorFunction',
      ('_q_v4__generator_function_ctor',
       'GeneratorFunctionCtor'):
          'QV4.GeneratorFunctionCtor',
      ('_q_v4__generator_object', 'GeneratorObject'): 'QV4.GeneratorObject',
      ('_q_v4__generator_prototype',
       'GeneratorPrototype'):
          'QV4.GeneratorPrototype',
      ('_q_v4__global_extensions',
       'GlobalExtensions'):
          'QV4.GlobalExtensions',
      ('_q_v4__global_functions', 'GlobalFunctions'): 'QV4.GlobalFunctions',
      ('_q_v4__heap__arguments_object',
       'ArgumentsObject'):
          'QV4.Heap.ArgumentsObject',
      ('_q_v4__heap__arguments_object_data',
       'ArgumentsObjectData'):
          'QV4.Heap.ArgumentsObjectData',
      ('_q_v4__heap__arguments_object_offset_struct',
       'ArgumentsObjectOffsetStruct'):
          'QV4.Heap.ArgumentsObjectOffsetStruct',
      ('_q_v4__heap__arguments_object_size_struct',
       'ArgumentsObjectSizeStruct'):
          'QV4.Heap.ArgumentsObjectSizeStruct',
      ('_q_v4__heap__array_buffer', 'ArrayBuffer'): 'QV4.Heap.ArrayBuffer',
      ('_q_v4__heap__array_buffer_ctor',
       'ArrayBufferCtor'):
          'QV4.Heap.ArrayBufferCtor',
      ('_q_v4__heap__array_ctor', 'ArrayCtor'): 'QV4.Heap.ArrayCtor',
      ('_q_v4__heap__array_data', 'ArrayData'): 'QV4.Heap.ArrayData',
      ('_q_v4__heap__array_data_data',
       'ArrayDataData'):
          'QV4.Heap.ArrayDataData',
      ('_q_v4__heap__array_data_offset_struct',
       'ArrayDataOffsetStruct'):
          'QV4.Heap.ArrayDataOffsetStruct',
      ('_q_v4__heap__array_data_size_struct',
       'ArrayDataSizeStruct'):
          'QV4.Heap.ArrayDataSizeStruct',
      ('_q_v4__heap__array_iterator_object',
       'ArrayIteratorObject'):
          'QV4.Heap.ArrayIteratorObject',
      ('_q_v4__heap__array_iterator_object_data',
       'ArrayIteratorObjectData'):
          'QV4.Heap.ArrayIteratorObjectData',
      ('_q_v4__heap__array_iterator_object_offset_struct',
       'ArrayIteratorObjectOffsetStruct'):
          'QV4.Heap.ArrayIteratorObjectOffsetStruct',
      ('_q_v4__heap__array_iterator_object_size_struct',
       'ArrayIteratorObjectSizeStruct'):
          'QV4.Heap.ArrayIteratorObjectSizeStruct',
      ('_q_v4__heap__array_object', 'ArrayObject'): 'QV4.Heap.ArrayObject',
      ('_q_v4__heap__arrow_function',
       'ArrowFunction'):
          'QV4.Heap.ArrowFunction',
      ('_q_v4__heap__atomics', 'Atomics'): 'QV4.Heap.Atomics',
      ('_q_v4__heap__base', 'Base'): 'QV4.Heap.Base',
      ('_q_v4__heap__boolean_ctor', 'BooleanCtor'): 'QV4.Heap.BooleanCtor',
      ('_q_v4__heap__boolean_object',
       'BooleanObject'):
          'QV4.Heap.BooleanObject',
      ('_q_v4__heap__bound_constructor',
       'BoundConstructor'):
          'QV4.Heap.BoundConstructor',
      ('_q_v4__heap__bound_function',
       'BoundFunction'):
          'QV4.Heap.BoundFunction',
      ('_q_v4__heap__bound_function_data',
       'BoundFunctionData'):
          'QV4.Heap.BoundFunctionData',
      ('_q_v4__heap__bound_function_offset_struct',
       'BoundFunctionOffsetStruct'):
          'QV4.Heap.BoundFunctionOffsetStruct',
      ('_q_v4__heap__bound_function_size_struct',
       'BoundFunctionSizeStruct'):
          'QV4.Heap.BoundFunctionSizeStruct',
      ('_q_v4__heap__call_context', 'CallContext'): 'QV4.Heap.CallContext',
      ('_q_v4__heap__call_context_data',
       'CallContextData'):
          'QV4.Heap.CallContextData',
      ('_q_v4__heap__call_context_offset_struct',
       'CallContextOffsetStruct'):
          'QV4.Heap.CallContextOffsetStruct',
      ('_q_v4__heap__call_context_size_struct',
       'CallContextSizeStruct'):
          'QV4.Heap.CallContextSizeStruct',
      ('_q_v4__heap__capabilities_executor_wrapper',
       'CapabilitiesExecutorWrapper'):
          'QV4.Heap.CapabilitiesExecutorWrapper',
      ('_q_v4__heap__capabilities_executor_wrapper_data',
       'CapabilitiesExecutorWrapperData'):
          'QV4.Heap.CapabilitiesExecutorWrapperData',
      ('_q_v4__heap__capabilities_executor_wrapper_offset_struct',
       'CapabilitiesExecutorWrapperOffsetStruct'):
          'QV4.Heap.CapabilitiesExecutorWrapperOffsetStruct',
      ('_q_v4__heap__capabilities_executor_wrapper_size_struct',
       'CapabilitiesExecutorWrapperSizeStruct'):
          'QV4.Heap.CapabilitiesExecutorWrapperSizeStruct',
      ('_q_v4__heap__complex_string',
       'ComplexString'):
          'QV4.Heap.ComplexString',
      ('_q_v4__heap__console_object',
       'ConsoleObject'):
          'QV4.Heap.ConsoleObject',
      ('_q_v4__heap__constructor_function',
       'ConstructorFunction'):
          'QV4.Heap.ConstructorFunction',
      ('_q_v4__heap__constructor_function_data',
       'ConstructorFunctionData'):
          'QV4.Heap.ConstructorFunctionData',
      ('_q_v4__heap__constructor_function_offset_struct',
       'ConstructorFunctionOffsetStruct'):
          'QV4.Heap.ConstructorFunctionOffsetStruct',
      ('_q_v4__heap__constructor_function_size_struct',
       'ConstructorFunctionSizeStruct'):
          'QV4.Heap.ConstructorFunctionSizeStruct',
      ('_q_v4__heap__data_view', 'DataView'): 'QV4.Heap.DataView',
      ('_q_v4__heap__data_view_ctor',
       'DataViewCtor'):
          'QV4.Heap.DataViewCtor',
      ('_q_v4__heap__data_view_data',
       'DataViewData'):
          'QV4.Heap.DataViewData',
      ('_q_v4__heap__data_view_offset_struct',
       'DataViewOffsetStruct'):
          'QV4.Heap.DataViewOffsetStruct',
      ('_q_v4__heap__data_view_size_struct',
       'DataViewSizeStruct'):
          'QV4.Heap.DataViewSizeStruct',
      ('_q_v4__heap__date_ctor', 'DateCtor'): 'QV4.Heap.DateCtor',
      ('_q_v4__heap__date_object', 'DateObject'): 'QV4.Heap.DateObject',
      ('_q_v4__heap__date_object_data',
       'DateObjectData'):
          'QV4.Heap.DateObjectData',
      ('_q_v4__heap__date_object_offset_struct',
       'DateObjectOffsetStruct'):
          'QV4.Heap.DateObjectOffsetStruct',
      ('_q_v4__heap__date_object_size_struct',
       'DateObjectSizeStruct'):
          'QV4.Heap.DateObjectSizeStruct',
      ('_q_v4__heap__default_class_constructor_function',
       'DefaultClassConstructorFunction'):
          'QV4.Heap.DefaultClassConstructorFunction',
      ('_q_v4__heap__default_class_constructor_function_data',
       'DefaultClassConstructorFunctionData'):
          'QV4.Heap.DefaultClassConstructorFunctionData',
      ('_q_v4__heap__default_class_constructor_function_offset_struct',
       'DefaultClassConstructorFunctionOffsetStruct'):
          'QV4.Heap.DefaultClassConstructorFunctionOffsetStruct',
      ('_q_v4__heap__default_class_constructor_function_size_struct',
       'DefaultClassConstructorFunctionSizeStruct'):
          'QV4.Heap.DefaultClassConstructorFunctionSizeStruct',
      ('_q_v4__heap__dynamic_function_object',
       'DynamicFunctionObject'):
          'QV4.Heap.DynamicFunctionObject',
      ('_q_v4__heap__dynamic_function_object_data',
       'DynamicFunctionObjectData'):
          'QV4.Heap.DynamicFunctionObjectData',
      ('_q_v4__heap__dynamic_function_object_offset_struct',
       'DynamicFunctionObjectOffsetStruct'):
          'QV4.Heap.DynamicFunctionObjectOffsetStruct',
      ('_q_v4__heap__dynamic_function_object_size_struct',
       'DynamicFunctionObjectSizeStruct'):
          'QV4.Heap.DynamicFunctionObjectSizeStruct',
      ('_q_v4__heap__error_ctor', 'ErrorCtor'): 'QV4.Heap.ErrorCtor',
      ('_q_v4__heap__error_object', 'ErrorObject'): 'QV4.Heap.ErrorObject',
      ('_q_v4__heap__error_object_data',
       'ErrorObjectData'):
          'QV4.Heap.ErrorObjectData',
      ('_q_v4__heap__error_object_offset_struct',
       'ErrorObjectOffsetStruct'):
          'QV4.Heap.ErrorObjectOffsetStruct',
      ('_q_v4__heap__error_object_size_struct',
       'ErrorObjectSizeStruct'):
          'QV4.Heap.ErrorObjectSizeStruct',
      ('_q_v4__heap__eval_error_ctor',
       'EvalErrorCtor'):
          'QV4.Heap.EvalErrorCtor',
      ('_q_v4__heap__eval_error_object',
       'EvalErrorObject'):
          'QV4.Heap.EvalErrorObject',
      ('_q_v4__heap__eval_function',
       'EvalFunction'):
          'QV4.Heap.EvalFunction',
      ('_q_v4__heap__execution_context',
       'ExecutionContext'):
          'QV4.Heap.ExecutionContext',
      ('_q_v4__heap__execution_context_data',
       'ExecutionContextData'):
          'QV4.Heap.ExecutionContextData',
      ('_q_v4__heap__execution_context_offset_struct',
       'ExecutionContextOffsetStruct'):
          'QV4.Heap.ExecutionContextOffsetStruct',
      ('_q_v4__heap__execution_context_size_struct',
       'ExecutionContextSizeStruct'):
          'QV4.Heap.ExecutionContextSizeStruct',
      ('_q_v4__heap__for_in_iterator_object',
       'ForInIteratorObject'):
          'QV4.Heap.ForInIteratorObject',
      ('_q_v4__heap__for_in_iterator_object_data',
       'ForInIteratorObjectData'):
          'QV4.Heap.ForInIteratorObjectData',
      ('_q_v4__heap__for_in_iterator_object_offset_struct',
       'ForInIteratorObjectOffsetStruct'):
          'QV4.Heap.ForInIteratorObjectOffsetStruct',
      ('_q_v4__heap__for_in_iterator_object_size_struct',
       'ForInIteratorObjectSizeStruct'):
          'QV4.Heap.ForInIteratorObjectSizeStruct',
      ('_q_v4__heap__function_ctor',
       'FunctionCtor'):
          'QV4.Heap.FunctionCtor',
      ('_q_v4__heap__function_object',
       'FunctionObject'):
          'QV4.Heap.FunctionObject',
      ('_q_v4__heap__function_object_data',
       'FunctionObjectData'):
          'QV4.Heap.FunctionObjectData',
      ('_q_v4__heap__function_object_offset_struct',
       'FunctionObjectOffsetStruct'):
          'QV4.Heap.FunctionObjectOffsetStruct',
      ('_q_v4__heap__function_object_size_struct',
       'FunctionObjectSizeStruct'):
          'QV4.Heap.FunctionObjectSizeStruct',
      ('_q_v4__heap__function_prototype',
       'FunctionPrototype'):
          'QV4.Heap.FunctionPrototype',
      ('_q_v4__heap__generator_function',
       'GeneratorFunction'):
          'QV4.Heap.GeneratorFunction',
      ('_q_v4__heap__generator_function_ctor',
       'GeneratorFunctionCtor'):
          'QV4.Heap.GeneratorFunctionCtor',
      ('_q_v4__heap__generator_object',
       'GeneratorObject'):
          'QV4.Heap.GeneratorObject',
      ('_q_v4__heap__generator_object_data',
       'GeneratorObjectData'):
          'QV4.Heap.GeneratorObjectData',
      ('_q_v4__heap__generator_object_offset_struct',
       'GeneratorObjectOffsetStruct'):
          'QV4.Heap.GeneratorObjectOffsetStruct',
      ('_q_v4__heap__generator_object_size_struct',
       'GeneratorObjectSizeStruct'):
          'QV4.Heap.GeneratorObjectSizeStruct',
      ('_q_v4__heap__generator_prototype',
       'GeneratorPrototype'):
          'QV4.Heap.GeneratorPrototype',
      ('_q_v4__heap__indexed_builtin_function',
       'IndexedBuiltinFunction'):
          'QV4.Heap.IndexedBuiltinFunction',
      ('_q_v4__heap__internal_class',
       'InternalClass'):
          'QV4.Heap.InternalClass',
      ('_q_v4__heap__internal_class',
       'InternalClass.IndexAndAttribute'):
          'QV4.Heap.InternalClass.IndexAndAttribute',
      ('_q_v4__heap__intrinsic_typed_array_ctor',
       'IntrinsicTypedArrayCtor'):
          'QV4.Heap.IntrinsicTypedArrayCtor',
      ('_q_v4__heap__intrinsic_typed_array_prototype',
       'IntrinsicTypedArrayPrototype'):
          'QV4.Heap.IntrinsicTypedArrayPrototype',
      ('_q_v4__heap__java_script_function_object',
       'JavaScriptFunctionObject'):
          'QV4.Heap.JavaScriptFunctionObject',
      ('_q_v4__heap__java_script_function_object_data',
       'JavaScriptFunctionObjectData'):
          'QV4.Heap.JavaScriptFunctionObjectData',
      ('_q_v4__heap__java_script_function_object_offset_struct',
       'JavaScriptFunctionObjectOffsetStruct'):
          'QV4.Heap.JavaScriptFunctionObjectOffsetStruct',
      ('_q_v4__heap__java_script_function_object_size_struct',
       'JavaScriptFunctionObjectSizeStruct'):
          'QV4.Heap.JavaScriptFunctionObjectSizeStruct',
      ('_q_v4__heap__json_object', 'JsonObject'): 'QV4.Heap.JsonObject',
      ('_q_v4__heap__map_ctor', 'MapCtor'): 'QV4.Heap.MapCtor',
      ('_q_v4__heap__map_iterator_object',
       'MapIteratorObject'):
          'QV4.Heap.MapIteratorObject',
      ('_q_v4__heap__map_iterator_object_data',
       'MapIteratorObjectData'):
          'QV4.Heap.MapIteratorObjectData',
      ('_q_v4__heap__map_iterator_object_offset_struct',
       'MapIteratorObjectOffsetStruct'):
          'QV4.Heap.MapIteratorObjectOffsetStruct',
      ('_q_v4__heap__map_iterator_object_size_struct',
       'MapIteratorObjectSizeStruct'):
          'QV4.Heap.MapIteratorObjectSizeStruct',
      ('_q_v4__heap__map_object', 'MapObject'): 'QV4.Heap.MapObject',
      ('_q_v4__heap__math_object', 'MathObject'): 'QV4.Heap.MathObject',
      ('_q_v4__heap__member_data', 'MemberData'): 'QV4.Heap.MemberData',
      ('_q_v4__heap__member_data_data',
       'MemberDataData'):
          'QV4.Heap.MemberDataData',
      ('_q_v4__heap__member_data_offset_struct',
       'MemberDataOffsetStruct'):
          'QV4.Heap.MemberDataOffsetStruct',
      ('_q_v4__heap__member_data_size_struct',
       'MemberDataSizeStruct'):
          'QV4.Heap.MemberDataSizeStruct',
      ('_q_v4__heap__member_function',
       'MemberFunction'):
          'QV4.Heap.MemberFunction',
      ('_q_v4__heap__member_function_data',
       'MemberFunctionData'):
          'QV4.Heap.MemberFunctionData',
      ('_q_v4__heap__member_function_offset_struct',
       'MemberFunctionOffsetStruct'):
          'QV4.Heap.MemberFunctionOffsetStruct',
      ('_q_v4__heap__member_function_size_struct',
       'MemberFunctionSizeStruct'):
          'QV4.Heap.MemberFunctionSizeStruct',
      ('_q_v4__heap__member_generator_function',
       'MemberGeneratorFunction'):
          'QV4.Heap.MemberGeneratorFunction',
      ('_q_v4__heap__module', 'Module'): 'QV4.Heap.Module',
      ('_q_v4__heap__module_data', 'ModuleData'): 'QV4.Heap.ModuleData',
      ('_q_v4__heap__module_offset_struct',
       'ModuleOffsetStruct'):
          'QV4.Heap.ModuleOffsetStruct',
      ('_q_v4__heap__module_size_struct',
       'ModuleSizeStruct'):
          'QV4.Heap.ModuleSizeStruct',
      ('_q_v4__heap__number_ctor', 'NumberCtor'): 'QV4.Heap.NumberCtor',
      ('_q_v4__heap__number_object',
       'NumberObject'):
          'QV4.Heap.NumberObject',
      ('_q_v4__heap__object', 'Object'): 'QV4.Heap.Object',
      ('_q_v4__heap__object_ctor', 'ObjectCtor'): 'QV4.Heap.ObjectCtor',
      ('_q_v4__heap__object_data', 'ObjectData'): 'QV4.Heap.ObjectData',
      ('_q_v4__heap__object_offset_struct',
       'ObjectOffsetStruct'):
          'QV4.Heap.ObjectOffsetStruct',
      ('_q_v4__heap__object_size_struct',
       'ObjectSizeStruct'):
          'QV4.Heap.ObjectSizeStruct',
      ('_q_v4__heap__promise_capability',
       'PromiseCapability'):
          'QV4.Heap.PromiseCapability',
      ('_q_v4__heap__promise_capability_data',
       'PromiseCapabilityData'):
          'QV4.Heap.PromiseCapabilityData',
      ('_q_v4__heap__promise_capability_offset_struct',
       'PromiseCapabilityOffsetStruct'):
          'QV4.Heap.PromiseCapabilityOffsetStruct',
      ('_q_v4__heap__promise_capability_size_struct',
       'PromiseCapabilitySizeStruct'):
          'QV4.Heap.PromiseCapabilitySizeStruct',
      ('_q_v4__heap__promise_ctor', 'PromiseCtor'): 'QV4.Heap.PromiseCtor',
      ('_q_v4__heap__promise_execution_state',
       'PromiseExecutionState'):
          'QV4.Heap.PromiseExecutionState',
      ('_q_v4__heap__promise_execution_state_data',
       'PromiseExecutionStateData'):
          'QV4.Heap.PromiseExecutionStateData',
      ('_q_v4__heap__promise_execution_state_offset_struct',
       'PromiseExecutionStateOffsetStruct'):
          'QV4.Heap.PromiseExecutionStateOffsetStruct',
      ('_q_v4__heap__promise_execution_state_size_struct',
       'PromiseExecutionStateSizeStruct'):
          'QV4.Heap.PromiseExecutionStateSizeStruct',
      ('_q_v4__heap__promise_object',
       'PromiseObject'):
          'QV4.Heap.PromiseObject',
      ('_q_v4__heap__promise_object_data',
       'PromiseObjectData'):
          'QV4.Heap.PromiseObjectData',
      ('_q_v4__heap__promise_object_offset_struct',
       'PromiseObjectOffsetStruct'):
          'QV4.Heap.PromiseObjectOffsetStruct',
      ('_q_v4__heap__promise_object_size_struct',
       'PromiseObjectSizeStruct'):
          'QV4.Heap.PromiseObjectSizeStruct',
      ('_q_v4__heap__promise_reaction',
       'PromiseReaction'):
          'QV4.Heap.PromiseReaction',
      ('_q_v4__heap__promise_reaction_data',
       'PromiseReactionData'):
          'QV4.Heap.PromiseReactionData',
      ('_q_v4__heap__promise_reaction_offset_struct',
       'PromiseReactionOffsetStruct'):
          'QV4.Heap.PromiseReactionOffsetStruct',
      ('_q_v4__heap__promise_reaction_size_struct',
       'PromiseReactionSizeStruct'):
          'QV4.Heap.PromiseReactionSizeStruct',
      ('_q_v4__heap__proxy', 'Proxy'): 'QV4.Heap.Proxy',
      ('_q_v4__heap__proxy_constructor_object',
       'ProxyConstructorObject'):
          'QV4.Heap.ProxyConstructorObject',
      ('_q_v4__heap__proxy_data', 'ProxyData'): 'QV4.Heap.ProxyData',
      ('_q_v4__heap__proxy_function_object',
       'ProxyFunctionObject'):
          'QV4.Heap.ProxyFunctionObject',
      ('_q_v4__heap__proxy_object', 'ProxyObject'): 'QV4.Heap.ProxyObject',
      ('_q_v4__heap__proxy_object_data',
       'ProxyObjectData'):
          'QV4.Heap.ProxyObjectData',
      ('_q_v4__heap__proxy_object_offset_struct',
       'ProxyObjectOffsetStruct'):
          'QV4.Heap.ProxyObjectOffsetStruct',
      ('_q_v4__heap__proxy_object_size_struct',
       'ProxyObjectSizeStruct'):
          'QV4.Heap.ProxyObjectSizeStruct',
      ('_q_v4__heap__proxy_offset_struct',
       'ProxyOffsetStruct'):
          'QV4.Heap.ProxyOffsetStruct',
      ('_q_v4__heap__proxy_size_struct',
       'ProxySizeStruct'):
          'QV4.Heap.ProxySizeStruct',
      ('_q_v4__heap__q_meta_object_wrapper',
       'QMetaObjectWrapper'):
          'QV4.Heap.QMetaObjectWrapper',
      ('_q_v4__heap__q_object_method',
       'QObjectMethod'):
          'QV4.Heap.QObjectMethod',
      ('_q_v4__heap__q_object_method_data',
       'QObjectMethodData'):
          'QV4.Heap.QObjectMethodData',
      ('_q_v4__heap__q_object_method_offset_struct',
       'QObjectMethodOffsetStruct'):
          'QV4.Heap.QObjectMethodOffsetStruct',
      ('_q_v4__heap__q_object_method_size_struct',
       'QObjectMethodSizeStruct'):
          'QV4.Heap.QObjectMethodSizeStruct',
      ('_q_v4__heap__q_object_wrapper',
       'QObjectWrapper'):
          'QV4.Heap.QObjectWrapper',
      ('_q_v4__heap__q_qml_binding_function',
       'QQmlBindingFunction'):
          'QV4.Heap.QQmlBindingFunction',
      ('_q_v4__heap__q_qml_binding_function_data',
       'QQmlBindingFunctionData'):
          'QV4.Heap.QQmlBindingFunctionData',
      ('_q_v4__heap__q_qml_binding_function_offset_struct',
       'QQmlBindingFunctionOffsetStruct'):
          'QV4.Heap.QQmlBindingFunctionOffsetStruct',
      ('_q_v4__heap__q_qml_binding_function_size_struct',
       'QQmlBindingFunctionSizeStruct'):
          'QV4.Heap.QQmlBindingFunctionSizeStruct',
      ('_q_v4__heap__q_qml_context_wrapper',
       'QQmlContextWrapper'):
          'QV4.Heap.QQmlContextWrapper',
      ('_q_v4__heap__q_qml_context_wrapper_data',
       'QQmlContextWrapperData'):
          'QV4.Heap.QQmlContextWrapperData',
      ('_q_v4__heap__q_qml_context_wrapper_offset_struct',
       'QQmlContextWrapperOffsetStruct'):
          'QV4.Heap.QQmlContextWrapperOffsetStruct',
      ('_q_v4__heap__q_qml_context_wrapper_size_struct',
       'QQmlContextWrapperSizeStruct'):
          'QV4.Heap.QQmlContextWrapperSizeStruct',
      ('_q_v4__heap__q_qml_enum_wrapper',
       'QQmlEnumWrapper'):
          'QV4.Heap.QQmlEnumWrapper',
      ('_q_v4__heap__q_qml_type_wrapper',
       'QQmlTypeWrapper'):
          'QV4.Heap.QQmlTypeWrapper',
      ('_q_v4__heap__q_qml_value_type_wrapper',
       'QQmlValueTypeWrapper'):
          'QV4.Heap.QQmlValueTypeWrapper',
      ('_q_v4__heap__q_qml_value_type_wrapper_data',
       'QQmlValueTypeWrapperData'):
          'QV4.Heap.QQmlValueTypeWrapperData',
      ('_q_v4__heap__q_qml_value_type_wrapper_offset_struct',
       'QQmlValueTypeWrapperOffsetStruct'):
          'QV4.Heap.QQmlValueTypeWrapperOffsetStruct',
      ('_q_v4__heap__q_qml_value_type_wrapper_size_struct',
       'QQmlValueTypeWrapperSizeStruct'):
          'QV4.Heap.QQmlValueTypeWrapperSizeStruct',
      ('_q_v4__heap__qml_context', 'QmlContext'): 'QV4.Heap.QmlContext',
      ('_q_v4__heap__qml_context_data',
       'QmlContextData'):
          'QV4.Heap.QmlContextData',
      ('_q_v4__heap__qml_context_offset_struct',
       'QmlContextOffsetStruct'):
          'QV4.Heap.QmlContextOffsetStruct',
      ('_q_v4__heap__qml_context_size_struct',
       'QmlContextSizeStruct'):
          'QV4.Heap.QmlContextSizeStruct',
      ('_q_v4__heap__qml_list_wrapper',
       'QmlListWrapper'):
          'QV4.Heap.QmlListWrapper',
      ('_q_v4__heap__qml_signal_handler',
       'QmlSignalHandler'):
          'QV4.Heap.QmlSignalHandler',
      ('_q_v4__heap__range_error_ctor',
       'RangeErrorCtor'):
          'QV4.Heap.RangeErrorCtor',
      ('_q_v4__heap__range_error_object',
       'RangeErrorObject'):
          'QV4.Heap.RangeErrorObject',
      ('_q_v4__heap__reference_error_ctor',
       'ReferenceErrorCtor'):
          'QV4.Heap.ReferenceErrorCtor',
      ('_q_v4__heap__reference_error_object',
       'ReferenceErrorObject'):
          'QV4.Heap.ReferenceErrorObject',
      ('_q_v4__heap__reference_object',
       'ReferenceObject'):
          'QV4.Heap.ReferenceObject',
      ('_q_v4__heap__reference_object_data',
       'ReferenceObjectData'):
          'QV4.Heap.ReferenceObjectData',
      ('_q_v4__heap__reference_object_endpoint',
       'ReferenceObjectEndpoint'):
          'QV4.Heap.ReferenceObjectEndpoint',
      ('_q_v4__heap__reference_object_offset_struct',
       'ReferenceObjectOffsetStruct'):
          'QV4.Heap.ReferenceObjectOffsetStruct',
      ('_q_v4__heap__reference_object_size_struct',
       'ReferenceObjectSizeStruct'):
          'QV4.Heap.ReferenceObjectSizeStruct',
      ('_q_v4__heap__reflect', 'Reflect'): 'QV4.Heap.Reflect',
      ('_q_v4__heap__reg_exp_ctor', 'RegExpCtor'): 'QV4.Heap.RegExpCtor',
      ('_q_v4__heap__reg_exp_ctor_data',
       'RegExpCtorData'):
          'QV4.Heap.RegExpCtorData',
      ('_q_v4__heap__reg_exp_ctor_offset_struct',
       'RegExpCtorOffsetStruct'):
          'QV4.Heap.RegExpCtorOffsetStruct',
      ('_q_v4__heap__reg_exp_ctor_size_struct',
       'RegExpCtorSizeStruct'):
          'QV4.Heap.RegExpCtorSizeStruct',
      ('_q_v4__heap__reg_exp_object',
       'RegExpObject'):
          'QV4.Heap.RegExpObject',
      ('_q_v4__heap__reg_exp_object_data',
       'RegExpObjectData'):
          'QV4.Heap.RegExpObjectData',
      ('_q_v4__heap__reg_exp_object_offset_struct',
       'RegExpObjectOffsetStruct'):
          'QV4.Heap.RegExpObjectOffsetStruct',
      ('_q_v4__heap__reg_exp_object_size_struct',
       'RegExpObjectSizeStruct'):
          'QV4.Heap.RegExpObjectSizeStruct',
      ('_q_v4__heap__reject_wrapper',
       'RejectWrapper'):
          'QV4.Heap.RejectWrapper',
      ('_q_v4__heap__reject_wrapper_data',
       'RejectWrapperData'):
          'QV4.Heap.RejectWrapperData',
      ('_q_v4__heap__reject_wrapper_offset_struct',
       'RejectWrapperOffsetStruct'):
          'QV4.Heap.RejectWrapperOffsetStruct',
      ('_q_v4__heap__reject_wrapper_size_struct',
       'RejectWrapperSizeStruct'):
          'QV4.Heap.RejectWrapperSizeStruct',
      ('_q_v4__heap__resolve_element_wrapper',
       'ResolveElementWrapper'):
          'QV4.Heap.ResolveElementWrapper',
      ('_q_v4__heap__resolve_element_wrapper_data',
       'ResolveElementWrapperData'):
          'QV4.Heap.ResolveElementWrapperData',
      ('_q_v4__heap__resolve_element_wrapper_offset_struct',
       'ResolveElementWrapperOffsetStruct'):
          'QV4.Heap.ResolveElementWrapperOffsetStruct',
      ('_q_v4__heap__resolve_element_wrapper_size_struct',
       'ResolveElementWrapperSizeStruct'):
          'QV4.Heap.ResolveElementWrapperSizeStruct',
      ('_q_v4__heap__resolve_wrapper',
       'ResolveWrapper'):
          'QV4.Heap.ResolveWrapper',
      ('_q_v4__heap__resolve_wrapper_data',
       'ResolveWrapperData'):
          'QV4.Heap.ResolveWrapperData',
      ('_q_v4__heap__resolve_wrapper_offset_struct',
       'ResolveWrapperOffsetStruct'):
          'QV4.Heap.ResolveWrapperOffsetStruct',
      ('_q_v4__heap__resolve_wrapper_size_struct',
       'ResolveWrapperSizeStruct'):
          'QV4.Heap.ResolveWrapperSizeStruct',
      ('_q_v4__heap__script_function',
       'ScriptFunction'):
          'QV4.Heap.ScriptFunction',
      ('_q_v4__heap__script_function_data',
       'ScriptFunctionData'):
          'QV4.Heap.ScriptFunctionData',
      ('_q_v4__heap__script_function_offset_struct',
       'ScriptFunctionOffsetStruct'):
          'QV4.Heap.ScriptFunctionOffsetStruct',
      ('_q_v4__heap__script_function_size_struct',
       'ScriptFunctionSizeStruct'):
          'QV4.Heap.ScriptFunctionSizeStruct',
      ('_q_v4__heap__sequence', 'Sequence'): 'QV4.Heap.Sequence',
      ('_q_v4__heap__set_ctor', 'SetCtor'): 'QV4.Heap.SetCtor',
      ('_q_v4__heap__set_iterator_object',
       'SetIteratorObject'):
          'QV4.Heap.SetIteratorObject',
      ('_q_v4__heap__set_iterator_object_data',
       'SetIteratorObjectData'):
          'QV4.Heap.SetIteratorObjectData',
      ('_q_v4__heap__set_iterator_object_offset_struct',
       'SetIteratorObjectOffsetStruct'):
          'QV4.Heap.SetIteratorObjectOffsetStruct',
      ('_q_v4__heap__set_iterator_object_size_struct',
       'SetIteratorObjectSizeStruct'):
          'QV4.Heap.SetIteratorObjectSizeStruct',
      ('_q_v4__heap__set_object', 'SetObject'): 'QV4.Heap.SetObject',
      ('_q_v4__heap__shared_array_buffer',
       'SharedArrayBuffer'):
          'QV4.Heap.SharedArrayBuffer',
      ('_q_v4__heap__shared_array_buffer_ctor',
       'SharedArrayBufferCtor'):
          'QV4.Heap.SharedArrayBufferCtor',
      ('_q_v4__heap__simple_array_data',
       'SimpleArrayData'):
          'QV4.Heap.SimpleArrayData',
      ('_q_v4__heap__sparse_array_data',
       'SparseArrayData'):
          'QV4.Heap.SparseArrayData',
      ('_q_v4__heap__strict_arguments_object',
       'StrictArgumentsObject'):
          'QV4.Heap.StrictArgumentsObject',
      ('_q_v4__heap__strict_arguments_object_data',
       'StrictArgumentsObjectData'):
          'QV4.Heap.StrictArgumentsObjectData',
      ('_q_v4__heap__strict_arguments_object_offset_struct',
       'StrictArgumentsObjectOffsetStruct'):
          'QV4.Heap.StrictArgumentsObjectOffsetStruct',
      ('_q_v4__heap__strict_arguments_object_size_struct',
       'StrictArgumentsObjectSizeStruct'):
          'QV4.Heap.StrictArgumentsObjectSizeStruct',
      ('_q_v4__heap__string', 'String'): 'QV4.Heap.String',
      ('_q_v4__heap__string_ctor', 'StringCtor'): 'QV4.Heap.StringCtor',
      ('_q_v4__heap__string_iterator_object',
       'StringIteratorObject'):
          'QV4.Heap.StringIteratorObject',
      ('_q_v4__heap__string_iterator_object_data',
       'StringIteratorObjectData'):
          'QV4.Heap.StringIteratorObjectData',
      ('_q_v4__heap__string_iterator_object_offset_struct',
       'StringIteratorObjectOffsetStruct'):
          'QV4.Heap.StringIteratorObjectOffsetStruct',
      ('_q_v4__heap__string_iterator_object_size_struct',
       'StringIteratorObjectSizeStruct'):
          'QV4.Heap.StringIteratorObjectSizeStruct',
      ('_q_v4__heap__string_object',
       'StringObject'):
          'QV4.Heap.StringObject',
      ('_q_v4__heap__string_object_data',
       'StringObjectData'):
          'QV4.Heap.StringObjectData',
      ('_q_v4__heap__string_object_offset_struct',
       'StringObjectOffsetStruct'):
          'QV4.Heap.StringObjectOffsetStruct',
      ('_q_v4__heap__string_object_size_struct',
       'StringObjectSizeStruct'):
          'QV4.Heap.StringObjectSizeStruct',
      ('_q_v4__heap__string_or_symbol',
       'StringOrSymbol'):
          'QV4.Heap.StringOrSymbol',
      ('_q_v4__heap__symbol', 'Symbol'): 'QV4.Heap.Symbol',
      ('_q_v4__heap__symbol_ctor', 'SymbolCtor'): 'QV4.Heap.SymbolCtor',
      ('_q_v4__heap__symbol_object',
       'SymbolObject'):
          'QV4.Heap.SymbolObject',
      ('_q_v4__heap__symbol_object_data',
       'SymbolObjectData'):
          'QV4.Heap.SymbolObjectData',
      ('_q_v4__heap__symbol_object_offset_struct',
       'SymbolObjectOffsetStruct'):
          'QV4.Heap.SymbolObjectOffsetStruct',
      ('_q_v4__heap__symbol_object_size_struct',
       'SymbolObjectSizeStruct'):
          'QV4.Heap.SymbolObjectSizeStruct',
      ('_q_v4__heap__syntax_error_ctor',
       'SyntaxErrorCtor'):
          'QV4.Heap.SyntaxErrorCtor',
      ('_q_v4__heap__syntax_error_object',
       'SyntaxErrorObject'):
          'QV4.Heap.SyntaxErrorObject',
      ('_q_v4__heap__type_error_ctor',
       'TypeErrorCtor'):
          'QV4.Heap.TypeErrorCtor',
      ('_q_v4__heap__type_error_object',
       'TypeErrorObject'):
          'QV4.Heap.TypeErrorObject',
      ('_q_v4__heap__typed_array', 'TypedArray'): 'QV4.Heap.TypedArray',
      ('_q_v4__heap__typed_array_ctor',
       'TypedArrayCtor'):
          'QV4.Heap.TypedArrayCtor',
      ('_q_v4__heap__typed_array_data',
       'TypedArrayData'):
          'QV4.Heap.TypedArrayData',
      ('_q_v4__heap__typed_array_offset_struct',
       'TypedArrayOffsetStruct'):
          'QV4.Heap.TypedArrayOffsetStruct',
      ('_q_v4__heap__typed_array_prototype',
       'TypedArrayPrototype'):
          'QV4.Heap.TypedArrayPrototype',
      ('_q_v4__heap__typed_array_size_struct',
       'TypedArraySizeStruct'):
          'QV4.Heap.TypedArraySizeStruct',
      ('_q_v4__heap__u_r_i_error_ctor',
       'URIErrorCtor'):
          'QV4.Heap.URIErrorCtor',
      ('_q_v4__heap__u_r_i_error_object',
       'URIErrorObject'):
          'QV4.Heap.URIErrorObject',
      ('_q_v4__heap__url_ctor', 'UrlCtor'): 'QV4.Heap.UrlCtor',
      ('_q_v4__heap__url_object', 'UrlObject'): 'QV4.Heap.UrlObject',
      ('_q_v4__heap__url_object_data',
       'UrlObjectData'):
          'QV4.Heap.UrlObjectData',
      ('_q_v4__heap__url_object_offset_struct',
       'UrlObjectOffsetStruct'):
          'QV4.Heap.UrlObjectOffsetStruct',
      ('_q_v4__heap__url_object_size_struct',
       'UrlObjectSizeStruct'):
          'QV4.Heap.UrlObjectSizeStruct',
      ('_q_v4__heap__url_search_params_ctor',
       'UrlSearchParamsCtor'):
          'QV4.Heap.UrlSearchParamsCtor',
      ('_q_v4__heap__url_search_params_object',
       'UrlSearchParamsObject'):
          'QV4.Heap.UrlSearchParamsObject',
      ('_q_v4__heap__url_search_params_object_data',
       'UrlSearchParamsObjectData'):
          'QV4.Heap.UrlSearchParamsObjectData',
      ('_q_v4__heap__url_search_params_object_offset_struct',
       'UrlSearchParamsObjectOffsetStruct'):
          'QV4.Heap.UrlSearchParamsObjectOffsetStruct',
      ('_q_v4__heap__url_search_params_object_size_struct',
       'UrlSearchParamsObjectSizeStruct'):
          'QV4.Heap.UrlSearchParamsObjectSizeStruct',
      ('_q_v4__heap__variant_association_object',
       'VariantAssociationObject'):
          'QV4.Heap.VariantAssociationObject',
      ('_q_v4__heap__variant_association_object_data',
       'VariantAssociationObjectData'):
          'QV4.Heap.VariantAssociationObjectData',
      ('_q_v4__heap__variant_association_object_offset_struct',
       'VariantAssociationObjectOffsetStruct'):
          'QV4.Heap.VariantAssociationObjectOffsetStruct',
      ('_q_v4__heap__variant_association_object_size_struct',
       'VariantAssociationObjectSizeStruct'):
          'QV4.Heap.VariantAssociationObjectSizeStruct',
      ('_q_v4__heap__variant_object',
       'VariantObject'):
          'QV4.Heap.VariantObject',
      ('_q_v4__heap__weak_map_ctor', 'WeakMapCtor'): 'QV4.Heap.WeakMapCtor',
      ('_q_v4__heap__weak_set_ctor', 'WeakSetCtor'): 'QV4.Heap.WeakSetCtor',
      ('_q_v4__heap_item', 'HeapItem'): 'QV4.HeapItem',
      ('_q_v4__huge_item_allocator',
       'HugeItemAllocator'):
          'QV4.HugeItemAllocator',
      ('_q_v4__huge_item_allocator',
       'HugeItemAllocator.HugeChunk'):
          'QV4.HugeItemAllocator.HugeChunk',
      ('_q_v4__identifier_hash', 'IdentifierHash'): 'QV4.IdentifierHash',
      ('_q_v4__identifier_hash_data',
       'IdentifierHashData'):
          'QV4.IdentifierHashData',
      ('_q_v4__identifier_hash_entry',
       'IdentifierHashEntry'):
          'QV4.IdentifierHashEntry',
      ('_q_v4__identifier_table', 'IdentifierTable'): 'QV4.IdentifierTable',
      ('_q_v4__indexed_builtin_function',
       'IndexedBuiltinFunction'):
          'QV4.IndexedBuiltinFunction',
      ('_q_v4__internal_class', 'InternalClass'): 'QV4.InternalClass',
      ('_q_v4__internal_class_entry',
       'InternalClassEntry'):
          'QV4.InternalClassEntry',
      ('_q_v4__internal_class_transition',
       'InternalClassTransition'):
          'QV4.InternalClassTransition',
      ('_q_v4__intrinsic_typed_array_ctor',
       'IntrinsicTypedArrayCtor'):
          'QV4.IntrinsicTypedArrayCtor',
      ('_q_v4__intrinsic_typed_array_prototype',
       'IntrinsicTypedArrayPrototype'):
          'QV4.IntrinsicTypedArrayPrototype',
      ('_q_v4__iterator_prototype',
       'IteratorPrototype'):
          'QV4.IteratorPrototype',
      ('_q_v4__j_i_t__baseline_assembler',
       'BaselineAssembler'):
          'QV4.JIT.BaselineAssembler',
      ('_q_v4__j_i_t__baseline_j_i_t', 'BaselineJIT'): 'QV4.JIT.BaselineJIT',
      ('_q_v4__j_s_call_arguments',
       'JSCallArguments'):
          'QV4.JSCallArguments',
      ('_q_v4__j_s_call_data', 'JSCallData'): 'QV4.JSCallData',
      ('_q_v4__j_s_types_stack_frame',
       'JSTypesStackFrame'):
          'QV4.JSTypesStackFrame',
      ('_q_v4__java_script_function_object',
       'JavaScriptFunctionObject'):
          'QV4.JavaScriptFunctionObject',
      ('_q_v4__json_object', 'JsonObject'): 'QV4.JsonObject',
      ('_q_v4__json_parser', 'JsonParser'): 'QV4.JsonParser',
      ('_q_v4__lookup', 'Lookup'): 'QV4.Lookup',
      ('_q_v4__managed', 'Managed'): 'QV4.Managed',
      ('_q_v4__map_ctor', 'MapCtor'): 'QV4.MapCtor',
      ('_q_v4__map_iterator_object',
       'MapIteratorObject'):
          'QV4.MapIteratorObject',
      ('_q_v4__map_iterator_prototype',
       'MapIteratorPrototype'):
          'QV4.MapIteratorPrototype',
      ('_q_v4__map_object', 'MapObject'): 'QV4.MapObject',
      ('_q_v4__map_prototype', 'MapPrototype'): 'QV4.MapPrototype',
      ('_q_v4__mark_stack', 'MarkStack'): 'QV4.MarkStack',
      ('_q_v4__math_object', 'MathObject'): 'QV4.MathObject',
      ('_q_v4__member_data', 'MemberData'): 'QV4.MemberData',
      ('_q_v4__member_function', 'MemberFunction'): 'QV4.MemberFunction',
      ('_q_v4__member_generator_function',
       'MemberGeneratorFunction'):
          'QV4.MemberGeneratorFunction',
      ('_q_v4__memory_manager', 'MemoryManager'): 'QV4.MemoryManager',
      ('_q_v4__memory_manager',
       'MemoryManager.CollectorStatistics'):
          'QV4.MemoryManager.CollectorStatistics',
      ('_q_v4__memory_manager',
       'MemoryManager.ObjectsForCompilationUnit'):
          'QV4.MemoryManager.ObjectsForCompilationUnit',
      ('_q_v4__memory_manager',
       'MemoryManager.Statistics'):
          'QV4.MemoryManager.Statistics',
      ('_q_v4__meta_types_stack_frame',
       'MetaTypesStackFrame'):
          'QV4.MetaTypesStackFrame',
      ('_q_v4__module', 'Module'): 'QV4.Module',
      ('_q_v4__moth__byte_code_handler',
       'ByteCodeHandler'):
          'QV4.Moth.ByteCodeHandler',
      ('_q_v4__moth__bytecode_generator',
       'BytecodeGenerator'):
          'QV4.Moth.BytecodeGenerator',
      ('_q_v4__moth__bytecode_generator',
       'BytecodeGenerator.ExceptionHandler'):
          'QV4.Moth.BytecodeGenerator.ExceptionHandler',
      ('_q_v4__moth__bytecode_generator',
       'BytecodeGenerator.I'):
          'QV4.Moth.BytecodeGenerator.I',
      ('_q_v4__moth__bytecode_generator',
       'BytecodeGenerator.Jump'):
          'QV4.Moth.BytecodeGenerator.Jump',
      ('_q_v4__moth__bytecode_generator',
       'BytecodeGenerator.Label'):
          'QV4.Moth.BytecodeGenerator.Label',
      ('_q_v4__moth__bytecode_generator',
       'BytecodeGenerator.LabelInfo'):
          'QV4.Moth.BytecodeGenerator.LabelInfo',
      ('_q_v4__moth__instr', 'Instr'): 'QV4.Moth.Instr',
      ('_q_v4__moth__instr', 'Instr.instr_Add'): 'QV4.Moth.Instr.instr_Add',
      ('_q_v4__moth__instr', 'Instr.instr_As'): 'QV4.Moth.Instr.instr_As',
      ('_q_v4__moth__instr',
       'Instr.instr_BitAnd'):
          'QV4.Moth.Instr.instr_BitAnd',
      ('_q_v4__moth__instr',
       'Instr.instr_BitAndConst'):
          'QV4.Moth.Instr.instr_BitAndConst',
      ('_q_v4__moth__instr',
       'Instr.instr_BitOr'):
          'QV4.Moth.Instr.instr_BitOr',
      ('_q_v4__moth__instr',
       'Instr.instr_BitOrConst'):
          'QV4.Moth.Instr.instr_BitOrConst',
      ('_q_v4__moth__instr',
       'Instr.instr_BitXor'):
          'QV4.Moth.Instr.instr_BitXor',
      ('_q_v4__moth__instr',
       'Instr.instr_BitXorConst'):
          'QV4.Moth.Instr.instr_BitXorConst',
      ('_q_v4__moth__instr',
       'Instr.instr_CallGlobalLookup'):
          'QV4.Moth.Instr.instr_CallGlobalLookup',
      ('_q_v4__moth__instr',
       'Instr.instr_CallName'):
          'QV4.Moth.Instr.instr_CallName',
      ('_q_v4__moth__instr',
       'Instr.instr_CallPossiblyDirectEval'):
          'QV4.Moth.Instr.instr_CallPossiblyDirectEval',
      ('_q_v4__moth__instr',
       'Instr.instr_CallProperty'):
          'QV4.Moth.Instr.instr_CallProperty',
      ('_q_v4__moth__instr',
       'Instr.instr_CallPropertyLookup'):
          'QV4.Moth.Instr.instr_CallPropertyLookup',
      ('_q_v4__moth__instr',
       'Instr.instr_CallQmlContextPropertyLookup'):
          'QV4.Moth.Instr.instr_CallQmlContextPropertyLookup',
      ('_q_v4__moth__instr',
       'Instr.instr_CallValue'):
          'QV4.Moth.Instr.instr_CallValue',
      ('_q_v4__moth__instr',
       'Instr.instr_CallWithReceiver'):
          'QV4.Moth.Instr.instr_CallWithReceiver',
      ('_q_v4__moth__instr',
       'Instr.instr_CallWithSpread'):
          'QV4.Moth.Instr.instr_CallWithSpread',
      ('_q_v4__moth__instr',
       'Instr.instr_CheckException'):
          'QV4.Moth.Instr.instr_CheckException',
      ('_q_v4__moth__instr',
       'Instr.instr_CloneBlockContext'):
          'QV4.Moth.Instr.instr_CloneBlockContext',
      ('_q_v4__moth__instr',
       'Instr.instr_CmpEq'):
          'QV4.Moth.Instr.instr_CmpEq',
      ('_q_v4__moth__instr',
       'Instr.instr_CmpEqInt'):
          'QV4.Moth.Instr.instr_CmpEqInt',
      ('_q_v4__moth__instr',
       'Instr.instr_CmpEqNull'):
          'QV4.Moth.Instr.instr_CmpEqNull',
      ('_q_v4__moth__instr',
       'Instr.instr_CmpGe'):
          'QV4.Moth.Instr.instr_CmpGe',
      ('_q_v4__moth__instr',
       'Instr.instr_CmpGt'):
          'QV4.Moth.Instr.instr_CmpGt',
      ('_q_v4__moth__instr',
       'Instr.instr_CmpIn'):
          'QV4.Moth.Instr.instr_CmpIn',
      ('_q_v4__moth__instr',
       'Instr.instr_CmpInstanceOf'):
          'QV4.Moth.Instr.instr_CmpInstanceOf',
      ('_q_v4__moth__instr',
       'Instr.instr_CmpLe'):
          'QV4.Moth.Instr.instr_CmpLe',
      ('_q_v4__moth__instr',
       'Instr.instr_CmpLt'):
          'QV4.Moth.Instr.instr_CmpLt',
      ('_q_v4__moth__instr',
       'Instr.instr_CmpNe'):
          'QV4.Moth.Instr.instr_CmpNe',
      ('_q_v4__moth__instr',
       'Instr.instr_CmpNeInt'):
          'QV4.Moth.Instr.instr_CmpNeInt',
      ('_q_v4__moth__instr',
       'Instr.instr_CmpNeNull'):
          'QV4.Moth.Instr.instr_CmpNeNull',
      ('_q_v4__moth__instr',
       'Instr.instr_CmpStrictEqual'):
          'QV4.Moth.Instr.instr_CmpStrictEqual',
      ('_q_v4__moth__instr',
       'Instr.instr_CmpStrictNotEqual'):
          'QV4.Moth.Instr.instr_CmpStrictNotEqual',
      ('_q_v4__moth__instr',
       'Instr.instr_Construct'):
          'QV4.Moth.Instr.instr_Construct',
      ('_q_v4__moth__instr',
       'Instr.instr_ConstructWithSpread'):
          'QV4.Moth.Instr.instr_ConstructWithSpread',
      ('_q_v4__moth__instr',
       'Instr.instr_ConvertThisToObject'):
          'QV4.Moth.Instr.instr_ConvertThisToObject',
      ('_q_v4__moth__instr',
       'Instr.instr_CreateCallContext'):
          'QV4.Moth.Instr.instr_CreateCallContext',
      ('_q_v4__moth__instr',
       'Instr.instr_CreateClass'):
          'QV4.Moth.Instr.instr_CreateClass',
      ('_q_v4__moth__instr',
       'Instr.instr_CreateMappedArgumentsObject'):
          'QV4.Moth.Instr.instr_CreateMappedArgumentsObject',
      ('_q_v4__moth__instr',
       'Instr.instr_CreateRestParameter'):
          'QV4.Moth.Instr.instr_CreateRestParameter',
      ('_q_v4__moth__instr',
       'Instr.instr_CreateUnmappedArgumentsObject'):
          'QV4.Moth.Instr.instr_CreateUnmappedArgumentsObject',
      ('_q_v4__moth__instr',
       'Instr.instr_DeadTemporalZoneCheck'):
          'QV4.Moth.Instr.instr_DeadTemporalZoneCheck',
      ('_q_v4__moth__instr',
       'Instr.instr_Debug'):
          'QV4.Moth.Instr.instr_Debug',
      ('_q_v4__moth__instr',
       'Instr.instr_DeclareVar'):
          'QV4.Moth.Instr.instr_DeclareVar',
      ('_q_v4__moth__instr',
       'Instr.instr_Decrement'):
          'QV4.Moth.Instr.instr_Decrement',
      ('_q_v4__moth__instr',
       'Instr.instr_DefineArray'):
          'QV4.Moth.Instr.instr_DefineArray',
      ('_q_v4__moth__instr',
       'Instr.instr_DefineObjectLiteral'):
          'QV4.Moth.Instr.instr_DefineObjectLiteral',
      ('_q_v4__moth__instr',
       'Instr.instr_DeleteName'):
          'QV4.Moth.Instr.instr_DeleteName',
      ('_q_v4__moth__instr',
       'Instr.instr_DeleteProperty'):
          'QV4.Moth.Instr.instr_DeleteProperty',
      ('_q_v4__moth__instr',
       'Instr.instr_DestructureRestElement'):
          'QV4.Moth.Instr.instr_DestructureRestElement',
      ('_q_v4__moth__instr', 'Instr.instr_Div'): 'QV4.Moth.Instr.instr_Div',
      ('_q_v4__moth__instr', 'Instr.instr_Exp'): 'QV4.Moth.Instr.instr_Exp',
      ('_q_v4__moth__instr',
       'Instr.instr_GetException'):
          'QV4.Moth.Instr.instr_GetException',
      ('_q_v4__moth__instr',
       'Instr.instr_GetIterator'):
          'QV4.Moth.Instr.instr_GetIterator',
      ('_q_v4__moth__instr',
       'Instr.instr_GetLookup'):
          'QV4.Moth.Instr.instr_GetLookup',
      ('_q_v4__moth__instr',
       'Instr.instr_GetOptionalLookup'):
          'QV4.Moth.Instr.instr_GetOptionalLookup',
      ('_q_v4__moth__instr',
       'Instr.instr_GetTemplateObject'):
          'QV4.Moth.Instr.instr_GetTemplateObject',
      ('_q_v4__moth__instr',
       'Instr.instr_Increment'):
          'QV4.Moth.Instr.instr_Increment',
      ('_q_v4__moth__instr',
       'Instr.instr_InitializeBlockDeadTemporalZone'):
          'QV4.Moth.Instr.instr_InitializeBlockDeadTemporalZone',
      ('_q_v4__moth__instr',
       'Instr.instr_IteratorClose'):
          'QV4.Moth.Instr.instr_IteratorClose',
      ('_q_v4__moth__instr',
       'Instr.instr_IteratorNext'):
          'QV4.Moth.Instr.instr_IteratorNext',
      ('_q_v4__moth__instr',
       'Instr.instr_IteratorNextForYieldStar'):
          'QV4.Moth.Instr.instr_IteratorNextForYieldStar',
      ('_q_v4__moth__instr',
       'Instr.instr_Jump'):
          'QV4.Moth.Instr.instr_Jump',
      ('_q_v4__moth__instr',
       'Instr.instr_JumpFalse'):
          'QV4.Moth.Instr.instr_JumpFalse',
      ('_q_v4__moth__instr',
       'Instr.instr_JumpNoException'):
          'QV4.Moth.Instr.instr_JumpNoException',
      ('_q_v4__moth__instr',
       'Instr.instr_JumpNotUndefined'):
          'QV4.Moth.Instr.instr_JumpNotUndefined',
      ('_q_v4__moth__instr',
       'Instr.instr_JumpTrue'):
          'QV4.Moth.Instr.instr_JumpTrue',
      ('_q_v4__moth__instr',
       'Instr.instr_LoadClosure'):
          'QV4.Moth.Instr.instr_LoadClosure',
      ('_q_v4__moth__instr',
       'Instr.instr_LoadConst'):
          'QV4.Moth.Instr.instr_LoadConst',
      ('_q_v4__moth__instr',
       'Instr.instr_LoadElement'):
          'QV4.Moth.Instr.instr_LoadElement',
      ('_q_v4__moth__instr',
       'Instr.instr_LoadFalse'):
          'QV4.Moth.Instr.instr_LoadFalse',
      ('_q_v4__moth__instr',
       'Instr.instr_LoadGlobalLookup'):
          'QV4.Moth.Instr.instr_LoadGlobalLookup',
      ('_q_v4__moth__instr',
       'Instr.instr_LoadImport'):
          'QV4.Moth.Instr.instr_LoadImport',
      ('_q_v4__moth__instr',
       'Instr.instr_LoadInt'):
          'QV4.Moth.Instr.instr_LoadInt',
      ('_q_v4__moth__instr',
       'Instr.instr_LoadLocal'):
          'QV4.Moth.Instr.instr_LoadLocal',
      ('_q_v4__moth__instr',
       'Instr.instr_LoadName'):
          'QV4.Moth.Instr.instr_LoadName',
      ('_q_v4__moth__instr',
       'Instr.instr_LoadNull'):
          'QV4.Moth.Instr.instr_LoadNull',
      ('_q_v4__moth__instr',
       'Instr.instr_LoadOptionalProperty'):
          'QV4.Moth.Instr.instr_LoadOptionalProperty',
      ('_q_v4__moth__instr',
       'Instr.instr_LoadProperty'):
          'QV4.Moth.Instr.instr_LoadProperty',
      ('_q_v4__moth__instr',
       'Instr.instr_LoadQmlContextPropertyLookup'):
          'QV4.Moth.Instr.instr_LoadQmlContextPropertyLookup',
      ('_q_v4__moth__instr',
       'Instr.instr_LoadReg'):
          'QV4.Moth.Instr.instr_LoadReg',
      ('_q_v4__moth__instr',
       'Instr.instr_LoadRuntimeString'):
          'QV4.Moth.Instr.instr_LoadRuntimeString',
      ('_q_v4__moth__instr',
       'Instr.instr_LoadScopedLocal'):
          'QV4.Moth.Instr.instr_LoadScopedLocal',
      ('_q_v4__moth__instr',
       'Instr.instr_LoadSuperConstructor'):
          'QV4.Moth.Instr.instr_LoadSuperConstructor',
      ('_q_v4__moth__instr',
       'Instr.instr_LoadSuperProperty'):
          'QV4.Moth.Instr.instr_LoadSuperProperty',
      ('_q_v4__moth__instr',
       'Instr.instr_LoadTrue'):
          'QV4.Moth.Instr.instr_LoadTrue',
      ('_q_v4__moth__instr',
       'Instr.instr_LoadUndefined'):
          'QV4.Moth.Instr.instr_LoadUndefined',
      ('_q_v4__moth__instr',
       'Instr.instr_LoadZero'):
          'QV4.Moth.Instr.instr_LoadZero',
      ('_q_v4__moth__instr', 'Instr.instr_Mod'): 'QV4.Moth.Instr.instr_Mod',
      ('_q_v4__moth__instr',
       'Instr.instr_MoveConst'):
          'QV4.Moth.Instr.instr_MoveConst',
      ('_q_v4__moth__instr',
       'Instr.instr_MoveReg'):
          'QV4.Moth.Instr.instr_MoveReg',
      ('_q_v4__moth__instr',
       'Instr.instr_MoveRegExp'):
          'QV4.Moth.Instr.instr_MoveRegExp',
      ('_q_v4__moth__instr', 'Instr.instr_Mul'): 'QV4.Moth.Instr.instr_Mul',
      ('_q_v4__moth__instr', 'Instr.instr_Nop'): 'QV4.Moth.Instr.instr_Nop',
      ('_q_v4__moth__instr',
       'Instr.instr_PopContext'):
          'QV4.Moth.Instr.instr_PopContext',
      ('_q_v4__moth__instr',
       'Instr.instr_PopScriptContext'):
          'QV4.Moth.Instr.instr_PopScriptContext',
      ('_q_v4__moth__instr',
       'Instr.instr_PushBlockContext'):
          'QV4.Moth.Instr.instr_PushBlockContext',
      ('_q_v4__moth__instr',
       'Instr.instr_PushCatchContext'):
          'QV4.Moth.Instr.instr_PushCatchContext',
      ('_q_v4__moth__instr',
       'Instr.instr_PushScriptContext'):
          'QV4.Moth.Instr.instr_PushScriptContext',
      ('_q_v4__moth__instr',
       'Instr.instr_PushWithContext'):
          'QV4.Moth.Instr.instr_PushWithContext',
      ('_q_v4__moth__instr',
       'Instr.instr_Resume'):
          'QV4.Moth.Instr.instr_Resume',
      ('_q_v4__moth__instr', 'Instr.instr_Ret'): 'QV4.Moth.Instr.instr_Ret',
      ('_q_v4__moth__instr',
       'Instr.instr_SetException'):
          'QV4.Moth.Instr.instr_SetException',
      ('_q_v4__moth__instr',
       'Instr.instr_SetLookup'):
          'QV4.Moth.Instr.instr_SetLookup',
      ('_q_v4__moth__instr',
       'Instr.instr_SetUnwindHandler'):
          'QV4.Moth.Instr.instr_SetUnwindHandler',
      ('_q_v4__moth__instr', 'Instr.instr_Shl'): 'QV4.Moth.Instr.instr_Shl',
      ('_q_v4__moth__instr',
       'Instr.instr_ShlConst'):
          'QV4.Moth.Instr.instr_ShlConst',
      ('_q_v4__moth__instr', 'Instr.instr_Shr'): 'QV4.Moth.Instr.instr_Shr',
      ('_q_v4__moth__instr',
       'Instr.instr_ShrConst'):
          'QV4.Moth.Instr.instr_ShrConst',
      ('_q_v4__moth__instr',
       'Instr.instr_StoreElement'):
          'QV4.Moth.Instr.instr_StoreElement',
      ('_q_v4__moth__instr',
       'Instr.instr_StoreLocal'):
          'QV4.Moth.Instr.instr_StoreLocal',
      ('_q_v4__moth__instr',
       'Instr.instr_StoreNameSloppy'):
          'QV4.Moth.Instr.instr_StoreNameSloppy',
      ('_q_v4__moth__instr',
       'Instr.instr_StoreNameStrict'):
          'QV4.Moth.Instr.instr_StoreNameStrict',
      ('_q_v4__moth__instr',
       'Instr.instr_StoreProperty'):
          'QV4.Moth.Instr.instr_StoreProperty',
      ('_q_v4__moth__instr',
       'Instr.instr_StoreReg'):
          'QV4.Moth.Instr.instr_StoreReg',
      ('_q_v4__moth__instr',
       'Instr.instr_StoreScopedLocal'):
          'QV4.Moth.Instr.instr_StoreScopedLocal',
      ('_q_v4__moth__instr',
       'Instr.instr_StoreSuperProperty'):
          'QV4.Moth.Instr.instr_StoreSuperProperty',
      ('_q_v4__moth__instr', 'Instr.instr_Sub'): 'QV4.Moth.Instr.instr_Sub',
      ('_q_v4__moth__instr',
       'Instr.instr_TailCall'):
          'QV4.Moth.Instr.instr_TailCall',
      ('_q_v4__moth__instr',
       'Instr.instr_ThrowException'):
          'QV4.Moth.Instr.instr_ThrowException',
      ('_q_v4__moth__instr',
       'Instr.instr_ThrowOnNullOrUndefined'):
          'QV4.Moth.Instr.instr_ThrowOnNullOrUndefined',
      ('_q_v4__moth__instr',
       'Instr.instr_ToObject'):
          'QV4.Moth.Instr.instr_ToObject',
      ('_q_v4__moth__instr',
       'Instr.instr_TypeofName'):
          'QV4.Moth.Instr.instr_TypeofName',
      ('_q_v4__moth__instr',
       'Instr.instr_TypeofValue'):
          'QV4.Moth.Instr.instr_TypeofValue',
      ('_q_v4__moth__instr',
       'Instr.instr_UCompl'):
          'QV4.Moth.Instr.instr_UCompl',
      ('_q_v4__moth__instr',
       'Instr.instr_UMinus'):
          'QV4.Moth.Instr.instr_UMinus',
      ('_q_v4__moth__instr',
       'Instr.instr_UNot'):
          'QV4.Moth.Instr.instr_UNot',
      ('_q_v4__moth__instr',
       'Instr.instr_UPlus'):
          'QV4.Moth.Instr.instr_UPlus',
      ('_q_v4__moth__instr',
       'Instr.instr_UShr'):
          'QV4.Moth.Instr.instr_UShr',
      ('_q_v4__moth__instr',
       'Instr.instr_UShrConst'):
          'QV4.Moth.Instr.instr_UShrConst',
      ('_q_v4__moth__instr',
       'Instr.instr_UnwindDispatch'):
          'QV4.Moth.Instr.instr_UnwindDispatch',
      ('_q_v4__moth__instr',
       'Instr.instr_UnwindToLabel'):
          'QV4.Moth.Instr.instr_UnwindToLabel',
      ('_q_v4__moth__instr',
       'Instr.instr_Yield'):
          'QV4.Moth.Instr.instr_Yield',
      ('_q_v4__moth__instr',
       'Instr.instr_YieldStar'):
          'QV4.Moth.Instr.instr_YieldStar',
      ('_q_v4__moth__instr_info', 'InstrInfo'): 'QV4.Moth.InstrInfo',
      ('_q_v4__moth__instruction', 'Instruction'): 'QV4.Moth.Instruction',
      ('_q_v4__moth__stack_slot', 'StackSlot'): 'QV4.Moth.StackSlot',
      ('_q_v4__moth__v_m_e', 'VME'): 'QV4.Moth.VME',
      ('_q_v4__moth__v_m_e', 'VME.ExecData'): 'QV4.Moth.VME.ExecData',
      ('_q_v4__multiply_wrapped_q_object_map',
       'MultiplyWrappedQObjectMap'):
          'QV4.MultiplyWrappedQObjectMap',
      ('_q_v4__number_ctor', 'NumberCtor'): 'QV4.NumberCtor',
      ('_q_v4__number_locale', 'NumberLocale'): 'QV4.NumberLocale',
      ('_q_v4__number_object', 'NumberObject'): 'QV4.NumberObject',
      ('_q_v4__number_prototype', 'NumberPrototype'): 'QV4.NumberPrototype',
      ('_q_v4__object', 'Object'): 'QV4.Object',
      ('_q_v4__object_ctor', 'ObjectCtor'): 'QV4.ObjectCtor',
      ('_q_v4__object_item', 'ObjectItem'): 'QV4.ObjectItem',
      ('_q_v4__object_iterator', 'ObjectIterator'): 'QV4.ObjectIterator',
      ('_q_v4__object_own_property_key_iterator',
       'ObjectOwnPropertyKeyIterator'):
          'QV4.ObjectOwnPropertyKeyIterator',
      ('_q_v4__object_prototype', 'ObjectPrototype'): 'QV4.ObjectPrototype',
      ('_q_v4__optional_returned_value',
       'OptionalReturnedValue'):
          'QV4.OptionalReturnedValue',
      ('_q_v4__own_property_key_iterator',
       'OwnPropertyKeyIterator'):
          'QV4.OwnPropertyKeyIterator',
      ('_q_v4__persistent_value', 'PersistentValue'): 'QV4.PersistentValue',
      ('_q_v4__persistent_value_storage',
       'PersistentValueStorage'):
          'QV4.PersistentValueStorage',
      ('_q_v4__persistent_value_storage',
       'PersistentValueStorage.Iterator'):
          'QV4.PersistentValueStorage.Iterator',
      ('_q_v4__profiling__function_call',
       'FunctionCall'):
          'QV4.Profiling.FunctionCall',
      ('_q_v4__profiling__function_call_profiler',
       'FunctionCallProfiler'):
          'QV4.Profiling.FunctionCallProfiler',
      ('_q_v4__profiling__function_call_properties',
       'FunctionCallProperties'):
          'QV4.Profiling.FunctionCallProperties',
      ('_q_v4__profiling__function_location',
       'FunctionLocation'):
          'QV4.Profiling.FunctionLocation',
      ('_q_v4__profiling__memory_allocation_properties',
       'MemoryAllocationProperties'):
          'QV4.Profiling.MemoryAllocationProperties',
      ('_q_v4__profiling__profiler', 'Profiler'): 'QV4.Profiling.Profiler',
      ('_q_v4__profiling__profiler',
       'Profiler.SentMarker'):
          'QV4.Profiling.Profiler.SentMarker',
      ('_q_v4__promise__reaction_handler',
       'ReactionHandler'):
          'QV4.Promise.ReactionHandler',
      ('_q_v4__promise_capability',
       'PromiseCapability'):
          'QV4.PromiseCapability',
      ('_q_v4__promise_ctor', 'PromiseCtor'): 'QV4.PromiseCtor',
      ('_q_v4__promise_execution_state',
       'PromiseExecutionState'):
          'QV4.PromiseExecutionState',
      ('_q_v4__promise_object', 'PromiseObject'): 'QV4.PromiseObject',
      ('_q_v4__promise_prototype',
       'PromisePrototype'):
          'QV4.PromisePrototype',
      ('_q_v4__promise_reaction', 'PromiseReaction'): 'QV4.PromiseReaction',
      ('_q_v4__property', 'Property'): 'QV4.Property',
      ('_q_v4__property_attributes',
       'PropertyAttributes'):
          'QV4.PropertyAttributes',
      ('_q_v4__property_hash', 'PropertyHash'): 'QV4.PropertyHash',
      ('_q_v4__property_hash',
       'PropertyHash.Entry'):
          'QV4.PropertyHash.Entry',
      ('_q_v4__property_hash_data',
       'PropertyHashData'):
          'QV4.PropertyHashData',
      ('_q_v4__property_index', 'PropertyIndex'): 'QV4.PropertyIndex',
      ('_q_v4__property_key', 'PropertyKey'): 'QV4.PropertyKey',
      ('_q_v4__property_list_prototype',
       'PropertyListPrototype'):
          'QV4.PropertyListPrototype',
      ('_q_v4__proxy', 'Proxy'): 'QV4.Proxy',
      ('_q_v4__proxy_constructor_object',
       'ProxyConstructorObject'):
          'QV4.ProxyConstructorObject',
      ('_q_v4__proxy_function_object',
       'ProxyFunctionObject'):
          'QV4.ProxyFunctionObject',
      ('_q_v4__proxy_object', 'ProxyObject'): 'QV4.ProxyObject',
      ('_q_v4__q_meta_object_wrapper',
       'QMetaObjectWrapper'):
          'QV4.QMetaObjectWrapper',
      ('_q_v4__q_object_method', 'QObjectMethod'): 'QV4.QObjectMethod',
      ('_q_v4__q_object_wrapper', 'QObjectWrapper'): 'QV4.QObjectWrapper',
      ('_q_v4__q_qml_binding_function',
       'QQmlBindingFunction'):
          'QV4.QQmlBindingFunction',
      ('_q_v4__q_qml_context_wrapper',
       'QQmlContextWrapper'):
          'QV4.QQmlContextWrapper',
      ('_q_v4__q_qml_enum_wrapper',
       'QQmlEnumWrapper'):
          'QV4.QQmlEnumWrapper',
      ('_q_v4__q_qml_type_constructor',
       'QQmlTypeConstructor'):
          'QV4.QQmlTypeConstructor',
      ('_q_v4__q_qml_type_wrapper',
       'QQmlTypeWrapper'):
          'QV4.QQmlTypeWrapper',
      ('_q_v4__q_qml_value_type_wrapper',
       'QQmlValueTypeWrapper'):
          'QV4.QQmlValueTypeWrapper',
      ('_q_v4__qml_context', 'QmlContext'): 'QV4.QmlContext',
      ('_q_v4__qml_list_wrapper', 'QmlListWrapper'): 'QV4.QmlListWrapper',
      ('_q_v4__qml_signal_handler',
       'QmlSignalHandler'):
          'QV4.QmlSignalHandler',
      ('_q_v4__range_error_ctor', 'RangeErrorCtor'): 'QV4.RangeErrorCtor',
      ('_q_v4__range_error_object',
       'RangeErrorObject'):
          'QV4.RangeErrorObject',
      ('_q_v4__range_error_prototype',
       'RangeErrorPrototype'):
          'QV4.RangeErrorPrototype',
      ('_q_v4__reference_error_ctor',
       'ReferenceErrorCtor'):
          'QV4.ReferenceErrorCtor',
      ('_q_v4__reference_error_object',
       'ReferenceErrorObject'):
          'QV4.ReferenceErrorObject',
      ('_q_v4__reference_error_prototype',
       'ReferenceErrorPrototype'):
          'QV4.ReferenceErrorPrototype',
      ('_q_v4__reference_object', 'ReferenceObject'): 'QV4.ReferenceObject',
      ('_q_v4__reflect', 'Reflect'): 'QV4.Reflect',
      ('_q_v4__reg_exp_ctor', 'RegExpCtor'): 'QV4.RegExpCtor',
      ('_q_v4__reg_exp_object', 'RegExpObject'): 'QV4.RegExpObject',
      ('_q_v4__reg_exp_prototype', 'RegExpPrototype'): 'QV4.RegExpPrototype',
      ('_q_v4__reject_wrapper', 'RejectWrapper'): 'QV4.RejectWrapper',
      ('_q_v4__resolve_element_wrapper',
       'ResolveElementWrapper'):
          'QV4.ResolveElementWrapper',
      ('_q_v4__resolve_wrapper', 'ResolveWrapper'): 'QV4.ResolveWrapper',
      ('_q_v4__resolved_type_reference',
       'ResolvedTypeReference'):
          'QV4.ResolvedTypeReference',
      ('_q_v4__runtime', 'Runtime'): 'QV4.Runtime',
      ('_q_v4__runtime', 'Runtime.Add'): 'QV4.Runtime.Add',
      ('_q_v4__runtime', 'Runtime.ArrayLiteral'): 'QV4.Runtime.ArrayLiteral',
      ('_q_v4__runtime', 'Runtime.As'): 'QV4.Runtime.As',
      ('_q_v4__runtime', 'Runtime.BitAnd'): 'QV4.Runtime.BitAnd',
      ('_q_v4__runtime', 'Runtime.BitOr'): 'QV4.Runtime.BitOr',
      ('_q_v4__runtime', 'Runtime.BitXor'): 'QV4.Runtime.BitXor',
      ('_q_v4__runtime',
       'Runtime.CallGlobalLookup'):
          'QV4.Runtime.CallGlobalLookup',
      ('_q_v4__runtime', 'Runtime.CallName'): 'QV4.Runtime.CallName',
      ('_q_v4__runtime',
       'Runtime.CallPossiblyDirectEval'):
          'QV4.Runtime.CallPossiblyDirectEval',
      ('_q_v4__runtime', 'Runtime.CallProperty'): 'QV4.Runtime.CallProperty',
      ('_q_v4__runtime',
       'Runtime.CallPropertyLookup'):
          'QV4.Runtime.CallPropertyLookup',
      ('_q_v4__runtime',
       'Runtime.CallQmlContextPropertyLookup'):
          'QV4.Runtime.CallQmlContextPropertyLookup',
      ('_q_v4__runtime', 'Runtime.CallValue'): 'QV4.Runtime.CallValue',
      ('_q_v4__runtime',
       'Runtime.CallWithReceiver'):
          'QV4.Runtime.CallWithReceiver',
      ('_q_v4__runtime',
       'Runtime.CallWithSpread'):
          'QV4.Runtime.CallWithSpread',
      ('_q_v4__runtime',
       'Runtime.CloneBlockContext'):
          'QV4.Runtime.CloneBlockContext',
      ('_q_v4__runtime', 'Runtime.Closure'): 'QV4.Runtime.Closure',
      ('_q_v4__runtime', 'Runtime.CompareEqual'): 'QV4.Runtime.CompareEqual',
      ('_q_v4__runtime',
       'Runtime.CompareGreaterEqual'):
          'QV4.Runtime.CompareGreaterEqual',
      ('_q_v4__runtime',
       'Runtime.CompareGreaterThan'):
          'QV4.Runtime.CompareGreaterThan',
      ('_q_v4__runtime', 'Runtime.CompareIn'): 'QV4.Runtime.CompareIn',
      ('_q_v4__runtime',
       'Runtime.CompareInstanceof'):
          'QV4.Runtime.CompareInstanceof',
      ('_q_v4__runtime',
       'Runtime.CompareLessEqual'):
          'QV4.Runtime.CompareLessEqual',
      ('_q_v4__runtime',
       'Runtime.CompareLessThan'):
          'QV4.Runtime.CompareLessThan',
      ('_q_v4__runtime',
       'Runtime.CompareNotEqual'):
          'QV4.Runtime.CompareNotEqual',
      ('_q_v4__runtime',
       'Runtime.CompareStrictEqual'):
          'QV4.Runtime.CompareStrictEqual',
      ('_q_v4__runtime',
       'Runtime.CompareStrictNotEqual'):
          'QV4.Runtime.CompareStrictNotEqual',
      ('_q_v4__runtime', 'Runtime.Construct'): 'QV4.Runtime.Construct',
      ('_q_v4__runtime',
       'Runtime.ConstructWithSpread'):
          'QV4.Runtime.ConstructWithSpread',
      ('_q_v4__runtime',
       'Runtime.ConvertThisToObject'):
          'QV4.Runtime.ConvertThisToObject',
      ('_q_v4__runtime', 'Runtime.CreateClass'): 'QV4.Runtime.CreateClass',
      ('_q_v4__runtime',
       'Runtime.CreateMappedArgumentsObject'):
          'QV4.Runtime.CreateMappedArgumentsObject',
      ('_q_v4__runtime',
       'Runtime.CreateRestParameter'):
          'QV4.Runtime.CreateRestParameter',
      ('_q_v4__runtime',
       'Runtime.CreateUnmappedArgumentsObject'):
          'QV4.Runtime.CreateUnmappedArgumentsObject',
      ('_q_v4__runtime', 'Runtime.DeclareVar'): 'QV4.Runtime.DeclareVar',
      ('_q_v4__runtime', 'Runtime.DeleteName'): 'QV4.Runtime.DeleteName',
      ('_q_v4__runtime',
       'Runtime.DeleteName_NoThrow'):
          'QV4.Runtime.DeleteName_NoThrow',
      ('_q_v4__runtime',
       'Runtime.DeleteProperty'):
          'QV4.Runtime.DeleteProperty',
      ('_q_v4__runtime',
       'Runtime.DeleteProperty_NoThrow'):
          'QV4.Runtime.DeleteProperty_NoThrow',
      ('_q_v4__runtime',
       'Runtime.DestructureRestElement'):
          'QV4.Runtime.DestructureRestElement',
      ('_q_v4__runtime', 'Runtime.Div'): 'QV4.Runtime.Div',
      ('_q_v4__runtime', 'Runtime.Equal'): 'QV4.Runtime.Equal',
      ('_q_v4__runtime', 'Runtime.Exp'): 'QV4.Runtime.Exp',
      ('_q_v4__runtime', 'Runtime.GetIterator'): 'QV4.Runtime.GetIterator',
      ('_q_v4__runtime', 'Runtime.GetLookup'): 'QV4.Runtime.GetLookup',
      ('_q_v4__runtime',
       'Runtime.GetTemplateObject'):
          'QV4.Runtime.GetTemplateObject',
      ('_q_v4__runtime', 'Runtime.GreaterEqual'): 'QV4.Runtime.GreaterEqual',
      ('_q_v4__runtime', 'Runtime.GreaterThan'): 'QV4.Runtime.GreaterThan',
      ('_q_v4__runtime', 'Runtime.In'): 'QV4.Runtime.In',
      ('_q_v4__runtime', 'Runtime.Instanceof'): 'QV4.Runtime.Instanceof',
      ('_q_v4__runtime',
       'Runtime.IteratorClose'):
          'QV4.Runtime.IteratorClose',
      ('_q_v4__runtime', 'Runtime.IteratorNext'): 'QV4.Runtime.IteratorNext',
      ('_q_v4__runtime',
       'Runtime.IteratorNextForYieldStar'):
          'QV4.Runtime.IteratorNextForYieldStar',
      ('_q_v4__runtime', 'Runtime.LessEqual'): 'QV4.Runtime.LessEqual',
      ('_q_v4__runtime', 'Runtime.LessThan'): 'QV4.Runtime.LessThan',
      ('_q_v4__runtime', 'Runtime.LoadElement'): 'QV4.Runtime.LoadElement',
      ('_q_v4__runtime',
       'Runtime.LoadGlobalLookup'):
          'QV4.Runtime.LoadGlobalLookup',
      ('_q_v4__runtime', 'Runtime.LoadName'): 'QV4.Runtime.LoadName',
      ('_q_v4__runtime', 'Runtime.LoadProperty'): 'QV4.Runtime.LoadProperty',
      ('_q_v4__runtime',
       'Runtime.LoadQmlContextPropertyLookup'):
          'QV4.Runtime.LoadQmlContextPropertyLookup',
      ('_q_v4__runtime',
       'Runtime.LoadSuperConstructor'):
          'QV4.Runtime.LoadSuperConstructor',
      ('_q_v4__runtime',
       'Runtime.LoadSuperProperty'):
          'QV4.Runtime.LoadSuperProperty',
      ('_q_v4__runtime', 'Runtime.MarkCustom'): 'QV4.Runtime.MarkCustom',
      ('_q_v4__runtime', 'Runtime.Mod'): 'QV4.Runtime.Mod',
      ('_q_v4__runtime', 'Runtime.Mul'): 'QV4.Runtime.Mul',
      ('_q_v4__runtime', 'Runtime.NotEqual'): 'QV4.Runtime.NotEqual',
      ('_q_v4__runtime',
       'Runtime.ObjectLiteral'):
          'QV4.Runtime.ObjectLiteral',
      ('_q_v4__runtime',
       'Runtime.PopScriptContext'):
          'QV4.Runtime.PopScriptContext',
      ('_q_v4__runtime',
       'Runtime.PushBlockContext'):
          'QV4.Runtime.PushBlockContext',
      ('_q_v4__runtime',
       'Runtime.PushCallContext'):
          'QV4.Runtime.PushCallContext',
      ('_q_v4__runtime',
       'Runtime.PushCatchContext'):
          'QV4.Runtime.PushCatchContext',
      ('_q_v4__runtime',
       'Runtime.PushScriptContext'):
          'QV4.Runtime.PushScriptContext',
      ('_q_v4__runtime',
       'Runtime.PushWithContext'):
          'QV4.Runtime.PushWithContext',
      ('_q_v4__runtime',
       'Runtime.RegexpLiteral'):
          'QV4.Runtime.RegexpLiteral',
      ('_q_v4__runtime',
       'Runtime.SetLookupSloppy'):
          'QV4.Runtime.SetLookupSloppy',
      ('_q_v4__runtime',
       'Runtime.SetLookupStrict'):
          'QV4.Runtime.SetLookupStrict',
      ('_q_v4__runtime', 'Runtime.Shl'): 'QV4.Runtime.Shl',
      ('_q_v4__runtime', 'Runtime.Shr'): 'QV4.Runtime.Shr',
      ('_q_v4__runtime', 'Runtime.StackOffsets'): 'QV4.Runtime.StackOffsets',
      ('_q_v4__runtime', 'Runtime.StoreElement'): 'QV4.Runtime.StoreElement',
      ('_q_v4__runtime',
       'Runtime.StoreNameSloppy'):
          'QV4.Runtime.StoreNameSloppy',
      ('_q_v4__runtime',
       'Runtime.StoreNameStrict'):
          'QV4.Runtime.StoreNameStrict',
      ('_q_v4__runtime',
       'Runtime.StoreProperty'):
          'QV4.Runtime.StoreProperty',
      ('_q_v4__runtime',
       'Runtime.StoreSuperProperty'):
          'QV4.Runtime.StoreSuperProperty',
      ('_q_v4__runtime', 'Runtime.StrictEqual'): 'QV4.Runtime.StrictEqual',
      ('_q_v4__runtime',
       'Runtime.StrictNotEqual'):
          'QV4.Runtime.StrictNotEqual',
      ('_q_v4__runtime', 'Runtime.Sub'): 'QV4.Runtime.Sub',
      ('_q_v4__runtime', 'Runtime.TailCall'): 'QV4.Runtime.TailCall',
      ('_q_v4__runtime',
       'Runtime.ThrowException'):
          'QV4.Runtime.ThrowException',
      ('_q_v4__runtime',
       'Runtime.ThrowOnNullOrUndefined'):
          'QV4.Runtime.ThrowOnNullOrUndefined',
      ('_q_v4__runtime',
       'Runtime.ThrowReferenceError'):
          'QV4.Runtime.ThrowReferenceError',
      ('_q_v4__runtime', 'Runtime.ToBoolean'): 'QV4.Runtime.ToBoolean',
      ('_q_v4__runtime', 'Runtime.ToNumber'): 'QV4.Runtime.ToNumber',
      ('_q_v4__runtime', 'Runtime.ToObject'): 'QV4.Runtime.ToObject',
      ('_q_v4__runtime', 'Runtime.TypeofName'): 'QV4.Runtime.TypeofName',
      ('_q_v4__runtime', 'Runtime.TypeofValue'): 'QV4.Runtime.TypeofValue',
      ('_q_v4__runtime', 'Runtime.UMinus'): 'QV4.Runtime.UMinus',
      ('_q_v4__runtime', 'Runtime.UShr'): 'QV4.Runtime.UShr',
      ('_q_v4__runtime_codegen', 'RuntimeCodegen'): 'QV4.RuntimeCodegen',
      ('_q_v4__runtime_helpers', 'RuntimeHelpers'): 'QV4.RuntimeHelpers',
      ('_q_v4__scope', 'Scope'): 'QV4.Scope',
      ('_q_v4__scoped_property', 'ScopedProperty'): 'QV4.ScopedProperty',
      ('_q_v4__scoped_property_key',
       'ScopedPropertyKey'):
          'QV4.ScopedPropertyKey',
      ('_q_v4__scoped_stack_frame',
       'ScopedStackFrame'):
          'QV4.ScopedStackFrame',
      ('_q_v4__scoped_value', 'ScopedValue'): 'QV4.ScopedValue',
      ('_q_v4__script', 'Script'): 'QV4.Script',
      ('_q_v4__script_function', 'ScriptFunction'): 'QV4.ScriptFunction',
      ('_q_v4__sequence', 'Sequence'): 'QV4.Sequence',
      ('_q_v4__sequence_prototype',
       'SequencePrototype'):
          'QV4.SequencePrototype',
      ('_q_v4__set_ctor', 'SetCtor'): 'QV4.SetCtor',
      ('_q_v4__set_iterator_object',
       'SetIteratorObject'):
          'QV4.SetIteratorObject',
      ('_q_v4__set_iterator_prototype',
       'SetIteratorPrototype'):
          'QV4.SetIteratorPrototype',
      ('_q_v4__set_object', 'SetObject'): 'QV4.SetObject',
      ('_q_v4__set_prototype', 'SetPrototype'): 'QV4.SetPrototype',
      ('_q_v4__shared_array_buffer',
       'SharedArrayBuffer'):
          'QV4.SharedArrayBuffer',
      ('_q_v4__shared_array_buffer_ctor',
       'SharedArrayBufferCtor'):
          'QV4.SharedArrayBufferCtor',
      ('_q_v4__shared_array_buffer_prototype',
       'SharedArrayBufferPrototype'):
          'QV4.SharedArrayBufferPrototype',
      ('_q_v4__simple_array_data', 'SimpleArrayData'): 'QV4.SimpleArrayData',
      ('_q_v4__sparse_array', 'SparseArray'): 'QV4.SparseArray',
      ('_q_v4__sparse_array_data', 'SparseArrayData'): 'QV4.SparseArrayData',
      ('_q_v4__sparse_array_node', 'SparseArrayNode'): 'QV4.SparseArrayNode',
      ('_q_v4__stack_frame', 'StackFrame'): 'QV4.StackFrame',
      ('_q_v4__stack_properties', 'StackProperties'): 'QV4.StackProperties',
      ('_q_v4__static_value', 'StaticValue'): 'QV4.StaticValue',
      ('_q_v4__strict_arguments_object',
       'StrictArgumentsObject'):
          'QV4.StrictArgumentsObject',
      ('_q_v4__string', 'String'): 'QV4.String',
      ('_q_v4__string_ctor', 'StringCtor'): 'QV4.StringCtor',
      ('_q_v4__string_iterator_object',
       'StringIteratorObject'):
          'QV4.StringIteratorObject',
      ('_q_v4__string_iterator_prototype',
       'StringIteratorPrototype'):
          'QV4.StringIteratorPrototype',
      ('_q_v4__string_object', 'StringObject'): 'QV4.StringObject',
      ('_q_v4__string_or_symbol', 'StringOrSymbol'): 'QV4.StringOrSymbol',
      ('_q_v4__string_prototype', 'StringPrototype'): 'QV4.StringPrototype',
      ('_q_v4__symbol', 'Symbol'): 'QV4.Symbol',
      ('_q_v4__symbol_ctor', 'SymbolCtor'): 'QV4.SymbolCtor',
      ('_q_v4__symbol_object', 'SymbolObject'): 'QV4.SymbolObject',
      ('_q_v4__symbol_prototype', 'SymbolPrototype'): 'QV4.SymbolPrototype',
      ('_q_v4__syntax_error_ctor', 'SyntaxErrorCtor'): 'QV4.SyntaxErrorCtor',
      ('_q_v4__syntax_error_object',
       'SyntaxErrorObject'):
          'QV4.SyntaxErrorObject',
      ('_q_v4__syntax_error_prototype',
       'SyntaxErrorPrototype'):
          'QV4.SyntaxErrorPrototype',
      ('_q_v4__type_error_ctor', 'TypeErrorCtor'): 'QV4.TypeErrorCtor',
      ('_q_v4__type_error_object', 'TypeErrorObject'): 'QV4.TypeErrorObject',
      ('_q_v4__type_error_prototype',
       'TypeErrorPrototype'):
          'QV4.TypeErrorPrototype',
      ('_q_v4__typed_array', 'TypedArray'): 'QV4.TypedArray',
      ('_q_v4__typed_array_ctor', 'TypedArrayCtor'): 'QV4.TypedArrayCtor',
      ('_q_v4__typed_array_operations',
       'TypedArrayOperations'):
          'QV4.TypedArrayOperations',
      ('_q_v4__typed_array_prototype',
       'TypedArrayPrototype'):
          'QV4.TypedArrayPrototype',
      ('_q_v4__u_r_i_error_ctor', 'URIErrorCtor'): 'QV4.URIErrorCtor',
      ('_q_v4__u_r_i_error_object', 'URIErrorObject'): 'QV4.URIErrorObject',
      ('_q_v4__u_r_i_error_prototype',
       'URIErrorPrototype'):
          'QV4.URIErrorPrototype',
      ('_q_v4__url_ctor', 'UrlCtor'): 'QV4.UrlCtor',
      ('_q_v4__url_object', 'UrlObject'): 'QV4.UrlObject',
      ('_q_v4__url_prototype', 'UrlPrototype'): 'QV4.UrlPrototype',
      ('_q_v4__url_search_params_ctor',
       'UrlSearchParamsCtor'):
          'QV4.UrlSearchParamsCtor',
      ('_q_v4__url_search_params_object',
       'UrlSearchParamsObject'):
          'QV4.UrlSearchParamsObject',
      ('_q_v4__url_search_params_prototype',
       'UrlSearchParamsPrototype'):
          'QV4.UrlSearchParamsPrototype',
      ('_q_v4__v_table', 'VTable'): 'QV4.VTable',
      ('_q_v4__v_table_base', 'VTableBase'): 'QV4.VTableBase',
      ('_q_v4__value', 'Value'): 'QV4.Value',
      ('_q_v4__variant_association_object',
       'VariantAssociationObject'):
          'QV4.VariantAssociationObject',
      ('_q_v4__variant_association_prototype',
       'VariantAssociationPrototype'):
          'QV4.VariantAssociationPrototype',
      ('_q_v4__variant_object', 'VariantObject'): 'QV4.VariantObject',
      ('_q_v4__variant_prototype',
       'VariantPrototype'):
          'QV4.VariantPrototype',
      ('_q_v4__weak_map_ctor', 'WeakMapCtor'): 'QV4.WeakMapCtor',
      ('_q_v4__weak_map_prototype',
       'WeakMapPrototype'):
          'QV4.WeakMapPrototype',
      ('_q_v4__weak_set_ctor', 'WeakSetCtor'): 'QV4.WeakSetCtor',
      ('_q_v4__weak_set_prototype',
       'WeakSetPrototype'):
          'QV4.WeakSetPrototype',
      ('_q_v4__weak_value', 'WeakValue'): 'QV4.WeakValue',
      ('_q_v4__write_barrier', 'WriteBarrier'): 'QV4.WriteBarrier',
      ('_q_v4__write_barrier',
       'WriteBarrier.HeapObjectWrapperBase'):
          'QV4.WriteBarrier.HeapObjectWrapperBase',
      ('_qml_i_r__alias', 'Alias'): 'QmlIR.Alias',
      ('_qml_i_r__binding', 'Binding'): 'QmlIR.Binding',
      ('_qml_i_r__compiled_function_or_expression',
       'CompiledFunctionOrExpression'):
          'QmlIR.CompiledFunctionOrExpression',
      ('_qml_i_r__document', 'Document'): 'QmlIR.Document',
      ('_qml_i_r__enum', 'Enum'): 'QmlIR.Enum',
      ('_qml_i_r__enum_value', 'EnumValue'): 'QmlIR.EnumValue',
      ('_qml_i_r__function', 'Function'): 'QmlIR.Function',
      ('_qml_i_r__i_r_builder', 'IRBuilder'): 'QmlIR.IRBuilder',
      ('_qml_i_r__inline_component',
       'InlineComponent'):
          'QmlIR.InlineComponent',
      ('_qml_i_r__j_s_code_gen', 'JSCodeGen'): 'QmlIR.JSCodeGen',
      ('_qml_i_r__object', 'Object'): 'QmlIR.Object',
      ('_qml_i_r__parameter', 'Parameter'): 'QmlIR.Parameter',
      ('_qml_i_r__pragma', 'Pragma'): 'QmlIR.Pragma',
      ('_qml_i_r__property', 'Property'): 'QmlIR.Property',
      ('_qml_i_r__qml_unit_generator',
       'QmlUnitGenerator'):
          'QmlIR.QmlUnitGenerator',
      ('_qml_i_r__required_property_extra_data',
       'RequiredPropertyExtraData'):
          'QmlIR.RequiredPropertyExtraData',
      ('_qml_i_r__script_directives_collector',
       'ScriptDirectivesCollector'):
          'QmlIR.ScriptDirectivesCollector',
      ('_qml_i_r__signal', 'Signal'): 'QmlIR.Signal',
      ('_qt_object', 'QtObject.Contexts'): 'QtObject.Contexts',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.QtQml import QQmlModuleImportSpecialVersions'. Python calls
    this for a name the package does not hold yet. The file of the
    class is brought in, which brings in the files that class needs
    and no others, and the class is kept here for the next time.

    Raises
    ------

    AttributeError
      The part has no class of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
      globals()[name] = value
      return value
    try:
      fileName = __class_files__[name]
    except KeyError:
      infoSpec = """module '%s' has no attribute '%s'"""
      raise AttributeError(infoSpec % (__name__, name)) from None
    module = importlib.import_module('.%s' % fileName, __name__)
    value = getattr(module, name)
    globals()[name] = value
    return value


  def __dir__() -> List[str]:
    """Names every class of the part, brought in or not."""
    return [*__all__]
