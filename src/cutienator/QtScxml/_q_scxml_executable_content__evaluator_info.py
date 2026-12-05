"""
QScxmlExecutableContent::EvaluatorInfo binding of the Qt C++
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


class EvaluatorInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScxmlExecutableContent::EvaluatorInfo: a plain
  Python object standing in front of one C++
  QScxmlExecutableContent::EvaluatorInfo.

  C++ hands a QScxmlExecutableContent::EvaluatorInfo around as a copy, so
  every C++ QScxmlExecutableContent::EvaluatorInfo behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QScxmlExecutableContent::EvaluatorInfo yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QScxmlExecutableContent::EvaluatorInfo that Python can read are attributes,
  2 in all: 'expr', 'context'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScxmlExecutableContent::EvaluatorInfo::~EvaluatorInfo()': the
    destructor: Python removes its C++ QScxmlExecutableContent::EvaluatorInfo
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QScxmlExecutableContent::EvaluatorInfo is created at the first
    use, not by 'QScxmlExecutableContent::EvaluatorInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScxmlExecutableContent::EvaluatorInfo back gives a
    copy the ritual made for Python, in a new cute
    QScxmlExecutableContent::EvaluatorInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlExecutableContent::EvaluatorInfo'

  #  Qt's '~QScxmlExecutableContent::EvaluatorInfo()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QScxmlExecutableContent::EvaluatorInfo behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN23QScxmlExecutableContent13EvaluatorInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScxmlExecutableContent::EvaluatorInfo, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  expr = Field()
  context = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @expr.GET
  def _getExpr(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::EvaluatorInfo::expr'.
    """
    #  reads the data member StringId
    #      QScxmlExecutableContent::EvaluatorInfo::expr
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent13EvaluatorInfo4expr',
    )

  @context.GET
  def _getContext(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::EvaluatorInfo::context'.
    """
    #  reads the data member StringId
    #      QScxmlExecutableContent::EvaluatorInfo::context
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent13EvaluatorInfo7context',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @expr.SET
  def _setExpr(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::EvaluatorInfo::expr'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('expr', value, int)
    #  writes the data member StringId
    #      QScxmlExecutableContent::EvaluatorInfo::expr
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent13EvaluatorInfo4expr', value,
    )

  @context.SET
  def _setContext(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::EvaluatorInfo::context'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('context', value, int)
    #  writes the data member StringId
    #      QScxmlExecutableContent::EvaluatorInfo::context
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent13EvaluatorInfo7context', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> EvaluatorInfo:
    """
    Gives a new QScxmlExecutableContent::EvaluatorInfo made by Qt's copy
    constructor: a C++ QScxmlExecutableContent::EvaluatorInfo of its own,
    which Python owns, holding what this one holds.
    """
    return EvaluatorInfo(self)

  def __deepcopy__(self, memo: dict) -> EvaluatorInfo:
    """As '__copy__': C++ copies a QScxmlExecutableContent::EvaluatorInfo whole."""
    return EvaluatorInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlExecutableContent::EvaluatorInfo::EvaluatorInfo()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-evaluatorinfo.html
    """
    #  QScxmlExecutableContent::EvaluatorInfo::EvaluatorInfo()
    self._noteCreation(EvaluatorInfo, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN23QScxmlExecutableContent13EvaluatorInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: EvaluatorInfo) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlExecutableContent::EvaluatorInfo::EvaluatorInfo(const
    QScxmlExecutableContent::EvaluatorInfo &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-evaluatorinfo.html

    Parameters
    ----------

    other : EvaluatorInfo
      Passed on as a value: Qt reads the C++
      QScxmlExecutableContent::EvaluatorInfo, which stays Python's own.
    """
    #  QScxmlExecutableContent::EvaluatorInfo::EvaluatorInfo(const
    #      QScxmlExecutableContent::EvaluatorInfo &other)
    self._noteCreation(EvaluatorInfo, lambda: Rituals.callFrom(
        'QtScxml',
        'ritual_ZN23QScxmlExecutableContent13EvaluatorInfoC1ERKS0_',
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


#  Qt's 'QList<QScxmlExecutableContent::EvaluatorInfo>': the list of
#  QScxmlExecutableContent::EvaluatorInfo, which 'QList[EvaluatorInfo]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QScxmlExecutableContent::EvaluatorInfo.
QList.createSpecialization(
    EvaluatorInfo, 'value',
    make='ritual_list_make_QScxmlExecutableContent__EvaluatorInfo',
    add='ritual_list_add_QScxmlExecutableContent__EvaluatorInfo',
    size='ritual_list_size_QScxmlExecutableContent__EvaluatorInfo',
    at='ritual_list_at_QScxmlExecutableContent__EvaluatorInfo',
    drop='ritual_list_drop_QScxmlExecutableContent__EvaluatorInfo',
)
