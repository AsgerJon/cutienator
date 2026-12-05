"""
QQmlScriptStringForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlScriptStringForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QQmlScriptStringForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlScriptStringForeign: a plain Python object
  standing in front of one C++ QQmlScriptStringForeign.

  C++ hands a QQmlScriptStringForeign around as a copy, so every C++
  QQmlScriptStringForeign behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlScriptStringForeign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQmlScriptStringForeign::qt_qmlMarker_anonymous()': one of
    Qt's own inner workings.
  - Qt's 'void QQmlScriptStringForeign::qt_qmlMarker_foreign()': one of Qt's
    own inner workings.
  - Qt's 'QQmlScriptStringForeign::~QQmlScriptStringForeign()': the
    destructor: Python removes its C++ QQmlScriptStringForeign by it, and has
    no other use for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQmlScriptStringForeign is created at the first use, not by
    'QQmlScriptStringForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlScriptStringForeign back gives a copy the ritual
    made for Python, in a new cute QQmlScriptStringForeign.
  """

  #  The enums Qt writes inside QQmlScriptStringForeign, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQmlScriptStringForeign::QmlIsAnonymous' of Qt, with the 1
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
  __qt_class__ = 'QQmlScriptStringForeign'

  #  Qt's '~QQmlScriptStringForeign()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlScriptStringForeign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QQmlScriptStringForeignD1Ev'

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

  def __copy__(self) -> QQmlScriptStringForeign:
    """
    Gives a new QQmlScriptStringForeign made by Qt's copy constructor: a C++
    QQmlScriptStringForeign of its own, which Python owns, holding what this
    one holds.
    """
    return QQmlScriptStringForeign(self)

  def __deepcopy__(self, memo: dict) -> QQmlScriptStringForeign:
    """As '__copy__': C++ copies a QQmlScriptStringForeign whole."""
    return QQmlScriptStringForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlScriptStringForeign::QQmlScriptStringForeign()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlscriptstringforeign.html
    """
    #  QQmlScriptStringForeign::QQmlScriptStringForeign()
    self._noteCreation(QQmlScriptStringForeign, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN23QQmlScriptStringForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlScriptStringForeign) -> None:
    """
    Notes what was given, for Qt's
    'QQmlScriptStringForeign::QQmlScriptStringForeign(const
    QQmlScriptStringForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlscriptstringforeign.html

    Parameters
    ----------

    other : QQmlScriptStringForeign
      Passed on as a value: Qt reads the C++ QQmlScriptStringForeign, which
      stays Python's own.
    """
    #  QQmlScriptStringForeign::QQmlScriptStringForeign(const
    #      QQmlScriptStringForeign &other)
    self._noteCreation(QQmlScriptStringForeign, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN23QQmlScriptStringForeignC1ERKS_',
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
