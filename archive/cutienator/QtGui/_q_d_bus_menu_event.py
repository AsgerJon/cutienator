"""
QDBusMenuEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdbusmenutypes_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDBusMenuEvent to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QDBusMenuEvent(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDBusMenuEvent: a plain Python object standing in
  front of one C++ QDBusMenuEvent.

  C++ hands a QDBusMenuEvent around as a copy, so every C++ QDBusMenuEvent
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QDBusMenuEvent yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QDBusMenuEvent that Python
  can read are attributes, 4 in all: 'm_id', 'm_eventId', 'm_data',
  'm_timestamp'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDBusMenuEvent::~QDBusMenuEvent()': the destructor: Python removes
    its C++ QDBusMenuEvent by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QDBusMenuEvent is created at the first use, not by
    'QDBusMenuEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDBusMenuEvent back gives a copy the ritual made for
    Python, in a new cute QDBusMenuEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusMenuEvent'

  #  Qt's '~QDBusMenuEvent()'. Naming it makes this a value class: Python
  #  owns every C++ QDBusMenuEvent behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QDBusMenuEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDBusMenuEvent, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_id = Field()
  m_eventId = Field()
  m_data = Field()
  m_timestamp = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_id.GET
  def _getM_id(self) -> int:
    """
    Reads Qt's data member 'int QDBusMenuEvent::m_id'.
    """
    #  reads the data member int QDBusMenuEvent::m_id
    return self.uglySide.call('ritual_get_14QDBusMenuEvent4m_id')

  @m_eventId.GET
  def _getM_eventId(self) -> str:
    """
    Reads Qt's data member 'QString QDBusMenuEvent::m_eventId'.
    """
    #  reads the data member QString QDBusMenuEvent::m_eventId
    return self.uglySide.call('ritual_get_14QDBusMenuEvent9m_eventId')

  @m_data.GET
  def _getM_data(self) -> QDBusVariant:
    """
    Reads Qt's data member 'QDBusVariant QDBusMenuEvent::m_data' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QDBusMenuEvent. It keeps this object alive while it is held.
    """
    #  reads the data member QDBusVariant QDBusMenuEvent::m_data
    address = self.uglySide.call('ritual_get_14QDBusMenuEvent6m_data')
    from ..QtDBus import QDBusVariant
    return QDBusVariant._cuteInside(address, self)

  @m_timestamp.GET
  def _getM_timestamp(self) -> int:
    """
    Reads Qt's data member 'uint QDBusMenuEvent::m_timestamp'.
    """
    #  reads the data member uint QDBusMenuEvent::m_timestamp
    return self.uglySide.call('ritual_get_14QDBusMenuEvent11m_timestamp')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_id.SET
  def _setM_id(self, value: int) -> None:
    """
    Writes Qt's data member 'int QDBusMenuEvent::m_id'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_id', value, int)
    #  writes the data member int QDBusMenuEvent::m_id
    self.uglySide.call('ritual_set_14QDBusMenuEvent4m_id', value)

  @m_eventId.SET
  def _setM_eventId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusMenuEvent::m_eventId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_eventId', value, str)
    #  writes the data member QString QDBusMenuEvent::m_eventId
    self.uglySide.call('ritual_set_14QDBusMenuEvent9m_eventId', value)

  @m_data.SET
  def _setM_data(self, value: QDBusVariant) -> None:
    """
    Writes Qt's data member 'QDBusVariant QDBusMenuEvent::m_data'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtDBus import QDBusVariant
    if not isinstance(value, QDBusVariant):
      raise TypeException('m_data', value, QDBusVariant)
    #  writes the data member QDBusVariant QDBusMenuEvent::m_data
    self.uglySide.call(
        'ritual_set_14QDBusMenuEvent6m_data', self._valueOf(value),
    )

  @m_timestamp.SET
  def _setM_timestamp(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QDBusMenuEvent::m_timestamp'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_timestamp', value, int)
    #  writes the data member uint QDBusMenuEvent::m_timestamp
    self.uglySide.call('ritual_set_14QDBusMenuEvent11m_timestamp', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDBusMenuEvent:
    """
    Gives a new QDBusMenuEvent made by Qt's copy constructor: a C++
    QDBusMenuEvent of its own, which Python owns, holding what this one
    holds.
    """
    return QDBusMenuEvent(self)

  def __deepcopy__(self, memo: dict) -> QDBusMenuEvent:
    """As '__copy__': C++ copies a QDBusMenuEvent whole."""
    return QDBusMenuEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDBusMenuEvent::QDBusMenuEvent()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbusmenuevent.html#QDBusMenuEvent
    """
    #  QDBusMenuEvent::QDBusMenuEvent()
    self._noteCreation(QDBusMenuEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QDBusMenuEventC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDBusMenuEvent) -> None:
    """
    Notes what was given, for Qt's 'QDBusMenuEvent::QDBusMenuEvent(const
    QDBusMenuEvent &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbusmenuevent.html#QDBusMenuEvent

    Parameters
    ----------

    other : QDBusMenuEvent
      Passed on as a value: Qt reads the C++ QDBusMenuEvent, which stays
      Python's own.
    """
    #  QDBusMenuEvent::QDBusMenuEvent(const QDBusMenuEvent &other)
    self._noteCreation(QDBusMenuEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QDBusMenuEventC1ERKS_', self._valueOf(other),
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


#  Qt's 'QList<QDBusMenuEvent>': the list of QDBusMenuEvent, which
#  'QList[QDBusMenuEvent]' gives. It is made here, so that there is one as
#  soon as there can be a QDBusMenuEvent. Qt has a name of its own for it.
QDBusMenuEventList = QList.createSpecialization(
    QDBusMenuEvent, 'value',
    name='QDBusMenuEventList',
    make='ritual_list_make_QDBusMenuEvent',
    add='ritual_list_add_QDBusMenuEvent',
    size='ritual_list_size_QDBusMenuEvent',
    at='ritual_list_at_QDBusMenuEvent',
    drop='ritual_list_drop_QDBusMenuEvent',
)
