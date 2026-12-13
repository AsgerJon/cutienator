"""
QPropertyObserverBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qproperty.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QPropertyObserverBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPropertyObserverBase: a plain Python object standing
  in front of one C++ QPropertyObserverBase.

  C++ hands a QPropertyObserverBase around as a copy, so every C++
  QPropertyObserverBase behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPropertyObserverBase yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPropertyObserverBase::~QPropertyObserverBase()': the destructor:
    Python removes its C++ QPropertyObserverBase by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QPropertyObserverBase is created by 'QPropertyObserverBase(...)'
    at once where it is handed a cute object, a list, a map or memory, which
    Qt reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPropertyObserverBase back gives a copy the ritual
    made for Python, in a new cute QPropertyObserverBase.
  """

  #  The enums Qt writes inside QPropertyObserverBase, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class ObserverTag(CuteNum):
    """
    The enum 'QPropertyObserverBase::ObserverTag' of Qt, with the 4 names Qt
    gives in it.
    """

    ObserverNotifiesBinding = Kee[int](0)
    ObserverNotifiesChangeHandler = Kee[int](1)
    ObserverIsPlaceholder = Kee[int](2)
    ObserverIsAlias = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPropertyObserverBase'

  #  Qt's '~QPropertyObserverBase()'. Naming it makes this a value class:
  #  Python owns every C++ QPropertyObserverBase behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QPropertyObserverBaseD1Ev'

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

  def __copy__(self) -> QPropertyObserverBase:
    """
    Gives a new QPropertyObserverBase made by Qt's copy constructor: a C++
    QPropertyObserverBase of its own, which Python owns, holding what this
    one holds.
    """
    return QPropertyObserverBase(self)

  def __deepcopy__(self, memo: dict) -> QPropertyObserverBase:
    """As '__copy__': C++ copies a QPropertyObserverBase whole."""
    return QPropertyObserverBase(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPropertyObserverBase::QPropertyObserverBase()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyobserverbase.html#QPropertyObserverBase
    """
    #  QPropertyObserverBase::QPropertyObserverBase()
    self._noteCreation(QPropertyObserverBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN21QPropertyObserverBaseC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPropertyObserverBase) -> None:
    """
    Calls Qt's 'QPropertyObserverBase::QPropertyObserverBase(const
    QPropertyObserverBase &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyobserverbase.html#QPropertyObserverBase

    Parameters
    ----------

    other : QPropertyObserverBase
      Passed on as a value: Qt reads the C++ QPropertyObserverBase, which
      stays Python's own.
    """
    #  QPropertyObserverBase::QPropertyObserverBase(const
    #      QPropertyObserverBase &other)
    self._noteCreation(QPropertyObserverBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN21QPropertyObserverBaseC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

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
