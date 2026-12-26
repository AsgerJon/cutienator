"""
QDataStream binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qdatastream.h, Qt 6.12.0. Changes made here are lost, save
#  'readBytes', written by hand on 2026-12-06, and '__lshift__', '__doc__',
#  written by hand on 2026-12-12 (the first again on 2026-12-16 and
#  2026-12-17), 'setDevice', '__init__', written by hand on 2026-12-15, and
#  '__rshift__', '_findStreamed', '_loadInto', written by hand on 2026-12-17,
#  and 'readRawData', written by hand on 2026-12-18, and '__rshift__',
#  written by hand on 2026-12-22, and 'readRawData', written by hand on
#  2026-12-22, and '__lshift__', '__rshift__', '_halfToStream', written by
#  hand on 2026-12-23, and '_findStreamed', written by hand on 2026-12-26
#  (the ledger's P347), and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING
from worktoy.core.sentinels import THIS

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from . import QIODeviceBase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional

  from . import QByteArray, QIODevice, QMetaType
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QIODevice = WAIT['QIODevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDataStream(QIODeviceBase):
  """
  The cute side of Qt's QDataStream: a plain Python object standing in front
  of one C++ QDataStream.

  It is built on the cute 'QIODeviceBase', as Qt's QDataStream is built on
  Qt's QIODeviceBase, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDataStream that has a ritual and that Python can
  call so far, 25 names in all: 'device', 'setDevice', 'atEnd', 'status',
  'setStatus', 'resetStatus', 'floatingPointPrecision',
  'setFloatingPointPrecision', 'byteOrder', 'setByteOrder', 'version',
  'setVersion', '__rshift__', '__lshift__', '__bool__', 'readBytes',
  'readRawData', 'writeBytes', 'writeRawData', 'skipRawData',
  'startTransaction', 'commitTransaction', 'rollbackTransaction',
  'abortTransaction', 'isDeviceTransactionStarted'. It can be made from
  Python, in 4 ways; see '__init__'.

  Writing and reading values
  --------------------------

  'stream << value' writes, and 'value = stream >> type' reads what it
  wrote:

    stream << quint16(5) << 'text' << b'bytes' << QPoint(1, 2)
    number = stream >> quint16
    text = stream >> str
    data = stream >> bytes
    point = stream >> QPoint

  An object after '>>' is filled, as in C++, and the stream comes back:
  'stream >> point'. What the stream holds is not told by its bytes: a
  program reads the types it wrote, in their order.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDataStream::~QDataStream()': the destructor: Python never removes
    a C++ QDataStream.
  - Qt's 'QDataStream &QDataStream::operator>>(char &i)': names 'char', which
    has no cute class yet.
  - Qt's 'QDataStream &QDataStream::operator>>(std::nullptr_t &ptr)': names
    'std::nullptr_t', which has no cute class yet.
  - Qt's 'QDataStream &QDataStream::operator>>(float &f)': takes in Python
    what 'QDataStream &QDataStream::operator>>(double &f)' takes.
  - Qt's 'QDataStream &QDataStream::operator>>(char16_t &c)': takes in Python
    what 'QDataStream &QDataStream::operator>>(quint16 &i)' takes.
  - Qt's 'QDataStream &QDataStream::operator>>(char32_t &c)': takes in Python
    what 'QDataStream &QDataStream::operator>>(quint32 &i)' takes.
  - Qt's 'QDataStream &QDataStream::operator<<(char i)': takes in Python
    what 'QDataStream &QDataStream::operator<<(const char *str)' takes
    (written by hand on 2026-12-12: a str is text, written as Qt writes
    one, its bytes in UTF-8 and the length before them).
  - Qt's 'QDataStream &QDataStream::operator<<(std::nullptr_t a0)': an
    operator Python has no name for.
  - Qt's 'QDataStream &QDataStream::operator<<(float f)': takes in Python
    what 'QDataStream &QDataStream::operator<<(double f)' takes.
  - Qt's 'QDataStream &QDataStream::operator<<(char16_t c)': takes in Python
    what 'QDataStream &QDataStream::operator<<(quint16 i)' takes.
  - Qt's 'QDataStream &QDataStream::operator<<(char32_t c)': takes in Python
    what 'QDataStream &QDataStream::operator<<(quint32 i)' takes.

  What has no ritual
  ------------------

  7 of the 73 functions Qt declares: 3 not a gap; 1 takes or gives a type
  that cannot be passed yet; 2 forbidden; 1 a template.

  What to expect
  --------------

  - The C++ QDataStream is created at the first use, not by
    'QDataStream(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDataStream.
  - Qt's two forms of 'readBytes', which write the address of bytes Qt
    made and their count, are written by hand: the type of the count is
    the argument, and the bytes and the count come back after the stream,
    as 'stream, data, length = stream.readBytes(qint64)'; see 'readBytes'.
  """

  #  The enums Qt writes inside QDataStream, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class ByteOrder(CuteNum):
    """
    The enum 'QDataStream::ByteOrder' of Qt, with the 2 names Qt gives in it.
    """

    BigEndian = Kee[int](0)
    LittleEndian = Kee[int](1)

  class FloatingPointPrecision(CuteNum):
    """
    The enum 'QDataStream::FloatingPointPrecision' of Qt, with the 2 names Qt
    gives in it.
    """

    SinglePrecision = Kee[int](0)
    DoublePrecision = Kee[int](1)

  class Status(CuteNum):
    """
    The enum 'QDataStream::Status' of Qt, with the 5 names Qt gives in it.
    """

    Ok = Kee[int](0)
    ReadPastEnd = Kee[int](1)
    ReadCorruptData = Kee[int](2)
    WriteFailed = Kee[int](3)
    SizeLimitExceeded = Kee[int](4)

  class Version(CuteNum):
    """
    The enum 'QDataStream::Version' of Qt, with the 46 names Qt gives in it.
    """

    Qt_1_0 = Kee[int](1)
    Qt_2_0 = Kee[int](2)
    Qt_2_1 = Kee[int](3)
    Qt_3_0 = Kee[int](4)
    Qt_3_1 = Kee[int](5)
    Qt_3_3 = Kee[int](6)
    Qt_4_0 = Kee[int](7)
    Qt_4_1 = Kee[int](7)
    Qt_4_2 = Kee[int](8)
    Qt_4_3 = Kee[int](9)
    Qt_4_4 = Kee[int](10)
    Qt_4_5 = Kee[int](11)
    Qt_4_6 = Kee[int](12)
    Qt_4_7 = Kee[int](12)
    Qt_4_8 = Kee[int](12)
    Qt_4_9 = Kee[int](12)
    Qt_5_0 = Kee[int](13)
    Qt_5_1 = Kee[int](14)
    Qt_5_2 = Kee[int](15)
    Qt_5_3 = Kee[int](15)
    Qt_5_4 = Kee[int](16)
    Qt_5_5 = Kee[int](16)
    Qt_5_6 = Kee[int](17)
    Qt_5_7 = Kee[int](17)
    Qt_5_8 = Kee[int](17)
    Qt_5_9 = Kee[int](17)
    Qt_5_10 = Kee[int](17)
    Qt_5_11 = Kee[int](17)
    Qt_5_12 = Kee[int](18)
    Qt_5_13 = Kee[int](19)
    Qt_5_14 = Kee[int](19)
    Qt_5_15 = Kee[int](19)
    Qt_6_0 = Kee[int](20)
    Qt_6_1 = Kee[int](20)
    Qt_6_2 = Kee[int](20)
    Qt_6_3 = Kee[int](20)
    Qt_6_4 = Kee[int](20)
    Qt_6_5 = Kee[int](20)
    Qt_6_6 = Kee[int](21)
    Qt_6_7 = Kee[int](22)
    Qt_6_8 = Kee[int](22)
    Qt_6_9 = Kee[int](22)
    Qt_6_10 = Kee[int](23)
    Qt_6_11 = Kee[int](24)
    Qt_6_12 = Kee[int](24)
    Qt_DefaultCompiledVersion = Kee[int](24)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDataStream'

  #  What C++ makes a QDataStream of, unasked, where a QDataStream is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QDataStream is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('QByteArray',)

  #  Qt's '~QDataStream()'. C++ cannot copy the class, and nothing of Qt
  #  takes one over, so Python owns the C++ QDataStream behind a cute one a
  #  program made, and removes it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN11QDataStreamD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def device(self) -> Optional[QIODevice]:
    """
    Calls Qt's 'QIODevice *QDataStream::device() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#device

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIODevice *QDataStream::device() const
    address = self.uglySide.call('ritual_ZNK11QDataStream6deviceEv')
    from . import QIODevice
    return QIODevice._cuteAt(address)

  def atEnd(self) -> bool:
    """
    Calls Qt's 'bool QDataStream::atEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#atEnd
    """
    #  bool QDataStream::atEnd() const
    return self.uglySide.call('ritual_ZNK11QDataStream5atEndEv')

  def status(self) -> Status:
    """
    Calls Qt's 'Status QDataStream::status() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#status

    Returns
    -------

    Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Status(number)' gives.
    """
    #  Status QDataStream::status() const
    return QDataStream.Status(self.uglySide.call(
        'ritual_ZNK11QDataStream6statusEv',
    ))

  def floatingPointPrecision(self) -> FloatingPointPrecision:
    """
    Calls Qt's 'FloatingPointPrecision QDataStream::floatingPointPrecision()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatastream.html#floatingPointPrecision

    Returns
    -------

    FloatingPointPrecision
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'FloatingPointPrecision(number)' gives.
    """
    #  FloatingPointPrecision QDataStream::floatingPointPrecision() const
    return QDataStream.FloatingPointPrecision(self.uglySide.call(
        'ritual_ZNK11QDataStream22floatingPointPrecisionEv',
    ))

  def byteOrder(self) -> ByteOrder:
    """
    Calls Qt's 'ByteOrder QDataStream::byteOrder() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#byteOrder

    Returns
    -------

    ByteOrder
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ByteOrder(number)' gives.
    """
    #  ByteOrder QDataStream::byteOrder() const
    return QDataStream.ByteOrder(self.uglySide.call(
        'ritual_ZNK11QDataStream9byteOrderEv',
    ))

  def version(self) -> int:
    """
    Calls Qt's 'int QDataStream::version() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#version
    """
    #  int QDataStream::version() const
    return self.uglySide.call('ritual_ZNK11QDataStream7versionEv')

  def isDeviceTransactionStarted(self) -> bool:
    """
    Calls Qt's 'bool QDataStream::isDeviceTransactionStarted() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatastream.html#isDeviceTransactionStarted
    """
    #  bool QDataStream::isDeviceTransactionStarted() const
    return self.uglySide.call(
        'ritual_ZNK11QDataStream26isDeviceTransactionStartedEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QIODevice)
  @overload(NoneType)
  def setDevice(self, d: Optional[QIODevice]) -> None:
    """
    Calls Qt's 'void QDataStream::setDevice(QIODevice *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#setDevice

    Parameters
    ----------

    d : Optional[QIODevice]
      Passed on as the address of its C++ object, which Qt goes on using: it
      stays Python's own, and the QDataStream holds it until it is handed
      another one or None, or goes. None is passed on as no object.
    """
    #  void QDataStream::setDevice(QIODevice *a0)
    self.uglySide.call(
        'ritual_ZN11QDataStream9setDeviceEP9QIODevice',
        self._heldAddressOf(d),
    )
    self._holdDevice(d)

  @overload(Status)
  def setStatus(self, status: Status) -> None:
    """
    Calls Qt's 'void QDataStream::setStatus(Status status)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#setStatus

    Parameters
    ----------

    status : Status
      Passed on as its number.
    """
    #  void QDataStream::setStatus(Status status)
    self.uglySide.call(
        'ritual_ZN11QDataStream9setStatusENS_6StatusE', status.value,
    )

  @overload(FloatingPointPrecision)
  def setFloatingPointPrecision(
      self,
      precision: FloatingPointPrecision,
  ) -> None:
    """
    Calls Qt's 'void
    QDataStream::setFloatingPointPrecision(FloatingPointPrecision
    precision)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatastream.html#setFloatingPointPrecision

    Parameters
    ----------

    precision : FloatingPointPrecision
      Passed on as its number.
    """
    #  void QDataStream::setFloatingPointPrecision(FloatingPointPrecision
    #      precision)
    self.uglySide.call(
        'ritual_ZN11QDataStream25setFloatingPointPrecisionENS_22FloatingPoi'
        'ntPrecisionE',
        precision.value,
    )

  @overload(ByteOrder)
  def setByteOrder(self, bo: ByteOrder) -> None:
    """
    Calls Qt's 'void QDataStream::setByteOrder(ByteOrder a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#setByteOrder

    Parameters
    ----------

    bo : ByteOrder
      Passed on as its number.
    """
    #  void QDataStream::setByteOrder(ByteOrder a0)
    self.uglySide.call(
        'ritual_ZN11QDataStream12setByteOrderENS_9ByteOrderE', bo.value,
    )

  @overload(int)
  def setVersion(self, a0: int) -> None:
    """
    Calls Qt's 'void QDataStream::setVersion(int a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#setVersion

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  void QDataStream::setVersion(int a0)
    self.uglySide.call('ritual_ZN11QDataStream10setVersionEi', a0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(type)
  def __rshift__(self, cls: type) -> Any:
    """
    Reads a new value of a type and gives it: the other way of '<<', as
    'number = stream >> quint16' for 'stream << quint16(5)'. C++ fills a
    variable, 'quint16 x; stream >> x;', and picks by its type which of Qt's
    'operator>>' reads; a number of Python cannot be filled, so its type is
    named. Written by hand on 2026-12-17.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#operator>>

    Parameters
    ----------

    cls : type
      What '<<' has written:

      - a sized number of 'cutienator.cute': qint8, quint8, qint16, quint16,
        qint32, quint32, qint64 or quint64;
      - int, the four bytes of C++'s 'int'; bool, one byte; float, the eight
        bytes of a 'double', or four where 'setFloatingPointPrecision' was
        handed 'SinglePrecision';
      - str, the text 'stream << 'abc'' writes, with its length before it;
      - bytes, what 'stream << b'abc'' writes, a QByteArray of Qt;
      - an enumerating class of Qt, as Qt.ItemFlag;
      - a class of Qt with an operator for a QDataStream, as QPoint, QString,
        QVariant or QList[int]: a new object comes back.

      A class of a program built on one of these gives an object of its own.

    Returns
    -------

    Any
      The value. Where the stream ends before it, or its 'status' was not Ok
      already, it is what C++ leaves in the variable: 0, or an object as its
      class makes it with nothing; a str is None then, and where None was
      written. 'status' tells: ReadPastEnd, or ReadCorruptData.

    Raises
    ------

    TypeError
      Qt reads no value of the type from a QDataStream, or its meta-types do
      not know the enumerating class, and so not how many bytes it has.

    UnicodeDecodeError
      The text read as a str is not UTF-8: 'readBytes' gives its bytes.
    """
    from ..cute import CuteFlags, CuteNum, CuteNumber, Signal
    from ..cute._signal import ENUMS
    #  QDataStream &QDataStream::operator>>(quint16 &i)
    #  and the forms for the other numbers
    number = CuteNumber.readForm(cls, {
        'signed char': 'ritual_ZN11QDataStreamrsERa',
        'uchar': 'ritual_ZN11QDataStreamrsERh',
        'short': 'ritual_ZN11QDataStreamrsERs',
        'ushort': 'ritual_ZN11QDataStreamrsERt',
        'int': 'ritual_ZN11QDataStreamrsERi',
        'uint': 'ritual_ZN11QDataStreamrsERj',
        'qlonglong': 'ritual_ZN11QDataStreamrsERx',
        'qulonglong': 'ritual_ZN11QDataStreamrsERy',
        'bool': 'ritual_ZN11QDataStreamrsERb',
        'double': 'ritual_ZN11QDataStreamrsERd',
    }, 'int', self.uglySide.call)
    if number is not NotImplemented:
      return number
    if issubclass(cls, str):
      #  QDataStream &QDataStream::operator>>(char *&s), which is
      #  'readBytes': the bytes of the text and the zero ending it.
      data = self.readBytes()[1]
      return None if data is None else cls(data.partition(b'\0')[0], 'utf-8')
    if issubclass(cls, bytes):
      from . import QByteArray
      array = QByteArray()
      self >> array
      return cls(bytes(array))
    if issubclass(cls, CuteFlags):
      #  QDataStream &operator>>(QDataStream &s, QFlags<Enum> &e)
      wide = cls.__flag_bits__ == 64
      place = ENUMS[8 if wide else 4]()
      self.uglySide.call(
          'ritual_ZN11QDataStreamrsERx' if wide else
          'ritual_ZN11QDataStreamrsERi', ctypes.addressof(place),
      )
      return cls(place.value)
    metaType = self._findStreamed(cls)
    if metaType is None:
      infoSpec = """A QDataStream reads no '%s': what follows '>>' is the
      type of a number (int, float, bool, or a sized one, as quint16), str,
      bytes, an enumerating class Qt's meta-types know, or a class of Qt with
      an operator for a QDataStream, as QPoint."""
      raise TypeError(' '.join((infoSpec % cls.__name__).split()))
    if issubclass(cls, CuteNum):
      #  QDataStream &operator>>(QDataStream &s, T &t) for an enum 'T'
      place = Signal._enumNumber(
          metaType.sizeOf(), metaType.flags().value)()
      self._loadInto(metaType, ctypes.addressof(place))
      return cls(place.value)
    made = cls()
    self._loadInto(metaType, self._valueOf(made))
    return made

  @overload(object)
  def __rshift__(self, target: object) -> QDataStream:
    """
    Fills an object of a class of Qt with what is read, and gives the stream
    back, as C++'s 'stream >> point': Qt's 'QDataStream &operator>>(
    QDataStream &, QPoint &)' and its likes. A type in its place gives a new
    value, as 'point = stream >> QPoint'; see the other form. Written by
    hand on 2026-12-17.

    Qt's own words: https://doc.qt.io/qt-6/datastreamformat.html

    Parameters
    ----------

    target : object
      An object of a class of Qt with an operator for a QDataStream, as a
      QPoint, a QString or a QList[int]. The change is seen in the object.

    Returns
    -------

    QDataStream
      This stream.

    Raises
    ------

    TypeError
      The object is a value of Python, as a number or a str, which cannot be
      filled, or of a class Qt reads from no QDataStream.

    RuntimeError
      The object is a picture a QPainter is at work on. C++ ends the program
      at the painter's next line then.
    """
    target = self._halfToStream(target)
    metaType = self._findStreamed(type(target))
    if metaType is None and isinstance(target, CuteMixin) and hasattr(
        type(target), '__rrshift__'):
      #  A class that reads itself, as QWebEngineHistory: Python asks it.
      return NotImplemented
    if metaType is None or not isinstance(target, CuteMixin):
      infoSpec = """A QDataStream cannot fill a '%s': name the type for a new
      value, as 'number = stream >> quint16', or give an object of a class of
      Qt with an operator for a QDataStream, as a QPoint."""
      raise TypeError(' '.join((infoSpec % type(target).__name__).split()))
    painted = getattr(target, 'paintingActive', None)
    if painted is not None and painted():
      infoSpec = """A QPainter is at work on this '%s', which would go on in
      memory that is gone once another picture is read into it: end the
      painter first, or read a new one, as 'stream >> %s'."""
      name = type(target).__name__
      raise RuntimeError(' '.join((infoSpec % (name, name)).split()))
    self._loadInto(metaType, self._valueOf(target))
    return self

  @overload(bytes)
  def __lshift__(self, data: bytes) -> QDataStream:
    """
    Writes bytes as Qt writes a QByteArray, by 'QDataStream &operator<<(
    QDataStream &out, const QByteArray &ba)': how many there are, then the
    bytes, a zero among them too. 'stream >> bytes' reads them. Written by
    hand on 2026-12-17; they went as C's text, up to the first zero.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator-lt-lt

    Parameters
    ----------

    data : bytes
      The bytes. A bytearray is taken as well.

    Returns
    -------

    QDataStream
      This stream.
    """
    from . import QByteArray
    return self << QByteArray(data)

  @overload(str)
  def __lshift__(self, str: str) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &QDataStream::operator<<(const char *str)'.
    Written by hand on 2026-12-12: a str is text, of any length, which Qt
    writes as the length and the bytes with the zero ending them; it called
    Qt's 'operator<<(char i)', which takes one byte, and text of more than
    one letter was refused.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#operator<<

    Parameters
    ----------

    str : str
      Passed on as the bytes of the text, in UTF-8.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &QDataStream::operator<<(const char *str)
    address = self.uglySide.call(
        'ritual_ZN11QDataStreamlsEPKc', self._bytesOf(str),
    )
    return QDataStream._cuteAt(address)

  @overload(int)
  def __lshift__(self, i: int) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &QDataStream::operator<<(qint32 i)', which writes
    four bytes, as C++'s 'stream << 5' does. Another size is said by the
    number, as 'stream << quint8(5)' for one byte, with the sized numbers of
    'cutienator.cute': qint8, quint8, qint16, quint16, qint32, quint32,
    qint64 and quint64. Written by hand on 2026-12-16.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#operator<<

    Parameters
    ----------

    i : int
      From -2 ** 31 to 2 ** 31 - 1, or a sized number.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    OverflowError
      An int of Python is out of that range: what is read back has to know
      the size, so none is chosen for it.
    """
    #  QDataStream &QDataStream::operator<<(qint32 i)
    #  and the forms for the other sizes
    from ..cute import CuteNumber
    ritual = CuteNumber.chooseForm(i, {
        'signed char': 'ritual_ZN11QDataStreamlsEa',
        'uchar': 'ritual_ZN11QDataStreamlsEh',
        'short': 'ritual_ZN11QDataStreamlsEs',
        'ushort': 'ritual_ZN11QDataStreamlsEt',
        'int': 'ritual_ZN11QDataStreamlsEi',
        'uint': 'ritual_ZN11QDataStreamlsEj',
        'qlonglong': 'ritual_ZN11QDataStreamlsEx',
        'qulonglong': 'ritual_ZN11QDataStreamlsEy',
    }, plain='int')
    address = self.uglySide.call(ritual, i)
    return QDataStream._cuteAt(address)

  @overload(bool)
  def __lshift__(self, i: bool) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &QDataStream::operator<<(bool i)', which writes
    one byte. Written by hand on 2026-12-16.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#operator<<

    Parameters
    ----------

    i : bool
      Passed on as it is.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &QDataStream::operator<<(bool i)
    address = self.uglySide.call('ritual_ZN11QDataStreamlsIbLb1EEERS_T_', i)
    return QDataStream._cuteAt(address)

  @overload(float)
  def __lshift__(self, f: float) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &QDataStream::operator<<(double f)', which writes
    eight bytes, or four where 'setFloatingPointPrecision' was handed
    'SinglePrecision'. A float of Python is a 'double', of which Qt's form
    for a 'float' keeps seven digits. Written by hand on 2026-12-16.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#operator<<

    Parameters
    ----------

    f : float
      Passed on as it is.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &QDataStream::operator<<(double f)
    address = self.uglySide.call('ritual_ZN11QDataStreamlsEd', f)
    return QDataStream._cuteAt(address)

  @overload(NoneType)
  def __lshift__(self, str: Optional[str]) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &QDataStream::operator<<(const char *str)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#operator<<

    Parameters
    ----------

    str : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &QDataStream::operator<<(const char *str)
    address = self.uglySide.call(
        'ritual_ZN11QDataStreamlsEPKc', self._bytesOf(str),
    )
    return QDataStream._cuteAt(address)

  @overload.fallback
  def __lshift__(self, *args: object) -> object:
    """
    Writes an object of a class of Qt with an operator for a QDataStream, as
    'stream << QPoint(1, 2)', and a member of an enumerating class: by Qt's
    'QDataStream &operator<<(QDataStream &, const QPoint &)' and its likes,
    which 'QMetaType::save' calls. Written by hand on 2026-12-17; before it
    an object was taken only where its class had a form for it, as QDate.

    Qt's own words: https://doc.qt.io/qt-6/datastreamformat.html

    Parameters
    ----------

    *args : object
      The value.

    Returns
    -------

    object
      This stream; or NotImplemented for a value of another class, which
      tells Python to ask the other side of the operator.
    """
    if len(args) != 1:
      return NotImplemented
    value = self._halfToStream(args[0])
    cls = type(value)
    from ..cute import CuteFlags, CuteNum
    from ..cute._signal import ENUMS
    if issubclass(cls, CuteFlags):
      #  QDataStream &operator<<(QDataStream &s, QFlags<Enum> e)
      wide = cls.__flag_bits__ == 64
      place = ENUMS[8 if wide else 4](value.value)
      self.uglySide.call(
          'ritual_ZN11QDataStreamlsEx' if wide else
          'ritual_ZN11QDataStreamlsEi', place.value,
      )
      return self
    metaType = self._findStreamed(cls)
    if metaType is None:
      return NotImplemented
    if issubclass(cls, CuteNum):
      place = ENUMS[metaType.sizeOf()](value.value)
      address = ctypes.addressof(place)
    else:
      address = self._valueOf(value)
    #  bool QMetaType::save(QDataStream &stream, const void *data) const
    metaType.uglySide.call(
        'ritual_ZNK9QMetaType4saveER11QDataStreamPKv',
        self._lentAddressOf(self), address,
    )
    return self

  @staticmethod
  def _halfToStream(value: Any) -> Any:
    """Gives the half of an object of a class with several that Qt writes
    into a QDataStream; see 'CuteHalves'. Any other value is given back as it
    is. Written by hand on 2026-12-23 (the ledger's P222)."""
    if isinstance(value, CuteMixin):
      for one in type(value).__half_classes__ or ():
        if QDataStream._findStreamed(one) is not None:
          return value._halfOn(one)
    return value

  @staticmethod
  def _findStreamed(cls: type) -> Optional[QMetaType]:
    """Gives the QMetaType of a class whose values Qt writes into a
    QDataStream and reads from one, or None for any other. One found is
    kept, as a class has the same one for as long as the program runs.
    Written by hand, for '<<' and '>>'."""
    from ..cute import CuteNum
    from . import QMetaType
    if not issubclass(cls, (CuteMixin, CuteNum)):
      return None
    if getattr(cls, '__watched_by_qt__', False):
      #  A QObject is written and read by its class alone, as
      #  QWebEngineHistory, which looks at the bytes first (2026-12-26).
      return None
    known = cls.__dict__.get('__streamed_type__', None)
    if known is not None:
      return known
    try:
      metaType = QMetaType.fromType(cls)
    except (TypeError, NotImplementedError):
      #  No class of Qt, or one its meta-types do not know.
      return None
    if not metaType.hasRegisteredDataStreamOperators():
      return None
    type.__setattr__(cls, '__streamed_type__', metaType)
    return metaType

  def _loadInto(self, metaType: QMetaType, address: int) -> None:
    """Has Qt read a value of a type into the C++ object at an address.
    Written by hand, for '>>'."""
    #  bool QMetaType::load(QDataStream &stream, void *data) const
    metaType.uglySide.call(
        'ritual_ZNK9QMetaType4loadER11QDataStreamPv',
        self._lentAddressOf(self), address,
    )

  def __bool__(self) -> bool:
    """
    Calls Qt's 'bool QDataStream::operator bool() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#operator bool
    """
    #  bool QDataStream::operator bool() const
    return self.uglySide.call('ritual_ZNK11QDataStreamcvbEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDataStream::QDataStream()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#QDataStream
    """
    #  QDataStream::QDataStream()
    self._noteCreation(QDataStream, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QDataStreamC1Ev',
    ))

  @overload(QIODevice)
  @overload(NoneType)
  def __init__(self, a0: Optional[QIODevice]) -> None:
    """
    Calls Qt's 'QDataStream::QDataStream(QIODevice *a0)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#QDataStream

    Parameters
    ----------

    a0 : Optional[QIODevice]
      Passed on as the address of its C++ object, which Qt goes on using: it
      stays Python's own, and the QDataStream holds it until it is handed
      another one or None, or goes. None is passed on as no object.
    """
    #  QDataStream::QDataStream(QIODevice *a0)
    self._noteCreation(QDataStream, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QDataStreamC1EP9QIODevice',
        self._lentAddressOf(a0),
    ))
    self._getUglySide()
    self._holdDevice(a0)

  @overload(QByteArray, QIODeviceBase.OpenMode)
  @overload(NoneType, QIODeviceBase.OpenMode)
  def __init__(
      self,
      a: Optional[QByteArray],
      flags: QIODeviceBase.OpenMode,
  ) -> None:
    """
    Calls Qt's 'QDataStream::QDataStream(QByteArray *a0, OpenMode flags)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#QDataStream

    Parameters
    ----------

    a : Optional[QByteArray]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : QIODeviceBase.OpenMode
      Passed on as its number.
    """
    #  QDataStream::QDataStream(QByteArray *a0, OpenMode flags)
    self._noteCreation(QDataStream, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN11QDataStreamC1EP10QByteArray6QFlagsIN13QIODeviceBase12Op'
        'enModeFlagEE',
        self._addressOf(a), flags.value,
    ))
    self._getUglySide()

  @overload(QByteArray)
  def __init__(self, a0: QByteArray) -> None:
    """
    Calls Qt's 'QDataStream::QDataStream(const QByteArray &a0)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#QDataStream

    Parameters
    ----------

    a0 : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  QDataStream::QDataStream(const QByteArray &a0)
    self._noteCreation(QDataStream, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QDataStreamC1ERK10QByteArray',
        self._valueOf(a0),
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

  def resetStatus(self) -> None:
    """
    Calls Qt's 'void QDataStream::resetStatus()'.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#resetStatus
    """
    #  void QDataStream::resetStatus()
    self.uglySide.call('ritual_ZN11QDataStream11resetStatusEv')

  @overload(object, int)
  def readRawData(self, s: object, len: int) -> int:
    """
    Calls Qt's 'qint64 QDataStream::readRawData(char *a0, qint64 len)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#readRawData

    Parameters
    ----------

    s : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least 'len'
      bytes: Qt writes up to so many there without a look, and a smaller one
      is refused. Qt is handed where it begins. An int is refused with
      TypeError: Qt would write at whatever address it is. None is refused
      where 'len' is above 0.

    len : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds fewer bytes than the count says, which Qt writes up
      to, or None is given with a count above 0.
    """
    #  qint64 QDataStream::readRawData(char *a0, qint64 len)
    s = self._memoryOf(s, ctypes.c_char, True)
    self._memoryHolds(s, len, 1, 'QDataStream::readRawData', address=False)
    return self.uglySide.call(
        'ritual_ZN11QDataStream11readRawDataEPcx', s[0], len,
    )

  @overload(bytes)
  def writeBytes(self, s: bytes) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &QDataStream::writeBytes(const char *a0, qint64
    len)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#writeBytes

    Parameters
    ----------

    s : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &QDataStream::writeBytes(const char *a0, qint64 len)
    address = self.uglySide.call(
        'ritual_ZN11QDataStream10writeBytesEPKcx', s, len(s),
    )
    return QDataStream._cuteAt(address)

  @overload(bytes)
  def writeRawData(self, s: bytes) -> int:
    """
    Calls Qt's 'qint64 QDataStream::writeRawData(const char *a0, qint64
    len)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#writeRawData

    Parameters
    ----------

    s : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  qint64 QDataStream::writeRawData(const char *a0, qint64 len)
    return self.uglySide.call(
        'ritual_ZN11QDataStream12writeRawDataEPKcx', s, len(s),
    )

  @overload(int)
  def skipRawData(self, len: int) -> int:
    """
    Calls Qt's 'qint64 QDataStream::skipRawData(qint64 len)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#skipRawData

    Parameters
    ----------

    len : int
      Passed on as it is.
    """
    #  qint64 QDataStream::skipRawData(qint64 len)
    return self.uglySide.call('ritual_ZN11QDataStream11skipRawDataEx', len)

  def startTransaction(self) -> None:
    """
    Calls Qt's 'void QDataStream::startTransaction()'.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#startTransaction
    """
    #  void QDataStream::startTransaction()
    self.uglySide.call('ritual_ZN11QDataStream16startTransactionEv')

  def commitTransaction(self) -> bool:
    """
    Calls Qt's 'bool QDataStream::commitTransaction()'.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#commitTransaction
    """
    #  bool QDataStream::commitTransaction()
    return self.uglySide.call('ritual_ZN11QDataStream17commitTransactionEv')

  def rollbackTransaction(self) -> None:
    """
    Calls Qt's 'void QDataStream::rollbackTransaction()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatastream.html#rollbackTransaction
    """
    #  void QDataStream::rollbackTransaction()
    self.uglySide.call('ritual_ZN11QDataStream19rollbackTransactionEv')

  def abortTransaction(self) -> None:
    """
    Calls Qt's 'void QDataStream::abortTransaction()'.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#abortTransaction
    """
    #  void QDataStream::abortTransaction()
    self.uglySide.call('ritual_ZN11QDataStream16abortTransactionEv')

  @overload()
  def readBytes(self) -> tuple:
    """
    Reads bytes written by 'writeBytes': their count, then the bytes, as
    Qt's 'QDataStream &QDataStream::readBytes(char *&a0, qint64 &len)'
    with a 'qint64' for the count, as 'readBytes(qint64)'. Written by
    hand; see that form.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#readBytes

    Returns
    -------

    tuple
      The stream, the bytes read and their count, as 'readBytes(qint64)'
      gives them: 'stream, data, length = stream.readBytes()'.
    """
    from ..cute import qint64
    return self.readBytes(qint64)

  @overload(type)
  def readBytes(self, cls: type) -> tuple:
    """
    Reads bytes written by 'writeBytes': their count, then the bytes, as
    Qt's 'QDataStream &QDataStream::readBytes(char *&a0, qint64 &len)'
    and 'QDataStream &QDataStream::readBytes(char *&a0, uint &len)'. The
    two differ by the type of the count Qt writes, and the type is the
    argument: 'readBytes(qint64)' and 'readBytes(quint32)', cutienator's
    number for C++'s 'uint'. Qt deprecates the form with 'uint' since Qt
    6.11; it is bound all the same. Written by hand, on the rituals of
    both written by hand on 2026-11-25: Qt makes the bytes with 'new[]'
    and hands them to the caller with their count. Python copies them
    into bytes of its own and removes Qt's at once, by the ritual
    'ritual_cute_data_stream_delete_bytes' written by hand on
    2026-12-06, as Qt asks the caller to do with 'delete[]'.

    Qt's own words: https://doc.qt.io/qt-6/qdatastream.html#readBytes

    Parameters
    ----------

    cls : type
      The type of the count: 'qint64' or 'quint32'. With 'quint32' Qt
      reads no more bytes than a 'uint' can count: for more it sets the
      status 'SizeLimitExceeded' and gives no bytes.

    Returns
    -------

    tuple
      Three things, as 'stream, data, length = stream.readBytes(qint64)':
      the stream, this one, as Qt gives back '*this'; the bytes read, as
      bytes, or None where Qt gave no bytes (the count read was 0, or Qt
      could not read them all: 'status' then says why); and their count,
      of the type 'cls', 0 where there are no bytes.

    Raises
    ------

    TypeError
      'cls' is no type Qt writes the count in: anything but 'qint64' and
      'quint32'.
    """
    from ..cute import qint64, quint32
    if cls is qint64:
      number = ctypes.c_int64()
      #  QDataStream &QDataStream::readBytes(char *&a0, qint64 &len)
      ritual = 'ritual_ZN11QDataStream9readBytesERPcRx'
    elif cls is quint32:
      number = ctypes.c_uint32()
      #  QDataStream &QDataStream::readBytes(char *&a0, uint &len)
      ritual = 'ritual_ZN11QDataStream9readBytesERPcRj'
    else:
      infoSpec = """Qt's 'QDataStream::readBytes' writes the count in a
      'qint64' or in a 'uint', cutienator's 'quint32', not in a '%s'."""
      shown = getattr(cls, '__name__', type(cls).__name__)
      raise TypeError(' '.join((infoSpec % shown).split()))
    #  Asked first with no address, which removes nothing: a target file
    #  without the ritual raises here, before the stream is read.
    Rituals.callFrom('QtCore', 'ritual_cute_data_stream_delete_bytes', None)
    s = ctypes.c_void_p()
    self.uglySide.call(
        ritual, ctypes.addressof(s), ctypes.addressof(number),
    )
    #  A count of 0 comes with no bytes: no address, or, in the form with
    #  'uint', the address of bytes Qt removed itself when the count did
    #  not fit. Neither is read nor removed.
    if not s.value or not number.value:
      return self, None, cls(0)
    try:
      data = ctypes.string_at(s.value, number.value)
    finally:
      Rituals.callFrom(
          'QtCore', 'ritual_cute_data_stream_delete_bytes', s.value,
      )
    return self, data, cls(number.value)
