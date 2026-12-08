"""
QNoDepthMaskForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QNoDepthMaskForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QNoDepthMaskForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QNoDepthMaskForeign: a plain Python object standing
  in front of one C++ QNoDepthMaskForeign.

  C++ hands a QNoDepthMaskForeign around as a copy, so every C++
  QNoDepthMaskForeign behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QNoDepthMaskForeign yet. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QNoDepthMaskForeign::qt_qmlMarker_foreign()': one of Qt's own
    inner workings.
  - Qt's 'QNoDepthMaskForeign::~QNoDepthMaskForeign()': the destructor:
    Python removes its C++ QNoDepthMaskForeign by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QNoDepthMaskForeign is created at the first use, not by
    'QNoDepthMaskForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QNoDepthMaskForeign back gives a copy the ritual made
    for Python, in a new cute QNoDepthMaskForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNoDepthMaskForeign'

  #  Qt's '~QNoDepthMaskForeign()'. Naming it makes this a value class:
  #  Python owns every C++ QNoDepthMaskForeign behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QNoDepthMaskForeignD1Ev'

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

  def __copy__(self) -> QNoDepthMaskForeign:
    """
    Gives a new QNoDepthMaskForeign made by Qt's copy constructor: a C++
    QNoDepthMaskForeign of its own, which Python owns, holding what this one
    holds.
    """
    return QNoDepthMaskForeign(self)

  def __deepcopy__(self, memo: dict) -> QNoDepthMaskForeign:
    """As '__copy__': C++ copies a QNoDepthMaskForeign whole."""
    return QNoDepthMaskForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QNoDepthMaskForeign::QNoDepthMaskForeign()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnodepthmaskforeign.html#QNoDepthMaskForeign
    """
    #  QNoDepthMaskForeign::QNoDepthMaskForeign()
    self._noteCreation(QNoDepthMaskForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN19QNoDepthMaskForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QNoDepthMaskForeign) -> None:
    """
    Notes what was given, for Qt's
    'QNoDepthMaskForeign::QNoDepthMaskForeign(const QNoDepthMaskForeign
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnodepthmaskforeign.html#QNoDepthMaskForeign

    Parameters
    ----------

    other : QNoDepthMaskForeign
      Passed on as a value: Qt reads the C++ QNoDepthMaskForeign, which stays
      Python's own.
    """
    #  QNoDepthMaskForeign::QNoDepthMaskForeign(const QNoDepthMaskForeign
    #      &other)
    self._noteCreation(QNoDepthMaskForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN19QNoDepthMaskForeignC1ERKS_',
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
