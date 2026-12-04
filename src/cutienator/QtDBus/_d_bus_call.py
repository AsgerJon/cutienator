"""DBusCall is the call of D-Bus an object of a program is serving."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import contextlib
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, Iterator, List, Optional, Tuple

  from . import QDBusConnection, QDBusMessage

#  The error the carrier answers with when a reply cannot be read.
FAILED = 'org.freedesktop.DBus.Error.Failed'


class DBusCall:
  """
  A call of D-Bus, or of the carrier, that an object of a program is
  serving: what 'QDBusContext' tells the slot answering it. Qt keeps
  this for an object of a class of its own, and calls it its context;
  an object of a class of a program is served by 'DBusExporter', which
  makes a DBusCall for each call and holds it while the slot runs, for
  the object and, for an adaptor, for its parent too:

    class Notes(QObject, QDBusContext):
      @Slot
      def Take(self, text: str) -> str:
        if not text:
          self.sendErrorReply('org.example.Empty', 'Nothing to take.')
          return ''
        caller = self.message().service()
        ...

  A slot may answer later, as in Qt: it calls 'setDelayedReply(True)',
  keeps 'message()' and 'connection()', and later sends
  'message().createReply(values)' through the connection. What it
  gives back is then not sent.

  Where no D-Bus runs, as on Windows and macOS, the call came over the
  carrier: 'message()' is a QDBusMessage made of it, its 'service()'
  naming the calling program as ':carrier.N', and a reply or error made
  of it and sent through 'connection()' goes back over the carrier.

  This file is written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  The calls being served, by the number of each object serving one,
  #  the last the call of the slot running now.
  __serving_calls__ = dict()  # type: Dict[int, List[DBusCall]]
  #  The calls made over the carrier, by the number of their message,
  #  and the replies made of those messages and not sent yet, by number,
  #  each with the call it answers. Each is let go once answered.
  __carrier_messages__ = dict()  # type: Dict[int, DBusCall]
  __carrier_replies__ = dict()  # type: Dict[int, Tuple[Any, DBusCall]]

  #  Private Variables
  #  The connection and the message of the call; whether it is answered
  #  later; the function answering over the carrier, None on D-Bus; the
  #  hints of the values of the answer; whether it is answered.
  __call_connection__ = None
  __call_message__ = None
  __delayed_reply__ = False
  __carrier_answer__ = None
  __reply_hints__ = None
  __call_answered__ = False

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, connection: QDBusConnection, message: QDBusMessage,
               carrierAnswer: Optional[Callable] = None) -> None:
    """A call come over the connection as the message. Over the carrier,
    'carrierAnswer' sends the answer: ('reply', values, hints) or
    ('error', name, text)."""
    self.__call_connection__ = connection
    self.__call_message__ = message
    self.__carrier_answer__ = carrierAnswer
    self.__reply_hints__ = []
    if carrierAnswer is not None:
      DBusCall.__carrier_messages__[id(message)] = self

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CLASS METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def of(cls, target: Any) -> Optional[DBusCall]:
    """Gives the call the object is serving now; None when it serves
    none, as outside a slot called over D-Bus."""
    stack = cls.__serving_calls__.get(id(target), None)
    return stack[-1] if stack else None

  @classmethod
  @contextlib.contextmanager
  def serving(cls, targets: List[Any], call: Optional[DBusCall],
              ) -> Iterator[None]:
    """Holds the call for each object while the block runs: the object
    whose slot is called and, for an adaptor, its parent."""
    if call is None:
      yield
      return
    keys = [id(target) for target in targets]
    for key in keys:
      cls.__serving_calls__.setdefault(key, []).append(call)
    try:
      yield
    finally:
      for key in keys:
        stack = cls.__serving_calls__.get(key, [])
        if stack:
          stack.pop()
        if not stack:
          cls.__serving_calls__.pop(key, None)

  @classmethod
  def noteReply(cls, message: Any, reply: Any) -> None:
    """Notes a reply or error made of the message of a call come over
    the carrier, so that sending it answers that call."""
    call = cls.__carrier_messages__.get(id(message), None)
    if call is not None:
      cls.__carrier_replies__[id(reply)] = (reply, call)

  @classmethod
  def takeReply(cls, reply: Any) -> Optional[DBusCall]:
    """Gives the call over the carrier a reply was made for, and lets go
    of the note; None for any other message."""
    held = cls.__carrier_replies__.pop(id(reply), None)
    if held is None or held[0] is not reply:
      return None
    return held[1]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def connection(self) -> QDBusConnection:
    """Gives the connection the call came over."""
    return self.__call_connection__

  def message(self) -> QDBusMessage:
    """Gives the message of the call."""
    return self.__call_message__

  def isCarrier(self) -> bool:
    """Says whether the call came over the carrier."""
    return self.__carrier_answer__ is not None

  def isDelayedReply(self) -> bool:
    """Says whether the slot answers later, and its return is not
    sent."""
    return self.__delayed_reply__

  def setDelayedReply(self, enable: bool) -> None:
    """Has the slot answer later, or not."""
    self.__delayed_reply__ = bool(enable)

  def setReplyHints(self, hints: List[Any]) -> None:
    """Notes the hints of the values the method answers with, to read a
    reply sent later over the carrier."""
    self.__reply_hints__ = [*hints]

  def sendErrorReply(self, name: str, text: str) -> None:
    """Answers the call with an error, as Qt's 'sendErrorReply': what
    the slot gives back is then not sent."""
    self.setDelayedReply(True)
    self.__call_connection__.send(
        self.__call_message__.createErrorReply(name, text))

  def answerCarrier(self, reply: QDBusMessage) -> bool:
    """
    Sends a reply or error made of the message of this call back over
    the carrier; False when it is answered already.

    Raises
    ------

    TypeError
      A value of the reply is not of the type the method answers with.
    """
    from . import QDBusMessage
    from ._d_bus_types import DBusTypes
    if self.__call_answered__:
      return False
    self.__call_answered__ = True
    DBusCall.__carrier_messages__.pop(id(self.__call_message__), None)
    if reply.type() == QDBusMessage.MessageType.ErrorMessage:
      self.__carrier_answer__('error', reply.errorName(),
                              reply.errorMessage())
      return True
    given = reply.arguments()
    hints = self.__reply_hints__
    if len(given) != len(hints):
      infoSpec = """The reply carries %d values, and the method answers
      with %d."""
      info = infoSpec % (len(given), len(hints))
      self.__carrier_answer__('error', FAILED, ' '.join(info.split()))
      raise TypeError(' '.join(info.split()))
    values = [DBusTypes.readValue(given[index], hint)
              for index, hint in enumerate(hints)]
    self.__carrier_answer__('reply', values, hints)
    return True
