"""
LeCmacCalculator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/lecmaccalculator_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means LeCmacCalculator to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class LeCmacCalculator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's LeCmacCalculator: a plain Python object standing in
  front of one C++ LeCmacCalculator.

  C++ hands a LeCmacCalculator around as a copy, so every C++
  LeCmacCalculator behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's LeCmacCalculator yet. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's LeCmacCalculator that Python
  can read are attributes, 1 in all: 'm_baseSocket'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'LeCmacCalculator::~LeCmacCalculator()': the destructor: Python
    removes its C++ LeCmacCalculator by it, and has no other use for it.

  What has no ritual
  ------------------

  4 of the 6 functions Qt declares: 4 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ LeCmacCalculator is created at the first use, not by
    'LeCmacCalculator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a LeCmacCalculator back gives a copy the ritual made
    for Python, in a new cute LeCmacCalculator.
  - Each name of Qt's LeCmacCalculator that has no cute function yet,
    'calculateMac', 'createFullMessage', 'verify', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'LeCmacCalculator'

  #  Qt's '~LeCmacCalculator()'. Naming it makes this a value class: Python
  #  owns every C++ LeCmacCalculator behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16LeCmacCalculatorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's LeCmacCalculator, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_baseSocket = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_baseSocket.GET
  def _getM_baseSocket(self) -> int:
    """
    Reads Qt's data member 'int LeCmacCalculator::m_baseSocket'.
    """
    #  reads the data member int LeCmacCalculator::m_baseSocket
    return self.uglySide.call('ritual_get_16LeCmacCalculator12m_baseSocket')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_baseSocket.SET
  def _setM_baseSocket(self, value: int) -> None:
    """
    Writes Qt's data member 'int LeCmacCalculator::m_baseSocket'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_baseSocket', value, int)
    #  writes the data member int LeCmacCalculator::m_baseSocket
    self.uglySide.call('ritual_set_16LeCmacCalculator12m_baseSocket', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> LeCmacCalculator:
    """
    Gives a new LeCmacCalculator made by Qt's copy constructor: a C++
    LeCmacCalculator of its own, which Python owns, holding what this one
    holds.
    """
    return LeCmacCalculator(self)

  def __deepcopy__(self, memo: dict) -> LeCmacCalculator:
    """As '__copy__': C++ copies a LeCmacCalculator whole."""
    return LeCmacCalculator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: LeCmacCalculator) -> None:
    """
    Notes what was given, for Qt's 'LeCmacCalculator::LeCmacCalculator(const
    LeCmacCalculator &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/lecmaccalculator.html#LeCmacCalculator

    Parameters
    ----------

    other : LeCmacCalculator
      Passed on as a value: Qt reads the C++ LeCmacCalculator, which stays
      Python's own.
    """
    #  LeCmacCalculator::LeCmacCalculator(const LeCmacCalculator &other)
    self._noteCreation(LeCmacCalculator, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN16LeCmacCalculatorC1ERKS_',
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
  def calculateMac(*__, **_) -> Never:
    """
    Qt's 'quint64 LeCmacCalculator::calculateMac(const QByteArray &message,
    QUuid::Id128Bytes csrk) const': Qt's library has no name for it, and its
    code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'LeCmacCalculator.calculateMac' has no cute function yet. Qt's "
        "'quint64 LeCmacCalculator::calculateMac(const QByteArray &message, "
        "QUuid::Id128Bytes csrk) const': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "use of undeclared identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def createFullMessage(*__, **_) -> Never:
    """
    Qt's 'QByteArray LeCmacCalculator::createFullMessage(const QByteArray
    &message, quint32 signCounter)': Qt's library has no name for it, and its
    code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'putBtData'.
    """
    raise NotImplementedError(
        "'LeCmacCalculator.createFullMessage' has no cute function yet. "
        "Qt's 'QByteArray LeCmacCalculator::createFullMessage(const "
        "QByteArray &message, quint32 signCounter)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'putBtData'.")

  @staticmethod
  def verify(*__, **_) -> Never:
    """
    Qt's 'bool LeCmacCalculator::verify(const QByteArray &message,
    QUuid::Id128Bytes csrk, quint64 expectedMac) const': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'LeCmacCalculator.verify' has no cute function yet. Qt's 'bool "
        "LeCmacCalculator::verify(const QByteArray &message, "
        "QUuid::Id128Bytes csrk, quint64 expectedMac) const': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier 'QT_BT_BLUEZ'.")
