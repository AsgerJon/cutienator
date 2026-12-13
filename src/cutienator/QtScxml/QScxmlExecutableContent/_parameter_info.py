"""
QScxmlExecutableContent::ParameterInfo binding of the Qt C++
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

from ...cute import CuteMixin, MetaCute
from ...occult import Rituals
from ...QtCore import QList


class ParameterInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScxmlExecutableContent::ParameterInfo: a plain
  Python object standing in front of one C++
  QScxmlExecutableContent::ParameterInfo.

  C++ hands a QScxmlExecutableContent::ParameterInfo around as a copy, so
  every C++ QScxmlExecutableContent::ParameterInfo behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QScxmlExecutableContent::ParameterInfo yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QScxmlExecutableContent::ParameterInfo that Python can read are attributes,
  3 in all: 'name', 'expr', 'location'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScxmlExecutableContent::ParameterInfo::~ParameterInfo()': the
    destructor: Python removes its C++ QScxmlExecutableContent::ParameterInfo
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QScxmlExecutableContent::ParameterInfo is created by
    'QScxmlExecutableContent::ParameterInfo(...)' at once where it is handed
    a cute object, a list, a map or memory, which Qt reads as it is then, as
    C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScxmlExecutableContent::ParameterInfo back gives a
    copy the ritual made for Python, in a new cute
    QScxmlExecutableContent::ParameterInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlExecutableContent::ParameterInfo'

  #  Qt's '~QScxmlExecutableContent::ParameterInfo()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QScxmlExecutableContent::ParameterInfo behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN23QScxmlExecutableContent13ParameterInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScxmlExecutableContent::ParameterInfo, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  name = Field()
  expr = Field()
  location = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::ParameterInfo::name'.
    """
    #  reads the data member StringId
    #      QScxmlExecutableContent::ParameterInfo::name
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent13ParameterInfo4name',
    )

  @expr.GET
  def _getExpr(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlExecutableContent::ParameterInfo::expr'.
    """
    #  reads the data member EvaluatorId
    #      QScxmlExecutableContent::ParameterInfo::expr
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent13ParameterInfo4expr',
    )

  @location.GET
  def _getLocation(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::ParameterInfo::location'.
    """
    #  reads the data member StringId
    #      QScxmlExecutableContent::ParameterInfo::location
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent13ParameterInfo8location',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::ParameterInfo::name'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('name', value, int)
    #  writes the data member StringId
    #      QScxmlExecutableContent::ParameterInfo::name
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent13ParameterInfo4name', value,
    )

  @expr.SET
  def _setExpr(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlExecutableContent::ParameterInfo::expr'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('expr', value, int)
    #  writes the data member EvaluatorId
    #      QScxmlExecutableContent::ParameterInfo::expr
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent13ParameterInfo4expr', value,
    )

  @location.SET
  def _setLocation(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::ParameterInfo::location'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('location', value, int)
    #  writes the data member StringId
    #      QScxmlExecutableContent::ParameterInfo::location
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent13ParameterInfo8location',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ParameterInfo:
    """
    Gives a new QScxmlExecutableContent::ParameterInfo made by Qt's copy
    constructor: a C++ QScxmlExecutableContent::ParameterInfo of its own,
    which Python owns, holding what this one holds.
    """
    return ParameterInfo(self)

  def __deepcopy__(self, memo: dict) -> ParameterInfo:
    """As '__copy__': C++ copies a QScxmlExecutableContent::ParameterInfo whole."""
    return ParameterInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlExecutableContent::ParameterInfo::ParameterInfo()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-parameterinfo.html
    """
    #  QScxmlExecutableContent::ParameterInfo::ParameterInfo()
    self._noteCreation(ParameterInfo, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN23QScxmlExecutableContent13ParameterInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ParameterInfo) -> None:
    """
    Calls Qt's 'QScxmlExecutableContent::ParameterInfo::ParameterInfo(const
    QScxmlExecutableContent::ParameterInfo &other)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-parameterinfo.html

    Parameters
    ----------

    other : ParameterInfo
      Passed on as a value: Qt reads the C++
      QScxmlExecutableContent::ParameterInfo, which stays Python's own.
    """
    #  QScxmlExecutableContent::ParameterInfo::ParameterInfo(const
    #      QScxmlExecutableContent::ParameterInfo &other)
    self._noteCreation(ParameterInfo, lambda: Rituals.callFrom(
        'QtScxml',
        'ritual_ZN23QScxmlExecutableContent13ParameterInfoC1ERKS0_',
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


#  Qt's 'QList<QScxmlExecutableContent::ParameterInfo>': the list of
#  QScxmlExecutableContent::ParameterInfo, which 'QList[ParameterInfo]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QScxmlExecutableContent::ParameterInfo.
QList.createSpecialization(
    ParameterInfo, 'value',
    make='ritual_list_make_QScxmlExecutableContent__ParameterInfo',
    add='ritual_list_add_QScxmlExecutableContent__ParameterInfo',
    size='ritual_list_size_QScxmlExecutableContent__ParameterInfo',
    at='ritual_list_at_QScxmlExecutableContent__ParameterInfo',
    drop='ritual_list_drop_QScxmlExecutableContent__ParameterInfo',
)
