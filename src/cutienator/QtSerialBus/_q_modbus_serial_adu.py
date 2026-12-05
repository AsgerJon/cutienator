"""
QModbusSerialAdu binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSerialBus/6.12.0/QtSerialBus/private/qmodbusadu_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QModbusSerialAdu to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtCore import QByteArray
  from . import QModbusPdu
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QModbusPdu = WAIT['QModbusPdu']


class QModbusSerialAdu(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QModbusSerialAdu: a plain Python object standing in
  front of one C++ QModbusSerialAdu.

  C++ hands a QModbusSerialAdu around as a copy, so every C++
  QModbusSerialAdu behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QModbusSerialAdu that has a ritual and that Python
  can call so far, 11 names in all: 'size', 'data', 'rawSize', 'rawData',
  'serverAddress', 'pdu', 'matchingChecksum', 'calculateLRC', 'calculateCRC',
  'create', 'crc_reflect'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QModbusSerialAdu that Python can read
  are attributes, 3 in all: 'm_type', 'm_data', 'm_rawData'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QModbusSerialAdu::~QModbusSerialAdu()': the destructor: Python
    removes its C++ QModbusSerialAdu by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 15 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QModbusSerialAdu is created at the first use, not by
    'QModbusSerialAdu(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QModbusSerialAdu back gives a copy the ritual made
    for Python, in a new cute QModbusSerialAdu.
  - Each name of Qt's QModbusSerialAdu that has no cute function yet,
    'checksum', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QModbusSerialAdu, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum):
    """
    The enum 'QModbusSerialAdu::Type' of Qt, with the 2 names Qt gives in it.
    """

    Ascii = Kee[int](0)
    Rtu = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(bytes)
  def calculateLRC(data: bytes) -> int:
    """
    Calls Qt's 'quint8 QModbusSerialAdu::calculateLRC(const char *data,
    qint32 len)'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusserialadu.html#calculateLRC

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  quint8 QModbusSerialAdu::calculateLRC(const char *data, qint32 len)
    return Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN16QModbusSerialAdu12calculateLRCEPKci',
        data, len(data),
    )

  @staticmethod
  @overload(bytes)
  def calculateCRC(data: bytes) -> int:
    """
    Calls Qt's 'quint16 QModbusSerialAdu::calculateCRC(const char *data,
    qint32 len)'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusserialadu.html#calculateCRC

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  quint16 QModbusSerialAdu::calculateCRC(const char *data, qint32 len)
    return Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN16QModbusSerialAdu12calculateCRCEPKci',
        data, len(data),
    )

  @staticmethod
  @overload(Type, int, QModbusPdu, str)
  def create(
      type: Type,
      serverAddress: int,
      pdu: QModbusPdu,
      delimiter: str,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QModbusSerialAdu::create(Type type, int
    serverAddress, const QModbusPdu &pdu, char delimiter)'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusserialadu.html#create

    Parameters
    ----------

    type : Type
      Passed on as its number.

    serverAddress : int
      Passed on as it is.

    pdu : QModbusPdu
      Passed on as a value: Qt reads the C++ QModbusPdu, which stays Python's
      own.

    delimiter : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QModbusSerialAdu::create(Type type, int serverAddress,
    #      const QModbusPdu &pdu, char delimiter)
    address = Rituals.callFrom(
        'QtSerialBus',
        'ritual_ZN16QModbusSerialAdu6createENS_4TypeEiRK10QModbusPduc',
        type.value, serverAddress, CuteMixin._valueOf(pdu),
        delimiter.encode('latin-1'),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(int, int)
  def crc_reflect(data: int, len: int) -> int:
    """
    Calls Qt's 'quint16 QModbusSerialAdu::crc_reflect(quint16 data, qint32
    len)'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusserialadu.html#crc_reflect

    Parameters
    ----------

    data : int
      Passed on as it is.

    len : int
      Passed on as it is.
    """
    #  quint16 QModbusSerialAdu::crc_reflect(quint16 data, qint32 len)
    return Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN16QModbusSerialAdu11crc_reflectEti',
        data, len,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QModbusSerialAdu'

  #  Qt's '~QModbusSerialAdu()'. Naming it makes this a value class: Python
  #  owns every C++ QModbusSerialAdu behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QModbusSerialAduD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QModbusSerialAdu, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_type = Field()
  m_data = Field()
  m_rawData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.GET
  def _getM_type(self) -> Type:
    """
    Reads Qt's data member 'QModbusSerialAdu::Type QModbusSerialAdu::m_type'.
    """
    #  reads the data member Type QModbusSerialAdu::m_type
    return QModbusSerialAdu.Type(self.uglySide.call(
        'ritual_get_16QModbusSerialAdu6m_type',
    ))

  @m_data.GET
  def _getM_data(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QModbusSerialAdu::m_data' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QModbusSerialAdu. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QModbusSerialAdu::m_data
    address = self.uglySide.call('ritual_get_16QModbusSerialAdu6m_data')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_rawData.GET
  def _getM_rawData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QModbusSerialAdu::m_rawData' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QModbusSerialAdu. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QModbusSerialAdu::m_rawData
    address = self.uglySide.call('ritual_get_16QModbusSerialAdu9m_rawData')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  def size(self) -> int:
    """
    Calls Qt's 'int QModbusSerialAdu::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusserialadu.html#size
    """
    #  int QModbusSerialAdu::size() const
    return self.uglySide.call('ritual_ZNK16QModbusSerialAdu4sizeEv')

  def data(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QModbusSerialAdu::data() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusserialadu.html#data

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QModbusSerialAdu::data() const
    address = self.uglySide.call('ritual_ZNK16QModbusSerialAdu4dataEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def rawSize(self) -> int:
    """
    Calls Qt's 'int QModbusSerialAdu::rawSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusserialadu.html#rawSize
    """
    #  int QModbusSerialAdu::rawSize() const
    return self.uglySide.call('ritual_ZNK16QModbusSerialAdu7rawSizeEv')

  def rawData(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QModbusSerialAdu::rawData() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusserialadu.html#rawData

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QModbusSerialAdu::rawData() const
    address = self.uglySide.call('ritual_ZNK16QModbusSerialAdu7rawDataEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def serverAddress(self) -> int:
    """
    Calls Qt's 'int QModbusSerialAdu::serverAddress() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserialadu.html#serverAddress
    """
    #  int QModbusSerialAdu::serverAddress() const
    return self.uglySide.call(
        'ritual_ZNK16QModbusSerialAdu13serverAddressEv',
    )

  def pdu(self) -> QModbusPdu:
    """
    Calls Qt's 'QModbusPdu QModbusSerialAdu::pdu() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusserialadu.html#pdu

    Returns
    -------

    QModbusPdu
      A new cute QModbusPdu around the copy Qt gave back. Python owns it.
    """
    #  QModbusPdu QModbusSerialAdu::pdu() const
    address = self.uglySide.call('ritual_ZNK16QModbusSerialAdu3pduEv')
    from . import QModbusPdu
    return QModbusPdu._cuteOwning(address)

  def matchingChecksum(self) -> bool:
    """
    Calls Qt's 'bool QModbusSerialAdu::matchingChecksum() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserialadu.html#matchingChecksum
    """
    #  bool QModbusSerialAdu::matchingChecksum() const
    return self.uglySide.call(
        'ritual_ZNK16QModbusSerialAdu16matchingChecksumEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.SET
  def _setM_type(self, value: Type) -> None:
    """
    Writes Qt's data member 'QModbusSerialAdu::Type
    QModbusSerialAdu::m_type'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QModbusSerialAdu.Type):
      raise TypeException('m_type', value, QModbusSerialAdu.Type)
    #  writes the data member Type QModbusSerialAdu::m_type
    self.uglySide.call('ritual_set_16QModbusSerialAdu6m_type', value.value)

  @m_data.SET
  def _setM_data(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QModbusSerialAdu::m_data'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_data', value, QByteArray)
    #  writes the data member QByteArray QModbusSerialAdu::m_data
    self.uglySide.call(
        'ritual_set_16QModbusSerialAdu6m_data', self._valueOf(value),
    )

  @m_rawData.SET
  def _setM_rawData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QModbusSerialAdu::m_rawData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_rawData', value, QByteArray)
    #  writes the data member QByteArray QModbusSerialAdu::m_rawData
    self.uglySide.call(
        'ritual_set_16QModbusSerialAdu9m_rawData', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QModbusSerialAdu:
    """
    Gives a new QModbusSerialAdu made by Qt's copy constructor: a C++
    QModbusSerialAdu of its own, which Python owns, holding what this one
    holds.
    """
    return QModbusSerialAdu(self)

  def __deepcopy__(self, memo: dict) -> QModbusSerialAdu:
    """As '__copy__': C++ copies a QModbusSerialAdu whole."""
    return QModbusSerialAdu(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Type, QByteArray)
  def __init__(self, type: Type, data: QByteArray) -> None:
    """
    Notes what was given, for Qt's 'QModbusSerialAdu::QModbusSerialAdu(Type
    type, const QByteArray &data)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserialadu.html#QModbusSerialAdu

    Parameters
    ----------

    type : Type
      Passed on as its number.

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  QModbusSerialAdu::QModbusSerialAdu(Type type, const QByteArray &data)
    self._noteCreation(QModbusSerialAdu, lambda: Rituals.callFrom(
        'QtSerialBus',
        'ritual_ZN16QModbusSerialAduC1ENS_4TypeERK10QByteArray',
        type.value, self._valueOf(data),
    ))

  @overload(THIS)
  def __init__(self, other: QModbusSerialAdu) -> None:
    """
    Notes what was given, for Qt's 'QModbusSerialAdu::QModbusSerialAdu(const
    QModbusSerialAdu &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserialadu.html#QModbusSerialAdu

    Parameters
    ----------

    other : QModbusSerialAdu
      Passed on as a value: Qt reads the C++ QModbusSerialAdu, which stays
      Python's own.
    """
    #  QModbusSerialAdu::QModbusSerialAdu(const QModbusSerialAdu &other)
    self._noteCreation(QModbusSerialAdu, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN16QModbusSerialAduC1ERKS_',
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

  @staticmethod
  def checksum(*__, **_) -> Never:
    """
    Qt's 'QModbusSerialAdu::checksum': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QModbusSerialAdu.checksum' has no cute function yet. Qt's "
        "'QModbusSerialAdu::checksum': a template: a pattern and no single "
        "function.")
