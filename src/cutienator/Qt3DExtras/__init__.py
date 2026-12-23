"""
The 'cutienator.Qt3DExtras' package provides the cute classes of the
part of Qt named Qt3DExtras, under the name PySide6 has for it.

A class is brought in the first time it is asked for, with the files it
needs and no others. So bringing in the package costs nothing, and a
program pays for the classes it uses.

'setupWindowSurface', a function of Qt that belongs to no class, is
written by hand on 2026-12-22, in a file of its own, and brought in as a
class is.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'QSpriteSheetItem',
    'QAbstractSpriteSheet',
    'QSkyboxEntity',
    'QText2DEntity',
    'QDiffuseMapMaterial',
    'QDiffuseSpecularMapMaterial',
    'QDiffuseSpecularMaterial',
    'QForwardRenderer',
    'QGoochMaterial',
    'QMetalRoughMaterial',
    'QMorphPhongMaterial',
    'QNormalDiffuseMapMaterial',
    'QNormalDiffuseSpecularMapMaterial',
    'QPerVertexColorMaterial',
    'QPhongAlphaMaterial',
    'QPhongMaterial',
    'QSpriteGrid',
    'QSpriteSheet',
    'QTextureMaterial',
    'QAbstractCameraController',
    'QConeGeometry',
    'QConeGeometryView',
    'QCuboidGeometry',
    'QCuboidGeometryView',
    'QCylinderGeometry',
    'QCylinderGeometryView',
    'QExtrudedTextGeometry',
    'QNormalDiffuseMapAlphaMaterial',
    'QPlaneGeometry',
    'QPlaneGeometryView',
    'QSphereGeometry',
    'QSphereGeometryView',
    'QTorusGeometry',
    'QTorusGeometryView',
    'QConeMesh',
    'QCuboidMesh',
    'QCylinderMesh',
    'QExtrudedTextMesh',
    'QFirstPersonCameraController',
    'QOrbitCameraController',
    'QPlaneMesh',
    'QSphereMesh',
    'QTorusMesh',
    'Qt3DWindow',
    'setupWindowSurface',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_sprite_sheet_item import QSpriteSheetItem
  from ._q_abstract_sprite_sheet import QAbstractSpriteSheet
  from ._q_skybox_entity import QSkyboxEntity
  from ._q_text2_d_entity import QText2DEntity
  from ._q_diffuse_map_material import QDiffuseMapMaterial
  from ._q_diffuse_specular_map_material import QDiffuseSpecularMapMaterial
  from ._q_diffuse_specular_material import QDiffuseSpecularMaterial
  from ._q_forward_renderer import QForwardRenderer
  from ._q_gooch_material import QGoochMaterial
  from ._q_metal_rough_material import QMetalRoughMaterial
  from ._q_morph_phong_material import QMorphPhongMaterial
  from ._q_normal_diffuse_map_material import QNormalDiffuseMapMaterial
  from ._q_normal_diffuse_specular_map_material import (
      QNormalDiffuseSpecularMapMaterial)
  from ._q_per_vertex_color_material import QPerVertexColorMaterial
  from ._q_phong_alpha_material import QPhongAlphaMaterial
  from ._q_phong_material import QPhongMaterial
  from ._q_sprite_grid import QSpriteGrid
  from ._q_sprite_sheet import QSpriteSheet
  from ._q_texture_material import QTextureMaterial
  from ._q_abstract_camera_controller import QAbstractCameraController
  from ._q_cone_geometry import QConeGeometry
  from ._q_cone_geometry_view import QConeGeometryView
  from ._q_cuboid_geometry import QCuboidGeometry
  from ._q_cuboid_geometry_view import QCuboidGeometryView
  from ._q_cylinder_geometry import QCylinderGeometry
  from ._q_cylinder_geometry_view import QCylinderGeometryView
  from ._q_extruded_text_geometry import QExtrudedTextGeometry
  from ._q_normal_diffuse_map_alpha_material import (
      QNormalDiffuseMapAlphaMaterial)
  from ._q_plane_geometry import QPlaneGeometry
  from ._q_plane_geometry_view import QPlaneGeometryView
  from ._q_sphere_geometry import QSphereGeometry
  from ._q_sphere_geometry_view import QSphereGeometryView
  from ._q_torus_geometry import QTorusGeometry
  from ._q_torus_geometry_view import QTorusGeometryView
  from ._q_cone_mesh import QConeMesh
  from ._q_cuboid_mesh import QCuboidMesh
  from ._q_cylinder_mesh import QCylinderMesh
  from ._q_extruded_text_mesh import QExtrudedTextMesh
  from ._q_first_person_camera_controller import QFirstPersonCameraController
  from ._q_orbit_camera_controller import QOrbitCameraController
  from ._q_plane_mesh import QPlaneMesh
  from ._q_sphere_mesh import QSphereMesh
  from ._q_torus_mesh import QTorusMesh
  from ._qt3_d_window import Qt3DWindow
  from ._setup_window_surface import setupWindowSurface
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = 'Qt3DExtras'
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QSpriteSheetItem': '_q_sprite_sheet_item',
      'QAbstractSpriteSheet': '_q_abstract_sprite_sheet',
      'QSkyboxEntity': '_q_skybox_entity',
      'QText2DEntity': '_q_text2_d_entity',
      'QDiffuseMapMaterial': '_q_diffuse_map_material',
      'QDiffuseSpecularMapMaterial': '_q_diffuse_specular_map_material',
      'QDiffuseSpecularMaterial': '_q_diffuse_specular_material',
      'QForwardRenderer': '_q_forward_renderer',
      'QGoochMaterial': '_q_gooch_material',
      'QMetalRoughMaterial': '_q_metal_rough_material',
      'QMorphPhongMaterial': '_q_morph_phong_material',
      'QNormalDiffuseMapMaterial': '_q_normal_diffuse_map_material',
      'QNormalDiffuseSpecularMapMaterial':
          '_q_normal_diffuse_specular_map_material',
      'QPerVertexColorMaterial': '_q_per_vertex_color_material',
      'QPhongAlphaMaterial': '_q_phong_alpha_material',
      'QPhongMaterial': '_q_phong_material',
      'QSpriteGrid': '_q_sprite_grid',
      'QSpriteSheet': '_q_sprite_sheet',
      'QTextureMaterial': '_q_texture_material',
      'QAbstractCameraController': '_q_abstract_camera_controller',
      'QConeGeometry': '_q_cone_geometry',
      'QConeGeometryView': '_q_cone_geometry_view',
      'QCuboidGeometry': '_q_cuboid_geometry',
      'QCuboidGeometryView': '_q_cuboid_geometry_view',
      'QCylinderGeometry': '_q_cylinder_geometry',
      'QCylinderGeometryView': '_q_cylinder_geometry_view',
      'QExtrudedTextGeometry': '_q_extruded_text_geometry',
      'QNormalDiffuseMapAlphaMaterial':
          '_q_normal_diffuse_map_alpha_material',
      'QPlaneGeometry': '_q_plane_geometry',
      'QPlaneGeometryView': '_q_plane_geometry_view',
      'QSphereGeometry': '_q_sphere_geometry',
      'QSphereGeometryView': '_q_sphere_geometry_view',
      'QTorusGeometry': '_q_torus_geometry',
      'QTorusGeometryView': '_q_torus_geometry_view',
      'QConeMesh': '_q_cone_mesh',
      'QCuboidMesh': '_q_cuboid_mesh',
      'QCylinderMesh': '_q_cylinder_mesh',
      'QExtrudedTextMesh': '_q_extruded_text_mesh',
      'QFirstPersonCameraController': '_q_first_person_camera_controller',
      'QOrbitCameraController': '_q_orbit_camera_controller',
      'QPlaneMesh': '_q_plane_mesh',
      'QSphereMesh': '_q_sphere_mesh',
      'QTorusMesh': '_q_torus_mesh',
      'Qt3DWindow': '_qt3_d_window',
      'setupWindowSurface': '_setup_window_surface',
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
      '..Qt3DQuickExtras.Qt3DExtras',
  )
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_q_abstract_camera_controller',
       'QAbstractCameraController'):
          'Qt3DExtras.QAbstractCameraController',
      ('_q_abstract_camera_controller',
       'QAbstractCameraController.InputState'):
          'Qt3DExtras.QAbstractCameraController.InputState',
      ('_q_abstract_sprite_sheet',
       'QAbstractSpriteSheet'):
          'Qt3DExtras.QAbstractSpriteSheet',
      ('_q_cone_geometry', 'QConeGeometry'): 'Qt3DExtras.QConeGeometry',
      ('_q_cone_geometry_view',
       'QConeGeometryView'):
          'Qt3DExtras.QConeGeometryView',
      ('_q_cone_mesh', 'QConeMesh'): 'Qt3DExtras.QConeMesh',
      ('_q_cuboid_geometry',
       'QCuboidGeometry'):
          'Qt3DExtras.QCuboidGeometry',
      ('_q_cuboid_geometry_view',
       'QCuboidGeometryView'):
          'Qt3DExtras.QCuboidGeometryView',
      ('_q_cuboid_mesh', 'QCuboidMesh'): 'Qt3DExtras.QCuboidMesh',
      ('_q_cylinder_geometry',
       'QCylinderGeometry'):
          'Qt3DExtras.QCylinderGeometry',
      ('_q_cylinder_geometry_view',
       'QCylinderGeometryView'):
          'Qt3DExtras.QCylinderGeometryView',
      ('_q_cylinder_mesh', 'QCylinderMesh'): 'Qt3DExtras.QCylinderMesh',
      ('_q_diffuse_map_material',
       'QDiffuseMapMaterial'):
          'Qt3DExtras.QDiffuseMapMaterial',
      ('_q_diffuse_specular_map_material',
       'QDiffuseSpecularMapMaterial'):
          'Qt3DExtras.QDiffuseSpecularMapMaterial',
      ('_q_diffuse_specular_material',
       'QDiffuseSpecularMaterial'):
          'Qt3DExtras.QDiffuseSpecularMaterial',
      ('_q_extruded_text_geometry',
       'QExtrudedTextGeometry'):
          'Qt3DExtras.QExtrudedTextGeometry',
      ('_q_extruded_text_mesh',
       'QExtrudedTextMesh'):
          'Qt3DExtras.QExtrudedTextMesh',
      ('_q_first_person_camera_controller',
       'QFirstPersonCameraController'):
          'Qt3DExtras.QFirstPersonCameraController',
      ('_q_forward_renderer',
       'QForwardRenderer'):
          'Qt3DExtras.QForwardRenderer',
      ('_q_gooch_material', 'QGoochMaterial'): 'Qt3DExtras.QGoochMaterial',
      ('_q_metal_rough_material',
       'QMetalRoughMaterial'):
          'Qt3DExtras.QMetalRoughMaterial',
      ('_q_morph_phong_material',
       'QMorphPhongMaterial'):
          'Qt3DExtras.QMorphPhongMaterial',
      ('_q_normal_diffuse_map_alpha_material',
       'QNormalDiffuseMapAlphaMaterial'):
          'Qt3DExtras.QNormalDiffuseMapAlphaMaterial',
      ('_q_normal_diffuse_map_material',
       'QNormalDiffuseMapMaterial'):
          'Qt3DExtras.QNormalDiffuseMapMaterial',
      ('_q_normal_diffuse_specular_map_material',
       'QNormalDiffuseSpecularMapMaterial'):
          'Qt3DExtras.QNormalDiffuseSpecularMapMaterial',
      ('_q_orbit_camera_controller',
       'QOrbitCameraController'):
          'Qt3DExtras.QOrbitCameraController',
      ('_q_per_vertex_color_material',
       'QPerVertexColorMaterial'):
          'Qt3DExtras.QPerVertexColorMaterial',
      ('_q_phong_alpha_material',
       'QPhongAlphaMaterial'):
          'Qt3DExtras.QPhongAlphaMaterial',
      ('_q_phong_material', 'QPhongMaterial'): 'Qt3DExtras.QPhongMaterial',
      ('_q_plane_geometry', 'QPlaneGeometry'): 'Qt3DExtras.QPlaneGeometry',
      ('_q_plane_geometry_view',
       'QPlaneGeometryView'):
          'Qt3DExtras.QPlaneGeometryView',
      ('_q_plane_mesh', 'QPlaneMesh'): 'Qt3DExtras.QPlaneMesh',
      ('_q_skybox_entity', 'QSkyboxEntity'): 'Qt3DExtras.QSkyboxEntity',
      ('_q_sphere_geometry',
       'QSphereGeometry'):
          'Qt3DExtras.QSphereGeometry',
      ('_q_sphere_geometry_view',
       'QSphereGeometryView'):
          'Qt3DExtras.QSphereGeometryView',
      ('_q_sphere_mesh', 'QSphereMesh'): 'Qt3DExtras.QSphereMesh',
      ('_q_sprite_grid', 'QSpriteGrid'): 'Qt3DExtras.QSpriteGrid',
      ('_q_sprite_sheet', 'QSpriteSheet'): 'Qt3DExtras.QSpriteSheet',
      ('_q_sprite_sheet_item',
       'QSpriteSheetItem'):
          'Qt3DExtras.QSpriteSheetItem',
      ('_q_text2_d_entity', 'QText2DEntity'): 'Qt3DExtras.QText2DEntity',
      ('_q_texture_material',
       'QTextureMaterial'):
          'Qt3DExtras.QTextureMaterial',
      ('_q_torus_geometry', 'QTorusGeometry'): 'Qt3DExtras.QTorusGeometry',
      ('_q_torus_geometry_view',
       'QTorusGeometryView'):
          'Qt3DExtras.QTorusGeometryView',
      ('_q_torus_mesh', 'QTorusMesh'): 'Qt3DExtras.QTorusMesh',
      ('_qt3_d_window', 'Qt3DWindow'): 'Qt3DExtras.Qt3DWindow',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.Qt3DExtras import QSpriteSheetItem'. Python calls this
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
