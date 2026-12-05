"""
QPostEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qthread_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QPostEvent to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QEvent, QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPostEvent(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPostEvent: a plain Python object standing in front
  of one C++ QPostEvent.

  C++ hands a QPostEvent around as a copy, so every C++ QPostEvent behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPostEvent yet. It can be made from Python, in 3 ways;
  see '__init__'. The data members of Qt's QPostEvent that Python can read
  are attributes, 3 in all: 'receiver', 'event', 'priority'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPostEvent::~QPostEvent()': the destructor: Python removes its C++
    QPostEvent by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QPostEvent is created at the first use, not by 'QPostEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPostEvent back gives a copy the ritual made for
    Python, in a new cute QPostEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPostEvent'

  #  Qt's '~QPostEvent()'. Naming it makes this a value class: Python owns
  #  every C++ QPostEvent behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QPostEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPostEvent, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  receiver = Field()
  event = Field()
  priority = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @receiver.GET
  def _getReceiver(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QPostEvent::receiver'.
    """
    #  reads the data member QObject * QPostEvent::receiver
    address = self.uglySide.call('ritual_get_10QPostEvent8receiver')
    from . import QObject
    return QObject._cuteAt(address)

  @event.GET
  def _getEvent(self) -> Optional[QEvent]:
    """
    Reads Qt's data member 'QEvent * QPostEvent::event'.
    """
    #  reads the data member QEvent * QPostEvent::event
    address = self.uglySide.call('ritual_get_10QPostEvent5event')
    from . import QEvent
    return QEvent._cuteAt(address)

  @priority.GET
  def _getPriority(self) -> int:
    """
    Reads Qt's data member 'int QPostEvent::priority'.
    """
    #  reads the data member int QPostEvent::priority
    return self.uglySide.call('ritual_get_10QPostEvent8priority')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @receiver.SET
  def _setReceiver(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QPostEvent::receiver'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('receiver', value, QObject, NoneType)
    #  writes the data member QObject * QPostEvent::receiver
    self.uglySide.call(
        'ritual_set_10QPostEvent8receiver',
        self._addressOf(value, 'QObject'),
    )

  @event.SET
  def _setEvent(self, value: QEvent) -> None:
    """
    Writes Qt's data member 'QEvent * QPostEvent::event'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QEvent
    if not isinstance(value, (QEvent, NoneType)):
      raise TypeException('event', value, QEvent, NoneType)
    #  writes the data member QEvent * QPostEvent::event
    self.uglySide.call(
        'ritual_set_10QPostEvent5event', self._addressOf(value),
    )

  @priority.SET
  def _setPriority(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPostEvent::priority'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('priority', value, int)
    #  writes the data member int QPostEvent::priority
    self.uglySide.call('ritual_set_10QPostEvent8priority', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPostEvent:
    """
    Gives a new QPostEvent made by Qt's copy constructor: a C++ QPostEvent of
    its own, which Python owns, holding what this one holds.
    """
    return QPostEvent(self)

  def __deepcopy__(self, memo: dict) -> QPostEvent:
    """As '__copy__': C++ copies a QPostEvent whole."""
    return QPostEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QPostEvent::QPostEvent()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpostevent.html#QPostEvent
    """
    #  QPostEvent::QPostEvent()
    self._noteCreation(QPostEvent, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QPostEventC1Ev',
    ))

  @overload(QObject, QEvent, int)
  @overload(QObject, NoneType, int)
  @overload(NoneType, QEvent, int)
  @overload(NoneType, NoneType, int)
  def __init__(
      self,
      r: Optional[QObject],
      e: Optional[QEvent],
      p: int,
  ) -> None:
    """
    Notes what was given, for Qt's 'QPostEvent::QPostEvent(QObject *r, QEvent
    *e, int p)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpostevent.html#QPostEvent

    Parameters
    ----------

    r : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    p : int
      Passed on as it is.
    """
    #  QPostEvent::QPostEvent(QObject *r, QEvent *e, int p)
    self._noteCreation(QPostEvent, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QPostEventC1EP7QObjectP6QEventi',
        self._addressOf(r, 'QObject'), self._addressOf(e), p,
    ))

  @overload(THIS)
  def __init__(self, other: QPostEvent) -> None:
    """
    Notes what was given, for Qt's 'QPostEvent::QPostEvent(const QPostEvent
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpostevent.html#QPostEvent

    Parameters
    ----------

    other : QPostEvent
      Passed on as a value: Qt reads the C++ QPostEvent, which stays Python's
      own.
    """
    #  QPostEvent::QPostEvent(const QPostEvent &other)
    self._noteCreation(QPostEvent, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QPostEventC1ERKS_', self._valueOf(other),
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
