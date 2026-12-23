"""
QRhiTextureRenderTarget binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiTextureRenderTarget in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file
#  for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteFlags
from . import QRhiRenderTarget, QRhiTextureRenderTargetDescription

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QRhiRenderPassDescriptor


class QRhiTextureRenderTarget(QRhiRenderTarget):
  """
  The cute side of Qt's QRhiTextureRenderTarget: a render target made of
  textures and render buffers, so that a pass draws into a texture of the
  program's own.

  It is built on the cute 'QRhiRenderTarget', as Qt's
  QRhiTextureRenderTarget is built on Qt's QRhiRenderTarget, and has
  everything that class has.

  An eldritch class: a program cannot make one by calling the class. Qt
  makes them, by 'QRhi.newTextureRenderTarget(desc)'. Python never
  removes the C++ object by itself; see 'QRhiResource'.

  What exists
  -----------

  'description', 'setDescription', 'flags', 'setFlags',
  'newCompatibleRenderPassDescriptor' and 'create', and the enumerating
  class 'Flag'. Every function Qt's QRhiTextureRenderTarget has is here.

  How a program draws into a texture
  ----------------------------------

  Once, with 'rhi' a QRhi and 'size' a QSize:

    texture = rhi.newTexture(
        QRhiTexture.Format.RGBA8, size, 1, QRhiTexture.Flag.RenderTarget)
    texture.create()
    target = rhi.newTextureRenderTarget(
        QRhiTextureRenderTargetDescription(QRhiColorAttachment(texture)))
    descriptor = target.newCompatibleRenderPassDescriptor()
    target.setRenderPassDescriptor(descriptor)
    target.create()

  Then, for each picture, with no window at all:

    result, cb = rhi.beginOffscreenFrame()
    cb.beginPass(target, QColor(0, 0, 0), QRhiDepthStencilClearValue())
    ...
    cb.endPass()
    rhi.endOffscreenFrame()

  What to expect
  --------------

  - Qt wants every texture and render buffer 'create()'d before
    'newCompatibleRenderPassDescriptor()', and the descriptor set before
    'create()'. A pipeline that draws into the target is handed the same
    descriptor.
  - A texture or a render buffer that was 'create()'d anew, as in another
    size, is taken by itself at the next pass.
  - The target holds the addresses of its textures and render buffers and
    keeps none of them alive. As in C++, the program removes the target
    before them, each with 'deleteLater()', and the descriptor too.
  """

  class Flag(CuteFlags, number='unsigned int'):
    """
    The flags enum 'QRhiTextureRenderTarget::Flag' of Qt, with the 3 names
    Qt gives in it. Qt names the type of its combinations
    'QRhiTextureRenderTarget::Flags'.
    """

    PreserveColorContents = 0x1
    PreserveDepthStencilContents = 0x2
    DoNotStoreDepthStencilContents = 0x4

  Flags = Flag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiTextureRenderTarget'

  #  A program may use a QRhiTextureRenderTarget and may not make one:
  #  Qt's QRhi alone makes them. So calling the class raises
  #  'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def description(self) -> QRhiTextureRenderTargetDescription:
    """
    Calls Qt's 'QRhiTextureRenderTargetDescription
    QRhiTextureRenderTarget::description() const': what the target draws
    into.

    Returns
    -------

    QRhiTextureRenderTargetDescription
      A new cute QRhiTextureRenderTargetDescription around the copy Qt
      gave back. Python owns it; changing it changes nothing in the
      target until 'setDescription' hands it back.
    """
    #  QRhiTextureRenderTargetDescription
    #      QRhiTextureRenderTarget::description() const
    address = self.uglySide.call(
        'ritual_cute_rhi_texture_target_description')
    desc = QRhiTextureRenderTargetDescription._cuteOwning(address)
    desc.__handed_in__ = (self.__handed_in__ or {}).get('description', None)
    return desc

  def flags(self) -> Flags:
    """
    Calls Qt's 'Flags QRhiTextureRenderTarget::flags() const'.

    Returns
    -------

    Flags
      The value standing for the combination Qt gave back.
    """
    #  Flags QRhiTextureRenderTarget::flags() const
    return QRhiTextureRenderTarget.Flags(self.uglySide.call(
        'ritual_cute_rhi_texture_target_flags',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRhiTextureRenderTargetDescription)
  def setDescription(self, desc: QRhiTextureRenderTargetDescription) -> None:
    """
    Calls Qt's 'void QRhiTextureRenderTarget::setDescription(const
    QRhiTextureRenderTargetDescription &desc)'. It counts from the next
    'create()' on.

    Parameters
    ----------

    desc : QRhiTextureRenderTargetDescription
      Passed on as a value: the target keeps a copy of the C++ object,
      which stays Python's own.

    Raises
    ------

    ValueError
      A color attachment of 'desc' has neither a texture nor a render
      buffer. Nothing reaches C++ then.

    RuntimeError
      A texture or a render buffer 'desc' names was removed.
    """
    #  void QRhiTextureRenderTarget::setDescription(const
    #      QRhiTextureRenderTargetDescription &desc)
    desc._checkAttached()
    desc._lookAtHanded()
    self.uglySide.call(
        'ritual_cute_rhi_texture_target_set_description',
        self._valueOf(desc))
    self._noteHanded(description=desc.__handed_in__)

  @overload(Flags)
  def setFlags(self, f: Flags) -> None:
    """Calls Qt's 'void QRhiTextureRenderTarget::setFlags(Flags f)'. It
    counts from the next 'create()' on."""
    #  void QRhiTextureRenderTarget::setFlags(Flags f)
    self.uglySide.call(
        'ritual_cute_rhi_texture_target_set_flags',
        self._namedNumber('f', f))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  def newCompatibleRenderPassDescriptor(self) -> QRhiRenderPassDescriptor:
    """
    Calls Qt's 'QRhiRenderPassDescriptor
    *QRhiTextureRenderTarget::newCompatibleRenderPassDescriptor()': what
    a pipeline has to know of this target to draw into it, for
    'setRenderPassDescriptor' of the target and of each such pipeline.
    Targets of the same number and formats of attachments, and the same
    flags, can share one.

    Returns
    -------

    QRhiRenderPassDescriptor
      A new cute QRhiRenderPassDescriptor around the descriptor Qt made.
      As in C++, the program says when it goes, with 'deleteLater()'. It
      holds the cute QRhi this target holds.

    Raises
    ------

    RuntimeError
      A texture or a render buffer the target draws into was removed: Qt
      reads each without looking.
    """
    #  QRhiRenderPassDescriptor
    #      *QRhiTextureRenderTarget::newCompatibleRenderPassDescriptor()
    self._lookAtHanded()
    address = self.uglySide.call(
        'ritual_cute_rhi_texture_target_new_render_pass')
    from . import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteMade(address)

  def create(self) -> bool:
    """
    Calls Qt's 'bool QRhiTextureRenderTarget::create()': makes what the
    target has on the graphics card, of the description, the flags and
    the render pass descriptor it has now.

    Returns
    -------

    bool
      Whether Qt made it.

    Raises
    ------

    RuntimeError
      The descriptor it was handed, or a texture or a render buffer of its
      description, was removed: Qt reads each without looking.
    """
    #  bool QRhiTextureRenderTarget::create()
    self._lookAtHanded()
    return self._noteMade(self.uglySide.call(
        'ritual_cute_rhi_texture_target_create'))
