"""
The 'cutienator.QtQuick3DAssetUtils' package provides the cute classes
of the part of Qt named QtQuick3DAssetUtils, under the name PySide6 has
for it.

  from cutienator.QtQuick3DAssetUtils import QSSGRuntimeObjectNameKey, QQuick3DRuntimeLoader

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
    'QSSGRuntimeObjectNameKey',
    'QQuick3DRuntimeLoader',
    'QSSGSceneDesc',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_s_s_g_runtime_object_name_key import QSSGRuntimeObjectNameKey
  from ._q_quick3_d_runtime_loader import QQuick3DRuntimeLoader
  from . import QSSGSceneDesc
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
  __class_files__ = {
      'QSSGRuntimeObjectNameKey': '_q_s_s_g_runtime_object_name_key',
      'QQuick3DRuntimeLoader': '_q_quick3_d_runtime_loader',
  }
  #  The namespaces of the part, each a package of its own.
  __space_packages__ = ('QSSGSceneDesc',)
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_q_s_s_g_scene_desc__animation',
       'Animation'):
          'QSSGSceneDesc.Animation',
      ('_q_s_s_g_scene_desc__animation',
       'Animation.Channel'):
          'QSSGSceneDesc.Animation.Channel',
      ('_q_s_s_g_scene_desc__animation',
       'Animation.KeyPosition'):
          'QSSGSceneDesc.Animation.KeyPosition',
      ('_q_s_s_g_scene_desc__camera', 'Camera'): 'QSSGSceneDesc.Camera',
      ('_q_s_s_g_scene_desc__flag', 'Flag'): 'QSSGSceneDesc.Flag',
      ('_q_s_s_g_scene_desc__joint', 'Joint'): 'QSSGSceneDesc.Joint',
      ('_q_s_s_g_scene_desc__light', 'Light'): 'QSSGSceneDesc.Light',
      ('_q_s_s_g_scene_desc__list_view',
       'ListView'):
          'QSSGSceneDesc.ListView',
      ('_q_s_s_g_scene_desc__material',
       'Material'):
          'QSSGSceneDesc.Material',
      ('_q_s_s_g_scene_desc__mesh', 'Mesh'): 'QSSGSceneDesc.Mesh',
      ('_q_s_s_g_scene_desc__model', 'Model'): 'QSSGSceneDesc.Model',
      ('_q_s_s_g_scene_desc__morph_target',
       'MorphTarget'):
          'QSSGSceneDesc.MorphTarget',
      ('_q_s_s_g_scene_desc__node', 'Node'): 'QSSGSceneDesc.Node',
      ('_q_s_s_g_scene_desc__node_list',
       'NodeList'):
          'QSSGSceneDesc.NodeList',
      ('_q_s_s_g_scene_desc__property',
       'Property'):
          'QSSGSceneDesc.Property',
      ('_q_s_s_g_scene_desc__property_call',
       'PropertyCall'):
          'QSSGSceneDesc.PropertyCall',
      ('_q_s_s_g_scene_desc__scene', 'Scene'): 'QSSGSceneDesc.Scene',
      ('_q_s_s_g_scene_desc__skeleton',
       'Skeleton'):
          'QSSGSceneDesc.Skeleton',
      ('_q_s_s_g_scene_desc__skin', 'Skin'): 'QSSGSceneDesc.Skin',
      ('_q_s_s_g_scene_desc__texture', 'Texture'): 'QSSGSceneDesc.Texture',
      ('_q_s_s_g_scene_desc__texture_data',
       'TextureData'):
          'QSSGSceneDesc.TextureData',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.QtQuick3DAssetUtils import QQuick3DRuntimeLoader'. Python calls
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
