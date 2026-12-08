"""
QTextUndoCommand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtextdocument_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QTextUndoCommand to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QTextUndoCommand(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextUndoCommand: a plain Python object standing in
  front of one C++ QTextUndoCommand.

  C++ hands a QTextUndoCommand around as a copy, so every C++
  QTextUndoCommand behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextUndoCommand that has a ritual and that Python
  can call so far, 1 name in all: 'tryMerge'. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QTextUndoCommand that
  Python can read are attributes, 9 in all: 'command', 'block_part',
  'block_end', 'block_padding', 'operation', 'format', 'strPos', 'pos',
  'revision'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextUndoCommand::~QTextUndoCommand()': the destructor: Python
    removes its C++ QTextUndoCommand by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QTextUndoCommand is created at the first use, not by
    'QTextUndoCommand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextUndoCommand back gives a copy the ritual made
    for Python, in a new cute QTextUndoCommand.
  """

  #  The enums Qt writes inside QTextUndoCommand, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Command(CuteNum):
    """
    The enum 'QTextUndoCommand::Command' of Qt, with the 11 names Qt gives in
    it.
    """

    Inserted = Kee[int](0)
    Removed = Kee[int](1)
    CharFormatChanged = Kee[int](2)
    BlockFormatChanged = Kee[int](3)
    BlockInserted = Kee[int](4)
    BlockRemoved = Kee[int](5)
    BlockAdded = Kee[int](6)
    BlockDeleted = Kee[int](7)
    GroupFormatChange = Kee[int](8)
    CursorMoved = Kee[int](9)
    Custom = Kee[int](256)

  class Operation(CuteNum):
    """
    The enum 'QTextUndoCommand::Operation' of Qt, with the 2 names Qt gives
    in it.
    """

    KeepCursor = Kee[int](0)
    MoveCursor = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextUndoCommand'

  #  Qt's '~QTextUndoCommand()'. Naming it makes this a value class: Python
  #  owns every C++ QTextUndoCommand behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QTextUndoCommandD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextUndoCommand, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  command = Field()
  block_part = Field()
  block_end = Field()
  block_padding = Field()
  operation = Field()
  format = Field()
  strPos = Field()
  pos = Field()
  revision = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @command.GET
  def _getCommand(self) -> int:
    """
    Reads Qt's data member 'quint16 QTextUndoCommand::command'.
    """
    #  reads the data member quint16 QTextUndoCommand::command
    return self.uglySide.call('ritual_get_16QTextUndoCommand7command')

  @block_part.GET
  def _getBlock_part(self) -> int:
    """
    Reads Qt's data member 'uint QTextUndoCommand::block_part'.
    """
    #  reads the data member uint QTextUndoCommand::block_part
    return self.uglySide.call('ritual_get_16QTextUndoCommand10block_part')

  @block_end.GET
  def _getBlock_end(self) -> int:
    """
    Reads Qt's data member 'uint QTextUndoCommand::block_end'.
    """
    #  reads the data member uint QTextUndoCommand::block_end
    return self.uglySide.call('ritual_get_16QTextUndoCommand9block_end')

  @block_padding.GET
  def _getBlock_padding(self) -> int:
    """
    Reads Qt's data member 'uint QTextUndoCommand::block_padding'.
    """
    #  reads the data member uint QTextUndoCommand::block_padding
    return self.uglySide.call('ritual_get_16QTextUndoCommand13block_padding')

  @operation.GET
  def _getOperation(self) -> int:
    """
    Reads Qt's data member 'quint8 QTextUndoCommand::operation'.
    """
    #  reads the data member quint8 QTextUndoCommand::operation
    return self.uglySide.call('ritual_get_16QTextUndoCommand9operation')

  @format.GET
  def _getFormat(self) -> int:
    """
    Reads Qt's data member 'int QTextUndoCommand::format'.
    """
    #  reads the data member int QTextUndoCommand::format
    return self.uglySide.call('ritual_get_16QTextUndoCommand6format')

  @strPos.GET
  def _getStrPos(self) -> int:
    """
    Reads Qt's data member 'quint32 QTextUndoCommand::strPos'.
    """
    #  reads the data member quint32 QTextUndoCommand::strPos
    return self.uglySide.call('ritual_get_16QTextUndoCommand6strPos')

  @pos.GET
  def _getPos(self) -> int:
    """
    Reads Qt's data member 'quint32 QTextUndoCommand::pos'.
    """
    #  reads the data member quint32 QTextUndoCommand::pos
    return self.uglySide.call('ritual_get_16QTextUndoCommand3pos')

  @revision.GET
  def _getRevision(self) -> int:
    """
    Reads Qt's data member 'quint32 QTextUndoCommand::revision'.
    """
    #  reads the data member quint32 QTextUndoCommand::revision
    return self.uglySide.call('ritual_get_16QTextUndoCommand8revision')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @command.SET
  def _setCommand(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QTextUndoCommand::command'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('command', value, int)
    #  writes the data member quint16 QTextUndoCommand::command
    self.uglySide.call('ritual_set_16QTextUndoCommand7command', value)

  @block_part.SET
  def _setBlock_part(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextUndoCommand::block_part'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('block_part', value, int)
    #  writes the data member uint QTextUndoCommand::block_part
    self.uglySide.call('ritual_set_16QTextUndoCommand10block_part', value)

  @block_end.SET
  def _setBlock_end(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextUndoCommand::block_end'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('block_end', value, int)
    #  writes the data member uint QTextUndoCommand::block_end
    self.uglySide.call('ritual_set_16QTextUndoCommand9block_end', value)

  @block_padding.SET
  def _setBlock_padding(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextUndoCommand::block_padding'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('block_padding', value, int)
    #  writes the data member uint QTextUndoCommand::block_padding
    self.uglySide.call('ritual_set_16QTextUndoCommand13block_padding', value)

  @operation.SET
  def _setOperation(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QTextUndoCommand::operation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('operation', value, int)
    #  writes the data member quint8 QTextUndoCommand::operation
    self.uglySide.call('ritual_set_16QTextUndoCommand9operation', value)

  @format.SET
  def _setFormat(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextUndoCommand::format'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('format', value, int)
    #  writes the data member int QTextUndoCommand::format
    self.uglySide.call('ritual_set_16QTextUndoCommand6format', value)

  @strPos.SET
  def _setStrPos(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QTextUndoCommand::strPos'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('strPos', value, int)
    #  writes the data member quint32 QTextUndoCommand::strPos
    self.uglySide.call('ritual_set_16QTextUndoCommand6strPos', value)

  @pos.SET
  def _setPos(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QTextUndoCommand::pos'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pos', value, int)
    #  writes the data member quint32 QTextUndoCommand::pos
    self.uglySide.call('ritual_set_16QTextUndoCommand3pos', value)

  @revision.SET
  def _setRevision(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QTextUndoCommand::revision'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('revision', value, int)
    #  writes the data member quint32 QTextUndoCommand::revision
    self.uglySide.call('ritual_set_16QTextUndoCommand8revision', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextUndoCommand:
    """
    Gives a new QTextUndoCommand made by Qt's copy constructor: a C++
    QTextUndoCommand of its own, which Python owns, holding what this one
    holds.
    """
    return QTextUndoCommand(self)

  def __deepcopy__(self, memo: dict) -> QTextUndoCommand:
    """As '__copy__': C++ copies a QTextUndoCommand whole."""
    return QTextUndoCommand(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QTextUndoCommand::QTextUndoCommand()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextundocommand.html#QTextUndoCommand
    """
    #  QTextUndoCommand::QTextUndoCommand()
    self._noteCreation(QTextUndoCommand, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QTextUndoCommandC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTextUndoCommand) -> None:
    """
    Notes what was given, for Qt's 'QTextUndoCommand::QTextUndoCommand(const
    QTextUndoCommand &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextundocommand.html#QTextUndoCommand

    Parameters
    ----------

    other : QTextUndoCommand
      Passed on as a value: Qt reads the C++ QTextUndoCommand, which stays
      Python's own.
    """
    #  QTextUndoCommand::QTextUndoCommand(const QTextUndoCommand &other)
    self._noteCreation(QTextUndoCommand, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QTextUndoCommandC1ERKS_', self._valueOf(other),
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

  @overload(THIS)
  def tryMerge(self, other: QTextUndoCommand) -> bool:
    """
    Calls Qt's 'bool QTextUndoCommand::tryMerge(const QTextUndoCommand
    &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextundocommand.html#tryMerge

    Parameters
    ----------

    other : QTextUndoCommand
      Passed on as a value: Qt reads the C++ QTextUndoCommand, which stays
      Python's own.
    """
    #  bool QTextUndoCommand::tryMerge(const QTextUndoCommand &other)
    return self.uglySide.call(
        'ritual_ZN16QTextUndoCommand8tryMergeERKS_', self._valueOf(other),
    )


#  Qt's 'QList<QTextUndoCommand>': the list of QTextUndoCommand, which
#  'QList[QTextUndoCommand]' gives. It is made here, so that there is one as
#  soon as there can be a QTextUndoCommand.
QList.createSpecialization(
    QTextUndoCommand, 'value',
    make='ritual_list_make_QTextUndoCommand',
    add='ritual_list_add_QTextUndoCommand',
    size='ritual_list_size_QTextUndoCommand',
    at='ritual_list_at_QTextUndoCommand',
    drop='ritual_list_drop_QTextUndoCommand',
)
