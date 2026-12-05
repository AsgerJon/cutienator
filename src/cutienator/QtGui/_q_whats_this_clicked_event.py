"""
QWhatsThisClickedEvent binding of the Qt C++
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


class QWhatsThisClickedEvent(QEvent):
  """
  The cute side of Qt's QWhatsThisClickedEvent: a plain Python object
  standing in front of one C++ QWhatsThisClickedEvent.

  It is built on the cute 'QEvent', as Qt's QWhatsThisClickedEvent is built
  on Qt's QEvent, and has everything that class has.

  C++ hands a QWhatsThisClickedEvent around as a copy, so every C++
  QWhatsThisClickedEvent behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QWhatsThisClickedEvent that has a ritual and that
  Python can call so far, 2 names in all: 'clone', 'href'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QWhatsThisClickedEvent that Python can read are attributes, 1 in all:
  'm_href'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWhatsThisClickedEvent &QWhatsThisClickedEvent::operator=(const
    QWhatsThisClickedEvent &other)': assignment: Python binds a name and has
    no operator for it.
  - Qt's 'QWhatsThisClickedEvent::~QWhatsThisClickedEvent()': the destructor:
    Python removes its C++ QWhatsThisClickedEvent by it, and has no other use
    for it.

  What has no ritual
  ------------------

  2 of the 8 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QWhatsThisClickedEvent is created at the first use, not by
    'QWhatsThisClickedEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWhatsThisClickedEvent back gives a copy the ritual
    made for Python, in a new cute QWhatsThisClickedEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWhatsThisClickedEvent'

  #  A C++ QWhatsThisClickedEvent Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWhatsThisClickedEvent'

  #  Qt's '~QWhatsThisClickedEvent()'. Naming it makes this a value class:
  #  Python owns every C++ QWhatsThisClickedEvent behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QWhatsThisClickedEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWhatsThisClickedEvent, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_href = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_href.GET
  def _getM_href(self) -> str:
    """
    Reads Qt's data member 'QString QWhatsThisClickedEvent::m_href'.
    """
    #  reads the data member QString QWhatsThisClickedEvent::m_href
    return self.uglySide.call('ritual_get_22QWhatsThisClickedEvent6m_href')

  def clone(self) -> Optional[QWhatsThisClickedEvent]:
    """
    Calls Qt's 'QWhatsThisClickedEvent *QWhatsThisClickedEvent::clone()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qwhatsthisclickedevent.html#clone

    Returns
    -------

    Optional[QWhatsThisClickedEvent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWhatsThisClickedEvent *QWhatsThisClickedEvent::clone() const
    ritual = 'ritual_ZNK22QWhatsThisClickedEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QWhatsThisClickedEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QWhatsThisClickedEvent._cuteAt(address)

  def href(self) -> str:
    """
    Calls Qt's 'QString QWhatsThisClickedEvent::href() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwhatsthisclickedevent.html#href

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWhatsThisClickedEvent::href() const
    return self.uglySide.call('ritual_ZNK22QWhatsThisClickedEvent4hrefEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_href.SET
  def _setM_href(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QWhatsThisClickedEvent::m_href'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_href', value, str)
    #  writes the data member QString QWhatsThisClickedEvent::m_href
    self.uglySide.call('ritual_set_22QWhatsThisClickedEvent6m_href', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWhatsThisClickedEvent:
    """
    Gives a new QWhatsThisClickedEvent made by Qt's copy constructor: a C++
    QWhatsThisClickedEvent of its own, which Python owns, holding what this
    one holds.
    """
    return QWhatsThisClickedEvent(self)

  def __deepcopy__(self, memo: dict) -> QWhatsThisClickedEvent:
    """As '__copy__': C++ copies a QWhatsThisClickedEvent whole."""
    return QWhatsThisClickedEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, href: QWhatsThisClickedEvent) -> None:
    """
    Notes what was given, for Qt's
    'QWhatsThisClickedEvent::QWhatsThisClickedEvent(const
    QWhatsThisClickedEvent &a0)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwhatsthisclickedevent.html#QWhatsThisClickedEvent

    Parameters
    ----------

    href : QWhatsThisClickedEvent
      Passed on as a value: Qt reads the C++ QWhatsThisClickedEvent, which
      stays Python's own.
    """
    #  QWhatsThisClickedEvent::QWhatsThisClickedEvent(const
    #      QWhatsThisClickedEvent &a0)
    self._noteCreation(QWhatsThisClickedEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QWhatsThisClickedEventC1ERKS_',
        self._valueOf(href),
    ))

  @overload(str)
  def __init__(self, href: str) -> None:
    """
    Notes what was given, for Qt's
    'QWhatsThisClickedEvent::QWhatsThisClickedEvent(const QString &href)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwhatsthisclickedevent.html#QWhatsThisClickedEvent

    Parameters
    ----------

    href : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QWhatsThisClickedEvent::QWhatsThisClickedEvent(const QString &href)
    self._noteCreation(QWhatsThisClickedEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QWhatsThisClickedEventC1ERK7QString', href,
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
