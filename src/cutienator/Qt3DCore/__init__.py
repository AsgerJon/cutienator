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
      ('_qt3_d_core__q_abstract_aspect',
       'QAbstractAspect'):
          'Qt3DCore.QAbstractAspect',
      ('_qt3_d_core__q_abstract_functor',
       'QAbstractFunctor'):
          'Qt3DCore.QAbstractFunctor',
      ('_qt3_d_core__q_abstract_skeleton',
       'QAbstractSkeleton'):
          'Qt3DCore.QAbstractSkeleton',
      ('_qt3_d_core__q_armature', 'QArmature'): 'Qt3DCore.QArmature',
      ('_qt3_d_core__q_aspect_engine',
       'QAspectEngine'):
          'Qt3DCore.QAspectEngine',
      ('_qt3_d_core__q_aspect_job', 'QAspectJob'): 'Qt3DCore.QAspectJob',
      ('_qt3_d_core__q_attribute', 'QAttribute'): 'Qt3DCore.QAttribute',
      ('_qt3_d_core__q_backend_node',
       'QBackendNode'):
          'Qt3DCore.QBackendNode',
      ('_qt3_d_core__q_backend_node_mapper',
       'QBackendNodeMapper'):
          'Qt3DCore.QBackendNodeMapper',
      ('_qt3_d_core__q_bounding_volume',
       'QBoundingVolume'):
          'Qt3DCore.QBoundingVolume',
      ('_qt3_d_core__q_buffer', 'QBuffer'): 'Qt3DCore.QBuffer',
      ('_qt3_d_core__q_component', 'QComponent'): 'Qt3DCore.QComponent',
      ('_qt3_d_core__q_core_aspect', 'QCoreAspect'): 'Qt3DCore.QCoreAspect',
      ('_qt3_d_core__q_core_settings',
       'QCoreSettings'):
          'Qt3DCore.QCoreSettings',
      ('_qt3_d_core__q_entity', 'QEntity'): 'Qt3DCore.QEntity',
      ('_qt3_d_core__q_geometry', 'QGeometry'): 'Qt3DCore.QGeometry',
      ('_qt3_d_core__q_geometry_view',
       'QGeometryView'):
          'Qt3DCore.QGeometryView',
      ('_qt3_d_core__q_joint', 'QJoint'): 'Qt3DCore.QJoint',
      ('_qt3_d_core__q_node', 'QNode'): 'Qt3DCore.QNode',
      ('_qt3_d_core__q_node_id', 'QNodeId'): 'Qt3DCore.QNodeId',
      ('_qt3_d_core__q_node_id_type_pair',
       'QNodeIdTypePair'):
          'Qt3DCore.QNodeIdTypePair',
      ('_qt3_d_core__q_skeleton', 'QSkeleton'): 'Qt3DCore.QSkeleton',
      ('_qt3_d_core__q_skeleton_loader',
       'QSkeletonLoader'):
          'Qt3DCore.QSkeletonLoader',
      ('_qt3_d_core__q_transform', 'QTransform'): 'Qt3DCore.QTransform',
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
