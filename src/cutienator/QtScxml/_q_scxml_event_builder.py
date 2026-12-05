"""
QScxmlEventBuilder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlevent_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QScxmlEventBuilder to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QScxmlEvent, QScxmlExecutableContent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QScxmlStateMachine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QScxmlStateMachine = WAIT['QScxmlStateMachine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScxmlEventBuilder(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScxmlEventBuilder: a plain Python object standing in
  front of one C++ QScxmlEventBuilder.

  C++ hands a QScxmlEventBuilder around as a copy, so every C++
  QScxmlEventBuilder behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QScxmlEventBuilder that has a ritual and that Python
  can call so far, 2 names in all: 'init', 'submitError'. It can be made from
  Python, in 4 ways; see '__init__'. The data members of Qt's
  QScxmlEventBuilder that Python can read are attributes, 15 in all:
  'stateMachine', 'instructionLocation', 'event', 'eventexpr', 'contents',
  'contentExpr', 'params', 'eventType', 'id', 'idLocation', 'target',
  'targetexpr', 'type', 'typeexpr', 'namelist'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScxmlEventBuilder::~QScxmlEventBuilder()': the destructor: Python
    removes its C++ QScxmlEventBuilder by it, and has no other use for it.
  - Qt's 'writes the data member const
    QScxmlExecutableContent::Array<QScxmlExecutableContent::ParameterInfo> *
    QScxmlEventBuilder::params': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member const
    QScxmlExecutableContent::Array<QScxmlExecutableContent::StringId> *
    QScxmlEventBuilder::namelist': a data member of a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  6 of the 13 functions Qt declares: 3 leans on 'QScxmlEventBuilder; 2 Qt's
  library has no name for it, and its code in Qt's source does not compile
  apart from its file; 1 cannot be called and cannot be called through the
  meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QScxmlEventBuilder is created at the first use, not by
    'QScxmlEventBuilder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScxmlEventBuilder back gives a copy the ritual made
    for Python, in a new cute QScxmlEventBuilder.
  - Each name of Qt's QScxmlEventBuilder that has no cute function yet,
    'buildEvent', 'errorEvent', 'evaluate', 'generateId', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlEventBuilder'

  #  Qt's '~QScxmlEventBuilder()'. Naming it makes this a value class: Python
  #  owns every C++ QScxmlEventBuilder behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QScxmlEventBuilderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScxmlEventBuilder, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  stateMachine = Field()
  instructionLocation = Field()
  event = Field()
  eventexpr = Field()
  contents = Field()
  contentExpr = Field()
  params = Field()
  eventType = Field()
  id = Field()
  idLocation = Field()
  target = Field()
  targetexpr = Field()
  type = Field()
  typeexpr = Field()
  namelist = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @stateMachine.GET
  def _getStateMachine(self) -> Optional[QScxmlStateMachine]:
    """
    Reads Qt's data member 'QScxmlStateMachine *
    QScxmlEventBuilder::stateMachine'.
    """
    #  reads the data member QScxmlStateMachine *
    #      QScxmlEventBuilder::stateMachine
    address = self.uglySide.call(
        'ritual_get_18QScxmlEventBuilder12stateMachine',
    )
    from . import QScxmlStateMachine
    return QScxmlStateMachine._cuteAt(address)

  @instructionLocation.GET
  def _getInstructionLocation(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlEventBuilder::instructionLocation'.
    """
    #  reads the data member QScxmlExecutableContent::StringId
    #      QScxmlEventBuilder::instructionLocation
    return self.uglySide.call(
        'ritual_get_18QScxmlEventBuilder19instructionLocation',
    )

  @event.GET
  def _getEvent(self) -> str:
    """
    Reads Qt's data member 'QString QScxmlEventBuilder::event'.
    """
    #  reads the data member QString QScxmlEventBuilder::event
    return self.uglySide.call('ritual_get_18QScxmlEventBuilder5event')

  @eventexpr.GET
  def _getEventexpr(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlEventBuilder::eventexpr'.
    """
    #  reads the data member QScxmlExecutableContent::EvaluatorId
    #      QScxmlEventBuilder::eventexpr
    return self.uglySide.call('ritual_get_18QScxmlEventBuilder9eventexpr')

  @contents.GET
  def _getContents(self) -> str:
    """
    Reads Qt's data member 'QString QScxmlEventBuilder::contents'.
    """
    #  reads the data member QString QScxmlEventBuilder::contents
    return self.uglySide.call('ritual_get_18QScxmlEventBuilder8contents')

  @contentExpr.GET
  def _getContentExpr(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlEventBuilder::contentExpr'.
    """
    #  reads the data member QScxmlExecutableContent::EvaluatorId
    #      QScxmlEventBuilder::contentExpr
    return self.uglySide.call('ritual_get_18QScxmlEventBuilder11contentExpr')

  @params.GET
  def _getParams(self) -> Optional[int]:
    """
    Reads Qt's data member 'const
    QScxmlExecutableContent::Array<QScxmlExecutableContent::ParameterInfo> *
    QScxmlEventBuilder::params'.
    """
    #  reads the data member const
    #      QScxmlExecutableContent::Array<QScxmlExecutableContent::
    #      ParameterInfo> * QScxmlEventBuilder::params
    return self.uglySide.call('ritual_get_18QScxmlEventBuilder6params')

  @eventType.GET
  def _getEventType(self) -> QScxmlEvent.EventType:
    """
    Reads Qt's data member 'QScxmlEvent::EventType
    QScxmlEventBuilder::eventType'.
    """
    #  reads the data member QScxmlEvent::EventType
    #      QScxmlEventBuilder::eventType
    return QScxmlEvent.EventType(self.uglySide.call(
        'ritual_get_18QScxmlEventBuilder9eventType',
    ))

  @id.GET
  def _getId(self) -> str:
    """
    Reads Qt's data member 'QString QScxmlEventBuilder::id'.
    """
    #  reads the data member QString QScxmlEventBuilder::id
    return self.uglySide.call('ritual_get_18QScxmlEventBuilder2id')

  @idLocation.GET
  def _getIdLocation(self) -> str:
    """
    Reads Qt's data member 'QString QScxmlEventBuilder::idLocation'.
    """
    #  reads the data member QString QScxmlEventBuilder::idLocation
    return self.uglySide.call('ritual_get_18QScxmlEventBuilder10idLocation')

  @target.GET
  def _getTarget(self) -> str:
    """
    Reads Qt's data member 'QString QScxmlEventBuilder::target'.
    """
    #  reads the data member QString QScxmlEventBuilder::target
    return self.uglySide.call('ritual_get_18QScxmlEventBuilder6target')

  @targetexpr.GET
  def _getTargetexpr(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlEventBuilder::targetexpr'.
    """
    #  reads the data member QScxmlExecutableContent::EvaluatorId
    #      QScxmlEventBuilder::targetexpr
    return self.uglySide.call('ritual_get_18QScxmlEventBuilder10targetexpr')

  @type.GET
  def _getType(self) -> str:
    """
    Reads Qt's data member 'QString QScxmlEventBuilder::type'.
    """
    #  reads the data member QString QScxmlEventBuilder::type
    return self.uglySide.call('ritual_get_18QScxmlEventBuilder4type')

  @typeexpr.GET
  def _getTypeexpr(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlEventBuilder::typeexpr'.
    """
    #  reads the data member QScxmlExecutableContent::EvaluatorId
    #      QScxmlEventBuilder::typeexpr
    return self.uglySide.call('ritual_get_18QScxmlEventBuilder8typeexpr')

  @namelist.GET
  def _getNamelist(self) -> Optional[int]:
    """
    Reads Qt's data member 'const
    QScxmlExecutableContent::Array<QScxmlExecutableContent::StringId> *
    QScxmlEventBuilder::namelist'.
    """
    #  reads the data member const
    #      QScxmlExecutableContent::Array<QScxmlExecutableContent::StringId>
    #      * QScxmlEventBuilder::namelist
    return self.uglySide.call('ritual_get_18QScxmlEventBuilder8namelist')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @stateMachine.SET
  def _setStateMachine(self, value: QScxmlStateMachine) -> None:
    """
    Writes Qt's data member 'QScxmlStateMachine *
    QScxmlEventBuilder::stateMachine'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QScxmlStateMachine
    if not isinstance(value, (QScxmlStateMachine, NoneType)):
      raise TypeException(
          'stateMachine', value, QScxmlStateMachine, NoneType)
    #  writes the data member QScxmlStateMachine *
    #      QScxmlEventBuilder::stateMachine
    self.uglySide.call(
        'ritual_set_18QScxmlEventBuilder12stateMachine',
        self._addressOf(value),
    )

  @instructionLocation.SET
  def _setInstructionLocation(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlEventBuilder::instructionLocation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('instructionLocation', value, int)
    #  writes the data member QScxmlExecutableContent::StringId
    #      QScxmlEventBuilder::instructionLocation
    self.uglySide.call(
        'ritual_set_18QScxmlEventBuilder19instructionLocation', value,
    )

  @event.SET
  def _setEvent(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QScxmlEventBuilder::event'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('event', value, str)
    #  writes the data member QString QScxmlEventBuilder::event
    self.uglySide.call('ritual_set_18QScxmlEventBuilder5event', value)

  @eventexpr.SET
  def _setEventexpr(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlEventBuilder::eventexpr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('eventexpr', value, int)
    #  writes the data member QScxmlExecutableContent::EvaluatorId
    #      QScxmlEventBuilder::eventexpr
    self.uglySide.call('ritual_set_18QScxmlEventBuilder9eventexpr', value)

  @contents.SET
  def _setContents(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QScxmlEventBuilder::contents'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('contents', value, str)
    #  writes the data member QString QScxmlEventBuilder::contents
    self.uglySide.call('ritual_set_18QScxmlEventBuilder8contents', value)

  @contentExpr.SET
  def _setContentExpr(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlEventBuilder::contentExpr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('contentExpr', value, int)
    #  writes the data member QScxmlExecutableContent::EvaluatorId
    #      QScxmlEventBuilder::contentExpr
    self.uglySide.call('ritual_set_18QScxmlEventBuilder11contentExpr', value)

  @eventType.SET
  def _setEventType(self, value: QScxmlEvent.EventType) -> None:
    """
    Writes Qt's data member 'QScxmlEvent::EventType
    QScxmlEventBuilder::eventType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QScxmlEvent.EventType):
      raise TypeException('eventType', value, QScxmlEvent.EventType)
    #  writes the data member QScxmlEvent::EventType
    #      QScxmlEventBuilder::eventType
    self.uglySide.call(
        'ritual_set_18QScxmlEventBuilder9eventType', value.value,
    )

  @id.SET
  def _setId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QScxmlEventBuilder::id'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('id', value, str)
    #  writes the data member QString QScxmlEventBuilder::id
    self.uglySide.call('ritual_set_18QScxmlEventBuilder2id', value)

  @idLocation.SET
  def _setIdLocation(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QScxmlEventBuilder::idLocation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('idLocation', value, str)
    #  writes the data member QString QScxmlEventBuilder::idLocation
    self.uglySide.call('ritual_set_18QScxmlEventBuilder10idLocation', value)

  @target.SET
  def _setTarget(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QScxmlEventBuilder::target'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('target', value, str)
    #  writes the data member QString QScxmlEventBuilder::target
    self.uglySide.call('ritual_set_18QScxmlEventBuilder6target', value)

  @targetexpr.SET
  def _setTargetexpr(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlEventBuilder::targetexpr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('targetexpr', value, int)
    #  writes the data member QScxmlExecutableContent::EvaluatorId
    #      QScxmlEventBuilder::targetexpr
    self.uglySide.call('ritual_set_18QScxmlEventBuilder10targetexpr', value)

  @type.SET
  def _setType(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QScxmlEventBuilder::type'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('type', value, str)
    #  writes the data member QString QScxmlEventBuilder::type
    self.uglySide.call('ritual_set_18QScxmlEventBuilder4type', value)

  @typeexpr.SET
  def _setTypeexpr(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlEventBuilder::typeexpr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('typeexpr', value, int)
    #  writes the data member QScxmlExecutableContent::EvaluatorId
    #      QScxmlEventBuilder::typeexpr
    self.uglySide.call('ritual_set_18QScxmlEventBuilder8typeexpr', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QScxmlEventBuilder:
    """
    Gives a new QScxmlEventBuilder made by Qt's copy constructor: a C++
    QScxmlEventBuilder of its own, which Python owns, holding what this one
    holds.
    """
    return QScxmlEventBuilder(self)

  def __deepcopy__(self, memo: dict) -> QScxmlEventBuilder:
    """As '__copy__': C++ copies a QScxmlEventBuilder whole."""
    return QScxmlEventBuilder(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlEventBuilder::QScxmlEventBuilder()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmleventbuilder.html#QScxmlEventBuilder
    """
    #  QScxmlEventBuilder::QScxmlEventBuilder()
    self._noteCreation(QScxmlEventBuilder, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN18QScxmlEventBuilderC1Ev',
    ))

  @overload(
      QScxmlStateMachine, str, WAIT['QScxmlExecutableContent.DoneData'],
  )
  @overload(QScxmlStateMachine, str, NoneType)
  @overload(NoneType, str, WAIT['QScxmlExecutableContent.DoneData'])
  @overload(NoneType, str, NoneType)
  def __init__(
      self,
      stateMachine: Optional[QScxmlStateMachine],
      eventName: str,
      doneData: Optional[QScxmlExecutableContent.DoneData],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlEventBuilder::QScxmlEventBuilder(QScxmlStateMachine *stateMachine,
    const QString &eventName, const QScxmlExecutableContent::DoneData
    *doneData)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmleventbuilder.html#QScxmlEventBuilder

    Parameters
    ----------

    stateMachine : Optional[QScxmlStateMachine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    eventName : str
      Passed on as it is: a QString is made of it for the call.

    doneData : Optional[QScxmlExecutableContent.DoneData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QScxmlEventBuilder::QScxmlEventBuilder(QScxmlStateMachine
    #      *stateMachine, const QString &eventName, const
    #      QScxmlExecutableContent::DoneData *doneData)
    self._noteCreation(QScxmlEventBuilder, lambda: Rituals.callFrom(
        'QtScxml',
        'ritual_ZN18QScxmlEventBuilderC1EP18QScxmlStateMachineRK7QStringPKN'
        '23QScxmlExecutableContent8DoneDataE',
        self._addressOf(stateMachine), eventName, self._addressOf(doneData),
    ))

  @overload(QScxmlStateMachine, WAIT['QScxmlExecutableContent.Send'])
  @overload(NoneType, WAIT['QScxmlExecutableContent.Send'])
  def __init__(
      self,
      stateMachine: Optional[QScxmlStateMachine],
      send: QScxmlExecutableContent.Send,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlEventBuilder::QScxmlEventBuilder(QScxmlStateMachine *stateMachine,
    const QScxmlExecutableContent::Send &send)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmleventbuilder.html#QScxmlEventBuilder

    Parameters
    ----------

    stateMachine : Optional[QScxmlStateMachine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    send : QScxmlExecutableContent.Send
      Passed on as a value: Qt reads the C++ QScxmlExecutableContent::Send,
      which stays Python's own.
    """
    #  QScxmlEventBuilder::QScxmlEventBuilder(QScxmlStateMachine
    #      *stateMachine, const QScxmlExecutableContent::Send &send)
    self._noteCreation(QScxmlEventBuilder, lambda: Rituals.callFrom(
        'QtScxml',
        'ritual_ZN18QScxmlEventBuilderC1EP18QScxmlStateMachineRKN23QScxmlEx'
        'ecutableContent4SendE',
        self._addressOf(stateMachine), self._valueOf(send),
    ))

  @overload(THIS)
  def __init__(self, other: QScxmlEventBuilder) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlEventBuilder::QScxmlEventBuilder(const QScxmlEventBuilder
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmleventbuilder.html#QScxmlEventBuilder

    Parameters
    ----------

    other : QScxmlEventBuilder
      Passed on as a value: Qt reads the C++ QScxmlEventBuilder, which stays
      Python's own.
    """
    #  QScxmlEventBuilder::QScxmlEventBuilder(const QScxmlEventBuilder
    #      &other)
    self._noteCreation(QScxmlEventBuilder, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN18QScxmlEventBuilderC1ERKS_',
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

  def init(self) -> None:
    """
    Calls Qt's 'void QScxmlEventBuilder::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmleventbuilder.html#init
    """
    #  void QScxmlEventBuilder::init()
    self.uglySide.call('ritual_ZN18QScxmlEventBuilder4initEv')

  @overload(str, str)
  @overload(str, str, str)
  def submitError(self, type: str, msg: str, sendid: str = '') -> None:
    """
    Calls Qt's 'void QScxmlEventBuilder::submitError(const QString &type,
    const QString &msg, const QString &sendid)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmleventbuilder.html#submitError

    Parameters
    ----------

    type : str
      Passed on as it is: a QString is made of it for the call.

    msg : str
      Passed on as it is: a QString is made of it for the call.

    sendid : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void QScxmlEventBuilder::submitError(const QString &type, const
    #      QString &msg, const QString &sendid)
    self.uglySide.call(
        'ritual_ZN18QScxmlEventBuilder11submitErrorERK7QStringS2_S2_',
        type, msg, sendid,
    )

  @staticmethod
  def buildEvent(*__, **_) -> Never:
    """
    Qt's 'QScxmlEvent *QScxmlEventBuilder::buildEvent()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'NoEvaluator'; did you mean
    'QScxmlExecutableContent::NoEvaluator'?.
    """
    raise NotImplementedError(
        "'QScxmlEventBuilder.buildEvent' has no cute function yet. Qt's "
        "'QScxmlEvent *QScxmlEventBuilder::buildEvent()': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'NoEvaluator'; did you "
        "mean 'QScxmlExecutableContent::NoEvaluator'?.")

  @staticmethod
  def errorEvent(*__, **_) -> Never:
    """
    Qt's 'QScxmlEvent *QScxmlEventBuilder::errorEvent(QScxmlStateMachine
    *stateMachine, const QString &name, const QString &message, const QString
    &sendid)': leans on 'QScxmlEventBuilder::buildEvent()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QScxmlEventBuilder.errorEvent' has no cute function yet. Qt's "
        "'QScxmlEvent *QScxmlEventBuilder::errorEvent(QScxmlStateMachine "
        "*stateMachine, const QString &name, const QString &message, const "
        "QString &sendid)': leans on 'QScxmlEventBuilder::buildEvent()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def evaluate(*__, **_) -> Never:
    """
    - Qt's 'bool QScxmlEventBuilder::evaluate(const
      QScxmlExecutableContent::ParameterInfo &param, QScxmlStateMachine
      *stateMachine, QVariantMap &keyValues)': cannot be called and cannot be
      called through the meta-object and cannot be copied: no header file has
      its code, Qt's source does not mark it or its class for use from
      outside Qt or writes it 'inline' or nowhere, and it is no signal, slot
      or invokable function giving back nothing, of a class built on QObject,
      and Qt's source has no code for it that could be told from the rest.
    - Qt's 'bool QScxmlEventBuilder::evaluate(const
      QScxmlExecutableContent::Array<QScxmlExecutableContent::ParameterInfo>
      *params, QScxmlStateMachine *stateMachine, QVariantMap &keyValues)':
      Qt's library has no name for it, and its code in Qt's source does not
      compile apart from its file: unknown type name 'ParameterInfo'; did you
      mean 'QScxmlExecutableContent::ParameterInfo'?.
    """
    raise NotImplementedError(
        "'QScxmlEventBuilder.evaluate' has no cute function yet. Qt's 'bool "
        "QScxmlEventBuilder::evaluate(const "
        "QScxmlExecutableContent::ParameterInfo &param, QScxmlStateMachine "
        "*stateMachine, QVariantMap &keyValues)': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest. Qt's 'bool "
        "QScxmlEventBuilder::evaluate(const "
        "QScxmlExecutableContent::Array<QScxmlExecutableContent::ParameterIn"
        "fo> *params, QScxmlStateMachine *stateMachine, QVariantMap "
        "&keyValues)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: unknown type "
        "name 'ParameterInfo'; did you mean "
        "'QScxmlExecutableContent::ParameterInfo'?.")

  @staticmethod
  def generateId(*__, **_) -> Never:
    """
    Qt's 'QString QScxmlEventBuilder::generateId() const': leans on
    'QScxmlEventBuilder::idCounter', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QScxmlEventBuilder.generateId' has no cute function yet. Qt's "
        "'QString QScxmlEventBuilder::generateId() const': leans on "
        "'QScxmlEventBuilder::idCounter', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")
