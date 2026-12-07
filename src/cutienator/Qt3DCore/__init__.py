"""
The 'cutienator.Qt3DCore' package provides the cute classes of the part
of Qt named Qt3DCore, under the name PySide6 has for it.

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
    'Qt3DCore',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from . import Qt3DCore
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
  __class_files__ = {
  }
  #  The namespaces of the part, each a package of its own.
  __space_packages__ = ('Qt3DCore',)
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_qt3_d_core__aligned_allocator',
       'AlignedAllocator'):
          'Qt3DCore.AlignedAllocator',
      ('_qt3_d_core__aspect_task_runnable',
       'AspectTaskRunnable'):
          'Qt3DCore.AspectTaskRunnable',
      ('_qt3_d_core__bounding_volume_calculator',
       'BoundingVolumeCalculator'):
          'Qt3DCore.BoundingVolumeCalculator',
      ('_qt3_d_core__bounding_volume_compute_data',
       'BoundingVolumeComputeData'):
          'Qt3DCore.BoundingVolumeComputeData',
      ('_qt3_d_core__bounding_volume_compute_result',
       'BoundingVolumeComputeResult'):
          'Qt3DCore.BoundingVolumeComputeResult',
      ('_qt3_d_core__bounding_volume_job_processor',
       'BoundingVolumeJobProcessor'):
          'Qt3DCore.BoundingVolumeJobProcessor',
      ('_qt3_d_core__buffer_info', 'BufferInfo'): 'Qt3DCore.BufferInfo',
      ('_qt3_d_core__calculate_bounding_volume_job',
       'CalculateBoundingVolumeJob'):
          'Qt3DCore.CalculateBoundingVolumeJob',
      ('_qt3_d_core__component_relationship_change',
       'ComponentRelationshipChange'):
          'Qt3DCore.ComponentRelationshipChange',
      ('_qt3_d_core__core_settings',
       'CoreSettings'):
          'Qt3DCore.CoreSettings',
      ('_qt3_d_core__core_settings_functor',
       'CoreSettingsFunctor'):
          'Qt3DCore.CoreSettingsFunctor',
      ('_qt3_d_core__debug__aspect_command_debugger',
       'AspectCommandDebugger'):
          'Qt3DCore.Debug.AspectCommandDebugger',
      ('_qt3_d_core__debug__aspect_command_debugger',
       'AspectCommandDebugger.ReadBuffer'):
          'Qt3DCore.Debug.AspectCommandDebugger.ReadBuffer',
      ('_qt3_d_core__debug__asynchronous_command_reply',
       'AsynchronousCommandReply'):
          'Qt3DCore.Debug.AsynchronousCommandReply',
      ('_qt3_d_core__job_id', 'JobId'): 'Qt3DCore.JobId',
      ('_qt3_d_core__joint_names_and_local_poses',
       'JointNamesAndLocalPoses'):
          'Qt3DCore.JointNamesAndLocalPoses',
      ('_qt3_d_core__node_post_constructor_init',
       'NodePostConstructorInit'):
          'Qt3DCore.NodePostConstructorInit',
      ('_qt3_d_core__node_tree_change',
       'NodeTreeChange'):
          'Qt3DCore.NodeTreeChange',
      ('_qt3_d_core__null_open_g_l_information_service',
       'NullOpenGLInformationService'):
          'Qt3DCore.NullOpenGLInformationService',
      ('_qt3_d_core__property_change_handler_base',
       'PropertyChangeHandlerBase'):
          'Qt3DCore.PropertyChangeHandlerBase',
      ('_qt3_d_core__q_abstract_aspect',
       'QAbstractAspect'):
          'Qt3DCore.QAbstractAspect',
      ('_qt3_d_core__q_abstract_aspect_job_manager',
       'QAbstractAspectJobManager'):
          'Qt3DCore.QAbstractAspectJobManager',
      ('_qt3_d_core__q_abstract_aspect_private',
       'QAbstractAspectPrivate'):
          'Qt3DCore.QAbstractAspectPrivate',
      ('_qt3_d_core__q_abstract_frame_advance_service',
       'QAbstractFrameAdvanceService'):
          'Qt3DCore.QAbstractFrameAdvanceService',
      ('_qt3_d_core__q_abstract_frame_advance_service_private',
       'QAbstractFrameAdvanceServicePrivate'):
          'Qt3DCore.QAbstractFrameAdvanceServicePrivate',
      ('_qt3_d_core__q_abstract_front_end_node_manager',
       'QAbstractFrontEndNodeManager'):
          'Qt3DCore.QAbstractFrontEndNodeManager',
      ('_qt3_d_core__q_abstract_functor',
       'QAbstractFunctor'):
          'Qt3DCore.QAbstractFunctor',
      ('_qt3_d_core__q_abstract_node_factory',
       'QAbstractNodeFactory'):
          'Qt3DCore.QAbstractNodeFactory',
      ('_qt3_d_core__q_abstract_service_provider',
       'QAbstractServiceProvider'):
          'Qt3DCore.QAbstractServiceProvider',
      ('_qt3_d_core__q_abstract_service_provider_private',
       'QAbstractServiceProviderPrivate'):
          'Qt3DCore.QAbstractServiceProviderPrivate',
      ('_qt3_d_core__q_abstract_skeleton',
       'QAbstractSkeleton'):
          'Qt3DCore.QAbstractSkeleton',
      ('_qt3_d_core__q_abstract_skeleton_private',
       'QAbstractSkeletonPrivate'):
          'Qt3DCore.QAbstractSkeletonPrivate',
      ('_qt3_d_core__q_armature', 'QArmature'): 'Qt3DCore.QArmature',
      ('_qt3_d_core__q_armature_data',
       'QArmatureData'):
          'Qt3DCore.QArmatureData',
      ('_qt3_d_core__q_armature_private',
       'QArmaturePrivate'):
          'Qt3DCore.QArmaturePrivate',
      ('_qt3_d_core__q_aspect_engine',
       'QAspectEngine'):
          'Qt3DCore.QAspectEngine',
      ('_qt3_d_core__q_aspect_engine_private',
       'QAspectEnginePrivate'):
          'Qt3DCore.QAspectEnginePrivate',
      ('_qt3_d_core__q_aspect_factory',
       'QAspectFactory'):
          'Qt3DCore.QAspectFactory',
      ('_qt3_d_core__q_aspect_job', 'QAspectJob'): 'Qt3DCore.QAspectJob',
      ('_qt3_d_core__q_aspect_job_manager',
       'QAspectJobManager'):
          'Qt3DCore.QAspectJobManager',
      ('_qt3_d_core__q_aspect_job_private',
       'QAspectJobPrivate'):
          'Qt3DCore.QAspectJobPrivate',
      ('_qt3_d_core__q_aspect_job_provider_interface',
       'QAspectJobProviderInterface'):
          'Qt3DCore.QAspectJobProviderInterface',
      ('_qt3_d_core__q_aspect_manager',
       'QAspectManager'):
          'Qt3DCore.QAspectManager',
      ('_qt3_d_core__q_attribute', 'QAttribute'): 'Qt3DCore.QAttribute',
      ('_qt3_d_core__q_attribute_private',
       'QAttributePrivate'):
          'Qt3DCore.QAttributePrivate',
      ('_qt3_d_core__q_backend_node',
       'QBackendNode'):
          'Qt3DCore.QBackendNode',
      ('_qt3_d_core__q_backend_node_mapper',
       'QBackendNodeMapper'):
          'Qt3DCore.QBackendNodeMapper',
      ('_qt3_d_core__q_backend_node_private',
       'QBackendNodePrivate'):
          'Qt3DCore.QBackendNodePrivate',
      ('_qt3_d_core__q_bounding_volume',
       'QBoundingVolume'):
          'Qt3DCore.QBoundingVolume',
      ('_qt3_d_core__q_bounding_volume_private',
       'QBoundingVolumePrivate'):
          'Qt3DCore.QBoundingVolumePrivate',
      ('_qt3_d_core__q_buffer', 'QBuffer'): 'Qt3DCore.QBuffer',
      ('_qt3_d_core__q_buffer_private',
       'QBufferPrivate'):
          'Qt3DCore.QBufferPrivate',
      ('_qt3_d_core__q_buffer_update',
       'QBufferUpdate'):
          'Qt3DCore.QBufferUpdate',
      ('_qt3_d_core__q_change_arbiter',
       'QChangeArbiter'):
          'Qt3DCore.QChangeArbiter',
      ('_qt3_d_core__q_component', 'QComponent'): 'Qt3DCore.QComponent',
      ('_qt3_d_core__q_component_private',
       'QComponentPrivate'):
          'Qt3DCore.QComponentPrivate',
      ('_qt3_d_core__q_core_aspect', 'QCoreAspect'): 'Qt3DCore.QCoreAspect',
      ('_qt3_d_core__q_core_aspect_private',
       'QCoreAspectPrivate'):
          'Qt3DCore.QCoreAspectPrivate',
      ('_qt3_d_core__q_core_settings',
       'QCoreSettings'):
          'Qt3DCore.QCoreSettings',
      ('_qt3_d_core__q_core_settings_private',
       'QCoreSettingsPrivate'):
          'Qt3DCore.QCoreSettingsPrivate',
      ('_qt3_d_core__q_destruction_id_and_type_collector',
       'QDestructionIdAndTypeCollector'):
          'Qt3DCore.QDestructionIdAndTypeCollector',
      ('_qt3_d_core__q_download_helper_service',
       'QDownloadHelperService'):
          'Qt3DCore.QDownloadHelperService',
      ('_qt3_d_core__q_download_network_worker',
       'QDownloadNetworkWorker'):
          'Qt3DCore.QDownloadNetworkWorker',
      ('_qt3_d_core__q_download_request',
       'QDownloadRequest'):
          'Qt3DCore.QDownloadRequest',
      ('_qt3_d_core__q_entity', 'QEntity'): 'Qt3DCore.QEntity',
      ('_qt3_d_core__q_entity_private',
       'QEntityPrivate'):
          'Qt3DCore.QEntityPrivate',
      ('_qt3_d_core__q_event_filter_service',
       'QEventFilterService'):
          'Qt3DCore.QEventFilterService',
      ('_qt3_d_core__q_geometry', 'QGeometry'): 'Qt3DCore.QGeometry',
      ('_qt3_d_core__q_geometry_factory',
       'QGeometryFactory'):
          'Qt3DCore.QGeometryFactory',
      ('_qt3_d_core__q_geometry_private',
       'QGeometryPrivate'):
          'Qt3DCore.QGeometryPrivate',
      ('_qt3_d_core__q_geometry_view',
       'QGeometryView'):
          'Qt3DCore.QGeometryView',
      ('_qt3_d_core__q_geometry_view_private',
       'QGeometryViewPrivate'):
          'Qt3DCore.QGeometryViewPrivate',
      ('_qt3_d_core__q_joint', 'QJoint'): 'Qt3DCore.QJoint',
      ('_qt3_d_core__q_joint_data', 'QJointData'): 'Qt3DCore.QJointData',
      ('_qt3_d_core__q_joint_private',
       'QJointPrivate'):
          'Qt3DCore.QJointPrivate',
      ('_qt3_d_core__q_node', 'QNode'): 'Qt3DCore.QNode',
      ('_qt3_d_core__q_node_id', 'QNodeId'): 'Qt3DCore.QNodeId',
      ('_qt3_d_core__q_node_id_type_pair',
       'QNodeIdTypePair'):
          'Qt3DCore.QNodeIdTypePair',
      ('_qt3_d_core__q_node_private',
       'QNodePrivate'):
          'Qt3DCore.QNodePrivate',
      ('_qt3_d_core__q_node_visitor',
       'QNodeVisitor'):
          'Qt3DCore.QNodeVisitor',
      ('_qt3_d_core__q_open_g_l_information_service',
       'QOpenGLInformationService'):
          'Qt3DCore.QOpenGLInformationService',
      ('_qt3_d_core__q_open_g_l_information_service_private',
       'QOpenGLInformationServicePrivate'):
          'Qt3DCore.QOpenGLInformationServicePrivate',
      ('_qt3_d_core__q_scene', 'QScene'): 'Qt3DCore.QScene',
      ('_qt3_d_core__q_scheduler', 'QScheduler'): 'Qt3DCore.QScheduler',
      ('_qt3_d_core__q_service_locator',
       'QServiceLocator'):
          'Qt3DCore.QServiceLocator',
      ('_qt3_d_core__q_skeleton', 'QSkeleton'): 'Qt3DCore.QSkeleton',
      ('_qt3_d_core__q_skeleton_data',
       'QSkeletonData'):
          'Qt3DCore.QSkeletonData',
      ('_qt3_d_core__q_skeleton_loader',
       'QSkeletonLoader'):
          'Qt3DCore.QSkeletonLoader',
      ('_qt3_d_core__q_skeleton_loader_data',
       'QSkeletonLoaderData'):
          'Qt3DCore.QSkeletonLoaderData',
      ('_qt3_d_core__q_skeleton_loader_private',
       'QSkeletonLoaderPrivate'):
          'Qt3DCore.QSkeletonLoaderPrivate',
      ('_qt3_d_core__q_skeleton_private',
       'QSkeletonPrivate'):
          'Qt3DCore.QSkeletonPrivate',
      ('_qt3_d_core__q_system_information_service',
       'QSystemInformationService'):
          'Qt3DCore.QSystemInformationService',
      ('_qt3_d_core__q_system_information_service_private',
       'QSystemInformationServicePrivate'):
          'Qt3DCore.QSystemInformationServicePrivate',
      ('_qt3_d_core__q_system_information_service_private',
       'QSystemInformationServicePrivate.JobRunStats'):
          'Qt3DCore.QSystemInformationServicePrivate.JobRunStats',
      ('_qt3_d_core__q_task_logger', 'QTaskLogger'): 'Qt3DCore.QTaskLogger',
      ('_qt3_d_core__q_thread_pooler',
       'QThreadPooler'):
          'Qt3DCore.QThreadPooler',
      ('_qt3_d_core__q_tick_clock', 'QTickClock'): 'Qt3DCore.QTickClock',
      ('_qt3_d_core__q_tick_clock_service',
       'QTickClockService'):
          'Qt3DCore.QTickClockService',
      ('_qt3_d_core__q_transform', 'QTransform'): 'Qt3DCore.QTransform',
      ('_qt3_d_core__q_transform_data',
       'QTransformData'):
          'Qt3DCore.QTransformData',
      ('_qt3_d_core__q_transform_private',
       'QTransformPrivate'):
          'Qt3DCore.QTransformPrivate',
      ('_qt3_d_core__q_url_helper', 'QUrlHelper'): 'Qt3DCore.QUrlHelper',
      ('_qt3_d_core__runnable_interface',
       'RunnableInterface'):
          'Qt3DCore.RunnableInterface',
      ('_qt3_d_core__sqt', 'Sqt'): 'Qt3DCore.Sqt',
      ('_qt3_d_core__sync_task_runnable',
       'SyncTaskRunnable'):
          'Qt3DCore.SyncTaskRunnable',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.Qt3DCore import Qt3DCore'. Python calls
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
