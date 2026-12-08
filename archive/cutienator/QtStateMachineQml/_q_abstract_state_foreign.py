"""
QAbstractStateForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtStateMachineQml/6.12.0/QtStateMachineQml/private/statemachineforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QAbstractStateForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QAbstractStateForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAbstractStateForeign: a plain Python object standing
  in front of one C++ QAbstractStateForeign.

  C++ hands a QAbstractStateForeign around as a copy, so every C++
  QAbstractStateForeign behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QAbstractStateForeign yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QAbstractStateForeign::qt_qmlMarker_foreign()': one of Qt's
    own inner workings.
  - Qt's 'void QAbstractStateForeign::qt_qmlMarker_uncreatable()': one of
    Qt's own inner workings.
  - Qt's 'QAbstractStateForeign::~QAbstractStateForeign()': the destructor:
    Python removes its C++ QAbstractStateForeign by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QAbstractStateForeign is created at the first use, not by
    'QAbstractStateForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QAbstractStateForeign back gives a copy the ritual
    made for Python, in a new cute QAbstractStateForeign.
  """

  #  The enums Qt writes inside QAbstractStateForeign, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QAbstractStateForeign::QmlIsUncreatable' of Qt, with the 1
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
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
  __qt_class__ = 'QAbstractStateForeign'

  #  Qt's '~QAbstractStateForeign()'. Naming it makes this a value class:
  #  Python owns every C++ QAbstractStateForeign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QAbstractStateForeignD1Ev'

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

  def __copy__(self) -> QAbstractStateForeign:
    """
    Gives a new QAbstractStateForeign made by Qt's copy constructor: a C++
    QAbstractStateForeign of its own, which Python owns, holding what this
    one holds.
    """
    return QAbstractStateForeign(self)

  def __deepcopy__(self, memo: dict) -> QAbstractStateForeign:
    """As '__copy__': C++ copies a QAbstractStateForeign whole."""
    return QAbstractStateForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractStateForeign::QAbstractStateForeign()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractstateforeign.html#QAbstractStateForeign
    """
    #  QAbstractStateForeign::QAbstractStateForeign()
    self._noteCreation(QAbstractStateForeign, lambda: Rituals.callFrom(
        'QtStateMachineQml', 'ritual_ZN21QAbstractStateForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAbstractStateForeign) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractStateForeign::QAbstractStateForeign(const QAbstractStateForeign
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractstateforeign.html#QAbstractStateForeign

    Parameters
    ----------

    other : QAbstractStateForeign
      Passed on as a value: Qt reads the C++ QAbstractStateForeign, which
      stays Python's own.
    """
    #  QAbstractStateForeign::QAbstractStateForeign(const
    #      QAbstractStateForeign &other)
    self._noteCreation(QAbstractStateForeign, lambda: Rituals.callFrom(
        'QtStateMachineQml', 'ritual_ZN21QAbstractStateForeignC1ERKS_',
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
