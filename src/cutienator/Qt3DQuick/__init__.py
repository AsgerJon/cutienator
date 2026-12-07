"""
The 'cutienator.Qt3DQuick' package provides the cute classes of the part
of Qt named Qt3DQuick, under the name PySide6 has for it.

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
      ('_qt3_d_core__quick__q_abstract_skeleton_foreign',
       'QAbstractSkeletonForeign'):
          'Qt3DCore.Quick.QAbstractSkeletonForeign',
      ('_qt3_d_core__quick__q_armature_foreign',
       'QArmatureForeign'):
          'Qt3DCore.Quick.QArmatureForeign',
      ('_qt3_d_core__quick__q_attribute_foreign',
       'QAttributeForeign'):
          'Qt3DCore.Quick.QAttributeForeign',
      ('_qt3_d_core__quick__q_bounding_volume_foreign',
       'QBoundingVolumeForeign'):
          'Qt3DCore.Quick.QBoundingVolumeForeign',
      ('_qt3_d_core__quick__q_buffer_foreign',
       'QBufferForeign'):
          'Qt3DCore.Quick.QBufferForeign',
      ('_qt3_d_core__quick__q_component_foreign',
       'QComponentForeign'):
          'Qt3DCore.Quick.QComponentForeign',
      ('_qt3_d_core__quick__q_entity_foreign',
       'QEntityForeign'):
          'Qt3DCore.Quick.QEntityForeign',
      ('_qt3_d_core__quick__q_geometry_foreign',
       'QGeometryForeign'):
          'Qt3DCore.Quick.QGeometryForeign',
      ('_qt3_d_core__quick__q_geometry_view_foreign',
       'QGeometryViewForeign'):
          'Qt3DCore.Quick.QGeometryViewForeign',
      ('_qt3_d_core__quick__q_joint_foreign',
       'QJointForeign'):
          'Qt3DCore.Quick.QJointForeign',
      ('_qt3_d_core__quick__q_node_foreign',
       'QNodeForeign'):
          'Qt3DCore.Quick.QNodeForeign',
      ('_qt3_d_core__quick__q_qml_aspect_engine',
       'QQmlAspectEngine'):
          'Qt3DCore.Quick.QQmlAspectEngine',
      ('_qt3_d_core__quick__q_qml_aspect_engine_private',
       'QQmlAspectEnginePrivate'):
          'Qt3DCore.Quick.QQmlAspectEnginePrivate',
      ('_qt3_d_core__quick__q_quaternion_animation',
       'QQuaternionAnimation'):
          'Qt3DCore.Quick.QQuaternionAnimation',
      ('_qt3_d_core__quick__q_quick3_d_color_value_type',
       'QQuick3DColorValueType'):
          'Qt3DCore.Quick.QQuick3DColorValueType',
      ('_qt3_d_core__quick__q_quick3_d_matrix4x4_value_type',
       'QQuick3DMatrix4x4ValueType'):
          'Qt3DCore.Quick.QQuick3DMatrix4x4ValueType',
      ('_qt3_d_core__quick__q_quick3_d_quaternion_value_type',
       'QQuick3DQuaternionValueType'):
          'Qt3DCore.Quick.QQuick3DQuaternionValueType',
      ('_qt3_d_core__quick__q_quick3_d_vector2_d_value_type',
       'QQuick3DVector2DValueType'):
          'Qt3DCore.Quick.QQuick3DVector2DValueType',
      ('_qt3_d_core__quick__q_quick3_d_vector3_d_value_type',
       'QQuick3DVector3DValueType'):
          'Qt3DCore.Quick.QQuick3DVector3DValueType',
      ('_qt3_d_core__quick__q_quick3_d_vector4_d_value_type',
       'QQuick3DVector4DValueType'):
          'Qt3DCore.Quick.QQuick3DVector4DValueType',
      ('_qt3_d_core__quick__q_skeleton_loader_foreign',
       'QSkeletonLoaderForeign'):
          'Qt3DCore.Quick.QSkeletonLoaderForeign',
      ('_qt3_d_core__quick__q_transform_foreign',
       'QTransformForeign'):
          'Qt3DCore.Quick.QTransformForeign',
      ('_qt3_d_core__quick__quick3_d_buffer',
       'Quick3DBuffer'):
          'Qt3DCore.Quick.Quick3DBuffer',
      ('_qt3_d_core__quick__quick3_d_entity',
       'Quick3DEntity'):
          'Qt3DCore.Quick.Quick3DEntity',
      ('_qt3_d_core__quick__quick3_d_entity_loader',
       'Quick3DEntityLoader'):
          'Qt3DCore.Quick.Quick3DEntityLoader',
      ('_qt3_d_core__quick__quick3_d_entity_loader_private',
       'Quick3DEntityLoaderPrivate'):
          'Qt3DCore.Quick.Quick3DEntityLoaderPrivate',
      ('_qt3_d_core__quick__quick3_d_geometry',
       'Quick3DGeometry'):
          'Qt3DCore.Quick.Quick3DGeometry',
      ('_qt3_d_core__quick__quick3_d_joint',
       'Quick3DJoint'):
          'Qt3DCore.Quick.Quick3DJoint',
      ('_qt3_d_core__quick__quick3_d_node',
       'Quick3DNode'):
          'Qt3DCore.Quick.Quick3DNode',
      ('_qt3_d_core__quick__quick3_d_node_instantiator',
       'Quick3DNodeInstantiator'):
          'Qt3DCore.Quick.Quick3DNodeInstantiator',
      ('_qt3_d_core__quick_node_factory',
       'QuickNodeFactory'):
          'Qt3DCore.QuickNodeFactory',
      ('_qt3_d_core__quick_node_factory',
       'QuickNodeFactory.Type'):
          'Qt3DCore.QuickNodeFactory.Type',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.Qt3DQuick import Qt3DCore'. Python calls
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
