"""CarrierBusInterface is what interface() gives where no D-Bus runs."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from ..cute import Signal
from ..QtCore import QObject
from ._d_bus_names import DBusNames

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict

  from . import QDBusConnection, QDBusReply

#  The errors of D-Bus it answers with.
NO_OWNER = 'org.freedesktop.DBus.Error.NameHasNoOwner'
NOT_SUPPORTED = 'org.freedesktop.DBus.Error.NotSupported'


class CarrierBusInterface(QObject):
  """
  What 'QDBusConnection.interface()' gives on a connection that is not
  connected, as where no D-Bus runs, on Windows and macOS: Qt gives
  None there, as it makes its QDBusConnectionInterface only with the
  bus. It has the functions and signals of QDBusConnectionInterface,
  each answering with a 'QDBusReply' as Qt's do, for the names there
  are here; see 'DBusNames':

    bus = QDBusConnection.sessionBus()
    names = bus.interface().registeredServiceNames().value()
    bus.interface().serviceRegistered.connect(print)

  - 'registeredServiceNames', 'isServiceRegistered', 'serviceOwner'
    (the owner of a name is the name itself), 'activatableServiceNames'
    (none: nothing is started for a name).
  - 'registerService' and 'unregisterService' run a service on the
    carrier, as 'QDBusConnection.registerService' does.
  - 'servicePid', 'serviceUid', 'serviceCredentials' and 'startService'
    answer with the error NotSupported: the carrier knows no process
    behind a name.
  - 'serviceRegistered', 'serviceUnregistered' and
    'serviceOwnerChanged' are emitted as names come and go, from the
    first ask of 'interface()' on, the names asked again every second.

  It is a QObject of its own, not a QDBusConnectionInterface, which Qt
  makes for a connected bus alone. This file is written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  serviceRegistered = Signal(str)
  serviceUnregistered = Signal(str)
  serviceOwnerChanged = Signal(str, str, str)

  #  The one of each connection, by its name.
  __bus_interfaces__ = dict()  # type: Dict[str, CarrierBusInterface]

  #  Private Variables
  #  The connection; whether the names are listened to.
  __interface_bus__ = None
  __listening_names__ = False

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, bus: QDBusConnection) -> None:
    """The interface of a connection; see 'of'."""
    QObject.__init__(self)
    self.__interface_bus__ = bus

  @classmethod
  def of(cls, bus: QDBusConnection) -> CarrierBusInterface:
    """Gives the interface of a connection, made at the first ask, the
    same each time, as Qt's is."""
    found = cls.__bus_interfaces__.get(bus.name(), None)
    if found is None:
      found = cls.__bus_interfaces__[bus.name()] = cls(bus)
    found._listenNames()
    return found

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def registeredServiceNames(self) -> QDBusReply:
    """Gives the names there are, in a QDBusReply."""
    return self._reply(DBusNames.shared().names())

  def activatableServiceNames(self) -> QDBusReply:
    """Gives no names: nothing is started for a name here."""
    return self._reply([])

  def isServiceRegistered(self, serviceName: str) -> QDBusReply:
    """Says whether a name is there, in a QDBusReply."""
    return self._reply(DBusNames.shared().hasName(serviceName))

  def serviceOwner(self, name: str) -> QDBusReply:
    """Gives the owner of a name, the name itself, in a QDBusReply; the
    error NameHasNoOwner when it is not there."""
    if not DBusNames.shared().hasName(name):
      return self._error(NO_OWNER, 'No program has the name %r here.' % (
          name,))
    return self._reply(name)

  def registerService(self, serviceName: str, *_: Any) -> QDBusReply:
    """Runs a service of the name on the carrier, as
    'QDBusConnection.registerService': a member of
    'QDBusConnectionInterface.RegisterServiceReply', in a QDBusReply."""
    from . import QDBusConnectionInterface
    done = self.__interface_bus__.registerService(serviceName)
    answer = QDBusConnectionInterface.RegisterServiceReply
    return self._reply(answer.ServiceRegistered if done
                       else answer.ServiceNotRegistered)

  def unregisterService(self, serviceName: str) -> QDBusReply:
    """Stops running a service of the name on the carrier; whether it
    ran, in a QDBusReply."""
    return self._reply(
        self.__interface_bus__.unregisterService(serviceName))

  def servicePid(self, serviceName: str) -> QDBusReply:
    """Answers with NotSupported: the carrier knows no process."""
    return self._unsupported('servicePid')

  def serviceUid(self, serviceName: str) -> QDBusReply:
    """Answers with NotSupported: the carrier knows no user id."""
    return self._unsupported('serviceUid')

  def serviceCredentials(self, serviceName: str) -> QDBusReply:
    """Answers with NotSupported: the carrier knows no credentials."""
    return self._unsupported('serviceCredentials')

  def startService(self, name: str) -> QDBusReply:
    """Answers with NotSupported: nothing is started for a name."""
    return self._unsupported('startService')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PRIVATE METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _reply(value: Any) -> QDBusReply:
    """Gives a QDBusReply of a value, its error not valid, as Qt's of a
    call that succeeded."""
    from . import QDBusError, QDBusReply
    return QDBusReply(value, QDBusError())

  @staticmethod
  def _error(name: str, text: str) -> QDBusReply:
    """Gives a QDBusReply of an error of D-Bus."""
    from . import QDBusError, QDBusMessage, QDBusReply
    failed = QDBusMessage.createError(name, text)
    return QDBusReply(None, QDBusError(failed))

  def _unsupported(self, member: str) -> QDBusReply:
    """Gives the QDBusReply of what the carrier cannot answer."""
    return self._error(NOT_SUPPORTED, "'%s' is not known where no D-Bus "
                       "runs." % (member,))

  def _listenNames(self) -> None:
    """Emits the signals of the names as they come and go, once."""
    if self.__listening_names__:
      return
    self.__listening_names__ = True
    DBusNames.shared().listen(self._onName)

  def _onName(self, name: str, before: str, now: str) -> None:
    """Emits the signals of a name that came or went."""
    if now:
      self.serviceRegistered.emit(name)
    if before:
      self.serviceUnregistered.emit(name)
    self.serviceOwnerChanged.emit(name, before, now)
