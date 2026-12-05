"""
QFirstPersonCameraControllerForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QFirstPersonCameraControllerForeign to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QFirstPersonCameraControllerForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFirstPersonCameraControllerForeign: a plain Python
  object standing in front of one C++ QFirstPersonCameraControllerForeign.

  C++ hands a QFirstPersonCameraControllerForeign around as a copy, so every
  C++ QFirstPersonCameraControllerForeign behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QFirstPersonCameraControllerForeign yet. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QFirstPersonCameraControllerForeign::qt_qmlMarker_foreign()':
    one of Qt's own inner workings.
  - Qt's 'QFirstPersonCameraControllerForeign::
    ~QFirstPersonCameraControllerForeign()': the destructor: Python removes
    its C++ QFirstPersonCameraControllerForeign by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QFirstPersonCameraControllerForeign is created at the first use,
    not by 'QFirstPersonCameraControllerForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QFirstPersonCameraControllerForeign back gives a copy
    the ritual made for Python, in a new cute
    QFirstPersonCameraControllerForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFirstPersonCameraControllerForeign'

  #  Qt's '~QFirstPersonCameraControllerForeign()'. Naming it makes this a
  #  value class: Python owns every C++ QFirstPersonCameraControllerForeign
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN35QFirstPersonCameraControllerForeignD1Ev'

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

  def __copy__(self) -> QFirstPersonCameraControllerForeign:
    """
    Gives a new QFirstPersonCameraControllerForeign made by Qt's copy
    constructor: a C++ QFirstPersonCameraControllerForeign of its own, which
    Python owns, holding what this one holds.
    """
    return QFirstPersonCameraControllerForeign(self)

  def __deepcopy__(self, memo: dict) -> QFirstPersonCameraControllerForeign:
    """As '__copy__': C++ copies a QFirstPersonCameraControllerForeign whole."""
    return QFirstPersonCameraControllerForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QFirstPersonCameraControllerForeign::
    QFirstPersonCameraControllerForeign()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfirstpersoncameracontrollerforeign.html
    """
    #  QFirstPersonCameraControllerForeign::
    #      QFirstPersonCameraControllerForeign()
    self._noteCreation(
        QFirstPersonCameraControllerForeign, lambda: Rituals.callFrom(
            'Qt3DQuickExtras',
            'ritual_ZN35QFirstPersonCameraControllerForeignC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QFirstPersonCameraControllerForeign) -> None:
    """
    Notes what was given, for Qt's 'QFirstPersonCameraControllerForeign::
    QFirstPersonCameraControllerForeign(const
    QFirstPersonCameraControllerForeign &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfirstpersoncameracontrollerforeign.html

    Parameters
    ----------

    other : QFirstPersonCameraControllerForeign
      Passed on as a value: Qt reads the C++
      QFirstPersonCameraControllerForeign, which stays Python's own.
    """
    #  QFirstPersonCameraControllerForeign::
    #      QFirstPersonCameraControllerForeign(const
    #      QFirstPersonCameraControllerForeign &other)
    self._noteCreation(
        QFirstPersonCameraControllerForeign, lambda: Rituals.callFrom(
            'Qt3DQuickExtras',
            'ritual_ZN35QFirstPersonCameraControllerForeignC1ERKS_',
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
