"""DBusCarrier carries D-Bus between programs where no D-Bus runs."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import getpass
import itertools
import re
import time
from typing import TYPE_CHECKING

from ._d_bus_fault import DBusFault
from ._d_bus_wire import DBusWire

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional, Tuple

  from . import QDBusConnection
  from ._d_bus_call import DBusCall
  from ._d_bus_exporter import DBusExporter

#  The errors of D-Bus the carrier answers or raises with.
SERVICE_UNKNOWN = 'org.freedesktop.DBus.Error.ServiceUnknown'
UNKNOWN_OBJECT = 'org.freedesktop.DBus.Error.UnknownObject'
NO_REPLY = 'org.freedesktop.DBus.Error.NoReply'
FAILED = 'org.freedesktop.DBus.Error.Failed'
#  How long a call waits for its answer, in milliseconds, as D-Bus waits.
REPLY_TIMEOUT = 25000
#  How long a program is given to answer that it is there, in
#  milliseconds.
CONNECT_TIMEOUT = 3000
#  The longest path of a local socket, in bytes, under the 104 of macOS
#  and the 108 of Linux; and the end of the name of the file holding the
#  name of a service whose server is named by its hash.
SOCKET_PATH_LIMIT = 100
NAME_SUFFIX = '.service'


class DBusCarrier:
  """
  Carries what D-Bus carries between programs of cutienator where no
  D-Bus runs, as on Windows and macOS, with the code of the programs
  unchanged: 'registerService', 'registerObject', 'QDBusInterface' and
  'connect' of a QDBusConnection that is not connected come here. Each
  service a program registers is a local server, a named pipe on
  Windows and a local socket elsewhere, by the name of the service and
  of the user; a program calling it connects to that server. What goes
  between them are the messages of 'DBusWire': calls and their answers,
  descriptions of objects, and signals to the programs listening.

  This file is written by hand.

  What to expect
  --------------

  - A program reaches another by its service name: a call, or a
    'connect', naming no service raises DBusFault, as the carrier has no
    bus to ask who sent a signal.
  - A service no program runs raises DBusFault 'ServiceUnknown'; a call
    not answered within 25 seconds, 'NoReply', as on D-Bus.
  - Registering a service another program runs gives False, as D-Bus
    does for a name taken.
  - Only programs of cutienator speak the carrier; to the system's own
    services, 'DBusTranslators' speaks for D-Bus.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  The carrier of each connection, by its name.
  __bus_carriers__ = dict()  # type: Dict[str, DBusCarrier]

  #  Private Variables
  #  The servers of the services this program runs, by name; the sockets
  #  of the programs connected to them; the exporters, by path; the
  #  programs listening, as their socket and what they listen for.
  __service_servers__ = None
  __served_sockets__ = None
  __path_exporters__ = None
  __listeners__ = None
  #  The sockets to other programs' services, by name; what was read
  #  of each socket and is not a whole message yet, by socket; the calls
  #  waiting to be answered, the answers come, and what each call made
  #  'later' calls; the functions listening for signals; the next key.
  __service_sockets__ = None
  __read_buffers__ = None
  __awaited_calls__ = None
  __come_answers__ = None
  __later_calls__ = None
  __signal_handlers__ = None
  __next_keys__ = None
  #  The connection this carrier carries for; the number naming each
  #  program connected to a service of this one, by its socket.
  __carrier_bus__ = None
  __socket_numbers__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self) -> None:
    """An empty carrier; see 'of'."""
    self.__service_servers__ = {}
    self.__served_sockets__ = []
    self.__path_exporters__ = {}
    self.__listeners__ = []
    self.__service_sockets__ = {}
    self.__read_buffers__ = {}
    self.__awaited_calls__ = set()
    self.__come_answers__ = {}
    self.__later_calls__ = {}
    self.__signal_handlers__ = []
    self.__next_keys__ = itertools.count(1)
    self.__socket_numbers__ = {}

  @classmethod
  def of(cls, bus: QDBusConnection) -> DBusCarrier:
    """Gives the carrier of a connection, made at the first ask."""
    name = bus.name()
    found = cls.__bus_carriers__.get(name, None)
    if found is None:
      found = cls.__bus_carriers__[name] = cls()
      found.__carrier_bus__ = bus
    return found

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _userName() -> str:
    """Gives the name of the user, as a name of a file takes it."""
    return re.sub(r'[^A-Za-z0-9_.-]', '_', getpass.getuser())

  @classmethod
  def serverFolder(cls) -> str:
    """
    Gives the folder of the local servers of this user, made at the
    first ask, readable by this user alone: '/tmp/cutienator-dbus-USER'
    on Linux and macOS, as the path of a local socket there is at most
    about a hundred bytes long, and the folder of temporary files of
    macOS is long; none on Windows, whose servers are named pipes.

    Raises
    ------

    OSError
      The folder cannot be made, or another user owns it.
    """
    import os
    import sys
    if sys.platform == 'win32':
      return ''
    folder = '/tmp/cutienator-dbus-%s' % cls._userName()
    os.makedirs(folder, mode=0o700, exist_ok=True)
    if os.stat(folder).st_uid != os.getuid():
      raise OSError('The folder %r of the carrier is not this user\'s.'
                    % (folder,))
    return folder

  @classmethod
  def serverNameOf(cls, service: str) -> str:
    """
    Gives the name of the local server of a service, as the carrier
    names it, of the user and the service, so users do not meet: on
    Windows the named pipe 'cutienator-dbus-USER-SERVICE'; elsewhere the
    path of a file in 'serverFolder', named as the service, or, for a
    name too long for the path of a local socket, as its hash, with the
    name of the service in a file beside it ('HASH.service'); see
    'servicesRunning'.
    """
    import hashlib
    import os
    import sys
    if sys.platform == 'win32':
      return 'cutienator-dbus-%s-%s' % (cls._userName(), service)
    folder = cls.serverFolder()
    path = os.path.join(folder, service)
    if len(path.encode('utf-8')) <= SOCKET_PATH_LIMIT:
      return path
    hashed = hashlib.sha1(service.encode('utf-8')).hexdigest()
    return os.path.join(folder, hashed)

  @classmethod
  def servicesRunning(cls) -> List[str]:
    """
    Gives the services the programs of cutienator of this user run on
    the carrier, this one's too, each once, sorted: found as their local
    servers, named pipes on Windows, files of 'serverFolder' elsewhere,
    each that answers.
    """
    import os
    import sys
    from ..QtNetwork import QLocalSocket
    own = set()
    for carrier in cls.__bus_carriers__.values():
      own.update(carrier.__service_servers__)
    found = set(own)
    if sys.platform == 'win32':
      prefix = cls.serverNameOf('')
      try:
        entries = os.listdir('\\\\.\\pipe\\')
      except OSError:
        entries = []
      found.update(entry[len(prefix):] for entry in entries
                   if entry.startswith(prefix))
      return sorted(found)
    folder = cls.serverFolder()
    for entry in os.listdir(folder):
      if entry.endswith(NAME_SUFFIX):
        continue
      service = entry
      named = os.path.join(folder, entry + NAME_SUFFIX)
      if os.path.isfile(named):
        with open(named, encoding='utf-8') as file:
          service = file.read().strip()
      if service in found:
        continue
      socket = QLocalSocket()
      socket.connectToServer(os.path.join(folder, entry))
      if not socket.waitForConnected(100):
        continue
      socket.disconnectFromServer()
      found.add(service)
    return sorted(found)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE SERVICE SIDE   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def registerService(self, service: str) -> bool:
    """Runs a service of the name: a local server other programs reach
    it by. False when another program runs it already."""
    from ..QtNetwork import QLocalServer, QLocalSocket
    if service in self.__service_servers__:
      return True
    name = self.serverNameOf(service)
    probe = QLocalSocket()
    probe.connectToServer(name)
    if probe.waitForConnected(200):
      probe.disconnectFromServer()
      return False
    #  A server left by a program that ended without closing it.
    QLocalServer.removeServer(name)
    server = QLocalServer()
    if not server.listen(name):
      return False
    server.newConnection.connect(lambda: self._takeConnections(server))
    self.__service_servers__[service] = server
    self._noteLongName(name, service)
    self._namesChanged()
    return True

  @staticmethod
  def _noteLongName(name: str, service: str) -> None:
    """Writes the name of a service whose server is named by a hash
    beside it, so 'servicesRunning' finds the name."""
    import os
    if os.path.basename(name) == service or os.sep not in name:
      return
    with open(name + NAME_SUFFIX, 'w', encoding='utf-8') as file:
      file.write(service)

  def unregisterService(self, service: str) -> bool:
    """Stops running a service; False when this program does not run
    it."""
    import os
    server = self.__service_servers__.pop(service, None)
    if server is None:
      return False
    server.close()
    named = self.serverNameOf(service) + NAME_SUFFIX
    if os.sep in named and os.path.isfile(named):
      os.remove(named)
    self._namesChanged()
    return True

  @staticmethod
  def _namesChanged() -> None:
    """Tells those watching the names on the carrier at once."""
    from ._d_bus_names import DBusNames
    DBusNames.shared().check()

  def addExporter(self, path: str, exporter: DBusExporter) -> None:
    """Serves the objects an exporter holds at a path."""
    self.__path_exporters__[path] = exporter

  def removeExporter(self, path: str) -> None:
    """Stops serving the objects at a path."""
    self.__path_exporters__.pop(path, None)

  def findExporter(self, path: str) -> Optional[DBusExporter]:
    """Gives the exporter serving a path: the one at the path, or one at
    a path above it that serves the paths below, for its children."""
    found = self.__path_exporters__.get(path, None)
    if found is not None:
      return found
    for own, exporter in self.__path_exporters__.items():
      prefix = own if own.endswith('/') else own + '/'
      if path.startswith(prefix) and exporter.hasSubPaths():
        return exporter
    return None

  def emitSignal(self, path: str, interface: str, member: str,
                 values: List[Any], hints: List[Any]) -> None:
    """Sends a signal to each program listening for it."""
    message = {'kind': 'signal', 'path': path, 'interface': interface,
               'member': member}
    message.update(DBusWire.writeValues(values, hints))
    framed = DBusWire.frame(message)
    for socket, (wantPath, wantInterface, wantMember) in [
        *self.__listeners__]:
      if wantPath and wantPath != path:
        continue
      if wantInterface and wantInterface != interface:
        continue
      if wantMember and wantMember != member:
        continue
      socket.write(framed)
      socket.flush()

  def _takeConnections(self, server: Any) -> None:
    """Takes the programs that just connected to a service."""
    while server.hasPendingConnections():
      socket = server.nextPendingConnection()
      self.__served_sockets__.append(socket)
      socket.readyRead.connect(lambda socket=socket: self._readFrom(socket))
      socket.disconnected.connect(
          lambda socket=socket: self._dropSocket(socket))

  def _dropSocket(self, socket: Any) -> None:
    """Lets go of a program that went, and of what it listened for."""
    self.__listeners__ = [entry for entry in self.__listeners__
                          if entry[0] is not socket]
    if socket in self.__served_sockets__:
      self.__served_sockets__.remove(socket)
    self.__read_buffers__.pop(id(socket), None)
    self.__socket_numbers__.pop(id(socket), None)

  def _answer(self, socket: Any, message: Dict[str, Any]) -> None:
    """Sends a message back to the program that asked."""
    socket.write(DBusWire.frame(message))
    socket.flush()

  def _serve(self, socket: Any, message: Dict[str, Any]) -> None:
    """Answers a message from another program: a call, a question for a
    description, or listening for signals."""
    kind, key = message.get('kind'), message.get('id')
    if kind == 'subscribe':
      self.__listeners__.append((socket, (
          message.get('path', ''), message.get('interface', ''),
          message.get('member', ''))))
      return
    path = message.get('path', '')
    exporter = self.findExporter(path)
    if exporter is None:
      self._answer(socket, {'kind': 'error', 'id': key,
                            'name': UNKNOWN_OBJECT,
                            'text': 'No object at %r.' % (path,)})
      return
    if kind == 'introspect':
      text = '<node>\n%s</node>\n' % exporter.introspect(path)
      answer = {'kind': 'reply', 'id': key}
      answer.update(DBusWire.writeValues([text], [str]))
      self._answer(socket, answer)
      return
    given = DBusWire.readValues(message)
    call = self._callOf(socket, key, message, given)
    try:
      values, hints = exporter.serveCall(
          path, message.get('interface', ''), message.get('member', ''),
          given, call)
      if call.isDelayedReply():
        return
      answer = {'kind': 'reply', 'id': key}
      answer.update(DBusWire.writeValues(values, hints))
    except DBusFault as fault:
      if not call.isDelayedReply():
        self._answer(socket, {'kind': 'error', 'id': key,
                              'name': fault.getName(),
                              'text': fault.getText()})
      fault.keepProgramError()
      return
    except TypeError as typeError:
      answer = {'kind': 'error', 'id': key, 'name': FAILED,
                'text': str(typeError)}
    self._answer(socket, answer)

  def _callOf(self, socket: Any, key: Any, message: Dict[str, Any],
              given: List[Any]) -> DBusCall:
    """
    Gives the call a message of another program makes, as 'QDBusContext'
    tells it to the slot: its message is a QDBusMessage made of it, whose
    'service()' names the calling program as ':carrier.N', N the same
    for each call of that program; a reply made of it and sent through
    the connection goes back to that program.
    """
    from ..QtCore import QList, QVariant
    from . import QDBusMessage
    from ._d_bus_call import DBusCall
    from ._d_bus_types import DBusTypes
    number = self.__socket_numbers__.get(id(socket), None)
    if number is None:
      number = self.__socket_numbers__[id(socket)] = next(
          self.__next_keys__)
    made = QDBusMessage.createMethodCall(
        ':carrier.%d' % number, message.get('path', ''),
        message.get('interface', ''), message.get('member', ''))
    made.setArguments(QList[QVariant](
        [DBusTypes.plain(value, DBusTypes.guessHint(value))
         for value in given]))

    def answer(kind: str, *rest: Any) -> None:
      if kind == 'reply':
        values, hints = rest
        sent = {'kind': 'reply', 'id': key}
        sent.update(DBusWire.writeValues(values, hints))
      else:
        sent = {'kind': 'error', 'id': key, 'name': rest[0],
                'text': rest[1]}
      if socket in self.__served_sockets__:
        self._answer(socket, sent)

    return DBusCall(self.__carrier_bus__, made, answer)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE CALLING SIDE   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _socketTo(self, service: str) -> Any:
    """
    Gives the socket to the service of another program, connected at
    the first ask.

    Raises
    ------

    DBusFault
      No service is named, or no program runs it.
    """
    from ..QtNetwork import QLocalSocket
    if not service:
      infoSpec = """The carrier reaches a program by its service name,
      and none was given: where no D-Bus runs, name the service."""
      raise DBusFault(SERVICE_UNKNOWN, ' '.join(infoSpec.split()))
    socket = self.__service_sockets__.get(service, None)
    if socket is not None and socket.state() == (
        QLocalSocket.LocalSocketState.ConnectedState):
      return socket
    socket = QLocalSocket()
    socket.connectToServer(self.serverNameOf(service))
    if not socket.waitForConnected(CONNECT_TIMEOUT):
      raise DBusFault(SERVICE_UNKNOWN,
                      'No program runs the service %r.' % (service,))
    socket.readyRead.connect(lambda: self._readFrom(socket))
    self.__service_sockets__[service] = socket
    return socket

  def _send(self, service: str, message: Dict[str, Any]) -> int:
    """Sends a message to the service of another program, with a new
    key, and gives the key."""
    socket = self._socketTo(service)
    key = next(self.__next_keys__)
    message['id'] = key
    socket.write(DBusWire.frame(message))
    socket.flush()
    return key

  def _request(self, service: str,
               message: Dict[str, Any]) -> Dict[str, Any]:
    """
    Sends a message to the service of another program and waits for its
    answer.

    Raises
    ------

    DBusFault
      The answer is an error, or none came in time.
    """
    socket = self._socketTo(service)
    key = next(self.__next_keys__)
    message['id'] = key
    self.__awaited_calls__.add(key)
    socket.write(DBusWire.frame(message))
    socket.flush()
    began = time.monotonic()
    try:
      while key not in self.__come_answers__:
        left = REPLY_TIMEOUT - (time.monotonic() - began) * 1000
        if left <= 0:
          raise DBusFault(NO_REPLY, 'The service %r did not answer in '
                          'time.' % (service,))
        socket.waitForReadyRead(int(min(left, 500)))
        self._readFrom(socket)
    finally:
      self.__awaited_calls__.discard(key)
    answer = self.__come_answers__.pop(key)
    if answer.get('kind') == 'error':
      raise DBusFault(answer.get('name', FAILED), answer.get('text', ''))
    return answer

  def introspect(self, service: str, path: str) -> str:
    """Gives the description of what the object at a path of another
    program offers, as D-Bus writes it."""
    answer = self._request(service, {'kind': 'introspect', 'path': path})
    return DBusWire.readValues(answer)[0]

  def call(self, service: str, path: str, interface: str, member: str,
           values: List[Any], hints: List[Any]) -> List[Any]:
    """
    Calls a method of another program and gives the values of its
    answer, each as its signature names.

    Raises
    ------

    DBusFault
      The answer is an error, or none came in time.
    """
    message = self._callMessage(path, interface, member, values, hints)
    return DBusWire.readValues(self._request(service, message))

  def callLater(self, service: str, path: str, interface: str,
                member: str, values: List[Any], hints: List[Any],
                callback: Callable, failed: Callable) -> None:
    """Calls a method of another program without waiting: 'callback'
    gets the values of its answer when it comes, 'failed' the DBusFault
    of an error."""
    message = self._callMessage(path, interface, member, values, hints)
    key = self._send(service, message)
    self.__later_calls__[key] = (callback, failed)

  @staticmethod
  def _callMessage(path: str, interface: str, member: str,
                   values: List[Any], hints: List[Any]) -> Dict[str, Any]:
    """Gives the message calling a method."""
    message = {'kind': 'call', 'path': path, 'interface': interface,
               'member': member}
    message.update(DBusWire.writeValues(values, hints))
    return message

  def subscribe(self, service: str, path: str, interface: str,
                member: str, handler: Callable) -> None:
    """
    Listens for a signal of the service of another program: 'handler'
    gets its values each time it comes.

    Raises
    ------

    DBusFault
      No service is named, or no program runs it.
    """
    socket = self._socketTo(service)
    self.__signal_handlers__.append(
        (socket, path, interface, member, handler))
    self._send(service, {'kind': 'subscribe', 'path': path,
                         'interface': interface, 'member': member})

  def unsubscribe(self, handler: Callable) -> bool:
    """Stops a handler listening; False when it did not."""
    before = len(self.__signal_handlers__)
    self.__signal_handlers__ = [
        entry for entry in self.__signal_handlers__
        if entry[4] is not handler]
    return len(self.__signal_handlers__) != before

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  READING  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _readFrom(self, socket: Any) -> None:
    """Reads what a socket has, and takes each whole message: a call or
    question to a service this program runs, or an answer or signal for
    this program as caller."""
    data = bytes(socket.readAll())
    if not data:
      return
    buffer = self.__read_buffers__.get(id(socket), b'') + data
    messages, rest = DBusWire.readFrames(buffer)
    self.__read_buffers__[id(socket)] = rest
    for message in messages:
      kind = message.get('kind')
      if kind in ('call', 'introspect', 'subscribe'):
        self._serve(socket, message)
      elif kind in ('reply', 'error'):
        self._takeAnswer(message)
      elif kind == 'signal':
        self._takeSignal(socket, message)

  def _takeAnswer(self, message: Dict[str, Any]) -> None:
    """Keeps an answer a call waits for, or calls what a call made
    'later' calls."""
    key = message.get('id')
    if key in self.__awaited_calls__:
      self.__come_answers__[key] = message
      return
    callback, failed = self.__later_calls__.pop(key, (None, None))
    if callback is None:
      return
    if message.get('kind') == 'error':
      failed(DBusFault(message.get('name', FAILED),
                       message.get('text', '')))
      return
    callback(DBusWire.readValues(message))

  def _takeSignal(self, socket: Any, message: Dict[str, Any]) -> None:
    """Hands a signal to each handler listening for it there."""
    values = None  # type: Optional[List[Any]]
    for entry in [*self.__signal_handlers__]:
      source, path, interface, member, handler = entry
      if source is not socket:
        continue
      if path and path != message.get('path'):
        continue
      if interface and interface != message.get('interface'):
        continue
      if member and member != message.get('member'):
        continue
      if values is None:
        values = DBusWire.readValues(message)
      handler([*values])
