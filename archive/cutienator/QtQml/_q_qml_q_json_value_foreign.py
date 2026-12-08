"""
QQmlQJsonValueForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlQJsonValueForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QQmlQJsonValueForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlQJsonValueForeign: a plain Python object standing
  in front of one C++ QQmlQJsonValueForeign.

  C++ hands a QQmlQJsonValueForeign around as a copy, so every C++
  QQmlQJsonValueForeign behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlQJsonValueForeign yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQmlQJsonValueForeign::qt_qmlMarker_anonymous()': one of Qt's
    own inner workings.
  - Qt's 'void QQmlQJsonValueForeign::qt_qmlMarker_foreign()': one of Qt's
    own inner workings.
  - Qt's 'void QQmlQJsonValueForeign::qt_qmlMarker_extended()': one of Qt's
    own inner workings.
  - Qt's 'QQmlQJsonValueForeign::~QQmlQJsonValueForeign()': the destructor:
    Python removes its C++ QQmlQJsonValueForeign by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 9 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQmlQJsonValueForeign is created at the first use, not by
    'QQmlQJsonValueForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlQJsonValueForeign back gives a copy the ritual
    made for Python, in a new cute QQmlQJsonValueForeign.
  """

  #  The enums Qt writes inside QQmlQJsonValueForeign, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQmlQJsonValueForeign::QmlIsAnonymous' of Qt, with the 1 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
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
  __qt_class__ = 'QQmlQJsonValueForeign'

  #  Qt's '~QQmlQJsonValueForeign()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlQJsonValueForeign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QQmlQJsonValueForeignD1Ev'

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

  def __copy__(self) -> QQmlQJsonValueForeign:
    """
    Gives a new QQmlQJsonValueForeign made by Qt's copy constructor: a C++
    QQmlQJsonValueForeign of its own, which Python owns, holding what this
    one holds.
    """
    return QQmlQJsonValueForeign(self)

  def __deepcopy__(self, memo: dict) -> QQmlQJsonValueForeign:
    """As '__copy__': C++ copies a QQmlQJsonValueForeign whole."""
    return QQmlQJsonValueForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlQJsonValueForeign::QQmlQJsonValueForeign()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlqjsonvalueforeign.html#QQmlQJsonValueForeign
    """
    #  QQmlQJsonValueForeign::QQmlQJsonValueForeign()
    self._noteCreation(QQmlQJsonValueForeign, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN21QQmlQJsonValueForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlQJsonValueForeign) -> None:
    """
    Notes what was given, for Qt's
    'QQmlQJsonValueForeign::QQmlQJsonValueForeign(const QQmlQJsonValueForeign
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlqjsonvalueforeign.html#QQmlQJsonValueForeign

    Parameters
    ----------

    other : QQmlQJsonValueForeign
      Passed on as a value: Qt reads the C++ QQmlQJsonValueForeign, which
      stays Python's own.
    """
    #  QQmlQJsonValueForeign::QQmlQJsonValueForeign(const
    #      QQmlQJsonValueForeign &other)
    self._noteCreation(QQmlQJsonValueForeign, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN21QQmlQJsonValueForeignC1ERKS_',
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
