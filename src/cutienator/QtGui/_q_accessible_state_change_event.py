"""
QAccessibleStateChangeEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', written by hand on 2026-12-19 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QAccessible, QAccessibleEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from . import QAccessibleInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAccessibleInterface = WAIT['QAccessibleInterface']
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAccessibleStateChangeEvent(QAccessibleEvent):
  """
  The cute side of Qt's QAccessibleStateChangeEvent: a plain Python object
  standing in front of one C++ QAccessibleStateChangeEvent.

  It is built on the cute 'QAccessibleEvent', as Qt's
  QAccessibleStateChangeEvent is built on Qt's QAccessibleEvent, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QAccessibleStateChangeEvent that has a ritual and
  that Python can call so far, 1 name in all: 'changedStates'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QAccessibleStateChangeEvent that Python can read are attributes, 1 in all:
  'm_changedStates'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAccessibleStateChangeEvent::~QAccessibleStateChangeEvent()': the
    destructor: Python never removes a C++ QAccessibleStateChangeEvent.

  What to expect
  --------------

  - The C++ QAccessibleStateChangeEvent is created at the first use, not by
    'QAccessibleStateChangeEvent(...)': Python never removes it, and what its
    destructor undoes would last for good. Qt reads what it was handed as
    that is at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAccessibleStateChangeEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAccessibleStateChangeEvent'

  #  A C++ QAccessibleStateChangeEvent Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAccessibleStateChangeEvent'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAccessibleStateChangeEvent, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_changedStates = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_changedStates.GET
  def _getM_changedStates(self) -> QAccessible.State:
    """
    Reads Qt's data member 'QAccessible::State
    QAccessibleStateChangeEvent::m_changedStates' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QAccessibleStateChangeEvent. It keeps this object alive while it is held.
    """
    #  reads the data member QAccessible::State
    #      QAccessibleStateChangeEvent::m_changedStates
    address = self.uglySide.call(
        'ritual_get_27QAccessibleStateChangeEvent15m_changedStates',
    )
    return QAccessible.State._cuteInside(address, self)

  def changedStates(self) -> QAccessible.State:
    """
    Calls Qt's 'QAccessible::State
    QAccessibleStateChangeEvent::changedStates() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessiblestatechangeevent.html#changedStates

    Returns
    -------

    QAccessible.State
      A new cute QAccessible::State around the copy Qt gave back. Python owns
      it.
    """
    #  QAccessible::State QAccessibleStateChangeEvent::changedStates() const
    address = self.uglySide.call(
        'ritual_ZNK27QAccessibleStateChangeEvent13changedStatesEv',
    )
    return QAccessible.State._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_changedStates.SET
  def _setM_changedStates(self, value: QAccessible.State) -> None:
    """
    Writes Qt's data member 'QAccessible::State
    QAccessibleStateChangeEvent::m_changedStates'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAccessible.State):
      raise TypeException('m_changedStates', value, QAccessible.State)
    #  writes the data member QAccessible::State
    #      QAccessibleStateChangeEvent::m_changedStates
    self.uglySide.call(
        'ritual_set_27QAccessibleStateChangeEvent15m_changedStates',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QObject, QAccessible.State)
  @overload(NoneType, QAccessible.State)
  def __init__(
      self,
      obj: Optional[QObject],
      state: QAccessible.State,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QAccessibleStateChangeEvent::QAccessibleStateChangeEvent(QObject *obj,
    QAccessible::State state)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessiblestatechangeevent.html

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. Qt goes on reading it, so the object made holds it for as long
      as it lives itself; the program may let go of it.

    state : QAccessible.State
      Passed on as a value: Qt reads the C++ QAccessible::State, which stays
      Python's own.
    """
    #  QAccessibleStateChangeEvent::QAccessibleStateChangeEvent(QObject *obj,
    #      QAccessible::State state)
    self._noteCreation(QAccessibleStateChangeEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN27QAccessibleStateChangeEventC1EP7QObjectN11QAccessible5S'
        'tateE',
        self._madeOnAddress(obj), self._valueOf(state),
    ))

  @overload(QAccessibleInterface, QAccessible.State)
  def __init__(
      self,
      iface: Optional[QAccessibleInterface],
      state: QAccessible.State,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QAccessibleStateChangeEvent::QAccessibleStateChangeEvent(
    QAccessibleInterface *iface, QAccessible::State state)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessiblestatechangeevent.html

    Parameters
    ----------

    iface : Optional[QAccessibleInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    state : QAccessible.State
      Passed on as a value: Qt reads the C++ QAccessible::State, which stays
      Python's own.
    """
    #  QAccessibleStateChangeEvent::QAccessibleStateChangeEvent(
    #      QAccessibleInterface *iface, QAccessible::State state)
    self._noteCreation(QAccessibleStateChangeEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN27QAccessibleStateChangeEventC1EP20QAccessibleInterfaceN1'
        '1QAccessible5StateE',
        self._addressOf(iface), self._valueOf(state),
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
