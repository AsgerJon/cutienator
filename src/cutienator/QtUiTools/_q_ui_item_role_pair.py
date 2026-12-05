"""
QUiItemRolePair binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtUiTools/6.12.0/QtUiTools/private/quiloader_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QUiItemRolePair to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QUiItemRolePair(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QUiItemRolePair: a plain Python object standing in
  front of one C++ QUiItemRolePair.

  C++ hands a QUiItemRolePair around as a copy, so every C++ QUiItemRolePair
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QUiItemRolePair yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QUiItemRolePair that Python
  can read are attributes, 2 in all: 'realRole', 'shadowRole'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QUiItemRolePair::~QUiItemRolePair()': the destructor: Python
    removes its C++ QUiItemRolePair by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QUiItemRolePair is created at the first use, not by
    'QUiItemRolePair(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QUiItemRolePair back gives a copy the ritual made for
    Python, in a new cute QUiItemRolePair.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QUiItemRolePair'

  #  Qt's '~QUiItemRolePair()'. Naming it makes this a value class: Python
  #  owns every C++ QUiItemRolePair behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QUiItemRolePairD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QUiItemRolePair, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  realRole = Field()
  shadowRole = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @realRole.GET
  def _getRealRole(self) -> int:
    """
    Reads Qt's data member 'int QUiItemRolePair::realRole'.
    """
    #  reads the data member int QUiItemRolePair::realRole
    return self.uglySide.call('ritual_get_15QUiItemRolePair8realRole')

  @shadowRole.GET
  def _getShadowRole(self) -> int:
    """
    Reads Qt's data member 'int QUiItemRolePair::shadowRole'.
    """
    #  reads the data member int QUiItemRolePair::shadowRole
    return self.uglySide.call('ritual_get_15QUiItemRolePair10shadowRole')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @realRole.SET
  def _setRealRole(self, value: int) -> None:
    """
    Writes Qt's data member 'int QUiItemRolePair::realRole'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('realRole', value, int)
    #  writes the data member int QUiItemRolePair::realRole
    self.uglySide.call('ritual_set_15QUiItemRolePair8realRole', value)

  @shadowRole.SET
  def _setShadowRole(self, value: int) -> None:
    """
    Writes Qt's data member 'int QUiItemRolePair::shadowRole'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('shadowRole', value, int)
    #  writes the data member int QUiItemRolePair::shadowRole
    self.uglySide.call('ritual_set_15QUiItemRolePair10shadowRole', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QUiItemRolePair:
    """
    Gives a new QUiItemRolePair made by Qt's copy constructor: a C++
    QUiItemRolePair of its own, which Python owns, holding what this one
    holds.
    """
    return QUiItemRolePair(self)

  def __deepcopy__(self, memo: dict) -> QUiItemRolePair:
    """As '__copy__': C++ copies a QUiItemRolePair whole."""
    return QUiItemRolePair(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QUiItemRolePair::QUiItemRolePair()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/quiitemrolepair.html#QUiItemRolePair
    """
    #  QUiItemRolePair::QUiItemRolePair()
    self._noteCreation(QUiItemRolePair, lambda: Rituals.callFrom(
        'QtUiTools', 'ritual_ZN15QUiItemRolePairC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QUiItemRolePair) -> None:
    """
    Notes what was given, for Qt's 'QUiItemRolePair::QUiItemRolePair(const
    QUiItemRolePair &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/quiitemrolepair.html#QUiItemRolePair

    Parameters
    ----------

    other : QUiItemRolePair
      Passed on as a value: Qt reads the C++ QUiItemRolePair, which stays
      Python's own.
    """
    #  QUiItemRolePair::QUiItemRolePair(const QUiItemRolePair &other)
    self._noteCreation(QUiItemRolePair, lambda: Rituals.callFrom(
        'QtUiTools', 'ritual_ZN15QUiItemRolePairC1ERKS_',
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
