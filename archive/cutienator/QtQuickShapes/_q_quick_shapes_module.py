"""
QQuickShapesModule binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshape_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickShapesModule to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QQuickShapesModule(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickShapesModule: a plain Python object standing in
  front of one C++ QQuickShapesModule.

  C++ hands a QQuickShapesModule around as a copy, so every C++
  QQuickShapesModule behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickShapesModule that has a ritual and that Python
  can call so far, 1 name in all: 'defineModule'. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickShapesModule::~QQuickShapesModule()': the destructor: Python
    removes its C++ QQuickShapesModule by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQuickShapesModule is created at the first use, not by
    'QQuickShapesModule(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickShapesModule back gives a copy the ritual made
    for Python, in a new cute QQuickShapesModule.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def defineModule() -> None:
    """
    Calls Qt's 'void QQuickShapesModule::defineModule()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesmodule.html#defineModule
    """
    #  void QQuickShapesModule::defineModule()
    Rituals.callFrom(
        'QtQuickShapes', 'ritual_ZN18QQuickShapesModule12defineModuleEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickShapesModule'

  #  Qt's '~QQuickShapesModule()'. Naming it makes this a value class: Python
  #  owns every C++ QQuickShapesModule behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QQuickShapesModuleD1Ev'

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

  def __copy__(self) -> QQuickShapesModule:
    """
    Gives a new QQuickShapesModule made by Qt's copy constructor: a C++
    QQuickShapesModule of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickShapesModule(self)

  def __deepcopy__(self, memo: dict) -> QQuickShapesModule:
    """As '__copy__': C++ copies a QQuickShapesModule whole."""
    return QQuickShapesModule(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickShapesModule::QQuickShapesModule()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesmodule.html#QQuickShapesModule
    """
    #  QQuickShapesModule::QQuickShapesModule()
    self._noteCreation(QQuickShapesModule, lambda: Rituals.callFrom(
        'QtQuickShapes', 'ritual_ZN18QQuickShapesModuleC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickShapesModule) -> None:
    """
    Notes what was given, for Qt's
    'QQuickShapesModule::QQuickShapesModule(const QQuickShapesModule
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapesmodule.html#QQuickShapesModule

    Parameters
    ----------

    other : QQuickShapesModule
      Passed on as a value: Qt reads the C++ QQuickShapesModule, which stays
      Python's own.
    """
    #  QQuickShapesModule::QQuickShapesModule(const QQuickShapesModule
    #      &other)
    self._noteCreation(QQuickShapesModule, lambda: Rituals.callFrom(
        'QtQuickShapes', 'ritual_ZN18QQuickShapesModuleC1ERKS_',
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
