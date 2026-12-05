"""
QExtrudedTextMeshForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QExtrudedTextMeshForeign to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QExtrudedTextMeshForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QExtrudedTextMeshForeign: a plain Python object
  standing in front of one C++ QExtrudedTextMeshForeign.

  C++ hands a QExtrudedTextMeshForeign around as a copy, so every C++
  QExtrudedTextMeshForeign behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QExtrudedTextMeshForeign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QExtrudedTextMeshForeign::qt_qmlMarker_foreign()': one of Qt's
    own inner workings.
  - Qt's 'QExtrudedTextMeshForeign::~QExtrudedTextMeshForeign()': the
    destructor: Python removes its C++ QExtrudedTextMeshForeign by it, and
    has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QExtrudedTextMeshForeign is created at the first use, not by
    'QExtrudedTextMeshForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QExtrudedTextMeshForeign back gives a copy the ritual
    made for Python, in a new cute QExtrudedTextMeshForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QExtrudedTextMeshForeign'

  #  Qt's '~QExtrudedTextMeshForeign()'. Naming it makes this a value class:
  #  Python owns every C++ QExtrudedTextMeshForeign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QExtrudedTextMeshForeignD1Ev'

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

  def __copy__(self) -> QExtrudedTextMeshForeign:
    """
    Gives a new QExtrudedTextMeshForeign made by Qt's copy constructor: a C++
    QExtrudedTextMeshForeign of its own, which Python owns, holding what this
    one holds.
    """
    return QExtrudedTextMeshForeign(self)

  def __deepcopy__(self, memo: dict) -> QExtrudedTextMeshForeign:
    """As '__copy__': C++ copies a QExtrudedTextMeshForeign whole."""
    return QExtrudedTextMeshForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QExtrudedTextMeshForeign::QExtrudedTextMeshForeign()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qextrudedtextmeshforeign.html
    """
    #  QExtrudedTextMeshForeign::QExtrudedTextMeshForeign()
    self._noteCreation(QExtrudedTextMeshForeign, lambda: Rituals.callFrom(
        'Qt3DQuickExtras', 'ritual_ZN24QExtrudedTextMeshForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QExtrudedTextMeshForeign) -> None:
    """
    Notes what was given, for Qt's
    'QExtrudedTextMeshForeign::QExtrudedTextMeshForeign(const
    QExtrudedTextMeshForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qextrudedtextmeshforeign.html

    Parameters
    ----------

    other : QExtrudedTextMeshForeign
      Passed on as a value: Qt reads the C++ QExtrudedTextMeshForeign, which
      stays Python's own.
    """
    #  QExtrudedTextMeshForeign::QExtrudedTextMeshForeign(const
    #      QExtrudedTextMeshForeign &other)
    self._noteCreation(QExtrudedTextMeshForeign, lambda: Rituals.callFrom(
        'Qt3DQuickExtras', 'ritual_ZN24QExtrudedTextMeshForeignC1ERKS_',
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
