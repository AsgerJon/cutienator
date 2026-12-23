"""
QBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qbuffer.h, Qt 6.12.0. Changes made here are lost, save 'setBuffer',
#  written by hand on 2026-12-15, and 'readData', written by hand on
#  2026-12-18, and 'readData', written by hand on 2026-12-22, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QIODevice, QIODeviceBase, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QByteArray, QMetaMethod, QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QMetaMethod = WAIT['QMetaMethod']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBuffer(QIODevice):
  """
  The cute side of Qt's QBuffer: a plain Python object standing in front of
  one C++ QBuffer.

  It is built on the cute 'QIODevice', as Qt's QBuffer is built on Qt's
  QIODevice, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QBuffer that has a ritual and that Python can call
  so far, 17 names in all: 'metaObject', 'tr', 'buffer', 'setBuffer',
  'setData', 'data', 'open', 'close', 'size', 'pos', 'seek', 'atEnd',
  'canReadLine', 'connectNotify', 'disconnectNotify', 'readData',
  'writeData'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QBuffer::qt_metacast(const char *a0)': one of Qt's own inner
    workings.
  - Qt's 'int QBuffer::qt_metacall(QMetaObject::Call a0, int a1, void **a2)':
    one of Qt's own inner workings.
  - Qt's 'QBuffer::~QBuffer()': the destructor: Python never removes a C++
    QBuffer.
  - Qt's 'const QByteArray &QBuffer::buffer() const': takes in Python what
    'QByteArray &QBuffer::buffer()' takes.

  What has no ritual
  ------------------

  6 of the 30 functions Qt declares: 4 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QBuffer is created by 'QBuffer(...)' at once, as Qt watches it
    from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QBuffer.
  - Qt tells when it has removed the C++ QBuffer. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QBuffer::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qbuffer.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QBuffer::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QBuffer2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBuffer'

  #  What C++ makes a QBuffer of, unasked, where a QBuffer is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QBuffer is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QByteArray',)

  #  A C++ QBuffer Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QBuffer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QBuffer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbuffer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QBuffer::metaObject() const
    address = self.uglySide.call('ritual_ZNK7QBuffer10metaObjectEv')
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  def data(self) -> QByteArray:
    """
    Calls Qt's 'const QByteArray &QBuffer::data() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbuffer.html#data

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  const QByteArray &QBuffer::data() const
    address = self.uglySide.call('ritual_ZNK7QBuffer4dataEv')
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def size(self) -> int:
    """
    Calls Qt's 'qint64 QBuffer::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbuffer.html#size
    """
    #  qint64 QBuffer::size() const
    ritual = 'ritual_ZNK7QBuffer4sizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK7QBuffer4sizeEv'
    return self.uglySide.call(ritual)

  def pos(self) -> int:
    """
    Calls Qt's 'qint64 QBuffer::pos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbuffer.html#pos
    """
    #  qint64 QBuffer::pos() const
    ritual = 'ritual_ZNK7QBuffer3posEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK7QBuffer3posEv'
    return self.uglySide.call(ritual)

  def atEnd(self) -> bool:
    """
    Calls Qt's 'bool QBuffer::atEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbuffer.html#atEnd
    """
    #  bool QBuffer::atEnd() const
    ritual = 'ritual_ZNK7QBuffer5atEndEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK7QBuffer5atEndEv'
    return self.uglySide.call(ritual)

  def canReadLine(self) -> bool:
    """
    Calls Qt's 'bool QBuffer::canReadLine() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbuffer.html#canReadLine
    """
    #  bool QBuffer::canReadLine() const
    ritual = 'ritual_ZNK7QBuffer11canReadLineEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK7QBuffer11canReadLineEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QByteArray)
  @overload(NoneType)
  def setBuffer(self, a: Optional[QByteArray]) -> None:
    """
    Calls Qt's 'void QBuffer::setBuffer(QByteArray *a)'.

    Qt's own words: https://doc.qt.io/qt-6/qbuffer.html#setBuffer

    Parameters
    ----------

    a : Optional[QByteArray]
      Passed on as the address of its C++ object, which the QBuffer keeps:
      it holds the QByteArray until it is handed another one, or goes. None
      is passed on as no object: the QBuffer has bytes of its own then.
    """
    #  void QBuffer::setBuffer(QByteArray *a)
    if not QBuffer.isOpen(self):
      #  Qt lets go of the bytes it had; an open QBuffer keeps them, and
      #  takes no others.
      self._endLending()
    self.uglySide.call(
        'ritual_ZN7QBuffer9setBufferEP10QByteArray', self._keptAddressOf(a),
    )

  @overload(QByteArray)
  def setData(self, data: QByteArray) -> None:
    """
    Calls Qt's 'void QBuffer::setData(const QByteArray &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qbuffer.html#setData

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QBuffer::setData(const QByteArray &data)
    self.uglySide.call(
        'ritual_ZN7QBuffer7setDataERK10QByteArray', self._valueOf(data),
    )

  @overload(bytes)
  def setData(self, data: bytes) -> None:
    """
    Calls Qt's 'void QBuffer::setData(const char *data, qsizetype len)'.

    Qt's own words: https://doc.qt.io/qt-6/qbuffer.html#setData

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  void QBuffer::setData(const char *data, qsizetype len)
    self.uglySide.call('ritual_ZN7QBuffer7setDataEPKcx', data, len(data))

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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'QBuffer::QBuffer(QObject *parent)' at once: Qt watches the
    object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qbuffer.html#QBuffer

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QBuffer::QBuffer(QObject *parent)
    self._noteCreation(QBuffer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN7QBufferC1EP7QObject', self._addressOf(parent),
    ))

  @overload(QByteArray)
  @overload(QByteArray, QObject)
  @overload(QByteArray, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      buf: Optional[QByteArray],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Calls Qt's 'QBuffer::QBuffer(QByteArray *buf, QObject *parent)' at once:
    Qt watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qbuffer.html#QBuffer

    Parameters
    ----------

    buf : Optional[QByteArray]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QBuffer::QBuffer(QByteArray *buf, QObject *parent)
    self._noteCreation(QBuffer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN7QBufferC1EP10QByteArrayP7QObject',
        self._addressOf(buf), self._addressOf(parent),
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

  def buffer(self) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QBuffer::buffer()'.

    Qt's own words: https://doc.qt.io/qt-6/qbuffer.html#buffer

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QByteArray &QBuffer::buffer()
    address = self.uglySide.call('ritual_ZN7QBuffer6bufferEv')
    from . import QByteArray
    return QByteArray._cuteAt(address)

  @overload(QIODeviceBase.OpenMode)
  def open(self, openMode: QIODeviceBase.OpenMode) -> bool:
    """
    Calls Qt's 'bool QBuffer::open(OpenMode openMode)'.

    Qt's own words: https://doc.qt.io/qt-6/qbuffer.html#open

    Parameters
    ----------

    openMode : QIODeviceBase.OpenMode
      Passed on as its number.
    """
    #  bool QBuffer::open(OpenMode openMode)
    ritual = (
        'ritual_ZN7QBuffer4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN7QBuffer4openE6QFlagsIN13QIODeviceBase12OpenModeFla'
          'gEE')
    return self.uglySide.call(ritual, openMode.value)

  def close(self) -> None:
    """
    Calls Qt's 'void QBuffer::close()'.

    Qt's own words: https://doc.qt.io/qt-6/qbuffer.html#close
    """
    #  void QBuffer::close()
    ritual = 'ritual_ZN7QBuffer5closeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QBuffer5closeEv'
    self.uglySide.call(ritual)

  @overload(int)
  def seek(self, off: int) -> bool:
    """
    Calls Qt's 'bool QBuffer::seek(qint64 off)'.

    Qt's own words: https://doc.qt.io/qt-6/qbuffer.html#seek

    Parameters
    ----------

    off : int
      Passed on as it is.
    """
    #  bool QBuffer::seek(qint64 off)
    ritual = 'ritual_ZN7QBuffer4seekEx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QBuffer4seekEx'
    return self.uglySide.call(ritual, off)

  @overload(QMetaMethod)
  def connectNotify(self, signal: QMetaMethod) -> None:
    """
    Calls Qt's 'void QBuffer::connectNotify(const QMetaMethod &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qbuffer.html#connectNotify

    Parameters
    ----------

    signal : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.
    """
    #  void QBuffer::connectNotify(const QMetaMethod &a0)
    ritual = 'ritual_ZN7QBuffer13connectNotifyERK11QMetaMethod'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QBuffer13connectNotifyERK11QMetaMethod'
    self.uglySide.call(ritual, self._valueOf(signal))

  @overload(QMetaMethod)
  def disconnectNotify(self, signal: QMetaMethod) -> None:
    """
    Calls Qt's 'void QBuffer::disconnectNotify(const QMetaMethod &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qbuffer.html#disconnectNotify

    Parameters
    ----------

    signal : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.
    """
    #  void QBuffer::disconnectNotify(const QMetaMethod &a0)
    ritual = 'ritual_ZN7QBuffer16disconnectNotifyERK11QMetaMethod'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QBuffer16disconnectNotifyERK11QMetaMethod'
    self.uglySide.call(ritual, self._valueOf(signal))

  @overload(object, int)
  def readData(self, data: object, maxlen: int) -> int:
    """
    Calls Qt's 'qint64 QBuffer::readData(char *data, qint64 maxlen)'.

    Qt's own words: https://doc.qt.io/qt-6/qbuffer.html#readData

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'maxlen' bytes: Qt writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is refused
      with TypeError: Qt would write at whatever address it is. None is
      refused where 'maxlen' is above 0.

    maxlen : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds fewer bytes than the count says, which Qt writes up
      to, or None is given with a count above 0.
    """
    #  qint64 QBuffer::readData(char *data, qint64 maxlen)
    data = self._memoryOf(data, ctypes.c_char, True)
    self._memoryHolds(data, maxlen, 1, 'QBuffer::readData', address=False)
    ritual = 'ritual_ZN7QBuffer8readDataEPcx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QBuffer8readDataEPcx'
    return self.uglySide.call(ritual, data[0], maxlen)

  @overload(bytes)
  def writeData(self, data: bytes) -> int:
    """
    Calls Qt's 'qint64 QBuffer::writeData(const char *data, qint64 len)'.

    Qt's own words: https://doc.qt.io/qt-6/qbuffer.html#writeData

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  qint64 QBuffer::writeData(const char *data, qint64 len)
    ritual = 'ritual_ZN7QBuffer9writeDataEPKcx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QBuffer9writeDataEPKcx'
    return self.uglySide.call(ritual, data, len(data))
