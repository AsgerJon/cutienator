"""
QQuickOverlayAttachedForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickControls2Basic/6.12.0/QtQuickControls2Basic/private/qtquickcontrols2basicforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickOverlayAttachedForeign to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QQuickOverlayAttachedForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickOverlayAttachedForeign: a plain Python object
  standing in front of one C++ QQuickOverlayAttachedForeign.

  C++ hands a QQuickOverlayAttachedForeign around as a copy, so every C++
  QQuickOverlayAttachedForeign behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQuickOverlayAttachedForeign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQuickOverlayAttachedForeign::qt_qmlMarker_foreign()': one of
    Qt's own inner workings.
  - Qt's 'void QQuickOverlayAttachedForeign::qt_qmlMarker_uncreatable()': one
    of Qt's own inner workings.
  - Qt's 'QQuickOverlayAttachedForeign::~QQuickOverlayAttachedForeign()': the
    destructor: Python removes its C++ QQuickOverlayAttachedForeign by it,
    and has no other use for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQuickOverlayAttachedForeign is created at the first use, not by
    'QQuickOverlayAttachedForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickOverlayAttachedForeign back gives a copy the
    ritual made for Python, in a new cute QQuickOverlayAttachedForeign.
  """

  #  The enums Qt writes inside QQuickOverlayAttachedForeign, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QQuickOverlayAttachedForeign::QmlIsUncreatable' of Qt, with the
    1 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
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
  __qt_class__ = 'QQuickOverlayAttachedForeign'

  #  Qt's '~QQuickOverlayAttachedForeign()'. Naming it makes this a value
  #  class: Python owns every C++ QQuickOverlayAttachedForeign behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QQuickOverlayAttachedForeignD1Ev'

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

  def __copy__(self) -> QQuickOverlayAttachedForeign:
    """
    Gives a new QQuickOverlayAttachedForeign made by Qt's copy constructor: a
    C++ QQuickOverlayAttachedForeign of its own, which Python owns, holding
    what this one holds.
    """
    return QQuickOverlayAttachedForeign(self)

  def __deepcopy__(self, memo: dict) -> QQuickOverlayAttachedForeign:
    """As '__copy__': C++ copies a QQuickOverlayAttachedForeign whole."""
    return QQuickOverlayAttachedForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickOverlayAttachedForeign::QQuickOverlayAttachedForeign()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickoverlayattachedforeign.html
    """
    #  QQuickOverlayAttachedForeign::QQuickOverlayAttachedForeign()
    self._noteCreation(
        QQuickOverlayAttachedForeign, lambda: Rituals.callFrom(
            'QtQuickControls2Basic',
            'ritual_ZN28QQuickOverlayAttachedForeignC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QQuickOverlayAttachedForeign) -> None:
    """
    Notes what was given, for Qt's
    'QQuickOverlayAttachedForeign::QQuickOverlayAttachedForeign(const
    QQuickOverlayAttachedForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickoverlayattachedforeign.html

    Parameters
    ----------

    other : QQuickOverlayAttachedForeign
      Passed on as a value: Qt reads the C++ QQuickOverlayAttachedForeign,
      which stays Python's own.
    """
    #  QQuickOverlayAttachedForeign::QQuickOverlayAttachedForeign(const
    #      QQuickOverlayAttachedForeign &other)
    self._noteCreation(
        QQuickOverlayAttachedForeign, lambda: Rituals.callFrom(
            'QtQuickControls2Basic',
            'ritual_ZN28QQuickOverlayAttachedForeignC1ERKS_',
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
