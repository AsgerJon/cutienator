"""
QAbstractPlatformSpecificInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qplatformmediaintegration_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QAbstractPlatformSpecificInterface to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QAbstractPlatformSpecificInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAbstractPlatformSpecificInterface: a plain Python
  object standing in front of one C++ QAbstractPlatformSpecificInterface.

  C++ hands a QAbstractPlatformSpecificInterface around as a copy, so every
  C++ QAbstractPlatformSpecificInterface behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QAbstractPlatformSpecificInterface yet. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QAbstractPlatformSpecificInterface::~QAbstractPlatformSpecificInterface(
    )': the destructor: Python removes its C++
    QAbstractPlatformSpecificInterface by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QAbstractPlatformSpecificInterface is created at the first use,
    not by 'QAbstractPlatformSpecificInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QAbstractPlatformSpecificInterface back gives a copy
    the ritual made for Python, in a new cute
    QAbstractPlatformSpecificInterface.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractPlatformSpecificInterface'

  #  Qt's '~QAbstractPlatformSpecificInterface()'. Naming it makes this a
  #  value class: Python owns every C++ QAbstractPlatformSpecificInterface
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN34QAbstractPlatformSpecificInterfaceD1Ev'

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

  def __copy__(self) -> QAbstractPlatformSpecificInterface:
    """
    Gives a new QAbstractPlatformSpecificInterface made by Qt's copy
    constructor: a C++ QAbstractPlatformSpecificInterface of its own, which
    Python owns, holding what this one holds.
    """
    return QAbstractPlatformSpecificInterface(self)

  def __deepcopy__(self, memo: dict) -> QAbstractPlatformSpecificInterface:
    """As '__copy__': C++ copies a QAbstractPlatformSpecificInterface whole."""
    return QAbstractPlatformSpecificInterface(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractPlatformSpecificInterface::QAbstractPlatformSpecificInterface(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractplatformspecificinterface.html
    """
    #  QAbstractPlatformSpecificInterface::
    #      QAbstractPlatformSpecificInterface()
    self._noteCreation(
        QAbstractPlatformSpecificInterface, lambda: Rituals.callFrom(
            'QtMultimedia',
            'ritual_ZN34QAbstractPlatformSpecificInterfaceC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QAbstractPlatformSpecificInterface) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractPlatformSpecificInterface::QAbstractPlatformSpecificInterface(
    const QAbstractPlatformSpecificInterface &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractplatformspecificinterface.html

    Parameters
    ----------

    other : QAbstractPlatformSpecificInterface
      Passed on as a value: Qt reads the C++
      QAbstractPlatformSpecificInterface, which stays Python's own.
    """
    #  QAbstractPlatformSpecificInterface::
    #      QAbstractPlatformSpecificInterface(const
    #      QAbstractPlatformSpecificInterface &other)
    self._noteCreation(
        QAbstractPlatformSpecificInterface, lambda: Rituals.callFrom(
            'QtMultimedia',
            'ritual_ZN34QAbstractPlatformSpecificInterfaceC1ERKS_',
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
