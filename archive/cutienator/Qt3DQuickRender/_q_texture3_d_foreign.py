"""
QTexture3DForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QTexture3DForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QTexture3DForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTexture3DForeign: a plain Python object standing in
  front of one C++ QTexture3DForeign.

  C++ hands a QTexture3DForeign around as a copy, so every C++
  QTexture3DForeign behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QTexture3DForeign yet. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QTexture3DForeign::qt_qmlMarker_foreign()': one of Qt's own
    inner workings.
  - Qt's 'void QTexture3DForeign::qt_qmlMarker_extended()': one of Qt's own
    inner workings.
  - Qt's 'QTexture3DForeign::~QTexture3DForeign()': the destructor: Python
    removes its C++ QTexture3DForeign by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QTexture3DForeign is created at the first use, not by
    'QTexture3DForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTexture3DForeign back gives a copy the ritual made
    for Python, in a new cute QTexture3DForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTexture3DForeign'

  #  Qt's '~QTexture3DForeign()'. Naming it makes this a value class: Python
  #  owns every C++ QTexture3DForeign behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QTexture3DForeignD1Ev'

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

  def __copy__(self) -> QTexture3DForeign:
    """
    Gives a new QTexture3DForeign made by Qt's copy constructor: a C++
    QTexture3DForeign of its own, which Python owns, holding what this one
    holds.
    """
    return QTexture3DForeign(self)

  def __deepcopy__(self, memo: dict) -> QTexture3DForeign:
    """As '__copy__': C++ copies a QTexture3DForeign whole."""
    return QTexture3DForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QTexture3DForeign::QTexture3DForeign()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexture3dforeign.html#QTexture3DForeign
    """
    #  QTexture3DForeign::QTexture3DForeign()
    self._noteCreation(QTexture3DForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN17QTexture3DForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTexture3DForeign) -> None:
    """
    Notes what was given, for Qt's
    'QTexture3DForeign::QTexture3DForeign(const QTexture3DForeign &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexture3dforeign.html#QTexture3DForeign

    Parameters
    ----------

    other : QTexture3DForeign
      Passed on as a value: Qt reads the C++ QTexture3DForeign, which stays
      Python's own.
    """
    #  QTexture3DForeign::QTexture3DForeign(const QTexture3DForeign &other)
    self._noteCreation(QTexture3DForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN17QTexture3DForeignC1ERKS_',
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
