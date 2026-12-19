"""
QAccessibleAnnouncementEvent binding of the Qt C++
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


class QAccessibleAnnouncementEvent(QAccessibleEvent):
  """
  The cute side of Qt's QAccessibleAnnouncementEvent: a plain Python object
  standing in front of one C++ QAccessibleAnnouncementEvent.

  It is built on the cute 'QAccessibleEvent', as Qt's
  QAccessibleAnnouncementEvent is built on Qt's QAccessibleEvent, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QAccessibleAnnouncementEvent that has a ritual and
  that Python can call so far, 3 names in all: 'message', 'politeness',
  'setPoliteness'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's QAccessibleAnnouncementEvent that Python can read are
  attributes, 2 in all: 'm_message', 'm_politeness'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAccessibleAnnouncementEvent::~QAccessibleAnnouncementEvent()': the
    destructor: Python never removes a C++ QAccessibleAnnouncementEvent.

  What to expect
  --------------

  - The C++ QAccessibleAnnouncementEvent is created at the first use, not by
    'QAccessibleAnnouncementEvent(...)': Python never removes it, and what
    its destructor undoes would last for good. Qt reads what it was handed as
    that is at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAccessibleAnnouncementEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAccessibleAnnouncementEvent'

  #  A C++ QAccessibleAnnouncementEvent Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAccessibleAnnouncementEvent'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAccessibleAnnouncementEvent, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_message = Field()
  m_politeness = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_message.GET
  def _getM_message(self) -> str:
    """
    Reads Qt's data member 'QString QAccessibleAnnouncementEvent::m_message'.
    """
    #  reads the data member QString QAccessibleAnnouncementEvent::m_message
    return self.uglySide.call(
        'ritual_get_28QAccessibleAnnouncementEvent9m_message',
    )

  @m_politeness.GET
  def _getM_politeness(self) -> QAccessible.AnnouncementPoliteness:
    """
    Reads Qt's data member 'QAccessible::AnnouncementPoliteness
    QAccessibleAnnouncementEvent::m_politeness'.
    """
    #  reads the data member QAccessible::AnnouncementPoliteness
    #      QAccessibleAnnouncementEvent::m_politeness
    return QAccessible.AnnouncementPoliteness(self.uglySide.call(
        'ritual_get_28QAccessibleAnnouncementEvent12m_politeness',
    ))

  def message(self) -> str:
    """
    Calls Qt's 'QString QAccessibleAnnouncementEvent::message() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleannouncementevent.html#message

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAccessibleAnnouncementEvent::message() const
    return self.uglySide.call(
        'ritual_ZNK28QAccessibleAnnouncementEvent7messageEv',
    )

  def politeness(self) -> QAccessible.AnnouncementPoliteness:
    """
    Calls Qt's 'QAccessible::AnnouncementPoliteness
    QAccessibleAnnouncementEvent::politeness() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleannouncementevent.html#politeness

    Returns
    -------

    QAccessible.AnnouncementPoliteness
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QAccessible.AnnouncementPoliteness(number)' gives.
    """
    #  QAccessible::AnnouncementPoliteness
    #      QAccessibleAnnouncementEvent::politeness() const
    return QAccessible.AnnouncementPoliteness(self.uglySide.call(
        'ritual_ZNK28QAccessibleAnnouncementEvent10politenessEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_message.SET
  def _setM_message(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QAccessibleAnnouncementEvent::m_message'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_message', value, str)
    #  writes the data member QString QAccessibleAnnouncementEvent::m_message
    self.uglySide.call(
        'ritual_set_28QAccessibleAnnouncementEvent9m_message', value,
    )

  @m_politeness.SET
  def _setM_politeness(
      self,
      value: QAccessible.AnnouncementPoliteness,
  ) -> None:
    """
    Writes Qt's data member 'QAccessible::AnnouncementPoliteness
    QAccessibleAnnouncementEvent::m_politeness'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAccessible.AnnouncementPoliteness):
      raise TypeException(
          'm_politeness', value, QAccessible.AnnouncementPoliteness)
    #  writes the data member QAccessible::AnnouncementPoliteness
    #      QAccessibleAnnouncementEvent::m_politeness
    self.uglySide.call(
        'ritual_set_28QAccessibleAnnouncementEvent12m_politeness',
        value.value,
    )

  @overload(QAccessible.AnnouncementPoliteness)
  def setPoliteness(
      self,
      politeness: QAccessible.AnnouncementPoliteness,
  ) -> None:
    """
    Calls Qt's 'void
    QAccessibleAnnouncementEvent::setPoliteness(QAccessible::
    AnnouncementPoliteness politeness)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleannouncementevent.html#setPoliteness

    Parameters
    ----------

    politeness : QAccessible.AnnouncementPoliteness
      Passed on as its number.
    """
    #  void QAccessibleAnnouncementEvent::setPoliteness(QAccessible::
    #      AnnouncementPoliteness politeness)
    self.uglySide.call(
        'ritual_ZN28QAccessibleAnnouncementEvent13setPolitenessEN11QAccessi'
        'ble22AnnouncementPolitenessE',
        politeness.value,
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

  @overload(QObject, str)
  @overload(NoneType, str)
  def __init__(self, object: Optional[QObject], message: str) -> None:
    """
    Notes what was given, for Qt's
    'QAccessibleAnnouncementEvent::QAccessibleAnnouncementEvent(QObject
    *object, const QString &message)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleannouncementevent.html

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. Qt goes on reading it, so the object made holds it for as long
      as it lives itself; the program may let go of it.

    message : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QAccessibleAnnouncementEvent::QAccessibleAnnouncementEvent(QObject
    #      *object, const QString &message)
    self._noteCreation(
        QAccessibleAnnouncementEvent, lambda: Rituals.callFrom(
            'QtGui',
            'ritual_ZN28QAccessibleAnnouncementEventC1EP7QObjectRK7QString',
            self._madeOnAddress(object), message,
        ))

  @overload(QAccessibleInterface, str)
  def __init__(
      self,
      iface: Optional[QAccessibleInterface],
      message: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QAccessibleAnnouncementEvent::QAccessibleAnnouncementEvent(
    QAccessibleInterface *iface, const QString &message)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleannouncementevent.html

    Parameters
    ----------

    iface : Optional[QAccessibleInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    message : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QAccessibleAnnouncementEvent::QAccessibleAnnouncementEvent(
    #      QAccessibleInterface *iface, const QString &message)
    self._noteCreation(
        QAccessibleAnnouncementEvent, lambda: Rituals.callFrom(
            'QtGui',
            'ritual_ZN28QAccessibleAnnouncementEventC1EP20QAccessibleInterf'
            'aceRK7QString',
            self._addressOf(iface), message,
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
