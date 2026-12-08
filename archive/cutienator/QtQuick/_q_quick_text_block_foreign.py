"""
QQuickTextBlockForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicktextedit_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickTextBlockForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QQuickTextBlockForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickTextBlockForeign: a plain Python object
  standing in front of one C++ QQuickTextBlockForeign.

  C++ hands a QQuickTextBlockForeign around as a copy, so every C++
  QQuickTextBlockForeign behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQuickTextBlockForeign yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQuickTextBlockForeign::qt_qmlMarker_anonymous()': one of Qt's
    own inner workings.
  - Qt's 'void QQuickTextBlockForeign::qt_qmlMarker_foreign()': one of Qt's
    own inner workings.
  - Qt's 'void QQuickTextBlockForeign::qt_qmlMarker_extended()': one of Qt's
    own inner workings.
  - Qt's 'QQuickTextBlockForeign::~QQuickTextBlockForeign()': the destructor:
    Python removes its C++ QQuickTextBlockForeign by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 9 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQuickTextBlockForeign is created at the first use, not by
    'QQuickTextBlockForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickTextBlockForeign back gives a copy the ritual
    made for Python, in a new cute QQuickTextBlockForeign.
  """

  #  The enums Qt writes inside QQuickTextBlockForeign, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQuickTextBlockForeign::QmlIsAnonymous' of Qt, with the 1 names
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
  __qt_class__ = 'QQuickTextBlockForeign'

  #  Qt's '~QQuickTextBlockForeign()'. Naming it makes this a value class:
  #  Python owns every C++ QQuickTextBlockForeign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QQuickTextBlockForeignD1Ev'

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

  def __copy__(self) -> QQuickTextBlockForeign:
    """
    Gives a new QQuickTextBlockForeign made by Qt's copy constructor: a C++
    QQuickTextBlockForeign of its own, which Python owns, holding what this
    one holds.
    """
    return QQuickTextBlockForeign(self)

  def __deepcopy__(self, memo: dict) -> QQuickTextBlockForeign:
    """As '__copy__': C++ copies a QQuickTextBlockForeign whole."""
    return QQuickTextBlockForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickTextBlockForeign::QQuickTextBlockForeign()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextblockforeign.html#QQuickTextBlockForeign
    """
    #  QQuickTextBlockForeign::QQuickTextBlockForeign()
    self._noteCreation(QQuickTextBlockForeign, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN22QQuickTextBlockForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickTextBlockForeign) -> None:
    """
    Notes what was given, for Qt's
    'QQuickTextBlockForeign::QQuickTextBlockForeign(const
    QQuickTextBlockForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextblockforeign.html#QQuickTextBlockForeign

    Parameters
    ----------

    other : QQuickTextBlockForeign
      Passed on as a value: Qt reads the C++ QQuickTextBlockForeign, which
      stays Python's own.
    """
    #  QQuickTextBlockForeign::QQuickTextBlockForeign(const
    #      QQuickTextBlockForeign &other)
    self._noteCreation(QQuickTextBlockForeign, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN22QQuickTextBlockForeignC1ERKS_',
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
