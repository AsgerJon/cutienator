"""
QRhiResourceUpdateBatch binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiResourceUpdateBatch in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file
#  for.
from __future__ import annotations

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT

#  The cute classes this file names and is not built on. Each is brought
#  in by the program that uses it, and a signature naming it waits until
#  then; see 'WAIT'.
QImage = WAIT['QImage']
QRhiTexture = WAIT['QRhiTexture']


class QRhiResourceUpdateBatch(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiResourceUpdateBatch: the uploads, copies and
  the like a program has Qt's rendering layer do to its resources at the
  next pass.

  An eldritch class: a program cannot make one. Qt hands them out, by
  'QRhi.nextResourceUpdateBatch()', and to a function it calls, as
  'QSGTexture.commitTextureOperations'. Python never removes the C++
  object: it is of the QRhi's own pool, and goes back to it when a pass
  has taken it or by 'release()'.

  What exists
  -----------

  'release', 'merge', 'hasOptimalCapacity', 'uploadTexture' (of a
  QImage), 'copyTexture' (the whole of the first level) and
  'generateMips'.

  What is left out, and why
  -------------------------

  - Qt's 'updateDynamicBuffer', 'uploadStaticBuffer' and 'readBackBuffer':
    each takes a QRhiBuffer, a class cutienator does not have yet.
  - Qt's 'uploadTexture' taking a QRhiTextureUploadDescription,
    'copyTexture' taking a QRhiTextureCopyDescription and
    'readBackTexture': classes cutienator does not have yet.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiResourceUpdateBatch'

  #  A program may use a QRhiResourceUpdateBatch and may not make one:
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

  def hasOptimalCapacity(self) -> bool:
    """Calls Qt's 'bool QRhiResourceUpdateBatch::hasOptimalCapacity()
    const'."""
    #  bool QRhiResourceUpdateBatch::hasOptimalCapacity() const
    return self.uglySide.call('ritual_cute_rhi_batch_has_optimal_capacity')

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

  def release(self) -> None:
    """Calls Qt's 'void QRhiResourceUpdateBatch::release()': the batch
    goes back to its QRhi unused."""
    #  void QRhiResourceUpdateBatch::release()
    self.uglySide.call('ritual_cute_rhi_batch_release')

  @overload(THIS)
  def merge(self, other: QRhiResourceUpdateBatch) -> None:
    """Calls Qt's 'void
    QRhiResourceUpdateBatch::merge(QRhiResourceUpdateBatch *other)'."""
    #  void QRhiResourceUpdateBatch::merge(QRhiResourceUpdateBatch *other)
    self.uglySide.call(
        'ritual_cute_rhi_batch_merge', self._addressOf(other))

  @overload(QRhiTexture, QImage)
  def uploadTexture(self, tex: QRhiTexture, image: QImage) -> None:
    """
    Calls Qt's 'void QRhiResourceUpdateBatch::uploadTexture(QRhiTexture
    *tex, const QImage &image)'.

    Parameters
    ----------

    tex : QRhiTexture
      Passed on as the address of its C++ object.

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  void QRhiResourceUpdateBatch::uploadTexture(QRhiTexture *tex, const
    #      QImage &image)
    self.uglySide.call(
        'ritual_cute_rhi_batch_upload_texture_image',
        self._addressOf(tex), self._valueOf(image))

  @overload(QRhiTexture, QRhiTexture)
  def copyTexture(self, dst: QRhiTexture, src: QRhiTexture) -> None:
    """
    Calls Qt's 'void QRhiResourceUpdateBatch::copyTexture(QRhiTexture
    *dst, QRhiTexture *src, const QRhiTextureCopyDescription &desc)' with
    the description Qt fills in where it is left out: the whole of the
    first level of 'src'.
    """
    #  void QRhiResourceUpdateBatch::copyTexture(QRhiTexture *dst,
    #      QRhiTexture *src, const QRhiTextureCopyDescription &desc)
    self.uglySide.call(
        'ritual_cute_rhi_batch_copy_texture',
        self._addressOf(dst), self._addressOf(src))

  @overload(QRhiTexture)
  def generateMips(self, tex: QRhiTexture) -> None:
    """Calls Qt's 'void QRhiResourceUpdateBatch::generateMips(QRhiTexture
    *tex)'."""
    #  void QRhiResourceUpdateBatch::generateMips(QRhiTexture *tex)
    self.uglySide.call(
        'ritual_cute_rhi_batch_generate_mips', self._addressOf(tex))
