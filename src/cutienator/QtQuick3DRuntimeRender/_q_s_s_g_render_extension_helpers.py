"""
QSSGRenderExtensionHelpers binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QSSGRenderExtensionHelpers in
#  'ssg/qssgrenderhelpers.h', a folder of headers ClassGenerator writes no
#  class file for.
from __future__ import annotations

import functools
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtGui import QRhiResource, QRhiTexture
from ..QtQuick3DUtils import QSSGExtensionId
from . import QSSGFrameData
from ._scene_ids import dataAddress

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object.
NoneType = type(None)


class QSSGRenderExtensionHelpers(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderExtensionHelpers: how an extension of Qt
  Quick 3D hands the texture it draws into to the materials of the scene.

  What exists
  -----------

  The one function Qt declares, called on the class: 'registerRenderResult'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSSGFrameData, QSSGExtensionId, QRhiTexture)
  @overload(QSSGFrameData, QSSGExtensionId, NoneType)
  def registerRenderResult(
      frameData: QSSGFrameData,
      extension: QSSGExtensionId,
      texture: Optional[QRhiTexture],
  ) -> None:
    """
    Calls Qt's 'void QSSGRenderExtensionHelpers::registerRenderResult(const
    QSSGFrameData &frameData, QSSGExtensionId extension, QRhiTexture
    *texture)': a 'Texture' of the scene whose 'textureProvider' is the
    object of the extension then shows the texture.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderextensionhelpers.html

    Parameters
    ----------

    frameData : QSSGFrameData
      What Qt handed the extension for this call.

    extension : QSSGExtensionId
      The id of the extension, from
      'QQuick3DExtensionHelpers.getExtensionId'.

    texture : Optional[QRhiTexture]
      The texture, in the place of the one registered before. None for no
      texture. Qt reads it in every frame from here on, so it is taken back
      as the program removes it, by 'deleteLater()' or 'destroy()', and as
      Qt removes the extension.

    Raises
    ------

    ValueError
      The id is not that of an extension of the program that is there, or
      the extension was made without 'Flags.HasGraphicsResources'.
    """
    data = dataAddress(frameData)
    number = extension.value
    if not number:
      return
    if not Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_cute_render_is_extension', number):
      infoSpec = """QSSGRenderExtensionHelpers.registerRenderResult was
      handed a QSSGExtensionId that no extension of the program has now. Ask
      for it in each call, by 'QQuick3DExtensionHelpers.getExtensionId'."""
      raise ValueError(' '.join(infoSpec.split()))
    if not Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_cute_render_graph_object_has_graphics_resources', number):
      infoSpec = """An extension that registers a texture is made with
      'Flags.HasGraphicsResources': Qt would remove this one while the
      texture is still drawn with."""
      raise ValueError(' '.join(infoSpec.split()))
    address = None
    if texture is not None:
      address = CuteMixin._valueOf(texture)
      QRhiResource.__removal_calls__[address] = functools.partial(
          Rituals.callFrom, 'QtQuick3DRuntimeRender',
          'ritual_cute_extension_helpers_take_back', address)
    #  static void QSSGRenderExtensionHelpers::registerRenderResult(const
    #      QSSGFrameData &frameData, QSSGExtensionId extension, QRhiTexture
    #      *texture)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_cute_extension_helpers_register_render_result',
        data, number, address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderExtensionHelpers'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, *args: object, **kwargs: object) -> None:
    """
    Refuses: Qt declares the one constructor private, so nobody makes one,
    in C++ either. Its functions are called on the class.

    Raises
    ------

    TypeError
      Always.
    """
    infoSpec = """A QSSGRenderExtensionHelpers cannot be made: Qt declares
    its constructor private. Call its functions on the class, as
    'QSSGRenderExtensionHelpers.registerRenderResult(...)'."""
    raise TypeError(' '.join(infoSpec.split()))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
