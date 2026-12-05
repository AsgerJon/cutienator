"""
QClipBlendValueForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QClipBlendValueForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QClipBlendValueForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QClipBlendValueForeign: a plain Python object
  standing in front of one C++ QClipBlendValueForeign.

  C++ hands a QClipBlendValueForeign around as a copy, so every C++
  QClipBlendValueForeign behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QClipBlendValueForeign yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QClipBlendValueForeign::qt_qmlMarker_foreign()': one of Qt's
    own inner workings.
  - Qt's 'QClipBlendValueForeign::~QClipBlendValueForeign()': the destructor:
    Python removes its C++ QClipBlendValueForeign by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QClipBlendValueForeign is created at the first use, not by
    'QClipBlendValueForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QClipBlendValueForeign back gives a copy the ritual
    made for Python, in a new cute QClipBlendValueForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QClipBlendValueForeign'

  #  Qt's '~QClipBlendValueForeign()'. Naming it makes this a value class:
  #  Python owns every C++ QClipBlendValueForeign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QClipBlendValueForeignD1Ev'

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

  def __copy__(self) -> QClipBlendValueForeign:
    """
    Gives a new QClipBlendValueForeign made by Qt's copy constructor: a C++
    QClipBlendValueForeign of its own, which Python owns, holding what this
    one holds.
    """
    return QClipBlendValueForeign(self)

  def __deepcopy__(self, memo: dict) -> QClipBlendValueForeign:
    """As '__copy__': C++ copies a QClipBlendValueForeign whole."""
    return QClipBlendValueForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QClipBlendValueForeign::QClipBlendValueForeign()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qclipblendvalueforeign.html#QClipBlendValueForeign
    """
    #  QClipBlendValueForeign::QClipBlendValueForeign()
    self._noteCreation(QClipBlendValueForeign, lambda: Rituals.callFrom(
        'Qt3DQuickAnimation', 'ritual_ZN22QClipBlendValueForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QClipBlendValueForeign) -> None:
    """
    Notes what was given, for Qt's
    'QClipBlendValueForeign::QClipBlendValueForeign(const
    QClipBlendValueForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qclipblendvalueforeign.html#QClipBlendValueForeign

    Parameters
    ----------

    other : QClipBlendValueForeign
      Passed on as a value: Qt reads the C++ QClipBlendValueForeign, which
      stays Python's own.
    """
    #  QClipBlendValueForeign::QClipBlendValueForeign(const
    #      QClipBlendValueForeign &other)
    self._noteCreation(QClipBlendValueForeign, lambda: Rituals.callFrom(
        'Qt3DQuickAnimation', 'ritual_ZN22QClipBlendValueForeignC1ERKS_',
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
