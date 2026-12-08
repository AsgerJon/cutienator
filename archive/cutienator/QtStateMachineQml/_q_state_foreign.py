"""
QStateForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtStateMachineQml/6.12.0/QtStateMachineQml/private/statemachineforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QStateForeign to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QStateForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QStateForeign: a plain Python object standing in
  front of one C++ QStateForeign.

  C++ hands a QStateForeign around as a copy, so every C++ QStateForeign
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStateForeign yet. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QStateForeign::qt_qmlMarker_foreign()': one of Qt's own inner
    workings.
  - Qt's 'void QStateForeign::qt_qmlMarker_uncreatable()': one of Qt's own
    inner workings.
  - Qt's 'QStateForeign::~QStateForeign()': the destructor: Python removes
    its C++ QStateForeign by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QStateForeign is created at the first use, not by
    'QStateForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStateForeign back gives a copy the ritual made for
    Python, in a new cute QStateForeign.
  """

  #  The enums Qt writes inside QStateForeign, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QStateForeign::QmlIsUncreatable' of Qt, with the 1 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    yes = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStateForeign'

  #  Qt's '~QStateForeign()'. Naming it makes this a value class: Python owns
  #  every C++ QStateForeign behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QStateForeignD1Ev'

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

  def __copy__(self) -> QStateForeign:
    """
    Gives a new QStateForeign made by Qt's copy constructor: a C++
    QStateForeign of its own, which Python owns, holding what this one holds.
    """
    return QStateForeign(self)

  def __deepcopy__(self, memo: dict) -> QStateForeign:
    """As '__copy__': C++ copies a QStateForeign whole."""
    return QStateForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QStateForeign::QStateForeign()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qstateforeign.html#QStateForeign
    """
    #  QStateForeign::QStateForeign()
    self._noteCreation(QStateForeign, lambda: Rituals.callFrom(
        'QtStateMachineQml', 'ritual_ZN13QStateForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStateForeign) -> None:
    """
    Notes what was given, for Qt's 'QStateForeign::QStateForeign(const
    QStateForeign &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qstateforeign.html#QStateForeign

    Parameters
    ----------

    other : QStateForeign
      Passed on as a value: Qt reads the C++ QStateForeign, which stays
      Python's own.
    """
    #  QStateForeign::QStateForeign(const QStateForeign &other)
    self._noteCreation(QStateForeign, lambda: Rituals.callFrom(
        'QtStateMachineQml', 'ritual_ZN13QStateForeignC1ERKS_',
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
