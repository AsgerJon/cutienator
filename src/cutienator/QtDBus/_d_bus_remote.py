"""DBusRemote calls another program on D-Bus by what it says it offers."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import typing
import xml.etree.ElementTree as ElementTree
from typing import TYPE_CHECKING

from ..QtCore import QList, QVariant
from . import QDBus, QDBusMessage, QDBusPendingCallWatcher
from ._d_bus_carrier import DBusCarrier
from ._d_bus_fault import DBusFault
from ._d_bus_translators import DBusTranslators
from ._d_bus_typed import DBusTyped
from ._d_bus_types import DBusTypes

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional, Tuple

  from . import QDBusConnection, QDBusInterface

#  The interfaces of D-Bus every object offers, through which another
#  program is asked what it offers, and its properties are read and set.
INTROSPECTABLE = 'org.freedesktop.DBus.Introspectable'
PROPERTIES = 'org.freedesktop.DBus.Properties'

#  The error a call of a method the other program does not offer is
#  answered with.
UNKNOWN_METHOD = 'org.freedesktop.DBus.Error.UnknownMethod'


class DBusRemote:
  """
  Calls another program on D-Bus for a QDBusInterface, by what the
  other program says it offers: it asks once, with 'Introspect', and
  reads the methods, properties and signals of the interface, each with
  its signature. So every method can be called, its arguments written
  in exactly the types it takes, structs and dicts of any types
  included, and its answer read as Python has it; see 'DBusTypes'. Qt's
  own QDBusInterface leaves out every method taking a type it has no
  class for.

  'QDBusInterface.__getattr__' and '__setattr__' use it:

    player = QDBusInterface('org.mpris.MediaPlayer2.vlc',
                            '/org/mpris/MediaPlayer2',
                            'org.mpris.MediaPlayer2.Player')
    player.PlayPause()                  # a method, waits for the answer
    player.Seek.later(onSeeked, 10**6)  # does not wait; see 'DBusMethod'
    player.Volume                       # a property, read
    player.Volume = 0.5                 # a property, set

  This file is written by hand.

  What to expect
  --------------

  - A method gives what the other program answers: None for nothing,
    the value for one, a tuple for more.
  - An answer that is an error raises RuntimeError, naming it.
  - Setting a property the other program offers read only raises
    AttributeError.
  - What the other program offers is asked once, the first time it is
    needed; a program not on the bus then is asked again the next time.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  The watchers of the calls not answered yet, kept alive here until
  #  their answer comes.
  __waiting_calls__ = set()

  #  Private Variables
  #  The interface it calls for, and what the other program offers: its
  #  methods, each name with its forms, as the interface, the signatures
  #  in and out; its properties, each with the interface, its signature
  #  and whether it is written to; and its signals.
  __remote_interface__ = None
  __remote_offer__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, interface: QDBusInterface) -> None:
    """The remote of one QDBusInterface; see 'of'."""
    self.__remote_interface__ = interface

  @staticmethod
  def of(interface: QDBusInterface) -> DBusRemote:
    """Gives the remote of a QDBusInterface, made at the first ask and
    kept on it."""
    found = vars(interface).get('__dbus_remote__', None)
    if found is None:
      found = DBusRemote(interface)
      object.__setattr__(interface, '__dbus_remote__', found)
    return found

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getOffer(self) -> Dict[str, Dict[str, Any]]:
    """Gives what the other program offers, asked once; empty when it
    does not answer, as a program not on the bus, and asked again the
    next time."""
    if self.__remote_offer__ is None:
      offer = self._readOffer()
      if offer is None:
        return dict(methods={}, properties={}, signals={})
      self.__remote_offer__ = offer
    return self.__remote_offer__

  def hasMethod(self, name: str) -> bool:
    """Says whether the other program offers a method of the name."""
    return name in self.getOffer()['methods']

  def hasProperty(self, name: str) -> bool:
    """Says whether the other program offers a property of the name."""
    return name in self.getOffer()['properties']

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def call(self, name: str, args: tuple) -> Any:
    """
    Calls a method of the other program and waits for its answer: None
    for nothing, the value for one, a tuple for more.

    Raises
    ------

    AttributeError
      The other program offers no method of the name.

    TypeError
      No form takes the arguments, or one is not of the type it takes.

    DBusFault
      The other program answered with an error, which is named.
    """
    interface, hints, outputs = self._prepare(name, args)
    return self._packAnswers(
        self._send(interface, name, [*args], hints, outputs))

  def callLater(self, name: str, callback: Callable, args: tuple,
                failed: Optional[Callable] = None) -> None:
    """
    Calls a method of the other program without waiting: 'callback' is
    called with the values of its answer when it comes, as Qt's loop
    runs; 'failed', when given, with the DBusFault of an answer that is
    an error, which else is raised where Python was.

    Raises
    ------

    AttributeError
      The other program offers no method of the name.

    TypeError
      No form takes the arguments, or one is not of the type it takes.
    """
    from ..QtDBus import QDBusAbstractInterface as Remote
    from ..native import MainThread
    interface, hints, outputs = self._prepare(name, args)

    def answered(values: List[Any]) -> None:
      callback(*self._readValues(values, outputs))

    def broken(fault: DBusFault) -> None:
      if failed is None:
        raise fault
      failed(fault)

    mode = self._mode()
    remote = self.__remote_interface__
    if mode == 'carrier':
      DBusCarrier.of(Remote.connection(remote)).callLater(
          Remote.service(remote), Remote.path(remote), interface, name,
          [*args],
          hints, answered, broken)
      return
    if mode == 'translator':
      def later() -> None:
        try:
          values = self._send(interface, name, [*args], hints, outputs)
        except DBusFault as fault:
          broken(fault)
          return
        callback(*values)

      MainThread.call(later)
      return
    message = self._dbusMessage(interface, name, [*args], hints)
    watcher = QDBusPendingCallWatcher(
        Remote.connection(remote).asyncCall(message))
    waiting = DBusRemote.__waiting_calls__
    waiting.add(watcher)

    def finished(*_: Any) -> None:
      waiting.discard(watcher)
      try:
        values = self._readAnswer(name, watcher.reply(), outputs)
      except DBusFault as fault:
        broken(fault)
        return
      callback(*values)

    watcher.finished.connect(finished)

  def callMessage(self, mode: Any, name: str, args: tuple) -> QDBusMessage:
    """
    Calls a method of the other program with plain values, as Qt's
    template 'QDBusAbstractInterface::call(mode, method, args...)' does,
    and gives the answer as a QDBusMessage, a reply or an error, as Qt
    does: each value written as the type the method takes, when the
    other program describes it, else as its own type. Where no D-Bus
    runs, the call goes over the carrier or a translator, waiting for its
    answer.

    Raises
    ------

    TypeError
      A value is not of the type the method takes.
    """
    from ..QtDBus import QDBusAbstractInterface as Remote
    remote = self.__remote_interface__
    if self._mode() == 'dbus':
      return remote.callWithArgumentList(
          mode, name, self._argumentList(name, args))
    base = QDBusMessage.createMethodCall(
        Remote.service(remote), Remote.path(remote),
        Remote.interface(remote), name)
    try:
      interface, hints, outputs = self._prepare(name, args)
    except AttributeError as attributeError:
      return base.createErrorReply(UNKNOWN_METHOD, str(attributeError))
    try:
      values = self._send(interface, name, [*args], hints, outputs)
    except DBusFault as fault:
      return base.createErrorReply(fault.getName(), fault.getText())
    return base.createReply(QList[QVariant](
        [DBusTypes.plain(value, DBusTypes.hintOf(signature))
         for value, signature in zip(values, outputs)]))

  def pendingCall(self, name: str, args: tuple) -> Any:
    """
    Calls a method of the other program with plain values without
    waiting, as Qt's template 'QDBusAbstractInterface::asyncCall(method,
    args...)' does, and gives the QDBusPendingCall, for a
    QDBusPendingCallWatcher. Where no D-Bus runs, the call goes over
    the carrier or a translator and is answered before this returns:
    the pending call is complete, and a watcher of it says so at once.

    Raises
    ------

    TypeError
      A value is not of the type the method takes.
    """
    from . import QDBusPendingCall
    remote = self.__remote_interface__
    if self._mode() == 'dbus':
      return remote.asyncCallWithArgumentList(
          name, self._argumentList(name, args))
    return QDBusPendingCall.fromCompletedCall(
        self.callMessage(QDBus.CallMode.Block, name, args))

  def callWithCallback(self, name: str, args: tuple, returned: Callable,
                       failed: Optional[Callable]) -> bool:
    """
    Calls a method of the other program without waiting, as Qt's
    'QDBusAbstractInterface::callWithCallback' does: 'returned' gets the
    values of the answer, as many as it takes, read as the types it
    names, and the QDBusMessage last when it takes one; 'failed', when
    given, gets the QDBusError of an answer that is an error, and the
    QDBusMessage last when it takes one. Each is a function, or a method
    found by 'DBusCallback'. Gives True, the call sent.

    Raises
    ------

    TypeError
      A value is not of the type the method takes.
    """
    from . import QDBusError
    pending = QDBusPendingCallWatcher(self.pendingCall(name, args))
    waiting = DBusRemote.__waiting_calls__
    waiting.add(pending)

    def finished(*_: Any) -> None:
      waiting.discard(pending)
      reply = pending.reply()
      if reply.type() == QDBusMessage.MessageType.ErrorMessage:
        if failed is not None:
          self._deliverError(failed, QDBusError(reply), reply)
        return
      given = reply.arguments()
      self._deliver(returned, name,
                    [given[index] for index in range(len(given))], reply)

    pending.finished.connect(finished)
    return True

  @staticmethod
  def _deliver(function: Callable, name: str, values: List[Any],
               reply: Any) -> None:
    """Hands the values of an answer to a function as a D-Bus signal's
    are handed, through a DBusReceiver never connected: as many as it
    takes, each read as the type it names, and the message last when
    it takes one."""
    from ._d_bus_receiver import DBusReceiver
    DBusReceiver.deliverOnce(function, name, values, reply)

  @staticmethod
  def _deliverError(function: Any, error: Any, reply: Any) -> None:
    """Hands the QDBusError of an answer to a function, and the message
    last when it takes one, as Qt hands them to the error method of
    'callWithCallback'."""
    from ..cute import Signal
    target, textTypes = function if isinstance(function, tuple) else (
        function, None)
    if textTypes is not None:
      takesMessage = bool(textTypes) and textTypes[-1] is QDBusMessage
    else:
      takesMessage = Signal._countTaken(target, 2) >= 2
    if takesMessage:
      target(error, reply)
    else:
      target(error)

  def _argumentList(self, name: str, args: tuple) -> Any:
    """
    Gives the arguments of a call as Qt sends them: a QVariant as it is,
    each other value written as the type the method takes, or, for a
    method the other program does not describe, as its own type.

    Raises
    ------

    TypeError
      A value is not of the type the method takes.
    """
    hints = [None] * len(args)  # type: List[Any]
    if not any(isinstance(arg, QVariant) for arg in args):
      try:
        _, hints, _ = self._prepare(name, args)
      except AttributeError:
        pass
    return QList[QVariant](
        [arg if isinstance(arg, QVariant) else DBusTypes.marshal(
            arg, DBusTypes.guessHint(arg) if hint is None else hint)
         for arg, hint in zip(args, hints)])

  def getProperty(self, name: str) -> Any:
    """
    Reads a property of the other program, as Python has it.

    Raises
    ------

    AttributeError
      The other program offers no property of the name.

    DBusFault
      The other program answered with an error, which is named.
    """
    interface, signature, _ = self._findProperty(name)
    value = self._send(PROPERTIES, 'Get', [interface, name], [str, str],
                       ['v'])[0]
    return DBusTypes.readValue(value, DBusTypes.hintOf(signature))

  def setProperty(self, name: str, value: Any) -> None:
    """
    Sets a property of the other program, the value written in exactly
    its type.

    Raises
    ------

    AttributeError
      The other program offers no property of the name, or offers it
      read only.

    TypeError
      The value is not of the type of the property.

    DBusFault
      The other program answered with an error, which is named.
    """
    interface, signature, writable = self._findProperty(name)
    if not writable:
      infoSpec = """The property '%s' of '%s' is read only."""
      raise AttributeError(infoSpec % (name, interface))
    hint = DBusTypes.hintOf(signature)
    if not DBusTypes.fits(value, hint):
      infoSpec = """%r is not of the type of the property '%s', D-Bus
      '%s'."""
      raise TypeError(' '.join((infoSpec % (value, name, signature))
                               .split()))
    self._send(PROPERTIES, 'Set', [interface, name, DBusTyped(value, hint)],
               [str, str, typing.Any], [])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PRIVATE METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _mode(self) -> str:
    """Says how the other program is reached: 'dbus' when the connection
    is connected; else 'translator' when one speaks for its service, as
    for a service of the system on Windows and macOS; else 'carrier', to
    another program of cutienator."""
    from ..QtDBus import QDBusAbstractInterface as Remote
    remote = self.__remote_interface__
    if Remote.connection(remote).isConnected():
      return 'dbus'
    if DBusTranslators.find(Remote.service(remote)) is not None:
      return 'translator'
    return 'carrier'

  def _readOffer(self) -> Optional[Dict[str, Dict[str, Any]]]:
    """Asks the other program what it offers and reads the interface of
    the QDBusInterface, or every interface when it names none; None when
    it does not answer."""
    from ..QtDBus import QDBusAbstractInterface as Remote
    remote = self.__remote_interface__
    mode = self._mode()
    if mode == 'translator':
      return DBusTranslators.find(Remote.service(remote)).describe(
          Remote.interface(remote))
    if mode == 'carrier':
      try:
        text = DBusCarrier.of(Remote.connection(remote)).introspect(
            Remote.service(remote), Remote.path(remote))
      except DBusFault:
        return None
      return self._parseOffer(text, Remote.interface(remote))
    message = QDBusMessage.createMethodCall(
        Remote.service(remote), Remote.path(remote), INTROSPECTABLE,
        'Introspect')
    reply = Remote.connection(remote).call(message, QDBus.CallMode.Block)
    if reply.type() != QDBusMessage.MessageType.ReplyMessage:
      return None
    arguments = reply.arguments()
    if not len(arguments):
      return None
    return self._parseOffer(
        arguments[0].toString(), Remote.interface(remote))

  @staticmethod
  def _parseOffer(text: str,
                  wanted: str) -> Optional[Dict[str, Dict[str, Any]]]:
    """Reads a description of D-Bus: the methods, properties and signals
    of the interface wanted, or of every interface for none; None for
    one that cannot be read."""
    try:
      root = ElementTree.fromstring(text)
    except ElementTree.ParseError:
      return None
    methods, properties, signals = {}, {}, {}
    for element in root.findall('interface'):
      name = element.get('name', '')
      if wanted and name != wanted:
        continue
      for method in element.findall('method'):
        ins, outs = [], []  # type: List[str], List[str]
        for arg in method.findall('arg'):
          side = outs if arg.get('direction', 'in') == 'out' else ins
          side.append(arg.get('type', ''))
        methods.setdefault(method.get('name', ''), []).append(
            (name, ins, outs))
      for prop in element.findall('property'):
        properties[prop.get('name', '')] = (
            name, prop.get('type', ''), 'write' in prop.get('access', ''))
      for signal in element.findall('signal'):
        signals[signal.get('name', '')] = (
            name, [arg.get('type', '') for arg in signal.findall('arg')])
    return dict(methods=methods, properties=properties, signals=signals)

  def _prepare(self, name: str,
               args: tuple) -> Tuple[str, List[Any], List[str]]:
    """
    Gives the interface, the hints of the arguments and the signatures
    of the answer of the form of a method taking the arguments.

    Raises
    ------

    AttributeError
      The other program offers no method of the name.

    TypeError
      No form takes that many arguments, or one is not of its type.
    """
    from ..QtDBus import QDBusAbstractInterface as Remote
    remote = self.__remote_interface__
    forms = self.getOffer()['methods'].get(name, None)
    if forms is None:
      infoSpec = """'%s' at '%s' offers no method '%s' in '%s'."""
      info = infoSpec % (Remote.service(remote), Remote.path(remote), name,
                         Remote.interface(remote) or 'any interface')
      raise AttributeError(info)
    fitting = [form for form in forms if len(form[1]) == len(args)]
    if not fitting:
      infoSpec = """The method '%s' takes %s arguments, not %d."""
      counts = ' or '.join(str(len(form[1])) for form in forms)
      raise TypeError(infoSpec % (name, counts, len(args)))
    interface, ins, outs = fitting[0]
    hints = [DBusTypes.hintOf(signature) for signature in ins]
    for index, (arg, hint) in enumerate(zip(args, hints)):
      if not DBusTypes.fits(arg, hint):
        infoSpec = """Argument %d of '%s' is %r, which is not of the type
        it takes, D-Bus '%s'."""
        info = infoSpec % (index, name, arg, ins[index])
        raise TypeError(' '.join(info.split()))
    return interface, hints, outs

  def _send(self, interface: str, member: str, values: List[Any],
            hints: List[Any], outputs: List[str]) -> List[Any]:
    """
    Calls a method of the other program, over D-Bus, the carrier or a
    translator, and gives the values of its answer, each as its
    signature names.

    Raises
    ------

    DBusFault
      The answer is an error, which is named.
    """
    from ..QtDBus import QDBusAbstractInterface as Remote
    remote = self.__remote_interface__
    mode = self._mode()
    if mode == 'translator':
      found = DBusTranslators.find(Remote.service(remote)).call(
          interface, member, values)
      return self._readValues(found, outputs)
    if mode == 'carrier':
      found = DBusCarrier.of(Remote.connection(remote)).call(
          Remote.service(remote), Remote.path(remote), interface, member,
          values,
          hints)
      return self._readValues(found, outputs)
    message = self._dbusMessage(interface, member, values, hints)
    reply = Remote.connection(remote).call(message, QDBus.CallMode.Block)
    return self._readAnswer(member, reply, outputs)

  def _dbusMessage(self, interface: str, member: str, values: List[Any],
                   hints: List[Any]) -> Any:
    """Gives the message of D-Bus calling a method, each value written
    as its hint names."""
    from ..QtDBus import QDBusAbstractInterface as Remote
    remote = self.__remote_interface__
    message = QDBusMessage.createMethodCall(
        Remote.service(remote), Remote.path(remote), interface, member)
    message.setArguments(QList[QVariant](
        [DBusTypes.marshal(value, hint)
         for value, hint in zip(values, hints)]))
    return message

  @staticmethod
  def _readValues(values: List[Any], outputs: List[str]) -> List[Any]:
    """Gives the values of an answer, each as its signature names."""
    return [DBusTypes.readValue(
        value, DBusTypes.hintOf(outputs[index] if index < len(outputs)
                                else 'v'))
            for index, value in enumerate(values)]

  def _findProperty(self, name: str) -> Tuple[str, str, bool]:
    """
    Gives the interface, the signature and whether it is written to, of
    a property of the other program.

    Raises
    ------

    AttributeError
      The other program offers no property of the name.
    """
    from ..QtDBus import QDBusAbstractInterface as Remote
    found = self.getOffer()['properties'].get(name, None)
    if found is None:
      remote = self.__remote_interface__
      infoSpec = """'%s' at '%s' offers no property '%s'."""
      raise AttributeError(infoSpec % (
          Remote.service(remote), Remote.path(remote),
                                       name))
    return found

  @staticmethod
  def _readAnswer(name: str, reply: Any, outputs: List[str]) -> List[Any]:
    """
    Gives the values of an answer, each read as its signature says.

    Raises
    ------

    DBusFault
      The answer is an error, which is named.
    """
    if reply.type() == QDBusMessage.MessageType.ErrorMessage:
      infoSpec = """The D-Bus call '%s' failed: %s"""
      raise DBusFault(reply.errorName(),
                      infoSpec % (name, reply.errorMessage()))
    values = []  # type: List[Any]
    arguments = reply.arguments()
    for index in range(len(arguments)):
      signature = outputs[index] if index < len(outputs) else 'v'
      values.append(DBusTypes.readValue(arguments[index],
                                        DBusTypes.hintOf(signature)))
    return values

  @staticmethod
  def _packAnswers(values: List[Any]) -> Any:
    """Gives the values of an answer as a method gives them back: None
    for none, the value for one, a tuple for more."""
    if not values:
      return None
    return values[0] if len(values) == 1 else (*values,)

