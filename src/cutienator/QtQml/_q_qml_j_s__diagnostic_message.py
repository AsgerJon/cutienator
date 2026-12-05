"""
QQmlJS::DiagnosticMessage binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsdiagnosticmessage_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQmlJS::DiagnosticMessage to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QtMsgType, QList


class DiagnosticMessage(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJS::DiagnosticMessage: a plain Python object
  standing in front of one C++ QQmlJS::DiagnosticMessage.

  C++ hands a QQmlJS::DiagnosticMessage around as a copy, so every C++
  QQmlJS::DiagnosticMessage behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlJS::DiagnosticMessage that has a ritual and that
  Python can call so far, 2 names in all: 'isError', 'isWarning'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlJS::DiagnosticMessage that Python can read are attributes, 3 in all:
  'message', 'type', 'loc'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJS::DiagnosticMessage::~DiagnosticMessage()': the destructor:
    Python removes its C++ QQmlJS::DiagnosticMessage by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QQmlJS::DiagnosticMessage is created at the first use, not by
    'QQmlJS::DiagnosticMessage(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlJS::DiagnosticMessage back gives a copy the
    ritual made for Python, in a new cute QQmlJS::DiagnosticMessage.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::DiagnosticMessage'

  #  Qt's '~QQmlJS::DiagnosticMessage()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlJS::DiagnosticMessage behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QQmlJS17DiagnosticMessageD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::DiagnosticMessage, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  message = Field()
  type = Field()
  loc = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @message.GET
  def _getMessage(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJS::DiagnosticMessage::message'.
    """
    #  reads the data member QString QQmlJS::DiagnosticMessage::message
    return self.uglySide.call(
        'ritual_get_6QQmlJS17DiagnosticMessage7message',
    )

  @type.GET
  def _getType(self) -> QtMsgType:
    """
    Reads Qt's data member 'QtMsgType QQmlJS::DiagnosticMessage::type'.
    """
    #  reads the data member QtMsgType QQmlJS::DiagnosticMessage::type
    return QtMsgType(self.uglySide.call(
        'ritual_get_6QQmlJS17DiagnosticMessage4type',
    ))

  @loc.GET
  def _getLoc(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::DiagnosticMessage::loc' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlJS::DiagnosticMessage. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation QQmlJS::DiagnosticMessage::loc
    address = self.uglySide.call('ritual_get_6QQmlJS17DiagnosticMessage3loc')
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def isError(self) -> bool:
    """
    Calls Qt's 'bool QQmlJS::DiagnosticMessage::isError() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-diagnosticmessage.html#isError
    """
    #  bool QQmlJS::DiagnosticMessage::isError() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS17DiagnosticMessage7isErrorEv',
    )

  def isWarning(self) -> bool:
    """
    Calls Qt's 'bool QQmlJS::DiagnosticMessage::isWarning() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-diagnosticmessage.html#isWarning
    """
    #  bool QQmlJS::DiagnosticMessage::isWarning() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS17DiagnosticMessage9isWarningEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @message.SET
  def _setMessage(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJS::DiagnosticMessage::message'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('message', value, str)
    #  writes the data member QString QQmlJS::DiagnosticMessage::message
    self.uglySide.call(
        'ritual_set_6QQmlJS17DiagnosticMessage7message', value,
    )

  @type.SET
  def _setType(self, value: QtMsgType) -> None:
    """
    Writes Qt's data member 'QtMsgType QQmlJS::DiagnosticMessage::type'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtMsgType):
      raise TypeException('type', value, QtMsgType)
    #  writes the data member QtMsgType QQmlJS::DiagnosticMessage::type
    self.uglySide.call(
        'ritual_set_6QQmlJS17DiagnosticMessage4type', value.value,
    )

  @loc.SET
  def _setLoc(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::DiagnosticMessage::loc'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('loc', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation QQmlJS::DiagnosticMessage::loc
    self.uglySide.call(
        'ritual_set_6QQmlJS17DiagnosticMessage3loc', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> DiagnosticMessage:
    """
    Gives a new QQmlJS::DiagnosticMessage made by Qt's copy constructor: a
    C++ QQmlJS::DiagnosticMessage of its own, which Python owns, holding what
    this one holds.
    """
    return DiagnosticMessage(self)

  def __deepcopy__(self, memo: dict) -> DiagnosticMessage:
    """As '__copy__': C++ copies a QQmlJS::DiagnosticMessage whole."""
    return DiagnosticMessage(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::DiagnosticMessage::DiagnosticMessage()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-diagnosticmessage.html#DiagnosticMessage
    """
    #  QQmlJS::DiagnosticMessage::DiagnosticMessage()
    self._noteCreation(DiagnosticMessage, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS17DiagnosticMessageC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: DiagnosticMessage) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::DiagnosticMessage::DiagnosticMessage(const
    QQmlJS::DiagnosticMessage &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-diagnosticmessage.html#DiagnosticMessage

    Parameters
    ----------

    other : DiagnosticMessage
      Passed on as a value: Qt reads the C++ QQmlJS::DiagnosticMessage, which
      stays Python's own.
    """
    #  QQmlJS::DiagnosticMessage::DiagnosticMessage(const
    #      QQmlJS::DiagnosticMessage &other)
    self._noteCreation(DiagnosticMessage, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS17DiagnosticMessageC1ERKS0_',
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


#  Qt's 'QList<QQmlJS::DiagnosticMessage>': the list of
#  QQmlJS::DiagnosticMessage, which 'QList[DiagnosticMessage]' gives. It is
#  made here, so that there is one as soon as there can be a
#  QQmlJS::DiagnosticMessage.
QList.createSpecialization(
    DiagnosticMessage, 'value',
    make='ritual_list_make_QQmlJS__DiagnosticMessage',
    add='ritual_list_add_QQmlJS__DiagnosticMessage',
    size='ritual_list_size_QQmlJS__DiagnosticMessage',
    at='ritual_list_at_QQmlJS__DiagnosticMessage',
    drop='ritual_list_drop_QQmlJS__DiagnosticMessage',
)
