"""DBusNames knows the names of services there are where no D-Bus runs."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import weakref
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Optional, Set

#  How often the names are asked again while watched, in milliseconds.
NAMES_POLL = 1000
#  The modes of a QDBusServiceWatcher, as its numbers: registration,
#  unregistration.
WATCH_REGISTRATION = 0x1
WATCH_UNREGISTRATION = 0x2


class DBusNames:
  """
  The names of the services there are where no D-Bus runs, as on Windows
  and macOS, as the bus itself knows them on D-Bus: those the translators
  speak for, as 'org.freedesktop.ScreenSaver' and each media player, and
  those the programs of cutienator of this user run on the carrier; see
  'DBusCarrier.servicesRunning'.

  What asks it:

  - 'BusTranslator', for 'ListNames' and 'NameOwnerChanged' of
    'org.freedesktop.DBus'.
  - 'CarrierBusInterface', what 'QDBusConnection.interface()' gives on a
    connection that is not connected.
  - A QDBusServiceWatcher on such a connection, whose signals it emits.

  While anything watches, the names are asked again every second, and
  at once as a program of cutienator here registers or unregisters a
  service ('check'); each change is told as D-Bus tells it: the name,
  the owner before and the owner now, empty where there is none. The
  owner of a name here is the name itself, as no bus gives unique names.

  This file is written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  The one of the program.
  __shared_names__ = None

  #  Private Variables
  #  The names last found; the functions told of each change; the
  #  watchers of services, held weakly; the timer asking again.
  __known_names__ = None
  __name_listeners__ = None
  __service_watchers__ = None
  __poll_timer__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self) -> None:
    """Nothing watched yet; see 'shared'."""
    self.__name_listeners__ = []
    self.__service_watchers__ = []

  @classmethod
  def shared(cls) -> DBusNames:
    """Gives the names of the program, made at the first ask."""
    if cls.__shared_names__ is None:
      cls.__shared_names__ = cls()
    return cls.__shared_names__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def matches(pattern: str, name: str) -> bool:
    """Says whether a name is one a watched service names: the same, or
    below 'org.example.*', as QDBusServiceWatcher takes a pattern."""
    if pattern.endswith('.*'):
      return name.startswith(pattern[:-1]) or name == pattern[:-2]
    return name == pattern

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def names(self) -> List[str]:
    """Gives the names there are now, each once, sorted."""
    from ._d_bus_carrier import DBusCarrier
    from ._d_bus_translators import DBusTranslators
    found = set(DBusTranslators.namesHere())
    found.update(DBusCarrier.servicesRunning())
    return sorted(found)

  def hasName(self, name: str) -> bool:
    """Says whether a name is there now."""
    return name in self.names()

  def listen(self, listener: Callable) -> None:
    """Calls the function with the name, the owner before and the owner
    now, each time a name comes or goes, while it listens."""
    if listener not in self.__name_listeners__:
      self.__name_listeners__.append(listener)
    self._startPolling()

  def unlisten(self, listener: Callable) -> bool:
    """Stops calling the function; False when it was not called."""
    if listener not in self.__name_listeners__:
      return False
    self.__name_listeners__.remove(listener)
    self._stopPollingIfIdle()
    return True

  def watchService(self, watcher: Any) -> None:
    """Emits the signals of a QDBusServiceWatcher on a connection that is
    not connected as the services it watches come and go, as long as it
    is there."""
    held = [entry for entry in self.__service_watchers__
            if entry() is not None and entry() is not watcher]
    held.append(weakref.ref(watcher))
    self.__service_watchers__ = held
    self._startPolling()

  def unwatchService(self, watcher: Any) -> None:
    """Stops emitting the signals of a QDBusServiceWatcher."""
    self.__service_watchers__ = [
        entry for entry in self.__service_watchers__
        if entry() is not None and entry() is not watcher]
    self._stopPollingIfIdle()

  def check(self) -> None:
    """Asks the names again, when anything watches, and tells each
    change."""
    if self.__known_names__ is None:
      return
    now = set(self.names())
    before = self.__known_names__
    self.__known_names__ = now
    for name in sorted(now - before):
      self._tell(name, '', name)
    for name in sorted(before - now):
      self._tell(name, name, '')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PRIVATE METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _startPolling(self) -> None:
    """Notes the names now and asks again every second, once."""
    from ..QtCore import QTimer
    if self.__poll_timer__ is not None:
      return
    self.__known_names__ = set(self.names())
    timer = QTimer()
    timer.setInterval(NAMES_POLL)
    timer.timeout.connect(self.check)
    timer.start()
    self.__poll_timer__ = timer

  def _stopPollingIfIdle(self) -> None:
    """Stops asking when nothing watches."""
    if self.__name_listeners__ or any(
        entry() is not None for entry in self.__service_watchers__):
      return
    if self.__poll_timer__ is not None:
      self.__poll_timer__.stop()
    self.__poll_timer__ = None
    self.__known_names__ = None

  def _tell(self, name: str, before: str, now: str) -> None:
    """Tells a change of a name to each function listening and each
    watcher of the service."""
    from ..QtDBus import QDBusServiceWatcher
    for listener in [*self.__name_listeners__]:
      listener(name, before, now)
    for entry in [*self.__service_watchers__]:
      watcher = entry()
      if watcher is None:
        continue
      if not any(self.matches(pattern, name)
                 for pattern in QDBusServiceWatcher.watchedServices(
                     watcher)):
        continue
      mode = int(getattr(QDBusServiceWatcher.watchMode(watcher), 'value', 0))
      if now and mode & WATCH_REGISTRATION:
        watcher.serviceRegistered.emit(name)
      if before and mode & WATCH_UNREGISTRATION:
        watcher.serviceUnregistered.emit(name)
      watcher.serviceOwnerChanged.emit(name, before, now)
