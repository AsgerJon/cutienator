"""
QScxmlExecutableContent::Raise binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QScxmlExecutableContent::Raise to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QScxmlExecutableContent


class Raise(QScxmlExecutableContent.Instruction):
  """
  The cute side of Qt's QScxmlExecutableContent::Raise: a plain Python object
  standing in front of one C++ QScxmlExecutableContent::Raise.

  It is built on the cute 'QScxmlExecutableContent::Instruction', as Qt's
  QScxmlExecutableContent::Raise is built on Qt's
  QScxmlExecutableContent::Instruction, and has everything that class has.

  C++ hands a QScxmlExecutableContent::Raise around as a copy, so every C++
  QScxmlExecutableContent::Raise behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QScxmlExecutableContent::Raise that has a ritual and
  that Python can call so far, 2 names in all: 'kind', 'size'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QScxmlExecutableContent::Raise that Python can read are attributes, 1 in
  all: 'event'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScxmlExecutableContent::Raise::~Raise()': the destructor: Python
    removes its C++ QScxmlExecutableContent::Raise by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QScxmlExecutableContent::Raise is created at the first use, not
    by 'QScxmlExecutableContent::Raise(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScxmlExecutableContent::Raise back gives a copy the
    ritual made for Python, in a new cute QScxmlExecutableContent::Raise.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def kind() -> QScxmlExecutableContent.Instruction.InstructionType:
    """
    Calls Qt's 'InstructionType QScxmlExecutableContent::Raise::kind()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-raise.html#kind

    Returns
    -------

    QScxmlExecutableContent.Instruction.InstructionType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QScxmlExecutableContent.Instruction.InstructionType(number)' gives.
    """
    #  InstructionType QScxmlExecutableContent::Raise::kind()
    return QScxmlExecutableContent.Instruction.InstructionType(
        Rituals.callFrom(
            'QtScxml', 'ritual_ZN23QScxmlExecutableContent5Raise4kindEv',
        ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlExecutableContent::Raise'

  #  Qt's '~QScxmlExecutableContent::Raise()'. Naming it makes this a value
  #  class: Python owns every C++ QScxmlExecutableContent::Raise behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QScxmlExecutableContent5RaiseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScxmlExecutableContent::Raise, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  event = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @event.GET
  def _getEvent(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::Raise::event'.
    """
    #  reads the data member StringId QScxmlExecutableContent::Raise::event
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent5Raise5event',
    )

  def size(self) -> int:
    """
    Calls Qt's 'int QScxmlExecutableContent::Raise::size() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-raise.html#size
    """
    #  int QScxmlExecutableContent::Raise::size() const
    return self.uglySide.call(
        'ritual_ZNK23QScxmlExecutableContent5Raise4sizeEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @event.SET
  def _setEvent(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::Raise::event'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('event', value, int)
    #  writes the data member StringId QScxmlExecutableContent::Raise::event
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent5Raise5event', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Raise:
    """
    Gives a new QScxmlExecutableContent::Raise made by Qt's copy constructor:
    a C++ QScxmlExecutableContent::Raise of its own, which Python owns,
    holding what this one holds.
    """
    return Raise(self)

  def __deepcopy__(self, memo: dict) -> Raise:
    """As '__copy__': C++ copies a QScxmlExecutableContent::Raise whole."""
    return Raise(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QScxmlExecutableContent::Raise::Raise()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-raise.html#Raise
    """
    #  QScxmlExecutableContent::Raise::Raise()
    self._noteCreation(Raise, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN23QScxmlExecutableContent5RaiseC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Raise) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlExecutableContent::Raise::Raise(const
    QScxmlExecutableContent::Raise &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-raise.html#Raise

    Parameters
    ----------

    other : Raise
      Passed on as a value: Qt reads the C++ QScxmlExecutableContent::Raise,
      which stays Python's own.
    """
    #  QScxmlExecutableContent::Raise::Raise(const
    #      QScxmlExecutableContent::Raise &other)
    self._noteCreation(Raise, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN23QScxmlExecutableContent5RaiseC1ERKS0_',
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
