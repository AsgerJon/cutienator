"""
QtPrivate::QBindableInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qproperty.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QBindableInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::QBindableInterface: a plain Python object
  standing in front of one C++ QtPrivate::QBindableInterface.

  C++ hands a QtPrivate::QBindableInterface around as a copy, so every C++
  QtPrivate::QBindableInterface behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QtPrivate::QBindableInterface yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::QBindableInterface::~QBindableInterface()': the
    destructor: Python removes its C++ QtPrivate::QBindableInterface by it,
    and has no other use for it.
  - Qt's 'reads the data member Getter
    QtPrivate::QBindableInterface::getter': gives a type Python has no way to
    take yet.
  - Qt's 'reads the data member Setter
    QtPrivate::QBindableInterface::setter': gives a type Python has no way to
    take yet.
  - Qt's 'reads the data member BindingGetter
    QtPrivate::QBindableInterface::getBinding': gives a type Python has no
    way to take yet.
  - Qt's 'reads the data member BindingSetter
    QtPrivate::QBindableInterface::setBinding': gives a type Python has no
    way to take yet.
  - Qt's 'reads the data member MakeBinding
    QtPrivate::QBindableInterface::makeBinding': gives a type Python has no
    way to take yet.
  - Qt's 'reads the data member SetObserver
    QtPrivate::QBindableInterface::setObserver': gives a type Python has no
    way to take yet.
  - Qt's 'reads the data member GetMetaType
    QtPrivate::QBindableInterface::metaType': gives a type Python has no way
    to take yet.

  What to expect
  --------------

  - The C++ QtPrivate::QBindableInterface is created at the first use, not by
    'QtPrivate::QBindableInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::QBindableInterface back gives a copy the
    ritual made for Python, in a new cute QtPrivate::QBindableInterface.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::QBindableInterface'

  #  Qt's '~QtPrivate::QBindableInterface()'. Naming it makes this a value
  #  class: Python owns every C++ QtPrivate::QBindableInterface behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate18QBindableInterfaceD1Ev'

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

  def __copy__(self) -> QBindableInterface:
    """
    Gives a new QtPrivate::QBindableInterface made by Qt's copy constructor:
    a C++ QtPrivate::QBindableInterface of its own, which Python owns,
    holding what this one holds.
    """
    return QBindableInterface(self)

  def __deepcopy__(self, memo: dict) -> QBindableInterface:
    """As '__copy__': C++ copies a QtPrivate::QBindableInterface whole."""
    return QBindableInterface(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QBindableInterface::QBindableInterface()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qbindableinterface.html
    """
    #  QtPrivate::QBindableInterface::QBindableInterface()
    self._noteCreation(QBindableInterface, lambda: Rituals.call(
        'ritual_ZN9QtPrivate18QBindableInterfaceC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QBindableInterface) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QBindableInterface::QBindableInterface(const
    QtPrivate::QBindableInterface &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qbindableinterface.html

    Parameters
    ----------

    other : QBindableInterface
      Passed on as a value: Qt reads the C++ QtPrivate::QBindableInterface,
      which stays Python's own.
    """
    #  QtPrivate::QBindableInterface::QBindableInterface(const
    #      QtPrivate::QBindableInterface &other)
    self._noteCreation(QBindableInterface, lambda: Rituals.call(
        'ritual_ZN9QtPrivate18QBindableInterfaceC1ERKS0_',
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
