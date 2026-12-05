"""
QScxmlExecutableContent::DoneData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QScxmlExecutableContent::DoneData to be private: it declares the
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


class DoneData(QScxmlExecutableContent.Instruction):
  """
  The cute side of Qt's QScxmlExecutableContent::DoneData: a plain Python
  object standing in front of one C++ QScxmlExecutableContent::DoneData.

  It is built on the cute 'QScxmlExecutableContent::Instruction', as Qt's
  QScxmlExecutableContent::DoneData is built on Qt's
  QScxmlExecutableContent::Instruction, and has everything that class has.

  C++ hands a QScxmlExecutableContent::DoneData around as a copy, so every
  C++ QScxmlExecutableContent::DoneData behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QScxmlExecutableContent::DoneData that has a ritual
  and that Python can call so far, 1 name in all: 'kind'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QScxmlExecutableContent::DoneData that Python can read are attributes, 3 in
  all: 'location', 'contents', 'expr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScxmlExecutableContent::DoneData::~DoneData()': the destructor:
    Python removes its C++ QScxmlExecutableContent::DoneData by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QScxmlExecutableContent::DoneData is created at the first use,
    not by 'QScxmlExecutableContent::DoneData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScxmlExecutableContent::DoneData back gives a copy
    the ritual made for Python, in a new cute
    QScxmlExecutableContent::DoneData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def kind() -> QScxmlExecutableContent.Instruction.InstructionType:
    """
    Calls Qt's 'InstructionType QScxmlExecutableContent::DoneData::kind()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-donedata.html#kind

    Returns
    -------

    QScxmlExecutableContent.Instruction.InstructionType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QScxmlExecutableContent.Instruction.InstructionType(number)' gives.
    """
    #  InstructionType QScxmlExecutableContent::DoneData::kind()
    return QScxmlExecutableContent.Instruction.InstructionType(
        Rituals.callFrom(
            'QtScxml', 'ritual_ZN23QScxmlExecutableContent8DoneData4kindEv',
        ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlExecutableContent::DoneData'

  #  Qt's '~QScxmlExecutableContent::DoneData()'. Naming it makes this a
  #  value class: Python owns every C++ QScxmlExecutableContent::DoneData
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QScxmlExecutableContent8DoneDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScxmlExecutableContent::DoneData, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  location = Field()
  contents = Field()
  expr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @location.GET
  def _getLocation(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::DoneData::location'.
    """
    #  reads the data member StringId
    #      QScxmlExecutableContent::DoneData::location
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent8DoneData8location',
    )

  @contents.GET
  def _getContents(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::DoneData::contents'.
    """
    #  reads the data member StringId
    #      QScxmlExecutableContent::DoneData::contents
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent8DoneData8contents',
    )

  @expr.GET
  def _getExpr(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlExecutableContent::DoneData::expr'.
    """
    #  reads the data member EvaluatorId
    #      QScxmlExecutableContent::DoneData::expr
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent8DoneData4expr',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @location.SET
  def _setLocation(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::DoneData::location'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('location', value, int)
    #  writes the data member StringId
    #      QScxmlExecutableContent::DoneData::location
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent8DoneData8location', value,
    )

  @contents.SET
  def _setContents(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::DoneData::contents'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('contents', value, int)
    #  writes the data member StringId
    #      QScxmlExecutableContent::DoneData::contents
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent8DoneData8contents', value,
    )

  @expr.SET
  def _setExpr(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlExecutableContent::DoneData::expr'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('expr', value, int)
    #  writes the data member EvaluatorId
    #      QScxmlExecutableContent::DoneData::expr
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent8DoneData4expr', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> DoneData:
    """
    Gives a new QScxmlExecutableContent::DoneData made by Qt's copy
    constructor: a C++ QScxmlExecutableContent::DoneData of its own, which
    Python owns, holding what this one holds.
    """
    return DoneData(self)

  def __deepcopy__(self, memo: dict) -> DoneData:
    """As '__copy__': C++ copies a QScxmlExecutableContent::DoneData whole."""
    return DoneData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlExecutableContent::DoneData::DoneData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-donedata.html#DoneData
    """
    #  QScxmlExecutableContent::DoneData::DoneData()
    self._noteCreation(DoneData, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN23QScxmlExecutableContent8DoneDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: DoneData) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlExecutableContent::DoneData::DoneData(const
    QScxmlExecutableContent::DoneData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-donedata.html#DoneData

    Parameters
    ----------

    other : DoneData
      Passed on as a value: Qt reads the C++
      QScxmlExecutableContent::DoneData, which stays Python's own.
    """
    #  QScxmlExecutableContent::DoneData::DoneData(const
    #      QScxmlExecutableContent::DoneData &other)
    self._noteCreation(DoneData, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN23QScxmlExecutableContent8DoneDataC1ERKS0_',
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
