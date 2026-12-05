"""
QSGBasicGeometryNodePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgnode_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QSGBasicGeometryNodePrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QSGNodePrivate


class QSGBasicGeometryNodePrivate(QSGNodePrivate):
  """
  The cute side of Qt's QSGBasicGeometryNodePrivate: a plain Python object
  standing in front of one C++ QSGBasicGeometryNodePrivate.

  It is built on the cute 'QSGNodePrivate', as Qt's
  QSGBasicGeometryNodePrivate is built on Qt's QSGNodePrivate, and has
  everything that class has.

  C++ hands a QSGBasicGeometryNodePrivate around as a copy, so every C++
  QSGBasicGeometryNodePrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QSGBasicGeometryNodePrivate yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGBasicGeometryNodePrivate::~QSGBasicGeometryNodePrivate()': the
    destructor: Python removes its C++ QSGBasicGeometryNodePrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QSGBasicGeometryNodePrivate is created at the first use, not by
    'QSGBasicGeometryNodePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGBasicGeometryNodePrivate back gives a copy the
    ritual made for Python, in a new cute QSGBasicGeometryNodePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGBasicGeometryNodePrivate'

  #  Qt's '~QSGBasicGeometryNodePrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QSGBasicGeometryNodePrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QSGBasicGeometryNodePrivateD1Ev'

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

  def __copy__(self) -> QSGBasicGeometryNodePrivate:
    """
    Gives a new QSGBasicGeometryNodePrivate made by Qt's copy constructor: a
    C++ QSGBasicGeometryNodePrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QSGBasicGeometryNodePrivate(self)

  def __deepcopy__(self, memo: dict) -> QSGBasicGeometryNodePrivate:
    """As '__copy__': C++ copies a QSGBasicGeometryNodePrivate whole."""
    return QSGBasicGeometryNodePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSGBasicGeometryNodePrivate::QSGBasicGeometryNodePrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicgeometrynodeprivate.html
    """
    #  QSGBasicGeometryNodePrivate::QSGBasicGeometryNodePrivate()
    self._noteCreation(QSGBasicGeometryNodePrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN27QSGBasicGeometryNodePrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSGBasicGeometryNodePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QSGBasicGeometryNodePrivate::QSGBasicGeometryNodePrivate(const
    QSGBasicGeometryNodePrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicgeometrynodeprivate.html

    Parameters
    ----------

    other : QSGBasicGeometryNodePrivate
      Passed on as a value: Qt reads the C++ QSGBasicGeometryNodePrivate,
      which stays Python's own.
    """
    #  QSGBasicGeometryNodePrivate::QSGBasicGeometryNodePrivate(const
    #      QSGBasicGeometryNodePrivate &other)
    self._noteCreation(QSGBasicGeometryNodePrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN27QSGBasicGeometryNodePrivateC1ERKS_',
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
