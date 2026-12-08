"""
QProximityFilterForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QProximityFilterForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QProximityFilterForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QProximityFilterForeign: a plain Python object
  standing in front of one C++ QProximityFilterForeign.

  C++ hands a QProximityFilterForeign around as a copy, so every C++
  QProximityFilterForeign behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QProximityFilterForeign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QProximityFilterForeign::qt_qmlMarker_foreign()': one of Qt's
    own inner workings.
  - Qt's 'QProximityFilterForeign::~QProximityFilterForeign()': the
    destructor: Python removes its C++ QProximityFilterForeign by it, and has
    no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QProximityFilterForeign is created at the first use, not by
    'QProximityFilterForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QProximityFilterForeign back gives a copy the ritual
    made for Python, in a new cute QProximityFilterForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QProximityFilterForeign'

  #  Qt's '~QProximityFilterForeign()'. Naming it makes this a value class:
  #  Python owns every C++ QProximityFilterForeign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QProximityFilterForeignD1Ev'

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

  def __copy__(self) -> QProximityFilterForeign:
    """
    Gives a new QProximityFilterForeign made by Qt's copy constructor: a C++
    QProximityFilterForeign of its own, which Python owns, holding what this
    one holds.
    """
    return QProximityFilterForeign(self)

  def __deepcopy__(self, memo: dict) -> QProximityFilterForeign:
    """As '__copy__': C++ copies a QProximityFilterForeign whole."""
    return QProximityFilterForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QProximityFilterForeign::QProximityFilterForeign()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qproximityfilterforeign.html
    """
    #  QProximityFilterForeign::QProximityFilterForeign()
    self._noteCreation(QProximityFilterForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN23QProximityFilterForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QProximityFilterForeign) -> None:
    """
    Notes what was given, for Qt's
    'QProximityFilterForeign::QProximityFilterForeign(const
    QProximityFilterForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qproximityfilterforeign.html

    Parameters
    ----------

    other : QProximityFilterForeign
      Passed on as a value: Qt reads the C++ QProximityFilterForeign, which
      stays Python's own.
    """
    #  QProximityFilterForeign::QProximityFilterForeign(const
    #      QProximityFilterForeign &other)
    self._noteCreation(QProximityFilterForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN23QProximityFilterForeignC1ERKS_',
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
