"""
QPostEventList binding of Qt's qthread_p.h
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-21 (his order of 2026-12-14) from Qt's private
#  header 'qthread_p.h', Qt 6.12.0, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals, Ugly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Iterator, List, Optional, Tuple, Union

  from . import QEvent, QObject, QPostEvent


class QPostEventList(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPostEventList: the events posted to the objects of
  one thread that wait to be sent. A program cannot make one, and is handed
  one: Qt asks 'QCoreApplication.compressEvent' as an event is posted to an
  object that has others waiting, so that a program can drop the new one, or
  put what it holds into one that waits:

    class App(QApplication):

      def compressEvent(self, event, receiver, postedEvents) -> bool:
        if isinstance(event, Progress):
          for posted in postedEvents:
            if posted.receiver is receiver:
              if isinstance(posted.event, Progress):
                posted.event.value = event.value
                return True
        return super().compressEvent(event, receiver, postedEvents)

  What exists
  -----------

  What a program reads of the list, 3 names: 'size', 'isEmpty', 'at'; and
  Python's own 'len(...)', 'for posted in ...' and '...[index]'. Each event
  comes as a 'QPostEvent'.

  What is left out, and why
  -------------------------

  - Qt's 'void QPostEventList::addEvent(const QPostEvent &ev)', which its
    library keeps to itself, and what QList has to change a list: an event is
    posted by 'QCoreApplication.postEvent'.
  - The members 'recursion', 'startOffset', 'insertionOffset' and 'mutex',
    by which Qt itself finds its way through the list as it sends.

  What to expect
  --------------

  - The list is lent for the one call: every use of it raises 'RuntimeError'
    once 'compressEvent' has returned. What was read of it stays.
  - Only the events that wait are there. One that Qt has taken out to send,
    which C++ leaves in the list as an entry with no event, is left out.
  - Reading the list takes Qt's lock of it for that moment alone, and
    'for posted in ...' goes through the events that waited as it began. So a
    'compressEvent' of a program may post events itself, update a widget, or
    let go of a QObject, where one of C++ would wait for the lock for ever.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPostEventList'

  #  An eldritch class: Qt alone makes one, for each thread. So calling the
  #  class raises 'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables
  #  What 'compressEvent' is asked about; see '_startAsk'.
  __event_asked__ = None  # type: Optional[QEvent]
  __receiver_asked__ = None  # type: Optional[QObject]

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _readRows(self) -> List[Tuple[int, ...]]:
    """
    Reads the events that wait, each as five numbers: the address of the
    receiver, that of the event, the key of the event of the program it
    stands for or 0, its type and its priority.
    """
    keyCall = Rituals.callFrom('QtCore', 'ritual_cute_posted_key_call')
    room = 64
    while True:
      rows = (ctypes.c_longlong * (5 * room))()
      count = self.uglySide.call(
          'ritual_cute_q_post_event_list_rows', keyCall,
          ctypes.addressof(rows), room)
      if count <= room:
        return [(*rows[5 * i:5 * i + 5],) for i in range(count)]
      #  Another thread may post more meanwhile.
      room = count + 64

  def _readReceivers(self, rows: List[Tuple[int, ...]]) -> dict:
    """
    Gives the cute object of each receiver, under its address. The objects
    of this thread are there: it alone removes them. One of another thread,
    which may go at any moment, is given where Python has a cute object of
    it, which Qt tells of its end; else None stands for it.
    """
    from . import QObject
    asked = self.__receiver_asked__
    here = Rituals.callFrom(
        'QtCore', 'ritual_cute_q_post_event_list_here',
        self._lentAddressOf(asked))
    out = {asked.uglySide.getAddress(): asked}
    for row in rows:
      address = row[0]
      if address in out:
        continue
      if here:
        out[address] = QObject._cuteAt(address)
        continue
      try:
        out[address] = Ugly.at(address)._liveSide()
      except LookupError:
        out[address] = None
    return out

  def _copyWaiting(self, address: int, key: int, cuteClass: type) -> Any:
    """Gives a copy of an event that waits, of the class of Qt it is of, or
    None where it waits no more."""
    copied = self.uglySide.call(
        'ritual_cute_q_post_event_list_copy',
        Rituals.callFrom('QtCore', 'ritual_cute_posted_key_call'),
        address, key)
    return None if copied is None else cuteClass._cuteOwning(copied)

  def size(self) -> int:
    """Gives how many events wait, as 'len(...)' does."""
    return self.uglySide.call('ritual_cute_q_post_event_list_size')

  def isEmpty(self) -> bool:
    """Says whether no event waits."""
    return False if self.size() else True

  def at(self, i: int) -> QPostEvent:
    """
    Gives the event at a place, counted from 0 in the order they will be
    sent.

    Raises
    ------

    IndexError
      No event waits at that place.
    """
    if not isinstance(i, int) or i < 0:
      raise IndexError('no event waits at %r' % (i,))
    return self[i]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __len__(self) -> int:
    """Gives how many events wait."""
    return self.size()

  def __iter__(self) -> Iterator[QPostEvent]:
    """Goes through the events that wait now, in the order they will be
    sent."""
    from . import QPostEvent
    rows = self._readRows()
    receivers = self._readReceivers(rows)
    for row in rows:
      yield QPostEvent._ofRow(self, row, receivers[row[0]])

  def __getitem__(self, i: Union[int, slice]) -> Any:
    """Gives the event at a place, or a list of those a slice names. A
    place below 0 counts from the end, as in a list of Python."""
    from . import QPostEvent
    rows = self._readRows()
    receivers = self._readReceivers(rows)
    if isinstance(i, slice):
      return [QPostEvent._ofRow(self, row, receivers[row[0]])
              for row in rows[i]]
    try:
      row = rows[i]
    except IndexError:
      infoSpec = "no event waits at %d: %d wait"
      raise IndexError(infoSpec % (i, len(rows))) from None
    return QPostEvent._ofRow(self, row, receivers[row[0]])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _startAsk(
      cls, address: int, event: QEvent, receiver: QObject) -> QPostEventList:
    """
    Gives a new cute object for the list at an address, lent for one call of
    'compressEvent' about an event and its receiver. Another call about the
    same list, from another thread or from inside this one, has its own; see
    'QCoreApplication._askCompress'.
    """
    self = cls._cuteInside(address, None)
    self.__event_asked__ = event
    self.__receiver_asked__ = receiver
    return self

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _isAskedOf(self, event: Any) -> bool:
    """Says whether this call of 'compressEvent' is about an event."""
    return True if event is self.__event_asked__ else False

  def _noteCompressed(self) -> None:
    """Qt's own 'compressEvent' compressed the event asked about, and
    deleted it. One that was Qt's is of no use from here on; one of the
    program stays its own, see 'PostedEvents'."""
    ugly = self.__event_asked__.uglySide
    if not ugly.isOwned() and not ugly.isEmptied():
      self.__event_asked__._endLoan(
          "Qt's own 'compressEvent' compressed and deleted it")
