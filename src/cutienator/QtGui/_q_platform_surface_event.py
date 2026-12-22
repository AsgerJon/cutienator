"""
QPlatformSurfaceEvent binding of the Qt C++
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
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from ..occult import Rituals
from ..QtCore import QEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QPlatformSurfaceEvent(QEvent):
  """
  The cute side of Qt's QPlatformSurfaceEvent: a plain Python object standing
  in front of one C++ QPlatformSurfaceEvent.

  It is built on the cute 'QEvent', as Qt's QPlatformSurfaceEvent is built on
  Qt's QEvent, and has everything that class has.

  C++ hands a QPlatformSurfaceEvent around as a copy, so every C++
  QPlatformSurfaceEvent behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPlatformSurfaceEvent that has a ritual and that
  Python can call so far, 2 names in all: 'clone', 'surfaceEventType'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QPlatformSurfaceEvent that Python can read are attributes, 1 in all:
  'm_surfaceEventType'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPlatformSurfaceEvent &QPlatformSurfaceEvent::operator=(const
    QPlatformSurfaceEvent &other)': assignment: Python binds a name and has
    no operator for it.
  - Qt's 'QPlatformSurfaceEvent::~QPlatformSurfaceEvent()': the destructor:
    Python removes its C++ QPlatformSurfaceEvent by it, and has no other use
    for it.

  What has no ritual
  ------------------

  2 of the 8 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QPlatformSurfaceEvent is created by 'QPlatformSurfaceEvent(...)'
    at once where it is handed a cute object, a list, a map or memory, which
    Qt reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPlatformSurfaceEvent back gives a copy the ritual
    made for Python, in a new cute QPlatformSurfaceEvent.
  """

  #  The enums Qt writes inside QPlatformSurfaceEvent, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class SurfaceEventType(CuteNum):
    """
    The enum 'QPlatformSurfaceEvent::SurfaceEventType' of Qt, with the 2
    names Qt gives in it.
    """

    SurfaceCreated = Kee[int](0)
    SurfaceAboutToBeDestroyed = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformSurfaceEvent'

  #  A C++ QPlatformSurfaceEvent Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPlatformSurfaceEvent'

  #  Qt's '~QPlatformSurfaceEvent()'. Naming it makes this a value class:
  #  Python owns every C++ QPlatformSurfaceEvent behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QPlatformSurfaceEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlatformSurfaceEvent, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_surfaceEventType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_surfaceEventType.GET
  def _getM_surfaceEventType(self) -> SurfaceEventType:
    """
    Reads Qt's data member 'QPlatformSurfaceEvent::SurfaceEventType
    QPlatformSurfaceEvent::m_surfaceEventType'.
    """
    #  reads the data member SurfaceEventType
    #      QPlatformSurfaceEvent::m_surfaceEventType
    return QPlatformSurfaceEvent.SurfaceEventType(self.uglySide.call(
        'ritual_get_21QPlatformSurfaceEvent18m_surfaceEventType',
    ))

  def clone(self) -> Optional[QPlatformSurfaceEvent]:
    """
    Calls Qt's 'QPlatformSurfaceEvent *QPlatformSurfaceEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformsurfaceevent.html#clone

    Returns
    -------

    Optional[QPlatformSurfaceEvent]
      A new cute object around the copy Qt made, which Python owns.
    """
    #  QPlatformSurfaceEvent *QPlatformSurfaceEvent::clone() const
    ritual = 'ritual_ZNK21QPlatformSurfaceEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21QPlatformSurfaceEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QPlatformSurfaceEvent._cuteOwning(address)

  def surfaceEventType(self) -> SurfaceEventType:
    """
    Calls Qt's 'SurfaceEventType QPlatformSurfaceEvent::surfaceEventType()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformsurfaceevent.html#surfaceEventType

    Returns
    -------

    SurfaceEventType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'SurfaceEventType(number)'
      gives.
    """
    #  SurfaceEventType QPlatformSurfaceEvent::surfaceEventType() const
    return QPlatformSurfaceEvent.SurfaceEventType(self.uglySide.call(
        'ritual_ZNK21QPlatformSurfaceEvent16surfaceEventTypeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_surfaceEventType.SET
  def _setM_surfaceEventType(self, value: SurfaceEventType) -> None:
    """
    Writes Qt's data member 'QPlatformSurfaceEvent::SurfaceEventType
    QPlatformSurfaceEvent::m_surfaceEventType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QPlatformSurfaceEvent.SurfaceEventType):
      raise TypeException(
          'm_surfaceEventType', value, QPlatformSurfaceEvent.SurfaceEventType)
    #  writes the data member SurfaceEventType
    #      QPlatformSurfaceEvent::m_surfaceEventType
    self.uglySide.call(
        'ritual_set_21QPlatformSurfaceEvent18m_surfaceEventType',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPlatformSurfaceEvent:
    """
    Gives a new QPlatformSurfaceEvent made by Qt's copy constructor: a C++
    QPlatformSurfaceEvent of its own, which Python owns, holding what this
    one holds.
    """
    return QPlatformSurfaceEvent(self)

  def __deepcopy__(self, memo: dict) -> QPlatformSurfaceEvent:
    """As '__copy__': C++ copies a QPlatformSurfaceEvent whole."""
    return QPlatformSurfaceEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, surfaceEventType: QPlatformSurfaceEvent) -> None:
    """
    Calls Qt's 'QPlatformSurfaceEvent::QPlatformSurfaceEvent(const
    QPlatformSurfaceEvent &a0)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformsurfaceevent.html#QPlatformSurfaceEvent

    Parameters
    ----------

    surfaceEventType : QPlatformSurfaceEvent
      Passed on as a value: Qt reads the C++ QPlatformSurfaceEvent, which
      stays Python's own.
    """
    #  QPlatformSurfaceEvent::QPlatformSurfaceEvent(const
    #      QPlatformSurfaceEvent &a0)
    self._noteCreation(QPlatformSurfaceEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QPlatformSurfaceEventC1ERKS_',
        self._valueOf(surfaceEventType),
    ))
    self._getUglySide()

  @overload(SurfaceEventType)
  def __init__(self, surfaceEventType: SurfaceEventType) -> None:
    """
    Notes what was given, for Qt's
    'QPlatformSurfaceEvent::QPlatformSurfaceEvent(SurfaceEventType
    surfaceEventType)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformsurfaceevent.html#QPlatformSurfaceEvent

    Parameters
    ----------

    surfaceEventType : SurfaceEventType
      Passed on as its number.
    """
    #  QPlatformSurfaceEvent::QPlatformSurfaceEvent(SurfaceEventType
    #      surfaceEventType)
    self._noteCreation(QPlatformSurfaceEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QPlatformSurfaceEventC1ENS_16SurfaceEventTypeE',
        surfaceEventType.value,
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
