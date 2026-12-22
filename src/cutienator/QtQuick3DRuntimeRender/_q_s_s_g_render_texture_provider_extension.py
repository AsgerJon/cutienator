"""
QSSGRenderTextureProviderExtension binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares
#  QSSGRenderTextureProviderExtension in 'ssg/qssgrenderextensions.h', a
#  folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

from worktoy.dispatch import overload

from ..occult import Rituals
from . import QSSGRenderExtension


class QSSGRenderTextureProviderExtension(QSSGRenderExtension):
  """
  The cute side of Qt's QSSGRenderTextureProviderExtension: an extension of
  Qt Quick 3D that draws into a texture of its own, which the materials of
  the scene then use. It is built on the cute 'QSSGRenderExtension'.

  A class of a program is built on this one and given to Qt by
  'updateSpatialNode' of one built on 'QQuick3DTextureProviderExtension',
  which goes into 'textureProvider' of a 'Texture', and into no list. It
  hands the texture over by 'registerRenderResult' of
  'QSSGRenderExtensionHelpers'.

  What to expect
  --------------

  - A program writes 'prepareData', 'prepareRender', 'render' and
    'resetForFrame'. Qt declares 'mode' and 'stage' final here: it is always
    'RenderMode.Standalone' and 'RenderStage.PreColor', and a class that
    writes either is refused.
  - Everything else is as with 'QSSGRenderExtension'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderTextureProviderExtension'

  #  A C++ QSSGRenderTextureProviderExtension Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSSGRenderTextureProviderExtension'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def mode(self) -> QSSGRenderExtension.RenderMode:
    """Calls Qt's 'RenderMode QSSGRenderTextureProviderExtension::mode()
    const', which gives 'RenderMode.Standalone'."""
    #  RenderMode QSSGRenderTextureProviderExtension::mode() const
    return QSSGRenderExtension.RenderMode(
        self.uglySide.call('ritual_cute_render_texture_provider_mode'))

  def stage(self) -> QSSGRenderExtension.RenderStage:
    """Calls Qt's 'RenderStage QSSGRenderTextureProviderExtension::stage()
    const', which gives 'RenderStage.PreColor'."""
    #  RenderStage QSSGRenderTextureProviderExtension::stage() const
    return QSSGRenderExtension.RenderStage(
        self.uglySide.call('ritual_cute_render_texture_provider_stage'))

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

  @overload()
  def __init__(self) -> None:
    """
    Notes the making of an extension, for Qt's
    'QSSGRenderTextureProviderExtension::
    QSSGRenderTextureProviderExtension()', which is called at the first use.
    """
    #  QSSGRenderTextureProviderExtension::
    #      QSSGRenderTextureProviderExtension()
    self._noteCreation(
        QSSGRenderTextureProviderExtension, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_cute_render_texture_provider_make',
            QSSGRenderExtension._getEndCall()))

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

  def _refuseLeftOut(self) -> None:
    """
    Refuses a class of a program that writes 'mode' or 'stage', which Qt
    declares final in this class, and does what 'CuteMixin' does.

    Raises
    ------

    TypeError
      The class writes one of the two: Qt would never call it.
    """
    written, _ = self._findWritten()
    for name in ('mode', 'stage'):
      for programClass in written:
        if not self._wroteItself(programClass, name):
          continue
        infoSpec = """'%s' writes '%s' anew, which Qt declares final in
        QSSGRenderTextureProviderExtension: Qt always calls its own. Build
        the class on QSSGRenderExtension to choose it."""
        info = infoSpec % (programClass.__name__, name)
        raise TypeError(' '.join(info.split()))
    super()._refuseLeftOut()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
