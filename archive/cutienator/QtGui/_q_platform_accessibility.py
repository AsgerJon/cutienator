"""
QPlatformAccessibility binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/qpa/qplatformaccessibility.h, Qt 6.12.0. Changes made
#  here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from . import QAccessibleEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAccessibleEvent = WAIT['QAccessibleEvent']
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformAccessibility(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPlatformAccessibility: a plain Python object
  standing in front of one C++ QPlatformAccessibility.

  C++ hands a QPlatformAccessibility around as a copy, so every C++
  QPlatformAccessibility behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPlatformAccessibility that has a ritual and that
  Python can call so far, 7 names in all: 'notifyAccessibilityUpdate',
  'setRootObject', 'initialize', 'cleanup', 'isActive', 'setActive',
  'clearActiveNotificationState'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QPlatformAccessibility that Python can
  read are attributes, 2 in all: 'm_active', 'm_activeNotificationState'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPlatformAccessibility::~QPlatformAccessibility()': the destructor:
    Python removes its C++ QPlatformAccessibility by it, and has no other use
    for it.
  - Qt's 'writes the data member std::optional<bool>
    QPlatformAccessibility::m_activeNotificationState': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QPlatformAccessibility is created at the first use, not by
    'QPlatformAccessibility(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPlatformAccessibility back gives a copy the ritual
    made for Python, in a new cute QPlatformAccessibility.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformAccessibility'

  #  A C++ QPlatformAccessibility Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPlatformAccessibility'

  #  The functions Qt calls itself that QPlatformAccessibility is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'notifyAccessibilityUpdate': (
          ('_ZN22QPlatformAccessibility25notifyAccessibilityUpdateEP16QAcce'
           'ssibleEvent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QAccessibleEvent'),
           )),
      ),
      'setRootObject': (
          ('_ZN22QPlatformAccessibility13setRootObjectEP7QObject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'initialize': (
          ('_ZN22QPlatformAccessibility10initializeEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'cleanup': (
          ('_ZN22QPlatformAccessibility7cleanupEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Qt's '~QPlatformAccessibility()'. Naming it makes this a value class:
  #  Python owns every C++ QPlatformAccessibility behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QPlatformAccessibilityD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlatformAccessibility, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_active = Field()
  m_activeNotificationState = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_active.GET
  def _getM_active(self) -> bool:
    """
    Reads Qt's data member 'bool QPlatformAccessibility::m_active'.
    """
    #  reads the data member bool QPlatformAccessibility::m_active
    return self._callAs(
        'QPlatformAccessibility',
        'ritual_get_22QPlatformAccessibility8m_active',
    )

  @m_activeNotificationState.GET
  def _getM_activeNotificationState(self) -> Optional[bool]:
    """
    Reads Qt's data member 'std::optional<bool>
    QPlatformAccessibility::m_activeNotificationState'.
    """
    #  reads the data member std::optional<bool>
    #      QPlatformAccessibility::m_activeNotificationState
    address = self._callAs(
        'QPlatformAccessibility',
        'ritual_get_22QPlatformAccessibility25m_activeNotificationState',
    )
    if address is None:
      return None
    found = ctypes.c_bool.from_address(address).value
    return found

  def isActive(self) -> bool:
    """
    Calls Qt's 'bool QPlatformAccessibility::isActive() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaccessibility.html#isActive
    """
    #  bool QPlatformAccessibility::isActive() const
    return self._callAs(
        'QPlatformAccessibility',
        'ritual_ZNK22QPlatformAccessibility8isActiveEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_active.SET
  def _setM_active(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPlatformAccessibility::m_active'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_active', value, bool)
    #  writes the data member bool QPlatformAccessibility::m_active
    self._callAs(
        'QPlatformAccessibility',
        'ritual_set_22QPlatformAccessibility8m_active',
        value,
    )

  @overload(QObject)
  @overload(NoneType)
  def setRootObject(self, o: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QPlatformAccessibility::setRootObject(QObject *o)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaccessibility.html#setRootObject

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPlatformAccessibility::setRootObject(QObject *o)
    ritual = 'ritual_ZN22QPlatformAccessibility13setRootObjectEP7QObject'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QPlatformAccessibility13setRootObjectEP7QObject')
    self._callAs(
        'QPlatformAccessibility', ritual, self._addressOf(o, 'QObject'),
    )

  @overload(bool)
  def setActive(self, active: bool) -> None:
    """
    Calls Qt's 'void QPlatformAccessibility::setActive(bool active)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaccessibility.html#setActive

    Parameters
    ----------

    active : bool
      Passed on as it is.
    """
    #  void QPlatformAccessibility::setActive(bool active)
    self._callAs(
        'QPlatformAccessibility',
        'ritual_ZN22QPlatformAccessibility9setActiveEb',
        active,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPlatformAccessibility:
    """
    Gives a new QPlatformAccessibility made by Qt's copy constructor: a C++
    QPlatformAccessibility of its own, which Python owns, holding what this
    one holds.
    """
    return QPlatformAccessibility(self)

  def __deepcopy__(self, memo: dict) -> QPlatformAccessibility:
    """As '__copy__': C++ copies a QPlatformAccessibility whole."""
    return QPlatformAccessibility(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPlatformAccessibility::QPlatformAccessibility()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaccessibility.html#QPlatformAccessibility
    """
    #  QPlatformAccessibility::QPlatformAccessibility()
    self._noteCreation(QPlatformAccessibility, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QPlatformAccessibilityC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPlatformAccessibility) -> None:
    """
    Notes what was given, for Qt's
    'QPlatformAccessibility::QPlatformAccessibility(const
    QPlatformAccessibility &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaccessibility.html#QPlatformAccessibility

    Parameters
    ----------

    other : QPlatformAccessibility
      Passed on as a value: Qt reads the C++ QPlatformAccessibility, which
      stays Python's own.
    """
    #  QPlatformAccessibility::QPlatformAccessibility(const
    #      QPlatformAccessibility &other)
    self._noteCreation(QPlatformAccessibility, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QPlatformAccessibilityC1ERKS_',
        self._valueOf(other, 'QPlatformAccessibility'),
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

  @overload(QAccessibleEvent)
  @overload(NoneType)
  def notifyAccessibilityUpdate(
      self,
      event: Optional[QAccessibleEvent],
  ) -> None:
    """
    Calls Qt's 'void
    QPlatformAccessibility::notifyAccessibilityUpdate(QAccessibleEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaccessibility.html

    Parameters
    ----------

    event : Optional[QAccessibleEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      QPlatformAccessibility::notifyAccessibilityUpdate(QAccessibleEvent
    #      *event)
    ritual = (
        'ritual_ZN22QPlatformAccessibility25notifyAccessibilityUpdateEP16QA'
        'ccessibleEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QPlatformAccessibility25notifyAccessibilityUpdate'
          'EP16QAccessibleEvent')
    self._callAs('QPlatformAccessibility', ritual, self._addressOf(event))

  def initialize(self) -> None:
    """
    Calls Qt's 'void QPlatformAccessibility::initialize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaccessibility.html#initialize
    """
    #  void QPlatformAccessibility::initialize()
    ritual = 'ritual_ZN22QPlatformAccessibility10initializeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QPlatformAccessibility10initializeEv'
    self._callAs('QPlatformAccessibility', ritual)

  def cleanup(self) -> None:
    """
    Calls Qt's 'void QPlatformAccessibility::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaccessibility.html#cleanup
    """
    #  void QPlatformAccessibility::cleanup()
    ritual = 'ritual_ZN22QPlatformAccessibility7cleanupEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QPlatformAccessibility7cleanupEv'
    self._callAs('QPlatformAccessibility', ritual)

  def clearActiveNotificationState(self) -> None:
    """
    Calls Qt's 'void QPlatformAccessibility::clearActiveNotificationState()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaccessibility.html
    """
    #  void QPlatformAccessibility::clearActiveNotificationState()
    self._callAs(
        'QPlatformAccessibility',
        'ritual_ZN22QPlatformAccessibility28clearActiveNotificationStateEv',
    )
