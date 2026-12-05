"""
QOpcUaBinaryDataEncoding binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpcUa/qopcuabinarydataencoding.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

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
  Python can call so far, 4 names in all: 'offset', 'setOffset',
  'truncateBufferToOffset', 'enoughData'. It can be made from Python, in 3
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

  7 of the 15 functions Qt declares: 7 a template.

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
  - Each name of Qt's QOpcUaBinaryDataEncoding that has no cute function yet,
    'decode', 'decodeArray', 'decodeValueArrayOrScalar', 'encode',
    'encodeArray', 'encodeValueArrayOrScalar', 'upperBound', holds a function
    that raises 'NotImplementedError', and its docstring says why.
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

  @staticmethod
  def decode(*__, **_) -> Never:
    """
    Qt's 'QOpcUaBinaryDataEncoding::decode': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QOpcUaBinaryDataEncoding.decode' has no cute function yet. Qt's "
        "'QOpcUaBinaryDataEncoding::decode': a template: a pattern and no "
        "single function.")

  @staticmethod
  def decodeArray(*__, **_) -> Never:
    """
    Qt's 'QOpcUaBinaryDataEncoding::decodeArray': a template: a pattern and
    no single function.
    """
    raise NotImplementedError(
        "'QOpcUaBinaryDataEncoding.decodeArray' has no cute function yet. "
        "Qt's 'QOpcUaBinaryDataEncoding::decodeArray': a template: a "
        "pattern and no single function.")

  @staticmethod
  def decodeValueArrayOrScalar(*__, **_) -> Never:
    """
    Qt's 'QOpcUaBinaryDataEncoding::decodeValueArrayOrScalar': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'QOpcUaBinaryDataEncoding.decodeValueArrayOrScalar' has no cute "
        "function yet. Qt's "
        "'QOpcUaBinaryDataEncoding::decodeValueArrayOrScalar': a template: "
        "a pattern and no single function.")

  @staticmethod
  def encode(*__, **_) -> Never:
    """
    Qt's 'QOpcUaBinaryDataEncoding::encode': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QOpcUaBinaryDataEncoding.encode' has no cute function yet. Qt's "
        "'QOpcUaBinaryDataEncoding::encode': a template: a pattern and no "
        "single function.")

  @staticmethod
  def encodeArray(*__, **_) -> Never:
    """
    Qt's 'QOpcUaBinaryDataEncoding::encodeArray': a template: a pattern and
    no single function.
    """
    raise NotImplementedError(
        "'QOpcUaBinaryDataEncoding.encodeArray' has no cute function yet. "
        "Qt's 'QOpcUaBinaryDataEncoding::encodeArray': a template: a "
        "pattern and no single function.")

  @staticmethod
  def encodeValueArrayOrScalar(*__, **_) -> Never:
    """
    Qt's 'QOpcUaBinaryDataEncoding::encodeValueArrayOrScalar': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'QOpcUaBinaryDataEncoding.encodeValueArrayOrScalar' has no cute "
        "function yet. Qt's "
        "'QOpcUaBinaryDataEncoding::encodeValueArrayOrScalar': a template: "
        "a pattern and no single function.")

  @staticmethod
  def upperBound(*__, **_) -> Never:
    """
    Qt's 'QOpcUaBinaryDataEncoding::upperBound': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QOpcUaBinaryDataEncoding.upperBound' has no cute function yet. "
        "Qt's 'QOpcUaBinaryDataEncoding::upperBound': a template: a pattern "
        "and no single function.")
