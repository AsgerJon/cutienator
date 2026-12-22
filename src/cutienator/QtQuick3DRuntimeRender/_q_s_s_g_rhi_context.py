"""
QSSGRhiContext binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QSSGRhiContext in
#  'ssg/qssgrhicontext.h', a folder of headers ClassGenerator writes no class
#  file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QSize
from ..QtGui import QColor, QRhi, QRhiCommandBuffer
from ..QtGui import QRhiResourceUpdateBatch, QRhiTexture
from . import QSSGRhiSamplerDescription

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from ..QtGui import QRhiRenderPassDescriptor, QRhiRenderTarget
  from ..QtGui import QRhiSampler


class QSSGRhiContext(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRhiContext: Qt's rendering layer as Qt Quick 3D
  uses it for a scene: the QRhi, the command buffer of the frame, and what
  the pass of the scene draws into.

  An extension reaches the one of its scene by
  'data.contextInterface().rhiContext()'. It is good for that call, and so is
  everything it gives but the QRhi. A program can make one of its own for a
  QRhi, as in C++. Python then owns it, and removes it before the QRhi.

  What exists
  -----------

  Everything Qt declares for a program: 'rhi', 'isValid',
  'mainRenderPassDescriptor', 'commandBuffer', 'renderTarget',
  'mainPassSampleCount', 'mainPassViewCount', 'commonPassFlags', 'sampler',
  'checkAndAdjustForNPoT' and 'dummyTexture'. It can be made from Python, in
  1 way; see '__init__'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRhiContext'

  #  Qt's '~QSSGRhiContext()'. It removes the ones Python made, and those
  #  alone.
  __delete_ritual__ = 'ritual_cute_rhi_context_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _giveInside(self, wanted: type, ritualName: str, *args: Any) -> Any:
    """Gives what a ritual gives by its address as a cute object that is good
    for as long as this one is; None where Qt has none."""
    address = self.uglySide.call(ritualName, *args)
    return None if address is None else wanted._cuteInside(address, self)

  def rhi(self) -> Optional[QRhi]:
    """Calls Qt's 'QRhi *QSSGRhiContext::rhi() const': what makes the
    buffers, textures and pipelines an extension draws with."""
    #  QRhi *QSSGRhiContext::rhi() const
    return QRhi._cuteAt(self.uglySide.call('ritual_cute_rhi_context_rhi'))

  def isValid(self) -> bool:
    """Calls Qt's 'bool QSSGRhiContext::isValid() const': whether there is a
    QRhi."""
    #  bool QSSGRhiContext::isValid() const
    return self.uglySide.call('ritual_cute_rhi_context_is_valid')

  def mainRenderPassDescriptor(self) -> Optional[QRhiRenderPassDescriptor]:
    """
    Calls Qt's 'QRhiRenderPassDescriptor
    *QSSGRhiContext::mainRenderPassDescriptor() const': what the pass of the
    scene draws into looks like, which the pipeline of an extension of the
    mode 'Main' is made for. None outside a scene.
    """
    #  QRhiRenderPassDescriptor *QSSGRhiContext::mainRenderPassDescriptor()
    #      const
    from ..QtGui import QRhiRenderPassDescriptor
    return self._giveInside(
        QRhiRenderPassDescriptor, 'ritual_cute_rhi_context_main_descriptor')

  def commandBuffer(self) -> Optional[QRhiCommandBuffer]:
    """Calls Qt's 'QRhiCommandBuffer *QSSGRhiContext::commandBuffer() const':
    what an extension writes its drawing into. None outside a scene."""
    #  QRhiCommandBuffer *QSSGRhiContext::commandBuffer() const
    return self._giveInside(
        QRhiCommandBuffer, 'ritual_cute_rhi_context_command_buffer')

  def renderTarget(self) -> Optional[QRhiRenderTarget]:
    """Calls Qt's 'QRhiRenderTarget *QSSGRhiContext::renderTarget() const':
    what the pass of the scene draws into. None outside a scene."""
    #  QRhiRenderTarget *QSSGRhiContext::renderTarget() const
    from ..QtGui import QRhiRenderTarget
    return self._giveInside(
        QRhiRenderTarget, 'ritual_cute_rhi_context_render_target')

  def mainPassSampleCount(self) -> int:
    """Calls Qt's 'int QSSGRhiContext::mainPassSampleCount() const': the
    samples of a pixel in the pass of the scene, which the pipeline of an
    extension of the mode 'Main' has to have too."""
    #  int QSSGRhiContext::mainPassSampleCount() const
    return self.uglySide.call(
        'ritual_cute_rhi_context_main_pass_sample_count')

  def mainPassViewCount(self) -> int:
    """Calls Qt's 'int QSSGRhiContext::mainPassViewCount() const': 2 where
    both eyes of a headset are drawn in one pass."""
    #  int QSSGRhiContext::mainPassViewCount() const
    return self.uglySide.call('ritual_cute_rhi_context_main_pass_view_count')

  def commonPassFlags(self) -> QRhiCommandBuffer.BeginPassFlags:
    """Calls Qt's 'QRhiCommandBuffer::BeginPassFlags
    QSSGRhiContext::commonPassFlags() const': the flags Qt Quick 3D begins
    its own passes with."""
    #  QRhiCommandBuffer::BeginPassFlags QSSGRhiContext::commonPassFlags()
    #      const
    return QRhiCommandBuffer.BeginPassFlags(
        self.uglySide.call('ritual_cute_rhi_context_common_pass_flags'))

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

  @overload(QRhi)
  def __init__(self, rhi: QRhi) -> None:
    """
    Calls Qt's 'QSSGRhiContext::QSSGRhiContext(QRhi *rhi)' at once.

    Parameters
    ----------

    rhi : QRhi
      What it draws with. Qt goes on using it, so the object made holds it
      for as long as it lives itself.
    """
    #  QSSGRhiContext::QSSGRhiContext(QRhi *rhi)
    self._noteCreation(QSSGRhiContext, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_cute_rhi_context_make',
        self._madeOnAddress(rhi)))
    self._getUglySide()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSSGRhiSamplerDescription)
  def sampler(
      self, samplerDescription: QSSGRhiSamplerDescription,
  ) -> Optional[QRhiSampler]:
    """
    Calls Qt's 'QRhiSampler *QSSGRhiContext::sampler(const
    QSSGRhiSamplerDescription &samplerDescription)'.

    Returns
    -------

    Optional[QRhiSampler]
      The sampler of the description, which the context keeps and gives for
      every such description. The program never removes it.
    """
    #  QRhiSampler *QSSGRhiContext::sampler(const QSSGRhiSamplerDescription
    #      &samplerDescription)
    from ..QtGui import QRhiSampler
    return self._giveInside(
        QRhiSampler, 'ritual_cute_rhi_context_sampler',
        self._valueOf(samplerDescription))

  @overload(QRhiTexture, QSSGRhiSamplerDescription)
  def checkAndAdjustForNPoT(
      self,
      texture: QRhiTexture,
      samplerDescription: QSSGRhiSamplerDescription,
  ) -> None:
    """
    Calls Qt's 'void QSSGRhiContext::checkAndAdjustForNPoT(QRhiTexture
    *texture, QSSGRhiSamplerDescription *samplerDescription)': changes a
    description to one the graphics card takes for a texture whose sides are
    no powers of two, where it does not take every one.
    """
    #  void QSSGRhiContext::checkAndAdjustForNPoT(QRhiTexture *texture,
    #      QSSGRhiSamplerDescription *samplerDescription)
    self.uglySide.call(
        'ritual_cute_rhi_context_check_and_adjust_for_npot',
        self._valueOf(texture), self._valueOf(samplerDescription))

  def _checkDummy(self, size: QSize, arraySize: int) -> None:
    """
    Looks whether the graphics card has a texture of a size, for
    'dummyTexture'.

    Raises
    ------

    ValueError
      A side of the texture, or the count of its layers, is none the QRhi of
      this context has.

    MemoryError
      The system has no room for the picture Qt fills the texture from.
    """
    rhi = self.rhi()
    if rhi is None:
      raise ValueError('This QSSGRhiContext has no QRhi to make one with.')
    limit = rhi.resourceLimit(QRhi.ResourceLimit.TextureSizeMax)
    layers = rhi.resourceLimit(QRhi.ResourceLimit.TextureArraySizeMax)
    width, height = size.width(), size.height()
    if not (0 < width <= limit and 0 < height <= limit):
      infoSpec = """QSSGRhiContext.dummyTexture was asked for a texture of %d
      by %d: each side is from 1 to %d here."""
      info = infoSpec % (width, height, limit)
      raise ValueError(' '.join(info.split()))
    if not 0 <= arraySize <= layers:
      infoSpec = """QSSGRhiContext.dummyTexture was asked for %d layers: they
      are from 0, for no array, to %d here."""
      raise ValueError(' '.join((infoSpec % (arraySize, layers)).split()))
    self._roomFor(width * height, 4, 'QSSGRhiContext::dummyTexture')

  @overload(QRhiTexture.Flag, QRhiResourceUpdateBatch)
  @overload(QRhiTexture.Flag, QRhiResourceUpdateBatch, QSize)
  @overload(QRhiTexture.Flag, QRhiResourceUpdateBatch, QSize, QColor)
  @overload(QRhiTexture.Flag, QRhiResourceUpdateBatch, QSize, QColor, int)
  def dummyTexture(
      self,
      flags: QRhiTexture.Flag,
      rub: QRhiResourceUpdateBatch,
      size: Optional[QSize] = None,
      fillColor: Optional[QColor] = None,
      arraySize: int = 0,
  ) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QSSGRhiContext::dummyTexture(QRhiTexture::Flags
    flags, QRhiResourceUpdateBatch *rub, const QSize &size, const QColor
    &fillColor, int arraySize)'.

    Parameters
    ----------

    flags : QRhiTexture.Flag
      What sort of texture, as 'QRhiTexture.Flag.CubeMap'.

    rub : QRhiResourceUpdateBatch
      The batch its color is written into, which the program then runs.

    size : Optional[QSize]
      Its size. May be left out, as in Qt: it is then 64 by 64.

    fillColor : Optional[QColor]
      Its color. May be left out, as in Qt: it is then black.

    arraySize : int
      How many layers, for an array of textures. May be left out, as in Qt:
      it is then 0, no array.

    Returns
    -------

    Optional[QRhiTexture]
      A texture of one color, for the place of one that is not there. The
      context keeps it, and gives the same one the next time.

    Raises
    ------

    ValueError
      The QRhi has no texture of the size or with so many layers.
    """
    size = QSize(64, 64) if size is None else size
    fillColor = QColor(0, 0, 0) if fillColor is None else fillColor
    self._checkDummy(size, arraySize)
    #  QRhiTexture *QSSGRhiContext::dummyTexture(QRhiTexture::Flags flags,
    #      QRhiResourceUpdateBatch *rub, const QSize &size, const QColor
    #      &fillColor, int arraySize)
    return self._giveInside(
        QRhiTexture, 'ritual_cute_rhi_context_dummy_texture',
        flags.value, self._valueOf(rub), self._valueOf(size),
        self._valueOf(fillColor), arraySize)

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
