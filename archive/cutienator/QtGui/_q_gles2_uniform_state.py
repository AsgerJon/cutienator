"""
QGles2UniformState binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QGles2UniformState to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QGles2UniformState(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGles2UniformState: a plain Python object standing in
  front of one C++ QGles2UniformState.

  C++ hands a QGles2UniformState around as a copy, so every C++
  QGles2UniformState behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QGles2UniformState yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QGles2UniformState that
  Python can read are attributes, 1 in all: 'componentCount'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGles2UniformState::~QGles2UniformState()': the destructor: Python
    removes its C++ QGles2UniformState by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QGles2UniformState is created at the first use, not by
    'QGles2UniformState(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGles2UniformState back gives a copy the ritual made
    for Python, in a new cute QGles2UniformState.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGles2UniformState'

  #  Qt's '~QGles2UniformState()'. Naming it makes this a value class: Python
  #  owns every C++ QGles2UniformState behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QGles2UniformStateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGles2UniformState, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  componentCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @componentCount.GET
  def _getComponentCount(self) -> int:
    """
    Reads Qt's data member 'int QGles2UniformState::componentCount'.
    """
    #  reads the data member int QGles2UniformState::componentCount
    return self.uglySide.call(
        'ritual_get_18QGles2UniformState14componentCount',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @componentCount.SET
  def _setComponentCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGles2UniformState::componentCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('componentCount', value, int)
    #  writes the data member int QGles2UniformState::componentCount
    self.uglySide.call(
        'ritual_set_18QGles2UniformState14componentCount', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGles2UniformState:
    """
    Gives a new QGles2UniformState made by Qt's copy constructor: a C++
    QGles2UniformState of its own, which Python owns, holding what this one
    holds.
    """
    return QGles2UniformState(self)

  def __deepcopy__(self, memo: dict) -> QGles2UniformState:
    """As '__copy__': C++ copies a QGles2UniformState whole."""
    return QGles2UniformState(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGles2UniformState::QGles2UniformState()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2uniformstate.html#QGles2UniformState
    """
    #  QGles2UniformState::QGles2UniformState()
    self._noteCreation(QGles2UniformState, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QGles2UniformStateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGles2UniformState) -> None:
    """
    Notes what was given, for Qt's
    'QGles2UniformState::QGles2UniformState(const QGles2UniformState
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2uniformstate.html#QGles2UniformState

    Parameters
    ----------

    other : QGles2UniformState
      Passed on as a value: Qt reads the C++ QGles2UniformState, which stays
      Python's own.
    """
    #  QGles2UniformState::QGles2UniformState(const QGles2UniformState
    #      &other)
    self._noteCreation(QGles2UniformState, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QGles2UniformStateC1ERKS_',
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
