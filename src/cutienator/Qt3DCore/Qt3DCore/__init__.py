"""
The namespace 'Qt3DCore' of Qt, a package of 'cutienator.Qt3DCore':
what Qt writes inside it, under the names C++ has for it.

  from cutienator.Qt3DCore import Qt3DCore
  Qt3DCore.QAbstractFunctor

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

  from .._qt3_d_core__q_abstract_functor import QAbstractFunctor
  from .._qt3_d_core__q_aspect_job import QAspectJob
  from .._qt3_d_core__q_backend_node import QBackendNode
  from .._qt3_d_core__q_backend_node_mapper import QBackendNodeMapper
  from .._qt3_d_core__q_node_id import QNodeId
  from .._qt3_d_core__q_abstract_aspect import QAbstractAspect
  from .._qt3_d_core__q_aspect_engine import QAspectEngine
  from .._qt3_d_core__q_node import QNode
  from .._qt3_d_core__q_node_id_type_pair import QNodeIdTypePair
  from .._qt3_d_core__q_abstract_skeleton import QAbstractSkeleton
  from .._qt3_d_core__q_attribute import QAttribute
  from .._qt3_d_core__q_buffer import QBuffer
  from .._qt3_d_core__q_component import QComponent
  from .._qt3_d_core__q_core_aspect import QCoreAspect
  from .._qt3_d_core__q_entity import QEntity
  from .._qt3_d_core__q_geometry_view import QGeometryView
  from .._qt3_d_core__q_armature import QArmature
  from .._qt3_d_core__q_core_settings import QCoreSettings
  from .._qt3_d_core__q_bounding_volume import QBoundingVolume
  from .._qt3_d_core__q_geometry import QGeometry
  from .._qt3_d_core__q_joint import QJoint
  from .._qt3_d_core__q_transform import QTransform
  from .._qt3_d_core__q_skeleton import QSkeleton
  from .._qt3_d_core__q_skeleton_loader import QSkeletonLoader
else:
  #  Where each class is: the file in the folder of the part
  #  that is brought in the first time the class is asked for.
  __class_files__ = {
      'QAbstractFunctor': '_qt3_d_core__q_abstract_functor',
      'QAspectJob': '_qt3_d_core__q_aspect_job',
      'QBackendNode': '_qt3_d_core__q_backend_node',
      'QBackendNodeMapper': '_qt3_d_core__q_backend_node_mapper',
      'QNodeId': '_qt3_d_core__q_node_id',
      'QAbstractAspect': '_qt3_d_core__q_abstract_aspect',
      'QAspectEngine': '_qt3_d_core__q_aspect_engine',
      'QNode': '_qt3_d_core__q_node',
      'QNodeIdTypePair': '_qt3_d_core__q_node_id_type_pair',
      'QAbstractSkeleton': '_qt3_d_core__q_abstract_skeleton',
      'QAttribute': '_qt3_d_core__q_attribute',
      'QBuffer': '_qt3_d_core__q_buffer',
      'QComponent': '_qt3_d_core__q_component',
      'QCoreAspect': '_qt3_d_core__q_core_aspect',
      'QEntity': '_qt3_d_core__q_entity',
      'QGeometryView': '_qt3_d_core__q_geometry_view',
      'QArmature': '_qt3_d_core__q_armature',
      'QCoreSettings': '_qt3_d_core__q_core_settings',
      'QBoundingVolume': '_qt3_d_core__q_bounding_volume',
      'QGeometry': '_qt3_d_core__q_geometry',
      'QJoint': '_qt3_d_core__q_joint',
      'QTransform': '_qt3_d_core__q_transform',
      'QSkeleton': '_qt3_d_core__q_skeleton',
      'QSkeletonLoader': '_qt3_d_core__q_skeleton_loader',
  }
  #  The namespaces right inside this one, each a package.
  __space_packages__ = ()
  #  The same namespace in the other parts that write in it.
  __also_in__ = (
      '...Qt3DQuick.Qt3DCore',
  )


  def __getattr__(name: str) -> Any:
    """
    Brings in a class or a namespace of this namespace the first time it is
    asked for, as by 'Qt3DCore.QAbstractFunctor'. Python calls this for a
    name the package does not hold yet, and what it gives is kept here for
    the next time.

    Raises
    ------

    AttributeError
      The namespace has nothing of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
    elif name in __class_files__:
      module = importlib.import_module('..%s' % __class_files__[name], __name__)
      value = getattr(module, name)
    else:
      #  The same namespace in another part may hold it.
      for other in __also_in__:
        space = importlib.import_module(other, __name__)
        if name in space.__dir__():
          value = getattr(space, name)
          break
      else:
        infoSpec = """module '%s' has no attribute '%s'"""
        raise AttributeError(infoSpec % (__name__, name))
    globals()[name] = value
    return value


  def __dir__() -> List[str]:
    """Names everything of the namespace, brought in or not."""
    return [*__all__]
