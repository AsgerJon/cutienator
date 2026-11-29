"""
QAccessibilityHintsForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickforeignutils_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QAccessibilityHintsForeign to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QAccessibilityHintsForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAccessibilityHintsForeign: a plain Python object
  standing in front of one C++ QAccessibilityHintsForeign.

  C++ hands a QAccessibilityHintsForeign around as a copy, so every C++
  QAccessibilityHintsForeign behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QAccessibilityHintsForeign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QAccessibilityHintsForeign::qt_qmlMarker_foreign()': one of
    Qt's own inner workings.
  - Qt's 'void QAccessibilityHintsForeign::qt_qmlMarker_anonymous()': one of
    Qt's own inner workings.
  - Qt's 'QAccessibilityHintsForeign::~QAccessibilityHintsForeign()': the
    destructor: Python removes its C++ QAccessibilityHintsForeign by it, and
    has no other use for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QAccessibilityHintsForeign is created at the first use, not by
    'QAccessibilityHintsForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QAccessibilityHintsForeign back gives a copy the
    ritual made for Python, in a new cute QAccessibilityHintsForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAccessibilityHintsForeign'

  #  Qt's '~QAccessibilityHintsForeign()'. Naming it makes this a value
  #  class: Python owns every C++ QAccessibilityHintsForeign behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QAccessibilityHintsForeignD1Ev'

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

  def __copy__(self) -> QAccessibilityHintsForeign:
    """
    Gives a new QAccessibilityHintsForeign made by Qt's copy constructor: a
    C++ QAccessibilityHintsForeign of its own, which Python owns, holding
    what this one holds.
    """
    return QAccessibilityHintsForeign(self)

  def __deepcopy__(self, memo: dict) -> QAccessibilityHintsForeign:
    """As '__copy__': C++ copies a QAccessibilityHintsForeign whole."""
    return QAccessibilityHintsForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QAccessibilityHintsForeign::QAccessibilityHintsForeign()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibilityhintsforeign.html
    """
    #  QAccessibilityHintsForeign::QAccessibilityHintsForeign()
    self._noteCreation(QAccessibilityHintsForeign, lambda: Rituals.call(
        'ritual_ZN26QAccessibilityHintsForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAccessibilityHintsForeign) -> None:
    """
    Notes what was given, for Qt's
    'QAccessibilityHintsForeign::QAccessibilityHintsForeign(const
    QAccessibilityHintsForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibilityhintsforeign.html

    Parameters
    ----------

    other : QAccessibilityHintsForeign
      Passed on as a value: Qt reads the C++ QAccessibilityHintsForeign,
      which stays Python's own.
    """
    #  QAccessibilityHintsForeign::QAccessibilityHintsForeign(const
    #      QAccessibilityHintsForeign &other)
    self._noteCreation(QAccessibilityHintsForeign, lambda: Rituals.call(
        'ritual_ZN26QAccessibilityHintsForeignC1ERKS_', self._valueOf(other),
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
