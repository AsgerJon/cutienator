"""
QModbusResponse binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSerialBus/qmodbuspdu.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QModbusPdu

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QModbusResponse(QModbusPdu):
  """
  The cute side of Qt's QModbusResponse: a plain Python object standing in
  front of one C++ QModbusResponse.

  It is built on the cute 'QModbusPdu', as Qt's QModbusResponse is built on
  Qt's QModbusPdu, and has everything that class has.

  C++ hands a QModbusResponse around as a copy, so every C++ QModbusResponse
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QModbusResponse that has a ritual and that Python
  can call so far, 3 names in all: 'minimumDataSize', 'calculateDataSize',
  'registerDataSizeCalculator'. It can be made from Python, in 4 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QModbusResponse::~QModbusResponse()': the destructor: Python
    removes its C++ QModbusResponse by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 9 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QModbusResponse is created by 'QModbusResponse(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QModbusResponse back gives a copy the ritual made for
    Python, in a new cute QModbusResponse.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(THIS)
  def minimumDataSize(pdu: QModbusResponse) -> int:
    """
    Calls Qt's 'int QModbusResponse::minimumDataSize(const QModbusResponse
    &pdu)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusresponse.html#minimumDataSize

    Parameters
    ----------

    pdu : QModbusResponse
      Passed on as a value: Qt reads the C++ QModbusResponse, which stays
      Python's own.
    """
    #  int QModbusResponse::minimumDataSize(const QModbusResponse &pdu)
    return Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN15QModbusResponse15minimumDataSizeERKS_',
        CuteMixin._valueOf(pdu),
    )

  @staticmethod
  @overload(THIS)
  def calculateDataSize(pdu: QModbusResponse) -> int:
    """
    Calls Qt's 'int QModbusResponse::calculateDataSize(const QModbusResponse
    &pdu)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusresponse.html#calculateDataSize

    Parameters
    ----------

    pdu : QModbusResponse
      Passed on as a value: Qt reads the C++ QModbusResponse, which stays
      Python's own.
    """
    #  int QModbusResponse::calculateDataSize(const QModbusResponse &pdu)
    return Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN15QModbusResponse17calculateDataSizeERKS_',
        CuteMixin._valueOf(pdu),
    )

  @staticmethod
  @overload(QModbusPdu.FunctionCode, int)
  @overload(QModbusPdu.FunctionCode, NoneType)
  def registerDataSizeCalculator(
      fc: QModbusPdu.FunctionCode,
      func: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QModbusResponse::registerDataSizeCalculator(FunctionCode
    fc, CalcFuncPtr func)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusresponse.html#registerDataSizeCalculator

    Parameters
    ----------

    fc : QModbusPdu.FunctionCode
      Passed on as its number.

    func : Optional[int]
      The address of a 'int (*)(const QModbusResponse &)', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QModbusResponse::registerDataSizeCalculator(FunctionCode fc,
    #      CalcFuncPtr func)
    Rituals.callFrom(
        'QtSerialBus',
        'ritual_ZN15QModbusResponse26registerDataSizeCalculatorEN10QModbusP'
        'du12FunctionCodeEPFiRKS_E',
        fc.value, CuteMixin._anAddress(func),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QModbusResponse'

  #  What C++ makes a QModbusResponse of, unasked, where a QModbusResponse is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QModbusResponse is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QModbusPdu',)

  #  A C++ QModbusResponse Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QModbusResponse'

  #  Qt's '~QModbusResponse()'. Naming it makes this a value class: Python
  #  owns every C++ QModbusResponse behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QModbusResponseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QModbusResponse:
    """
    Gives a new QModbusResponse made by Qt's copy constructor: a C++
    QModbusResponse of its own, which Python owns, holding what this one
    holds.
    """
    return QModbusResponse(self)

  def __deepcopy__(self, memo: dict) -> QModbusResponse:
    """As '__copy__': C++ copies a QModbusResponse whole."""
    return QModbusResponse(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QModbusResponse::QModbusResponse()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusresponse.html#QModbusResponse
    """
    #  QModbusResponse::QModbusResponse()
    self._noteCreation(QModbusResponse, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN15QModbusResponseC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QModbusResponse) -> None:
    """
    Calls Qt's 'QModbusResponse::QModbusResponse(const QModbusResponse
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusresponse.html#QModbusResponse

    Parameters
    ----------

    other : QModbusResponse
      Passed on as a value: Qt reads the C++ QModbusResponse, which stays
      Python's own.
    """
    #  QModbusResponse::QModbusResponse(const QModbusResponse &other)
    self._noteCreation(QModbusResponse, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN15QModbusResponseC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(QModbusPdu)
  def __init__(self, pdu: QModbusPdu) -> None:
    """
    Calls Qt's 'QModbusResponse::QModbusResponse(const QModbusPdu &pdu)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusresponse.html#QModbusResponse

    Parameters
    ----------

    pdu : QModbusPdu
      Passed on as a value: Qt reads the C++ QModbusPdu, which stays Python's
      own.
    """
    #  QModbusResponse::QModbusResponse(const QModbusPdu &pdu)
    self._noteCreation(QModbusResponse, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN15QModbusResponseC1ERK10QModbusPdu',
        self._valueOf(pdu),
    ))
    self._getUglySide()

  @overload(QModbusPdu.FunctionCode)
  @overload(QModbusPdu.FunctionCode, QByteArray)
  def __init__(
      self,
      code: QModbusPdu.FunctionCode,
      newData: Optional[QByteArray] = None,
  ) -> None:
    """
    Calls Qt's 'QModbusResponse::QModbusResponse(FunctionCode code, const
    QByteArray &newData)' at once, as C++ does: Qt reads what it is handed as
    it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusresponse.html#QModbusResponse

    Parameters
    ----------

    code : QModbusPdu.FunctionCode
      Passed on as its number.

    newData : Optional[QByteArray]
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own. May be left out, as in Qt: a new 'QByteArray()' is then passed on.
    """
    #  QModbusResponse::QModbusResponse(FunctionCode code, const QByteArray
    #      &newData)
    if newData is None:
      from ..QtCore import QByteArray
      newData = QByteArray()
    self._noteCreation(QModbusResponse, lambda: Rituals.callFrom(
        'QtSerialBus',
        'ritual_ZN15QModbusResponseC1EN10QModbusPdu12FunctionCodeERK10QByte'
        'Array',
        code.value, self._valueOf(newData),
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
