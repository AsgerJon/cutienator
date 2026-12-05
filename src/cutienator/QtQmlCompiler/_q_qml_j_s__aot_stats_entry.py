"""
QQmlJS::AotStatsEntry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljscompilerstats_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlJS::AotStatsEntry to be private: it declares the class in a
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
from . import QQmlJS


class AotStatsEntry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJS::AotStatsEntry: a plain Python object standing
  in front of one C++ QQmlJS::AotStatsEntry.

  C++ hands a QQmlJS::AotStatsEntry around as a copy, so every C++
  QQmlJS::AotStatsEntry behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlJS::AotStatsEntry that has a ritual and that
  Python can call so far, 1 name in all: '__lt__'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlJS::AotStatsEntry that Python can read are attributes, 6 in all:
  'codegenDuration', 'functionName', 'message', 'line', 'column',
  'codegenResult'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJS::AotStatsEntry::~AotStatsEntry()': the destructor: Python
    removes its C++ QQmlJS::AotStatsEntry by it, and has no other use for it.
  - Qt's 'writes the data member std::chrono::microseconds
    QQmlJS::AotStatsEntry::codegenDuration': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQmlJS::AotStatsEntry is created at the first use, not by
    'QQmlJS::AotStatsEntry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlJS::AotStatsEntry back gives a copy the ritual
    made for Python, in a new cute QQmlJS::AotStatsEntry.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AotStatsEntry'

  #  Qt's '~QQmlJS::AotStatsEntry()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlJS::AotStatsEntry behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QQmlJS13AotStatsEntryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AotStatsEntry, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  codegenDuration = Field()
  functionName = Field()
  message = Field()
  line = Field()
  column = Field()
  codegenResult = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @codegenDuration.GET
  def _getCodegenDuration(self) -> int:
    """
    Reads Qt's data member 'std::chrono::microseconds
    QQmlJS::AotStatsEntry::codegenDuration'.
    """
    #  reads the data member std::chrono::microseconds
    #      QQmlJS::AotStatsEntry::codegenDuration
    return self.uglySide.call(
        'ritual_get_6QQmlJS13AotStatsEntry15codegenDuration',
    )

  @functionName.GET
  def _getFunctionName(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJS::AotStatsEntry::functionName'.
    """
    #  reads the data member QString QQmlJS::AotStatsEntry::functionName
    return self.uglySide.call(
        'ritual_get_6QQmlJS13AotStatsEntry12functionName',
    )

  @message.GET
  def _getMessage(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJS::AotStatsEntry::message'.
    """
    #  reads the data member QString QQmlJS::AotStatsEntry::message
    return self.uglySide.call('ritual_get_6QQmlJS13AotStatsEntry7message')

  @line.GET
  def _getLine(self) -> int:
    """
    Reads Qt's data member 'int QQmlJS::AotStatsEntry::line'.
    """
    #  reads the data member int QQmlJS::AotStatsEntry::line
    return self.uglySide.call('ritual_get_6QQmlJS13AotStatsEntry4line')

  @column.GET
  def _getColumn(self) -> int:
    """
    Reads Qt's data member 'int QQmlJS::AotStatsEntry::column'.
    """
    #  reads the data member int QQmlJS::AotStatsEntry::column
    return self.uglySide.call('ritual_get_6QQmlJS13AotStatsEntry6column')

  @codegenResult.GET
  def _getCodegenResult(self) -> QQmlJS.CodegenResult:
    """
    Reads Qt's data member 'QQmlJS::CodegenResult
    QQmlJS::AotStatsEntry::codegenResult'.
    """
    #  reads the data member CodegenResult
    #      QQmlJS::AotStatsEntry::codegenResult
    return QQmlJS.CodegenResult(self.uglySide.call(
        'ritual_get_6QQmlJS13AotStatsEntry13codegenResult',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @functionName.SET
  def _setFunctionName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJS::AotStatsEntry::functionName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('functionName', value, str)
    #  writes the data member QString QQmlJS::AotStatsEntry::functionName
    self.uglySide.call(
        'ritual_set_6QQmlJS13AotStatsEntry12functionName', value,
    )

  @message.SET
  def _setMessage(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJS::AotStatsEntry::message'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('message', value, str)
    #  writes the data member QString QQmlJS::AotStatsEntry::message
    self.uglySide.call('ritual_set_6QQmlJS13AotStatsEntry7message', value)

  @line.SET
  def _setLine(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlJS::AotStatsEntry::line'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('line', value, int)
    #  writes the data member int QQmlJS::AotStatsEntry::line
    self.uglySide.call('ritual_set_6QQmlJS13AotStatsEntry4line', value)

  @column.SET
  def _setColumn(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlJS::AotStatsEntry::column'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('column', value, int)
    #  writes the data member int QQmlJS::AotStatsEntry::column
    self.uglySide.call('ritual_set_6QQmlJS13AotStatsEntry6column', value)

  @codegenResult.SET
  def _setCodegenResult(self, value: QQmlJS.CodegenResult) -> None:
    """
    Writes Qt's data member 'QQmlJS::CodegenResult
    QQmlJS::AotStatsEntry::codegenResult'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.CodegenResult):
      raise TypeException('codegenResult', value, QQmlJS.CodegenResult)
    #  writes the data member CodegenResult
    #      QQmlJS::AotStatsEntry::codegenResult
    self.uglySide.call(
        'ritual_set_6QQmlJS13AotStatsEntry13codegenResult', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> AotStatsEntry:
    """
    Gives a new QQmlJS::AotStatsEntry made by Qt's copy constructor: a C++
    QQmlJS::AotStatsEntry of its own, which Python owns, holding what this
    one holds.
    """
    return AotStatsEntry(self)

  def __deepcopy__(self, memo: dict) -> AotStatsEntry:
    """As '__copy__': C++ copies a QQmlJS::AotStatsEntry whole."""
    return AotStatsEntry(self)

  @overload(THIS)
  def __lt__(self, other: AotStatsEntry) -> bool:
    """
    Calls Qt's 'bool QQmlJS::AotStatsEntry::operator<(const AotStatsEntry
    &a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-aotstatsentry.html#operator<

    Parameters
    ----------

    other : AotStatsEntry
      Passed on as a value: Qt reads the C++ QQmlJS::AotStatsEntry, which
      stays Python's own.
    """
    #  bool QQmlJS::AotStatsEntry::operator<(const AotStatsEntry &a0) const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS13AotStatsEntryltERKS0_', self._valueOf(other),
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlJS::AotStatsEntry::AotStatsEntry()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-aotstatsentry.html#AotStatsEntry
    """
    #  QQmlJS::AotStatsEntry::AotStatsEntry()
    self._noteCreation(AotStatsEntry, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlJS13AotStatsEntryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: AotStatsEntry) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AotStatsEntry::AotStatsEntry(const QQmlJS::AotStatsEntry
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-aotstatsentry.html#AotStatsEntry

    Parameters
    ----------

    other : AotStatsEntry
      Passed on as a value: Qt reads the C++ QQmlJS::AotStatsEntry, which
      stays Python's own.
    """
    #  QQmlJS::AotStatsEntry::AotStatsEntry(const QQmlJS::AotStatsEntry
    #      &other)
    self._noteCreation(AotStatsEntry, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlJS13AotStatsEntryC1ERKS0_',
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
