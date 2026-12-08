"""
QIODevicePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qiodevice_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QIODevicePrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QtPrivate_6_12_0, QIODeviceBase, QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from . import QByteArray, QIODevice

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QIODevicePrivate(QObjectPrivate):
  """
  The cute side of Qt's QIODevicePrivate: a plain Python object standing in
  front of one C++ QIODevicePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QIODevicePrivate is built
  on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QIODevicePrivate that has a ritual and that Python
  can call so far, 17 names in all: 'q_func', 'putCharHelper',
  'isSequential', 'isBufferEmpty', 'allWriteBuffersEmpty', 'seekBuffer',
  'setCurrentReadChannel', 'setCurrentWriteChannel', 'setReadChannelCount',
  'setWriteChannelCount', 'read', 'readLine', 'peek', 'skipByReading',
  'skipLine', 'write', 'isWriteChunkCached'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QIODevicePrivate that Python
  can read are attributes, 17 in all: 'pos', 'devicePos', 'transactionPos',
  'buffer', 'writeBuffer', 'currentWriteChunk', 'readChannelCount',
  'writeChannelCount', 'currentReadChannel', 'currentWriteChannel',
  'readBufferChunkSize', 'writeBufferChunkSize', 'errorString', 'openMode',
  'transactionStarted', 'baseReadLineDataCalled', 'accessMode'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QIODevice *QIODevicePrivate::q_func() const': takes in Python
    what 'QIODevice *QIODevicePrivate::q_func()' takes.
  - Qt's 'QIODevicePrivate::~QIODevicePrivate()': the destructor: Python
    never removes a C++ QIODevicePrivate.

  What has no ritual
  ------------------

  4 of the 25 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QIODevicePrivate is created at the first use, not by
    'QIODevicePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QIODevicePrivate.
  - A class of a program built on QIODevicePrivate writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  #  The enums Qt writes inside QIODevicePrivate, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class AccessMode(CuteNum):
    """
    The enum 'QIODevicePrivate::AccessMode' of Qt, with the 3 names Qt gives
    in it.
    """

    Unset = Kee[int](0)
    Sequential = Kee[int](1)
    RandomAccess = Kee[int](2)

  class ReadLineOption(CuteFlags, scoped=True):
    """
    The flags enum 'QIODevicePrivate::ReadLineOption' of Qt, with the 2 names
    Qt gives in it. Qt names the type of its combinations
    'QIODevicePrivate::ReadLineOptions'. C++ keeps these names inside the
    enum, so the class that holds the enum does not have them.
    """

    NotNullTerminated = 0x0
    NullTerminated = 0x1

  ReadLineOptions = ReadLineOption

  #  The classes Qt writes inside QIODevicePrivate, each a class in here as
  #  in C++.

  class QRingBufferRef(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QIODevicePrivate::QRingBufferRef: a plain Python
    object standing in front of one C++ QIODevicePrivate::QRingBufferRef.

    C++ hands a QIODevicePrivate::QRingBufferRef around as a copy, so every
    C++ QIODevicePrivate::QRingBufferRef behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QIODevicePrivate::QRingBufferRef that has a ritual
    and that Python can call so far, 22 names in all: 'setChunkSize',
    'chunkSize', 'nextDataBlockSize', 'readPointer', 'readPointerAtPosition',
    'free', 'reserve', 'reserveFront', 'truncate', 'chop', 'isEmpty',
    'getChar', 'putChar', 'ungetChar', 'size', 'clear', 'indexOf', 'read',
    'peek', 'append', 'skip', 'canReadLine'. It can be made from Python, in 2
    ways; see '__init__'. The data members of Qt's
    QIODevicePrivate::QRingBufferRef that Python can read are attributes, 1
    in all: 'm_buf'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'qint64 QIODevicePrivate::QRingBufferRef::readLine(char *data,
      qint64 maxLength, ReadLineOptions option)': names the enum
      'QIODevicePrivate::ReadLineOption', whose class cannot be named here.
    - Qt's 'QIODevicePrivate::QRingBufferRef::~QRingBufferRef()': the
      destructor: Python removes its C++ QIODevicePrivate::QRingBufferRef by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QIODevicePrivate::QRingBufferRef is created at the first use,
      not by 'QIODevicePrivate::QRingBufferRef(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QIODevicePrivate::QRingBufferRef back gives a copy
      the ritual made for Python, in a new cute
      QIODevicePrivate::QRingBufferRef.
    - Each name of Qt's QIODevicePrivate::QRingBufferRef that has no cute
      function yet, 'readLine', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QByteArray = WAIT['QByteArray']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QIODevicePrivate::QRingBufferRef'

    #  Qt's '~QIODevicePrivate::QRingBufferRef()'. Naming it makes this a
    #  value class: Python owns every C++ QIODevicePrivate::QRingBufferRef
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QIODevicePrivate14QRingBufferRefD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QIODevicePrivate::QRingBufferRef, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    m_buf = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_buf.GET
    def _getM_buf(self) -> Optional[QRingBuffer]:
      """
      Reads Qt's data member 'QRingBuffer *
      QIODevicePrivate::QRingBufferRef::m_buf'.
      """
      #  reads the data member QRingBuffer *
      #      QIODevicePrivate::QRingBufferRef::m_buf
      address = self.uglySide.call(
          'ritual_get_16QIODevicePrivate14QRingBufferRef5m_buf',
      )
      from . import QRingBuffer
      return QRingBuffer._cuteAt(address)

    def chunkSize(self) -> int:
      """
      Calls Qt's 'int QIODevicePrivate::QRingBufferRef::chunkSize() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html#chunkSize
      """
      #  int QIODevicePrivate::QRingBufferRef::chunkSize() const
      return self.uglySide.call(
          'ritual_ZNK16QIODevicePrivate14QRingBufferRef9chunkSizeEv',
      )

    def nextDataBlockSize(self) -> int:
      """
      Calls Qt's 'qint64
      QIODevicePrivate::QRingBufferRef::nextDataBlockSize() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html
      """
      #  qint64 QIODevicePrivate::QRingBufferRef::nextDataBlockSize() const
      return self.uglySide.call(
          'ritual_ZNK16QIODevicePrivate14QRingBufferRef17nextDataBlockSizeE'
          'v',
      )

    def readPointer(self) -> Optional[str]:
      """
      Calls Qt's 'const char *QIODevicePrivate::QRingBufferRef::readPointer()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html#readPointer

      Returns
      -------

      Optional[str]
        The text Qt gave back. None when Qt gave back no text.
      """
      #  const char *QIODevicePrivate::QRingBufferRef::readPointer() const
      chars = self.uglySide.call(
          'ritual_ZNK16QIODevicePrivate14QRingBufferRef11readPointerEv',
      )
      return None if not chars else ctypes.string_at(chars).decode()

    @overload(int, int)
    def readPointerAtPosition(
        self,
        pos: int,
        length: int,
    ) -> Tuple[Optional[str], int]:
      """
      Calls Qt's 'const char
      *QIODevicePrivate::QRingBufferRef::readPointerAtPosition(qint64 pos,
      qint64 &length) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html

      Parameters
      ----------

      pos : int
        Passed on as it is.

      length : int
        Qt reads it and may change it: the number as Qt left it is given back
        after the result.

      Returns
      -------

      Tuple[Optional[str], int]
        The text Qt gave back. None when Qt gave back no text. Then what Qt
        left in 'length'.
      """
      #  const char
      #      *QIODevicePrivate::QRingBufferRef::readPointerAtPosition(qint64
      #      pos, qint64 &length) const
      length = ctypes.c_longlong(length)
      chars = self.uglySide.call(
          'ritual_ZNK16QIODevicePrivate14QRingBufferRef21readPointerAtPosit'
          'ionExRx',
          pos, ctypes.addressof(length),
      )
      given = None if not chars else ctypes.string_at(chars).decode()
      return given, length.value

    def isEmpty(self) -> bool:
      """
      Calls Qt's 'bool QIODevicePrivate::QRingBufferRef::isEmpty() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html#isEmpty
      """
      #  bool QIODevicePrivate::QRingBufferRef::isEmpty() const
      return self.uglySide.call(
          'ritual_ZNK16QIODevicePrivate14QRingBufferRef7isEmptyEv',
      )

    def size(self) -> int:
      """
      Calls Qt's 'qint64 QIODevicePrivate::QRingBufferRef::size() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html#size
      """
      #  qint64 QIODevicePrivate::QRingBufferRef::size() const
      return self.uglySide.call(
          'ritual_ZNK16QIODevicePrivate14QRingBufferRef4sizeEv',
      )

    @overload(str)
    def indexOf(self, c: str) -> int:
      """
      Calls Qt's 'qint64 QIODevicePrivate::QRingBufferRef::indexOf(char c)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html#indexOf

      Parameters
      ----------

      c : str
        A single letter, a 'str' of one letter, passed on as the one byte C
        has for it.
      """
      #  qint64 QIODevicePrivate::QRingBufferRef::indexOf(char c) const
      return self.uglySide.call(
          'ritual_ZNK16QIODevicePrivate14QRingBufferRef7indexOfEc',
          c.encode('latin-1'),
      )

    @overload(str, int)
    @overload(str, int, int)
    def indexOf(self, c: str, maxLength: int, pos: int = 0) -> int:
      """
      Calls Qt's 'qint64 QIODevicePrivate::QRingBufferRef::indexOf(char c,
      qint64 maxLength, qint64 pos) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html#indexOf

      Parameters
      ----------

      c : str
        A single letter, a 'str' of one letter, passed on as the one byte C
        has for it.

      maxLength : int
        Passed on as it is.

      pos : int
        Passed on as it is. May be left out, as in Qt: it is then 0.
      """
      #  qint64 QIODevicePrivate::QRingBufferRef::indexOf(char c, qint64
      #      maxLength, qint64 pos) const
      return self.uglySide.call(
          'ritual_ZNK16QIODevicePrivate14QRingBufferRef7indexOfEcxx',
          c.encode('latin-1'), maxLength, pos,
      )

    @overload(object, int)
    @overload(object, int, int)
    def peek(self, data: object, maxLength: int, pos: int = 0) -> int:
      """
      Calls Qt's 'qint64 QIODevicePrivate::QRingBufferRef::peek(char *data,
      qint64 maxLength, qint64 pos) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html#peek

      Parameters
      ----------

      data : object
        Memory Qt writes: a writable object with the buffer protocol, as a
        bytearray, a writable memoryview or an array.array, as large as Qt
        needs: Python cannot know how much Qt writes there. Qt is handed
        where it begins. An int is taken as an address and passed on as it
        is, and None as no address.

      maxLength : int
        Passed on as it is.

      pos : int
        Passed on as it is. May be left out, as in Qt: it is then 0.
      """
      #  qint64 QIODevicePrivate::QRingBufferRef::peek(char *data, qint64
      #      maxLength, qint64 pos) const
      data = self._memoryOf(data, ctypes.c_char, True)
      return self.uglySide.call(
          'ritual_ZNK16QIODevicePrivate14QRingBufferRef4peekEPcxx',
          data[0], maxLength, pos,
      )

    def canReadLine(self) -> bool:
      """
      Calls Qt's 'bool QIODevicePrivate::QRingBufferRef::canReadLine()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html#canReadLine
      """
      #  bool QIODevicePrivate::QRingBufferRef::canReadLine() const
      return self.uglySide.call(
          'ritual_ZNK16QIODevicePrivate14QRingBufferRef11canReadLineEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_buf.SET
    def _setM_buf(self, value: QRingBuffer) -> None:
      """
      Writes Qt's data member 'QRingBuffer *
      QIODevicePrivate::QRingBufferRef::m_buf'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QRingBuffer
      if not isinstance(value, (QRingBuffer, NoneType)):
        raise TypeException('m_buf', value, QRingBuffer, NoneType)
      #  writes the data member QRingBuffer *
      #      QIODevicePrivate::QRingBufferRef::m_buf
      self.uglySide.call(
          'ritual_set_16QIODevicePrivate14QRingBufferRef5m_buf',
          self._addressOf(value),
      )

    @overload(int)
    def setChunkSize(self, size: int) -> None:
      """
      Calls Qt's 'void QIODevicePrivate::QRingBufferRef::setChunkSize(int
      size)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html

      Parameters
      ----------

      size : int
        Passed on as it is.
      """
      #  void QIODevicePrivate::QRingBufferRef::setChunkSize(int size)
      self.uglySide.call(
          'ritual_ZN16QIODevicePrivate14QRingBufferRef12setChunkSizeEi',
          size,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> QRingBufferRef:
      """
      Gives a new QIODevicePrivate::QRingBufferRef made by Qt's copy
      constructor: a C++ QIODevicePrivate::QRingBufferRef of its own, which
      Python owns, holding what this one holds.
      """
      return QIODevicePrivate.QRingBufferRef(self)

    def __deepcopy__(self, memo: dict) -> QRingBufferRef:
      """As '__copy__': C++ copies a QIODevicePrivate::QRingBufferRef whole."""
      return QIODevicePrivate.QRingBufferRef(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QIODevicePrivate::QRingBufferRef::QRingBufferRef()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html
      """
      #  QIODevicePrivate::QRingBufferRef::QRingBufferRef()
      self._noteCreation(
          QIODevicePrivate.QRingBufferRef, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN16QIODevicePrivate14QRingBufferRefC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QIODevicePrivate.QRingBufferRef) -> None:
      """
      Notes what was given, for Qt's
      'QIODevicePrivate::QRingBufferRef::QRingBufferRef(const
      QIODevicePrivate::QRingBufferRef &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html

      Parameters
      ----------

      other : QIODevicePrivate.QRingBufferRef
        Passed on as a value: Qt reads the C++
        QIODevicePrivate::QRingBufferRef, which stays Python's own.
      """
      #  QIODevicePrivate::QRingBufferRef::QRingBufferRef(const
      #      QIODevicePrivate::QRingBufferRef &other)
      self._noteCreation(
          QIODevicePrivate.QRingBufferRef, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN16QIODevicePrivate14QRingBufferRefC1ERKS0_',
              self._valueOf(other),
          ))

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

    @overload(int)
    def free(self, bytes: int) -> None:
      """
      Calls Qt's 'void QIODevicePrivate::QRingBufferRef::free(qint64 bytes)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html#free

      Parameters
      ----------

      bytes : int
        Passed on as it is.
      """
      #  void QIODevicePrivate::QRingBufferRef::free(qint64 bytes)
      self.uglySide.call(
          'ritual_ZN16QIODevicePrivate14QRingBufferRef4freeEx', bytes,
      )

    @overload(int)
    def reserve(self, bytes: int) -> Optional[int]:
      """
      Calls Qt's 'char *QIODevicePrivate::QRingBufferRef::reserve(qint64
      bytes)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html#reserve

      Parameters
      ----------

      bytes : int
        Passed on as it is.

      Returns
      -------

      Optional[int]
        The address Qt gave back, a 'char *', as a number; None when Qt gave
        back no address.
      """
      #  char *QIODevicePrivate::QRingBufferRef::reserve(qint64 bytes)
      return self.uglySide.call(
          'ritual_ZN16QIODevicePrivate14QRingBufferRef7reserveEx', bytes,
      )

    @overload(int)
    def reserveFront(self, bytes: int) -> Optional[int]:
      """
      Calls Qt's 'char *QIODevicePrivate::QRingBufferRef::reserveFront(qint64
      bytes)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html

      Parameters
      ----------

      bytes : int
        Passed on as it is.

      Returns
      -------

      Optional[int]
        The address Qt gave back, a 'char *', as a number; None when Qt gave
        back no address.
      """
      #  char *QIODevicePrivate::QRingBufferRef::reserveFront(qint64 bytes)
      return self.uglySide.call(
          'ritual_ZN16QIODevicePrivate14QRingBufferRef12reserveFrontEx',
          bytes,
      )

    @overload(int)
    def truncate(self, pos: int) -> None:
      """
      Calls Qt's 'void QIODevicePrivate::QRingBufferRef::truncate(qint64
      pos)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html#truncate

      Parameters
      ----------

      pos : int
        Passed on as it is.
      """
      #  void QIODevicePrivate::QRingBufferRef::truncate(qint64 pos)
      self.uglySide.call(
          'ritual_ZN16QIODevicePrivate14QRingBufferRef8truncateEx', pos,
      )

    @overload(int)
    def chop(self, bytes: int) -> None:
      """
      Calls Qt's 'void QIODevicePrivate::QRingBufferRef::chop(qint64 bytes)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html#chop

      Parameters
      ----------

      bytes : int
        Passed on as it is.
      """
      #  void QIODevicePrivate::QRingBufferRef::chop(qint64 bytes)
      self.uglySide.call(
          'ritual_ZN16QIODevicePrivate14QRingBufferRef4chopEx', bytes,
      )

    def getChar(self) -> int:
      """
      Calls Qt's 'int QIODevicePrivate::QRingBufferRef::getChar()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html#getChar
      """
      #  int QIODevicePrivate::QRingBufferRef::getChar()
      return self.uglySide.call(
          'ritual_ZN16QIODevicePrivate14QRingBufferRef7getCharEv',
      )

    @overload(str)
    def putChar(self, c: str) -> None:
      """
      Calls Qt's 'void QIODevicePrivate::QRingBufferRef::putChar(char c)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html#putChar

      Parameters
      ----------

      c : str
        A single letter, a 'str' of one letter, passed on as the one byte C
        has for it.
      """
      #  void QIODevicePrivate::QRingBufferRef::putChar(char c)
      self.uglySide.call(
          'ritual_ZN16QIODevicePrivate14QRingBufferRef7putCharEc',
          c.encode('latin-1'),
      )

    @overload(str)
    def ungetChar(self, c: str) -> None:
      """
      Calls Qt's 'void QIODevicePrivate::QRingBufferRef::ungetChar(char c)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html#ungetChar

      Parameters
      ----------

      c : str
        A single letter, a 'str' of one letter, passed on as the one byte C
        has for it.
      """
      #  void QIODevicePrivate::QRingBufferRef::ungetChar(char c)
      self.uglySide.call(
          'ritual_ZN16QIODevicePrivate14QRingBufferRef9ungetCharEc',
          c.encode('latin-1'),
      )

    def clear(self) -> None:
      """
      Calls Qt's 'void QIODevicePrivate::QRingBufferRef::clear()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html#clear
      """
      #  void QIODevicePrivate::QRingBufferRef::clear()
      self.uglySide.call(
          'ritual_ZN16QIODevicePrivate14QRingBufferRef5clearEv',
      )

    @overload()
    def read(self) -> QByteArray:
      """
      Calls Qt's 'QByteArray QIODevicePrivate::QRingBufferRef::read()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html#read

      Returns
      -------

      QByteArray
        A new cute QByteArray around the copy Qt gave back. Python owns it.
      """
      #  QByteArray QIODevicePrivate::QRingBufferRef::read()
      address = self.uglySide.call(
          'ritual_ZN16QIODevicePrivate14QRingBufferRef4readEv',
      )
      from . import QByteArray
      return QByteArray._cuteOwning(address)

    @overload(object, int)
    def read(self, data: object, maxLength: int) -> int:
      """
      Calls Qt's 'qint64 QIODevicePrivate::QRingBufferRef::read(char *data,
      qint64 maxLength)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html#read

      Parameters
      ----------

      data : object
        Memory Qt writes: a writable object with the buffer protocol, as a
        bytearray, a writable memoryview or an array.array, as large as Qt
        needs: Python cannot know how much Qt writes there. Qt is handed
        where it begins. An int is taken as an address and passed on as it
        is, and None as no address.

      maxLength : int
        Passed on as it is.
      """
      #  qint64 QIODevicePrivate::QRingBufferRef::read(char *data, qint64
      #      maxLength)
      data = self._memoryOf(data, ctypes.c_char, True)
      return self.uglySide.call(
          'ritual_ZN16QIODevicePrivate14QRingBufferRef4readEPcx',
          data[0], maxLength,
      )

    @overload(bytes)
    def append(self, data: bytes) -> None:
      """
      Calls Qt's 'void QIODevicePrivate::QRingBufferRef::append(const char
      *data, qint64 size)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html#append

      Parameters
      ----------

      data : bytes
        Passed on as Qt takes them: where the bytes begin, and how many there
        are.
      """
      #  void QIODevicePrivate::QRingBufferRef::append(const char *data,
      #      qint64 size)
      self.uglySide.call(
          'ritual_ZN16QIODevicePrivate14QRingBufferRef6appendEPKcx',
          data, len(data),
      )

    @overload(QByteArray)
    def append(self, qba: QByteArray) -> None:
      """
      Calls Qt's 'void QIODevicePrivate::QRingBufferRef::append(const
      QByteArray &qba)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html#append

      Parameters
      ----------

      qba : QByteArray
        Passed on as a value: Qt reads the C++ QByteArray, which stays
        Python's own.
      """
      #  void QIODevicePrivate::QRingBufferRef::append(const QByteArray &qba)
      self.uglySide.call(
          'ritual_ZN16QIODevicePrivate14QRingBufferRef6appendERK10QByteArra'
          'y',
          self._valueOf(qba),
      )

    @overload(int)
    def skip(self, length: int) -> int:
      """
      Calls Qt's 'qint64 QIODevicePrivate::QRingBufferRef::skip(qint64
      length)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiodeviceprivate-qringbufferref.html#skip

      Parameters
      ----------

      length : int
        Passed on as it is.
      """
      #  qint64 QIODevicePrivate::QRingBufferRef::skip(qint64 length)
      return self.uglySide.call(
          'ritual_ZN16QIODevicePrivate14QRingBufferRef4skipEx', length,
      )

    @staticmethod
    def readLine(*__, **_) -> Never:
      """
      Qt's 'qint64 QIODevicePrivate::QRingBufferRef::readLine(char *data,
      qint64 maxLength, ReadLineOptions option)': names the enum
      'QIODevicePrivate::ReadLineOption', whose class cannot be named here.
      """
      raise NotImplementedError(
          "'QIODevicePrivate.QRingBufferRef.readLine' has no cute function "
          "yet. Qt's 'qint64 "
          "QIODevicePrivate::QRingBufferRef::readLine(char *data, qint64 "
          "maxLength, ReadLineOptions option)': names the enum "
          "'QIODevicePrivate::ReadLineOption', whose class cannot be named "
          "here.")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QIODevicePrivate'

  #  What C++ makes a QIODevicePrivate of, unasked, where a QIODevicePrivate
  #  is taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QIODevicePrivate is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QtPrivate_6_12_0',)

  #  A C++ QIODevicePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QIODevicePrivate'

  #  The functions Qt calls itself that QIODevicePrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'putCharHelper': (
          ('_ZN16QIODevicePrivate13putCharHelperEc',
           ('bool', 'number', ''),
           (
               ('char', 'number', ''),
           )),
      ),
      'peek': (
          ('_ZN16QIODevicePrivate4peekEPcx',
           ('long long', 'number', ''),
           (
               ('address', 'buffer', '1'),
               ('long long', 'number', ''),
           )),
          ('_ZN16QIODevicePrivate4peekEx',
           ('address', 'value', 'QtCore:QByteArray'),
           (
               ('long long', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QIODevicePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  pos = Field()
  devicePos = Field()
  transactionPos = Field()
  buffer = Field()
  writeBuffer = Field()
  currentWriteChunk = Field()
  readChannelCount = Field()
  writeChannelCount = Field()
  currentReadChannel = Field()
  currentWriteChannel = Field()
  readBufferChunkSize = Field()
  writeBufferChunkSize = Field()
  errorString = Field()
  openMode = Field()
  transactionStarted = Field()
  baseReadLineDataCalled = Field()
  accessMode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pos.GET
  def _getPos(self) -> int:
    """
    Reads Qt's data member 'qint64 QIODevicePrivate::pos'.
    """
    #  reads the data member qint64 QIODevicePrivate::pos
    return self.uglySide.call('ritual_get_16QIODevicePrivate3pos')

  @devicePos.GET
  def _getDevicePos(self) -> int:
    """
    Reads Qt's data member 'qint64 QIODevicePrivate::devicePos'.
    """
    #  reads the data member qint64 QIODevicePrivate::devicePos
    return self.uglySide.call('ritual_get_16QIODevicePrivate9devicePos')

  @transactionPos.GET
  def _getTransactionPos(self) -> int:
    """
    Reads Qt's data member 'qint64 QIODevicePrivate::transactionPos'.
    """
    #  reads the data member qint64 QIODevicePrivate::transactionPos
    return self.uglySide.call(
        'ritual_get_16QIODevicePrivate14transactionPos',
    )

  @buffer.GET
  def _getBuffer(self) -> QRingBufferRef:
    """
    Reads Qt's data member 'QIODevicePrivate::QRingBufferRef
    QIODevicePrivate::buffer' in place: what it gives stands for the member
    itself, and a change made through it changes this QIODevicePrivate. It
    keeps this object alive while it is held.
    """
    #  reads the data member QRingBufferRef QIODevicePrivate::buffer
    address = self.uglySide.call('ritual_get_16QIODevicePrivate6buffer')
    return QIODevicePrivate.QRingBufferRef._cuteInside(address, self)

  @writeBuffer.GET
  def _getWriteBuffer(self) -> QRingBufferRef:
    """
    Reads Qt's data member 'QIODevicePrivate::QRingBufferRef
    QIODevicePrivate::writeBuffer' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QIODevicePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QRingBufferRef QIODevicePrivate::writeBuffer
    address = self.uglySide.call(
        'ritual_get_16QIODevicePrivate11writeBuffer',
    )
    return QIODevicePrivate.QRingBufferRef._cuteInside(address, self)

  @currentWriteChunk.GET
  def _getCurrentWriteChunk(self) -> Optional[QByteArray]:
    """
    Reads Qt's data member 'const QByteArray *
    QIODevicePrivate::currentWriteChunk'.
    """
    #  reads the data member const QByteArray *
    #      QIODevicePrivate::currentWriteChunk
    address = self.uglySide.call(
        'ritual_get_16QIODevicePrivate17currentWriteChunk',
    )
    from . import QByteArray
    return QByteArray._cuteAt(address)

  @readChannelCount.GET
  def _getReadChannelCount(self) -> int:
    """
    Reads Qt's data member 'int QIODevicePrivate::readChannelCount'.
    """
    #  reads the data member int QIODevicePrivate::readChannelCount
    return self.uglySide.call(
        'ritual_get_16QIODevicePrivate16readChannelCount',
    )

  @writeChannelCount.GET
  def _getWriteChannelCount(self) -> int:
    """
    Reads Qt's data member 'int QIODevicePrivate::writeChannelCount'.
    """
    #  reads the data member int QIODevicePrivate::writeChannelCount
    return self.uglySide.call(
        'ritual_get_16QIODevicePrivate17writeChannelCount',
    )

  @currentReadChannel.GET
  def _getCurrentReadChannel(self) -> int:
    """
    Reads Qt's data member 'int QIODevicePrivate::currentReadChannel'.
    """
    #  reads the data member int QIODevicePrivate::currentReadChannel
    return self.uglySide.call(
        'ritual_get_16QIODevicePrivate18currentReadChannel',
    )

  @currentWriteChannel.GET
  def _getCurrentWriteChannel(self) -> int:
    """
    Reads Qt's data member 'int QIODevicePrivate::currentWriteChannel'.
    """
    #  reads the data member int QIODevicePrivate::currentWriteChannel
    return self.uglySide.call(
        'ritual_get_16QIODevicePrivate19currentWriteChannel',
    )

  @readBufferChunkSize.GET
  def _getReadBufferChunkSize(self) -> int:
    """
    Reads Qt's data member 'int QIODevicePrivate::readBufferChunkSize'.
    """
    #  reads the data member int QIODevicePrivate::readBufferChunkSize
    return self.uglySide.call(
        'ritual_get_16QIODevicePrivate19readBufferChunkSize',
    )

  @writeBufferChunkSize.GET
  def _getWriteBufferChunkSize(self) -> int:
    """
    Reads Qt's data member 'int QIODevicePrivate::writeBufferChunkSize'.
    """
    #  reads the data member int QIODevicePrivate::writeBufferChunkSize
    return self.uglySide.call(
        'ritual_get_16QIODevicePrivate20writeBufferChunkSize',
    )

  @errorString.GET
  def _getErrorString(self) -> str:
    """
    Reads Qt's data member 'QString QIODevicePrivate::errorString'.
    """
    #  reads the data member QString QIODevicePrivate::errorString
    return self.uglySide.call('ritual_get_16QIODevicePrivate11errorString')

  @openMode.GET
  def _getOpenMode(self) -> QIODeviceBase.OpenMode:
    """
    Reads Qt's data member 'QIODevice::OpenMode QIODevicePrivate::openMode'.
    """
    #  reads the data member QIODevice::OpenMode QIODevicePrivate::openMode
    return QIODeviceBase.OpenMode(self.uglySide.call(
        'ritual_get_16QIODevicePrivate8openMode',
    ))

  @transactionStarted.GET
  def _getTransactionStarted(self) -> bool:
    """
    Reads Qt's data member 'bool QIODevicePrivate::transactionStarted'.
    """
    #  reads the data member bool QIODevicePrivate::transactionStarted
    return self.uglySide.call(
        'ritual_get_16QIODevicePrivate18transactionStarted',
    )

  @baseReadLineDataCalled.GET
  def _getBaseReadLineDataCalled(self) -> bool:
    """
    Reads Qt's data member 'bool QIODevicePrivate::baseReadLineDataCalled'.
    """
    #  reads the data member bool QIODevicePrivate::baseReadLineDataCalled
    return self.uglySide.call(
        'ritual_get_16QIODevicePrivate22baseReadLineDataCalled',
    )

  @accessMode.GET
  def _getAccessMode(self) -> AccessMode:
    """
    Reads Qt's data member 'QIODevicePrivate::AccessMode
    QIODevicePrivate::accessMode'.
    """
    #  reads the data member AccessMode QIODevicePrivate::accessMode
    return QIODevicePrivate.AccessMode(self.uglySide.call(
        'ritual_get_16QIODevicePrivate10accessMode',
    ))

  def isSequential(self) -> bool:
    """
    Calls Qt's 'bool QIODevicePrivate::isSequential() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiodeviceprivate.html#isSequential
    """
    #  bool QIODevicePrivate::isSequential() const
    return self.uglySide.call('ritual_ZNK16QIODevicePrivate12isSequentialEv')

  def isBufferEmpty(self) -> bool:
    """
    Calls Qt's 'bool QIODevicePrivate::isBufferEmpty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qiodeviceprivate.html#isBufferEmpty
    """
    #  bool QIODevicePrivate::isBufferEmpty() const
    return self.uglySide.call(
        'ritual_ZNK16QIODevicePrivate13isBufferEmptyEv',
    )

  def allWriteBuffersEmpty(self) -> bool:
    """
    Calls Qt's 'bool QIODevicePrivate::allWriteBuffersEmpty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qiodeviceprivate.html#allWriteBuffersEmpty
    """
    #  bool QIODevicePrivate::allWriteBuffersEmpty() const
    return self.uglySide.call(
        'ritual_ZNK16QIODevicePrivate20allWriteBuffersEmptyEv',
    )

  @overload(bytes)
  def isWriteChunkCached(self, data: bytes) -> bool:
    """
    Calls Qt's 'bool QIODevicePrivate::isWriteChunkCached(const char *data,
    qint64 size) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qiodeviceprivate.html#isWriteChunkCached

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  bool QIODevicePrivate::isWriteChunkCached(const char *data, qint64
    #      size) const
    return self.uglySide.call(
        'ritual_ZNK16QIODevicePrivate18isWriteChunkCachedEPKcx',
        data, len(data),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pos.SET
  def _setPos(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QIODevicePrivate::pos'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pos', value, int)
    #  writes the data member qint64 QIODevicePrivate::pos
    self.uglySide.call('ritual_set_16QIODevicePrivate3pos', value)

  @devicePos.SET
  def _setDevicePos(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QIODevicePrivate::devicePos'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('devicePos', value, int)
    #  writes the data member qint64 QIODevicePrivate::devicePos
    self.uglySide.call('ritual_set_16QIODevicePrivate9devicePos', value)

  @transactionPos.SET
  def _setTransactionPos(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QIODevicePrivate::transactionPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('transactionPos', value, int)
    #  writes the data member qint64 QIODevicePrivate::transactionPos
    self.uglySide.call(
        'ritual_set_16QIODevicePrivate14transactionPos', value,
    )

  @buffer.SET
  def _setBuffer(self, value: QRingBufferRef) -> None:
    """
    Writes Qt's data member 'QIODevicePrivate::QRingBufferRef
    QIODevicePrivate::buffer'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QIODevicePrivate.QRingBufferRef):
      raise TypeException('buffer', value, QIODevicePrivate.QRingBufferRef)
    #  writes the data member QRingBufferRef QIODevicePrivate::buffer
    self.uglySide.call(
        'ritual_set_16QIODevicePrivate6buffer', self._valueOf(value),
    )

  @writeBuffer.SET
  def _setWriteBuffer(self, value: QRingBufferRef) -> None:
    """
    Writes Qt's data member 'QIODevicePrivate::QRingBufferRef
    QIODevicePrivate::writeBuffer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QIODevicePrivate.QRingBufferRef):
      raise TypeException(
          'writeBuffer', value, QIODevicePrivate.QRingBufferRef)
    #  writes the data member QRingBufferRef QIODevicePrivate::writeBuffer
    self.uglySide.call(
        'ritual_set_16QIODevicePrivate11writeBuffer', self._valueOf(value),
    )

  @currentWriteChunk.SET
  def _setCurrentWriteChunk(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'const QByteArray *
    QIODevicePrivate::currentWriteChunk'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QByteArray
    if not isinstance(value, (QByteArray, NoneType)):
      raise TypeException('currentWriteChunk', value, QByteArray, NoneType)
    #  writes the data member const QByteArray *
    #      QIODevicePrivate::currentWriteChunk
    self.uglySide.call(
        'ritual_set_16QIODevicePrivate17currentWriteChunk',
        self._addressOf(value),
    )

  @readChannelCount.SET
  def _setReadChannelCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QIODevicePrivate::readChannelCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('readChannelCount', value, int)
    #  writes the data member int QIODevicePrivate::readChannelCount
    self.uglySide.call(
        'ritual_set_16QIODevicePrivate16readChannelCount', value,
    )

  @writeChannelCount.SET
  def _setWriteChannelCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QIODevicePrivate::writeChannelCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('writeChannelCount', value, int)
    #  writes the data member int QIODevicePrivate::writeChannelCount
    self.uglySide.call(
        'ritual_set_16QIODevicePrivate17writeChannelCount', value,
    )

  @currentReadChannel.SET
  def _setCurrentReadChannel(self, value: int) -> None:
    """
    Writes Qt's data member 'int QIODevicePrivate::currentReadChannel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentReadChannel', value, int)
    #  writes the data member int QIODevicePrivate::currentReadChannel
    self.uglySide.call(
        'ritual_set_16QIODevicePrivate18currentReadChannel', value,
    )

  @currentWriteChannel.SET
  def _setCurrentWriteChannel(self, value: int) -> None:
    """
    Writes Qt's data member 'int QIODevicePrivate::currentWriteChannel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentWriteChannel', value, int)
    #  writes the data member int QIODevicePrivate::currentWriteChannel
    self.uglySide.call(
        'ritual_set_16QIODevicePrivate19currentWriteChannel', value,
    )

  @readBufferChunkSize.SET
  def _setReadBufferChunkSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QIODevicePrivate::readBufferChunkSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('readBufferChunkSize', value, int)
    #  writes the data member int QIODevicePrivate::readBufferChunkSize
    self.uglySide.call(
        'ritual_set_16QIODevicePrivate19readBufferChunkSize', value,
    )

  @writeBufferChunkSize.SET
  def _setWriteBufferChunkSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QIODevicePrivate::writeBufferChunkSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('writeBufferChunkSize', value, int)
    #  writes the data member int QIODevicePrivate::writeBufferChunkSize
    self.uglySide.call(
        'ritual_set_16QIODevicePrivate20writeBufferChunkSize', value,
    )

  @errorString.SET
  def _setErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QIODevicePrivate::errorString'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('errorString', value, str)
    #  writes the data member QString QIODevicePrivate::errorString
    self.uglySide.call('ritual_set_16QIODevicePrivate11errorString', value)

  @openMode.SET
  def _setOpenMode(self, value: QIODeviceBase.OpenMode) -> None:
    """
    Writes Qt's data member 'QIODevice::OpenMode QIODevicePrivate::openMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QIODeviceBase.OpenMode):
      raise TypeException('openMode', value, QIODeviceBase.OpenMode)
    #  writes the data member QIODevice::OpenMode QIODevicePrivate::openMode
    self.uglySide.call('ritual_set_16QIODevicePrivate8openMode', value.value)

  @transactionStarted.SET
  def _setTransactionStarted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QIODevicePrivate::transactionStarted'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('transactionStarted', value, bool)
    #  writes the data member bool QIODevicePrivate::transactionStarted
    self.uglySide.call(
        'ritual_set_16QIODevicePrivate18transactionStarted', value,
    )

  @baseReadLineDataCalled.SET
  def _setBaseReadLineDataCalled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QIODevicePrivate::baseReadLineDataCalled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('baseReadLineDataCalled', value, bool)
    #  writes the data member bool QIODevicePrivate::baseReadLineDataCalled
    self.uglySide.call(
        'ritual_set_16QIODevicePrivate22baseReadLineDataCalled', value,
    )

  @accessMode.SET
  def _setAccessMode(self, value: AccessMode) -> None:
    """
    Writes Qt's data member 'QIODevicePrivate::AccessMode
    QIODevicePrivate::accessMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QIODevicePrivate.AccessMode):
      raise TypeException('accessMode', value, QIODevicePrivate.AccessMode)
    #  writes the data member AccessMode QIODevicePrivate::accessMode
    self.uglySide.call(
        'ritual_set_16QIODevicePrivate10accessMode', value.value,
    )

  @overload(int)
  def setCurrentReadChannel(self, channel: int) -> None:
    """
    Calls Qt's 'void QIODevicePrivate::setCurrentReadChannel(int channel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qiodeviceprivate.html#setCurrentReadChannel

    Parameters
    ----------

    channel : int
      Passed on as it is.
    """
    #  void QIODevicePrivate::setCurrentReadChannel(int channel)
    self.uglySide.call(
        'ritual_ZN16QIODevicePrivate21setCurrentReadChannelEi', channel,
    )

  @overload(int)
  def setCurrentWriteChannel(self, channel: int) -> None:
    """
    Calls Qt's 'void QIODevicePrivate::setCurrentWriteChannel(int channel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qiodeviceprivate.html#setCurrentWriteChannel

    Parameters
    ----------

    channel : int
      Passed on as it is.
    """
    #  void QIODevicePrivate::setCurrentWriteChannel(int channel)
    self.uglySide.call(
        'ritual_ZN16QIODevicePrivate22setCurrentWriteChannelEi', channel,
    )

  @overload(int)
  def setReadChannelCount(self, count: int) -> None:
    """
    Calls Qt's 'void QIODevicePrivate::setReadChannelCount(int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qiodeviceprivate.html#setReadChannelCount

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void QIODevicePrivate::setReadChannelCount(int count)
    self.uglySide.call(
        'ritual_ZN16QIODevicePrivate19setReadChannelCountEi', count,
    )

  @overload(int)
  def setWriteChannelCount(self, count: int) -> None:
    """
    Calls Qt's 'void QIODevicePrivate::setWriteChannelCount(int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qiodeviceprivate.html#setWriteChannelCount

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void QIODevicePrivate::setWriteChannelCount(int count)
    self.uglySide.call(
        'ritual_ZN16QIODevicePrivate20setWriteChannelCountEi', count,
    )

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
  @overload(QtPrivate_6_12_0)
  def __init__(
      self,
      version: QtPrivate_6_12_0 = QtPrivate_6_12_0.QObjectPrivateVersion,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QIODevicePrivate::QIODevicePrivate(decltype(QObjectPrivateVersion)
    version)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qiodeviceprivate.html#QIODevicePrivate

    Parameters
    ----------

    version : QtPrivate_6_12_0
      Passed on as its number. May be left out, as in Qt: it is then
      QtPrivate_6_12_0.QObjectPrivateVersion.
    """
    #  QIODevicePrivate::QIODevicePrivate(decltype(QObjectPrivateVersion)
    #      version)
    self._noteCreation(QIODevicePrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QIODevicePrivateC1E16QtPrivate_6_12_0',
        version.value,
    ))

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

  def q_func(self) -> Optional[QIODevice]:
    """
    Calls Qt's 'QIODevice *QIODevicePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qiodeviceprivate.html#q_func

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIODevice *QIODevicePrivate::q_func()
    address = self.uglySide.call('ritual_ZN16QIODevicePrivate6q_funcEv')
    from . import QIODevice
    return QIODevice._cuteAt(address)

  @overload(str)
  def putCharHelper(self, c: str) -> bool:
    """
    Calls Qt's 'bool QIODevicePrivate::putCharHelper(char c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qiodeviceprivate.html#putCharHelper

    Parameters
    ----------

    c : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.
    """
    #  bool QIODevicePrivate::putCharHelper(char c)
    ritual = 'ritual_ZN16QIODevicePrivate13putCharHelperEc'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QIODevicePrivate13putCharHelperEc'
    return self.uglySide.call(ritual, c.encode('latin-1'))

  @overload(int)
  def seekBuffer(self, newPos: int) -> None:
    """
    Calls Qt's 'void QIODevicePrivate::seekBuffer(qint64 newPos)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodeviceprivate.html#seekBuffer

    Parameters
    ----------

    newPos : int
      Passed on as it is.
    """
    #  void QIODevicePrivate::seekBuffer(qint64 newPos)
    self.uglySide.call('ritual_ZN16QIODevicePrivate10seekBufferEx', newPos)

  @overload(object, int)
  @overload(object, int, bool)
  def read(self, data: object, maxSize: int, peeking: bool = False) -> int:
    """
    Calls Qt's 'qint64 QIODevicePrivate::read(char *data, qint64 maxSize,
    bool peeking)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodeviceprivate.html#read

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    maxSize : int
      Passed on as it is.

    peeking : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  qint64 QIODevicePrivate::read(char *data, qint64 maxSize, bool
    #      peeking)
    data = self._memoryOf(data, ctypes.c_char, True)
    return self.uglySide.call(
        'ritual_ZN16QIODevicePrivate4readEPcxb', data[0], maxSize, peeking,
    )

  @overload(object, int)
  @overload(object, int, ReadLineOption)
  def readLine(
      self,
      data: object,
      maxSize: int,
      option: ReadLineOption = ReadLineOption.NullTerminated,
  ) -> int:
    """
    Calls Qt's 'qint64 QIODevicePrivate::readLine(char *data, qint64 maxSize,
    ReadLineOption option)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodeviceprivate.html#readLine

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    maxSize : int
      Passed on as it is.

    option : ReadLineOption
      Passed on as its number. May be left out, as in Qt: it is then
      ReadLineOption.NullTerminated.
    """
    #  qint64 QIODevicePrivate::readLine(char *data, qint64 maxSize,
    #      ReadLineOption option)
    data = self._memoryOf(data, ctypes.c_char, True)
    return self.uglySide.call(
        'ritual_ZN16QIODevicePrivate8readLineEPcxNS_14ReadLineOptionE',
        data[0], maxSize, option.value,
    )

  @overload(int)
  def peek(self, maxSize: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray QIODevicePrivate::peek(qint64 maxSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodeviceprivate.html#peek

    Parameters
    ----------

    maxSize : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QIODevicePrivate::peek(qint64 maxSize)
    ritual = 'ritual_ZN16QIODevicePrivate4peekEx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QIODevicePrivate4peekEx'
    address = self.uglySide.call(ritual, maxSize)
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(object, int)
  def peek(self, data: object, maxSize: int) -> int:
    """
    Calls Qt's 'qint64 QIODevicePrivate::peek(char *data, qint64 maxSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodeviceprivate.html#peek

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    maxSize : int
      Passed on as it is.
    """
    #  qint64 QIODevicePrivate::peek(char *data, qint64 maxSize)
    data = self._memoryOf(data, ctypes.c_char, True)
    ritual = 'ritual_ZN16QIODevicePrivate4peekEPcx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QIODevicePrivate4peekEPcx'
    return self.uglySide.call(ritual, data[0], maxSize)

  @overload(int)
  def skipByReading(self, maxSize: int) -> int:
    """
    Calls Qt's 'qint64 QIODevicePrivate::skipByReading(qint64 maxSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qiodeviceprivate.html#skipByReading

    Parameters
    ----------

    maxSize : int
      Passed on as it is.
    """
    #  qint64 QIODevicePrivate::skipByReading(qint64 maxSize)
    return self.uglySide.call(
        'ritual_ZN16QIODevicePrivate13skipByReadingEx', maxSize,
    )

  def skipLine(self) -> int:
    """
    Calls Qt's 'qint64 QIODevicePrivate::skipLine()'.

    Qt's own words: https://doc.qt.io/qt-6/qiodeviceprivate.html#skipLine
    """
    #  qint64 QIODevicePrivate::skipLine()
    return self.uglySide.call('ritual_ZN16QIODevicePrivate8skipLineEv')

  @overload(bytes)
  def write(self, data: bytes) -> None:
    """
    Calls Qt's 'void QIODevicePrivate::write(const char *data, qint64 size)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodeviceprivate.html#write

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  void QIODevicePrivate::write(const char *data, qint64 size)
    self.uglySide.call(
        'ritual_ZN16QIODevicePrivate5writeEPKcx', data, len(data),
    )
