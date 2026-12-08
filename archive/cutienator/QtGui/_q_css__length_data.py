"""
QCss::LengthData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QCss::LengthData to be private: it declares the class in a header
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


class LengthData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCss::LengthData: a plain Python object standing in
  front of one C++ QCss::LengthData.

  C++ hands a QCss::LengthData around as a copy, so every C++
  QCss::LengthData behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCss::LengthData yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QCss::LengthData that Python
  can read are attributes, 1 in all: 'number'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCss::LengthData::~LengthData()': the destructor: Python removes
    its C++ QCss::LengthData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCss::LengthData is created at the first use, not by
    'QCss::LengthData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCss::LengthData back gives a copy the ritual made
    for Python, in a new cute QCss::LengthData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCss::LengthData'

  #  Qt's '~QCss::LengthData()'. Naming it makes this a value class: Python
  #  owns every C++ QCss::LengthData behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN4QCss10LengthDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCss::LengthData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  number = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @number.GET
  def _getNumber(self) -> float:
    """
    Reads Qt's data member 'qreal QCss::LengthData::number'.
    """
    #  reads the data member qreal QCss::LengthData::number
    return self.uglySide.call('ritual_get_4QCss10LengthData6number')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @number.SET
  def _setNumber(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCss::LengthData::number'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('number', value, int, float)
    #  writes the data member qreal QCss::LengthData::number
    self.uglySide.call('ritual_set_4QCss10LengthData6number', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> LengthData:
    """
    Gives a new QCss::LengthData made by Qt's copy constructor: a C++
    QCss::LengthData of its own, which Python owns, holding what this one
    holds.
    """
    return LengthData(self)

  def __deepcopy__(self, memo: dict) -> LengthData:
    """As '__copy__': C++ copies a QCss::LengthData whole."""
    return LengthData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCss::LengthData::LengthData()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-lengthdata.html#LengthData
    """
    #  QCss::LengthData::LengthData()
    self._noteCreation(LengthData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss10LengthDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: LengthData) -> None:
    """
    Notes what was given, for Qt's 'QCss::LengthData::LengthData(const
    QCss::LengthData &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-lengthdata.html#LengthData

    Parameters
    ----------

    other : LengthData
      Passed on as a value: Qt reads the C++ QCss::LengthData, which stays
      Python's own.
    """
    #  QCss::LengthData::LengthData(const QCss::LengthData &other)
    self._noteCreation(LengthData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss10LengthDataC1ERKS0_', self._valueOf(other),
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
