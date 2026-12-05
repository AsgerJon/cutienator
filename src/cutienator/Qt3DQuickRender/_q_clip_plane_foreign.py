"""
QClipPlaneForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QClipPlaneForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QClipPlaneForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QClipPlaneForeign: a plain Python object standing in
  front of one C++ QClipPlaneForeign.

  C++ hands a QClipPlaneForeign around as a copy, so every C++
  QClipPlaneForeign behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QClipPlaneForeign yet. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QClipPlaneForeign::qt_qmlMarker_foreign()': one of Qt's own
    inner workings.
  - Qt's 'QClipPlaneForeign::~QClipPlaneForeign()': the destructor: Python
    removes its C++ QClipPlaneForeign by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QClipPlaneForeign is created at the first use, not by
    'QClipPlaneForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QClipPlaneForeign back gives a copy the ritual made
    for Python, in a new cute QClipPlaneForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QClipPlaneForeign'

  #  Qt's '~QClipPlaneForeign()'. Naming it makes this a value class: Python
  #  owns every C++ QClipPlaneForeign behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QClipPlaneForeignD1Ev'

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

  def __copy__(self) -> QClipPlaneForeign:
    """
    Gives a new QClipPlaneForeign made by Qt's copy constructor: a C++
    QClipPlaneForeign of its own, which Python owns, holding what this one
    holds.
    """
    return QClipPlaneForeign(self)

  def __deepcopy__(self, memo: dict) -> QClipPlaneForeign:
    """As '__copy__': C++ copies a QClipPlaneForeign whole."""
    return QClipPlaneForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QClipPlaneForeign::QClipPlaneForeign()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qclipplaneforeign.html#QClipPlaneForeign
    """
    #  QClipPlaneForeign::QClipPlaneForeign()
    self._noteCreation(QClipPlaneForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN17QClipPlaneForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QClipPlaneForeign) -> None:
    """
    Notes what was given, for Qt's
    'QClipPlaneForeign::QClipPlaneForeign(const QClipPlaneForeign &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qclipplaneforeign.html#QClipPlaneForeign

    Parameters
    ----------

    other : QClipPlaneForeign
      Passed on as a value: Qt reads the C++ QClipPlaneForeign, which stays
      Python's own.
    """
    #  QClipPlaneForeign::QClipPlaneForeign(const QClipPlaneForeign &other)
    self._noteCreation(QClipPlaneForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN17QClipPlaneForeignC1ERKS_',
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
