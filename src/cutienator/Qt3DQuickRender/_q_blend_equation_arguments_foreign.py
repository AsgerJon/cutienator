"""
QBlendEquationArgumentsForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QBlendEquationArgumentsForeign to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QBlendEquationArgumentsForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBlendEquationArgumentsForeign: a plain Python object
  standing in front of one C++ QBlendEquationArgumentsForeign.

  C++ hands a QBlendEquationArgumentsForeign around as a copy, so every C++
  QBlendEquationArgumentsForeign behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QBlendEquationArgumentsForeign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QBlendEquationArgumentsForeign::qt_qmlMarker_foreign()': one
    of Qt's own inner workings.
  - Qt's 'QBlendEquationArgumentsForeign::~QBlendEquationArgumentsForeign()':
    the destructor: Python removes its C++ QBlendEquationArgumentsForeign by
    it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QBlendEquationArgumentsForeign is created at the first use, not
    by 'QBlendEquationArgumentsForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QBlendEquationArgumentsForeign back gives a copy the
    ritual made for Python, in a new cute QBlendEquationArgumentsForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBlendEquationArgumentsForeign'

  #  Qt's '~QBlendEquationArgumentsForeign()'. Naming it makes this a value
  #  class: Python owns every C++ QBlendEquationArgumentsForeign behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN30QBlendEquationArgumentsForeignD1Ev'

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

  def __copy__(self) -> QBlendEquationArgumentsForeign:
    """
    Gives a new QBlendEquationArgumentsForeign made by Qt's copy constructor:
    a C++ QBlendEquationArgumentsForeign of its own, which Python owns,
    holding what this one holds.
    """
    return QBlendEquationArgumentsForeign(self)

  def __deepcopy__(self, memo: dict) -> QBlendEquationArgumentsForeign:
    """As '__copy__': C++ copies a QBlendEquationArgumentsForeign whole."""
    return QBlendEquationArgumentsForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QBlendEquationArgumentsForeign::QBlendEquationArgumentsForeign()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qblendequationargumentsforeign.html
    """
    #  QBlendEquationArgumentsForeign::QBlendEquationArgumentsForeign()
    self._noteCreation(
        QBlendEquationArgumentsForeign, lambda: Rituals.callFrom(
            'Qt3DQuickRender',
            'ritual_ZN30QBlendEquationArgumentsForeignC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QBlendEquationArgumentsForeign) -> None:
    """
    Notes what was given, for Qt's
    'QBlendEquationArgumentsForeign::QBlendEquationArgumentsForeign(const
    QBlendEquationArgumentsForeign &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qblendequationargumentsforeign.html

    Parameters
    ----------

    other : QBlendEquationArgumentsForeign
      Passed on as a value: Qt reads the C++ QBlendEquationArgumentsForeign,
      which stays Python's own.
    """
    #  QBlendEquationArgumentsForeign::QBlendEquationArgumentsForeign(const
    #      QBlendEquationArgumentsForeign &other)
    self._noteCreation(
        QBlendEquationArgumentsForeign, lambda: Rituals.callFrom(
            'Qt3DQuickRender',
            'ritual_ZN30QBlendEquationArgumentsForeignC1ERKS_',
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
