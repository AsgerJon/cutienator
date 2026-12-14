"""
QRhiRenderTarget binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiRenderTarget in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file
#  for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..QtCore import QSize
from . import QRhiResource

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The cute classes this file names and is not built on. Each is brought
#  in by the program that uses it, and a signature naming it waits until
#  then; see 'WAIT'.
QRhiRenderPassDescriptor = WAIT['QRhiRenderPassDescriptor']

#  The class of None, for a signature that takes None in the place of an
#  object.
NoneType = type(None)


class QRhiRenderTarget(QRhiResource):
  """
  The cute side of Qt's QRhiRenderTarget: what a pass of Qt's rendering
  layer draws into.

  It is built on the cute 'QRhiResource', as Qt's QRhiRenderTarget is
  built on Qt's QRhiResource, and has everything that class has.

  An eldritch class: a program cannot make one. Qt hands them out, as
  'QRhiWidget.renderTarget()', and takes one in
  'QRhiCommandBuffer.beginPass'. Python never removes the C++ object; see
  'QRhiResource'.

  What exists
  -----------

  Every function of Qt's QRhiRenderTarget: 'pixelSize',
  'devicePixelRatio', 'sampleCount', 'renderPassDescriptor' and
  'setRenderPassDescriptor'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiRenderTarget'

  #  A program may use a QRhiRenderTarget and may not make one: Qt alone
  #  makes them. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def pixelSize(self) -> QSize:
    """
    Calls Qt's 'QSize QRhiRenderTarget::pixelSize() const'.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QRhiRenderTarget::pixelSize() const
    address = self.uglySide.call(
        'ritual_cute_rhi_render_target_pixel_size')
    return QSize._cuteOwning(address)

  def devicePixelRatio(self) -> float:
    """Calls Qt's 'float QRhiRenderTarget::devicePixelRatio() const'."""
    #  float QRhiRenderTarget::devicePixelRatio() const
    return self.uglySide.call(
        'ritual_cute_rhi_render_target_device_pixel_ratio')

  def sampleCount(self) -> int:
    """Calls Qt's 'int QRhiRenderTarget::sampleCount() const'."""
    #  int QRhiRenderTarget::sampleCount() const
    return self.uglySide.call(
        'ritual_cute_rhi_render_target_sample_count')

  def renderPassDescriptor(self) -> Optional[QRhiRenderPassDescriptor]:
    """
    Calls Qt's 'QRhiRenderPassDescriptor
    *QRhiRenderTarget::renderPassDescriptor() const': what a pipeline
    has to know of this render target to draw into it, as
    'QRhiGraphicsPipeline.setRenderPassDescriptor' takes it.

    Returns
    -------

    Optional[QRhiRenderPassDescriptor]
      The cute QRhiRenderPassDescriptor standing for the descriptor the
      render target has, or None where it has none.
    """
    #  QRhiRenderPassDescriptor *QRhiRenderTarget::renderPassDescriptor()
    #      const
    address = self.uglySide.call(
        'ritual_cute_rhi_render_target_render_pass')
    from . import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRhiRenderPassDescriptor)
  @overload(NoneType)
  def setRenderPassDescriptor(
      self,
      desc: Optional[QRhiRenderPassDescriptor],
  ) -> None:
    """
    Calls Qt's 'void QRhiRenderTarget::setRenderPassDescriptor(
    QRhiRenderPassDescriptor *desc)'.

    Parameters
    ----------

    desc : Optional[QRhiRenderPassDescriptor]
      Passed on as the address of its C++ object, which the render
      target does not keep alive. None is passed on as no object.
    """
    #  void QRhiRenderTarget::setRenderPassDescriptor(
    #      QRhiRenderPassDescriptor *desc)
    self.uglySide.call(
        'ritual_cute_rhi_render_target_set_render_pass',
        self._addressOf(desc))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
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
