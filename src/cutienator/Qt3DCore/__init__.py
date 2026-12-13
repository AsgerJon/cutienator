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
    'QAbstractFunctor',
    'QAspectJob',
    'QBackendNode',
    'QBackendNodeMapper',
    'QNodeId',
    'QAbstractAspect',
    'QAspectEngine',
    'QNode',
    'QNodeIdTypePair',
    'QAbstractSkeleton',
    'QAttribute',
    'QBuffer',
    'QComponent',
    'QCoreAspect',
    'QEntity',
    'QGeometryView',
    'QArmature',
    'QCoreSettings',
    'QBoundingVolume',
    'QGeometry',
    'QJoint',
    'QTransform',
    'QSkeleton',
    'QSkeletonLoader',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_abstract_functor import QAbstractFunctor
  from ._q_aspect_job import QAspectJob
  from ._q_backend_node import QBackendNode
  from ._q_backend_node_mapper import QBackendNodeMapper
  from ._q_node_id import QNodeId
  from ._q_abstract_aspect import QAbstractAspect
  from ._q_aspect_engine import QAspectEngine
  from ._q_node import QNode
  from ._q_node_id_type_pair import QNodeIdTypePair
  from ._q_abstract_skeleton import QAbstractSkeleton
  from ._q_attribute import QAttribute
  from ._q_buffer import QBuffer
  from ._q_component import QComponent
  from ._q_core_aspect import QCoreAspect
  from ._q_entity import QEntity
  from ._q_geometry_view import QGeometryView
  from ._q_armature import QArmature
  from ._q_core_settings import QCoreSettings
  from ._q_bounding_volume import QBoundingVolume
  from ._q_geometry import QGeometry
  from ._q_joint import QJoint
  from ._q_transform import QTransform
  from ._q_skeleton import QSkeleton
  from ._q_skeleton_loader import QSkeletonLoader
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = 'Qt3DCore'
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QAbstractFunctor': '_q_abstract_functor',
      'QAspectJob': '_q_aspect_job',
      'QBackendNode': '_q_backend_node',
      'QBackendNodeMapper': '_q_backend_node_mapper',
      'QNodeId': '_q_node_id',
      'QAbstractAspect': '_q_abstract_aspect',
      'QAspectEngine': '_q_aspect_engine',
      'QNode': '_q_node',
      'QNodeIdTypePair': '_q_node_id_type_pair',
      'QAbstractSkeleton': '_q_abstract_skeleton',
      'QAttribute': '_q_attribute',
      'QBuffer': '_q_buffer',
      'QComponent': '_q_component',
      'QCoreAspect': '_q_core_aspect',
      'QEntity': '_q_entity',
      'QGeometryView': '_q_geometry_view',
      'QArmature': '_q_armature',
      'QCoreSettings': '_q_core_settings',
      'QBoundingVolume': '_q_bounding_volume',
      'QGeometry': '_q_geometry',
      'QJoint': '_q_joint',
      'QTransform': '_q_transform',
      'QSkeleton': '_q_skeleton',
      'QSkeletonLoader': '_q_skeleton_loader',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {}
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {}
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = ()
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = (
      '..Qt3DQuick.Qt3DCore',
  )
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_q_abstract_aspect', 'QAbstractAspect'): 'Qt3DCore.QAbstractAspect',
      ('_q_abstract_functor',
       'QAbstractFunctor'):
          'Qt3DCore.QAbstractFunctor',
      ('_q_abstract_skeleton',
       'QAbstractSkeleton'):
          'Qt3DCore.QAbstractSkeleton',
      ('_q_armature', 'QArmature'): 'Qt3DCore.QArmature',
      ('_q_aspect_engine', 'QAspectEngine'): 'Qt3DCore.QAspectEngine',
      ('_q_aspect_job', 'QAspectJob'): 'Qt3DCore.QAspectJob',
      ('_q_attribute', 'QAttribute'): 'Qt3DCore.QAttribute',
      ('_q_backend_node', 'QBackendNode'): 'Qt3DCore.QBackendNode',
      ('_q_backend_node_mapper',
       'QBackendNodeMapper'):
          'Qt3DCore.QBackendNodeMapper',
      ('_q_bounding_volume', 'QBoundingVolume'): 'Qt3DCore.QBoundingVolume',
      ('_q_buffer', 'QBuffer'): 'Qt3DCore.QBuffer',
      ('_q_component', 'QComponent'): 'Qt3DCore.QComponent',
      ('_q_core_aspect', 'QCoreAspect'): 'Qt3DCore.QCoreAspect',
      ('_q_core_settings', 'QCoreSettings'): 'Qt3DCore.QCoreSettings',
      ('_q_entity', 'QEntity'): 'Qt3DCore.QEntity',
      ('_q_geometry', 'QGeometry'): 'Qt3DCore.QGeometry',
      ('_q_geometry_view', 'QGeometryView'): 'Qt3DCore.QGeometryView',
      ('_q_joint', 'QJoint'): 'Qt3DCore.QJoint',
      ('_q_node', 'QNode'): 'Qt3DCore.QNode',
      ('_q_node_id', 'QNodeId'): 'Qt3DCore.QNodeId',
      ('_q_node_id_type_pair',
       'QNodeIdTypePair'):
          'Qt3DCore.QNodeIdTypePair',
      ('_q_skeleton', 'QSkeleton'): 'Qt3DCore.QSkeleton',
      ('_q_skeleton_loader', 'QSkeletonLoader'): 'Qt3DCore.QSkeletonLoader',
      ('_q_transform', 'QTransform'): 'Qt3DCore.QTransform',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.Qt3DCore import QAbstractFunctor'. Python calls this for
    a name the package does not hold yet. A class is brought in with its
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
