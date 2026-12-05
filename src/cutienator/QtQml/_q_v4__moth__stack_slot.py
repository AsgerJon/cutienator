"""
QV4::Moth::StackSlot binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::Moth::StackSlot to be private: it declares the class in a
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


class StackSlot(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Moth::StackSlot: a plain Python object standing
  in front of one C++ QV4::Moth::StackSlot.

  C++ hands a QV4::Moth::StackSlot around as a copy, so every C++
  QV4::Moth::StackSlot behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::Moth::StackSlot that has a ritual and that
  Python can call so far, 2 names in all: 'createRegister', 'stackSlot'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QV4::Moth::StackSlot that Python can read are attributes, 1 in all:
  'index'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'int QV4::Moth::StackSlot::operator int() const': an operator Python
    has no name for.
  - Qt's 'QV4::Moth::StackSlot::~StackSlot()': the destructor: Python removes
    its C++ QV4::Moth::StackSlot by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::Moth::StackSlot is created at the first use, not by
    'QV4::Moth::StackSlot(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Moth::StackSlot back gives a copy the ritual
    made for Python, in a new cute QV4::Moth::StackSlot.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int)
  def createRegister(index: int) -> StackSlot:
    """
    Calls Qt's 'StackSlot QV4::Moth::StackSlot::createRegister(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-moth-stackslot.html#createRegister

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    StackSlot
      A new cute QV4::Moth::StackSlot around the copy Qt gave back. Python
      owns it.
    """
    #  StackSlot QV4::Moth::StackSlot::createRegister(int index)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Moth9StackSlot14createRegisterEi', index,
    )
    return StackSlot._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Moth::StackSlot'

  #  Qt's '~QV4::Moth::StackSlot()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::Moth::StackSlot behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV44Moth9StackSlotD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Moth::StackSlot, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  index = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.GET
  def _getIndex(self) -> int:
    """
    Reads Qt's data member 'int QV4::Moth::StackSlot::index'.
    """
    #  reads the data member int QV4::Moth::StackSlot::index
    return self.uglySide.call('ritual_get_3QV44Moth9StackSlot5index')

  def stackSlot(self) -> int:
    """
    Calls Qt's 'int QV4::Moth::StackSlot::stackSlot() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-moth-stackslot.html#stackSlot
    """
    #  int QV4::Moth::StackSlot::stackSlot() const
    return self.uglySide.call('ritual_ZNK3QV44Moth9StackSlot9stackSlotEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.SET
  def _setIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::Moth::StackSlot::index'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('index', value, int)
    #  writes the data member int QV4::Moth::StackSlot::index
    self.uglySide.call('ritual_set_3QV44Moth9StackSlot5index', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> StackSlot:
    """
    Gives a new QV4::Moth::StackSlot made by Qt's copy constructor: a C++
    QV4::Moth::StackSlot of its own, which Python owns, holding what this one
    holds.
    """
    return StackSlot(self)

  def __deepcopy__(self, memo: dict) -> StackSlot:
    """As '__copy__': C++ copies a QV4::Moth::StackSlot whole."""
    return StackSlot(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QV4::Moth::StackSlot::StackSlot()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-moth-stackslot.html#StackSlot
    """
    #  QV4::Moth::StackSlot::StackSlot()
    self._noteCreation(StackSlot, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Moth9StackSlotC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: StackSlot) -> None:
    """
    Notes what was given, for Qt's 'QV4::Moth::StackSlot::StackSlot(const
    QV4::Moth::StackSlot &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-moth-stackslot.html#StackSlot

    Parameters
    ----------

    other : StackSlot
      Passed on as a value: Qt reads the C++ QV4::Moth::StackSlot, which
      stays Python's own.
    """
    #  QV4::Moth::StackSlot::StackSlot(const QV4::Moth::StackSlot &other)
    self._noteCreation(StackSlot, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Moth9StackSlotC1ERKS1_',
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
