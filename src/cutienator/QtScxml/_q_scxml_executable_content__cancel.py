"""
QScxmlExecutableContent::Cancel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QScxmlExecutableContent::Cancel to be private: it declares the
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


class Cancel(QScxmlExecutableContent.Instruction):
  """
  The cute side of Qt's QScxmlExecutableContent::Cancel: a plain Python
  object standing in front of one C++ QScxmlExecutableContent::Cancel.

  It is built on the cute 'QScxmlExecutableContent::Instruction', as Qt's
  QScxmlExecutableContent::Cancel is built on Qt's
  QScxmlExecutableContent::Instruction, and has everything that class has.

  C++ hands a QScxmlExecutableContent::Cancel around as a copy, so every C++
  QScxmlExecutableContent::Cancel behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QScxmlExecutableContent::Cancel that has a ritual
  and that Python can call so far, 2 names in all: 'kind', 'size'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QScxmlExecutableContent::Cancel that Python can read are attributes, 2 in
  all: 'sendid', 'sendidexpr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScxmlExecutableContent::Cancel::~Cancel()': the destructor: Python
    removes its C++ QScxmlExecutableContent::Cancel by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QScxmlExecutableContent::Cancel is created at the first use, not
    by 'QScxmlExecutableContent::Cancel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScxmlExecutableContent::Cancel back gives a copy the
    ritual made for Python, in a new cute QScxmlExecutableContent::Cancel.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def kind() -> QScxmlExecutableContent.Instruction.InstructionType:
    """
    Calls Qt's 'InstructionType QScxmlExecutableContent::Cancel::kind()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-cancel.html#kind

    Returns
    -------

    QScxmlExecutableContent.Instruction.InstructionType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QScxmlExecutableContent.Instruction.InstructionType(number)' gives.
    """
    #  InstructionType QScxmlExecutableContent::Cancel::kind()
    return QScxmlExecutableContent.Instruction.InstructionType(
        Rituals.callFrom(
            'QtScxml', 'ritual_ZN23QScxmlExecutableContent6Cancel4kindEv',
        ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlExecutableContent::Cancel'

  #  Qt's '~QScxmlExecutableContent::Cancel()'. Naming it makes this a value
  #  class: Python owns every C++ QScxmlExecutableContent::Cancel behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QScxmlExecutableContent6CancelD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScxmlExecutableContent::Cancel, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  sendid = Field()
  sendidexpr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sendid.GET
  def _getSendid(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::Cancel::sendid'.
    """
    #  reads the data member StringId QScxmlExecutableContent::Cancel::sendid
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent6Cancel6sendid',
    )

  @sendidexpr.GET
  def _getSendidexpr(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlExecutableContent::Cancel::sendidexpr'.
    """
    #  reads the data member EvaluatorId
    #      QScxmlExecutableContent::Cancel::sendidexpr
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent6Cancel10sendidexpr',
    )

  def size(self) -> int:
    """
    Calls Qt's 'int QScxmlExecutableContent::Cancel::size() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-cancel.html#size
    """
    #  int QScxmlExecutableContent::Cancel::size() const
    return self.uglySide.call(
        'ritual_ZNK23QScxmlExecutableContent6Cancel4sizeEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sendid.SET
  def _setSendid(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::Cancel::sendid'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sendid', value, int)
    #  writes the data member StringId
    #      QScxmlExecutableContent::Cancel::sendid
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent6Cancel6sendid', value,
    )

  @sendidexpr.SET
  def _setSendidexpr(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlExecutableContent::Cancel::sendidexpr'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sendidexpr', value, int)
    #  writes the data member EvaluatorId
    #      QScxmlExecutableContent::Cancel::sendidexpr
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent6Cancel10sendidexpr', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Cancel:
    """
    Gives a new QScxmlExecutableContent::Cancel made by Qt's copy
    constructor: a C++ QScxmlExecutableContent::Cancel of its own, which
    Python owns, holding what this one holds.
    """
    return Cancel(self)

  def __deepcopy__(self, memo: dict) -> Cancel:
    """As '__copy__': C++ copies a QScxmlExecutableContent::Cancel whole."""
    return Cancel(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlExecutableContent::Cancel::Cancel()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-cancel.html#Cancel
    """
    #  QScxmlExecutableContent::Cancel::Cancel()
    self._noteCreation(Cancel, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN23QScxmlExecutableContent6CancelC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Cancel) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlExecutableContent::Cancel::Cancel(const
    QScxmlExecutableContent::Cancel &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-cancel.html#Cancel

    Parameters
    ----------

    other : Cancel
      Passed on as a value: Qt reads the C++ QScxmlExecutableContent::Cancel,
      which stays Python's own.
    """
    #  QScxmlExecutableContent::Cancel::Cancel(const
    #      QScxmlExecutableContent::Cancel &other)
    self._noteCreation(Cancel, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN23QScxmlExecutableContent6CancelC1ERKS0_',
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
