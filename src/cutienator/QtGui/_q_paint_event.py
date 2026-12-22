"""
QPaintEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qevent.h,
#  Qt 6.12.0. Changes made here are lost, save 'clone', written by hand on
#  2026-12-22, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRect
  from . import QRegion
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRect = WAIT['QRect']
  QRegion = WAIT['QRegion']


class QPaintEvent(QEvent):
  """
  The cute side of Qt's QPaintEvent: a plain Python object standing in front
  of one C++ QPaintEvent.

  It is built on the cute 'QEvent', as Qt's QPaintEvent is built on Qt's
  QEvent, and has everything that class has.

  C++ hands a QPaintEvent around as a copy, so every C++ QPaintEvent behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPaintEvent that has a ritual and that Python can
  call so far, 3 names in all: 'clone', 'rect', 'region'. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's QPaintEvent
  that Python can read are attributes, 3 in all: 'm_rect', 'm_region',
  'm_erased'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPaintEvent &QPaintEvent::operator=(const QPaintEvent &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QPaintEvent::~QPaintEvent()': the destructor: Python removes its
    C++ QPaintEvent by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QPaintEvent is created by 'QPaintEvent(...)' at once, as C++
    creates it: Qt reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPaintEvent back gives a copy the ritual made for
    Python, in a new cute QPaintEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPaintEvent'

  #  A C++ QPaintEvent Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPaintEvent'

  #  Qt's '~QPaintEvent()'. Naming it makes this a value class: Python owns
  #  every C++ QPaintEvent behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QPaintEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPaintEvent, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_rect = Field()
  m_region = Field()
  m_erased = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rect.GET
  def _getM_rect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QPaintEvent::m_rect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QPaintEvent. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QPaintEvent::m_rect
    address = self.uglySide.call('ritual_get_11QPaintEvent6m_rect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_region.GET
  def _getM_region(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QPaintEvent::m_region' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QPaintEvent. It keeps this object alive while it is held.
    """
    #  reads the data member QRegion QPaintEvent::m_region
    address = self.uglySide.call('ritual_get_11QPaintEvent8m_region')
    from . import QRegion
    return QRegion._cuteInside(address, self)

  @m_erased.GET
  def _getM_erased(self) -> bool:
    """
    Reads Qt's data member 'bool QPaintEvent::m_erased'.
    """
    #  reads the data member bool QPaintEvent::m_erased
    return self.uglySide.call('ritual_get_11QPaintEvent8m_erased')

  def clone(self) -> Optional[QPaintEvent]:
    """
    Calls Qt's 'QPaintEvent *QPaintEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintevent.html#clone

    Returns
    -------

    Optional[QPaintEvent]
      A new cute object around the copy Qt made, which Python owns.
    """
    #  QPaintEvent *QPaintEvent::clone() const
    ritual = 'ritual_ZNK11QPaintEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QPaintEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QPaintEvent._cuteOwning(address)

  def rect(self) -> QRect:
    """
    Calls Qt's 'const QRect &QPaintEvent::rect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintevent.html#rect

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  const QRect &QPaintEvent::rect() const
    address = self.uglySide.call('ritual_ZNK11QPaintEvent4rectEv')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def region(self) -> QRegion:
    """
    Calls Qt's 'const QRegion &QPaintEvent::region() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintevent.html#region

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  const QRegion &QPaintEvent::region() const
    address = self.uglySide.call('ritual_ZNK11QPaintEvent6regionEv')
    from . import QRegion
    return QRegion._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rect.SET
  def _setM_rect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QPaintEvent::m_rect'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_rect', value, QRect)
    #  writes the data member QRect QPaintEvent::m_rect
    self.uglySide.call(
        'ritual_set_11QPaintEvent6m_rect', self._valueOf(value),
    )

  @m_region.SET
  def _setM_region(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion QPaintEvent::m_region'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('m_region', value, QRegion)
    #  writes the data member QRegion QPaintEvent::m_region
    self.uglySide.call(
        'ritual_set_11QPaintEvent8m_region', self._valueOf(value),
    )

  @m_erased.SET
  def _setM_erased(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPaintEvent::m_erased'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_erased', value, bool)
    #  writes the data member bool QPaintEvent::m_erased
    self.uglySide.call('ritual_set_11QPaintEvent8m_erased', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPaintEvent:
    """
    Gives a new QPaintEvent made by Qt's copy constructor: a C++ QPaintEvent
    of its own, which Python owns, holding what this one holds.
    """
    return QPaintEvent(self)

  def __deepcopy__(self, memo: dict) -> QPaintEvent:
    """As '__copy__': C++ copies a QPaintEvent whole."""
    return QPaintEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QPaintEvent) -> None:
    """
    Calls Qt's 'QPaintEvent::QPaintEvent(const QPaintEvent &a0)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qpaintevent.html#QPaintEvent

    Parameters
    ----------

    a0 : QPaintEvent
      Passed on as a value: Qt reads the C++ QPaintEvent, which stays
      Python's own.
    """
    #  QPaintEvent::QPaintEvent(const QPaintEvent &a0)
    self._noteCreation(QPaintEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QPaintEventC1ERKS_', self._valueOf(a0),
    ))
    self._getUglySide()

  @overload(QRegion)
  def __init__(self, paintRegion: QRegion) -> None:
    """
    Calls Qt's 'QPaintEvent::QPaintEvent(const QRegion &paintRegion)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qpaintevent.html#QPaintEvent

    Parameters
    ----------

    paintRegion : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  QPaintEvent::QPaintEvent(const QRegion &paintRegion)
    self._noteCreation(QPaintEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QPaintEventC1ERK7QRegion',
        self._valueOf(paintRegion),
    ))
    self._getUglySide()

  @overload(QRect)
  def __init__(self, paintRect: QRect) -> None:
    """
    Calls Qt's 'QPaintEvent::QPaintEvent(const QRect &paintRect)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qpaintevent.html#QPaintEvent

    Parameters
    ----------

    paintRect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  QPaintEvent::QPaintEvent(const QRect &paintRect)
    self._noteCreation(QPaintEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QPaintEventC1ERK5QRect',
        self._valueOf(paintRect),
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
