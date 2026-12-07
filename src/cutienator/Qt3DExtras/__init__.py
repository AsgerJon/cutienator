"""
The 'cutienator.Qt3DExtras' package provides the cute classes of the
part of Qt named Qt3DExtras, under the name PySide6 has for it.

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
    'Qt3DExtras',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from . import Qt3DExtras
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
  __class_files__ = {
  }
  #  The namespaces of the part, each a package of its own.
  __space_packages__ = ('Qt3DExtras',)
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_qt3_d_extras__area_allocator',
       'AreaAllocator'):
          'Qt3DExtras.AreaAllocator',
      ('_qt3_d_extras__atlas_texture',
       'AtlasTexture'):
          'Qt3DExtras.AtlasTexture',
      ('_qt3_d_extras__distance_field_text_renderer',
       'DistanceFieldTextRenderer'):
          'Qt3DExtras.DistanceFieldTextRenderer',
      ('_qt3_d_extras__distance_field_text_renderer_private',
       'DistanceFieldTextRendererPrivate'):
          'Qt3DExtras.DistanceFieldTextRendererPrivate',
      ('_qt3_d_extras__q_abstract_camera_controller',
       'QAbstractCameraController'):
          'Qt3DExtras.QAbstractCameraController',
      ('_qt3_d_extras__q_abstract_camera_controller',
       'QAbstractCameraController.InputState'):
          'Qt3DExtras.QAbstractCameraController.InputState',
      ('_qt3_d_extras__q_abstract_camera_controller_private',
       'QAbstractCameraControllerPrivate'):
          'Qt3DExtras.QAbstractCameraControllerPrivate',
      ('_qt3_d_extras__q_abstract_sprite_sheet',
       'QAbstractSpriteSheet'):
          'Qt3DExtras.QAbstractSpriteSheet',
      ('_qt3_d_extras__q_abstract_sprite_sheet_private',
       'QAbstractSpriteSheetPrivate'):
          'Qt3DExtras.QAbstractSpriteSheetPrivate',
      ('_qt3_d_extras__q_cone_geometry',
       'QConeGeometry'):
          'Qt3DExtras.QConeGeometry',
      ('_qt3_d_extras__q_cone_geometry_private',
       'QConeGeometryPrivate'):
          'Qt3DExtras.QConeGeometryPrivate',
      ('_qt3_d_extras__q_cone_geometry_view',
       'QConeGeometryView'):
          'Qt3DExtras.QConeGeometryView',
      ('_qt3_d_extras__q_cone_mesh', 'QConeMesh'): 'Qt3DExtras.QConeMesh',
      ('_qt3_d_extras__q_cuboid_geometry',
       'QCuboidGeometry'):
          'Qt3DExtras.QCuboidGeometry',
      ('_qt3_d_extras__q_cuboid_geometry_private',
       'QCuboidGeometryPrivate'):
          'Qt3DExtras.QCuboidGeometryPrivate',
      ('_qt3_d_extras__q_cuboid_geometry_view',
       'QCuboidGeometryView'):
          'Qt3DExtras.QCuboidGeometryView',
      ('_qt3_d_extras__q_cuboid_mesh',
       'QCuboidMesh'):
          'Qt3DExtras.QCuboidMesh',
      ('_qt3_d_extras__q_cylinder_geometry',
       'QCylinderGeometry'):
          'Qt3DExtras.QCylinderGeometry',
      ('_qt3_d_extras__q_cylinder_geometry_private',
       'QCylinderGeometryPrivate'):
          'Qt3DExtras.QCylinderGeometryPrivate',
      ('_qt3_d_extras__q_cylinder_geometry_view',
       'QCylinderGeometryView'):
          'Qt3DExtras.QCylinderGeometryView',
      ('_qt3_d_extras__q_cylinder_mesh',
       'QCylinderMesh'):
          'Qt3DExtras.QCylinderMesh',
      ('_qt3_d_extras__q_diffuse_map_material',
       'QDiffuseMapMaterial'):
          'Qt3DExtras.QDiffuseMapMaterial',
      ('_qt3_d_extras__q_diffuse_map_material_private',
       'QDiffuseMapMaterialPrivate'):
          'Qt3DExtras.QDiffuseMapMaterialPrivate',
      ('_qt3_d_extras__q_diffuse_specular_map_material',
       'QDiffuseSpecularMapMaterial'):
          'Qt3DExtras.QDiffuseSpecularMapMaterial',
      ('_qt3_d_extras__q_diffuse_specular_map_material_private',
       'QDiffuseSpecularMapMaterialPrivate'):
          'Qt3DExtras.QDiffuseSpecularMapMaterialPrivate',
      ('_qt3_d_extras__q_diffuse_specular_material',
       'QDiffuseSpecularMaterial'):
          'Qt3DExtras.QDiffuseSpecularMaterial',
      ('_qt3_d_extras__q_diffuse_specular_material_private',
       'QDiffuseSpecularMaterialPrivate'):
          'Qt3DExtras.QDiffuseSpecularMaterialPrivate',
      ('_qt3_d_extras__q_distance_field_glyph_cache',
       'QDistanceFieldGlyphCache'):
          'Qt3DExtras.QDistanceFieldGlyphCache',
      ('_qt3_d_extras__q_distance_field_glyph_cache',
       'QDistanceFieldGlyphCache.Glyph'):
          'Qt3DExtras.QDistanceFieldGlyphCache.Glyph',
      ('_qt3_d_extras__q_extruded_text_geometry',
       'QExtrudedTextGeometry'):
          'Qt3DExtras.QExtrudedTextGeometry',
      ('_qt3_d_extras__q_extruded_text_geometry_private',
       'QExtrudedTextGeometryPrivate'):
          'Qt3DExtras.QExtrudedTextGeometryPrivate',
      ('_qt3_d_extras__q_extruded_text_mesh',
       'QExtrudedTextMesh'):
          'Qt3DExtras.QExtrudedTextMesh',
      ('_qt3_d_extras__q_first_person_camera_controller',
       'QFirstPersonCameraController'):
          'Qt3DExtras.QFirstPersonCameraController',
      ('_qt3_d_extras__q_forward_renderer',
       'QForwardRenderer'):
          'Qt3DExtras.QForwardRenderer',
      ('_qt3_d_extras__q_forward_renderer_private',
       'QForwardRendererPrivate'):
          'Qt3DExtras.QForwardRendererPrivate',
      ('_qt3_d_extras__q_gooch_material',
       'QGoochMaterial'):
          'Qt3DExtras.QGoochMaterial',
      ('_qt3_d_extras__q_gooch_material_private',
       'QGoochMaterialPrivate'):
          'Qt3DExtras.QGoochMaterialPrivate',
      ('_qt3_d_extras__q_metal_rough_material',
       'QMetalRoughMaterial'):
          'Qt3DExtras.QMetalRoughMaterial',
      ('_qt3_d_extras__q_metal_rough_material_private',
       'QMetalRoughMaterialPrivate'):
          'Qt3DExtras.QMetalRoughMaterialPrivate',
      ('_qt3_d_extras__q_morph_phong_material',
       'QMorphPhongMaterial'):
          'Qt3DExtras.QMorphPhongMaterial',
      ('_qt3_d_extras__q_morph_phong_material_private',
       'QMorphPhongMaterialPrivate'):
          'Qt3DExtras.QMorphPhongMaterialPrivate',
      ('_qt3_d_extras__q_normal_diffuse_map_alpha_material',
       'QNormalDiffuseMapAlphaMaterial'):
          'Qt3DExtras.QNormalDiffuseMapAlphaMaterial',
      ('_qt3_d_extras__q_normal_diffuse_map_alpha_material_private',
       'QNormalDiffuseMapAlphaMaterialPrivate'):
          'Qt3DExtras.QNormalDiffuseMapAlphaMaterialPrivate',
      ('_qt3_d_extras__q_normal_diffuse_map_material',
       'QNormalDiffuseMapMaterial'):
          'Qt3DExtras.QNormalDiffuseMapMaterial',
      ('_qt3_d_extras__q_normal_diffuse_map_material_private',
       'QNormalDiffuseMapMaterialPrivate'):
          'Qt3DExtras.QNormalDiffuseMapMaterialPrivate',
      ('_qt3_d_extras__q_normal_diffuse_specular_map_material',
       'QNormalDiffuseSpecularMapMaterial'):
          'Qt3DExtras.QNormalDiffuseSpecularMapMaterial',
      ('_qt3_d_extras__q_normal_diffuse_specular_map_material_private',
       'QNormalDiffuseSpecularMapMaterialPrivate'):
          'Qt3DExtras.QNormalDiffuseSpecularMapMaterialPrivate',
      ('_qt3_d_extras__q_orbit_camera_controller',
       'QOrbitCameraController'):
          'Qt3DExtras.QOrbitCameraController',
      ('_qt3_d_extras__q_orbit_camera_controller_private',
       'QOrbitCameraControllerPrivate'):
          'Qt3DExtras.QOrbitCameraControllerPrivate',
      ('_qt3_d_extras__q_per_vertex_color_material',
       'QPerVertexColorMaterial'):
          'Qt3DExtras.QPerVertexColorMaterial',
      ('_qt3_d_extras__q_per_vertex_color_material_private',
       'QPerVertexColorMaterialPrivate'):
          'Qt3DExtras.QPerVertexColorMaterialPrivate',
      ('_qt3_d_extras__q_phong_alpha_material',
       'QPhongAlphaMaterial'):
          'Qt3DExtras.QPhongAlphaMaterial',
      ('_qt3_d_extras__q_phong_alpha_material_private',
       'QPhongAlphaMaterialPrivate'):
          'Qt3DExtras.QPhongAlphaMaterialPrivate',
      ('_qt3_d_extras__q_phong_material',
       'QPhongMaterial'):
          'Qt3DExtras.QPhongMaterial',
      ('_qt3_d_extras__q_phong_material_private',
       'QPhongMaterialPrivate'):
          'Qt3DExtras.QPhongMaterialPrivate',
      ('_qt3_d_extras__q_plane_geometry',
       'QPlaneGeometry'):
          'Qt3DExtras.QPlaneGeometry',
      ('_qt3_d_extras__q_plane_geometry_private',
       'QPlaneGeometryPrivate'):
          'Qt3DExtras.QPlaneGeometryPrivate',
      ('_qt3_d_extras__q_plane_geometry_view',
       'QPlaneGeometryView'):
          'Qt3DExtras.QPlaneGeometryView',
      ('_qt3_d_extras__q_plane_mesh', 'QPlaneMesh'): 'Qt3DExtras.QPlaneMesh',
      ('_qt3_d_extras__q_skybox_entity',
       'QSkyboxEntity'):
          'Qt3DExtras.QSkyboxEntity',
      ('_qt3_d_extras__q_skybox_entity_private',
       'QSkyboxEntityPrivate'):
          'Qt3DExtras.QSkyboxEntityPrivate',
      ('_qt3_d_extras__q_sphere_geometry',
       'QSphereGeometry'):
          'Qt3DExtras.QSphereGeometry',
      ('_qt3_d_extras__q_sphere_geometry_private',
       'QSphereGeometryPrivate'):
          'Qt3DExtras.QSphereGeometryPrivate',
      ('_qt3_d_extras__q_sphere_geometry_view',
       'QSphereGeometryView'):
          'Qt3DExtras.QSphereGeometryView',
      ('_qt3_d_extras__q_sphere_mesh',
       'QSphereMesh'):
          'Qt3DExtras.QSphereMesh',
      ('_qt3_d_extras__q_sprite_grid',
       'QSpriteGrid'):
          'Qt3DExtras.QSpriteGrid',
      ('_qt3_d_extras__q_sprite_grid_private',
       'QSpriteGridPrivate'):
          'Qt3DExtras.QSpriteGridPrivate',
      ('_qt3_d_extras__q_sprite_sheet',
       'QSpriteSheet'):
          'Qt3DExtras.QSpriteSheet',
      ('_qt3_d_extras__q_sprite_sheet_item',
       'QSpriteSheetItem'):
          'Qt3DExtras.QSpriteSheetItem',
      ('_qt3_d_extras__q_sprite_sheet_item_private',
       'QSpriteSheetItemPrivate'):
          'Qt3DExtras.QSpriteSheetItemPrivate',
      ('_qt3_d_extras__q_sprite_sheet_private',
       'QSpriteSheetPrivate'):
          'Qt3DExtras.QSpriteSheetPrivate',
      ('_qt3_d_extras__q_text2_d_entity',
       'QText2DEntity'):
          'Qt3DExtras.QText2DEntity',
      ('_qt3_d_extras__q_text2_d_entity_private',
       'QText2DEntityPrivate'):
          'Qt3DExtras.QText2DEntityPrivate',
      ('_qt3_d_extras__q_text2_d_entity_private',
       'QText2DEntityPrivate.CacheEntry'):
          'Qt3DExtras.QText2DEntityPrivate.CacheEntry',
      ('_qt3_d_extras__q_text2_d_material',
       'QText2DMaterial'):
          'Qt3DExtras.QText2DMaterial',
      ('_qt3_d_extras__q_text2_d_material_private',
       'QText2DMaterialPrivate'):
          'Qt3DExtras.QText2DMaterialPrivate',
      ('_qt3_d_extras__q_texture_atlas',
       'QTextureAtlas'):
          'Qt3DExtras.QTextureAtlas',
      ('_qt3_d_extras__q_texture_atlas_data',
       'QTextureAtlasData'):
          'Qt3DExtras.QTextureAtlasData',
      ('_qt3_d_extras__q_texture_atlas_data',
       'QTextureAtlasData.Update'):
          'Qt3DExtras.QTextureAtlasData.Update',
      ('_qt3_d_extras__q_texture_atlas_generator',
       'QTextureAtlasGenerator'):
          'Qt3DExtras.QTextureAtlasGenerator',
      ('_qt3_d_extras__q_texture_atlas_private',
       'QTextureAtlasPrivate'):
          'Qt3DExtras.QTextureAtlasPrivate',
      ('_qt3_d_extras__q_texture_material',
       'QTextureMaterial'):
          'Qt3DExtras.QTextureMaterial',
      ('_qt3_d_extras__q_texture_material_private',
       'QTextureMaterialPrivate'):
          'Qt3DExtras.QTextureMaterialPrivate',
      ('_qt3_d_extras__q_torus_geometry',
       'QTorusGeometry'):
          'Qt3DExtras.QTorusGeometry',
      ('_qt3_d_extras__q_torus_geometry_private',
       'QTorusGeometryPrivate'):
          'Qt3DExtras.QTorusGeometryPrivate',
      ('_qt3_d_extras__q_torus_geometry_view',
       'QTorusGeometryView'):
          'Qt3DExtras.QTorusGeometryView',
      ('_qt3_d_extras__q_torus_mesh', 'QTorusMesh'): 'Qt3DExtras.QTorusMesh',
      ('_qt3_d_extras__qt3_d_window', 'Qt3DWindow'): 'Qt3DExtras.Qt3DWindow',
      ('_qt3_d_extras__qt3_d_window_private',
       'Qt3DWindowPrivate'):
          'Qt3DExtras.Qt3DWindowPrivate',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.Qt3DExtras import Qt3DExtras'. Python calls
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
