"""
The 'cutienator.Qt3DQuickScene2D' package provides the cute classes of
the part of Qt named Qt3DQuickScene2D, under the name PySide6 has for
it.

  from cutienator.Qt3DQuickScene2D import QtQuickScene2DPlugin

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
    'QtQuickScene2DPlugin',
    'Qt3DRender',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._qt_quick_scene2_d_plugin import QtQuickScene2DPlugin
  from . import Qt3DRender
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
  __class_files__ = {
      'QtQuickScene2DPlugin': '_qt_quick_scene2_d_plugin',
  }
  #  The namespaces of the part, each a package of its own.
  __space_packages__ = ('Qt3DRender',)
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_qt3_d_render__quick__q_scene2_d',
       'QScene2D'):
          'Qt3DRender.Quick.QScene2D',
      ('_qt3_d_render__quick__q_scene2_d_data',
       'QScene2DData'):
          'Qt3DRender.Quick.QScene2DData',
      ('_qt3_d_render__quick__q_scene2_d_private',
       'QScene2DPrivate'):
          'Qt3DRender.Quick.QScene2DPrivate',
      ('_qt3_d_render__quick__q_scene2d_foreign',
       'QScene2dForeign'):
          'Qt3DRender.Quick.QScene2dForeign',
      ('_qt3_d_render__quick__scene2_d_event',
       'Scene2DEvent'):
          'Qt3DRender.Quick.Scene2DEvent',
      ('_qt3_d_render__quick__scene2_d_manager',
       'Scene2DManager'):
          'Qt3DRender.Quick.Scene2DManager',
      ('_qt3_d_render__quick__scene2_d_shared_object',
       'Scene2DSharedObject'):
          'Qt3DRender.Quick.Scene2DSharedObject',
      ('_qt3_d_render__quick_scene2_d_node_factory',
       'QuickScene2DNodeFactory'):
          'Qt3DRender.QuickScene2DNodeFactory',
      ('_qt3_d_render__quick_scene2_d_node_factory',
       'QuickScene2DNodeFactory.Type'):
          'Qt3DRender.QuickScene2DNodeFactory.Type',
      ('_qt3_d_render__render__quick__q_quick3_d_scene2_d',
       'QQuick3DScene2D'):
          'Qt3DRender.Render.Quick.QQuick3DScene2D',
      ('_qt3_d_render__render__quick__render_qml_event_handler',
       'RenderQmlEventHandler'):
          'Qt3DRender.Render.Quick.RenderQmlEventHandler',
      ('_qt3_d_render__render__quick__scene2_d',
       'Scene2D'):
          'Qt3DRender.Render.Quick.Scene2D',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.Qt3DQuickScene2D import QtQuickScene2DPlugin'. Python calls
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
