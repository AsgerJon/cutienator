"""
QScxmlExecutableContent::ForeachInfo binding of the Qt C++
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


class ForeachInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScxmlExecutableContent::ForeachInfo: a plain Python
  object standing in front of one C++ QScxmlExecutableContent::ForeachInfo.

  C++ hands a QScxmlExecutableContent::ForeachInfo around as a copy, so every
  C++ QScxmlExecutableContent::ForeachInfo behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QScxmlExecutableContent::ForeachInfo yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QScxmlExecutableContent::ForeachInfo that Python can read are attributes, 4
  in all: 'array', 'item', 'index', 'context'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScxmlExecutableContent::ForeachInfo::~ForeachInfo()': the
    destructor: Python removes its C++ QScxmlExecutableContent::ForeachInfo
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QScxmlExecutableContent::ForeachInfo is created at the first use,
    not by 'QScxmlExecutableContent::ForeachInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScxmlExecutableContent::ForeachInfo back gives a
    copy the ritual made for Python, in a new cute
    QScxmlExecutableContent::ForeachInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlExecutableContent::ForeachInfo'

  #  Qt's '~QScxmlExecutableContent::ForeachInfo()'. Naming it makes this a
  #  value class: Python owns every C++ QScxmlExecutableContent::ForeachInfo
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QScxmlExecutableContent11ForeachInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScxmlExecutableContent::ForeachInfo, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  array = Field()
  item = Field()
  index = Field()
  context = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @array.GET
  def _getArray(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::ForeachInfo::array'.
    """
    #  reads the data member StringId
    #      QScxmlExecutableContent::ForeachInfo::array
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent11ForeachInfo5array',
    )

  @item.GET
  def _getItem(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::ForeachInfo::item'.
    """
    #  reads the data member StringId
    #      QScxmlExecutableContent::ForeachInfo::item
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent11ForeachInfo4item',
    )

  @index.GET
  def _getIndex(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::ForeachInfo::index'.
    """
    #  reads the data member StringId
    #      QScxmlExecutableContent::ForeachInfo::index
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent11ForeachInfo5index',
    )

  @context.GET
  def _getContext(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::ForeachInfo::context'.
    """
    #  reads the data member StringId
    #      QScxmlExecutableContent::ForeachInfo::context
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent11ForeachInfo7context',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @array.SET
  def _setArray(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::ForeachInfo::array'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('array', value, int)
    #  writes the data member StringId
    #      QScxmlExecutableContent::ForeachInfo::array
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent11ForeachInfo5array', value,
    )

  @item.SET
  def _setItem(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::ForeachInfo::item'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('item', value, int)
    #  writes the data member StringId
    #      QScxmlExecutableContent::ForeachInfo::item
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent11ForeachInfo4item', value,
    )

  @index.SET
  def _setIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::ForeachInfo::index'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('index', value, int)
    #  writes the data member StringId
    #      QScxmlExecutableContent::ForeachInfo::index
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent11ForeachInfo5index', value,
    )

  @context.SET
  def _setContext(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::ForeachInfo::context'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('context', value, int)
    #  writes the data member StringId
    #      QScxmlExecutableContent::ForeachInfo::context
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent11ForeachInfo7context', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ForeachInfo:
    """
    Gives a new QScxmlExecutableContent::ForeachInfo made by Qt's copy
    constructor: a C++ QScxmlExecutableContent::ForeachInfo of its own, which
    Python owns, holding what this one holds.
    """
    return ForeachInfo(self)

  def __deepcopy__(self, memo: dict) -> ForeachInfo:
    """As '__copy__': C++ copies a QScxmlExecutableContent::ForeachInfo whole."""
    return ForeachInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlExecutableContent::ForeachInfo::ForeachInfo()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-foreachinfo.html
    """
    #  QScxmlExecutableContent::ForeachInfo::ForeachInfo()
    self._noteCreation(ForeachInfo, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN23QScxmlExecutableContent11ForeachInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ForeachInfo) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlExecutableContent::ForeachInfo::ForeachInfo(const
    QScxmlExecutableContent::ForeachInfo &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-foreachinfo.html

    Parameters
    ----------

    other : ForeachInfo
      Passed on as a value: Qt reads the C++
      QScxmlExecutableContent::ForeachInfo, which stays Python's own.
    """
    #  QScxmlExecutableContent::ForeachInfo::ForeachInfo(const
    #      QScxmlExecutableContent::ForeachInfo &other)
    self._noteCreation(ForeachInfo, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN23QScxmlExecutableContent11ForeachInfoC1ERKS0_',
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


#  Qt's 'QList<QScxmlExecutableContent::ForeachInfo>': the list of
#  QScxmlExecutableContent::ForeachInfo, which 'QList[ForeachInfo]' gives. It
#  is made here, so that there is one as soon as there can be a
#  QScxmlExecutableContent::ForeachInfo.
QList.createSpecialization(
    ForeachInfo, 'value',
    make='ritual_list_make_QScxmlExecutableContent__ForeachInfo',
    add='ritual_list_add_QScxmlExecutableContent__ForeachInfo',
    size='ritual_list_size_QScxmlExecutableContent__ForeachInfo',
    at='ritual_list_at_QScxmlExecutableContent__ForeachInfo',
    drop='ritual_list_drop_QScxmlExecutableContent__ForeachInfo',
)
