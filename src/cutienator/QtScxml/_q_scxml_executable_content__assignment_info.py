"""
QScxmlExecutableContent::AssignmentInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/qscxmlexecutablecontent.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class AssignmentInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScxmlExecutableContent::AssignmentInfo: a plain
  Python object standing in front of one C++
  QScxmlExecutableContent::AssignmentInfo.

  C++ hands a QScxmlExecutableContent::AssignmentInfo around as a copy, so
  every C++ QScxmlExecutableContent::AssignmentInfo behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QScxmlExecutableContent::AssignmentInfo yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QScxmlExecutableContent::AssignmentInfo that Python can read are
  attributes, 3 in all: 'dest', 'expr', 'context'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScxmlExecutableContent::AssignmentInfo::~AssignmentInfo()': the
    destructor: Python removes its C++
    QScxmlExecutableContent::AssignmentInfo by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QScxmlExecutableContent::AssignmentInfo is created at the first
    use, not by 'QScxmlExecutableContent::AssignmentInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScxmlExecutableContent::AssignmentInfo back gives a
    copy the ritual made for Python, in a new cute
    QScxmlExecutableContent::AssignmentInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlExecutableContent::AssignmentInfo'

  #  Qt's '~QScxmlExecutableContent::AssignmentInfo()'. Naming it makes this
  #  a value class: Python owns every C++
  #  QScxmlExecutableContent::AssignmentInfo behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN23QScxmlExecutableContent14AssignmentInfoD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScxmlExecutableContent::AssignmentInfo, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  dest = Field()
  expr = Field()
  context = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dest.GET
  def _getDest(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::AssignmentInfo::dest'.
    """
    #  reads the data member StringId
    #      QScxmlExecutableContent::AssignmentInfo::dest
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent14AssignmentInfo4dest',
    )

  @expr.GET
  def _getExpr(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::AssignmentInfo::expr'.
    """
    #  reads the data member StringId
    #      QScxmlExecutableContent::AssignmentInfo::expr
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent14AssignmentInfo4expr',
    )

  @context.GET
  def _getContext(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::AssignmentInfo::context'.
    """
    #  reads the data member StringId
    #      QScxmlExecutableContent::AssignmentInfo::context
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent14AssignmentInfo7context',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dest.SET
  def _setDest(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::AssignmentInfo::dest'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dest', value, int)
    #  writes the data member StringId
    #      QScxmlExecutableContent::AssignmentInfo::dest
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent14AssignmentInfo4dest', value,
    )

  @expr.SET
  def _setExpr(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::AssignmentInfo::expr'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('expr', value, int)
    #  writes the data member StringId
    #      QScxmlExecutableContent::AssignmentInfo::expr
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent14AssignmentInfo4expr', value,
    )

  @context.SET
  def _setContext(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::AssignmentInfo::context'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('context', value, int)
    #  writes the data member StringId
    #      QScxmlExecutableContent::AssignmentInfo::context
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent14AssignmentInfo7context',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> AssignmentInfo:
    """
    Gives a new QScxmlExecutableContent::AssignmentInfo made by Qt's copy
    constructor: a C++ QScxmlExecutableContent::AssignmentInfo of its own,
    which Python owns, holding what this one holds.
    """
    return AssignmentInfo(self)

  def __deepcopy__(self, memo: dict) -> AssignmentInfo:
    """As '__copy__': C++ copies a QScxmlExecutableContent::AssignmentInfo whole."""
    return AssignmentInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlExecutableContent::AssignmentInfo::AssignmentInfo()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-assignmentinfo.html
    """
    #  QScxmlExecutableContent::AssignmentInfo::AssignmentInfo()
    self._noteCreation(AssignmentInfo, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN23QScxmlExecutableContent14AssignmentInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: AssignmentInfo) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlExecutableContent::AssignmentInfo::AssignmentInfo(const
    QScxmlExecutableContent::AssignmentInfo &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-assignmentinfo.html

    Parameters
    ----------

    other : AssignmentInfo
      Passed on as a value: Qt reads the C++
      QScxmlExecutableContent::AssignmentInfo, which stays Python's own.
    """
    #  QScxmlExecutableContent::AssignmentInfo::AssignmentInfo(const
    #      QScxmlExecutableContent::AssignmentInfo &other)
    self._noteCreation(AssignmentInfo, lambda: Rituals.callFrom(
        'QtScxml',
        'ritual_ZN23QScxmlExecutableContent14AssignmentInfoC1ERKS0_',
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


#  Qt's 'QList<QScxmlExecutableContent::AssignmentInfo>': the list of
#  QScxmlExecutableContent::AssignmentInfo, which 'QList[AssignmentInfo]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QScxmlExecutableContent::AssignmentInfo.
QList.createSpecialization(
    AssignmentInfo, 'value',
    make='ritual_list_make_QScxmlExecutableContent__AssignmentInfo',
    add='ritual_list_add_QScxmlExecutableContent__AssignmentInfo',
    size='ritual_list_size_QScxmlExecutableContent__AssignmentInfo',
    at='ritual_list_at_QScxmlExecutableContent__AssignmentInfo',
    drop='ritual_list_drop_QScxmlExecutableContent__AssignmentInfo',
)
