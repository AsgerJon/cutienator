"""
QScxmlExecutableContent::InvokeInfo binding of the Qt C++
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


class InvokeInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScxmlExecutableContent::InvokeInfo: a plain Python
  object standing in front of one C++ QScxmlExecutableContent::InvokeInfo.

  C++ hands a QScxmlExecutableContent::InvokeInfo around as a copy, so every
  C++ QScxmlExecutableContent::InvokeInfo behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QScxmlExecutableContent::InvokeInfo yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QScxmlExecutableContent::InvokeInfo that Python can read are attributes, 7
  in all: 'id', 'prefix', 'location', 'context', 'expr', 'finalize',
  'autoforward'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScxmlExecutableContent::InvokeInfo::~InvokeInfo()': the
    destructor: Python removes its C++ QScxmlExecutableContent::InvokeInfo by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QScxmlExecutableContent::InvokeInfo is created by
    'QScxmlExecutableContent::InvokeInfo(...)' at once where it is handed a
    cute object, a list, a map or memory, which Qt reads as it is then, as
    C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScxmlExecutableContent::InvokeInfo back gives a copy
    the ritual made for Python, in a new cute
    QScxmlExecutableContent::InvokeInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlExecutableContent::InvokeInfo'

  #  Qt's '~QScxmlExecutableContent::InvokeInfo()'. Naming it makes this a
  #  value class: Python owns every C++ QScxmlExecutableContent::InvokeInfo
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QScxmlExecutableContent10InvokeInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScxmlExecutableContent::InvokeInfo, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  id = Field()
  prefix = Field()
  location = Field()
  context = Field()
  expr = Field()
  finalize = Field()
  autoforward = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.GET
  def _getId(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::InvokeInfo::id'.
    """
    #  reads the data member StringId QScxmlExecutableContent::InvokeInfo::id
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent10InvokeInfo2id',
    )

  @prefix.GET
  def _getPrefix(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::InvokeInfo::prefix'.
    """
    #  reads the data member StringId
    #      QScxmlExecutableContent::InvokeInfo::prefix
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent10InvokeInfo6prefix',
    )

  @location.GET
  def _getLocation(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::InvokeInfo::location'.
    """
    #  reads the data member StringId
    #      QScxmlExecutableContent::InvokeInfo::location
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent10InvokeInfo8location',
    )

  @context.GET
  def _getContext(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::InvokeInfo::context'.
    """
    #  reads the data member StringId
    #      QScxmlExecutableContent::InvokeInfo::context
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent10InvokeInfo7context',
    )

  @expr.GET
  def _getExpr(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlExecutableContent::InvokeInfo::expr'.
    """
    #  reads the data member EvaluatorId
    #      QScxmlExecutableContent::InvokeInfo::expr
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent10InvokeInfo4expr',
    )

  @finalize.GET
  def _getFinalize(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::ContainerId
    QScxmlExecutableContent::InvokeInfo::finalize'.
    """
    #  reads the data member ContainerId
    #      QScxmlExecutableContent::InvokeInfo::finalize
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent10InvokeInfo8finalize',
    )

  @autoforward.GET
  def _getAutoforward(self) -> bool:
    """
    Reads Qt's data member 'bool
    QScxmlExecutableContent::InvokeInfo::autoforward'.
    """
    #  reads the data member bool
    #      QScxmlExecutableContent::InvokeInfo::autoforward
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent10InvokeInfo11autoforward',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.SET
  def _setId(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::InvokeInfo::id'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('id', value, int)
    #  writes the data member StringId
    #      QScxmlExecutableContent::InvokeInfo::id
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent10InvokeInfo2id', value,
    )

  @prefix.SET
  def _setPrefix(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::InvokeInfo::prefix'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('prefix', value, int)
    #  writes the data member StringId
    #      QScxmlExecutableContent::InvokeInfo::prefix
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent10InvokeInfo6prefix', value,
    )

  @location.SET
  def _setLocation(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::InvokeInfo::location'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('location', value, int)
    #  writes the data member StringId
    #      QScxmlExecutableContent::InvokeInfo::location
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent10InvokeInfo8location', value,
    )

  @context.SET
  def _setContext(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::InvokeInfo::context'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('context', value, int)
    #  writes the data member StringId
    #      QScxmlExecutableContent::InvokeInfo::context
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent10InvokeInfo7context', value,
    )

  @expr.SET
  def _setExpr(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlExecutableContent::InvokeInfo::expr'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('expr', value, int)
    #  writes the data member EvaluatorId
    #      QScxmlExecutableContent::InvokeInfo::expr
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent10InvokeInfo4expr', value,
    )

  @finalize.SET
  def _setFinalize(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::ContainerId
    QScxmlExecutableContent::InvokeInfo::finalize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('finalize', value, int)
    #  writes the data member ContainerId
    #      QScxmlExecutableContent::InvokeInfo::finalize
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent10InvokeInfo8finalize', value,
    )

  @autoforward.SET
  def _setAutoforward(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QScxmlExecutableContent::InvokeInfo::autoforward'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('autoforward', value, bool)
    #  writes the data member bool
    #      QScxmlExecutableContent::InvokeInfo::autoforward
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent10InvokeInfo11autoforward',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> InvokeInfo:
    """
    Gives a new QScxmlExecutableContent::InvokeInfo made by Qt's copy
    constructor: a C++ QScxmlExecutableContent::InvokeInfo of its own, which
    Python owns, holding what this one holds.
    """
    return InvokeInfo(self)

  def __deepcopy__(self, memo: dict) -> InvokeInfo:
    """As '__copy__': C++ copies a QScxmlExecutableContent::InvokeInfo whole."""
    return InvokeInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlExecutableContent::InvokeInfo::InvokeInfo()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-invokeinfo.html#InvokeInfo
    """
    #  QScxmlExecutableContent::InvokeInfo::InvokeInfo()
    self._noteCreation(InvokeInfo, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN23QScxmlExecutableContent10InvokeInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: InvokeInfo) -> None:
    """
    Calls Qt's 'QScxmlExecutableContent::InvokeInfo::InvokeInfo(const
    QScxmlExecutableContent::InvokeInfo &other)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-invokeinfo.html#InvokeInfo

    Parameters
    ----------

    other : InvokeInfo
      Passed on as a value: Qt reads the C++
      QScxmlExecutableContent::InvokeInfo, which stays Python's own.
    """
    #  QScxmlExecutableContent::InvokeInfo::InvokeInfo(const
    #      QScxmlExecutableContent::InvokeInfo &other)
    self._noteCreation(InvokeInfo, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN23QScxmlExecutableContent10InvokeInfoC1ERKS0_',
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
