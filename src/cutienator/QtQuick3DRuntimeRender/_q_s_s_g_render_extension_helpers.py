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

#  Why a texture is not registered, by what the ritual
#  'ritual_cute_extension_helpers_why_not' gives.
_QT_OWN = 5
_REASONS = {
    1: """QSSGRenderExtensionHelpers.registerRenderResult was handed a
    QSSGExtensionId that no extension of the program has now. Ask for it in
    each call, by 'QQuick3DExtensionHelpers.getExtensionId' of the object
    that gave the extension to Qt.""",
    2: """An extension registers a texture in the window its object is in,
    and Qt draws that one on another thread than this. Put an object of its
    own into the 'extensions' of each window.""",
    3: """An extension that registers a texture is made with
    'Flags.HasGraphicsResources': Qt would remove this one while the texture
    is still drawn with.""",
    4: """The texture is of another QRhi than the one this window is drawn
    with, which cannot read it. Each window has a QRhi of its own: make a
    texture for each, by the 'rhi()' of 'contextInterface().rhiContext()' of
    this frame data.""",
    _QT_OWN: """The texture is one Qt made or was given, as that of
    'QSSGFrameData.getRenderResult' or 'QSGTexture.rhiTexture()': Qt removes
    it without a word, and would go on reading it. The type
    'RenderOutputProvider' of QtQuick3D.Helpers shows a texture of the scene
    in a material. Else register a texture of your own, from
    'QRhi.newTexture'.""",
}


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
      The texture, in the place of the one registered before in the same
      window: one the program had its QRhi make, as
      'data.contextInterface().rhiContext().rhi().newTexture(...)'. None for
      no texture. Qt reads it in every frame from here on, so it is taken
      back as the program removes it, by 'deleteLater()' or 'destroy()', as
      Qt removes the extension, and as the scene of the window goes. Under
      Qt's threaded loop, remove it on the thread Qt draws on, as in a
      function of the extension: 'deleteLater()' raises 'RuntimeError' on
      another while the texture is registered.

    Raises
    ------

    ValueError
      The id is not that of an extension of the program Qt has now, as
      'QSSGExtensionId.Invalid'; or the extension was made without
      'Flags.HasGraphicsResources'. Or its object is in another window, which
      Qt draws on another thread. Or the texture is of another QRhi than the
      window that is drawn, or none the program had made, as one of
      'QSSGFrameData.getRenderResult' or 'QSGTexture.rhiTexture()': Qt
      removes that when it sees fit.
    """
    data = dataAddress(frameData)
    address = None if texture is None else CuteMixin._valueOf(texture)
    if texture is not None and not texture.__of_program__:
      reason = _QT_OWN
    else:
      reason = Rituals.callFrom(
          'QtQuick3DRuntimeRender', 'ritual_cute_extension_helpers_why_not',
          data, extension.value, address)
    if reason:
      raise ValueError(' '.join(_REASONS[reason].split()))
    if texture is not None:
      QSSGRenderExtensionHelpers._noteRemoval(address)
    #  static void QSSGRenderExtensionHelpers::registerRenderResult(const
    #      QSSGFrameData &frameData, QSSGExtensionId extension, QRhiTexture
    #      *texture)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_cute_extension_helpers_register_render_result',
        data, extension.value, address)

  @staticmethod
  def _noteRemoval(address: int) -> None:
    """Has the texture at an address taken back before the program removes
    or empties it; see 'QRhiResource.__removal_calls__'."""
    QRhiResource.__removal_calls__[address] = functools.partial(
        QSSGRenderExtensionHelpers._takeBack, address)

  @staticmethod
  def _takeBack(address: int) -> None:
    """
    Takes the texture at an address back from every window it is registered
    in.

    Raises
    ------

    RuntimeError
      Qt draws one of the windows on another thread, and may be reading the
      texture: it stays registered, and is not removed.
    """
    if Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_cute_extension_helpers_take_back',
        address) >= 0:
      return
    QSSGRenderExtensionHelpers._noteRemoval(address)
    infoSpec = """This texture is registered by
    'QSSGRenderExtensionHelpers.registerRenderResult', and Qt draws with it
    on another thread. Remove it in a function of the extension, as
    'prepareRender', which Qt calls on that thread."""
    raise RuntimeError(' '.join(infoSpec.split()))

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
