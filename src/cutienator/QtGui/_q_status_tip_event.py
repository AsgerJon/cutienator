"""
QStatusTipEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qevent.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QStatusTipEvent(QEvent):
  """
  The cute side of Qt's QStatusTipEvent: a plain Python object standing in
  front of one C++ QStatusTipEvent.

  It is built on the cute 'QEvent', as Qt's QStatusTipEvent is built on Qt's
  QEvent, and has everything that class has.

  C++ hands a QStatusTipEvent around as a copy, so every C++ QStatusTipEvent
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QStatusTipEvent that has a ritual and that Python
  can call so far, 2 names in all: 'clone', 'tip'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QStatusTipEvent
  that Python can read are attributes, 1 in all: 'm_tip'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStatusTipEvent &QStatusTipEvent::operator=(const QStatusTipEvent
    &other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QStatusTipEvent::~QStatusTipEvent()': the destructor: Python
    removes its C++ QStatusTipEvent by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 8 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QStatusTipEvent is created at the first use, not by
    'QStatusTipEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStatusTipEvent back gives a copy the ritual made for
    Python, in a new cute QStatusTipEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStatusTipEvent'

  #  A C++ QStatusTipEvent Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QStatusTipEvent'

  #  Qt's '~QStatusTipEvent()'. Naming it makes this a value class: Python
  #  owns every C++ QStatusTipEvent behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QStatusTipEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStatusTipEvent, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_tip = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_tip.GET
  def _getM_tip(self) -> str:
    """
    Reads Qt's data member 'QString QStatusTipEvent::m_tip'.
    """
    #  reads the data member QString QStatusTipEvent::m_tip
    return self.uglySide.call('ritual_get_15QStatusTipEvent5m_tip')

  def clone(self) -> Optional[QStatusTipEvent]:
    """
    Calls Qt's 'QStatusTipEvent *QStatusTipEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstatustipevent.html#clone

    Returns
    -------

    Optional[QStatusTipEvent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QStatusTipEvent *QStatusTipEvent::clone() const
    ritual = 'ritual_ZNK15QStatusTipEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QStatusTipEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QStatusTipEvent._cuteAt(address)

  def tip(self) -> str:
    """
    Calls Qt's 'QString QStatusTipEvent::tip() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstatustipevent.html#tip

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QStatusTipEvent::tip() const
    return self.uglySide.call('ritual_ZNK15QStatusTipEvent3tipEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_tip.SET
  def _setM_tip(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QStatusTipEvent::m_tip'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_tip', value, str)
    #  writes the data member QString QStatusTipEvent::m_tip
    self.uglySide.call('ritual_set_15QStatusTipEvent5m_tip', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStatusTipEvent:
    """
    Gives a new QStatusTipEvent made by Qt's copy constructor: a C++
    QStatusTipEvent of its own, which Python owns, holding what this one
    holds.
    """
    return QStatusTipEvent(self)

  def __deepcopy__(self, memo: dict) -> QStatusTipEvent:
    """As '__copy__': C++ copies a QStatusTipEvent whole."""
    return QStatusTipEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, tip: QStatusTipEvent) -> None:
    """
    Notes what was given, for Qt's 'QStatusTipEvent::QStatusTipEvent(const
    QStatusTipEvent &a0)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstatustipevent.html#QStatusTipEvent

    Parameters
    ----------

    tip : QStatusTipEvent
      Passed on as a value: Qt reads the C++ QStatusTipEvent, which stays
      Python's own.
    """
    #  QStatusTipEvent::QStatusTipEvent(const QStatusTipEvent &a0)
    self._noteCreation(QStatusTipEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN15QStatusTipEventC1ERKS_', self._valueOf(tip),
    ))

  @overload(str)
  def __init__(self, tip: str) -> None:
    """
    Notes what was given, for Qt's 'QStatusTipEvent::QStatusTipEvent(const
    QString &tip)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstatustipevent.html#QStatusTipEvent

    Parameters
    ----------

    tip : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QStatusTipEvent::QStatusTipEvent(const QString &tip)
    self._noteCreation(QStatusTipEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN15QStatusTipEventC1ERK7QString', tip,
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
