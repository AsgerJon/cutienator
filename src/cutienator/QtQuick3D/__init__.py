"""
The 'cutienator.QtQuick3D' package provides the cute classes of the part
of Qt named QtQuick3D, under the name PySide6 has for it.

  from cutienator.QtQuick3D import QQuick3D, QQuick3DTextureInternalChange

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
    'QQuick3D',
    'QQuick3DObject',
    'QQuick3DGeometry',
    'QQuick3DInstancing',
    'QQuick3DRenderExtension',
    'QQuick3DTextureData',
    'QQuick3DTextureProviderExtension',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_quick3_d import QQuick3D
  from ._q_quick3_d_object import QQuick3DObject
  from ._q_quick3_d_geometry import QQuick3DGeometry
  from ._q_quick3_d_instancing import QQuick3DInstancing
  from ._q_quick3_d_render_extension import QQuick3DRenderExtension
  from ._q_quick3_d_texture_data import QQuick3DTextureData
  from ._q_quick3_d_texture_provider_extension import QQuick3DTextureProviderExtension
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
  __class_files__ = {
      'QQuick3D': '_q_quick3_d',
      'QQuick3DObject': '_q_quick3_d_object',
      'QQuick3DGeometry': '_q_quick3_d_geometry',
      'QQuick3DInstancing': '_q_quick3_d_instancing',
      'QQuick3DRenderExtension': '_q_quick3_d_render_extension',
      'QQuick3DTextureData': '_q_quick3_d_texture_data',
      'QQuick3DTextureProviderExtension': '_q_quick3_d_texture_provider_extension',
  }
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_q_quick3_d_geometry',
       'QQuick3DGeometry.Attribute'):
          'QQuick3DGeometry.Attribute',
      ('_q_quick3_d_geometry',
       'QQuick3DGeometry.TargetAttribute'):
          'QQuick3DGeometry.TargetAttribute',
      ('_q_quick3_d_instancing',
       'QQuick3DInstancing.InstanceTableEntry'):
          'QQuick3DInstancing.InstanceTableEntry',
      ('_q_quick3_d_object',
       'QQuick3DObject.ItemChangeData'):
          'QQuick3DObject.ItemChangeData',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.QtQuick3D import QQuick3DTextureProviderExtension'. Python calls
    this for a name the package does not hold yet. The file of the
    class is brought in, which brings in the files that class needs
    and no others, and the class is kept here for the next time.

    Raises
    ------

    AttributeError
      The part has no class of that name.
    """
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
