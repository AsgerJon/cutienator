"""
QSGGeometryNodePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgnode_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QSGGeometryNodePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QSGBasicGeometryNodePrivate


class QSGGeometryNodePrivate(QSGBasicGeometryNodePrivate):
  """
  The cute side of Qt's QSGGeometryNodePrivate: a plain Python object
  standing in front of one C++ QSGGeometryNodePrivate.

  It is built on the cute 'QSGBasicGeometryNodePrivate', as Qt's
  QSGGeometryNodePrivate is built on Qt's QSGBasicGeometryNodePrivate, and
  has everything that class has.

  C++ hands a QSGGeometryNodePrivate around as a copy, so every C++
  QSGGeometryNodePrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSGGeometryNodePrivate yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGGeometryNodePrivate::~QSGGeometryNodePrivate()': the destructor:
    Python removes its C++ QSGGeometryNodePrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSGGeometryNodePrivate is created at the first use, not by
    'QSGGeometryNodePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGGeometryNodePrivate back gives a copy the ritual
    made for Python, in a new cute QSGGeometryNodePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGGeometryNodePrivate'

  #  Qt's '~QSGGeometryNodePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QSGGeometryNodePrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QSGGeometryNodePrivateD1Ev'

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

  def __copy__(self) -> QSGGeometryNodePrivate:
    """
    Gives a new QSGGeometryNodePrivate made by Qt's copy constructor: a C++
    QSGGeometryNodePrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QSGGeometryNodePrivate(self)

  def __deepcopy__(self, memo: dict) -> QSGGeometryNodePrivate:
    """As '__copy__': C++ copies a QSGGeometryNodePrivate whole."""
    return QSGGeometryNodePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSGGeometryNodePrivate::QSGGeometryNodePrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometrynodeprivate.html#QSGGeometryNodePrivate
    """
    #  QSGGeometryNodePrivate::QSGGeometryNodePrivate()
    self._noteCreation(QSGGeometryNodePrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN22QSGGeometryNodePrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSGGeometryNodePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QSGGeometryNodePrivate::QSGGeometryNodePrivate(const
    QSGGeometryNodePrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometrynodeprivate.html#QSGGeometryNodePrivate

    Parameters
    ----------

    other : QSGGeometryNodePrivate
      Passed on as a value: Qt reads the C++ QSGGeometryNodePrivate, which
      stays Python's own.
    """
    #  QSGGeometryNodePrivate::QSGGeometryNodePrivate(const
    #      QSGGeometryNodePrivate &other)
    self._noteCreation(QSGGeometryNodePrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN22QSGGeometryNodePrivateC1ERKS_',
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
