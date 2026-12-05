"""
QPhongAlphaMaterialForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QPhongAlphaMaterialForeign to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QPhongAlphaMaterialForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPhongAlphaMaterialForeign: a plain Python object
  standing in front of one C++ QPhongAlphaMaterialForeign.

  C++ hands a QPhongAlphaMaterialForeign around as a copy, so every C++
  QPhongAlphaMaterialForeign behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QPhongAlphaMaterialForeign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QPhongAlphaMaterialForeign::qt_qmlMarker_foreign()': one of
    Qt's own inner workings.
  - Qt's 'QPhongAlphaMaterialForeign::~QPhongAlphaMaterialForeign()': the
    destructor: Python removes its C++ QPhongAlphaMaterialForeign by it, and
    has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QPhongAlphaMaterialForeign is created at the first use, not by
    'QPhongAlphaMaterialForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPhongAlphaMaterialForeign back gives a copy the
    ritual made for Python, in a new cute QPhongAlphaMaterialForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPhongAlphaMaterialForeign'

  #  Qt's '~QPhongAlphaMaterialForeign()'. Naming it makes this a value
  #  class: Python owns every C++ QPhongAlphaMaterialForeign behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QPhongAlphaMaterialForeignD1Ev'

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

  def __copy__(self) -> QPhongAlphaMaterialForeign:
    """
    Gives a new QPhongAlphaMaterialForeign made by Qt's copy constructor: a
    C++ QPhongAlphaMaterialForeign of its own, which Python owns, holding
    what this one holds.
    """
    return QPhongAlphaMaterialForeign(self)

  def __deepcopy__(self, memo: dict) -> QPhongAlphaMaterialForeign:
    """As '__copy__': C++ copies a QPhongAlphaMaterialForeign whole."""
    return QPhongAlphaMaterialForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPhongAlphaMaterialForeign::QPhongAlphaMaterialForeign()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qphongalphamaterialforeign.html
    """
    #  QPhongAlphaMaterialForeign::QPhongAlphaMaterialForeign()
    self._noteCreation(QPhongAlphaMaterialForeign, lambda: Rituals.callFrom(
        'Qt3DQuickExtras', 'ritual_ZN26QPhongAlphaMaterialForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPhongAlphaMaterialForeign) -> None:
    """
    Notes what was given, for Qt's
    'QPhongAlphaMaterialForeign::QPhongAlphaMaterialForeign(const
    QPhongAlphaMaterialForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qphongalphamaterialforeign.html

    Parameters
    ----------

    other : QPhongAlphaMaterialForeign
      Passed on as a value: Qt reads the C++ QPhongAlphaMaterialForeign,
      which stays Python's own.
    """
    #  QPhongAlphaMaterialForeign::QPhongAlphaMaterialForeign(const
    #      QPhongAlphaMaterialForeign &other)
    self._noteCreation(QPhongAlphaMaterialForeign, lambda: Rituals.callFrom(
        'Qt3DQuickExtras', 'ritual_ZN26QPhongAlphaMaterialForeignC1ERKS_',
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
