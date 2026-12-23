"""
QOpenGLBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/qopenglbuffer.h, Qt 6.12.0. Changes made here are lost, save
#  'read', 'write', 'allocate', written by hand on 2026-12-18, and
#  '__ugly_class__', '__doc__', written by hand on 2026-12-22, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute
from ..occult import GlUgly, Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QOpenGLBuffer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpenGLBuffer: a plain Python object standing in
  front of one C++ QOpenGLBuffer.

  C++ hands a QOpenGLBuffer around as a copy, so every C++ QOpenGLBuffer
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLBuffer that has a ritual and that Python can
  call so far, 17 names in all: 'swap', 'type', 'usagePattern',
  'setUsagePattern', 'create', 'isCreated', 'destroy', 'bind', 'release',
  'bufferId', 'size', 'read', 'write', 'allocate', 'map', 'mapRange',
  'unmap'. It can be made from Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLBuffer::QOpenGLBuffer(QOpenGLBuffer &&other)': takes a type
    Python has no way to hand over yet.
  - Qt's 'QOpenGLBuffer::~QOpenGLBuffer()': the destructor: Python removes
    its C++ QOpenGLBuffer by it, and has no other use for it.
  - Qt's 'QOpenGLBuffer &QOpenGLBuffer::operator=(const QOpenGLBuffer
    &other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QOpenGLBuffer &QOpenGLBuffer::operator=(QOpenGLBuffer &&other)':
    assignment: Python binds a name and has no operator for it.

  What has no ritual
  ------------------

  2 of the 28 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QOpenGLBuffer is created by 'QOpenGLBuffer(...)' at once where it
    is handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - 'read' raises 'RuntimeError' where 'create' has not given True yet, and
    so does what calls OpenGL where no QOpenGLContext is current on this
    thread: Qt does not look at either. What Qt looks at itself does nothing
    or gives False, as in C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLBuffer back gives a copy the ritual made for
    Python, in a new cute QOpenGLBuffer.
  - Qt's QOpenGLBuffer has static functions beside functions of the object at
    'release'. Through an object, as in C++, a call only a static function
    takes is handed to it, through the class.
  """

  #  The enums Qt writes inside QOpenGLBuffer, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Access(CuteNum):
    """
    The enum 'QOpenGLBuffer::Access' of Qt, with the 3 names Qt gives in it.
    """

    ReadOnly = Kee[int](35000)
    WriteOnly = Kee[int](35001)
    ReadWrite = Kee[int](35002)

  class RangeAccessFlag(CuteFlags):
    """
    The flags enum 'QOpenGLBuffer::RangeAccessFlag' of Qt, with the 6 names
    Qt gives in it. Qt names the type of its combinations
    'QOpenGLBuffer::RangeAccessFlags'.
    """

    RangeRead = 0x1
    RangeWrite = 0x2
    RangeInvalidate = 0x4
    RangeInvalidateBuffer = 0x8
    RangeFlushExplicit = 0x10
    RangeUnsynchronized = 0x20

  RangeAccessFlags = RangeAccessFlag

  class Type(CuteNum):
    """
    The enum 'QOpenGLBuffer::Type' of Qt, with the 4 names Qt gives in it.
    """

    VertexBuffer = Kee[int](34962)
    IndexBuffer = Kee[int](34963)
    PixelPackBuffer = Kee[int](35051)
    PixelUnpackBuffer = Kee[int](35052)

  class UsagePattern(CuteNum):
    """
    The enum 'QOpenGLBuffer::UsagePattern' of Qt, with the 9 names Qt gives
    in it.
    """

    StreamDraw = Kee[int](35040)
    StreamRead = Kee[int](35041)
    StreamCopy = Kee[int](35042)
    StaticDraw = Kee[int](35044)
    StaticRead = Kee[int](35045)
    StaticCopy = Kee[int](35046)
    DynamicDraw = Kee[int](35048)
    DynamicRead = Kee[int](35049)
    DynamicCopy = Kee[int](35050)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLBuffer'

  #  What stands for its C++ object looks whether OpenGL can be called
  #  before a function of Qt that does not; see 'GlUgly'.
  __ugly_class__ = GlUgly

  #  Qt's '~QOpenGLBuffer()'. Naming it makes this a value class: Python owns
  #  every C++ QOpenGLBuffer behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QOpenGLBufferD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def type(self) -> Type:
    """
    Calls Qt's 'QOpenGLBuffer::Type QOpenGLBuffer::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglbuffer.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  QOpenGLBuffer::Type QOpenGLBuffer::type() const
    return QOpenGLBuffer.Type(self.uglySide.call(
        'ritual_ZNK13QOpenGLBuffer4typeEv',
    ))

  def usagePattern(self) -> UsagePattern:
    """
    Calls Qt's 'QOpenGLBuffer::UsagePattern QOpenGLBuffer::usagePattern()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglbuffer.html#usagePattern

    Returns
    -------

    UsagePattern
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'UsagePattern(number)'
      gives.
    """
    #  QOpenGLBuffer::UsagePattern QOpenGLBuffer::usagePattern() const
    return QOpenGLBuffer.UsagePattern(self.uglySide.call(
        'ritual_ZNK13QOpenGLBuffer12usagePatternEv',
    ))

  def isCreated(self) -> bool:
    """
    Calls Qt's 'bool QOpenGLBuffer::isCreated() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglbuffer.html#isCreated
    """
    #  bool QOpenGLBuffer::isCreated() const
    return self.uglySide.call('ritual_ZNK13QOpenGLBuffer9isCreatedEv')

  def bufferId(self) -> int:
    """
    Calls Qt's 'GLuint QOpenGLBuffer::bufferId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglbuffer.html#bufferId
    """
    #  GLuint QOpenGLBuffer::bufferId() const
    return self.uglySide.call('ritual_ZNK13QOpenGLBuffer8bufferIdEv')

  def size(self) -> int:
    """
    Calls Qt's 'int QOpenGLBuffer::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglbuffer.html#size
    """
    #  int QOpenGLBuffer::size() const
    return self.uglySide.call('ritual_ZNK13QOpenGLBuffer4sizeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(UsagePattern)
  def setUsagePattern(self, value: UsagePattern) -> None:
    """
    Calls Qt's 'void
    QOpenGLBuffer::setUsagePattern(QOpenGLBuffer::UsagePattern value)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglbuffer.html#setUsagePattern

    Parameters
    ----------

    value : UsagePattern
      Passed on as its number.
    """
    #  void QOpenGLBuffer::setUsagePattern(QOpenGLBuffer::UsagePattern value)
    self.uglySide.call(
        'ritual_ZN13QOpenGLBuffer15setUsagePatternENS_12UsagePatternE',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpenGLBuffer:
    """
    Gives a new QOpenGLBuffer made by Qt's copy constructor: a C++
    QOpenGLBuffer of its own, which Python owns, holding what this one holds.
    """
    return QOpenGLBuffer(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLBuffer:
    """As '__copy__': C++ copies a QOpenGLBuffer whole."""
    return QOpenGLBuffer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLBuffer::QOpenGLBuffer()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qopenglbuffer.html#QOpenGLBuffer
    """
    #  QOpenGLBuffer::QOpenGLBuffer()
    self._noteCreation(QOpenGLBuffer, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN13QOpenGLBufferC1Ev',
    ))

  @overload(Type)
  def __init__(self, type: Type) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLBuffer::QOpenGLBuffer(QOpenGLBuffer::Type type)', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qopenglbuffer.html#QOpenGLBuffer

    Parameters
    ----------

    type : Type
      Passed on as its number.
    """
    #  QOpenGLBuffer::QOpenGLBuffer(QOpenGLBuffer::Type type)
    self._noteCreation(QOpenGLBuffer, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN13QOpenGLBufferC1ENS_4TypeE', type.value,
    ))

  @overload(THIS)
  def __init__(self, other: QOpenGLBuffer) -> None:
    """
    Calls Qt's 'QOpenGLBuffer::QOpenGLBuffer(const QOpenGLBuffer &other)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qopenglbuffer.html#QOpenGLBuffer

    Parameters
    ----------

    other : QOpenGLBuffer
      Passed on as a value: Qt reads the C++ QOpenGLBuffer, which stays
      Python's own.
    """
    #  QOpenGLBuffer::QOpenGLBuffer(const QOpenGLBuffer &other)
    self._noteCreation(QOpenGLBuffer, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN13QOpenGLBufferC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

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

  @overload(THIS)
  def swap(self, other: QOpenGLBuffer) -> None:
    """
    Calls Qt's 'void QOpenGLBuffer::swap(QOpenGLBuffer &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglbuffer.html#swap

    Parameters
    ----------

    other : QOpenGLBuffer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QOpenGLBuffer::swap(QOpenGLBuffer &other)
    self.uglySide.call(
        'ritual_ZN13QOpenGLBuffer4swapERS_', self._valueOf(other),
    )

  def create(self) -> bool:
    """
    Calls Qt's 'bool QOpenGLBuffer::create()'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglbuffer.html#create
    """
    #  bool QOpenGLBuffer::create()
    return self.uglySide.call('ritual_ZN13QOpenGLBuffer6createEv')

  def destroy(self) -> None:
    """
    Calls Qt's 'void QOpenGLBuffer::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglbuffer.html#destroy
    """
    #  void QOpenGLBuffer::destroy()
    self.uglySide.call('ritual_ZN13QOpenGLBuffer7destroyEv')

  def bind(self) -> bool:
    """
    Calls Qt's 'bool QOpenGLBuffer::bind()'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglbuffer.html#bind
    """
    #  bool QOpenGLBuffer::bind()
    return self.uglySide.call('ritual_ZN13QOpenGLBuffer4bindEv')

  @overload()
  def release(self) -> None:
    """
    Calls Qt's 'void QOpenGLBuffer::release()'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglbuffer.html#release
    """
    #  void QOpenGLBuffer::release()
    self.uglySide.call('ritual_ZN13QOpenGLBuffer7releaseEv')

  @staticmethod
  @overload(Type)
  def release(type: Type) -> None:
    """
    Calls Qt's 'void QOpenGLBuffer::release(QOpenGLBuffer::Type type)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglbuffer.html#release

    Parameters
    ----------

    type : Type
      Passed on as its number.
    """
    #  void QOpenGLBuffer::release(QOpenGLBuffer::Type type)
    Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN13QOpenGLBuffer7releaseENS_4TypeE', type.value,
    )

  @overload(Type)
  def release(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QOpenGLBuffer.release(...)', which
    calls Qt's 'static void QOpenGLBuffer::release(QOpenGLBuffer::Type
    type)'.
    """
    return QOpenGLBuffer.release(*args, **kwargs)

  @overload(int, object, int)
  def read(self, offset: int, data: object, count: int) -> bool:
    """
    Calls Qt's 'bool QOpenGLBuffer::read(int offset, void *data, int count)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglbuffer.html#read

    Parameters
    ----------

    offset : int
      Passed on as it is.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least 'count'
      bytes: Qt writes so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. An int is taken as an address
      and passed on as it is, as in C++. None is refused where Qt writes
      anything.

    count : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds less than GL writes there, or None is given where it
      writes anything.
    """
    #  bool QOpenGLBuffer::read(int offset, void *data, int count)
    data = self._memoryOf(data, None, True)
    self._memoryHolds(data, count, 1, 'QOpenGLBuffer::read')
    return self.uglySide.call(
        'ritual_ZN13QOpenGLBuffer4readEiPvi', offset, data[0], count,
    )

  @overload(int, object, int)
  def write(self, offset: int, data: object, count: int) -> None:
    """
    Calls Qt's 'void QOpenGLBuffer::write(int offset, const void *data, int
    count)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglbuffer.html#write

    Parameters
    ----------

    offset : int
      Passed on as it is.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'count' bytes:
      Qt reads so many there without a look, and a smaller one is refused. Qt
      is handed where it begins. An int is taken as an address and passed on
      as it is, as in C++. None is refused where Qt reads anything.

    count : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLBuffer::write(int offset, const void *data, int count)
    data = self._memoryOf(data, None, False)
    self._memoryHolds(data, count, 1, 'QOpenGLBuffer::write')
    self.uglySide.call(
        'ritual_ZN13QOpenGLBuffer5writeEiPKvi', offset, data[0], count,
    )

  @overload(int)
  def allocate(self, count: int) -> None:
    """
    Calls Qt's 'void QOpenGLBuffer::allocate(int count)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglbuffer.html#allocate

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void QOpenGLBuffer::allocate(int count)
    self.uglySide.call('ritual_ZN13QOpenGLBuffer8allocateEi', count)

  @overload(object, int)
  def allocate(self, data: object, count: int) -> None:
    """
    Calls Qt's 'void QOpenGLBuffer::allocate(const void *data, int count)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglbuffer.html#allocate

    Parameters
    ----------

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'count' bytes:
      Qt reads so many there without a look, and a smaller one is refused. Qt
      is handed where it begins. An int is taken as an address and passed on
      as it is, as in C++. None is taken: Qt makes room alone then.

    count : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds less than GL reads there, or None is given where it
      reads anything.
    """
    #  void QOpenGLBuffer::allocate(const void *data, int count)
    data = self._memoryOf(data, None, False)
    self._memoryHolds(data, count, 1, 'QOpenGLBuffer::allocate', True)
    self.uglySide.call(
        'ritual_ZN13QOpenGLBuffer8allocateEPKvi', data[0], count,
    )

  @overload(Access)
  def map(self, access: Access) -> Optional[int]:
    """
    Calls Qt's 'void *QOpenGLBuffer::map(QOpenGLBuffer::Access access)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglbuffer.html#map

    Parameters
    ----------

    access : Access
      Passed on as its number.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QOpenGLBuffer::map(QOpenGLBuffer::Access access)
    return self.uglySide.call(
        'ritual_ZN13QOpenGLBuffer3mapENS_6AccessE', access.value,
    )

  @overload(int, int, RangeAccessFlags)
  def mapRange(
      self,
      offset: int,
      count: int,
      access: RangeAccessFlags,
  ) -> Optional[int]:
    """
    Calls Qt's 'void *QOpenGLBuffer::mapRange(int offset, int count,
    QOpenGLBuffer::RangeAccessFlags access)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglbuffer.html#mapRange

    Parameters
    ----------

    offset : int
      Passed on as it is.

    count : int
      Passed on as it is.

    access : RangeAccessFlags
      Passed on as its number.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QOpenGLBuffer::mapRange(int offset, int count,
    #      QOpenGLBuffer::RangeAccessFlags access)
    return self.uglySide.call(
        'ritual_ZN13QOpenGLBuffer8mapRangeEii6QFlagsINS_15RangeAccessFlagEE',
        offset, count, access.value,
    )

  def unmap(self) -> bool:
    """
    Calls Qt's 'bool QOpenGLBuffer::unmap()'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglbuffer.html#unmap
    """
    #  bool QOpenGLBuffer::unmap()
    return self.uglySide.call('ritual_ZN13QOpenGLBuffer5unmapEv')
