"""
QRhiBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiBuffer in 'rhi/qrhi.h', a
#  folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, CuteNum
from ..QtCore import QByteArray
from . import QRhiResource

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QRhiBuffer(QRhiResource):
  """
  The cute side of Qt's QRhiBuffer: bytes on the graphics card, as the
  corners of what is drawn (a vertex buffer), the order they are taken
  in (an index buffer) or the numbers a shader reads (a uniform buffer).

  It is built on the cute 'QRhiResource', as Qt's QRhiBuffer is built on
  Qt's QRhiResource, and has everything that class has.

  An eldritch class: a program cannot make one by calling the class. Qt
  makes them, by 'QRhi.newBuffer(type, usage, size)'. Python never
  removes the C++ object by itself; see 'QRhiResource'.

  What exists
  -----------

  'type', 'setType', 'usage', 'setUsage', 'size', 'setSize', 'create',
  'beginFullDynamicBufferUpdateForCurrentFrame',
  'endFullDynamicBufferUpdateForCurrentFrame' and
  'fullDynamicBufferUpdateForCurrentFrame', and the enums 'Type' and
  'UsageFlag'.

  How its bytes get there
  -----------------------

  A buffer has nothing on the graphics card until its 'create()'. Its
  bytes are handed to a batch, which a pass then takes:
  'QRhiResourceUpdateBatch.uploadStaticBuffer(buffer, data)' for a buffer
  of the type 'Immutable' or 'Static', 'updateDynamicBuffer(buffer,
  offset, data)' for one of the type 'Dynamic'. 'data' is a QByteArray,
  or memory of Python: the bytes 'struct.pack' gives, a bytearray, an
  array of numpy.

  What is left out, and why
  -------------------------

  - Qt's 'nativeBuffer': gives a 'QRhiBuffer::NativeBuffer', a struct
    written inside the class, which has no cute form yet.
  """

  class Type(CuteNum):
    """
    The enum 'QRhiBuffer::Type' of Qt, with the 3 names Qt gives in it.
    """

    Immutable = Kee[int](0)
    Static = Kee[int](1)
    Dynamic = Kee[int](2)

  class UsageFlag(CuteFlags, number='unsigned int'):
    """
    The flags enum 'QRhiBuffer::UsageFlag' of Qt, with the 5 names Qt
    gives in it. Qt names the type of its combinations
    'QRhiBuffer::UsageFlags'.
    """

    VertexBuffer = 0x1
    IndexBuffer = 0x2
    UniformBuffer = 0x4
    StorageBuffer = 0x8
    IndirectBuffer = 0x10

  UsageFlags = UsageFlag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiBuffer'

  #  A program may use a QRhiBuffer and may not make one: Qt's QRhi alone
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

  def type(self) -> Type:
    """Calls Qt's 'Type QRhiBuffer::type() const'."""
    #  Type QRhiBuffer::type() const
    return QRhiBuffer.Type(self.uglySide.call(
        'ritual_cute_rhi_buffer_type',
    ))

  def usage(self) -> UsageFlags:
    """
    Calls Qt's 'UsageFlags QRhiBuffer::usage() const'.

    Returns
    -------

    UsageFlags
      The value standing for the combination Qt gave back.
    """
    #  UsageFlags QRhiBuffer::usage() const
    return QRhiBuffer.UsageFlags(self.uglySide.call(
        'ritual_cute_rhi_buffer_usage',
    ))

  def size(self) -> int:
    """Calls Qt's 'quint32 QRhiBuffer::size() const': the number of
    bytes."""
    #  quint32 QRhiBuffer::size() const
    return self.uglySide.call('ritual_cute_rhi_buffer_size')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Type)
  def setType(self, t: Type) -> None:
    """Calls Qt's 'void QRhiBuffer::setType(Type t)'."""
    #  void QRhiBuffer::setType(Type t)
    self.uglySide.call('ritual_cute_rhi_buffer_set_type', t.value)

  @overload(UsageFlags)
  def setUsage(self, u: UsageFlags) -> None:
    """Calls Qt's 'void QRhiBuffer::setUsage(UsageFlags u)'."""
    #  void QRhiBuffer::setUsage(UsageFlags u)
    self.uglySide.call('ritual_cute_rhi_buffer_set_usage', u.value)

  @overload(int)
  def setSize(self, sz: int) -> None:
    """Calls Qt's 'void QRhiBuffer::setSize(quint32 sz)'. The buffer has
    the new size on the graphics card after its next 'create()'."""
    #  void QRhiBuffer::setSize(quint32 sz)
    self.uglySide.call('ritual_cute_rhi_buffer_set_size', sz)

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

  def create(self) -> bool:
    """
    Calls Qt's 'bool QRhiBuffer::create()': makes what the buffer has on
    the graphics card, of the type, usage and size it has now.

    Returns
    -------

    bool
      Whether Qt made it.
    """
    #  bool QRhiBuffer::create()
    return self.uglySide.call('ritual_cute_rhi_buffer_create')

  def beginFullDynamicBufferUpdateForCurrentFrame(
      self,
  ) -> Optional[memoryview]:
    """
    Calls Qt's 'char *QRhiBuffer::
    beginFullDynamicBufferUpdateForCurrentFrame()', and gives the bytes it
    points at as a 'memoryview', which Python writes the whole of the
    buffer into. Qt's way of filling a buffer of the type 'Dynamic'
    without a batch, in a frame, when all of it changes.

    Returns
    -------

    Optional[memoryview]
      The bytes of the buffer for the frame being drawn, of the format
      'B' and 'size()' long; None where Qt gives no pointer, as for a
      buffer that is not of the type 'Dynamic' on most backends. It is
      good until 'endFullDynamicBufferUpdateForCurrentFrame()', which
      has to follow: nothing may be read from or written into the view
      after it, as with Qt's pointer.
    """
    #  char *QRhiBuffer::beginFullDynamicBufferUpdateForCurrentFrame()
    address = self.uglySide.call('ritual_cute_rhi_buffer_begin_full_update')
    size = self.size()
    if not address or not size:
      return None
    held = (ctypes.c_ubyte * size).from_address(address)
    #  The array over Qt's bytes holds the buffer, and the view the array.
    held.buffer = self
    return memoryview(held).cast('B')

  def endFullDynamicBufferUpdateForCurrentFrame(self) -> None:
    """Calls Qt's 'void QRhiBuffer::
    endFullDynamicBufferUpdateForCurrentFrame()': the bytes written since
    'beginFullDynamicBufferUpdateForCurrentFrame()' are the buffer's."""
    #  void QRhiBuffer::endFullDynamicBufferUpdateForCurrentFrame()
    self.uglySide.call('ritual_cute_rhi_buffer_end_full_update')

  @overload(object)
  @overload(object, int)
  def fullDynamicBufferUpdateForCurrentFrame(
      self,
      data: object,
      size: int = 0,
  ) -> None:
    """
    Calls Qt's 'void QRhiBuffer::fullDynamicBufferUpdateForCurrentFrame(
    const void *data, quint32 size)': the first 'size' bytes of 'data'
    take the place of the first bytes of a buffer of the type 'Dynamic',
    for the frame being drawn.

    Parameters
    ----------

    data : object
      Any object with the buffer protocol, as bytes, a bytearray, a
      memoryview, an array.array or an array of numpy; a QByteArray is
      taken as its bytes. Qt copies them at once.

    size : int
      May be left out, as in Qt: it is then every byte of 'data', where
      Qt, which cannot know that number, takes the size of the buffer.

    Raises
    ------

    TypeException
      'data' holds no bytes to hand Qt.

    ValueError
      'size' is not from 1 to the number of bytes of 'data', or is more
      than the buffer holds: Qt checks neither, and would read or write
      memory that is not there.
    """
    #  void QRhiBuffer::fullDynamicBufferUpdateForCurrentFrame(const void
    #      *data, quint32 size)
    held = data.data() if isinstance(data, QByteArray) else data
    try:
      if held is None or isinstance(held, (int, str, list, tuple)):
        raise TypeError('data')
      count = memoryview(held).nbytes
    except TypeError:
      raise TypeException(
          'data', data, bytes, bytearray, memoryview, QByteArray)
    size = size or count
    if not 0 < size <= min(count, self.size()):
      infoSpec = """QRhiBuffer.fullDynamicBufferUpdateForCurrentFrame
      takes from 1 to %d bytes, as many as it is handed and as the
      buffer holds, and was to take %d."""
      info = infoSpec % (min(count, self.size()), size)
      raise ValueError(' '.join(info.split()))
    address, made = self._memoryOf(held, None, False)
    self.uglySide.call('ritual_cute_rhi_buffer_full_update', address, size)
