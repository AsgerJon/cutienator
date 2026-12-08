"""
QSvgCssValues::StepValues binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgcssvalues_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QSvgCssValues::StepValues to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QSvgCssValues


class StepValues(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSvgCssValues::StepValues: a plain Python object
  standing in front of one C++ QSvgCssValues::StepValues.

  C++ hands a QSvgCssValues::StepValues around as a copy, so every C++
  QSvgCssValues::StepValues behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSvgCssValues::StepValues yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSvgCssValues::StepValues that Python can read are attributes, 2 in all:
  'steps', 'stepPosition'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgCssValues::StepValues::~StepValues()': the destructor: Python
    removes its C++ QSvgCssValues::StepValues by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QSvgCssValues::StepValues is created at the first use, not by
    'QSvgCssValues::StepValues(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSvgCssValues::StepValues back gives a copy the
    ritual made for Python, in a new cute QSvgCssValues::StepValues.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgCssValues::StepValues'

  #  Qt's '~QSvgCssValues::StepValues()'. Naming it makes this a value class:
  #  Python owns every C++ QSvgCssValues::StepValues behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13QSvgCssValues10StepValuesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgCssValues::StepValues, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  steps = Field()
  stepPosition = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @steps.GET
  def _getSteps(self) -> int:
    """
    Reads Qt's data member 'quint32 QSvgCssValues::StepValues::steps'.
    """
    #  reads the data member quint32 QSvgCssValues::StepValues::steps
    return self.uglySide.call('ritual_get_13QSvgCssValues10StepValues5steps')

  @stepPosition.GET
  def _getStepPosition(self) -> QSvgCssValues.StepPosition:
    """
    Reads Qt's data member 'QSvgCssValues::StepPosition
    QSvgCssValues::StepValues::stepPosition'.
    """
    #  reads the data member StepPosition
    #      QSvgCssValues::StepValues::stepPosition
    return QSvgCssValues.StepPosition(self.uglySide.call(
        'ritual_get_13QSvgCssValues10StepValues12stepPosition',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @steps.SET
  def _setSteps(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSvgCssValues::StepValues::steps'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('steps', value, int)
    #  writes the data member quint32 QSvgCssValues::StepValues::steps
    self.uglySide.call('ritual_set_13QSvgCssValues10StepValues5steps', value)

  @stepPosition.SET
  def _setStepPosition(self, value: QSvgCssValues.StepPosition) -> None:
    """
    Writes Qt's data member 'QSvgCssValues::StepPosition
    QSvgCssValues::StepValues::stepPosition'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSvgCssValues.StepPosition):
      raise TypeException('stepPosition', value, QSvgCssValues.StepPosition)
    #  writes the data member StepPosition
    #      QSvgCssValues::StepValues::stepPosition
    self.uglySide.call(
        'ritual_set_13QSvgCssValues10StepValues12stepPosition', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> StepValues:
    """
    Gives a new QSvgCssValues::StepValues made by Qt's copy constructor: a
    C++ QSvgCssValues::StepValues of its own, which Python owns, holding what
    this one holds.
    """
    return StepValues(self)

  def __deepcopy__(self, memo: dict) -> StepValues:
    """As '__copy__': C++ copies a QSvgCssValues::StepValues whole."""
    return StepValues(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSvgCssValues::StepValues::StepValues()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgcssvalues-stepvalues.html#StepValues
    """
    #  QSvgCssValues::StepValues::StepValues()
    self._noteCreation(StepValues, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN13QSvgCssValues10StepValuesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: StepValues) -> None:
    """
    Notes what was given, for Qt's
    'QSvgCssValues::StepValues::StepValues(const QSvgCssValues::StepValues
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgcssvalues-stepvalues.html#StepValues

    Parameters
    ----------

    other : StepValues
      Passed on as a value: Qt reads the C++ QSvgCssValues::StepValues, which
      stays Python's own.
    """
    #  QSvgCssValues::StepValues::StepValues(const QSvgCssValues::StepValues
    #      &other)
    self._noteCreation(StepValues, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN13QSvgCssValues10StepValuesC1ERKS0_',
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
