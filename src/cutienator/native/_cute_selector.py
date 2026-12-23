"""CuteSelector has Qt's loop watch the sockets of an asyncio loop."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import selectors
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional, Tuple


class CuteSelector(selectors.DefaultSelector):
  """
  The selector of a 'CuteLoop': what a loop of asyncio asks which of its
  sockets and pipes are ready. It is Python's own for the system, as that of
  asyncio's own loop, and says so by itself. But that one also waits in the
  system for them, and Qt would stand still meanwhile. This one never waits:
  it has Qt watch each socket, by a QSocketNotifier, and calls 'onReady' as
  Qt finds one ready. You never make one.

  Qt watches between 'startWatching' and 'stopWatching' alone, and in the
  thread that called the first: a loop may be made in one thread and run in
  another, as with asyncio's own, and a socket of a loop that does not run
  must not keep Qt busy.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Private Variables
  #  What is called as one is ready, while Qt watches.
  __on_ready__ = None  # type: Optional[Callable]
  #  The QSocketNotifiers made since 'startWatching', by the number of the
  #  socket and the event of 'selectors'. One no longer asked for is only
  #  turned off: asyncio asks for the same socket again and again.
  __notifiers__ = None  # type: Optional[Dict[Tuple[int, int], Any]]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def startWatching(self, onReady: Callable) -> None:
    """Has Qt watch in this thread, from here on, all that is registered."""
    self.__on_ready__, self.__notifiers__ = onReady, dict()
    for key in list(self.get_map().values()):
      self._watch(key.fd, key.events)

  def stopWatching(self) -> None:
    """Has Qt watch nothing any more."""
    for notifier in (self.__notifiers__ or dict()).values():
      notifier.setEnabled(False)
    self.__on_ready__ = self.__notifiers__ = None

  def _watch(self, fd: int, events: int) -> None:
    """Has Qt watch a socket for the events given, and for no other."""
    if self.__notifiers__ is None:
      return
    for event in (selectors.EVENT_READ, selectors.EVENT_WRITE):
      held = self.__notifiers__.get((fd, event), None)
      if held is None and events & event:
        self.__notifiers__[fd, event] = self._createNotifier(fd, event)
      elif held is not None and held.isEnabled() is not bool(events & event):
        held.setEnabled(bool(events & event))

  def _createNotifier(self, fd: int, event: int) -> Any:
    """Makes the QSocketNotifier of a socket for one event."""
    from ..QtCore import QSocketNotifier
    kind = QSocketNotifier.Type.Read
    if event == selectors.EVENT_WRITE:
      kind = QSocketNotifier.Type.Write
    notifier = QSocketNotifier(fd, kind)
    notifier.activated.connect(self._tell)
    return notifier

  def _tell(self) -> None:
    """Qt found a socket ready. It tells of each one it found in turn, and
    the first time all of them are read: then there is nothing more."""
    if self.__on_ready__ is not None and self.select():
      self.__on_ready__()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def register(self, fileobj: Any, events: int, data: Any = None) -> Any:
    """Takes one more socket or pipe to watch, as Python's does."""
    key = super().register(fileobj, events, data)
    self._watch(key.fd, key.events)
    return key

  def unregister(self, fileobj: Any) -> Any:
    """Watches one no more."""
    key = super().unregister(fileobj)
    self._watch(key.fd, 0)
    return key

  def modify(self, fileobj: Any, events: int, data: Any = None) -> Any:
    """Watches one for other events."""
    key = super().modify(fileobj, events, data)
    self._watch(key.fd, key.events)
    return key

  def select(self, timeout: Optional[float] = None) -> List[Tuple[Any, int]]:
    """Gives what is ready now, and waits for nothing: Qt waits, and
    'CuteLoop' asks as it is told."""
    return super().select(0)

  def close(self) -> None:
    """Watches nothing any more, for good."""
    self.stopWatching()
    super().close()
