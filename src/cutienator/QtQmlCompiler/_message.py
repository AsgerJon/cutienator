"""
Message binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljslogger_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Message to be private: it declares the class in a header it calls
#  private. cutienator does not care. Qt hands objects of the class out all
#  the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from ..occult import Rituals
from ..QtCore import QList
from ..QtQml import QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class Message(QQmlJS.DiagnosticMessage):
  """
  The cute side of Qt's Message: a plain Python object standing in front of
  one C++ Message.

  It is built on the cute 'QQmlJS::DiagnosticMessage', as Qt's Message is
  built on Qt's QQmlJS::DiagnosticMessage, and has everything that class has.

  C++ hands a Message around as a copy, so every C++ Message behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's Message that has a ritual and that Python can call
  so far, 1 name in all: 'lineForDisabling'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's Message that Python can read
  are attributes, 4 in all: 'id', 'fixSuggestion', 'compilationStatus',
  'customLineForDisabling'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Message::~Message()': the destructor: Python removes its C++
    Message by it, and has no other use for it.
  - Qt's 'writes the data member std::optional<QQmlJSFixSuggestion>
    Message::fixSuggestion': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member std::optional<quint32>
    Message::customLineForDisabling': a data member of a type Python has no
    way to hand over yet.

  What to expect
  --------------

  - The C++ Message is created at the first use, not by 'Message(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Message back gives a copy the ritual made for Python,
    in a new cute Message.
  """

  #  The enums Qt writes inside Message, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class CompilationStatus(CuteNum, scoped=True):
    """
    The enum 'Message::CompilationStatus' of Qt, with the 3 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Normal = Kee[int](0)
    Skip = Kee[int](1)
    Error = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Message'

  #  Qt's '~Message()'. Naming it makes this a value class: Python owns every
  #  C++ Message behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN7MessageD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Message, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  id = Field()
  fixSuggestion = Field()
  compilationStatus = Field()
  customLineForDisabling = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.GET
  def _getId(self) -> str:
    """
    Reads Qt's data member 'QAnyStringView Message::id'.
    """
    #  reads the data member QAnyStringView Message::id
    return self.uglySide.call('ritual_get_7Message2id')

  @fixSuggestion.GET
  def _getFixSuggestion(self) -> Optional[QQmlJSFixSuggestion]:
    """
    Reads Qt's data member 'std::optional<QQmlJSFixSuggestion>
    Message::fixSuggestion'.
    """
    #  reads the data member std::optional<QQmlJSFixSuggestion>
    #      Message::fixSuggestion
    address = self.uglySide.call('ritual_get_7Message13fixSuggestion')
    if address is None:
      return None
    from . import QQmlJSFixSuggestion
    return QQmlJSFixSuggestion._cuteOwning(address)

  @compilationStatus.GET
  def _getCompilationStatus(self) -> CompilationStatus:
    """
    Reads Qt's data member 'Message::CompilationStatus
    Message::compilationStatus'.
    """
    #  reads the data member CompilationStatus Message::compilationStatus
    return Message.CompilationStatus(self.uglySide.call(
        'ritual_get_7Message17compilationStatus',
    ))

  @customLineForDisabling.GET
  def _getCustomLineForDisabling(self) -> Optional[int]:
    """
    Reads Qt's data member 'std::optional<quint32>
    Message::customLineForDisabling'.
    """
    #  reads the data member std::optional<quint32>
    #      Message::customLineForDisabling
    address = self.uglySide.call(
        'ritual_get_7Message22customLineForDisabling',
    )
    if address is None:
      return None
    found = ctypes.c_ulonglong.from_address(address).value
    return found

  def lineForDisabling(self) -> int:
    """
    Calls Qt's 'quint32 Message::lineForDisabling() const'.

    Qt's own words: https://doc.qt.io/qt-6/message.html#lineForDisabling
    """
    #  quint32 Message::lineForDisabling() const
    return self.uglySide.call('ritual_ZNK7Message16lineForDisablingEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.SET
  def _setId(self, value: str) -> None:
    """
    Writes Qt's data member 'QAnyStringView Message::id'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('id', value, str)
    #  writes the data member QAnyStringView Message::id
    self.uglySide.call('ritual_set_7Message2id', value)

  @compilationStatus.SET
  def _setCompilationStatus(self, value: CompilationStatus) -> None:
    """
    Writes Qt's data member 'Message::CompilationStatus
    Message::compilationStatus'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Message.CompilationStatus):
      raise TypeException(
          'compilationStatus', value, Message.CompilationStatus)
    #  writes the data member CompilationStatus Message::compilationStatus
    self.uglySide.call('ritual_set_7Message17compilationStatus', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Message:
    """
    Gives a new Message made by Qt's copy constructor: a C++ Message of its
    own, which Python owns, holding what this one holds.
    """
    return Message(self)

  def __deepcopy__(self, memo: dict) -> Message:
    """As '__copy__': C++ copies a Message whole."""
    return Message(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'Message::Message()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/message.html#Message
    """
    #  Message::Message()
    self._noteCreation(Message, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN7MessageC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Message) -> None:
    """
    Notes what was given, for Qt's 'Message::Message(const Message &other)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/message.html#Message

    Parameters
    ----------

    other : Message
      Passed on as a value: Qt reads the C++ Message, which stays Python's
      own.
    """
    #  Message::Message(const Message &other)
    self._noteCreation(Message, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN7MessageC1ERKS_', self._valueOf(other),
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


#  Qt's 'QList<Message>': the list of Message, which 'QList[Message]' gives.
#  It is made here, so that there is one as soon as there can be a Message.
QList.createSpecialization(
    Message, 'value',
    make='ritual_list_make_Message',
    add='ritual_list_add_Message',
    size='ritual_list_size_Message',
    at='ritual_list_at_Message',
    drop='ritual_list_drop_Message',
)
