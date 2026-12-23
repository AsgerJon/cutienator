"""PostedEvents hands Qt a copy of each event a program posts, and gives
the program its own event back where Qt hands the copy to Python."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-21 (the ledger's P190), and kept by hand.
from __future__ import annotations

import functools
import gc
import itertools
import sys
from typing import TYPE_CHECKING

from ..occult import Rituals
from ._event_classes import EventClasses

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional


class PostedEvents:
  """
  Qt deletes an event a program posts, once it has delivered it: 'It is
  not safe to access the event after it has been posted', as Qt says of
  'QCoreApplication::postEvent'. Until 2026-12-21 Qt was handed the C++
  event of the program itself, and three things went wrong:

    QCoreApplication.postEvent(receiver, Progress(7))

  - the program held the event nowhere, so its cute object went, and
    'receiver' was handed a plain QEvent, without the 7;
  - where the program did hold it, any use of it after it was delivered
    read freed memory;
  - posted twice, it was deleted twice.

  Now Qt is handed a copy of the event, made by Qt's own copy constructor
  in the class of Qt the event is of, and the event of the program stays
  Python's own. Where Qt hands the copy to a function of the program, as
  'event', 'eventFilter', 'notify' or 'compressEvent', the function is
  given the very object the program posted, with all it holds. It is kept
  here until Qt has deleted the copy, and may be posted again.

  Qt may change a copy that waits, as it writes the newest size into a
  'Resize' posted before, and reads whether it is accepted once it was
  delivered. So the event is made as the copy is when a function is called,
  and the copy as the event is when it returns, by the assignment of Qt's
  own class.

  That is for an event of a class of the program. One of a class of Qt
  itself, as a QKeyEvent, holds nothing Qt does not have, so its copy is
  what a function is handed, lent for the call as every event of Qt's.

  The copies themselves, and the note of which are still there, are in the
  ritual file 'cute_posted_events.cpp'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _eventSide(event: Any) -> Any:
    """Gives what has the C++ event of an event of the program: itself, but
    for one of a class built on another class of Qt beside; see
    'CuteHalves'."""
    from ..QtCore import QEvent
    return event._halfOn(QEvent)

  @staticmethod
  def _findQtClass(event: Any) -> type:
    """Gives the cute class of Qt an event is of, or that its class of the
    program is built on."""
    for one in event._mainOrder():
      if '__qt_class__' in vars(one):
        return one
    raise TypeError("'%s' is no event of Qt" % type(event).__name__)

  @staticmethod
  def _beforeCollect(phase: str, info: Dict[str, Any]) -> None:
    """Python's collector is about to look for what nothing holds: the
    events whose copies Qt has deleted are let go of first."""
    if phase == 'start' and not sys.is_finalizing():
      PostedEvents.settle()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  The ritual copying the event classes of each part of Qt that has any.
  COPYING = {
      'QtCore': 'ritual_cute_posted_core_copy',
      'QtGui': 'ritual_cute_posted_gui_copy',
      'QtWidgets': 'ritual_cute_posted_widget_copy',
  }

  #  Fallback Variables

  #  Private Variables

  #  The event of the program each copy stands for, or the cute class of Qt
  #  where it is of that class itself, under the key the copy was made with,
  #  until Qt has deleted the copy and 'settle' was told.
  __standing__ = dict()  # type: Dict[int, Any]
  #  The keys; 0 stands for no copy.
  __next_keys__ = itertools.count(1)
  #  The function of C++ each copy tells; asked for once.
  __note_address__ = None  # type: Optional[int]

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _getNoteAddress(cls) -> int:
    """Gives the address of the function each copy tells as it begins and
    as Qt deletes it. The first call also has Python's collector settle."""
    if cls.__note_address__ is None:
      cls.__note_address__ = Rituals.callFrom(
          'QtCore', 'ritual_cute_posted_note')
      gc.callbacks.append(cls._beforeCollect)
      Rituals.noteFinalizer(cls._beforeCollect)
    return cls.__note_address__

  @classmethod
  def getEvent(cls, key: int) -> Any:
    """Gives the event of the program the copy with a key stands for, or
    the cute class of the copy where that is a class of Qt itself, or None
    where the key is 0."""
    return cls.__standing__.get(key, None)

  @classmethod
  def findEvent(cls, address: Optional[int]) -> Any:
    """Gives what 'getEvent' does for the C++ event at an address, or None
    where it is no copy made here."""
    if not address or not cls.__standing__:
      return None
    return cls.getEvent(Rituals.callFrom(
        'QtCore', 'ritual_cute_posted_key', address))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def settle(cls) -> None:
    """Lets go of each event whose copy Qt has deleted since. Every event
    posted does this, every copy Qt hands back, and Python's collector."""
    while cls.__standing__:
      key = Rituals.callFrom('QtCore', 'ritual_cute_posted_gone')
      if not key:
        return
      cls.__standing__.pop(key, None)

  @classmethod
  def hand(cls, event: Any, name: str) -> int:
    """
    Gives the address of what a function of Qt that takes an event over is
    handed in the place of an event of the program: a copy, which Qt
    deletes. The function is called at once, so that Qt has it.

    Qt copies no event of the graphics scene, as a
    QGraphicsSceneMouseEvent. One of those is handed over itself, and its
    use ends here: every use of it raises 'RuntimeError' from then on.

    Parameters
    ----------

    event : Any
      The cute event.

    name : str
      The name of the function, for the messages.

    Raises
    ------

    TypeError
      The event is None, which Qt would read as an event. Or its class is
      one of the program's, built on a class Qt copies no event of: what it
      holds in Python could not go with it.

    ValueError
      The event is not of the class Qt reads an event of its type as; see
      'EventClasses.refuse'. Or it is Qt's own, and Qt copies none of its
      class: Qt would delete it twice.

    RuntimeError
      The use of the event has ended, as that of one Qt lent for a call.
    """
    if event is None:
      infoSpec = """'%s' takes an event, and was given None: Qt reads the
      event without looking whether there is one."""
      raise TypeError(' '.join((infoSpec % name).split()))
    cls.settle()
    whole, event = event, cls._eventSide(event)
    EventClasses.refuse(event, posted=True)
    event._lookBeforeHanding()
    qtClass = cls._findQtClass(event)
    address = event.uglySide.getAddress()
    ritual = cls.COPYING.get(qtClass._getPartName(), None)
    if ritual is not None:
      key = next(cls.__next_keys__)
      note = cls._getNoteAddress()
      cls.__standing__[key] = qtClass if type(whole) is qtClass else whole
      copied = None
      try:
        copied = Rituals.callFrom(
            qtClass._getPartName(), ritual, address,
            qtClass.__qt_class__.encode(), note, key)
      finally:
        if copied is None:
          cls.__standing__.pop(key, None)
      if copied is not None:
        return copied
    if not event.uglySide.isOwned():
      infoSpec = """'%s' was given a %s that is Qt's own, and of a class Qt
      copies no event of: Qt would delete it twice. Make a new event and
      hand over that."""
      info = infoSpec % (name, type(whole).__name__)
      raise ValueError(' '.join(info.split()))
    if type(whole) is not qtClass:
      infoSpec = """'%s' was given a '%s', a class of the program built on
      %s, and Qt copies no event of that class, so what the event holds in
      Python cannot go with it. Build the class on 'QEvent'."""
      info = infoSpec % (name, type(whole).__name__, qtClass.__name__)
      raise TypeError(' '.join(info.split()))
    event.uglySide.disown()
    event._endLoan(
        "'%s' handed it to Qt, which deletes it once delivered" % name)
    return address

  @classmethod
  def lend(
      cls,
      address: Optional[int],
      wanted: type,
      lentSides: Optional[List[Any]] = None,
  ) -> Any:
    """
    Gives the event of the program a function is handed in the place of
    the C++ event at an address, or None where that is no copy of an event
    of a class of the program. It is made as the copy is, and the copy as it
    is once the function returns.

    Parameters
    ----------

    address : Optional[int]
      The address of the event Qt hands the function.

    wanted : type
      The cute class the function takes there.

    lentSides : Optional[List[Any]]
      What 'CuteMixin._settleSides' settles as the function returns: a call
      giving None is added to it.
    """
    if not cls.__standing__:
      return None
    cls.settle()
    event = cls.findEvent(address)
    if not isinstance(event, wanted):
      return None
    side = cls._eventSide(event)
    cls._assign(side, side.uglySide.getAddress(), address)
    if lentSides is not None:
      lentSides.append(functools.partial(cls._giveBack, event, address))
    return event

  @classmethod
  def _giveBack(cls, event: Any, address: int) -> None:
    """The function handed an event has returned: the copy is made as the
    event is, unless Qt deleted the copy meanwhile, as 'compressEvent'
    does."""
    if cls.findEvent(address) is event:
      side = cls._eventSide(event)
      cls._assign(side, address, side.uglySide.getAddress())

  @classmethod
  def _assign(cls, event: Any, to: int, other: int) -> None:
    """Has the C++ event at one address be as that at another, by the
    'operator=' of the class of Qt 'event' is built on, of which both are."""
    qtClass = cls._findQtClass(event)
    name = qtClass.__qt_class__
    Rituals.callFrom(
        qtClass._getPartName(), 'ritual_ZN%d%saSERKS_' % (len(name), name),
        to, other)
