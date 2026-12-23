"""
The 'cutienator.QtCore' package provides the cute classes of the part of
Qt named QtCore, under the name PySide6 has for it.

  from cutienator.QtCore import QList, QStringList

A class is brought in the first time it is asked for, with the files it
needs and no others. So bringing in the package costs nothing, and a
program pays for the classes it uses.

Qt's functions that belong to no class, as 'qVersion' and 'qCompress',
are written by hand on 2026-12-16, each in a file of its own, and
brought in as a class is. So are, on 2026-12-22, the macros that mark a
text to be translated later, 'QT_TR_NOOP' and its likes.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'QList',
    'QStringList',
    'QSet',
    'QMap',
    'QHash',
    'QMultiMap',
    'QMultiHash',
    'QFuture',
    'QBindable',
    'QPropertyChangeHandler',
    'QAdoptSharedDataTag',
    'QArrayData',
    'QAtomicInt',
    'QBindingStatus',
    'QByteArrayView',
    'QCameraPermission',
    'QCborParserError',
    'QChar',
    'QCollatorSortKey',
    'QContiguousCacheData',
    'QDeadlineTimer',
    'QElapsedTimer',
    'QException',
    'QFactoryInterface',
    'QFlag',
    'QGenericArgument',
    'QHashDummyValue',
    'QHashSeed',
    'QIODeviceBase',
    'QIncompatibleFlag',
    'QInternal',
    'QJsonParseError',
    'QKeyCombination',
    'QLatin1Char',
    'QMargins',
    'QMessageLogContext',
    'QMetaClassInfo',
    'QMetaMethodArgument',
    'QMetaMethodReturnArgument',
    'QMethodRawArguments',
    'QMicrophonePermission',
    'QModelRoleData',
    'QObjectData',
    'QOperatingSystemVersionBase',
    'QPluginMetaData',
    'QPoint',
    'QPropertyBindingSourceLocation',
    'QPropertyObserverBase',
    'QRandomGenerator',
    'QRegularExpressionMatchIterator',
    'QRunnable',
    'QScopedPointerPodDeleter',
    'QScopedPropertyUpdateGroup',
    'QScopedValueRollback',
    'QSharedData',
    'QSocketDescriptor',
    'QStaticByteArrayMatcherBase',
    'QStaticPlugin',
    'QStringConverterBase',
    'QStringTokenizerBaseBase',
    'QSysInfo',
    'QThreadStorageData',
    'QTypeRevision',
    'QVLABaseBase',
    'QXmlStreamEntityDeclaration',
    'QXmlStreamNotationDeclaration',
    'qfloat16',
    'QAbstractConcatenable',
    'QBasicMutex',
    'QBindingStorage',
    'QBitArray',
    'QByteArray',
    'QGenericReturnArgument',
    'QLine',
    'QMarginsF',
    'QMetaContainer',
    'QModelRoleDataSpan',
    'QOperatingSystemVersionUnexported',
    'QPartialOrdering',
    'QPointF',
    'QRandomGenerator64',
    'QRecursiveMutex',
    'QSemaphore',
    'QSize',
    'QUnhandledException',
    'QAbstractNativeEventFilter',
    'QRegularExpressionMatch',
    'QStringView',
    'QAnyStringView',
    'QRegularExpression',
    'QString',
    'QBasicReadWriteLock',
    'QBitRef',
    'QByteArrayMatcher',
    'QLineF',
    'QMetaAssociation',
    'QMetaSequence',
    'QMutex',
    'QMutexLocker',
    'QOperatingSystemVersion',
    'QRect',
    'QSemaphoreReleaser',
    'QSizeF',
    'QAssociativeConstIterator',
    'QAssociativeIterator',
    'QCommandLineOption',
    'QLatin1String',
    'QLatin1StringMatcher',
    'QLockFile',
    'QLoggingCategory',
    'QProcessEnvironment',
    'QPropertyBindingError',
    'QReadWriteLock',
    'QRectF',
    'QSequentialConstIterator',
    'QSequentialIterator',
    'QStringConverter',
    'QStringMatcher',
    'QTemporaryDir',
    'QTextBoundaryFinder',
    'QTime',
    'QUrl',
    'QUrlQuery',
    'QUuid',
    'QVersionNumber',
    'QXmlStreamAttribute',
    'QXmlStreamAttributes',
    'QXmlStreamEntityResolver',
    'QXmlStreamNamespaceDeclaration',
    'QMetaObject',
    'QObject',
    'QIODevice',
    'QDataStream',
    'QModelIndex',
    'QDateTime',
    'QLocale',
    'QEvent',
    'QJsonArray',
    'QJsonObject',
    'QCborStreamWriter',
    'QDebug',
    'QMetaType',
    'QPersistentModelIndex',
    'QVariant',
    'QBasicTimer',
    'QCborStreamReader',
    'QCborValue',
    'QCollator',
    'QEventLoop',
    'QMetaMethod',
    'QMetaProperty',
    'QMimeData',
    'QSocketNotifier',
    'QTextStream',
    'QThread',
    'QTimeZone',
    'QAbstractEventDispatcher',
    'QAbstractItemModel',
    'QCalendar',
    'QCborArray',
    'QCborError',
    'QCborMap',
    'QCborValueConstRef',
    'QChildEvent',
    'QDate',
    'QEasingCurve',
    'QJsonDocument',
    'QJsonValue',
    'QTextStreamManipulator',
    'QTimerEvent',
    'QMessageLogger',
    'QReadLocker',
    'QStringDecoder',
    'QStringEncoder',
    'QWaitCondition',
    'QWriteLocker',
    'QAbstractAnimation',
    'QAbstractEventDispatcherV2',
    'QAbstractListModel',
    'QAbstractTableModel',
    'QAssociativeIterable',
    'QBluetoothPermission',
    'QBuffer',
    'QCalendarPermission',
    'QCborValueRef',
    'QChronoTimer',
    'QConcatenateTablesProxyModel',
    'QContactsPermission',
    'QCryptographicHash',
    'QDebugStateSaver',
    'QDirListing',
    'QDynamicPropertyChangeEvent',
    'QEventLoopLocker',
    'QFileDevice',
    'QFileSelector',
    'QFileSystemWatcher',
    'QFutureWatcherBase',
    'QItemSelectionRange',
    'QJsonValueConstRef',
    'QLibrary',
    'QLibraryInfo',
    'QLocationPermission',
    'QMetaEnum',
    'QMimeType',
    'QNativeIpcKey',
    'QNoDebug',
    'QObjectCleanupHandler',
    'QPermission',
    'QProcess',
    'QResource',
    'QSequentialIterable',
    'QSettings',
    'QSignalBlocker',
    'QSignalMapper',
    'QStandardPaths',
    'QThreadPool',
    'QTimeLine',
    'QTimer',
    'QTranslator',
    'QUntypedPropertyBinding',
    'QVariantConstPointer',
    'QXmlStreamReader',
    'QAnimationDriver',
    'QFile',
    'QItemSelection',
    'QItemSelectionModel',
    'QJsonValueRef',
    'QMessageAuthenticationCode',
    'QPauseAnimation',
    'QPluginLoader',
    'QPropertyObserver',
    'QRangeModel',
    'QRangeModelImplBase',
    'QSaveFile',
    'QSharedMemory',
    'QStringListModel',
    'QSystemSemaphore',
    'QVariantAnimation',
    'QXmlStreamWriter',
    'QAbstractProxyModel',
    'QAnimationGroup',
    'QDir',
    'QPropertyAnimation',
    'QPropertyNotifier',
    'QTemporaryFile',
    'QUntypedBindable',
    'QCoreApplication',
    'QPostEvent',
    'QPostEventList',
    'QDirIterator',
    'QFutureInterfaceBase',
    'QIdentityProxyModel',
    'QParallelAnimationGroup',
    'QSequentialAnimationGroup',
    'QSortFilterProxyModel',
    'QStorageInfo',
    'QTransposeProxyModel',
    'QCommandLineParser',
    'QFileInfo',
    'QMimeDatabase',
    'QXmlStreamEntityDeclarations',
    'QXmlStreamNotationDeclarations',
    'QByteArrayList',
    'QIntHash',
    'QXmlStreamNamespaceDeclarations',
    'QObjectList',
    'QModelIndexList',
    'QVariantList',
    'QVariantHash',
    'QVariantMap',
    'QFileInfoList',
    'qInstallMessageHandler',
    'qAddPostRoutine',
    'qRemovePostRoutine',
    'qVersion',
    'qSharedBuild',
    'qAppName',
    'qReturnArg',
    'qDebug',
    'qInfo',
    'qWarning',
    'qRegisterResourceData',
    'qUnregisterResourceData',
    'qCritical',
    'qFatal',
    'qCDebug',
    'qCInfo',
    'qCWarning',
    'qCCritical',
    'qErrnoWarning',
    'qSetMessagePattern',
    'qFormatLogMessage',
    'qEnvironmentVariable',
    'qEnvironmentVariableIsSet',
    'qEnvironmentVariableIsEmpty',
    'qEnvironmentVariableIntValue',
    'qEnvironmentVariableIntegerValue',
    'qgetenv',
    'qputenv',
    'qunsetenv',
    'qCompress',
    'qUncompress',
    'qChecksum',
    'qSin',
    'qCos',
    'qTan',
    'qAsin',
    'qAcos',
    'qAtan',
    'qAtan2',
    'qSqrt',
    'qLn',
    'qExp',
    'qPow',
    'qFabs',
    'qFastSin',
    'qFastCos',
    'qDegreesToRadians',
    'qRadiansToDegrees',
    'qHypot',
    'qCeil',
    'qFloor',
    'qRound',
    'qRound64',
    'qNextPowerOfTwo',
    'qSetFieldWidth',
    'qSetPadChar',
    'qSetRealNumberPrecision',
    'qFuzzyCompare',
    'qFuzzyIsNull',
    'qIsNull',
    'qIsFinite',
    'qIsInf',
    'qIsNaN',
    'qInf',
    'qQNaN',
    'qSNaN',
    'qFpClassify',
    'qFloatDistance',
    'qGlobalQHashSeed',
    'qSetGlobalQHashSeed',
    'qtTrId',
    'QT_TR_NOOP',
    'QT_TR_NOOP_UTF8',
    'QT_TRANSLATE_NOOP',
    'QT_TRANSLATE_NOOP_UTF8',
    'QT_TRANSLATE_NOOP3',
    'QT_TRANSLATE_NOOP3_UTF8',
    'QT_TR_N_NOOP',
    'QT_TRANSLATE_N_NOOP',
    'QT_TRANSLATE_N_NOOP3',
    'QT_TRID_NOOP',
    'QT_TRID_N_NOOP',
    'QCborKnownTags',
    'QCborSimpleType',
    'QtMsgType',
    'QtDebugMsg',
    'QtWarningMsg',
    'QtCriticalMsg',
    'QtFatalMsg',
    'QtInfoMsg',
    'QtSystemMsg',
    'QRangeModelDetails',
    'QTest',
    'Qt',
    'QtFuture',
    'QtGlobalStatic',
    'QtMetaContainerPrivate',
    'QtMocConstants',
    'QtMocHelpers',
    'QtSharedPointer',
    'q20',
    'qxp',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_list import QList
  from ._q_string_list import QStringList
  from ._q_set import QSet
  from ._q_map import QMap
  from ._q_hash import QHash
  from ._q_multi_map import QMultiMap
  from ._q_multi_hash import QMultiHash
  from ._q_future import QFuture
  from ._q_bindable import QBindable
  from ._q_property_change_handler import QPropertyChangeHandler
  from ._q_adopt_shared_data_tag import QAdoptSharedDataTag
  from ._q_array_data import QArrayData
  from ._q_atomic_int import QAtomicInt
  from ._q_binding_status import QBindingStatus
  from ._q_byte_array_view import QByteArrayView
  from ._q_camera_permission import QCameraPermission
  from ._q_cbor_parser_error import QCborParserError
  from ._q_char import QChar
  from ._q_collator_sort_key import QCollatorSortKey
  from ._q_contiguous_cache_data import QContiguousCacheData
  from ._q_deadline_timer import QDeadlineTimer
  from ._q_elapsed_timer import QElapsedTimer
  from ._q_exception import QException
  from ._q_factory_interface import QFactoryInterface
  from ._q_flag import QFlag
  from ._q_generic_argument import QGenericArgument
  from ._q_hash_dummy_value import QHashDummyValue
  from ._q_hash_seed import QHashSeed
  from ._q_i_o_device_base import QIODeviceBase
  from ._q_incompatible_flag import QIncompatibleFlag
  from ._q_internal import QInternal
  from ._q_json_parse_error import QJsonParseError
  from ._q_key_combination import QKeyCombination
  from ._q_latin1_char import QLatin1Char
  from ._q_margins import QMargins
  from ._q_message_log_context import QMessageLogContext
  from ._q_meta_class_info import QMetaClassInfo
  from ._q_meta_method_argument import QMetaMethodArgument
  from ._q_meta_method_return_argument import QMetaMethodReturnArgument
  from ._q_method_raw_arguments import QMethodRawArguments
  from ._q_microphone_permission import QMicrophonePermission
  from ._q_model_role_data import QModelRoleData
  from ._q_object_data import QObjectData
  from ._q_operating_system_version_base import QOperatingSystemVersionBase
  from ._q_plugin_meta_data import QPluginMetaData
  from ._q_point import QPoint
  from ._q_property_binding_source_location import (
      QPropertyBindingSourceLocation)
  from ._q_property_observer_base import QPropertyObserverBase
  from ._q_random_generator import QRandomGenerator
  from ._q_regular_expression_match_iterator import (
      QRegularExpressionMatchIterator)
  from ._q_runnable import QRunnable
  from ._q_scoped_pointer_pod_deleter import QScopedPointerPodDeleter
  from ._q_scoped_property_update_group import QScopedPropertyUpdateGroup
  from ._q_scoped_value_rollback import QScopedValueRollback
  from ._q_shared_data import QSharedData
  from ._q_socket_descriptor import QSocketDescriptor
  from ._q_static_byte_array_matcher_base import QStaticByteArrayMatcherBase
  from ._q_static_plugin import QStaticPlugin
  from ._q_string_converter_base import QStringConverterBase
  from ._q_string_tokenizer_base_base import QStringTokenizerBaseBase
  from ._q_sys_info import QSysInfo
  from ._q_thread_storage_data import QThreadStorageData
  from ._q_type_revision import QTypeRevision
  from ._q_v_l_a_base_base import QVLABaseBase
  from ._q_xml_stream_entity_declaration import QXmlStreamEntityDeclaration
  from ._q_xml_stream_notation_declaration import (
      QXmlStreamNotationDeclaration)
  from ._qfloat16 import qfloat16
  from ._q_abstract_concatenable import QAbstractConcatenable
  from ._q_basic_mutex import QBasicMutex
  from ._q_binding_storage import QBindingStorage
  from ._q_bit_array import QBitArray
  from ._q_byte_array import QByteArray
  from ._q_generic_return_argument import QGenericReturnArgument
  from ._q_line import QLine
  from ._q_margins_f import QMarginsF
  from ._q_meta_container import QMetaContainer
  from ._q_model_role_data_span import QModelRoleDataSpan
  from ._q_operating_system_version_unexported import (
      QOperatingSystemVersionUnexported)
  from ._q_partial_ordering import QPartialOrdering
  from ._q_point_f import QPointF
  from ._q_random_generator64 import QRandomGenerator64
  from ._q_recursive_mutex import QRecursiveMutex
  from ._q_semaphore import QSemaphore
  from ._q_size import QSize
  from ._q_unhandled_exception import QUnhandledException
  from ._q_abstract_native_event_filter import QAbstractNativeEventFilter
  from ._q_regular_expression_match import QRegularExpressionMatch
  from ._q_string_view import QStringView
  from ._q_any_string_view import QAnyStringView
  from ._q_regular_expression import QRegularExpression
  from ._q_string import QString
  from ._q_basic_read_write_lock import QBasicReadWriteLock
  from ._q_bit_ref import QBitRef
  from ._q_byte_array_matcher import QByteArrayMatcher
  from ._q_line_f import QLineF
  from ._q_meta_association import QMetaAssociation
  from ._q_meta_sequence import QMetaSequence
  from ._q_mutex import QMutex
  from ._q_mutex_locker import QMutexLocker
  from ._q_operating_system_version import QOperatingSystemVersion
  from ._q_rect import QRect
  from ._q_semaphore_releaser import QSemaphoreReleaser
  from ._q_size_f import QSizeF
  from ._q_associative_const_iterator import QAssociativeConstIterator
  from ._q_associative_iterator import QAssociativeIterator
  from ._q_command_line_option import QCommandLineOption
  from ._q_latin1_string import QLatin1String
  from ._q_latin1_string_matcher import QLatin1StringMatcher
  from ._q_lock_file import QLockFile
  from ._q_logging_category import QLoggingCategory
  from ._q_process_environment import QProcessEnvironment
  from ._q_property_binding_error import QPropertyBindingError
  from ._q_read_write_lock import QReadWriteLock
  from ._q_rect_f import QRectF
  from ._q_sequential_const_iterator import QSequentialConstIterator
  from ._q_sequential_iterator import QSequentialIterator
  from ._q_string_converter import QStringConverter
  from ._q_string_matcher import QStringMatcher
  from ._q_temporary_dir import QTemporaryDir
  from ._q_text_boundary_finder import QTextBoundaryFinder
  from ._q_time import QTime
  from ._q_url import QUrl
  from ._q_url_query import QUrlQuery
  from ._q_uuid import QUuid
  from ._q_version_number import QVersionNumber
  from ._q_xml_stream_attribute import QXmlStreamAttribute
  from ._q_xml_stream_attributes import QXmlStreamAttributes
  from ._q_xml_stream_entity_resolver import QXmlStreamEntityResolver
  from ._q_xml_stream_namespace_declaration import (
      QXmlStreamNamespaceDeclaration)
  from ._q_meta_object import QMetaObject
  from ._q_object import QObject
  from ._q_i_o_device import QIODevice
  from ._q_data_stream import QDataStream
  from ._q_model_index import QModelIndex
  from ._q_date_time import QDateTime
  from ._q_locale import QLocale
  from ._q_event import QEvent
  from ._q_json_array import QJsonArray
  from ._q_json_object import QJsonObject
  from ._q_cbor_stream_writer import QCborStreamWriter
  from ._q_debug import QDebug
  from ._q_meta_type import QMetaType
  from ._q_persistent_model_index import QPersistentModelIndex
  from ._q_variant import QVariant
  from ._q_basic_timer import QBasicTimer
  from ._q_cbor_stream_reader import QCborStreamReader
  from ._q_cbor_value import QCborValue
  from ._q_collator import QCollator
  from ._q_event_loop import QEventLoop
  from ._q_meta_method import QMetaMethod
  from ._q_meta_property import QMetaProperty
  from ._q_mime_data import QMimeData
  from ._q_socket_notifier import QSocketNotifier
  from ._q_text_stream import QTextStream
  from ._q_thread import QThread
  from ._q_time_zone import QTimeZone
  from ._q_abstract_event_dispatcher import QAbstractEventDispatcher
  from ._q_abstract_item_model import QAbstractItemModel
  from ._q_calendar import QCalendar
  from ._q_cbor_array import QCborArray
  from ._q_cbor_error import QCborError
  from ._q_cbor_map import QCborMap
  from ._q_cbor_value_const_ref import QCborValueConstRef
  from ._q_child_event import QChildEvent
  from ._q_date import QDate
  from ._q_easing_curve import QEasingCurve
  from ._q_json_document import QJsonDocument
  from ._q_json_value import QJsonValue
  from ._q_text_stream_manipulator import QTextStreamManipulator
  from ._q_timer_event import QTimerEvent
  from ._q_message_logger import QMessageLogger
  from ._q_read_locker import QReadLocker
  from ._q_string_decoder import QStringDecoder
  from ._q_string_encoder import QStringEncoder
  from ._q_wait_condition import QWaitCondition
  from ._q_write_locker import QWriteLocker
  from ._q_abstract_animation import QAbstractAnimation
  from ._q_abstract_event_dispatcher_v2 import QAbstractEventDispatcherV2
  from ._q_abstract_list_model import QAbstractListModel
  from ._q_abstract_table_model import QAbstractTableModel
  from ._q_associative_iterable import QAssociativeIterable
  from ._q_bluetooth_permission import QBluetoothPermission
  from ._q_buffer import QBuffer
  from ._q_calendar_permission import QCalendarPermission
  from ._q_cbor_value_ref import QCborValueRef
  from ._q_chrono_timer import QChronoTimer
  from ._q_concatenate_tables_proxy_model import QConcatenateTablesProxyModel
  from ._q_contacts_permission import QContactsPermission
  from ._q_cryptographic_hash import QCryptographicHash
  from ._q_debug_state_saver import QDebugStateSaver
  from ._q_dir_listing import QDirListing
  from ._q_dynamic_property_change_event import QDynamicPropertyChangeEvent
  from ._q_event_loop_locker import QEventLoopLocker
  from ._q_file_device import QFileDevice
  from ._q_file_selector import QFileSelector
  from ._q_file_system_watcher import QFileSystemWatcher
  from ._q_future_watcher_base import QFutureWatcherBase
  from ._q_item_selection_range import QItemSelectionRange
  from ._q_json_value_const_ref import QJsonValueConstRef
  from ._q_library import QLibrary
  from ._q_library_info import QLibraryInfo
  from ._q_location_permission import QLocationPermission
  from ._q_meta_enum import QMetaEnum
  from ._q_mime_type import QMimeType
  from ._q_native_ipc_key import QNativeIpcKey
  from ._q_no_debug import QNoDebug
  from ._q_object_cleanup_handler import QObjectCleanupHandler
  from ._q_permission import QPermission
  from ._q_process import QProcess
  from ._q_resource import QResource
  from ._q_sequential_iterable import QSequentialIterable
  from ._q_settings import QSettings
  from ._q_signal_blocker import QSignalBlocker
  from ._q_signal_mapper import QSignalMapper
  from ._q_standard_paths import QStandardPaths
  from ._q_thread_pool import QThreadPool
  from ._q_time_line import QTimeLine
  from ._q_timer import QTimer
  from ._q_translator import QTranslator
  from ._q_untyped_property_binding import QUntypedPropertyBinding
  from ._q_variant_const_pointer import QVariantConstPointer
  from ._q_xml_stream_reader import QXmlStreamReader
  from ._q_animation_driver import QAnimationDriver
  from ._q_file import QFile
  from ._q_item_selection import QItemSelection
  from ._q_item_selection_model import QItemSelectionModel
  from ._q_json_value_ref import QJsonValueRef
  from ._q_message_authentication_code import QMessageAuthenticationCode
  from ._q_pause_animation import QPauseAnimation
  from ._q_plugin_loader import QPluginLoader
  from ._q_property_observer import QPropertyObserver
  from ._q_range_model import QRangeModel
  from ._q_range_model_impl_base import QRangeModelImplBase
  from ._q_save_file import QSaveFile
  from ._q_shared_memory import QSharedMemory
  from ._q_string_list_model import QStringListModel
  from ._q_system_semaphore import QSystemSemaphore
  from ._q_variant_animation import QVariantAnimation
  from ._q_xml_stream_writer import QXmlStreamWriter
  from ._q_abstract_proxy_model import QAbstractProxyModel
  from ._q_animation_group import QAnimationGroup
  from ._q_dir import QDir
  from ._q_property_animation import QPropertyAnimation
  from ._q_property_notifier import QPropertyNotifier
  from ._q_temporary_file import QTemporaryFile
  from ._q_untyped_bindable import QUntypedBindable
  from ._q_core_application import QCoreApplication
  from ._q_post_event import QPostEvent
  from ._q_post_event_list import QPostEventList
  from ._q_dir_iterator import QDirIterator
  from ._q_future_interface_base import QFutureInterfaceBase
  from ._q_identity_proxy_model import QIdentityProxyModel
  from ._q_parallel_animation_group import QParallelAnimationGroup
  from ._q_sequential_animation_group import QSequentialAnimationGroup
  from ._q_sort_filter_proxy_model import QSortFilterProxyModel
  from ._q_storage_info import QStorageInfo
  from ._q_transpose_proxy_model import QTransposeProxyModel
  from ._q_command_line_parser import QCommandLineParser
  from ._q_file_info import QFileInfo
  from ._q_mime_database import QMimeDatabase
  from ._q_xml_stream_entity_declaration import QXmlStreamEntityDeclarations
  from ._q_xml_stream_notation_declaration import (
      QXmlStreamNotationDeclarations)
  from ._q_byte_array import QByteArrayList
  from ._q_byte_array import QIntHash
  from ._q_xml_stream_namespace_declaration import (
      QXmlStreamNamespaceDeclarations)
  from ._q_object import QObjectList
  from ._q_model_index import QModelIndexList
  from ._q_variant import QVariantList
  from ._q_variant import QVariantHash
  from ._q_variant import QVariantMap
  from ._q_file_info import QFileInfoList
  from ._q_install_message_handler import qInstallMessageHandler
  from ._q_add_post_routine import qAddPostRoutine
  from ._q_remove_post_routine import qRemovePostRoutine
  from ._q_version import qVersion
  from ._q_shared_build import qSharedBuild
  from ._q_app_name import qAppName
  from ._q_return_arg import qReturnArg
  from ._q_debug_function import qDebug
  from ._q_info import qInfo
  from ._q_warning import qWarning
  from ._q_register_resource_data import qRegisterResourceData
  from ._q_unregister_resource_data import qUnregisterResourceData
  from ._q_critical import qCritical
  from ._q_fatal import qFatal
  from ._q_c_debug import qCDebug
  from ._q_c_info import qCInfo
  from ._q_c_warning import qCWarning
  from ._q_c_critical import qCCritical
  from ._q_errno_warning import qErrnoWarning
  from ._q_set_message_pattern import qSetMessagePattern
  from ._q_format_log_message import qFormatLogMessage
  from ._q_environment_variable import qEnvironmentVariable
  from ._q_environment_variable_is_set import qEnvironmentVariableIsSet
  from ._q_environment_variable_is_empty import (
      qEnvironmentVariableIsEmpty)
  from ._q_environment_variable_int_value import (
      qEnvironmentVariableIntValue)
  from ._q_environment_variable_integer_value import (
      qEnvironmentVariableIntegerValue)
  from ._qgetenv import qgetenv
  from ._qputenv import qputenv
  from ._qunsetenv import qunsetenv
  from ._q_compress import qCompress
  from ._q_uncompress import qUncompress
  from ._q_checksum import qChecksum
  from ._q_sin import qSin
  from ._q_cos import qCos
  from ._q_tan import qTan
  from ._q_asin import qAsin
  from ._q_acos import qAcos
  from ._q_atan import qAtan
  from ._q_atan2 import qAtan2
  from ._q_sqrt import qSqrt
  from ._q_ln import qLn
  from ._q_exp import qExp
  from ._q_pow import qPow
  from ._q_fabs import qFabs
  from ._q_fast_sin import qFastSin
  from ._q_fast_cos import qFastCos
  from ._q_degrees_to_radians import qDegreesToRadians
  from ._q_radians_to_degrees import qRadiansToDegrees
  from ._q_hypot import qHypot
  from ._q_ceil import qCeil
  from ._q_floor import qFloor
  from ._q_round import qRound
  from ._q_round64 import qRound64
  from ._q_next_power_of_two import qNextPowerOfTwo
  from ._q_set_field_width import qSetFieldWidth
  from ._q_set_pad_char import qSetPadChar
  from ._q_set_real_number_precision import qSetRealNumberPrecision
  from ._q_fuzzy_compare import qFuzzyCompare
  from ._q_fuzzy_is_null import qFuzzyIsNull
  from ._q_is_null import qIsNull
  from ._q_is_finite import qIsFinite
  from ._q_is_inf import qIsInf
  from ._q_is_na_n import qIsNaN
  from ._q_inf import qInf
  from ._q_q_na_n import qQNaN
  from ._q_s_na_n import qSNaN
  from ._q_fp_classify import qFpClassify
  from ._q_float_distance import qFloatDistance
  from ._q_global_q_hash_seed import qGlobalQHashSeed
  from ._q_set_global_q_hash_seed import qSetGlobalQHashSeed
  from ._qt_tr_id import qtTrId
  from ._qt_tr_noop import QT_TR_NOOP
  from ._qt_tr_noop_utf8 import QT_TR_NOOP_UTF8
  from ._qt_translate_noop import QT_TRANSLATE_NOOP
  from ._qt_translate_noop_utf8 import QT_TRANSLATE_NOOP_UTF8
  from ._qt_translate_noop3 import QT_TRANSLATE_NOOP3
  from ._qt_translate_noop3_utf8 import QT_TRANSLATE_NOOP3_UTF8
  from ._qt_tr_n_noop import QT_TR_N_NOOP
  from ._qt_translate_n_noop import QT_TRANSLATE_N_NOOP
  from ._qt_translate_n_noop3 import QT_TRANSLATE_N_NOOP3
  from ._qt_trid_noop import QT_TRID_NOOP
  from ._qt_trid_n_noop import QT_TRID_N_NOOP
  from ._q_cbor_known_tags import QCborKnownTags
  from ._q_cbor_simple_type import QCborSimpleType
  from ._qt_msg_type import QtMsgType
  from . import QRangeModelDetails
  from . import QTest
  from . import Qt
  from . import QtFuture
  from . import QtGlobalStatic
  from . import QtMetaContainerPrivate
  from . import QtMocConstants
  from . import QtMocHelpers
  from . import QtSharedPointer
  from . import q20
  from . import qxp

  QtDebugMsg = QtMsgType.QtDebugMsg
  QtWarningMsg = QtMsgType.QtWarningMsg
  QtCriticalMsg = QtMsgType.QtCriticalMsg
  QtFatalMsg = QtMsgType.QtFatalMsg
  QtInfoMsg = QtMsgType.QtInfoMsg
  QtSystemMsg = QtMsgType.QtSystemMsg
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QList': '_q_list',
      'QStringList': '_q_string_list',
      'QSet': '_q_set',
      'QMap': '_q_map',
      'QHash': '_q_hash',
      'QMultiMap': '_q_multi_map',
      'QMultiHash': '_q_multi_hash',
      'QFuture': '_q_future',
      'QBindable': '_q_bindable',
      'QPropertyChangeHandler': '_q_property_change_handler',
      'QAdoptSharedDataTag': '_q_adopt_shared_data_tag',
      'QArrayData': '_q_array_data',
      'QAtomicInt': '_q_atomic_int',
      'QBindingStatus': '_q_binding_status',
      'QByteArrayView': '_q_byte_array_view',
      'QCameraPermission': '_q_camera_permission',
      'QCborParserError': '_q_cbor_parser_error',
      'QChar': '_q_char',
      'QCollatorSortKey': '_q_collator_sort_key',
      'QContiguousCacheData': '_q_contiguous_cache_data',
      'QDeadlineTimer': '_q_deadline_timer',
      'QElapsedTimer': '_q_elapsed_timer',
      'QException': '_q_exception',
      'QFactoryInterface': '_q_factory_interface',
      'QFlag': '_q_flag',
      'QGenericArgument': '_q_generic_argument',
      'QHashDummyValue': '_q_hash_dummy_value',
      'QHashSeed': '_q_hash_seed',
      'QIODeviceBase': '_q_i_o_device_base',
      'QIncompatibleFlag': '_q_incompatible_flag',
      'QInternal': '_q_internal',
      'QJsonParseError': '_q_json_parse_error',
      'QKeyCombination': '_q_key_combination',
      'QLatin1Char': '_q_latin1_char',
      'QMargins': '_q_margins',
      'QMessageLogContext': '_q_message_log_context',
      'QMetaClassInfo': '_q_meta_class_info',
      'QMetaMethodArgument': '_q_meta_method_argument',
      'QMetaMethodReturnArgument': '_q_meta_method_return_argument',
      'QMethodRawArguments': '_q_method_raw_arguments',
      'QMicrophonePermission': '_q_microphone_permission',
      'QModelRoleData': '_q_model_role_data',
      'QObjectData': '_q_object_data',
      'QOperatingSystemVersionBase': '_q_operating_system_version_base',
      'QPluginMetaData': '_q_plugin_meta_data',
      'QPoint': '_q_point',
      'QPropertyBindingSourceLocation':
          '_q_property_binding_source_location',
      'QPropertyObserverBase': '_q_property_observer_base',
      'QRandomGenerator': '_q_random_generator',
      'QRegularExpressionMatchIterator':
          '_q_regular_expression_match_iterator',
      'QRunnable': '_q_runnable',
      'QScopedPointerPodDeleter': '_q_scoped_pointer_pod_deleter',
      'QScopedPropertyUpdateGroup': '_q_scoped_property_update_group',
      'QScopedValueRollback': '_q_scoped_value_rollback',
      'QSharedData': '_q_shared_data',
      'QSocketDescriptor': '_q_socket_descriptor',
      'QStaticByteArrayMatcherBase': '_q_static_byte_array_matcher_base',
      'QStaticPlugin': '_q_static_plugin',
      'QStringConverterBase': '_q_string_converter_base',
      'QStringTokenizerBaseBase': '_q_string_tokenizer_base_base',
      'QSysInfo': '_q_sys_info',
      'QThreadStorageData': '_q_thread_storage_data',
      'QTypeRevision': '_q_type_revision',
      'QVLABaseBase': '_q_v_l_a_base_base',
      'QXmlStreamEntityDeclaration': '_q_xml_stream_entity_declaration',
      'QXmlStreamNotationDeclaration': '_q_xml_stream_notation_declaration',
      'qfloat16': '_qfloat16',
      'QAbstractConcatenable': '_q_abstract_concatenable',
      'QBasicMutex': '_q_basic_mutex',
      'QBindingStorage': '_q_binding_storage',
      'QBitArray': '_q_bit_array',
      'QByteArray': '_q_byte_array',
      'QGenericReturnArgument': '_q_generic_return_argument',
      'QLine': '_q_line',
      'QMarginsF': '_q_margins_f',
      'QMetaContainer': '_q_meta_container',
      'QModelRoleDataSpan': '_q_model_role_data_span',
      'QOperatingSystemVersionUnexported':
          '_q_operating_system_version_unexported',
      'QPartialOrdering': '_q_partial_ordering',
      'QPointF': '_q_point_f',
      'QRandomGenerator64': '_q_random_generator64',
      'QRecursiveMutex': '_q_recursive_mutex',
      'QSemaphore': '_q_semaphore',
      'QSize': '_q_size',
      'QUnhandledException': '_q_unhandled_exception',
      'QAbstractNativeEventFilter': '_q_abstract_native_event_filter',
      'QRegularExpressionMatch': '_q_regular_expression_match',
      'QStringView': '_q_string_view',
      'QAnyStringView': '_q_any_string_view',
      'QRegularExpression': '_q_regular_expression',
      'QString': '_q_string',
      'QBasicReadWriteLock': '_q_basic_read_write_lock',
      'QBitRef': '_q_bit_ref',
      'QByteArrayMatcher': '_q_byte_array_matcher',
      'QLineF': '_q_line_f',
      'QMetaAssociation': '_q_meta_association',
      'QMetaSequence': '_q_meta_sequence',
      'QMutex': '_q_mutex',
      'QMutexLocker': '_q_mutex_locker',
      'QOperatingSystemVersion': '_q_operating_system_version',
      'QRect': '_q_rect',
      'QSemaphoreReleaser': '_q_semaphore_releaser',
      'QSizeF': '_q_size_f',
      'QAssociativeConstIterator': '_q_associative_const_iterator',
      'QAssociativeIterator': '_q_associative_iterator',
      'QCommandLineOption': '_q_command_line_option',
      'QLatin1String': '_q_latin1_string',
      'QLatin1StringMatcher': '_q_latin1_string_matcher',
      'QLockFile': '_q_lock_file',
      'QLoggingCategory': '_q_logging_category',
      'QProcessEnvironment': '_q_process_environment',
      'QPropertyBindingError': '_q_property_binding_error',
      'QReadWriteLock': '_q_read_write_lock',
      'QRectF': '_q_rect_f',
      'QSequentialConstIterator': '_q_sequential_const_iterator',
      'QSequentialIterator': '_q_sequential_iterator',
      'QStringConverter': '_q_string_converter',
      'QStringMatcher': '_q_string_matcher',
      'QTemporaryDir': '_q_temporary_dir',
      'QTextBoundaryFinder': '_q_text_boundary_finder',
      'QTime': '_q_time',
      'QUrl': '_q_url',
      'QUrlQuery': '_q_url_query',
      'QUuid': '_q_uuid',
      'QVersionNumber': '_q_version_number',
      'QXmlStreamAttribute': '_q_xml_stream_attribute',
      'QXmlStreamAttributes': '_q_xml_stream_attributes',
      'QXmlStreamEntityResolver': '_q_xml_stream_entity_resolver',
      'QXmlStreamNamespaceDeclaration':
          '_q_xml_stream_namespace_declaration',
      'QMetaObject': '_q_meta_object',
      'QObject': '_q_object',
      'QIODevice': '_q_i_o_device',
      'QDataStream': '_q_data_stream',
      'QModelIndex': '_q_model_index',
      'QDateTime': '_q_date_time',
      'QLocale': '_q_locale',
      'QEvent': '_q_event',
      'QJsonArray': '_q_json_array',
      'QJsonObject': '_q_json_object',
      'QCborStreamWriter': '_q_cbor_stream_writer',
      'QDebug': '_q_debug',
      'QMetaType': '_q_meta_type',
      'QPersistentModelIndex': '_q_persistent_model_index',
      'QVariant': '_q_variant',
      'QBasicTimer': '_q_basic_timer',
      'QCborStreamReader': '_q_cbor_stream_reader',
      'QCborValue': '_q_cbor_value',
      'QCollator': '_q_collator',
      'QEventLoop': '_q_event_loop',
      'QMetaMethod': '_q_meta_method',
      'QMetaProperty': '_q_meta_property',
      'QMimeData': '_q_mime_data',
      'QSocketNotifier': '_q_socket_notifier',
      'QTextStream': '_q_text_stream',
      'QThread': '_q_thread',
      'QTimeZone': '_q_time_zone',
      'QAbstractEventDispatcher': '_q_abstract_event_dispatcher',
      'QAbstractItemModel': '_q_abstract_item_model',
      'QCalendar': '_q_calendar',
      'QCborArray': '_q_cbor_array',
      'QCborError': '_q_cbor_error',
      'QCborMap': '_q_cbor_map',
      'QCborValueConstRef': '_q_cbor_value_const_ref',
      'QChildEvent': '_q_child_event',
      'QDate': '_q_date',
      'QEasingCurve': '_q_easing_curve',
      'QJsonDocument': '_q_json_document',
      'QJsonValue': '_q_json_value',
      'QTextStreamManipulator': '_q_text_stream_manipulator',
      'QTimerEvent': '_q_timer_event',
      'QMessageLogger': '_q_message_logger',
      'QReadLocker': '_q_read_locker',
      'QStringDecoder': '_q_string_decoder',
      'QStringEncoder': '_q_string_encoder',
      'QWaitCondition': '_q_wait_condition',
      'QWriteLocker': '_q_write_locker',
      'QAbstractAnimation': '_q_abstract_animation',
      'QAbstractEventDispatcherV2': '_q_abstract_event_dispatcher_v2',
      'QAbstractListModel': '_q_abstract_list_model',
      'QAbstractTableModel': '_q_abstract_table_model',
      'QAssociativeIterable': '_q_associative_iterable',
      'QBluetoothPermission': '_q_bluetooth_permission',
      'QBuffer': '_q_buffer',
      'QCalendarPermission': '_q_calendar_permission',
      'QCborValueRef': '_q_cbor_value_ref',
      'QChronoTimer': '_q_chrono_timer',
      'QConcatenateTablesProxyModel': '_q_concatenate_tables_proxy_model',
      'QContactsPermission': '_q_contacts_permission',
      'QCryptographicHash': '_q_cryptographic_hash',
      'QDebugStateSaver': '_q_debug_state_saver',
      'QDirListing': '_q_dir_listing',
      'QDynamicPropertyChangeEvent': '_q_dynamic_property_change_event',
      'QEventLoopLocker': '_q_event_loop_locker',
      'QFileDevice': '_q_file_device',
      'QFileSelector': '_q_file_selector',
      'QFileSystemWatcher': '_q_file_system_watcher',
      'QFutureWatcherBase': '_q_future_watcher_base',
      'QItemSelectionRange': '_q_item_selection_range',
      'QJsonValueConstRef': '_q_json_value_const_ref',
      'QLibrary': '_q_library',
      'QLibraryInfo': '_q_library_info',
      'QLocationPermission': '_q_location_permission',
      'QMetaEnum': '_q_meta_enum',
      'QMimeType': '_q_mime_type',
      'QNativeIpcKey': '_q_native_ipc_key',
      'QNoDebug': '_q_no_debug',
      'QObjectCleanupHandler': '_q_object_cleanup_handler',
      'QPermission': '_q_permission',
      'QProcess': '_q_process',
      'QResource': '_q_resource',
      'QSequentialIterable': '_q_sequential_iterable',
      'QSettings': '_q_settings',
      'QSignalBlocker': '_q_signal_blocker',
      'QSignalMapper': '_q_signal_mapper',
      'QStandardPaths': '_q_standard_paths',
      'QThreadPool': '_q_thread_pool',
      'QTimeLine': '_q_time_line',
      'QTimer': '_q_timer',
      'QTranslator': '_q_translator',
      'QUntypedPropertyBinding': '_q_untyped_property_binding',
      'QVariantConstPointer': '_q_variant_const_pointer',
      'QXmlStreamReader': '_q_xml_stream_reader',
      'QAnimationDriver': '_q_animation_driver',
      'QFile': '_q_file',
      'QItemSelection': '_q_item_selection',
      'QItemSelectionModel': '_q_item_selection_model',
      'QJsonValueRef': '_q_json_value_ref',
      'QMessageAuthenticationCode': '_q_message_authentication_code',
      'QPauseAnimation': '_q_pause_animation',
      'QPluginLoader': '_q_plugin_loader',
      'QPropertyObserver': '_q_property_observer',
      'QRangeModel': '_q_range_model',
      'QRangeModelImplBase': '_q_range_model_impl_base',
      'QSaveFile': '_q_save_file',
      'QSharedMemory': '_q_shared_memory',
      'QStringListModel': '_q_string_list_model',
      'QSystemSemaphore': '_q_system_semaphore',
      'QVariantAnimation': '_q_variant_animation',
      'QXmlStreamWriter': '_q_xml_stream_writer',
      'QAbstractProxyModel': '_q_abstract_proxy_model',
      'QAnimationGroup': '_q_animation_group',
      'QDir': '_q_dir',
      'QPropertyAnimation': '_q_property_animation',
      'QPropertyNotifier': '_q_property_notifier',
      'QTemporaryFile': '_q_temporary_file',
      'QUntypedBindable': '_q_untyped_bindable',
      'QCoreApplication': '_q_core_application',
      'QPostEvent': '_q_post_event',
      'QPostEventList': '_q_post_event_list',
      'QDirIterator': '_q_dir_iterator',
      'QFutureInterfaceBase': '_q_future_interface_base',
      'QIdentityProxyModel': '_q_identity_proxy_model',
      'QParallelAnimationGroup': '_q_parallel_animation_group',
      'QSequentialAnimationGroup': '_q_sequential_animation_group',
      'QSortFilterProxyModel': '_q_sort_filter_proxy_model',
      'QStorageInfo': '_q_storage_info',
      'QTransposeProxyModel': '_q_transpose_proxy_model',
      'QCommandLineParser': '_q_command_line_parser',
      'QFileInfo': '_q_file_info',
      'QMimeDatabase': '_q_mime_database',
      'QXmlStreamEntityDeclarations': '_q_xml_stream_entity_declaration',
      'QXmlStreamNotationDeclarations': '_q_xml_stream_notation_declaration',
      'QByteArrayList': '_q_byte_array',
      'QIntHash': '_q_byte_array',
      'QXmlStreamNamespaceDeclarations':
          '_q_xml_stream_namespace_declaration',
      'QObjectList': '_q_object',
      'QModelIndexList': '_q_model_index',
      'QVariantList': '_q_variant',
      'QVariantHash': '_q_variant',
      'QVariantMap': '_q_variant',
      'QFileInfoList': '_q_file_info',
      'qInstallMessageHandler': '_q_install_message_handler',
      'qAddPostRoutine': '_q_add_post_routine',
      'qRemovePostRoutine': '_q_remove_post_routine',
      'qVersion': '_q_version',
      'qSharedBuild': '_q_shared_build',
      'qAppName': '_q_app_name',
      'qReturnArg': '_q_return_arg',
      'qDebug': '_q_debug_function',
      'qInfo': '_q_info',
      'qWarning': '_q_warning',
      'qRegisterResourceData': '_q_register_resource_data',
      'qUnregisterResourceData': '_q_unregister_resource_data',
      'qCritical': '_q_critical',
      'qFatal': '_q_fatal',
      'qCDebug': '_q_c_debug',
      'qCInfo': '_q_c_info',
      'qCWarning': '_q_c_warning',
      'qCCritical': '_q_c_critical',
      'qErrnoWarning': '_q_errno_warning',
      'qSetMessagePattern': '_q_set_message_pattern',
      'qFormatLogMessage': '_q_format_log_message',
      'qEnvironmentVariable': '_q_environment_variable',
      'qEnvironmentVariableIsSet': '_q_environment_variable_is_set',
      'qEnvironmentVariableIsEmpty': '_q_environment_variable_is_empty',
      'qEnvironmentVariableIntValue': '_q_environment_variable_int_value',
      'qEnvironmentVariableIntegerValue':
          '_q_environment_variable_integer_value',
      'qgetenv': '_qgetenv',
      'qputenv': '_qputenv',
      'qunsetenv': '_qunsetenv',
      'qCompress': '_q_compress',
      'qUncompress': '_q_uncompress',
      'qChecksum': '_q_checksum',
      'qSin': '_q_sin',
      'qCos': '_q_cos',
      'qTan': '_q_tan',
      'qAsin': '_q_asin',
      'qAcos': '_q_acos',
      'qAtan': '_q_atan',
      'qAtan2': '_q_atan2',
      'qSqrt': '_q_sqrt',
      'qLn': '_q_ln',
      'qExp': '_q_exp',
      'qPow': '_q_pow',
      'qFabs': '_q_fabs',
      'qFastSin': '_q_fast_sin',
      'qFastCos': '_q_fast_cos',
      'qDegreesToRadians': '_q_degrees_to_radians',
      'qRadiansToDegrees': '_q_radians_to_degrees',
      'qHypot': '_q_hypot',
      'qCeil': '_q_ceil',
      'qFloor': '_q_floor',
      'qRound': '_q_round',
      'qRound64': '_q_round64',
      'qNextPowerOfTwo': '_q_next_power_of_two',
      'qSetFieldWidth': '_q_set_field_width',
      'qSetPadChar': '_q_set_pad_char',
      'qSetRealNumberPrecision': '_q_set_real_number_precision',
      'qFuzzyCompare': '_q_fuzzy_compare',
      'qFuzzyIsNull': '_q_fuzzy_is_null',
      'qIsNull': '_q_is_null',
      'qIsFinite': '_q_is_finite',
      'qIsInf': '_q_is_inf',
      'qIsNaN': '_q_is_na_n',
      'qInf': '_q_inf',
      'qQNaN': '_q_q_na_n',
      'qSNaN': '_q_s_na_n',
      'qFpClassify': '_q_fp_classify',
      'qFloatDistance': '_q_float_distance',
      'qGlobalQHashSeed': '_q_global_q_hash_seed',
      'qSetGlobalQHashSeed': '_q_set_global_q_hash_seed',
      'qtTrId': '_qt_tr_id',
      'QT_TR_NOOP': '_qt_tr_noop',
      'QT_TR_NOOP_UTF8': '_qt_tr_noop_utf8',
      'QT_TRANSLATE_NOOP': '_qt_translate_noop',
      'QT_TRANSLATE_NOOP_UTF8': '_qt_translate_noop_utf8',
      'QT_TRANSLATE_NOOP3': '_qt_translate_noop3',
      'QT_TRANSLATE_NOOP3_UTF8': '_qt_translate_noop3_utf8',
      'QT_TR_N_NOOP': '_qt_tr_n_noop',
      'QT_TRANSLATE_N_NOOP': '_qt_translate_n_noop',
      'QT_TRANSLATE_N_NOOP3': '_qt_translate_n_noop3',
      'QT_TRID_NOOP': '_qt_trid_noop',
      'QT_TRID_N_NOOP': '_qt_trid_n_noop',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {
      'QCborKnownTags': '_q_cbor_known_tags',
      'QCborSimpleType': '_q_cbor_simple_type',
      'QtMsgType': '_qt_msg_type',
  }
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {
      'QtDebugMsg': 'QtMsgType',
      'QtWarningMsg': 'QtMsgType',
      'QtCriticalMsg': 'QtMsgType',
      'QtFatalMsg': 'QtMsgType',
      'QtInfoMsg': 'QtMsgType',
      'QtSystemMsg': 'QtMsgType',
  }
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = (
      'QRangeModelDetails',
      'QTest',
      'Qt',
      'QtFuture',
      'QtGlobalStatic',
      'QtMetaContainerPrivate',
      'QtMocConstants',
      'QtMocHelpers',
      'QtSharedPointer',
      'q20',
      'qxp',
  )
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_q_abstract_event_dispatcher',
       'QAbstractEventDispatcher.TimerInfo'):
          'QAbstractEventDispatcher.TimerInfo',
      ('_q_abstract_event_dispatcher',
       'QAbstractEventDispatcher.TimerInfoV2'):
          'QAbstractEventDispatcher.TimerInfoV2',
      ('_q_byte_array',
       'QByteArray.FromBase64Result'):
          'QByteArray.FromBase64Result',
      ('_q_byte_array',
       'QByteArray.const_reverse_iterator'):
          'QByteArray.const_reverse_iterator',
      ('_q_calendar', 'QCalendar.SystemId'): 'QCalendar.SystemId',
      ('_q_calendar', 'QCalendar.YearMonthDay'): 'QCalendar.YearMonthDay',
      ('_q_cbor_array',
       'QCborArray.ConstIterator'):
          'QCborArray.ConstIterator',
      ('_q_cbor_array', 'QCborArray.Iterator'): 'QCborArray.Iterator',
      ('_q_cbor_map', 'QCborMap.ConstIterator'): 'QCborMap.ConstIterator',
      ('_q_cbor_map', 'QCborMap.Iterator'): 'QCborMap.Iterator',
      ('_q_cbor_map',
       'QCborMap.const_key_value_iterator'):
          'QCborMap.const_key_value_iterator',
      ('_q_cbor_map',
       'QCborMap.key_value_iterator'):
          'QCborMap.key_value_iterator',
      ('_q_dir_listing', 'QDirListing.DirEntry'): 'QDirListing.DirEntry',
      ('_q_dir_listing',
       'QDirListing.const_iterator'):
          'QDirListing.const_iterator',
      ('_q_dir_listing', 'QDirListing.sentinel'): 'QDirListing.sentinel',
      ('_q_event', 'QEvent.InputEventTag'): 'QEvent.InputEventTag',
      ('_q_event', 'QEvent.PointerEventTag'): 'QEvent.PointerEventTag',
      ('_q_event',
       'QEvent.SinglePointEventTag'):
          'QEvent.SinglePointEventTag',
      ('_q_json_array',
       'QJsonArray.const_iterator'):
          'QJsonArray.const_iterator',
      ('_q_json_array', 'QJsonArray.iterator'): 'QJsonArray.iterator',
      ('_q_json_object',
       'QJsonObject.const_iterator'):
          'QJsonObject.const_iterator',
      ('_q_json_object', 'QJsonObject.iterator'): 'QJsonObject.iterator',
      ('_q_meta_method', 'QMetaMethod.Data'): 'QMetaMethod.Data',
      ('_q_meta_object', 'QMetaObject.Connection'): 'QMetaObject.Connection',
      ('_q_meta_object', 'QMetaObject.Data'): 'QMetaObject.Data',
      ('_q_meta_object', 'QMetaObject.SuperData'): 'QMetaObject.SuperData',
      ('_q_plugin_meta_data',
       'QPluginMetaData.ElfNoteHeader'):
          'QPluginMetaData.ElfNoteHeader',
      ('_q_plugin_meta_data',
       'QPluginMetaData.Header'):
          'QPluginMetaData.Header',
      ('_q_plugin_meta_data',
       'QPluginMetaData.MagicHeader'):
          'QPluginMetaData.MagicHeader',
      ('_q_process',
       'QProcess.UnixProcessParameters'):
          'QProcess.UnixProcessParameters',
      ('_q_string',
       'QString.const_reverse_iterator'):
          'QString.const_reverse_iterator',
      ('_q_string_converter',
       'QStringConverter.Interface'):
          'QStringConverter.Interface',
      ('_q_string_converter_base',
       'QStringConverterBase.State'):
          'QStringConverterBase.State',
      ('_q_string_tokenizer_base_base',
       'QStringTokenizerBaseBase.tokenizer_state'):
          'QStringTokenizerBaseBase.tokenizer_state',
      ('_q_time_zone', 'QTimeZone.OffsetData'): 'QTimeZone.OffsetData',
      ('_q_uuid', 'QUuid.Id128Bytes'): 'QUuid.Id128Bytes',
      ('_q_v_l_a_base_base',
       'QVLABaseBase.free_deleter'):
          'QVLABaseBase.free_deleter',
      ('_q_variant', 'QVariant.Private'): 'QVariant.Private',
      ('_q_variant', 'QVariant.PrivateShared'): 'QVariant.PrivateShared',
      ('_q_version_number',
       'QVersionNumber.const_iterator'):
          'QVersionNumber.const_iterator',
      ('_q_version_number',
       'QVersionNumber.const_reverse_iterator'):
          'QVersionNumber.const_reverse_iterator',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtCore import QList'. Python calls this for a name the
    package does not hold yet. A class is brought in with its file, which
    brings in the files that class needs and no others. A namespace is a
    package of its own. A member of an enumerating class is taken from that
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
