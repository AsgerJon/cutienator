"""
The 'cutienator.QtQuick3D' package provides the cute classes of the part
of Qt named QtQuick3D, under the name PySide6 has for it.

  from cutienator.QtQuick3D import QQuick3D, QQuick3DObject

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
    'QQuick3DExtensionHelpers',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_quick3_d import QQuick3D
  from ._q_quick3_d_object import QQuick3DObject
  from ._q_quick3_d_geometry import QQuick3DGeometry
  from ._q_quick3_d_instancing import QQuick3DInstancing
  from ._q_quick3_d_render_extension import QQuick3DRenderExtension
  from ._q_quick3_d_texture_data import QQuick3DTextureData
  from ._q_quick3_d_texture_provider_extension import (
      QQuick3DTextureProviderExtension)
  from ._q_quick3_d_extension_helpers import QQuick3DExtensionHelpers
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QQuick3D': '_q_quick3_d',
      'QQuick3DObject': '_q_quick3_d_object',
      'QQuick3DGeometry': '_q_quick3_d_geometry',
      'QQuick3DInstancing': '_q_quick3_d_instancing',
      'QQuick3DRenderExtension': '_q_quick3_d_render_extension',
      'QQuick3DTextureData': '_q_quick3_d_texture_data',
      'QQuick3DTextureProviderExtension':
          '_q_quick3_d_texture_provider_extension',
      'QQuick3DExtensionHelpers': '_q_quick3_d_extension_helpers',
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
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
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
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtQuick3D import QQuick3D'. Python calls this for a name
    the package does not hold yet. A class is brought in with its file, which
    brings in the files that class needs and no others. A namespace is a
    package of its own. A member of an enumerating class is taken from that
    class: C++ has it as a name of the package itself. What this gives is
    kept here for the next time.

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
