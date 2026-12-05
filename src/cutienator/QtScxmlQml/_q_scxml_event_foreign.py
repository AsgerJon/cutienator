"""
QScxmlEventForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxmlQml/6.12.0/QtScxmlQml/private/eventconnection_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QScxmlEventForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QScxmlEventForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScxmlEventForeign: a plain Python object standing in
  front of one C++ QScxmlEventForeign.

  C++ hands a QScxmlEventForeign around as a copy, so every C++
  QScxmlEventForeign behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QScxmlEventForeign yet. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QScxmlEventForeign::qt_qmlMarker_anonymous()': one of Qt's own
    inner workings.
  - Qt's 'void QScxmlEventForeign::qt_qmlMarker_foreign()': one of Qt's own
    inner workings.
  - Qt's 'QScxmlEventForeign::~QScxmlEventForeign()': the destructor: Python
    removes its C++ QScxmlEventForeign by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QScxmlEventForeign is created at the first use, not by
    'QScxmlEventForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScxmlEventForeign back gives a copy the ritual made
    for Python, in a new cute QScxmlEventForeign.
  """

  #  The enums Qt writes inside QScxmlEventForeign, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QScxmlEventForeign::QmlIsAnonymous' of Qt, with the 1 names Qt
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
  __qt_class__ = 'QScxmlEventForeign'

  #  Qt's '~QScxmlEventForeign()'. Naming it makes this a value class: Python
  #  owns every C++ QScxmlEventForeign behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QScxmlEventForeignD1Ev'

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

  def __copy__(self) -> QScxmlEventForeign:
    """
    Gives a new QScxmlEventForeign made by Qt's copy constructor: a C++
    QScxmlEventForeign of its own, which Python owns, holding what this one
    holds.
    """
    return QScxmlEventForeign(self)

  def __deepcopy__(self, memo: dict) -> QScxmlEventForeign:
    """As '__copy__': C++ copies a QScxmlEventForeign whole."""
    return QScxmlEventForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlEventForeign::QScxmlEventForeign()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmleventforeign.html#QScxmlEventForeign
    """
    #  QScxmlEventForeign::QScxmlEventForeign()
    self._noteCreation(QScxmlEventForeign, lambda: Rituals.callFrom(
        'QtScxmlQml', 'ritual_ZN18QScxmlEventForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QScxmlEventForeign) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlEventForeign::QScxmlEventForeign(const QScxmlEventForeign
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmleventforeign.html#QScxmlEventForeign

    Parameters
    ----------

    other : QScxmlEventForeign
      Passed on as a value: Qt reads the C++ QScxmlEventForeign, which stays
      Python's own.
    """
    #  QScxmlEventForeign::QScxmlEventForeign(const QScxmlEventForeign
    #      &other)
    self._noteCreation(QScxmlEventForeign, lambda: Rituals.callFrom(
        'QtScxmlQml', 'ritual_ZN18QScxmlEventForeignC1ERKS_',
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
