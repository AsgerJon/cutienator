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

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QByteArray
from . import QRhiResource

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Tuple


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
  'nativeBuffer', 'beginFullDynamicBufferUpdateForCurrentFrame',
  'endFullDynamicBufferUpdateForCurrentFrame' and
  'fullDynamicBufferUpdateForCurrentFrame'; the enumerating classes
  'Type' and 'UsageFlag'; and the struct Qt writes inside the class,
  'NativeBuffer', a class in here with Qt's data members as attributes.
  Every function Qt's QRhiBuffer has is here.

  How its bytes get there
  -----------------------

  A buffer has nothing on the graphics card until its 'create()'. Its
  bytes are handed to a batch, which a pass then takes:
  'QRhiResourceUpdateBatch.uploadStaticBuffer(buffer, data)' for a buffer
  of the type 'Immutable' or 'Static', 'updateDynamicBuffer(buffer,
  offset, data)' for one of the type 'Dynamic'. 'data' is a QByteArray,
  or memory of Python: the bytes 'struct.pack' gives, a bytearray, an
  array of numpy.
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

  #  The struct Qt writes inside QRhiBuffer, a class in here as in C++.

  class NativeBuffer(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiBuffer::NativeBuffer: what a buffer is to the
    graphics API under Qt's rendering layer (OpenGL, Vulkan, Direct3D,
    Metal): up to three addresses, each of what that API knows one buffer of
    its own by, and how many of the three are in use.
    'QRhiBuffer.nativeBuffer' gives one, for a library that draws with that
    API itself.

    A struct of C++ with data members alone, which a program makes,
    'QRhiBuffer.NativeBuffer()', and whose attributes it then sets. C++ hands
    one around as a copy, so every C++ object behind a cute one is Python's
    own: it is removed, by the ritual named in '__delete_ritual__', when the
    cute object goes.

    What exists
    -----------

    The data members of Qt's struct are attributes, 2 in all, named here with
    what each holds in one just made: 'objects' (three times None),
    'slotCount' (0); see the section 'NAMESPACE'. It can be made from Python,
    in 2 ways; see '__init__'.

    What to expect
    --------------

    - Each attribute is read and written in the C++ object at once. Anything
      but what the member holds is refused with 'TypeException', and never
      reaches C++.
    - 'objects' is a tuple of three, where C++ has an array of three
      addresses: each an address, a whole number, or None for no address.
      Writing it takes a tuple or a list of three; 0 is no address there,
      and is read as None.
    - Each address is that of a place in memory holding what the graphics API
      in use knows a buffer by, never that thing itself: the address of a
      'GLuint' with OpenGL ('ctypes.c_uint.from_address(address).value' reads
      it), of a 'VkBuffer' with Vulkan, and with Direct3D and Metal the
      address of an address of the buffer object of that API.
    - 'slotCount' says how many of the three are in use, from the first on: 0
      where nothing of the graphics API stands behind the buffer, which is no
      error; often 1 for a buffer of the type 'Immutable' or 'Static'; 2 or 3
      for one of the type 'Dynamic', where Qt keeps a buffer for each frame
      under way, and 'QRhi.currentFrameSlot()' says which one the frame being
      drawn uses.
    - Qt writes no '==' for the struct: two cute objects are equal where they
      are one object, as Python has it.
    - What a buffer gives is a copy: changing it changes nothing in the
      buffer. The buffers the addresses lead to stay Qt's: Python removes
      none of them when the NativeBuffer goes.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiBuffer::NativeBuffer'

    #  The destructor the compiler writes for the struct. Naming it makes
    #  this a value class: Python owns every C++ object behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = 'ritual_cute_rhi_native_buffer_drop'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiBuffer::NativeBuffer, each read and
    #  written by rituals of its own.
    objects = Field()
    slotCount = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @objects.GET
    def _getObjects(self) -> tuple:
      """
      Reads Qt's data member 'const void
      *QRhiBuffer::NativeBuffer::objects[3]'.

      Returns
      -------

      tuple
        The three addresses, each a whole number, or None for no address.
      """
      #  reads the data member const void
      #      *QRhiBuffer::NativeBuffer::objects[3]
      return (*(self.uglySide.call(
          'ritual_cute_rhi_native_buffer_object_at', index,
      ) for index in range(3)),)

    @slotCount.GET
    def _getSlotCount(self) -> int:
      """
      Reads Qt's data member 'int QRhiBuffer::NativeBuffer::slotCount'.
      """
      #  reads the data member int QRhiBuffer::NativeBuffer::slotCount
      return self.uglySide.call('ritual_cute_rhi_native_buffer_slot_count')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @objects.SET
    def _setObjects(self, value: tuple) -> None:
      """
      Writes Qt's data member 'const void
      *QRhiBuffer::NativeBuffer::objects[3]': three addresses, in a tuple or
      a list, each a whole number or None for no address. Anything else is
      refused with 'TypeException', another count than three with
      'ValueError', and a whole number that is no address, as one below 0,
      with 'OverflowError'; nothing is written then.
      """
      if not isinstance(value, (tuple, list)):
        raise TypeException('objects', value, tuple, list)
      if len(value) != 3:
        infoSpec = """QRhiBuffer.NativeBuffer.objects holds three addresses,
        and was handed %d."""
        raise ValueError(' '.join((infoSpec % len(value)).split()))
      top = 2 ** (8 * ctypes.sizeof(ctypes.c_void_p)) - 1
      for one in value:
        if one is None:
          continue
        if not isinstance(one, int):
          raise TypeException('address', one, int, type(None))
        if not 0 <= one <= top:
          infoSpec = """QRhiBuffer.NativeBuffer.objects takes addresses,
          whole numbers from 0 to %d, and was handed %d."""
          raise OverflowError(' '.join((infoSpec % (top, one)).split()))
      #  writes the data member const void
      #      *QRhiBuffer::NativeBuffer::objects[3]
      for index, one in enumerate(value):
        self.uglySide.call(
            'ritual_cute_rhi_native_buffer_set_object_at', index, one)

    @slotCount.SET
    def _setSlotCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int QRhiBuffer::NativeBuffer::slotCount'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('slotCount', value, int)
      #  writes the data member int QRhiBuffer::NativeBuffer::slotCount
      self.uglySide.call(
          'ritual_cute_rhi_native_buffer_set_slot_count', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> NativeBuffer:
      """
      Gives a new NativeBuffer made by C++'s copy constructor: a C++ object
      of its own, which Python owns, holding what this one holds.
      """
      return QRhiBuffer.NativeBuffer(self)

    def __deepcopy__(self, memo: dict) -> NativeBuffer:
      """As '__copy__': C++ copies a NativeBuffer whole."""
      return QRhiBuffer.NativeBuffer(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiBuffer::NativeBuffer::NativeBuffer()', which is called at the
      first use: every data member is zero then, as the docstring of the
      class has it.
      """
      #  QRhiBuffer::NativeBuffer::NativeBuffer()
      self._noteCreation(
          QRhiBuffer.NativeBuffer, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_rhi_native_buffer_new',
          ))

    @overload(THIS)
    def __init__(self, other: NativeBuffer) -> None:
      """
      Calls Qt's 'QRhiBuffer::NativeBuffer::NativeBuffer(const
      QRhiBuffer::NativeBuffer &other)' at once, as C++ does: Qt reads what
      it is handed as it is now.

      Parameters
      ----------

      other : NativeBuffer
        Passed on as a value: Qt reads the C++ object, which stays Python's
        own.
      """
      #  QRhiBuffer::NativeBuffer::NativeBuffer(const
      #      QRhiBuffer::NativeBuffer &other)
      self._noteCreation(
          QRhiBuffer.NativeBuffer, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_rhi_native_buffer_copy',
              self._valueOf(other),
          ))
      self._getUglySide()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    self.uglySide.call(
        'ritual_cute_rhi_buffer_set_type', self._namedNumber('t', t))

  @overload(UsageFlags)
  def setUsage(self, u: UsageFlags) -> None:
    """Calls Qt's 'void QRhiBuffer::setUsage(UsageFlags u)'."""
    #  void QRhiBuffer::setUsage(UsageFlags u)
    self.uglySide.call(
        'ritual_cute_rhi_buffer_set_usage', self._namedNumber('u', u))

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
    return self._noteMade(self.uglySide.call(
        'ritual_cute_rhi_buffer_create'))

  def nativeBuffer(self) -> NativeBuffer:
    """
    Calls Qt's 'NativeBuffer QRhiBuffer::nativeBuffer()': what the buffer
    is to the graphics API under Qt's rendering layer, for a library that
    draws with that API itself. Before it answers, Qt carries out the
    writes to the buffer that were still waiting.

    Returns
    -------

    NativeBuffer
      A new cute NativeBuffer around the copy Qt gave back. Python owns
      it. Its 'slotCount' is 0 where nothing of the graphics API stands
      behind the buffer, as on the Null backend: that is no error.
    """
    #  NativeBuffer QRhiBuffer::nativeBuffer()
    address = self.uglySide.call('ritual_cute_rhi_buffer_native_buffer')
    return QRhiBuffer.NativeBuffer._cuteOwning(address)

  def _getMeasures(self) -> Tuple[Any, ...]:
    """Gives the size the buffer is made of; see 'QRhiResource'."""
    return (self.size(),)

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

    Raises
    ------

    ValueError
      The buffer was not made, or 'setSize' was called since: the bytes are
      not there.
    """
    self._checkMade()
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
      memory that is not there. Or the buffer was not made, or 'setSize' was
      called since.
    """
    self._checkMade()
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
