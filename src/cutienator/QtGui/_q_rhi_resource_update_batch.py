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
from worktoy.waitaminute import TypeException

from typing import TYPE_CHECKING

from ..cute import CuteMixin, MetaCute, WAIT
from ..QtCore import QByteArray

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Tuple

#  The cute classes this file names and is not built on. Each is brought
#  in by the program that uses it, and a signature naming it waits until
#  then; see 'WAIT'.
QImage = WAIT['QImage']
QRhiBuffer = WAIT['QRhiBuffer']
QRhiTexture = WAIT['QRhiTexture']
QRhiTextureCopyDescription = WAIT['QRhiTextureCopyDescription']
QRhiTextureUploadDescription = WAIT['QRhiTextureUploadDescription']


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

  'release', 'merge', 'hasOptimalCapacity', 'updateDynamicBuffer',
  'uploadStaticBuffer', 'uploadTexture', 'copyTexture' and
  'generateMips'.

  What to expect
  --------------

  - The bytes for a buffer are a QByteArray where Qt takes one, and
    memory of Python where Qt takes an address: any object with the
    buffer protocol, as the bytes 'struct.pack' gives, a bytearray, a
    memoryview, an array.array or an array of numpy. Qt copies memory
    at once. Where C++ has no form without a size, the bytes handed in
    say how many they are.

  What is left out, and why
  -------------------------

  - Qt's 'readBackBuffer' and 'readBackTexture': each takes a
    QRhiReadbackResult, a class cutienator does not have yet.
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

  @staticmethod
  def _memoryWithin(name: str, data: Any) -> Tuple[int, Any, int]:
    """
    Gives where the bytes begin of what a function was handed as
    memory, what holds them until its ritual has run, and how many
    there are. Memory is any object with the buffer protocol, as bytes,
    a bytearray, a memoryview, an array.array or an array of numpy; a
    QByteArray is taken as its bytes.

    Raises
    ------

    TypeException
      'data' is none of those. An int is refused too: it would be read
      as an address.
    """
    held = data.data() if isinstance(data, QByteArray) else data
    try:
      if held is None or isinstance(held, (int, str, list, tuple)):
        raise TypeError(name)
      count = memoryview(held).nbytes
    except TypeError:
      raise TypeException(
          name, data, bytes, bytearray, memoryview, QByteArray)
    address, made = CuteMixin._memoryOf(held, None, False)
    return address, (held, made), count

  @staticmethod
  def _sizeWithin(name: str, size: int, count: int) -> int:
    """Gives 'size' back where it is from 1 to 'count', the number of
    bytes handed in, and raises ValueError otherwise: Qt reads 'size'
    bytes at the address it is handed without looking, and the whole
    of the buffer for a size of none."""
    if not 0 < size <= count:
      infoSpec = """QRhiResourceUpdateBatch.%s takes a size from 1 to the
      number of bytes it is handed, which is %d, and was handed %d."""
      info = infoSpec % (name, count, size)
      raise ValueError(' '.join(info.split()))
    return size

  @overload(QRhiBuffer, int, QByteArray)
  def updateDynamicBuffer(
      self,
      buf: QRhiBuffer,
      offset: int,
      data: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QRhiResourceUpdateBatch::updateDynamicBuffer(
    QRhiBuffer *buf, quint32 offset, QByteArray data)': when a pass takes
    the batch, the bytes of 'data' take the place of those of 'buf', a
    buffer of the type 'Dynamic', from 'offset' on.

    Parameters
    ----------

    buf : QRhiBuffer
      Passed on as the address of its C++ object.

    offset : int
      Passed on as it is.

    data : QByteArray
      Passed on as a value: Qt keeps a copy, which shares the bytes of
      the C++ QByteArray as Qt's copies do.
    """
    #  void QRhiResourceUpdateBatch::updateDynamicBuffer(QRhiBuffer *buf,
    #      quint32 offset, QByteArray data)
    self.uglySide.call(
        'ritual_cute_rhi_batch_update_dynamic_buffer',
        self._addressOf(buf), offset, self._valueOf(data))

  @overload(QRhiBuffer, int, object)
  def updateDynamicBuffer(
      self,
      buf: QRhiBuffer,
      offset: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void QRhiResourceUpdateBatch::updateDynamicBuffer(
    QRhiBuffer *buf, quint32 offset, quint32 size, const void *data)'
    with every byte of 'data': as the form taking a QByteArray, for
    memory of Python.

    Parameters
    ----------

    data : object
      Any object with the buffer protocol, as bytes, a bytearray, a
      memoryview, an array.array or an array of numpy. Qt copies its
      bytes at once. Nothing is done for no bytes, as in Qt.
    """
    #  void QRhiResourceUpdateBatch::updateDynamicBuffer(QRhiBuffer *buf,
    #      quint32 offset, quint32 size, const void *data)
    address, held, count = self._memoryWithin('data', data)
    if not count:
      return
    self.uglySide.call(
        'ritual_cute_rhi_batch_update_dynamic_buffer_sized',
        self._addressOf(buf), offset, count, address)

  @overload(QRhiBuffer, int, int, object)
  def updateDynamicBuffer(
      self,
      buf: QRhiBuffer,
      offset: int,
      size: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void QRhiResourceUpdateBatch::updateDynamicBuffer(
    QRhiBuffer *buf, quint32 offset, quint32 size, const void *data)':
    as the forms without 'size', for the first 'size' bytes of 'data',
    memory of Python or a QByteArray. Qt copies them at once.

    Raises
    ------

    ValueError
      'size' is not from 1 to the number of bytes of 'data'.
    """
    #  void QRhiResourceUpdateBatch::updateDynamicBuffer(QRhiBuffer *buf,
    #      quint32 offset, quint32 size, const void *data)
    address, held, count = self._memoryWithin('data', data)
    self.uglySide.call(
        'ritual_cute_rhi_batch_update_dynamic_buffer_sized',
        self._addressOf(buf), offset,
        self._sizeWithin('updateDynamicBuffer', size, count), address)

  @overload(QRhiBuffer, QByteArray)
  def uploadStaticBuffer(self, buf: QRhiBuffer, data: QByteArray) -> None:
    """
    Calls Qt's 'void QRhiResourceUpdateBatch::uploadStaticBuffer(
    QRhiBuffer *buf, QByteArray data)': when a pass takes the batch, the
    bytes of 'data' become those of 'buf', a buffer of the type
    'Immutable' or 'Static'. As in C++, Qt takes them only where 'data'
    is exactly as long as the buffer, and does nothing otherwise,
    without a word.

    Parameters
    ----------

    buf : QRhiBuffer
      Passed on as the address of its C++ object.

    data : QByteArray
      Passed on as a value: Qt keeps a copy, which shares the bytes of
      the C++ QByteArray as Qt's copies do.
    """
    #  void QRhiResourceUpdateBatch::uploadStaticBuffer(QRhiBuffer *buf,
    #      QByteArray data)
    self.uglySide.call(
        'ritual_cute_rhi_batch_upload_static_buffer_whole',
        self._addressOf(buf), self._valueOf(data))

  @overload(QRhiBuffer, object)
  def uploadStaticBuffer(self, buf: QRhiBuffer, data: object) -> None:
    """
    Calls Qt's 'void QRhiResourceUpdateBatch::uploadStaticBuffer(
    QRhiBuffer *buf, const void *data)': when a pass takes the batch,
    the first bytes of 'data', as many as the buffer holds, become
    those of 'buf', a buffer of the type 'Immutable' or 'Static'.

    Parameters
    ----------

    buf : QRhiBuffer
      Passed on as the address of its C++ object.

    data : object
      Any object with the buffer protocol, as bytes, a bytearray, a
      memoryview, an array.array or an array of numpy. Qt copies its
      bytes at once.

    Raises
    ------

    ValueError
      'data' holds fewer bytes than the buffer: Qt does not look, and
      would read past them.
    """
    #  void QRhiResourceUpdateBatch::uploadStaticBuffer(QRhiBuffer *buf,
    #      const void *data)
    address, held, count = self._memoryWithin('data', data)
    if count < buf.size():
      infoSpec = """QRhiResourceUpdateBatch.uploadStaticBuffer takes as
      many bytes as the buffer holds, which is %d, and was handed %d."""
      info = infoSpec % (buf.size(), count)
      raise ValueError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_cute_rhi_batch_upload_static_buffer_memory',
        self._addressOf(buf), address)

  @overload(QRhiBuffer, int, QByteArray)
  def uploadStaticBuffer(
      self,
      buf: QRhiBuffer,
      offset: int,
      data: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QRhiResourceUpdateBatch::uploadStaticBuffer(
    QRhiBuffer *buf, quint32 offset, QByteArray data)': as the form
    without 'offset', for a part of the buffer: the bytes of 'data' take
    the place of those of 'buf' from 'offset' on.
    """
    #  void QRhiResourceUpdateBatch::uploadStaticBuffer(QRhiBuffer *buf,
    #      quint32 offset, QByteArray data)
    self.uglySide.call(
        'ritual_cute_rhi_batch_upload_static_buffer',
        self._addressOf(buf), offset, self._valueOf(data))

  @overload(QRhiBuffer, int, object)
  def uploadStaticBuffer(
      self,
      buf: QRhiBuffer,
      offset: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void QRhiResourceUpdateBatch::uploadStaticBuffer(
    QRhiBuffer *buf, quint32 offset, quint32 size, const void *data)'
    with every byte of 'data', memory of Python: they take the place of
    those of 'buf' from 'offset' on. Qt copies them at once.

    Raises
    ------

    ValueError
      'data' holds no bytes.
    """
    #  void QRhiResourceUpdateBatch::uploadStaticBuffer(QRhiBuffer *buf,
    #      quint32 offset, quint32 size, const void *data)
    address, held, count = self._memoryWithin('data', data)
    self.uglySide.call(
        'ritual_cute_rhi_batch_upload_static_buffer_sized',
        self._addressOf(buf), offset,
        self._sizeWithin('uploadStaticBuffer', count, count), address)

  @overload(QRhiBuffer, int, int, object)
  def uploadStaticBuffer(
      self,
      buf: QRhiBuffer,
      offset: int,
      size: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void QRhiResourceUpdateBatch::uploadStaticBuffer(
    QRhiBuffer *buf, quint32 offset, quint32 size, const void *data)':
    as the forms without 'size', for the first 'size' bytes of 'data',
    memory of Python or a QByteArray. Qt copies them at once.

    Raises
    ------

    ValueError
      'size' is not from 1 to the number of bytes of 'data'.
    """
    #  void QRhiResourceUpdateBatch::uploadStaticBuffer(QRhiBuffer *buf,
    #      quint32 offset, quint32 size, const void *data)
    address, held, count = self._memoryWithin('data', data)
    self.uglySide.call(
        'ritual_cute_rhi_batch_upload_static_buffer_sized',
        self._addressOf(buf), offset,
        self._sizeWithin('uploadStaticBuffer', size, count), address)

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

  @overload(QRhiTexture, QRhiTextureUploadDescription)
  def uploadTexture(
      self,
      tex: QRhiTexture,
      desc: QRhiTextureUploadDescription,
  ) -> None:
    """
    Calls Qt's 'void QRhiResourceUpdateBatch::uploadTexture(QRhiTexture
    *tex, const QRhiTextureUploadDescription &desc)': when a pass takes
    the batch, the pixels of each entry of 'desc' go to its layer and
    level of 'tex'.

    Parameters
    ----------

    tex : QRhiTexture
      Passed on as the address of its C++ object.

    desc : QRhiTextureUploadDescription
      Passed on as a value: Qt copies the C++ object, which stays
      Python's own.
    """
    #  void QRhiResourceUpdateBatch::uploadTexture(QRhiTexture *tex, const
    #      QRhiTextureUploadDescription &desc)
    self.uglySide.call(
        'ritual_cute_rhi_batch_upload_texture_description',
        self._addressOf(tex), self._valueOf(desc))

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

  @overload(QRhiTexture, QRhiTexture, QRhiTextureCopyDescription)
  def copyTexture(
      self,
      dst: QRhiTexture,
      src: QRhiTexture,
      desc: QRhiTextureCopyDescription,
  ) -> None:
    """
    Calls Qt's 'void QRhiResourceUpdateBatch::copyTexture(QRhiTexture
    *dst, QRhiTexture *src, const QRhiTextureCopyDescription &desc)':
    when a pass takes the batch, the pixels 'desc' names of 'src' go to
    where it says in 'dst'.

    Parameters
    ----------

    dst : QRhiTexture
      Passed on as the address of its C++ object.

    src : QRhiTexture
      Passed on as the address of its C++ object.

    desc : QRhiTextureCopyDescription
      Passed on as a value: Qt copies the C++ object, which stays
      Python's own.
    """
    #  void QRhiResourceUpdateBatch::copyTexture(QRhiTexture *dst,
    #      QRhiTexture *src, const QRhiTextureCopyDescription &desc)
    self.uglySide.call(
        'ritual_cute_rhi_batch_copy_texture_description',
        self._addressOf(dst), self._addressOf(src), self._valueOf(desc))

  @overload(QRhiTexture)
  def generateMips(self, tex: QRhiTexture) -> None:
    """Calls Qt's 'void QRhiResourceUpdateBatch::generateMips(QRhiTexture
    *tex)'."""
    #  void QRhiResourceUpdateBatch::generateMips(QRhiTexture *tex)
    self.uglySide.call(
        'ritual_cute_rhi_batch_generate_mips', self._addressOf(tex))
