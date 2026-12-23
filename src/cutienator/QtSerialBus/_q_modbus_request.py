"""
QModbusRequest binding of the Qt C++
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


class QModbusRequest(QModbusPdu):
  """
  The cute side of Qt's QModbusRequest: a plain Python object standing in
  front of one C++ QModbusRequest.

  It is built on the cute 'QModbusPdu', as Qt's QModbusRequest is built on
  Qt's QModbusPdu, and has everything that class has.

  C++ hands a QModbusRequest around as a copy, so every C++ QModbusRequest
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QModbusRequest that has a ritual and that Python can
  call so far, 3 names in all: 'minimumDataSize', 'calculateDataSize',
  'registerDataSizeCalculator'. It can be made from Python, in 4 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QModbusRequest::~QModbusRequest()': the destructor: Python removes
    its C++ QModbusRequest by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 9 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QModbusRequest is created by 'QModbusRequest(...)' at once where
    it is handed a cute object, a list, a map or memory, which Qt reads as it
    is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QModbusRequest back gives a copy the ritual made for
    Python, in a new cute QModbusRequest.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(THIS)
  def minimumDataSize(pdu: QModbusRequest) -> int:
    """
    Calls Qt's 'int QModbusRequest::minimumDataSize(const QModbusRequest
    &pdu)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusrequest.html#minimumDataSize

    Parameters
    ----------

    pdu : QModbusRequest
      Passed on as a value: Qt reads the C++ QModbusRequest, which stays
      Python's own.
    """
    #  int QModbusRequest::minimumDataSize(const QModbusRequest &pdu)
    return Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN14QModbusRequest15minimumDataSizeERKS_',
        CuteMixin._valueOf(pdu),
    )

  @staticmethod
  @overload(THIS)
  def calculateDataSize(pdu: QModbusRequest) -> int:
    """
    Calls Qt's 'int QModbusRequest::calculateDataSize(const QModbusRequest
    &pdu)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusrequest.html#calculateDataSize

    Parameters
    ----------

    pdu : QModbusRequest
      Passed on as a value: Qt reads the C++ QModbusRequest, which stays
      Python's own.
    """
    #  int QModbusRequest::calculateDataSize(const QModbusRequest &pdu)
    return Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN14QModbusRequest17calculateDataSizeERKS_',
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
    Calls Qt's 'void QModbusRequest::registerDataSizeCalculator(FunctionCode
    fc, CalcFuncPtr func)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusrequest.html#registerDataSizeCalculator

    Parameters
    ----------

    fc : QModbusPdu.FunctionCode
      Passed on as its number.

    func : Optional[int]
      The address of a 'int (*)(const QModbusRequest &)', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QModbusRequest::registerDataSizeCalculator(FunctionCode fc,
    #      CalcFuncPtr func)
    Rituals.callFrom(
        'QtSerialBus',
        'ritual_ZN14QModbusRequest26registerDataSizeCalculatorEN10QModbusPd'
        'u12FunctionCodeEPFiRKS_E',
        fc.value, CuteMixin._anAddress(func),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QModbusRequest'

  #  What C++ makes a QModbusRequest of, unasked, where a QModbusRequest is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QModbusRequest is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QModbusPdu',)

  #  A C++ QModbusRequest Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QModbusRequest'

  #  Qt's '~QModbusRequest()'. Naming it makes this a value class: Python
  #  owns every C++ QModbusRequest behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QModbusRequestD1Ev'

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

  def __copy__(self) -> QModbusRequest:
    """
    Gives a new QModbusRequest made by Qt's copy constructor: a C++
    QModbusRequest of its own, which Python owns, holding what this one
    holds.
    """
    return QModbusRequest(self)

  def __deepcopy__(self, memo: dict) -> QModbusRequest:
    """As '__copy__': C++ copies a QModbusRequest whole."""
    return QModbusRequest(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QModbusRequest::QModbusRequest()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusrequest.html#QModbusRequest
    """
    #  QModbusRequest::QModbusRequest()
    self._noteCreation(QModbusRequest, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN14QModbusRequestC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QModbusRequest) -> None:
    """
    Calls Qt's 'QModbusRequest::QModbusRequest(const QModbusRequest &other)'
    at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusrequest.html#QModbusRequest

    Parameters
    ----------

    other : QModbusRequest
      Passed on as a value: Qt reads the C++ QModbusRequest, which stays
      Python's own.
    """
    #  QModbusRequest::QModbusRequest(const QModbusRequest &other)
    self._noteCreation(QModbusRequest, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN14QModbusRequestC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(QModbusPdu)
  def __init__(self, pdu: QModbusPdu) -> None:
    """
    Calls Qt's 'QModbusRequest::QModbusRequest(const QModbusPdu &pdu)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusrequest.html#QModbusRequest

    Parameters
    ----------

    pdu : QModbusPdu
      Passed on as a value: Qt reads the C++ QModbusPdu, which stays Python's
      own.
    """
    #  QModbusRequest::QModbusRequest(const QModbusPdu &pdu)
    self._noteCreation(QModbusRequest, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN14QModbusRequestC1ERK10QModbusPdu',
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
    Calls Qt's 'QModbusRequest::QModbusRequest(FunctionCode code, const
    QByteArray &newData)' at once, as C++ does: Qt reads what it is handed as
    it is now.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusrequest.html#QModbusRequest

    Parameters
    ----------

    code : QModbusPdu.FunctionCode
      Passed on as its number.

    newData : Optional[QByteArray]
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own. May be left out, as in Qt: a new 'QByteArray()' is then passed on.
    """
    #  QModbusRequest::QModbusRequest(FunctionCode code, const QByteArray
    #      &newData)
    if newData is None:
      from ..QtCore import QByteArray
      newData = QByteArray()
    self._noteCreation(QModbusRequest, lambda: Rituals.callFrom(
        'QtSerialBus',
        'ritual_ZN14QModbusRequestC1EN10QModbusPdu12FunctionCodeERK10QByteA'
        'rray',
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
