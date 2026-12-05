"""
QFrameActionForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickLogic/6.12.0/Qt3DQuickLogic/private/qt3dquick3dlogicforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QFrameActionForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QFrameActionForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFrameActionForeign: a plain Python object standing
  in front of one C++ QFrameActionForeign.

  C++ hands a QFrameActionForeign around as a copy, so every C++
  QFrameActionForeign behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QFrameActionForeign yet. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QFrameActionForeign::qt_qmlMarker_foreign()': one of Qt's own
    inner workings.
  - Qt's 'QFrameActionForeign::~QFrameActionForeign()': the destructor:
    Python removes its C++ QFrameActionForeign by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QFrameActionForeign is created at the first use, not by
    'QFrameActionForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QFrameActionForeign back gives a copy the ritual made
    for Python, in a new cute QFrameActionForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFrameActionForeign'

  #  Qt's '~QFrameActionForeign()'. Naming it makes this a value class:
  #  Python owns every C++ QFrameActionForeign behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QFrameActionForeignD1Ev'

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

  def __copy__(self) -> QFrameActionForeign:
    """
    Gives a new QFrameActionForeign made by Qt's copy constructor: a C++
    QFrameActionForeign of its own, which Python owns, holding what this one
    holds.
    """
    return QFrameActionForeign(self)

  def __deepcopy__(self, memo: dict) -> QFrameActionForeign:
    """As '__copy__': C++ copies a QFrameActionForeign whole."""
    return QFrameActionForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QFrameActionForeign::QFrameActionForeign()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qframeactionforeign.html#QFrameActionForeign
    """
    #  QFrameActionForeign::QFrameActionForeign()
    self._noteCreation(QFrameActionForeign, lambda: Rituals.callFrom(
        'Qt3DQuickLogic', 'ritual_ZN19QFrameActionForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QFrameActionForeign) -> None:
    """
    Notes what was given, for Qt's
    'QFrameActionForeign::QFrameActionForeign(const QFrameActionForeign
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qframeactionforeign.html#QFrameActionForeign

    Parameters
    ----------

    other : QFrameActionForeign
      Passed on as a value: Qt reads the C++ QFrameActionForeign, which stays
      Python's own.
    """
    #  QFrameActionForeign::QFrameActionForeign(const QFrameActionForeign
    #      &other)
    self._noteCreation(QFrameActionForeign, lambda: Rituals.callFrom(
        'Qt3DQuickLogic', 'ritual_ZN19QFrameActionForeignC1ERKS_',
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
