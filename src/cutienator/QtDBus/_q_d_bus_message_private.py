"""
QDBusMessagePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDBus/6.12.0/QtDBus/private/qdbusmessage_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDBusMessagePrivate to be private: it declares the class in a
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
from ..QtCore import QList
from . import QDBusMessage

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDBusMessagePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDBusMessagePrivate: a plain Python object standing
  in front of one C++ QDBusMessagePrivate.

  C++ hands a QDBusMessagePrivate around as a copy, so every C++
  QDBusMessagePrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDBusMessagePrivate that has a ritual and that
  Python can call so far, 3 names in all: 'createResponseLink',
  'setParametersValidated', 'isLocal'. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QDBusMessagePrivate that Python
  can read are attributes, 17 in all: 'arguments', 'service', 'path',
  'interface', 'name', 'message', 'signature', 'localReply', 'ref', 'type',
  'serial', 'delayedReply', 'parametersValidated', 'localMessage',
  'autoStartService', 'interactiveAuthorizationAllowed', 'isReplyRequired';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDBusMessagePrivate::~QDBusMessagePrivate()': the destructor:
    Python removes its C++ QDBusMessagePrivate by it, and has no other use
    for it.

  What has no ritual
  ------------------

  4 of the 10 functions Qt declares: 3 leans on 'qdbus_resolve_me(char
  const*)', which Qt's source does not mark for use from outside Qt and has
  no code for that could be taken; 1 Qt's library has no name for it, and its
  code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QDBusMessagePrivate is created at the first use, not by
    'QDBusMessagePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDBusMessagePrivate back gives a copy the ritual made
    for Python, in a new cute QDBusMessagePrivate.
  - Each name of Qt's QDBusMessagePrivate that has no cute function yet,
    'fromDBusMessage', 'makeLocal', 'makeLocalReply', 'toDBusMessage', holds
    a function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QDBusMessage, bool)
  def setParametersValidated(msg: QDBusMessage, enable: bool) -> None:
    """
    Calls Qt's 'void QDBusMessagePrivate::setParametersValidated(QDBusMessage
    &msg, bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmessageprivate.html#setParametersValidated

    Parameters
    ----------

    msg : QDBusMessage
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    enable : bool
      Passed on as it is.
    """
    #  void QDBusMessagePrivate::setParametersValidated(QDBusMessage &msg,
    #      bool enable)
    Rituals.call(
        'ritual_ZN19QDBusMessagePrivate22setParametersValidatedER12QDBusMes'
        'sageb',
        CuteMixin._addressOf(msg), enable,
    )

  @staticmethod
  @overload(QDBusMessage)
  def isLocal(msg: QDBusMessage) -> bool:
    """
    Calls Qt's 'bool QDBusMessagePrivate::isLocal(const QDBusMessage &msg)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusmessageprivate.html#isLocal

    Parameters
    ----------

    msg : QDBusMessage
      Passed on as a value: Qt reads the C++ QDBusMessage, which stays
      Python's own.
    """
    #  bool QDBusMessagePrivate::isLocal(const QDBusMessage &msg)
    return Rituals.call(
        'ritual_ZN19QDBusMessagePrivate7isLocalERK12QDBusMessage',
        CuteMixin._valueOf(msg),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusMessagePrivate'

  #  Qt's '~QDBusMessagePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QDBusMessagePrivate behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QDBusMessagePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDBusMessagePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  arguments = Field()
  service = Field()
  path = Field()
  interface = Field()
  name = Field()
  message = Field()
  signature = Field()
  localReply = Field()
  ref = Field()
  type = Field()
  serial = Field()
  delayedReply = Field()
  parametersValidated = Field()
  localMessage = Field()
  autoStartService = Field()
  interactiveAuthorizationAllowed = Field()
  isReplyRequired = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @arguments.GET
  def _getArguments(self) -> QList[QVariant]:
    """
    Reads Qt's data member 'QList<QVariant> QDBusMessagePrivate::arguments'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QDBusMessagePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QVariant> QDBusMessagePrivate::arguments
    address = self.uglySide.call(
        'ritual_get_19QDBusMessagePrivate9arguments',
    )
    from ..QtCore import QVariant
    return QList[QVariant]._cuteInside(address, self)

  @service.GET
  def _getService(self) -> str:
    """
    Reads Qt's data member 'QString QDBusMessagePrivate::service'.
    """
    #  reads the data member QString QDBusMessagePrivate::service
    return self.uglySide.call('ritual_get_19QDBusMessagePrivate7service')

  @path.GET
  def _getPath(self) -> str:
    """
    Reads Qt's data member 'QString QDBusMessagePrivate::path'.
    """
    #  reads the data member QString QDBusMessagePrivate::path
    return self.uglySide.call('ritual_get_19QDBusMessagePrivate4path')

  @interface.GET
  def _getInterface(self) -> str:
    """
    Reads Qt's data member 'QString QDBusMessagePrivate::interface'.
    """
    #  reads the data member QString QDBusMessagePrivate::interface
    return self.uglySide.call('ritual_get_19QDBusMessagePrivate9interface')

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QDBusMessagePrivate::name'.
    """
    #  reads the data member QString QDBusMessagePrivate::name
    return self.uglySide.call('ritual_get_19QDBusMessagePrivate4name')

  @message.GET
  def _getMessage(self) -> str:
    """
    Reads Qt's data member 'QString QDBusMessagePrivate::message'.
    """
    #  reads the data member QString QDBusMessagePrivate::message
    return self.uglySide.call('ritual_get_19QDBusMessagePrivate7message')

  @signature.GET
  def _getSignature(self) -> str:
    """
    Reads Qt's data member 'QString QDBusMessagePrivate::signature'.
    """
    #  reads the data member QString QDBusMessagePrivate::signature
    return self.uglySide.call('ritual_get_19QDBusMessagePrivate9signature')

  @localReply.GET
  def _getLocalReply(self) -> Optional[QDBusMessage]:
    """
    Reads Qt's data member 'QDBusMessage * QDBusMessagePrivate::localReply'.
    """
    #  reads the data member QDBusMessage * QDBusMessagePrivate::localReply
    address = self.uglySide.call(
        'ritual_get_19QDBusMessagePrivate10localReply',
    )
    return QDBusMessage._cuteAt(address)

  @ref.GET
  def _getRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QDBusMessagePrivate::ref' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QDBusMessagePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QAtomicInt QDBusMessagePrivate::ref
    address = self.uglySide.call('ritual_get_19QDBusMessagePrivate3ref')
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @type.GET
  def _getType(self) -> QDBusMessage.MessageType:
    """
    Reads Qt's data member 'QDBusMessage::MessageType
    QDBusMessagePrivate::type'.
    """
    #  reads the data member QDBusMessage::MessageType
    #      QDBusMessagePrivate::type
    return QDBusMessage.MessageType(self.uglySide.call(
        'ritual_get_19QDBusMessagePrivate4type',
    ))

  @serial.GET
  def _getSerial(self) -> int:
    """
    Reads Qt's data member 'uint32_t QDBusMessagePrivate::serial'.
    """
    #  reads the data member uint32_t QDBusMessagePrivate::serial
    return self.uglySide.call('ritual_get_19QDBusMessagePrivate6serial')

  @delayedReply.GET
  def _getDelayedReply(self) -> int:
    """
    Reads Qt's data member 'uint QDBusMessagePrivate::delayedReply'.
    """
    #  reads the data member uint QDBusMessagePrivate::delayedReply
    return self.uglySide.call(
        'ritual_get_19QDBusMessagePrivate12delayedReply',
    )

  @parametersValidated.GET
  def _getParametersValidated(self) -> int:
    """
    Reads Qt's data member 'uint QDBusMessagePrivate::parametersValidated'.
    """
    #  reads the data member uint QDBusMessagePrivate::parametersValidated
    return self.uglySide.call(
        'ritual_get_19QDBusMessagePrivate19parametersValidated',
    )

  @localMessage.GET
  def _getLocalMessage(self) -> int:
    """
    Reads Qt's data member 'uint QDBusMessagePrivate::localMessage'.
    """
    #  reads the data member uint QDBusMessagePrivate::localMessage
    return self.uglySide.call(
        'ritual_get_19QDBusMessagePrivate12localMessage',
    )

  @autoStartService.GET
  def _getAutoStartService(self) -> int:
    """
    Reads Qt's data member 'uint QDBusMessagePrivate::autoStartService'.
    """
    #  reads the data member uint QDBusMessagePrivate::autoStartService
    return self.uglySide.call(
        'ritual_get_19QDBusMessagePrivate16autoStartService',
    )

  @interactiveAuthorizationAllowed.GET
  def _getInteractiveAuthorizationAllowed(self) -> int:
    """
    Reads Qt's data member 'uint
    QDBusMessagePrivate::interactiveAuthorizationAllowed'.
    """
    #  reads the data member uint
    #      QDBusMessagePrivate::interactiveAuthorizationAllowed
    return self.uglySide.call(
        'ritual_get_19QDBusMessagePrivate31interactiveAuthorizationAllowed',
    )

  @isReplyRequired.GET
  def _getIsReplyRequired(self) -> int:
    """
    Reads Qt's data member 'uint QDBusMessagePrivate::isReplyRequired'.
    """
    #  reads the data member uint QDBusMessagePrivate::isReplyRequired
    return self.uglySide.call(
        'ritual_get_19QDBusMessagePrivate15isReplyRequired',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @arguments.SET
  def _setArguments(self, value: QList[QVariant]) -> None:
    """
    Writes Qt's data member 'QList<QVariant> QDBusMessagePrivate::arguments'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QList[QVariant](value)
    if not isinstance(value, QList[QVariant]):
      raise TypeException('arguments', value, QList[QVariant])
    #  writes the data member QList<QVariant> QDBusMessagePrivate::arguments
    self.uglySide.call(
        'ritual_set_19QDBusMessagePrivate9arguments', self._valueOf(value),
    )

  @service.SET
  def _setService(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusMessagePrivate::service'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('service', value, str)
    #  writes the data member QString QDBusMessagePrivate::service
    self.uglySide.call('ritual_set_19QDBusMessagePrivate7service', value)

  @path.SET
  def _setPath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusMessagePrivate::path'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('path', value, str)
    #  writes the data member QString QDBusMessagePrivate::path
    self.uglySide.call('ritual_set_19QDBusMessagePrivate4path', value)

  @interface.SET
  def _setInterface(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusMessagePrivate::interface'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('interface', value, str)
    #  writes the data member QString QDBusMessagePrivate::interface
    self.uglySide.call('ritual_set_19QDBusMessagePrivate9interface', value)

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusMessagePrivate::name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QDBusMessagePrivate::name
    self.uglySide.call('ritual_set_19QDBusMessagePrivate4name', value)

  @message.SET
  def _setMessage(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusMessagePrivate::message'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('message', value, str)
    #  writes the data member QString QDBusMessagePrivate::message
    self.uglySide.call('ritual_set_19QDBusMessagePrivate7message', value)

  @signature.SET
  def _setSignature(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusMessagePrivate::signature'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('signature', value, str)
    #  writes the data member QString QDBusMessagePrivate::signature
    self.uglySide.call('ritual_set_19QDBusMessagePrivate9signature', value)

  @localReply.SET
  def _setLocalReply(self, value: QDBusMessage) -> None:
    """
    Writes Qt's data member 'QDBusMessage * QDBusMessagePrivate::localReply'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QDBusMessage, NoneType)):
      raise TypeException('localReply', value, QDBusMessage, NoneType)
    #  writes the data member QDBusMessage * QDBusMessagePrivate::localReply
    self.uglySide.call(
        'ritual_set_19QDBusMessagePrivate10localReply',
        self._addressOf(value),
    )

  @ref.SET
  def _setRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QDBusMessagePrivate::ref'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('ref', value, QAtomicInt)
    #  writes the data member QAtomicInt QDBusMessagePrivate::ref
    self.uglySide.call(
        'ritual_set_19QDBusMessagePrivate3ref', self._valueOf(value),
    )

  @type.SET
  def _setType(self, value: QDBusMessage.MessageType) -> None:
    """
    Writes Qt's data member 'QDBusMessage::MessageType
    QDBusMessagePrivate::type'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QDBusMessage.MessageType):
      raise TypeException('type', value, QDBusMessage.MessageType)
    #  writes the data member QDBusMessage::MessageType
    #      QDBusMessagePrivate::type
    self.uglySide.call('ritual_set_19QDBusMessagePrivate4type', value.value)

  @serial.SET
  def _setSerial(self, value: int) -> None:
    """
    Writes Qt's data member 'uint32_t QDBusMessagePrivate::serial'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('serial', value, int)
    #  writes the data member uint32_t QDBusMessagePrivate::serial
    self.uglySide.call('ritual_set_19QDBusMessagePrivate6serial', value)

  @delayedReply.SET
  def _setDelayedReply(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QDBusMessagePrivate::delayedReply'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('delayedReply', value, int)
    #  writes the data member uint QDBusMessagePrivate::delayedReply
    self.uglySide.call(
        'ritual_set_19QDBusMessagePrivate12delayedReply', value,
    )

  @parametersValidated.SET
  def _setParametersValidated(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QDBusMessagePrivate::parametersValidated'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('parametersValidated', value, int)
    #  writes the data member uint QDBusMessagePrivate::parametersValidated
    self.uglySide.call(
        'ritual_set_19QDBusMessagePrivate19parametersValidated', value,
    )

  @localMessage.SET
  def _setLocalMessage(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QDBusMessagePrivate::localMessage'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('localMessage', value, int)
    #  writes the data member uint QDBusMessagePrivate::localMessage
    self.uglySide.call(
        'ritual_set_19QDBusMessagePrivate12localMessage', value,
    )

  @autoStartService.SET
  def _setAutoStartService(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QDBusMessagePrivate::autoStartService'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('autoStartService', value, int)
    #  writes the data member uint QDBusMessagePrivate::autoStartService
    self.uglySide.call(
        'ritual_set_19QDBusMessagePrivate16autoStartService', value,
    )

  @interactiveAuthorizationAllowed.SET
  def _setInteractiveAuthorizationAllowed(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QDBusMessagePrivate::interactiveAuthorizationAllowed'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('interactiveAuthorizationAllowed', value, int)
    #  writes the data member uint
    #      QDBusMessagePrivate::interactiveAuthorizationAllowed
    self.uglySide.call(
        'ritual_set_19QDBusMessagePrivate31interactiveAuthorizationAllowed',
        value,
    )

  @isReplyRequired.SET
  def _setIsReplyRequired(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QDBusMessagePrivate::isReplyRequired'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isReplyRequired', value, int)
    #  writes the data member uint QDBusMessagePrivate::isReplyRequired
    self.uglySide.call(
        'ritual_set_19QDBusMessagePrivate15isReplyRequired', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDBusMessagePrivate:
    """
    Gives a new QDBusMessagePrivate made by Qt's copy constructor: a C++
    QDBusMessagePrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QDBusMessagePrivate(self)

  def __deepcopy__(self, memo: dict) -> QDBusMessagePrivate:
    """As '__copy__': C++ copies a QDBusMessagePrivate whole."""
    return QDBusMessagePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QDBusMessagePrivate::QDBusMessagePrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmessageprivate.html#QDBusMessagePrivate
    """
    #  QDBusMessagePrivate::QDBusMessagePrivate()
    self._noteCreation(QDBusMessagePrivate, lambda: Rituals.call(
        'ritual_ZN19QDBusMessagePrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDBusMessagePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QDBusMessagePrivate::QDBusMessagePrivate(const QDBusMessagePrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmessageprivate.html#QDBusMessagePrivate

    Parameters
    ----------

    other : QDBusMessagePrivate
      Passed on as a value: Qt reads the C++ QDBusMessagePrivate, which stays
      Python's own.
    """
    #  QDBusMessagePrivate::QDBusMessagePrivate(const QDBusMessagePrivate
    #      &other)
    self._noteCreation(QDBusMessagePrivate, lambda: Rituals.call(
        'ritual_ZN19QDBusMessagePrivateC1ERKS_', self._valueOf(other),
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
  @overload(NoneType)
  def createResponseLink(self, call: Optional[QDBusMessagePrivate]) -> None:
    """
    Calls Qt's 'void QDBusMessagePrivate::createResponseLink(const
    QDBusMessagePrivate *call)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmessageprivate.html#createResponseLink

    Parameters
    ----------

    call : Optional[QDBusMessagePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDBusMessagePrivate::createResponseLink(const QDBusMessagePrivate
    #      *call)
    self.uglySide.call(
        'ritual_ZN19QDBusMessagePrivate18createResponseLinkEPKS_',
        self._addressOf(call),
    )

  @staticmethod
  def fromDBusMessage(*__, **_) -> Never:
    """
    Qt's 'QDBusMessage QDBusMessagePrivate::fromDBusMessage(DBusMessage
    *dmsg, QDBusConnection::ConnectionCapabilities capabilities)': leans on
    'qdbus_resolve_me(char const*)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusMessagePrivate.fromDBusMessage' has no cute function yet. "
        "Qt's 'QDBusMessage "
        "QDBusMessagePrivate::fromDBusMessage(DBusMessage *dmsg, "
        "QDBusConnection::ConnectionCapabilities capabilities)': leans on "
        "'qdbus_resolve_me(char const*)', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def makeLocal(*__, **_) -> Never:
    """
    Qt's 'QDBusMessage QDBusMessagePrivate::makeLocal(const
    QDBusConnectionPrivate &conn, const QDBusMessage &asSent)': leans on
    'qdbus_resolve_me(char const*)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusMessagePrivate.makeLocal' has no cute function yet. Qt's "
        "'QDBusMessage QDBusMessagePrivate::makeLocal(const "
        "QDBusConnectionPrivate &conn, const QDBusMessage &asSent)': leans "
        "on 'qdbus_resolve_me(char const*)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def makeLocalReply(*__, **_) -> Never:
    """
    Qt's 'QDBusMessage QDBusMessagePrivate::makeLocalReply(const
    QDBusConnectionPrivate &conn, const QDBusMessage &asSent)': leans on
    'qdbus_resolve_me(char const*)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusMessagePrivate.makeLocalReply' has no cute function yet. "
        "Qt's 'QDBusMessage QDBusMessagePrivate::makeLocalReply(const "
        "QDBusConnectionPrivate &conn, const QDBusMessage &asSent)': leans "
        "on 'qdbus_resolve_me(char const*)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def toDBusMessage(*__, **_) -> Never:
    """
    Qt's 'DBusMessage *QDBusMessagePrivate::toDBusMessage(const QDBusMessage
    &message, QDBusConnection::ConnectionCapabilities capabilities,
    QDBusError *error)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: use of undeclared
    identifier 'data'; did you mean 'std::data'?.
    """
    raise NotImplementedError(
        "'QDBusMessagePrivate.toDBusMessage' has no cute function yet. Qt's "
        "'DBusMessage *QDBusMessagePrivate::toDBusMessage(const "
        "QDBusMessage &message, QDBusConnection::ConnectionCapabilities "
        "capabilities, QDBusError *error)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: use of undeclared identifier 'data'; did you mean "
        "'std::data'?.")
