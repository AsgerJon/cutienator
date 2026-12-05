"""
QConicalGradientData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QConicalGradientData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QConicalGradientData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QConicalGradientData: a plain Python object standing
  in front of one C++ QConicalGradientData.

  C++ hands a QConicalGradientData around as a copy, so every C++
  QConicalGradientData behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QConicalGradientData yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QConicalGradientData
  that Python can read are attributes, 1 in all: 'angle'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QConicalGradientData::~QConicalGradientData()': the destructor:
    Python removes its C++ QConicalGradientData by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QConicalGradientData is created at the first use, not by
    'QConicalGradientData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QConicalGradientData back gives a copy the ritual
    made for Python, in a new cute QConicalGradientData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QConicalGradientData'

  #  Qt's '~QConicalGradientData()'. Naming it makes this a value class:
  #  Python owns every C++ QConicalGradientData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QConicalGradientDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QConicalGradientData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  angle = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @angle.GET
  def _getAngle(self) -> float:
    """
    Reads Qt's data member 'qreal QConicalGradientData::angle'.
    """
    #  reads the data member qreal QConicalGradientData::angle
    return self.uglySide.call('ritual_get_20QConicalGradientData5angle')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @angle.SET
  def _setAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QConicalGradientData::angle'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('angle', value, int, float)
    #  writes the data member qreal QConicalGradientData::angle
    self.uglySide.call('ritual_set_20QConicalGradientData5angle', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QConicalGradientData:
    """
    Gives a new QConicalGradientData made by Qt's copy constructor: a C++
    QConicalGradientData of its own, which Python owns, holding what this one
    holds.
    """
    return QConicalGradientData(self)

  def __deepcopy__(self, memo: dict) -> QConicalGradientData:
    """As '__copy__': C++ copies a QConicalGradientData whole."""
    return QConicalGradientData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QConicalGradientData::QConicalGradientData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qconicalgradientdata.html#QConicalGradientData
    """
    #  QConicalGradientData::QConicalGradientData()
    self._noteCreation(QConicalGradientData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN20QConicalGradientDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QConicalGradientData) -> None:
    """
    Notes what was given, for Qt's
    'QConicalGradientData::QConicalGradientData(const QConicalGradientData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qconicalgradientdata.html#QConicalGradientData

    Parameters
    ----------

    other : QConicalGradientData
      Passed on as a value: Qt reads the C++ QConicalGradientData, which
      stays Python's own.
    """
    #  QConicalGradientData::QConicalGradientData(const QConicalGradientData
    #      &other)
    self._noteCreation(QConicalGradientData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN20QConicalGradientDataC1ERKS_',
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
