"""
QChildEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qcoreevent.h, Qt 6.12.0. Changes made here are lost, save 'clone',
#  written by hand on 2026-12-22, and 'child', written by hand on 2026-12-23,
#  and '_findMade', written by hand on 2026-12-23, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals, Ugly
from . import QEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QChildEvent(QEvent):
  """
  The cute side of Qt's QChildEvent: a plain Python object standing in front
  of one C++ QChildEvent.

  It is built on the cute 'QEvent', as Qt's QChildEvent is built on Qt's
  QEvent, and has everything that class has.

  C++ hands a QChildEvent around as a copy, so every C++ QChildEvent behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QChildEvent that has a ritual and that Python can
  call so far, 5 names in all: 'clone', 'child', 'added', 'polished',
  'removed'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QChildEvent that Python can read are attributes, 1 in all:
  'c'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QChildEvent &QChildEvent::operator=(const QChildEvent &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QChildEvent::~QChildEvent()': the destructor: Python removes its
    C++ QChildEvent by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 11 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QChildEvent is created by 'QChildEvent(...)' at once, as C++
    creates it: Qt reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QChildEvent back gives a copy the ritual made for
    Python, in a new cute QChildEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QChildEvent'

  #  A C++ QChildEvent Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QChildEvent'

  #  Qt's '~QChildEvent()'. Naming it makes this a value class: Python owns
  #  every C++ QChildEvent behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QChildEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QChildEvent, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  c = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @c.GET
  def _getC(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QChildEvent::c'.
    """
    #  reads the data member QObject * QChildEvent::c
    address = self.uglySide.call('ritual_get_11QChildEvent1c')
    from . import QObject
    return QObject._cuteAt(address)

  def clone(self) -> Optional[QChildEvent]:
    """
    Calls Qt's 'QChildEvent *QChildEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qchildevent.html#clone

    Returns
    -------

    Optional[QChildEvent]
      A new cute object around the copy Qt made, which Python owns.
    """
    #  QChildEvent *QChildEvent::clone() const
    ritual = 'ritual_ZNK11QChildEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QChildEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QChildEvent._cuteOwning(address)

  def child(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QChildEvent::child() const'.

    Qt's own words: https://doc.qt.io/qt-6/qchildevent.html#child

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QChildEvent::child() const
    address = self.uglySide.call('ritual_ZNK11QChildEvent5childEv')
    from . import QObject
    out = self._findMade(address) or QObject._cuteAt(address)
    if out is None and address is not None:
      #  One that goes just now: the object the program has of it, which it
      #  may take out of a list of its own. By hand on 2026-12-23 (the
      #  ledger's P245).
      out = Ugly.heldAt(address)
    return out

  @staticmethod
  def _findMade(address: Optional[int]) -> Optional[QObject]:
    """
    Gives the object a program is making right now, where the child at an
    address is that one: 'QLabel('a', panel)' has Qt tell the panel of its
    child before the constructor is through, and the panel shall get the very
    label. None for any other child. Written by hand on 2026-12-23 (the
    ledger's P245).

    Parameters
    ----------

    address : Optional[int]
      Where the child is.
    """
    side, ugly = CuteMixin._makingNow() or (None, None)
    if address is None or side is None or not side.__watched_by_qt__ or (
        side.__half_classes__ or ugly.__cpp_address__ is not None):
      return None
    from . import QObject
    #  What the constructor makes beside is of another class.
    if not isinstance(side, QObject._findRealClass(address)):
      return None
    ugly.setAddress(address)
    ugly.watch()
    ugly.setCuteSide(side)
    side.__ugly_side__ = ugly
    return side

  def added(self) -> bool:
    """
    Calls Qt's 'bool QChildEvent::added() const'.

    Qt's own words: https://doc.qt.io/qt-6/qchildevent.html#added
    """
    #  bool QChildEvent::added() const
    return self.uglySide.call('ritual_ZNK11QChildEvent5addedEv')

  def polished(self) -> bool:
    """
    Calls Qt's 'bool QChildEvent::polished() const'.

    Qt's own words: https://doc.qt.io/qt-6/qchildevent.html#polished
    """
    #  bool QChildEvent::polished() const
    return self.uglySide.call('ritual_ZNK11QChildEvent8polishedEv')

  def removed(self) -> bool:
    """
    Calls Qt's 'bool QChildEvent::removed() const'.

    Qt's own words: https://doc.qt.io/qt-6/qchildevent.html#removed
    """
    #  bool QChildEvent::removed() const
    return self.uglySide.call('ritual_ZNK11QChildEvent7removedEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @c.SET
  def _setC(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QChildEvent::c'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('c', value, QObject, NoneType)
    #  writes the data member QObject * QChildEvent::c
    self.uglySide.call('ritual_set_11QChildEvent1c', self._addressOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QChildEvent:
    """
    Gives a new QChildEvent made by Qt's copy constructor: a C++ QChildEvent
    of its own, which Python owns, holding what this one holds.
    """
    return QChildEvent(self)

  def __deepcopy__(self, memo: dict) -> QChildEvent:
    """As '__copy__': C++ copies a QChildEvent whole."""
    return QChildEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QChildEvent) -> None:
    """
    Calls Qt's 'QChildEvent::QChildEvent(const QChildEvent &a0)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qchildevent.html#QChildEvent

    Parameters
    ----------

    a0 : QChildEvent
      Passed on as a value: Qt reads the C++ QChildEvent, which stays
      Python's own.
    """
    #  QChildEvent::QChildEvent(const QChildEvent &a0)
    self._noteCreation(QChildEvent, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QChildEventC1ERKS_', self._valueOf(a0),
    ))
    self._getUglySide()

  @overload(QEvent.Type, QObject)
  @overload(QEvent.Type, NoneType)
  def __init__(self, type: QEvent.Type, child: Optional[QObject]) -> None:
    """
    Calls Qt's 'QChildEvent::QChildEvent(Type type, QObject *child)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qchildevent.html#QChildEvent

    Parameters
    ----------

    type : QEvent.Type
      Passed on as its number.

    child : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QChildEvent::QChildEvent(Type type, QObject *child)
    self._noteCreation(QChildEvent, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QChildEventC1EN6QEvent4TypeEP7QObject',
        type.value, self._addressOf(child),
    ))
    self._getUglySide()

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
