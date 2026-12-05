"""
QSSGCommand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGCommand to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import CommandType

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDebug
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDebug = WAIT['QDebug']


class QSSGCommand(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGCommand: a plain Python object standing in front
  of one C++ QSSGCommand.

  C++ hands a QSSGCommand around as a copy, so every C++ QSSGCommand behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGCommand that has a ritual and that Python can
  call so far, 3 names in all: 'typeAsString', 'debugString', 'addDebug'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QSSGCommand that Python can read are attributes, 1 in all: 'm_type';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGCommand::~QSSGCommand()': the destructor: Python removes its
    C++ QSSGCommand by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGCommand is created at the first use, not by
    'QSSGCommand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGCommand back gives a copy the ritual made for
    Python, in a new cute QSSGCommand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGCommand'

  #  What C++ makes a QSSGCommand of, unasked, where a QSSGCommand is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QSSGCommand is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('CommandType',)

  #  Qt's '~QSSGCommand()'. Naming it makes this a value class: Python owns
  #  every C++ QSSGCommand behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QSSGCommandD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGCommand, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_type = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.GET
  def _getM_type(self) -> CommandType:
    """
    Reads Qt's data member 'CommandType QSSGCommand::m_type'.
    """
    #  reads the data member CommandType QSSGCommand::m_type
    return CommandType(self.uglySide.call('ritual_get_11QSSGCommand6m_type'))

  def typeAsString(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QSSGCommand::typeAsString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgcommand.html#typeAsString

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QSSGCommand::typeAsString() const
    chars = self.uglySide.call('ritual_ZNK11QSSGCommand12typeAsStringEv')
    return None if not chars else ctypes.string_at(chars).decode()

  def debugString(self) -> str:
    """
    Calls Qt's 'QString QSSGCommand::debugString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgcommand.html#debugString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSSGCommand::debugString() const
    return self.uglySide.call('ritual_ZNK11QSSGCommand11debugStringEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.SET
  def _setM_type(self, value: CommandType) -> None:
    """
    Writes Qt's data member 'CommandType QSSGCommand::m_type'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, CommandType):
      raise TypeException('m_type', value, CommandType)
    #  writes the data member CommandType QSSGCommand::m_type
    self.uglySide.call('ritual_set_11QSSGCommand6m_type', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGCommand:
    """
    Gives a new QSSGCommand made by Qt's copy constructor: a C++ QSSGCommand
    of its own, which Python owns, holding what this one holds.
    """
    return QSSGCommand(self)

  def __deepcopy__(self, memo: dict) -> QSSGCommand:
    """As '__copy__': C++ copies a QSSGCommand whole."""
    return QSSGCommand(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(CommandType)
  def __init__(self, inType: CommandType) -> None:
    """
    Notes what was given, for Qt's 'QSSGCommand::QSSGCommand(CommandType
    inType)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgcommand.html#QSSGCommand

    Parameters
    ----------

    inType : CommandType
      Passed on as its number.
    """
    #  QSSGCommand::QSSGCommand(CommandType inType)
    self._noteCreation(QSSGCommand, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN11QSSGCommandC1E11CommandType',
        inType.value,
    ))

  @overload(THIS)
  def __init__(self, other: QSSGCommand) -> None:
    """
    Notes what was given, for Qt's 'QSSGCommand::QSSGCommand(const
    QSSGCommand &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgcommand.html#QSSGCommand

    Parameters
    ----------

    other : QSSGCommand
      Passed on as a value: Qt reads the C++ QSSGCommand, which stays
      Python's own.
    """
    #  QSSGCommand::QSSGCommand(const QSSGCommand &other)
    self._noteCreation(QSSGCommand, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN11QSSGCommandC1ERKS_',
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

  @overload(QDebug)
  def addDebug(self, stream: QDebug) -> None:
    """
    Calls Qt's 'void QSSGCommand::addDebug(QDebug &stream) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgcommand.html#addDebug

    Parameters
    ----------

    stream : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGCommand::addDebug(QDebug &stream) const
    self.uglySide.call(
        'ritual_ZNK11QSSGCommand8addDebugER6QDebug', self._addressOf(stream),
    )


#  Qt's 'QList<QSSGCommand *>': the list of QSSGCommand, which
#  'QList[QSSGCommand]' gives. It is made here, so that there is one as soon
#  as there can be a QSSGCommand.
QList.createSpecialization(
    QSSGCommand, 'address',
    make='ritual_list_make_QSSGCommand_ptr',
    add='ritual_list_add_QSSGCommand_ptr',
    size='ritual_list_size_QSSGCommand_ptr',
    at='ritual_list_at_QSSGCommand_ptr',
    drop='ritual_list_drop_QSSGCommand_ptr',
)
