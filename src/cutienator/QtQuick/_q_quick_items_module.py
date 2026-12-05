"""
QQuickItemsModule binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickitemsmodule_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickItemsModule to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QQuickItemsModule(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickItemsModule: a plain Python object standing in
  front of one C++ QQuickItemsModule.

  C++ hands a QQuickItemsModule around as a copy, so every C++
  QQuickItemsModule behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickItemsModule that has a ritual and that Python
  can call so far, 1 name in all: 'defineModule'. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickItemsModule::~QQuickItemsModule()': the destructor: Python
    removes its C++ QQuickItemsModule by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQuickItemsModule is created at the first use, not by
    'QQuickItemsModule(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickItemsModule back gives a copy the ritual made
    for Python, in a new cute QQuickItemsModule.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def defineModule() -> None:
    """
    Calls Qt's 'void QQuickItemsModule::defineModule()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemsmodule.html#defineModule
    """
    #  void QQuickItemsModule::defineModule()
    Rituals.callFrom(
        'QtQuick', 'ritual_ZN17QQuickItemsModule12defineModuleEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickItemsModule'

  #  Qt's '~QQuickItemsModule()'. Naming it makes this a value class: Python
  #  owns every C++ QQuickItemsModule behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QQuickItemsModuleD1Ev'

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

  def __copy__(self) -> QQuickItemsModule:
    """
    Gives a new QQuickItemsModule made by Qt's copy constructor: a C++
    QQuickItemsModule of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickItemsModule(self)

  def __deepcopy__(self, memo: dict) -> QQuickItemsModule:
    """As '__copy__': C++ copies a QQuickItemsModule whole."""
    return QQuickItemsModule(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQuickItemsModule::QQuickItemsModule()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemsmodule.html#QQuickItemsModule
    """
    #  QQuickItemsModule::QQuickItemsModule()
    self._noteCreation(QQuickItemsModule, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN17QQuickItemsModuleC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickItemsModule) -> None:
    """
    Notes what was given, for Qt's
    'QQuickItemsModule::QQuickItemsModule(const QQuickItemsModule &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemsmodule.html#QQuickItemsModule

    Parameters
    ----------

    other : QQuickItemsModule
      Passed on as a value: Qt reads the C++ QQuickItemsModule, which stays
      Python's own.
    """
    #  QQuickItemsModule::QQuickItemsModule(const QQuickItemsModule &other)
    self._noteCreation(QQuickItemsModule, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN17QQuickItemsModuleC1ERKS_',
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
