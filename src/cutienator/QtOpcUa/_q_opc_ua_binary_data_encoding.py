"""
QOpcUaBinaryDataEncoding binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpcUa/qopcuabinarydataencoding.h, Qt 6.12.0. Changes made here are lost,
#  save '_findCoding', '_findCodingList', '_findCodingRitual',
#  '_fitCodingValue', 'decode', 'decodeArray', 'decodeValueArrayOrScalar',
#  'encode', 'encodeArray', 'encodeValueArrayOrScalar', 'upperBound', written
#  by hand on 2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional, Tuple

  from ..QtCore import QByteArray
  from . import QOpcUaExtensionObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QOpcUaExtensionObject = WAIT['QOpcUaExtensionObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpcUaBinaryDataEncoding(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpcUaBinaryDataEncoding: a plain Python object
  standing in front of one C++ QOpcUaBinaryDataEncoding.

  C++ hands a QOpcUaBinaryDataEncoding around as a copy, so every C++
  QOpcUaBinaryDataEncoding behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpcUaBinaryDataEncoding that has a ritual and that
  Python can call so far, 11 names in all: 'offset', 'setOffset',
  'truncateBufferToOffset', 'enoughData', 'decode', 'decodeArray',
  'decodeValueArrayOrScalar', 'encode', 'encodeArray',
  'encodeValueArrayOrScalar', 'upperBound'. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QOpcUaBinaryDataEncoding
  that Python can read are attributes, 2 in all: 'm_data', 'm_offset'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpcUaBinaryDataEncoding::~QOpcUaBinaryDataEncoding()': the
    destructor: Python removes its C++ QOpcUaBinaryDataEncoding by it, and
    has no other use for it.

  What has no ritual
  ------------------

  None of the 15 functions Qt declares. Its 7 templates, 'decode',
  'decodeArray', 'decodeValueArrayOrScalar', 'encode', 'encodeArray',
  'encodeValueArrayOrScalar' and 'upperBound', have rituals written by hand,
  on 2026-11-25 and on 2026-12-06, for the types Qt has an encoding of.

  What to expect
  --------------

  - The C++ QOpcUaBinaryDataEncoding is created at the first use, not by
    'QOpcUaBinaryDataEncoding(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpcUaBinaryDataEncoding back gives a copy the ritual
    made for Python, in a new cute QOpcUaBinaryDataEncoding.
  - Qt's templates choosing a type at the call, 'decode', 'decodeArray',
    'decodeValueArrayOrScalar', 'encodeValueArrayOrScalar' and 'upperBound',
    are written by hand: the type C++ writes in angle brackets is an
    argument, after the others, as 'decode<quint16>(success)' is
    'decode(quint16)'; Qt's 'OVERLAY' comes after it and may be left out, as
    in C++. The types are those Qt has an encoding of; see '_findCoding'. A
    number is bool, int (C++'s 'int'), float (C++'s 'double'), one of
    cutienator's sized numbers, or the name Qt writes it by, as 'qint8' and
    'float', which cutienator has no class for. 'upperBound' takes any
    other type of C++ too, and gives its empty value, as C++ does.
  - Qt's templates taking their type from an argument, 'encode' and
    'encodeArray', are written by hand: the type is that of the value or
    of the list of Qt given, as 'encode(quint16(5))', or it is said after
    the value, as 'encode<quint16>(5)' is 'encode(5, quint16)'.
  - Where C++ hands 'decode', 'decodeArray' and 'decodeValueArrayOrScalar'
    a bool to write into, 'success', Python hands none: each gives the
    value and then that bool, as 'value, success = coding.decode(quint16)'.
  - A type Qt's templates refuse as C++ compiles is refused with
    'TypeError', and a whole number too large for the type of C++ with
    'OverflowError'. Neither reaches C++.
  - An array is a list of Qt, as 'QList['quint16']'. Of a type cutienator
    has no list of Qt of yet, as QUuid or QOpcUaRange, 'decodeArray' and
    'encodeArray' raise 'NotImplementedError'; see '_findCodingList'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpcUaBinaryDataEncoding'

  #  What C++ makes a QOpcUaBinaryDataEncoding of, unasked, where a
  #  QOpcUaBinaryDataEncoding is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QOpcUaBinaryDataEncoding is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QByteArray', 'QOpcUaExtensionObject',)

  #  Qt's '~QOpcUaBinaryDataEncoding()'. Naming it makes this a value class:
  #  Python owns every C++ QOpcUaBinaryDataEncoding behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QOpcUaBinaryDataEncodingD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpcUaBinaryDataEncoding, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_data = Field()
  m_offset = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_data.GET
  def _getM_data(self) -> Optional[QByteArray]:
    """
    Reads Qt's data member 'QByteArray * QOpcUaBinaryDataEncoding::m_data'.
    """
    #  reads the data member QByteArray * QOpcUaBinaryDataEncoding::m_data
    address = self.uglySide.call(
        'ritual_get_24QOpcUaBinaryDataEncoding6m_data',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteAt(address)

  @m_offset.GET
  def _getM_offset(self) -> int:
    """
    Reads Qt's data member 'int QOpcUaBinaryDataEncoding::m_offset'.
    """
    #  reads the data member int QOpcUaBinaryDataEncoding::m_offset
    return self.uglySide.call(
        'ritual_get_24QOpcUaBinaryDataEncoding8m_offset',
    )

  def offset(self) -> int:
    """
    Calls Qt's 'int QOpcUaBinaryDataEncoding::offset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuabinarydataencoding.html#offset
    """
    #  int QOpcUaBinaryDataEncoding::offset() const
    return self.uglySide.call(
        'ritual_ZNK24QOpcUaBinaryDataEncoding6offsetEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_data.SET
  def _setM_data(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray * QOpcUaBinaryDataEncoding::m_data'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, (QByteArray, NoneType)):
      raise TypeException('m_data', value, QByteArray, NoneType)
    #  writes the data member QByteArray * QOpcUaBinaryDataEncoding::m_data
    self.uglySide.call(
        'ritual_set_24QOpcUaBinaryDataEncoding6m_data',
        self._addressOf(value),
    )

  @m_offset.SET
  def _setM_offset(self, value: int) -> None:
    """
    Writes Qt's data member 'int QOpcUaBinaryDataEncoding::m_offset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_offset', value, int)
    #  writes the data member int QOpcUaBinaryDataEncoding::m_offset
    self.uglySide.call(
        'ritual_set_24QOpcUaBinaryDataEncoding8m_offset', value,
    )

  @overload(int)
  def setOffset(self, offset: int) -> None:
    """
    Calls Qt's 'void QOpcUaBinaryDataEncoding::setOffset(int offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuabinarydataencoding.html#setOffset

    Parameters
    ----------

    offset : int
      Passed on as it is.
    """
    #  void QOpcUaBinaryDataEncoding::setOffset(int offset)
    self.uglySide.call(
        'ritual_ZN24QOpcUaBinaryDataEncoding9setOffsetEi', offset,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpcUaBinaryDataEncoding:
    """
    Gives a new QOpcUaBinaryDataEncoding made by Qt's copy constructor: a C++
    QOpcUaBinaryDataEncoding of its own, which Python owns, holding what this
    one holds.
    """
    return QOpcUaBinaryDataEncoding(self)

  def __deepcopy__(self, memo: dict) -> QOpcUaBinaryDataEncoding:
    """As '__copy__': C++ copies a QOpcUaBinaryDataEncoding whole."""
    return QOpcUaBinaryDataEncoding(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QByteArray)
  @overload(NoneType)
  def __init__(self, buffer: Optional[QByteArray]) -> None:
    """
    Notes what was given, for Qt's
    'QOpcUaBinaryDataEncoding::QOpcUaBinaryDataEncoding(QByteArray *buffer)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuabinarydataencoding.html

    Parameters
    ----------

    buffer : Optional[QByteArray]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QOpcUaBinaryDataEncoding::QOpcUaBinaryDataEncoding(QByteArray *buffer)
    self._noteCreation(QOpcUaBinaryDataEncoding, lambda: Rituals.callFrom(
        'QtOpcUa', 'ritual_ZN24QOpcUaBinaryDataEncodingC1EP10QByteArray',
        self._addressOf(buffer),
    ))

  @overload(QOpcUaExtensionObject)
  def __init__(self, object: QOpcUaExtensionObject) -> None:
    """
    Notes what was given, for Qt's
    'QOpcUaBinaryDataEncoding::QOpcUaBinaryDataEncoding(QOpcUaExtensionObject
    &object)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuabinarydataencoding.html

    Parameters
    ----------

    object : QOpcUaExtensionObject
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QOpcUaBinaryDataEncoding::QOpcUaBinaryDataEncoding(
    #      QOpcUaExtensionObject &object)
    self._noteCreation(QOpcUaBinaryDataEncoding, lambda: Rituals.callFrom(
        'QtOpcUa',
        'ritual_ZN24QOpcUaBinaryDataEncodingC1ER21QOpcUaExtensionObject',
        self._addressOf(object),
    ))

  @overload(THIS)
  def __init__(self, other: QOpcUaBinaryDataEncoding) -> None:
    """
    Notes what was given, for Qt's
    'QOpcUaBinaryDataEncoding::QOpcUaBinaryDataEncoding(const
    QOpcUaBinaryDataEncoding &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuabinarydataencoding.html

    Parameters
    ----------

    other : QOpcUaBinaryDataEncoding
      Passed on as a value: Qt reads the C++ QOpcUaBinaryDataEncoding, which
      stays Python's own.
    """
    #  QOpcUaBinaryDataEncoding::QOpcUaBinaryDataEncoding(const
    #      QOpcUaBinaryDataEncoding &other)
    self._noteCreation(QOpcUaBinaryDataEncoding, lambda: Rituals.callFrom(
        'QtOpcUa', 'ritual_ZN24QOpcUaBinaryDataEncodingC1ERKS_',
        self._valueOf(other),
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

  def truncateBufferToOffset(self) -> None:
    """
    Calls Qt's 'void QOpcUaBinaryDataEncoding::truncateBufferToOffset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuabinarydataencoding.html
    """
    #  void QOpcUaBinaryDataEncoding::truncateBufferToOffset()
    self.uglySide.call(
        'ritual_ZN24QOpcUaBinaryDataEncoding22truncateBufferToOffsetEv',
    )

  @overload(int)
  def enoughData(self, requiredSize: int) -> bool:
    """
    Calls Qt's 'bool QOpcUaBinaryDataEncoding::enoughData(int requiredSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuabinarydataencoding.html#enoughData

    Parameters
    ----------

    requiredSize : int
      Passed on as it is.
    """
    #  bool QOpcUaBinaryDataEncoding::enoughData(int requiredSize)
    return self.uglySide.call(
        'ritual_ZN24QOpcUaBinaryDataEncoding10enoughDataEi', requiredSize,
    )

  @overload(object)
  @overload(object, object)
  def decode(self, cls: Any, overlay: Any = None) -> Tuple[Any, bool]:
    """
    Decodes one value of a type from the data buffer, at the offset, and
    moves the offset past it, as Qt's template 'T
    QOpcUaBinaryDataEncoding::decode<T, OVERLAY>(bool &success)' does. The
    type C++ writes in angle brackets is an argument:
    'decode<quint16>(success)' is 'decode(quint16)', and 'decode<QString,
    QOpcUa::Types::NodeId>(success)' is 'decode(str,
    QOpcUa.Types.NodeId)'. Qt only writes 'success' and never reads it, so
    Python hands none in and is given it back after the value. Written by
    hand, on the ritual of Qt's template for the type.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuabinarydataencoding.html#decode

    Parameters
    ----------

    cls : Any
      The type to decode; see '_findCoding' for each: bool; int, C++'s
      'int', and float, C++'s 'double'; one of cutienator's sized
      numbers, as 'quint16'; the name Qt writes a number by, as 'qint8' or
      'float'; str, Qt's QString; bytes or QByteArray; QUuid; QDateTime;
      QOpcUa.UaStatusCode; or a class of QtOpcUa Qt has an encoding of, as
      QOpcUaRange.

    overlay : Any
      Qt's 'OVERLAY', a member of QOpcUa.Types. Left out, it is
      'QOpcUa.Types.Undefined', which Qt fills in itself. Qt has one
      other, 'QOpcUa.Types.NodeId', for str alone: the text of a node id.

    Returns
    -------

    Tuple[Any, bool]
      The value, then what Qt left in 'success'. The value is of 'cls': a
      number named by its name is an int or a float, a class of Qt is a
      new cute object, which Python owns. Where 'success' is False, the
      value is the empty one Qt gave back, and says nothing.

    Raises
    ------

    TypeError
      Qt's template has no such type, or not with that overlay, which
      C++ refuses as the program is compiled. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file.
    import ctypes

    key, crossing, made = self._findCoding('decode', cls, overlay)
    ritual, told = self._findCodingRitual('decode', key, crossing)
    success = ctypes.c_bool()
    #  T QOpcUaBinaryDataEncoding::decode<T, OVERLAY>(bool &success)
    given = self.uglySide.call(ritual, *told, ctypes.addressof(success))
    if crossing in ('object', 'bytes'):
      if given is None:
        infoSpec = """The ritual '%s' knows no type '%s'."""
        raise LookupError(infoSpec % (ritual, key))
      if crossing == 'bytes':
        from ..QtCore import QByteArray
        return bytes(QByteArray._cuteOwning(given)), success.value
      return made._cuteOwning(given), success.value
    if crossing in ('whole', 'code'):
      return made(given), success.value
    return given, success.value

  @overload(object)
  @overload(object, object)
  def decodeArray(self, cls: Any, overlay: Any = None) -> Tuple[Any, bool]:
    """
    Decodes an array of values of one type from the data buffer, at the
    offset, and moves the offset past it, as Qt's template 'QList<T>
    QOpcUaBinaryDataEncoding::decodeArray<T, OVERLAY>(bool &success)'
    does: the count of the values, then each value as 'decode' reads it.
    The type C++ writes in angle brackets is an argument:
    'decodeArray<quint16>(success)' is 'decodeArray(quint16)'. Written by
    hand, on a ritual written by hand that calls Qt's template for the
    type.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuabinarydataencoding.html#decodeArray

    Parameters
    ----------

    cls : Any
      The type of each value, as 'decode' takes it.

    overlay : Any
      Qt's 'OVERLAY', as 'decode' takes it.

    Returns
    -------

    Tuple[Any, bool]
      A new list of Qt of the values, which Python owns, then what Qt
      left in 'success'. The list is of the specialization Qt gives:
      'QList['quint16']' for quint16, 'QList[int]' for int,
      'QList[float]' for float, 'QStringList' for str, 'QByteArrayList'
      for bytes and QByteArray, 'QList[QOpcUaQualifiedName]' for
      QOpcUaQualifiedName. Where 'success' is False it is empty.

    Raises
    ------

    TypeError
      Qt's template has no such type, or not with that overlay. Nothing
      reaches C++ then.

    NotImplementedError
      cutienator has no list of Qt of the type yet, as of QUuid or
      QOpcUaRange; see '_findCodingList'. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file.
    import ctypes

    key, crossing, made = self._findCoding('decodeArray', cls, overlay)
    kind = self._findCodingList('decodeArray', key, crossing, made)
    ritual = 'ritual_cute_opc_ua_decode_array'
    success = ctypes.c_bool()
    #  QList<T> QOpcUaBinaryDataEncoding::decodeArray<T, OVERLAY>(
    #      bool &success)
    address = self.uglySide.call(
        ritual, key.encode(), ctypes.addressof(success))
    if address is None:
      infoSpec = """The ritual '%s' knows no type '%s'."""
      raise LookupError(infoSpec % (ritual, key))
    return kind._cuteOwning(address), success.value

  @overload(object, object)
  @overload(object, object, object)
  def decodeValueArrayOrScalar(
      self,
      isArray: Any,
      cls: Any,
      overlay: Any = None,
  ) -> Tuple[Any, bool]:
    """
    Decodes an array of values of one type, or one value of it, into a
    QVariant, as Qt's template 'QVariant
    QOpcUaBinaryDataEncoding::decodeValueArrayOrScalar<T, OVERLAY>(bool
    isArray, bool &success)' does, its own inner step where it decodes a
    QOpcUaVariant: what 'decodeArray' gives for an array and what 'decode'
    gives for one value, in a QVariant. The type C++ writes in angle
    brackets is an argument, after 'isArray':
    'decodeValueArrayOrScalar<quint16>(true, success)' is
    'decodeValueArrayOrScalar(True, quint16)'. Written by hand, on a
    ritual that calls Qt's template for the type: for int, float, bool
    and str those of 2026-11-25, for every other type one written by
    hand.

    Qt's own words: https://doc.qt.io/qt-6/qopcuabinarydataencoding.html

    Parameters
    ----------

    isArray : Any
      A bool: True for an array, False for one value.

    cls : Any
      The type of the value, or of each value of the array, as 'decode'
      takes it.

    overlay : Any
      Qt's 'OVERLAY', as 'decode' takes it.

    Returns
    -------

    Tuple[Any, bool]
      A new cute QVariant around the copy Qt gave back, which Python
      owns, then what Qt left in 'success'. The QVariant holds a value of
      the type of C++, or a QList of it; no list of cutienator is needed.

    Raises
    ------

    TypeException
      'isArray' is no bool.

    TypeError
      Qt's template has no such type, or not with that overlay. Nothing
      reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file.
    import ctypes

    from ..QtCore import QVariant
    if not isinstance(isArray, bool):
      raise TypeException('isArray', isArray, bool)
    key, _, _ = self._findCoding('decodeValueArrayOrScalar', cls, overlay)
    success = ctypes.c_bool()
    where = ctypes.addressof(success)
    #  The rituals of 2026-11-25, by the letter C++ has for the type.
    letters = {'qint32': 'i', 'double': 'd', 'bool': 'b',
               'QString': '7QString'}
    #  QVariant QOpcUaBinaryDataEncoding::decodeValueArrayOrScalar<T,
    #      OVERLAY>(bool isArray, bool &success)
    if key in letters:
      address = self.uglySide.call(
          'ritual_ZN24QOpcUaBinaryDataEncoding24decodeValueArrayOrScalarI'
          '%sLN6QOpcUa5TypesE4294967295EEE8QVariantbRb' % letters[key],
          isArray, where)
    else:
      ritual = 'ritual_cute_opc_ua_decode_value_array_or_scalar'
      address = self.uglySide.call(ritual, key.encode(), isArray, where)
      if address is None:
        infoSpec = """The ritual '%s' knows no type '%s'."""
        raise LookupError(infoSpec % (ritual, key))
    return QVariant._cuteOwning(address), success.value

  @overload(object)
  @overload(object, object)
  @overload(object, object, object)
  def encode(self, src: Any, cls: Any = None, overlay: Any = None) -> bool:
    """
    Encodes one value and adds it to the end of the data buffer, as Qt's
    template 'bool QOpcUaBinaryDataEncoding::encode<T, OVERLAY>(const T
    &src)' does. Written by hand, on the ritual of Qt's template for the
    type.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuabinarydataencoding.html#encode

    The type
    --------

    - 'encode(src)': the type is that of the value given, as C++ takes it
      from the argument: a bool is C++'s 'bool', an int its 'int', a
      float its 'double', a str Qt's QString, bytes Qt's QByteArray; one
      of cutienator's sized numbers says its size, as 'encode(quint16(
      5))'; a cute object is its cute class, a member of
      QOpcUa.UaStatusCode that enum.
    - 'encode(src, cls)': the type C++ writes in angle brackets comes
      after the value: 'encode<quint16>(5)' is 'encode(5, quint16)', and
      'encode<float>(1.5)', for which cutienator has no class, is
      'encode(1.5, 'float')'.
    - 'encode(src, cls, overlay)': Qt's 'OVERLAY' last: 'encode<QString,
      QOpcUa::Types::NodeId>(id)' is 'encode(id, str,
      QOpcUa.Types.NodeId)'.

    Parameters
    ----------

    src : Any
      The value. With 'cls', a value of that type: for a whole number an
      int or a sized number that fits, for a number with a fraction a
      float or an int.

    cls : Any
      The type, as 'decode' takes it. Left out, the type of 'src'.

    overlay : Any
      Qt's 'OVERLAY', as 'decode' takes it.

    Returns
    -------

    bool
      What Qt gave back: False where it could not encode, as with no
      data buffer.

    Raises
    ------

    TypeError
      Qt's template has no such type, or not with that overlay, which
      C++ refuses as the program is compiled; or 'src' is no value of
      'cls', a float for a whole number among them, also a whole one as
      5.0, and a bool for a number. Nothing reaches C++ then.

    OverflowError
      A whole number is too large for the type of C++, as 256 for a
      quint8 or 2 ** 31 for an int; or a float for C++'s 'float'.
    """
    key, crossing, made = self._findCoding('encode', cls, overlay, src)
    #  'kept' holds what Qt reads by its address until the ritual has run.
    handed, kept = self._fitCodingValue('encode', key, crossing, made, src)
    ritual, told = self._findCodingRitual('encode', key, crossing)
    #  bool QOpcUaBinaryDataEncoding::encode<T, OVERLAY>(const T &src)
    done = self.uglySide.call(ritual, *told, handed)
    if done < 0:
      infoSpec = """The ritual '%s' knows no type '%s'."""
      raise LookupError(infoSpec % (ritual, key))
    return True if done else False

  @overload(object)
  @overload(object, object)
  @overload(object, object, object)
  def encodeArray(
      self,
      src: Any,
      cls: Any = None,
      overlay: Any = None,
  ) -> bool:
    """
    Encodes an array of values of one type and adds it to the end of the
    data buffer, as Qt's template 'bool
    QOpcUaBinaryDataEncoding::encodeArray<T, OVERLAY>(const QList<T>
    &src)' does: the count of the values, then each value as 'encode'
    writes it. Written by hand, on a ritual written by hand that calls
    Qt's template for the type.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuabinarydataencoding.html#encodeArray

    The type
    --------

    - 'encodeArray(src)', with a list of Qt: the type is the one the
      list holds, as C++ takes it from the argument:
      'encodeArray(QList['quint16']([1, 2]))'.
    - 'encodeArray(src, cls)': the type C++ writes in angle brackets
      comes after the list, as 'encode' takes it. A list or tuple of
      Python is then taken as well, and the list of Qt is made of it:
      'encodeArray([1, 2], quint16)'.
    - 'encodeArray(src, cls, overlay)': Qt's 'OVERLAY' last, as 'encode'
      takes it.

    Parameters
    ----------

    src : Any
      The list of Qt of the type, as 'decodeArray' gives it; with 'cls',
      a list or tuple of Python too, each element a value of the type as
      'encode' takes it.

    cls : Any
      The type of each value, as 'decode' takes it. Left out, the type
      the list of Qt holds.

    overlay : Any
      Qt's 'OVERLAY', as 'decode' takes it.

    Returns
    -------

    bool
      What Qt gave back: False where it could not encode.

    Raises
    ------

    TypeError
      Qt's template has no such type, or not with that overlay; 'src' is
      no list of that type; or 'src' is a list of Python and no type is
      given. Nothing reaches C++ then.

    OverflowError
      A whole number of a list of Python is too large for the type of
      C++.

    NotImplementedError
      cutienator has no list of Qt of the type yet, as of QUuid or
      QOpcUaRange; see '_findCodingList'. Nothing reaches C++ then.
    """
    from ..QtCore import QList
    if cls is None:
      #  The type the list of Qt holds: a number by the name Qt writes
      #  it by, anything else by the class the list says it holds.
      held = getattr(type(src), '__element_class__', None)
      if not isinstance(src, QList) or held is None:
        infoSpec = """Qt's 'QOpcUaBinaryDataEncoding::encodeArray' takes
        its type from a list of Qt, as QList['quint16']([1, 2]), not
        from a '%s': say the type after it, as 'encodeArray([1, 2],
        quint16)'."""
        info = infoSpec % type(src).__name__
        raise TypeError(' '.join(info.split()))
      cls = held
      if type(src).__element_crossing__ == 'number':
        cls = bool if isinstance(src, QList['bool']) else None
        for name in ('qint8', 'quint8', 'qint16', 'quint16', 'qint32',
                     'quint32', 'qint64', 'quint64', 'float', 'double'):
          if isinstance(src, QList[name]):
            cls = name
        if cls is None:
          infoSpec = """Qt's 'QOpcUaBinaryDataEncoding::encodeArray' has
          no encoding of what a '%s' holds."""
          info = infoSpec % type(src).__name__
          raise TypeError(' '.join(info.split()))
    key, crossing, made = self._findCoding('encodeArray', cls, overlay)
    kind = self._findCodingList('encodeArray', key, crossing, made)
    if isinstance(src, (list, tuple)):
      #  Each element as 'encode' takes one, so a number that does not
      #  fit is refused here; then the list of Qt made of them.
      elements = []
      for each in src:
        handed, kept = self._fitCodingValue(
            'encodeArray', key, crossing, made, each)
        elements.append(handed if kept is None else kept)
      src = kind(elements)
    if not isinstance(src, kind):
      infoSpec = """Qt's 'QOpcUaBinaryDataEncoding::encodeArray' takes a
      '%s' for the type '%s', or a list or tuple of Python, not a
      '%s'."""
      info = infoSpec % (kind.__name__, key, type(src).__name__)
      raise TypeError(' '.join(info.split()))
    ritual = 'ritual_cute_opc_ua_encode_array'
    #  bool QOpcUaBinaryDataEncoding::encodeArray<T, OVERLAY>(
    #      const QList<T> &src)
    done = self.uglySide.call(ritual, key.encode(), self._valueOf(src))
    if done < 0:
      infoSpec = """The ritual '%s' knows no type '%s'."""
      raise LookupError(infoSpec % (ritual, key))
    return True if done else False

  @overload(object, object)
  @overload(object, object, object)
  def encodeValueArrayOrScalar(
      self,
      var: Any,
      cls: Any,
      overlay: Any = None,
  ) -> bool:
    """
    Encodes what a QOpcUaVariant holds, an array of values of one type or
    one value of it, and adds it to the end of the data buffer, as Qt's
    template 'bool QOpcUaBinaryDataEncoding::encodeValueArrayOrScalar<T,
    OVERLAY>(const QOpcUaVariant &var)' does, its own inner step where it
    encodes a QOpcUaVariant: Qt reads the QVariant in 'var' as a QList of
    the type where 'var' says it is an array, and as one value of the
    type where not, converting as QVariant does, and encodes that as
    'encodeArray' or 'encode' does. The type C++ writes in angle brackets
    is an argument, after 'var': 'encodeValueArrayOrScalar<quint16>(var)'
    is 'encodeValueArrayOrScalar(var, quint16)'. Written by hand, on a
    ritual that calls Qt's template for the type: for int, float, bool
    and str those of 2026-11-25, for every other type one written by
    hand.

    Qt's own words: https://doc.qt.io/qt-6/qopcuabinarydataencoding.html

    Parameters
    ----------

    var : Any
      A QOpcUaVariant. Qt reads it, and it stays Python's own.

    cls : Any
      The type Qt reads the value as, as 'decode' takes it.

    overlay : Any
      Qt's 'OVERLAY', as 'decode' takes it.

    Returns
    -------

    bool
      What Qt gave back: False where it could not encode.

    Raises
    ------

    TypeException
      'var' is no QOpcUaVariant.

    TypeError
      Qt's template has no such type, or not with that overlay. Nothing
      reaches C++ then.
    """
    from . import QOpcUaVariant
    if not isinstance(var, QOpcUaVariant):
      raise TypeException('var', var, QOpcUaVariant)
    key, _, _ = self._findCoding('encodeValueArrayOrScalar', cls, overlay)
    #  The rituals of 2026-11-25, by the letter C++ has for the type.
    letters = {'qint32': 'i', 'double': 'd', 'bool': 'b',
               'QString': '7QString'}
    #  bool QOpcUaBinaryDataEncoding::encodeValueArrayOrScalar<T,
    #      OVERLAY>(const QOpcUaVariant &var)
    if key in letters:
      return self.uglySide.call(
          'ritual_ZN24QOpcUaBinaryDataEncoding24encodeValueArrayOrScalarI'
          '%sLN6QOpcUa5TypesE4294967295EEEbRK13QOpcUaVariant'
          % letters[key], self._valueOf(var))
    ritual = 'ritual_cute_opc_ua_encode_value_array_or_scalar'
    done = self.uglySide.call(ritual, key.encode(), self._valueOf(var))
    if done < 0:
      infoSpec = """The ritual '%s' knows no type '%s'."""
      raise LookupError(infoSpec % (ritual, key))
    return True if done else False

  @overload(object)
  def upperBound(self, cls: Any) -> Any:
    """
    Gives what Qt's template 'T QOpcUaBinaryDataEncoding::upperBound<T>()'
    gives, its own inner step where it checks a size or a number before
    it encodes: 'std::numeric_limits<T>::max()', the largest number a
    type of numbers holds. The type C++ writes in angle brackets is an
    argument, as 'upperBound<qint32>()' is 'upperBound(qint32)'. Written
    by hand. For a number, on the ritual of Qt's template for the type:
    for int, 'qint32', 'quint32' and 'qint64' those of 2026-11-25, for
    every other number one written by hand. C++ compiles it for any
    other type too, and there 'std::numeric_limits' gives 'T()', the
    empty value of the type: so does Python, with no ritual.

    Qt's own words: https://doc.qt.io/qt-6/qopcuabinarydataencoding.html

    Parameters
    ----------

    cls : Any
      A type of numbers, as 'decode' takes it: bool, int, float, one of
      cutienator's sized numbers, or the name Qt writes a number by, as
      'qint8' or 'float'. Or another type of C++: str, Qt's QString;
      bytes, Qt's QByteArray; an enum of cutienator, as
      QOpcUa.UaStatusCode; a cute class, as QOpcUaRange.

    Returns
    -------

    Any
      For a number, the number, of 'cls': an int or a float for a number
      named by its name, True for bool. Else the empty value C++ gives:
      '' for str, b'' for bytes, the member of number 0 of an enum, and a
      new cute object made with no argument of a cute class, which
      Python owns.

    Raises
    ------

    TypeError
      'cls' is no type C++ has, as object or the name 'bool'. Nothing
      reaches C++ then.
    """
    from ..cute import CuteNum
    #  std::numeric_limits<T>::max() is T() for a type of no numbers.
    if cls is str:
      return ''
    if cls is bytes:
      return b''
    if isinstance(cls, type) and issubclass(cls, CuteNum):
      return cls(0)
    if isinstance(cls, type) and issubclass(cls, CuteMixin) and isinstance(
        getattr(cls, '__qt_class__', None), str):
      return cls()
    key, crossing, made = self._findCoding('upperBound', cls, None)
    #  The rituals of 2026-11-25, by the letter C++ has for the type.
    letters = {'qint32': 'i', 'quint32': 'j', 'qint64': 'x'}
    ritual = 'ritual_cute_opc_ua_upper_bound_%s' % key
    if key in letters:
      ritual = ('ritual_ZN24QOpcUaBinaryDataEncoding10upperBoundI%sEET_v'
                % letters[key])
    #  T QOpcUaBinaryDataEncoding::upperBound<T>()
    return made(self.uglySide.call(ritual))

  @staticmethod
  def _findCoding(
      taker: str,
      cls: Any,
      overlay: Any,
      src: Any = None,
  ) -> Tuple[str, str, Any]:
    """
    Gives what the functions written by hand need to know of one type
    Qt's templates of the class are called with. Written by hand, for
    'decode', 'encode' and the others; 'taker' names the one asking, for
    what is said where the type is refused.

    The types
    ---------

    Those of Qt's own table in its words of the class, and no other:

    - bool, C++'s 'bool'.
    - int, C++'s 'int', which is 'qint32'; float, C++'s 'double'.
    - One of cutienator's sized numbers of 'cutienator.cute': 'quint8',
      'qint16', 'quint16', 'qint32', 'quint32', 'qint64', 'quint64'.
    - The name Qt writes a number by, a str, as a list of Qt is named by
      it ('QList['float']'): one of 'qint8', 'quint8', 'qint16',
      'quint16', 'qint32', 'quint32', 'qint64', 'quint64', 'float',
      'double'. It is the only way to say 'qint8' and C++'s 'float',
      which cutienator has no class for.
    - str, Qt's QString, also with the overlay 'QOpcUa.Types.NodeId'.
    - bytes and QByteArray, both Qt's QByteArray.
    - QUuid, QDateTime, and the enum QOpcUa.UaStatusCode.
    - The cute classes QOpcUaQualifiedName, QOpcUaLocalizedText,
      QOpcUaEUInformation, QOpcUaRange, QOpcUaComplexNumber,
      QOpcUaDoubleComplexNumber, QOpcUaAxisInformation, QOpcUaXValue,
      QOpcUaExpandedNodeId, QOpcUaExtensionObject, QOpcUaArgument,
      QOpcUaApplicationRecordDataType, QOpcUaStructureField,
      QOpcUaStructureDefinition, QOpcUaEnumField, QOpcUaEnumDefinition,
      QOpcUaDiagnosticInfo, QOpcUaVariant and QOpcUaDataValue.

    Parameters
    ----------

    taker : str
      The function asking, as 'decode'.

    cls : Any
      The type, one of the above. None for the type of 'src'.

    overlay : Any
      Qt's 'OVERLAY', a member of QOpcUa.Types; None for
      'QOpcUa.Types.Undefined', as Qt fills it in.

    src : Any
      With no 'cls', the value whose type is meant: the nearest class of
      it that is one of the above, so True is a bool and not an int.

    Returns
    -------

    Tuple[str, str, Any]
      The type as C++ writes it between the angle brackets, as 'quint8',
      'QOpcUaRange' or 'QString, QOpcUa::Types::NodeId', which a ritual
      serving several types is told. How a value of it crosses to C++:
      'bool', 'whole', 'fraction', 'text', 'bytes', 'object' or 'code'.
      And the class of Python a value Qt gives back is made of.

    Raises
    ------

    TypeError
      Qt's templates take no such type, or not with that overlay: C++
      refuses both as the program is compiled.
    """
    from ..cute import CuteNumber
    from . import QOpcUa
    wholes = ('qint8', 'quint8', 'qint16', 'quint16', 'qint32', 'quint32',
              'qint64', 'quint64')
    #  The sized numbers of cutienator, by the name Qt's meta-types give
    #  the type of C++.
    sized = {'uchar': 'quint8', 'short': 'qint16', 'ushort': 'quint16',
             'int': 'qint32', 'uint': 'quint32', 'qlonglong': 'qint64',
             'qulonglong': 'quint64'}
    #  The classes Qt has an encoding of, each with its part of Qt.
    objects = {name: 'QtOpcUa' for name in (
        'QOpcUaQualifiedName', 'QOpcUaLocalizedText', 'QOpcUaEUInformation',
        'QOpcUaRange', 'QOpcUaComplexNumber', 'QOpcUaDoubleComplexNumber',
        'QOpcUaAxisInformation', 'QOpcUaXValue', 'QOpcUaExpandedNodeId',
        'QOpcUaExtensionObject', 'QOpcUaArgument',
        'QOpcUaApplicationRecordDataType', 'QOpcUaStructureField',
        'QOpcUaStructureDefinition', 'QOpcUaEnumField',
        'QOpcUaEnumDefinition', 'QOpcUaDiagnosticInfo', 'QOpcUaVariant',
        'QOpcUaDataValue')}
    objects.update(QByteArray='QtCore', QUuid='QtCore', QDateTime='QtCore')

    def find(one: Any) -> Any:
      """Gives the three things of one type, or None for a type Qt has
      no encoding of."""
      if isinstance(one, str):
        if one in wholes:
          return one, 'whole', int
        if one in ('float', 'double'):
          return one, 'fraction', float
        return None
      if not isinstance(one, type):
        return None
      plain = {bool: ('bool', 'bool'), int: ('qint32', 'whole'),
               float: ('double', 'fraction'), str: ('QString', 'text'),
               bytes: ('QByteArray', 'bytes')}
      if one in plain:
        return plain[one] + (one,)
      if issubclass(one, CuteNumber):
        if one.__qt_type__ not in sized:
          return None
        return sized[one.__qt_type__], 'whole', one
      if one is QOpcUa.UaStatusCode:
        return 'QOpcUa::UaStatusCode', 'code', one
      qtClass = vars(one).get('__qt_class__', None)
      if not isinstance(qtClass, str) or qtClass not in objects:
        return None
      if not issubclass(one, CuteMixin):
        return None
      if one._getPartName() != objects[qtClass]:
        return None
      return qtClass, 'object', one

    found = None
    for one in (cls,) if cls is not None else type(src).__mro__:
      found = find(one)
      if found is not None:
        break
    if found is None:
      given = type(src) if cls is None else cls
      infoSpec = """Qt's 'QOpcUaBinaryDataEncoding::%s' has no encoding of
      %r. It takes bool, int (C++'s 'int'), float (C++'s 'double'), str,
      bytes, a sized number of cutienator.cute, as quint16, the name Qt
      writes a number by, as 'qint8' or 'float', QUuid, QDateTime,
      QOpcUa.UaStatusCode, and the classes of QtOpcUa Qt has an encoding
      of, as QOpcUaRange."""
      raise TypeError(' '.join((infoSpec % (taker, given)).split()))
    key, crossing, made = found
    if overlay is None:
      return key, crossing, made
    if not isinstance(overlay, QOpcUa.Types):
      infoSpec = """Qt's 'QOpcUaBinaryDataEncoding::%s' takes a member of
      QOpcUa.Types for its overlay, not a '%s'."""
      info = infoSpec % (taker, type(overlay).__name__)
      raise TypeError(' '.join(info.split()))
    if overlay.value == QOpcUa.Types.Undefined.value:
      return key, crossing, made
    if overlay.value != QOpcUa.Types.NodeId.value or key != 'QString':
      infoSpec = """Qt's 'QOpcUaBinaryDataEncoding::%s' has one overlay
      other than QOpcUa.Types.Undefined: QOpcUa.Types.NodeId, for str
      alone. It has none for '%s' with %s."""
      info = infoSpec % (taker, key, overlay)
      raise TypeError(' '.join(info.split()))
    return 'QString, QOpcUa::Types::NodeId', crossing, made

  @staticmethod
  def _findCodingList(
      taker: str,
      key: str,
      crossing: str,
      made: Any,
  ) -> type:
    """
    Gives the class of the lists of Qt of one type, as 'QList['quint16']'
    for 'quint16', which Qt's 'decodeArray' gives and its 'encodeArray'
    takes: the three things '_findCoding' gave of the type say which.
    Written by hand; 'taker' names the function asking.

    Raises
    ------

    NotImplementedError
      cutienator has no list of Qt of the type. It has one for each
      number, for text, for QByteArray, and for a class of which a
      function of Qt takes or gives a list elsewhere, as
      QOpcUaQualifiedName and QOpcUaDataValue: the rituals of such a list
      are written with the class it holds. Of the other types, as QUuid,
      QDateTime, QOpcUa.UaStatusCode and QOpcUaRange, no rituals of a
      list are written yet, so 'QList[QUuid]' is no class, and an array
      of them can be neither given nor taken.
    """
    from ..QtCore import QByteArray, QList
    try:
      if crossing == 'text':
        return QList[str]
      if key == 'QByteArray':
        return QList[QByteArray]
      if crossing in ('object', 'code'):
        return QList[made]
      return QList[key]
    except TypeError:
      infoSpec = """'QOpcUaBinaryDataEncoding.%s' gives and takes an array
      as a list of Qt, and cutienator has no list of Qt of '%s' yet: the
      rituals of 'QList<%s>' are not written."""
      info = infoSpec % (taker, key, key)
      raise NotImplementedError(' '.join(info.split())) from None

  @staticmethod
  def _findCodingRitual(
      step: str,
      key: str,
      crossing: str,
  ) -> Tuple[str, tuple]:
    """
    Gives the ritual of Qt's 'decode' or 'encode', as 'step' names it, for
    one type, by what '_findCoding' gave of the type, and what the ritual
    takes before anything else: the type, for the ritual that serves
    every class, and nothing for a ritual of one type. Written by hand.
    The rituals of 2026-11-25 serve bool, int, float, str and QByteArray;
    those written by hand on 2026-12-06 every other type.
    """
    #  The rituals of 2026-11-25, by the letter C++ has for the type.
    letters = {'bool': 'b', 'qint32': 'i', 'double': 'd',
               'QString': '7QString', 'QByteArray': '10QByteArray'}
    if key in letters and step == 'decode':
      return ('ritual_ZN24QOpcUaBinaryDataEncoding6decodeI%sLN6QOpcUa5Types'
              'E4294967295EEET_Rb' % letters[key]), ()
    if key in letters:
      return ('ritual_ZN24QOpcUaBinaryDataEncoding6encodeI%sLN6QOpcUa5Types'
              'E4294967295EEEbRKT_' % letters[key]), ()
    if crossing == 'object':
      return 'ritual_cute_opc_ua_%s_object' % step, (key.encode(),)
    if crossing == 'code':
      return 'ritual_cute_opc_ua_%s_status_code' % step, ()
    if crossing == 'text':
      return 'ritual_cute_opc_ua_%s_node_id' % step, ()
    return 'ritual_cute_opc_ua_%s_%s' % (step, key), ()

  @staticmethod
  def _fitCodingValue(
      taker: str,
      key: str,
      crossing: str,
      made: Any,
      src: Any,
  ) -> Tuple[Any, Any]:
    """
    Gives what a ritual of Qt's 'encode' takes in the place of one value
    of a type, by what '_findCoding' gave of the type, and what the
    caller keeps until the ritual has run: the object Qt reads by its
    address, or None. Written by hand; 'taker' names the function
    asking.

    What is a value of a type
    -------------------------

    - Of a whole number: an int or a sized number, where the type of
      C++ holds it. A member of an enum is none: give its number, as
      'member.value'. Nor is a bool, as an int is no bool below.
    - Of a number with a fraction: a float or an int, and no bool.
    - Of bool: a bool. Of text: a str.
    - Of QByteArray: bytes or a QByteArray.
    - Of a class or of QOpcUa.UaStatusCode: an object or member of it.

    Raises
    ------

    TypeError
      'src' is no value of the type.

    OverflowError
      'src' is a whole number the type of C++ does not hold, or a float
      C++'s 'float' does not.
    """
    infoSpec = """Qt's 'QOpcUaBinaryDataEncoding::%s' encodes a '%s' here,
    and a '%s' is no value of it."""
    info = infoSpec % (taker, key, type(src).__name__)
    refusal = TypeError(' '.join(info.split()))
    if crossing == 'whole':
      #  A member of an enum is no int, and is refused: it is only itself.
      #  A bool is a bool, as 1 is no bool.
      if not isinstance(src, int) or isinstance(src, bool):
        raise refusal
      number = int(src)
      signed = key.startswith('qint')
      bits = int(key[4:] if signed else key[5:])
      least = -2 ** (bits - 1) if signed else 0
      most = 2 ** (bits - 1) - 1 if signed else 2 ** bits - 1
      if not least <= number <= most:
        infoSpec = """A '%s' holds %d to %d, not %d."""
        raise OverflowError(infoSpec % (key, least, most, number))
      return number, None
    if crossing == 'fraction':
      if not isinstance(src, (int, float)) or isinstance(src, bool):
        raise refusal
      number = float(src)
      #  The largest number C++'s 'float' holds; infinity stays itself.
      if key == 'float' and 3.4028234663852886e+38 < abs(number) < (
          float('inf')):
        infoSpec = """A 'float' of C++ holds no number as large as %r."""
        raise OverflowError(infoSpec % (number,))
      return number, None
    if crossing == 'bool':
      if not isinstance(src, bool):
        raise refusal
      return src, None
    if crossing == 'text':
      if not isinstance(src, str):
        raise refusal
      return src, None
    if crossing == 'code':
      if not isinstance(src, made):
        raise refusal
      return src.value, None
    if key == 'QByteArray':
      from ..QtCore import QByteArray
      if isinstance(src, bytes):
        src = QByteArray(src)
      made = QByteArray
    if not isinstance(src, made):
      raise refusal
    return CuteMixin._valueOf(src), src
