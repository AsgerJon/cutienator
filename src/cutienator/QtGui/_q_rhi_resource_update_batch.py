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

import copy
from functools import partial

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from typing import TYPE_CHECKING

from ..cute import CuteMixin, MetaCute, WAIT
from ..QtCore import QByteArray

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Tuple

#  The cute classes this file names and is not built on. Each is brought
#  in by the program that uses it, and a signature naming it waits until
#  then; see 'WAIT'.
QImage = WAIT['QImage']
QRhiBuffer = WAIT['QRhiBuffer']
QRhiReadbackDescription = WAIT['QRhiReadbackDescription']
QRhiReadbackResult = WAIT['QRhiReadbackResult']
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
  'uploadStaticBuffer', 'uploadTexture', 'copyTexture', 'generateMips',
  'readBackBuffer' and 'readBackTexture'. Every function Qt's class has is
  here.

  What to expect
  --------------

  - The bytes for a buffer are a QByteArray where Qt takes one, and
    memory of Python where Qt takes an address: any object with the
    buffer protocol, as the bytes 'struct.pack' gives, a bytearray, a
    memoryview, an array.array or an array of numpy. Qt copies memory
    at once. Where C++ has no form without a size, the bytes handed in
    say how many they are.
  - Reading back is for later: 'readBackBuffer' and 'readBackTexture' note
    what is to be read, and Qt writes it into the QRhiReadbackResult once
    the batch was run and the graphics card has come to it. cutienator
    holds the result until then, or until 'release()' gives the batch back
    unused; see QRhiReadbackResult. A batch merged into another leaves its
    read-backs to both, as it does all it holds.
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
  #  The numbers under which the results this batch reads into are held,
  #  until Qt has written there; see '_holdResult'.
  __asked_readbacks__ = ()
  #  Whether this batch reads back what a window shows, which only a frame
  #  of a swap chain can run; see 'QRhiCommandBuffer._checkRunnable'.
  __reads_swap_chain__ = False
  #  The cute buffers and textures a batch of 'nextResourceUpdateBatch'
  #  writes or reads, in a list, each with a function that looks whether it
  #  has what is written or read there: Qt finds them by their addresses
  #  alone as it runs the batch, and does not look; see '_checkUsed'.
  __used_resources__ = ()
  #  The cute QRhi that 'nextResourceUpdateBatch' was called on for this
  #  batch, or None where Qt handed the batch to a function of the program.
  __kept_rhi__ = None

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
    goes back to its QRhi unused. What it was to read back is never read,
    and cutienator lets go of the results."""
    #  void QRhiResourceUpdateBatch::release()
    self.uglySide.call('ritual_cute_rhi_batch_release')
    self._dropResults(*self.__asked_readbacks__)
    self.__reads_swap_chain__ = False
    self.__used_resources__ = []

  @overload(THIS)
  def merge(self, other: QRhiResourceUpdateBatch) -> None:
    """Calls Qt's 'void
    QRhiResourceUpdateBatch::merge(QRhiResourceUpdateBatch *other)': this
    batch does what 'other' was to do as well. 'other' still holds it, and
    is most often given back with 'release()' then."""
    #  void QRhiResourceUpdateBatch::merge(QRhiResourceUpdateBatch *other)
    if other.__reads_swap_chain__:
      self._checkOwn()
    held = [self._holdResult(one) for one in other._getAskedResults()]
    try:
      self.uglySide.call(
          'ritual_cute_rhi_batch_merge', self._addressOf(other))
    except NotImplementedError:
      #  No ritual here: Qt took nothing over.
      self._dropResults(*held)
      raise
    if self.__kept_rhi__ is not None:
      self.__used_resources__.extend([*other.__used_resources__])
    if other.__reads_swap_chain__:
      self.__reads_swap_chain__ = True

  def _useOf(self, resource: Any, look: Callable[[], None]) -> int:
    """
    Gives what a ritual takes in the place of a buffer or a texture this
    batch writes or reads once it is run, and holds the cute object until
    then. A batch Qt handed over it runs itself.

    Parameters
    ----------

    resource : Any
      The cute buffer or texture.

    look : Callable[[], None]
      Raises where the resource does not have what is written or read. It is
      called here, and again before the batch is run, as the resource may be
      made anew between the two; see '_checkUsed'.
    """
    address = self._addressOf(resource)
    look()
    if self.__kept_rhi__ is not None:
      self.__used_resources__.append((resource, look))
    return address

  def _checkUsed(self) -> None:
    """
    Looks whether what this batch writes and reads is there, before it is
    run: Qt reads each by its address, and does not look.

    Raises
    ------

    RuntimeError
      One was removed since, as by 'deleteLater()'.

    ValueError
      One the program had made has nothing on the graphics card, or was
      changed since its 'create()'; see 'QRhiResource._checkMade'. Or a
      buffer is smaller now than what is written there.

    IndexError
      A texture has fewer layers or levels now.
    """
    for resource, look in self.__used_resources__:
      resource.uglySide.getAddress()
      resource._checkMade()
      look()

  @staticmethod
  def _checkBytes(
      name: str, buf: QRhiBuffer, offset: int, size: int) -> None:
    """
    Looks whether a buffer has as many bytes from an offset on as a function
    of the name given writes or reads there: Qt does not look.

    Raises
    ------

    ValueError
      It has not, or the size is none.
    """
    if offset < 0 or size < 1 or offset + size > buf.size():
      infoSpec = """QRhiResourceUpdateBatch.%s takes one byte or more of
      those the buffer holds, which are %d, and was handed the offset %d and
      the size %d."""
      info = infoSpec % (name, buf.size(), offset, size)
      raise ValueError(' '.join(info.split()))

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
      the C++ QByteArray as Qt's copies do. Nothing is done for no bytes, as
      in Qt.

    Raises
    ------

    ValueError
      The buffer does not have those bytes: Qt does not look, and would
      write past them.
    """
    #  void QRhiResourceUpdateBatch::updateDynamicBuffer(QRhiBuffer *buf,
    #      quint32 offset, QByteArray data)
    if data.isEmpty():
      return
    look = partial(
        self._checkBytes, 'updateDynamicBuffer', buf, offset, data.size())
    self.uglySide.call(
        'ritual_cute_rhi_batch_update_dynamic_buffer',
        self._useOf(buf, look), offset, self._valueOf(data))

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

    Raises
    ------

    ValueError
      The buffer does not have those bytes: Qt does not look, and would
      write past them.
    """
    #  void QRhiResourceUpdateBatch::updateDynamicBuffer(QRhiBuffer *buf,
    #      quint32 offset, quint32 size, const void *data)
    address, held, count = self._memoryWithin('data', data)
    if not count:
      return
    look = partial(
        self._checkBytes, 'updateDynamicBuffer', buf, offset, count)
    self.uglySide.call(
        'ritual_cute_rhi_batch_update_dynamic_buffer_sized',
        self._useOf(buf, look), offset, count, address)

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
      'size' is not from 1 to the number of bytes of 'data', or the buffer
      does not have those bytes.
    """
    #  void QRhiResourceUpdateBatch::updateDynamicBuffer(QRhiBuffer *buf,
    #      quint32 offset, quint32 size, const void *data)
    address, held, count = self._memoryWithin('data', data)
    size = self._sizeWithin('updateDynamicBuffer', size, count)
    look = partial(
        self._checkBytes, 'updateDynamicBuffer', buf, offset, size)
    self.uglySide.call(
        'ritual_cute_rhi_batch_update_dynamic_buffer_sized',
        self._useOf(buf, look), offset, size, address)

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
    if data.isEmpty() or data.size() != buf.size():
      return
    look = partial(
        self._checkBytes, 'uploadStaticBuffer', buf, 0, data.size())
    self.uglySide.call(
        'ritual_cute_rhi_batch_upload_static_buffer_whole',
        self._useOf(buf, look), self._valueOf(data))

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
    if not buf.size():
      return
    look = partial(
        self._checkBytes, 'uploadStaticBuffer', buf, 0, buf.size())
    self.uglySide.call(
        'ritual_cute_rhi_batch_upload_static_buffer_memory',
        self._useOf(buf, look), address)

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
    the place of those of 'buf' from 'offset' on. Nothing is done for no
    bytes, as in Qt.

    Raises
    ------

    ValueError
      The buffer does not have those bytes: Qt does not look, and would
      write past them.
    """
    #  void QRhiResourceUpdateBatch::uploadStaticBuffer(QRhiBuffer *buf,
    #      quint32 offset, QByteArray data)
    if data.isEmpty():
      return
    look = partial(
        self._checkBytes, 'uploadStaticBuffer', buf, offset, data.size())
    self.uglySide.call(
        'ritual_cute_rhi_batch_upload_static_buffer',
        self._useOf(buf, look), offset, self._valueOf(data))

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
      'data' holds no bytes, or the buffer does not have those bytes.
    """
    #  void QRhiResourceUpdateBatch::uploadStaticBuffer(QRhiBuffer *buf,
    #      quint32 offset, quint32 size, const void *data)
    address, held, count = self._memoryWithin('data', data)
    size = self._sizeWithin('uploadStaticBuffer', count, count)
    look = partial(self._checkBytes, 'uploadStaticBuffer', buf, offset, size)
    self.uglySide.call(
        'ritual_cute_rhi_batch_upload_static_buffer_sized',
        self._useOf(buf, look), offset, size, address)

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
      'size' is not from 1 to the number of bytes of 'data', or the buffer
      does not have those bytes.
    """
    #  void QRhiResourceUpdateBatch::uploadStaticBuffer(QRhiBuffer *buf,
    #      quint32 offset, quint32 size, const void *data)
    address, held, count = self._memoryWithin('data', data)
    size = self._sizeWithin('uploadStaticBuffer', size, count)
    look = partial(self._checkBytes, 'uploadStaticBuffer', buf, offset, size)
    self.uglySide.call(
        'ritual_cute_rhi_batch_upload_static_buffer_sized',
        self._useOf(buf, look), offset, size, address)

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
        self._useOf(tex, partial(tex._checkPlaces, (0, 0))),
        self._valueOf(image))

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

    Raises
    ------

    IndexError
      The texture has no such layer or level as an entry names: Qt does not
      look, and would write outside of it.

    ValueError
      The 'destinationTopLeft' of an entry is left of the texture or above
      it: Qt looks at the other two sides alone, and would write before its
      first pixel.
    """
    #  void QRhiResourceUpdateBatch::uploadTexture(QRhiTexture *tex, const
    #      QRhiTextureUploadDescription &desc)
    places = []
    for entry in map(desc.entryAt, range(desc.entryCount())):
      corner = entry.description().destinationTopLeft()
      if corner.x() < 0 or corner.y() < 0:
        infoSpec = """QRhiResourceUpdateBatch.uploadTexture writes from a
        pixel of the texture on, and was handed the place (%d, %d)."""
        info = infoSpec % (corner.x(), corner.y())
        raise ValueError(' '.join(info.split()))
      places.append((entry.layer(), entry.level()))
    self.uglySide.call(
        'ritual_cute_rhi_batch_upload_texture_description',
        self._useOf(tex, partial(tex._checkPlaces, *places)),
        self._valueOf(desc))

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
        self._useOf(dst, partial(dst._checkPlaces, (0, 0))),
        self._useOf(src, partial(src._checkPlaces, (0, 0))))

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

    Raises
    ------

    IndexError
      One of the two has no such layer or level as 'desc' names.
    """
    #  void QRhiResourceUpdateBatch::copyTexture(QRhiTexture *dst,
    #      QRhiTexture *src, const QRhiTextureCopyDescription &desc)
    into = desc.destinationLayer(), desc.destinationLevel()
    source = desc.sourceLayer(), desc.sourceLevel()
    self.uglySide.call(
        'ritual_cute_rhi_batch_copy_texture_description',
        self._useOf(dst, partial(dst._checkPlaces, into)),
        self._useOf(src, partial(src._checkPlaces, source)),
        self._valueOf(desc))

  @overload(QRhiTexture)
  def generateMips(self, tex: QRhiTexture) -> None:
    """Calls Qt's 'void QRhiResourceUpdateBatch::generateMips(QRhiTexture
    *tex)'."""
    #  void QRhiResourceUpdateBatch::generateMips(QRhiTexture *tex)
    self.uglySide.call(
        'ritual_cute_rhi_batch_generate_mips',
        self._useOf(tex, partial(tex._checkPlaces, (0, 0))))

  @overload(QRhiBuffer, int, int, QRhiReadbackResult)
  def readBackBuffer(
      self,
      buf: QRhiBuffer,
      offset: int,
      size: int,
      result: QRhiReadbackResult,
  ) -> None:
    """
    Calls Qt's 'void QRhiResourceUpdateBatch::readBackBuffer(QRhiBuffer
    *buf, quint32 offset, quint32 size, QRhiReadbackResult *result)': once
    the batch was run and the graphics card has come to it, 'result.data'
    holds 'size' bytes of 'buf' from 'offset' on, and Qt calls
    'result.completed'.

    Parameters
    ----------

    buf : QRhiBuffer
      Passed on as the address of its C++ object. Reading one of another
      usage than 'UniformBuffer' needs
      'QRhi.Feature.ReadBackNonUniformBuffer'.

    offset : int
      Passed on as it is.

    size : int
      Passed on as it is.

    result : QRhiReadbackResult
      Passed on as the address of its C++ object, which stays Python's own.
      It is held until Qt has written into it.

    Raises
    ------

    ValueError
      The buffer does not have those bytes: Qt does not look, and would
      read past them.
    """
    #  void QRhiResourceUpdateBatch::readBackBuffer(QRhiBuffer *buf, quint32
    #      offset, quint32 size, QRhiReadbackResult *result)
    look = partial(self._checkBytes, 'readBackBuffer', buf, offset, size)
    self._readInto(
        result, 'ritual_cute_rhi_batch_read_back_buffer',
        self._useOf(buf, look), offset, size)

  @overload(QRhiReadbackDescription, QRhiReadbackResult)
  def readBackTexture(
      self,
      rb: QRhiReadbackDescription,
      result: QRhiReadbackResult,
  ) -> None:
    """
    Calls Qt's 'void QRhiResourceUpdateBatch::readBackTexture(const
    QRhiReadbackDescription &rb, QRhiReadbackResult *result)': once the
    batch was run and the graphics card has come to it, 'result' holds the
    pixels 'rb' names, with their format and size, and Qt calls
    'result.completed'.

    Parameters
    ----------

    rb : QRhiReadbackDescription
      Passed on as a value: Qt copies the C++ object, which stays Python's
      own. One that names no texture stands for the picture of the window
      being drawn: the batch is then handed to the command buffer of a swap
      chain, 'swapChain.currentFrameCommandBuffer()', which has the flag
      'QRhiSwapChain.Flag.UsedAsTransferSource'. Every other command buffer
      refuses the batch, with 'ValueError'.

    result : QRhiReadbackResult
      Passed on as the address of its C++ object, which stays Python's own.
      It is held until Qt has written into it.

    Raises
    ------

    IndexError
      The texture has no such layer or level as 'rb' names.

    ValueError
      'rb' names a part of a level where Qt's Null backend would write past
      the end of 'result.data'; see '_checkReadable'. Or it names no
      texture, and Qt handed this batch to the program; see '_checkOwn'.
    """
    #  void QRhiResourceUpdateBatch::readBackTexture(const
    #      QRhiReadbackDescription &rb, QRhiReadbackResult *result)
    texture = rb.texture()
    if texture is None:
      self._checkOwn()
    else:
      #  A copy, as Qt takes one: 'rb' may be changed before the run.
      self._useOf(texture, partial(self._checkReadable, copy.copy(rb)))
    self._readInto(
        result, 'ritual_cute_rhi_batch_read_back_texture',
        self._valueOf(rb))
    if texture is None:
      self.__reads_swap_chain__ = True

  def _checkOwn(self) -> None:
    """
    Refuses to read a window back by a batch Qt handed to a function of the
    program, as 'QSGTexture.commitTextureOperations': Qt runs that one
    itself, in a frame that may have no window, and then ends the program.

    Raises
    ------

    ValueError
      The batch is none 'QRhi.nextResourceUpdateBatch()' gave.
    """
    if self.__kept_rhi__ is None:
      info = """A QRhiReadbackDescription that names no texture reads back
      what a window shows, and is for a batch of the program's own, from
      'QRhi.nextResourceUpdateBatch()'. Qt handed this one over and runs it
      itself, in a frame that may have no window."""
      raise ValueError(' '.join(info.split()))

  @staticmethod
  def _checkReadable(rb: QRhiReadbackDescription) -> None:
    """
    Refuses what 'readBackTexture' would end the program with, of a
    description that names a texture.

    Raises
    ------

    IndexError
      The texture has no such layer or level.

    ValueError
      The texture is an RGBA8 one of Qt's Null backend, which draws nothing
      and is there for tests, and not the whole of the level is asked for:
      that backend makes room for the pixels of the rect and writes every
      row of the level there.
    """
    texture = rb.texture()
    texture._checkPlaces((rb.layer(), rb.level()))
    rect, rhi = rb.rect(), texture.rhi()
    if not rect.isValid() or rhi.backend() != rhi.Implementation.Null:
      return
    if texture.format() != texture.Format.RGBA8:
      return
    size = rhi.sizeForMipLevel(rb.level(), texture.pixelSize())
    asked = (rect.x(), rect.y(), rect.width(), rect.height())
    if asked != (0, 0, size.width(), size.height()):
      infoSpec = """Qt's Null backend reads a level of an RGBA8 texture
      back whole alone, which is %d by %d pixels here, and was asked for %d
      by %d pixels from (%d, %d) on. Every other backend takes a part of
      it."""
      info = infoSpec % (size.width(), size.height(), *asked[2:], *asked[:2])
      raise ValueError(' '.join(info.split()))

  def _readInto(
      self,
      result: QRhiReadbackResult,
      ritual: str,
      *args: Any,
  ) -> None:
    """Runs the ritual that asks this batch to read into 'result', which is
    its last argument, and holds the result from before that."""
    held = self._holdResult(result)
    try:
      self.uglySide.call(ritual, *args, self._valueOf(result))
    except NotImplementedError:
      #  No ritual here: Qt was asked for nothing, and never writes.
      self._dropResults(held)
      raise

  def _holdResult(self, result: QRhiReadbackResult) -> int:
    """
    Holds a result this batch is to read into: Qt keeps its address from
    now on and writes there later, by when the program may have let go of
    it. It is let go of as Qt has written, by the function of C in
    'QRhiReadbackResult._cuteReadbacks', or by 'release'. The same result
    may be held more than once.

    Returns
    -------

    int
      The number it is held under.
    """
    waiting, _, numbers = result._cuteReadbacks()
    number = next(numbers)
    waiting[number] = (self._valueOf(result), result)
    asked = [one for one in self.__asked_readbacks__ if one in waiting]
    self.__asked_readbacks__ = (*asked, number)
    return number

  def _getAskedResults(self) -> List[QRhiReadbackResult]:
    """Gives the results this batch was asked to read into and Qt has not
    written into yet."""
    if not self.__asked_readbacks__:
      return []
    from . import QRhiReadbackResult
    waiting = QRhiReadbackResult._cuteReadbacks()[0]
    found = [waiting.get(one, None) for one in self.__asked_readbacks__]
    return [entry[1] for entry in found if entry is not None]

  def _dropResults(self, *numbers: int) -> None:
    """Lets go of results Qt will not write into, by the numbers they are
    held under."""
    if not numbers:
      return
    from . import QRhiReadbackResult
    waiting = QRhiReadbackResult._cuteReadbacks()[0]
    for number in numbers:
      waiting.pop(number, None)
    asked = self.__asked_readbacks__
    self.__asked_readbacks__ = (*(n for n in asked if n not in numbers),)
