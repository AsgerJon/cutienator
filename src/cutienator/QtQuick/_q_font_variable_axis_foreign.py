"""
QFontVariableAxisForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickforeignutils_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QFontVariableAxisForeign to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QFontVariableAxisForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFontVariableAxisForeign: a plain Python object
  standing in front of one C++ QFontVariableAxisForeign.

  C++ hands a QFontVariableAxisForeign around as a copy, so every C++
  QFontVariableAxisForeign behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QFontVariableAxisForeign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QFontVariableAxisForeign::qt_qmlMarker_anonymous()': one of
    Qt's own inner workings.
  - Qt's 'void QFontVariableAxisForeign::qt_qmlMarker_foreign()': one of Qt's
    own inner workings.
  - Qt's 'QFontVariableAxisForeign::~QFontVariableAxisForeign()': the
    destructor: Python removes its C++ QFontVariableAxisForeign by it, and
    has no other use for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QFontVariableAxisForeign is created at the first use, not by
    'QFontVariableAxisForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QFontVariableAxisForeign back gives a copy the ritual
    made for Python, in a new cute QFontVariableAxisForeign.
  """

  #  The enums Qt writes inside QFontVariableAxisForeign, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QFontVariableAxisForeign::QmlIsAnonymous' of Qt, with the 1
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
  __qt_class__ = 'QFontVariableAxisForeign'

  #  Qt's '~QFontVariableAxisForeign()'. Naming it makes this a value class:
  #  Python owns every C++ QFontVariableAxisForeign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QFontVariableAxisForeignD1Ev'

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

  def __copy__(self) -> QFontVariableAxisForeign:
    """
    Gives a new QFontVariableAxisForeign made by Qt's copy constructor: a C++
    QFontVariableAxisForeign of its own, which Python owns, holding what this
    one holds.
    """
    return QFontVariableAxisForeign(self)

  def __deepcopy__(self, memo: dict) -> QFontVariableAxisForeign:
    """As '__copy__': C++ copies a QFontVariableAxisForeign whole."""
    return QFontVariableAxisForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QFontVariableAxisForeign::QFontVariableAxisForeign()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontvariableaxisforeign.html
    """
    #  QFontVariableAxisForeign::QFontVariableAxisForeign()
    self._noteCreation(QFontVariableAxisForeign, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN24QFontVariableAxisForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QFontVariableAxisForeign) -> None:
    """
    Notes what was given, for Qt's
    'QFontVariableAxisForeign::QFontVariableAxisForeign(const
    QFontVariableAxisForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontvariableaxisforeign.html

    Parameters
    ----------

    other : QFontVariableAxisForeign
      Passed on as a value: Qt reads the C++ QFontVariableAxisForeign, which
      stays Python's own.
    """
    #  QFontVariableAxisForeign::QFontVariableAxisForeign(const
    #      QFontVariableAxisForeign &other)
    self._noteCreation(QFontVariableAxisForeign, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN24QFontVariableAxisForeignC1ERKS_',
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
