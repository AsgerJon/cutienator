"""
QCameraSelectorForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCameraSelectorForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QCameraSelectorForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCameraSelectorForeign: a plain Python object
  standing in front of one C++ QCameraSelectorForeign.

  C++ hands a QCameraSelectorForeign around as a copy, so every C++
  QCameraSelectorForeign behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCameraSelectorForeign yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QCameraSelectorForeign::qt_qmlMarker_foreign()': one of Qt's
    own inner workings.
  - Qt's 'void QCameraSelectorForeign::qt_qmlMarker_extended()': one of Qt's
    own inner workings.
  - Qt's 'QCameraSelectorForeign::~QCameraSelectorForeign()': the destructor:
    Python removes its C++ QCameraSelectorForeign by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QCameraSelectorForeign is created at the first use, not by
    'QCameraSelectorForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCameraSelectorForeign back gives a copy the ritual
    made for Python, in a new cute QCameraSelectorForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCameraSelectorForeign'

  #  Qt's '~QCameraSelectorForeign()'. Naming it makes this a value class:
  #  Python owns every C++ QCameraSelectorForeign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QCameraSelectorForeignD1Ev'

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

  def __copy__(self) -> QCameraSelectorForeign:
    """
    Gives a new QCameraSelectorForeign made by Qt's copy constructor: a C++
    QCameraSelectorForeign of its own, which Python owns, holding what this
    one holds.
    """
    return QCameraSelectorForeign(self)

  def __deepcopy__(self, memo: dict) -> QCameraSelectorForeign:
    """As '__copy__': C++ copies a QCameraSelectorForeign whole."""
    return QCameraSelectorForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCameraSelectorForeign::QCameraSelectorForeign()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcameraselectorforeign.html#QCameraSelectorForeign
    """
    #  QCameraSelectorForeign::QCameraSelectorForeign()
    self._noteCreation(QCameraSelectorForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN22QCameraSelectorForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCameraSelectorForeign) -> None:
    """
    Notes what was given, for Qt's
    'QCameraSelectorForeign::QCameraSelectorForeign(const
    QCameraSelectorForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcameraselectorforeign.html#QCameraSelectorForeign

    Parameters
    ----------

    other : QCameraSelectorForeign
      Passed on as a value: Qt reads the C++ QCameraSelectorForeign, which
      stays Python's own.
    """
    #  QCameraSelectorForeign::QCameraSelectorForeign(const
    #      QCameraSelectorForeign &other)
    self._noteCreation(QCameraSelectorForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN22QCameraSelectorForeignC1ERKS_',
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
