"""
QModbusDataUnit binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSerialBus/qmodbusdataunit.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QList, QMap


class QModbusDataUnit(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QModbusDataUnit: a plain Python object standing in
  front of one C++ QModbusDataUnit.

  C++ hands a QModbusDataUnit around as a copy, so every C++ QModbusDataUnit
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QModbusDataUnit that has a ritual and that Python
  can call so far, 11 names in all: 'registerType', 'setRegisterType',
  'startAddress', 'setStartAddress', 'values', 'setValues', 'valueCount',
  'setValueCount', 'setValue', 'value', 'isValid'. It can be made from
  Python, in 5 ways; see '__init__'. The data members of Qt's QModbusDataUnit
  that Python can read are attributes, 4 in all: 'm_type', 'm_startAddress',
  'm_values', 'm_valueCount'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QModbusDataUnit::~QModbusDataUnit()': the destructor: Python
    removes its C++ QModbusDataUnit by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QModbusDataUnit is created at the first use, not by
    'QModbusDataUnit(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QModbusDataUnit back gives a copy the ritual made for
    Python, in a new cute QModbusDataUnit.
  """

  #  The enums Qt writes inside QModbusDataUnit, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class RegisterType(CuteNum):
    """
    The enum 'QModbusDataUnit::RegisterType' of Qt, with the 5 names Qt gives
    in it.
    """

    Invalid = Kee[int](0)
    DiscreteInputs = Kee[int](1)
    Coils = Kee[int](2)
    InputRegisters = Kee[int](3)
    HoldingRegisters = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QModbusDataUnit'

  #  Qt's '~QModbusDataUnit()'. Naming it makes this a value class: Python
  #  owns every C++ QModbusDataUnit behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QModbusDataUnitD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QModbusDataUnit, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_type = Field()
  m_startAddress = Field()
  m_values = Field()
  m_valueCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.GET
  def _getM_type(self) -> RegisterType:
    """
    Reads Qt's data member 'QModbusDataUnit::RegisterType
    QModbusDataUnit::m_type'.
    """
    #  reads the data member RegisterType QModbusDataUnit::m_type
    return QModbusDataUnit.RegisterType(self.uglySide.call(
        'ritual_get_15QModbusDataUnit6m_type',
    ))

  @m_startAddress.GET
  def _getM_startAddress(self) -> int:
    """
    Reads Qt's data member 'int QModbusDataUnit::m_startAddress'.
    """
    #  reads the data member int QModbusDataUnit::m_startAddress
    return self.uglySide.call('ritual_get_15QModbusDataUnit14m_startAddress')

  @m_values.GET
  def _getM_values(self) -> QList['quint16']:
    """
    Reads Qt's data member 'QList<quint16> QModbusDataUnit::m_values' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QModbusDataUnit. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<quint16> QModbusDataUnit::m_values
    address = self.uglySide.call('ritual_get_15QModbusDataUnit8m_values')
    return QList['quint16']._cuteInside(address, self)

  @m_valueCount.GET
  def _getM_valueCount(self) -> int:
    """
    Reads Qt's data member 'qsizetype QModbusDataUnit::m_valueCount'.
    """
    #  reads the data member qsizetype QModbusDataUnit::m_valueCount
    return self.uglySide.call('ritual_get_15QModbusDataUnit12m_valueCount')

  def registerType(self) -> RegisterType:
    """
    Calls Qt's 'RegisterType QModbusDataUnit::registerType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusdataunit.html#registerType

    Returns
    -------

    RegisterType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'RegisterType(number)'
      gives.
    """
    #  RegisterType QModbusDataUnit::registerType() const
    return QModbusDataUnit.RegisterType(self.uglySide.call(
        'ritual_ZNK15QModbusDataUnit12registerTypeEv',
    ))

  def startAddress(self) -> int:
    """
    Calls Qt's 'int QModbusDataUnit::startAddress() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusdataunit.html#startAddress
    """
    #  int QModbusDataUnit::startAddress() const
    return self.uglySide.call('ritual_ZNK15QModbusDataUnit12startAddressEv')

  def values(self) -> QList['quint16']:
    """
    Calls Qt's 'QList<quint16> QModbusDataUnit::values() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusdataunit.html#values

    Returns
    -------

    QList['quint16']
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<quint16> QModbusDataUnit::values() const
    address = self.uglySide.call('ritual_ZNK15QModbusDataUnit6valuesEv')
    return QList['quint16']._cuteOwning(address)

  def valueCount(self) -> int:
    """
    Calls Qt's 'qsizetype QModbusDataUnit::valueCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusdataunit.html#valueCount
    """
    #  qsizetype QModbusDataUnit::valueCount() const
    return self.uglySide.call('ritual_ZNK15QModbusDataUnit10valueCountEv')

  @overload(int)
  def value(self, index: int) -> int:
    """
    Calls Qt's 'quint16 QModbusDataUnit::value(qsizetype index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusdataunit.html#value

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  quint16 QModbusDataUnit::value(qsizetype index) const
    return self.uglySide.call('ritual_ZNK15QModbusDataUnit5valueEx', index)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QModbusDataUnit::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusdataunit.html#isValid
    """
    #  bool QModbusDataUnit::isValid() const
    return self.uglySide.call('ritual_ZNK15QModbusDataUnit7isValidEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.SET
  def _setM_type(self, value: RegisterType) -> None:
    """
    Writes Qt's data member 'QModbusDataUnit::RegisterType
    QModbusDataUnit::m_type'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QModbusDataUnit.RegisterType):
      raise TypeException('m_type', value, QModbusDataUnit.RegisterType)
    #  writes the data member RegisterType QModbusDataUnit::m_type
    self.uglySide.call('ritual_set_15QModbusDataUnit6m_type', value.value)

  @m_startAddress.SET
  def _setM_startAddress(self, value: int) -> None:
    """
    Writes Qt's data member 'int QModbusDataUnit::m_startAddress'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_startAddress', value, int)
    #  writes the data member int QModbusDataUnit::m_startAddress
    self.uglySide.call('ritual_set_15QModbusDataUnit14m_startAddress', value)

  @m_values.SET
  def _setM_values(self, value: QList['quint16']) -> None:
    """
    Writes Qt's data member 'QList<quint16> QModbusDataUnit::m_values'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint16'](value)
    if not isinstance(value, QList['quint16']):
      raise TypeException('m_values', value, QList['quint16'])
    #  writes the data member QList<quint16> QModbusDataUnit::m_values
    self.uglySide.call(
        'ritual_set_15QModbusDataUnit8m_values', self._valueOf(value),
    )

  @m_valueCount.SET
  def _setM_valueCount(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QModbusDataUnit::m_valueCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_valueCount', value, int)
    #  writes the data member qsizetype QModbusDataUnit::m_valueCount
    self.uglySide.call('ritual_set_15QModbusDataUnit12m_valueCount', value)

  @overload(RegisterType)
  def setRegisterType(self, type: RegisterType) -> None:
    """
    Calls Qt's 'void QModbusDataUnit::setRegisterType(RegisterType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusdataunit.html#setRegisterType

    Parameters
    ----------

    type : RegisterType
      Passed on as its number.
    """
    #  void QModbusDataUnit::setRegisterType(RegisterType type)
    self.uglySide.call(
        'ritual_ZN15QModbusDataUnit15setRegisterTypeENS_12RegisterTypeE',
        type.value,
    )

  @overload(int)
  def setStartAddress(self, newAddress: int) -> None:
    """
    Calls Qt's 'void QModbusDataUnit::setStartAddress(int newAddress)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusdataunit.html#setStartAddress

    Parameters
    ----------

    newAddress : int
      Passed on as it is.
    """
    #  void QModbusDataUnit::setStartAddress(int newAddress)
    self.uglySide.call(
        'ritual_ZN15QModbusDataUnit15setStartAddressEi', newAddress,
    )

  @overload(QList['quint16'])
  def setValues(self, newValues: QList['quint16']) -> None:
    """
    Calls Qt's 'void QModbusDataUnit::setValues(const QList<quint16>
    &newValues)'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusdataunit.html#setValues

    Parameters
    ----------

    newValues : QList['quint16']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QModbusDataUnit::setValues(const QList<quint16> &newValues)
    self.uglySide.call(
        'ritual_ZN15QModbusDataUnit9setValuesERK5QListItE',
        self._valueOf(newValues),
    )

  @overload(int)
  def setValueCount(self, newCount: int) -> None:
    """
    Calls Qt's 'void QModbusDataUnit::setValueCount(qsizetype newCount)'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusdataunit.html#setValueCount

    Parameters
    ----------

    newCount : int
      Passed on as it is.
    """
    #  void QModbusDataUnit::setValueCount(qsizetype newCount)
    self.uglySide.call(
        'ritual_ZN15QModbusDataUnit13setValueCountEx', newCount,
    )

  @overload(int, int)
  def setValue(self, index: int, newValue: int) -> None:
    """
    Calls Qt's 'void QModbusDataUnit::setValue(qsizetype index, quint16
    newValue)'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusdataunit.html#setValue

    Parameters
    ----------

    index : int
      Passed on as it is.

    newValue : int
      Passed on as it is.
    """
    #  void QModbusDataUnit::setValue(qsizetype index, quint16 newValue)
    self.uglySide.call(
        'ritual_ZN15QModbusDataUnit8setValueExt', index, newValue,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QModbusDataUnit:
    """
    Gives a new QModbusDataUnit made by Qt's copy constructor: a C++
    QModbusDataUnit of its own, which Python owns, holding what this one
    holds.
    """
    return QModbusDataUnit(self)

  def __deepcopy__(self, memo: dict) -> QModbusDataUnit:
    """As '__copy__': C++ copies a QModbusDataUnit whole."""
    return QModbusDataUnit(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QModbusDataUnit::QModbusDataUnit()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusdataunit.html#QModbusDataUnit
    """
    #  QModbusDataUnit::QModbusDataUnit()
    self._noteCreation(QModbusDataUnit, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN15QModbusDataUnitC1Ev',
    ))

  @overload(RegisterType)
  def __init__(self, type: RegisterType) -> None:
    """
    Notes what was given, for Qt's
    'QModbusDataUnit::QModbusDataUnit(RegisterType type)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusdataunit.html#QModbusDataUnit

    Parameters
    ----------

    type : RegisterType
      Passed on as its number.
    """
    #  QModbusDataUnit::QModbusDataUnit(RegisterType type)
    self._noteCreation(QModbusDataUnit, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN15QModbusDataUnitC1ENS_12RegisterTypeE',
        type.value,
    ))

  @overload(RegisterType, int, int)
  def __init__(
      self,
      type: RegisterType,
      newStartAddress: int,
      newValueCount: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QModbusDataUnit::QModbusDataUnit(RegisterType type, int newStartAddress,
    quint16 newValueCount)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusdataunit.html#QModbusDataUnit

    Parameters
    ----------

    type : RegisterType
      Passed on as its number.

    newStartAddress : int
      Passed on as it is.

    newValueCount : int
      Passed on as it is.
    """
    #  QModbusDataUnit::QModbusDataUnit(RegisterType type, int
    #      newStartAddress, quint16 newValueCount)
    self._noteCreation(QModbusDataUnit, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN15QModbusDataUnitC1ENS_12RegisterTypeEit',
        type.value, newStartAddress, newValueCount,
    ))

  @overload(RegisterType, int, QList['quint16'])
  def __init__(
      self,
      type: RegisterType,
      newStartAddress: int,
      newValues: QList['quint16'],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QModbusDataUnit::QModbusDataUnit(RegisterType type, int newStartAddress,
    const QList<quint16> &newValues)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusdataunit.html#QModbusDataUnit

    Parameters
    ----------

    type : RegisterType
      Passed on as its number.

    newStartAddress : int
      Passed on as it is.

    newValues : QList['quint16']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QModbusDataUnit::QModbusDataUnit(RegisterType type, int
    #      newStartAddress, const QList<quint16> &newValues)
    self._noteCreation(QModbusDataUnit, lambda: Rituals.callFrom(
        'QtSerialBus',
        'ritual_ZN15QModbusDataUnitC1ENS_12RegisterTypeEiRK5QListItE',
        type.value, newStartAddress, self._valueOf(newValues),
    ))

  @overload(THIS)
  def __init__(self, other: QModbusDataUnit) -> None:
    """
    Notes what was given, for Qt's 'QModbusDataUnit::QModbusDataUnit(const
    QModbusDataUnit &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusdataunit.html#QModbusDataUnit

    Parameters
    ----------

    other : QModbusDataUnit
      Passed on as a value: Qt reads the C++ QModbusDataUnit, which stays
      Python's own.
    """
    #  QModbusDataUnit::QModbusDataUnit(const QModbusDataUnit &other)
    self._noteCreation(QModbusDataUnit, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN15QModbusDataUnitC1ERKS_',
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


#  Qt's 'QMap<QModbusDataUnit::RegisterType, QModbusDataUnit>', which
#  'QMap[QModbusDataUnit.RegisterType, QModbusDataUnit]' gives. It is
#  completed here, in the file of the class whose rituals it has. Qt has a
#  name of its own for it.
QModbusDataUnitMap = QMap.createSpecialization(
    QModbusDataUnit.RegisterType, QModbusDataUnit, 'value',
    keyCrossing='enum',
    name='QModbusDataUnitMap',
    make='ritual_map_make_QMap_QModbusDataUnit__RegisterType_QModbusDataUnit',
    put='ritual_map_put_QMap_QModbusDataUnit__RegisterType_QModbusDataUnit',
    size='ritual_map_size_QMap_QModbusDataUnit__RegisterType_QModbusDataUnit',
    key='ritual_map_key_QMap_QModbusDataUnit__RegisterType_QModbusDataUnit',
    value='ritual_map_value_QMap_QModbusDataUnit__RegisterType_QModbusDataUnit',
    has='ritual_map_has_QMap_QModbusDataUnit__RegisterType_QModbusDataUnit',
    get='ritual_map_get_QMap_QModbusDataUnit__RegisterType_QModbusDataUnit',
    drop='ritual_map_drop_QMap_QModbusDataUnit__RegisterType_QModbusDataUnit',
)
