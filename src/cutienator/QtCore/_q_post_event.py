"""
QPostEvent binding of Qt's qthread_p.h
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-21 (his order of 2026-12-14) from Qt's private
#  header 'qthread_p.h', Qt 6.12.0, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute, PostedEvents
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Tuple

  from . import QEvent, QObject


class QPostEvent(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPostEvent: one event that waits to be sent, with the
  object it was posted to and its priority. A 'QPostEventList' gives them.

  What exists
  -----------

  Every member Qt declares, 3 names: 'receiver', 'event', 'priority'. They
  are read, and not written: Qt goes by them as it sends.

  What to expect
  --------------

  - 'event' is the very object the program posted, where that is of a class
    of the program: what is written to it in Python, as 'event.value = 7', is
    there as the receiver is handed it.
  - One the program posted that is of a class of Qt itself, as a QKeyEvent,
    comes as a copy of it.
  - One Qt itself posted, as an 'UpdateRequest', is Qt's to delete at any
    moment. A new QEvent of its type stands for it, which tells the type and
    nothing else.
  - 'receiver' is None for an object of another thread that Python has no
    cute object of: that thread may remove it at any moment.
  - Python owns each C++ QPostEvent, and removes it when the cute object
    goes. It may be kept: it never reads the event of Qt again.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPostEvent'

  #  An eldritch class: a program is handed one, and no function takes one.
  #  So calling the class raises 'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Naming it makes this a value class: Python owns every C++ QPostEvent
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_q_post_event_delete'

  #  Fallback Variables

  #  Private Variables
  __receiver_held__ = None  # type: Optional[QObject]
  __event_held__ = None  # type: Optional[QEvent]

  #  Public Variables
  receiver = Field()
  event = Field()
  priority = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @receiver.GET
  def _getReceiver(self) -> Optional[QObject]:
    """Gives the object the event was posted to."""
    return self.__receiver_held__

  @event.GET
  def _getEvent(self) -> QEvent:
    """Gives the event."""
    return self.__event_held__

  @priority.GET
  def _getPriority(self) -> int:
    """Gives the priority the event was posted with. Those with a higher one
    are sent first."""
    return self.uglySide.call('ritual_cute_q_post_event_priority')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _ofRow(
      cls, posted: Any, row: Tuple[int, ...], receiver: Any) -> QPostEvent:
    """Gives the cute object for five numbers '_readRows' of a
    QPostEventList read, and the cute object of the receiver."""
    from . import QEvent
    receiverAddress, eventAddress, key, number, priority = row
    self = cls._cuteOwning(Rituals.callFrom(
        'QtCore', 'ritual_cute_q_post_event_new', receiverAddress,
        eventAddress, priority))
    event = PostedEvents.getEvent(key)
    if isinstance(event, type):
      event = posted._copyWaiting(eventAddress, key, event)
    if event is None:
      event = QEvent(QEvent.Type(number))
    self.__receiver_held__ = receiver
    self.__event_held__ = event
    return self

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
