"""
The namespace 'Qt3DExtras' of Qt, a package of 'cutienator.Qt3DExtras':
what Qt writes inside it, under the names C++ has for it.

  from cutienator.Qt3DExtras import Qt3DExtras
  Qt3DExtras.QSpriteSheetItem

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
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from .._qt3_d_extras__q_sprite_sheet_item import QSpriteSheetItem
  from .._qt3_d_extras__q_abstract_sprite_sheet import QAbstractSpriteSheet
  from .._qt3_d_extras__q_skybox_entity import QSkyboxEntity
  from .._qt3_d_extras__q_text2_d_entity import QText2DEntity
  from .._qt3_d_extras__q_diffuse_map_material import QDiffuseMapMaterial
  from .._qt3_d_extras__q_diffuse_specular_map_material import QDiffuseSpecularMapMaterial
  from .._qt3_d_extras__q_diffuse_specular_material import QDiffuseSpecularMaterial
  from .._qt3_d_extras__q_forward_renderer import QForwardRenderer
  from .._qt3_d_extras__q_gooch_material import QGoochMaterial
  from .._qt3_d_extras__q_metal_rough_material import QMetalRoughMaterial
  from .._qt3_d_extras__q_morph_phong_material import QMorphPhongMaterial
  from .._qt3_d_extras__q_normal_diffuse_map_material import QNormalDiffuseMapMaterial
  from .._qt3_d_extras__q_normal_diffuse_specular_map_material import QNormalDiffuseSpecularMapMaterial
  from .._qt3_d_extras__q_per_vertex_color_material import QPerVertexColorMaterial
  from .._qt3_d_extras__q_phong_alpha_material import QPhongAlphaMaterial
  from .._qt3_d_extras__q_phong_material import QPhongMaterial
  from .._qt3_d_extras__q_sprite_grid import QSpriteGrid
  from .._qt3_d_extras__q_sprite_sheet import QSpriteSheet
  from .._qt3_d_extras__q_texture_material import QTextureMaterial
  from .._qt3_d_extras__q_abstract_camera_controller import QAbstractCameraController
  from .._qt3_d_extras__q_cone_geometry import QConeGeometry
  from .._qt3_d_extras__q_cone_geometry_view import QConeGeometryView
  from .._qt3_d_extras__q_cuboid_geometry import QCuboidGeometry
  from .._qt3_d_extras__q_cuboid_geometry_view import QCuboidGeometryView
  from .._qt3_d_extras__q_cylinder_geometry import QCylinderGeometry
  from .._qt3_d_extras__q_cylinder_geometry_view import QCylinderGeometryView
  from .._qt3_d_extras__q_extruded_text_geometry import QExtrudedTextGeometry
  from .._qt3_d_extras__q_normal_diffuse_map_alpha_material import QNormalDiffuseMapAlphaMaterial
  from .._qt3_d_extras__q_plane_geometry import QPlaneGeometry
  from .._qt3_d_extras__q_plane_geometry_view import QPlaneGeometryView
  from .._qt3_d_extras__q_sphere_geometry import QSphereGeometry
  from .._qt3_d_extras__q_sphere_geometry_view import QSphereGeometryView
  from .._qt3_d_extras__q_torus_geometry import QTorusGeometry
  from .._qt3_d_extras__q_torus_geometry_view import QTorusGeometryView
  from .._qt3_d_extras__q_cone_mesh import QConeMesh
  from .._qt3_d_extras__q_cuboid_mesh import QCuboidMesh
  from .._qt3_d_extras__q_cylinder_mesh import QCylinderMesh
  from .._qt3_d_extras__q_extruded_text_mesh import QExtrudedTextMesh
  from .._qt3_d_extras__q_first_person_camera_controller import QFirstPersonCameraController
  from .._qt3_d_extras__q_orbit_camera_controller import QOrbitCameraController
  from .._qt3_d_extras__q_plane_mesh import QPlaneMesh
  from .._qt3_d_extras__q_sphere_mesh import QSphereMesh
  from .._qt3_d_extras__q_torus_mesh import QTorusMesh
  from .._qt3_d_extras__qt3_d_window import Qt3DWindow
else:
  #  Where each class is: the file in the folder of the part
  #  that is brought in the first time the class is asked for.
  __class_files__ = {
      'QSpriteSheetItem': '_qt3_d_extras__q_sprite_sheet_item',
      'QAbstractSpriteSheet': '_qt3_d_extras__q_abstract_sprite_sheet',
      'QSkyboxEntity': '_qt3_d_extras__q_skybox_entity',
      'QText2DEntity': '_qt3_d_extras__q_text2_d_entity',
      'QDiffuseMapMaterial': '_qt3_d_extras__q_diffuse_map_material',
      'QDiffuseSpecularMapMaterial': '_qt3_d_extras__q_diffuse_specular_map_material',
      'QDiffuseSpecularMaterial': '_qt3_d_extras__q_diffuse_specular_material',
      'QForwardRenderer': '_qt3_d_extras__q_forward_renderer',
      'QGoochMaterial': '_qt3_d_extras__q_gooch_material',
      'QMetalRoughMaterial': '_qt3_d_extras__q_metal_rough_material',
      'QMorphPhongMaterial': '_qt3_d_extras__q_morph_phong_material',
      'QNormalDiffuseMapMaterial': '_qt3_d_extras__q_normal_diffuse_map_material',
      'QNormalDiffuseSpecularMapMaterial': '_qt3_d_extras__q_normal_diffuse_specular_map_material',
      'QPerVertexColorMaterial': '_qt3_d_extras__q_per_vertex_color_material',
      'QPhongAlphaMaterial': '_qt3_d_extras__q_phong_alpha_material',
      'QPhongMaterial': '_qt3_d_extras__q_phong_material',
      'QSpriteGrid': '_qt3_d_extras__q_sprite_grid',
      'QSpriteSheet': '_qt3_d_extras__q_sprite_sheet',
      'QTextureMaterial': '_qt3_d_extras__q_texture_material',
      'QAbstractCameraController': '_qt3_d_extras__q_abstract_camera_controller',
      'QConeGeometry': '_qt3_d_extras__q_cone_geometry',
      'QConeGeometryView': '_qt3_d_extras__q_cone_geometry_view',
      'QCuboidGeometry': '_qt3_d_extras__q_cuboid_geometry',
      'QCuboidGeometryView': '_qt3_d_extras__q_cuboid_geometry_view',
      'QCylinderGeometry': '_qt3_d_extras__q_cylinder_geometry',
      'QCylinderGeometryView': '_qt3_d_extras__q_cylinder_geometry_view',
      'QExtrudedTextGeometry': '_qt3_d_extras__q_extruded_text_geometry',
      'QNormalDiffuseMapAlphaMaterial': '_qt3_d_extras__q_normal_diffuse_map_alpha_material',
      'QPlaneGeometry': '_qt3_d_extras__q_plane_geometry',
      'QPlaneGeometryView': '_qt3_d_extras__q_plane_geometry_view',
      'QSphereGeometry': '_qt3_d_extras__q_sphere_geometry',
      'QSphereGeometryView': '_qt3_d_extras__q_sphere_geometry_view',
      'QTorusGeometry': '_qt3_d_extras__q_torus_geometry',
      'QTorusGeometryView': '_qt3_d_extras__q_torus_geometry_view',
      'QConeMesh': '_qt3_d_extras__q_cone_mesh',
      'QCuboidMesh': '_qt3_d_extras__q_cuboid_mesh',
      'QCylinderMesh': '_qt3_d_extras__q_cylinder_mesh',
      'QExtrudedTextMesh': '_qt3_d_extras__q_extruded_text_mesh',
      'QFirstPersonCameraController': '_qt3_d_extras__q_first_person_camera_controller',
      'QOrbitCameraController': '_qt3_d_extras__q_orbit_camera_controller',
      'QPlaneMesh': '_qt3_d_extras__q_plane_mesh',
      'QSphereMesh': '_qt3_d_extras__q_sphere_mesh',
      'QTorusMesh': '_qt3_d_extras__q_torus_mesh',
      'Qt3DWindow': '_qt3_d_extras__qt3_d_window',
  }
  #  The namespaces right inside this one, each a package.
  __space_packages__ = ()
  #  The same namespace in the other parts that write in it.
  __also_in__ = (
      '...Qt3DQuickExtras.Qt3DExtras',
  )


  def __getattr__(name: str) -> Any:
    """
    Brings in a class or a namespace of this namespace the first time it is
    asked for, as by 'Qt3DExtras.QSpriteSheetItem'. Python calls this for a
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
