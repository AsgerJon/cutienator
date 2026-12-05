"""
QDebugOverlayForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QDebugOverlayForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QDebugOverlayForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDebugOverlayForeign: a plain Python object standing
  in front of one C++ QDebugOverlayForeign.

  C++ hands a QDebugOverlayForeign around as a copy, so every C++
  QDebugOverlayForeign behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QDebugOverlayForeign yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QDebugOverlayForeign::qt_qmlMarker_foreign()': one of Qt's own
    inner workings.
  - Qt's 'QDebugOverlayForeign::~QDebugOverlayForeign()': the destructor:
    Python removes its C++ QDebugOverlayForeign by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QDebugOverlayForeign is created at the first use, not by
    'QDebugOverlayForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDebugOverlayForeign back gives a copy the ritual
    made for Python, in a new cute QDebugOverlayForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDebugOverlayForeign'

  #  Qt's '~QDebugOverlayForeign()'. Naming it makes this a value class:
  #  Python owns every C++ QDebugOverlayForeign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QDebugOverlayForeignD1Ev'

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

  def __copy__(self) -> QDebugOverlayForeign:
    """
    Gives a new QDebugOverlayForeign made by Qt's copy constructor: a C++
    QDebugOverlayForeign of its own, which Python owns, holding what this one
    holds.
    """
    return QDebugOverlayForeign(self)

  def __deepcopy__(self, memo: dict) -> QDebugOverlayForeign:
    """As '__copy__': C++ copies a QDebugOverlayForeign whole."""
    return QDebugOverlayForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QDebugOverlayForeign::QDebugOverlayForeign()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdebugoverlayforeign.html#QDebugOverlayForeign
    """
    #  QDebugOverlayForeign::QDebugOverlayForeign()
    self._noteCreation(QDebugOverlayForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN20QDebugOverlayForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDebugOverlayForeign) -> None:
    """
    Notes what was given, for Qt's
    'QDebugOverlayForeign::QDebugOverlayForeign(const QDebugOverlayForeign
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdebugoverlayforeign.html#QDebugOverlayForeign

    Parameters
    ----------

    other : QDebugOverlayForeign
      Passed on as a value: Qt reads the C++ QDebugOverlayForeign, which
      stays Python's own.
    """
    #  QDebugOverlayForeign::QDebugOverlayForeign(const QDebugOverlayForeign
    #      &other)
    self._noteCreation(QDebugOverlayForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN20QDebugOverlayForeignC1ERKS_',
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
