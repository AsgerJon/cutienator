"""
QTouchEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qevent.h,
#  Qt 6.12.0. Changes made here are lost, save 'TouchPoint', written by hand
#  on 2026-12-17, and 'clone', written by hand on 2026-12-22, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt, QEvent, QList
from . import QEventPoint, QPointerEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from . import QPointingDevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointingDevice = WAIT['QPointingDevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTouchEvent(QPointerEvent):
  """
  The cute side of Qt's QTouchEvent: a plain Python object standing in front
  of one C++ QTouchEvent.

  It is built on the cute 'QPointerEvent', as Qt's QTouchEvent is built on
  Qt's QPointerEvent, and has everything that class has.

  C++ hands a QTouchEvent around as a copy, so every C++ QTouchEvent behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTouchEvent that has a ritual and that Python can
  call so far, 7 names in all: 'clone', 'target', 'touchPointStates',
  'touchPoints', 'isBeginEvent', 'isUpdateEvent', 'isEndEvent'. It can be
  made from Python, in 3 ways; see '__init__'. The data members of Qt's
  QTouchEvent that Python can read are attributes, 3 in all: 'm_target',
  'm_touchPointStates', 'm_reserved'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTouchEvent &QTouchEvent::operator=(const QTouchEvent &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QTouchEvent::~QTouchEvent()': the destructor: Python removes its
    C++ QTouchEvent by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 14 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QTouchEvent is created by 'QTouchEvent(...)' at once, as C++
    creates it: Qt reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTouchEvent back gives a copy the ritual made for
    Python, in a new cute QTouchEvent.
  """

  #  Qt's older name for a point, kept for older programs: 'using
  #  TouchPoint = QEventPoint;'.
  TouchPoint = QEventPoint

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTouchEvent'

  #  A C++ QTouchEvent Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTouchEvent'

  #  Qt's '~QTouchEvent()'. Naming it makes this a value class: Python owns
  #  every C++ QTouchEvent behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QTouchEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTouchEvent, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_target = Field()
  m_touchPointStates = Field()
  m_reserved = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_target.GET
  def _getM_target(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QTouchEvent::m_target'.
    """
    #  reads the data member QObject * QTouchEvent::m_target
    address = self.uglySide.call('ritual_get_11QTouchEvent8m_target')
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @m_touchPointStates.GET
  def _getM_touchPointStates(self) -> QEventPoint.States:
    """
    Reads Qt's data member 'QEventPoint::States
    QTouchEvent::m_touchPointStates'.
    """
    #  reads the data member QEventPoint::States
    #      QTouchEvent::m_touchPointStates
    return QEventPoint.States(self.uglySide.call(
        'ritual_get_11QTouchEvent18m_touchPointStates',
    ))

  @m_reserved.GET
  def _getM_reserved(self) -> int:
    """
    Reads Qt's data member 'quint32 QTouchEvent::m_reserved'.
    """
    #  reads the data member quint32 QTouchEvent::m_reserved
    return self.uglySide.call('ritual_get_11QTouchEvent10m_reserved')

  def clone(self) -> Optional[QTouchEvent]:
    """
    Calls Qt's 'QTouchEvent *QTouchEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtouchevent.html#clone

    Returns
    -------

    Optional[QTouchEvent]
      A new cute object around the copy Qt made, which Python owns.
    """
    #  QTouchEvent *QTouchEvent::clone() const
    ritual = 'ritual_ZNK11QTouchEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QTouchEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QTouchEvent._cuteOwning(address)

  def target(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QTouchEvent::target() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtouchevent.html#target

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QTouchEvent::target() const
    address = self.uglySide.call('ritual_ZNK11QTouchEvent6targetEv')
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  def touchPointStates(self) -> QEventPoint.States:
    """
    Calls Qt's 'QEventPoint::States QTouchEvent::touchPointStates() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtouchevent.html#touchPointStates

    Returns
    -------

    QEventPoint.States
      The value standing for the combination Qt gave back.
    """
    #  QEventPoint::States QTouchEvent::touchPointStates() const
    return QEventPoint.States(self.uglySide.call(
        'ritual_ZNK11QTouchEvent16touchPointStatesEv',
    ))

  def touchPoints(self) -> QList[QEventPoint]:
    """
    Calls Qt's 'const QList<QEventPoint> &QTouchEvent::touchPoints() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtouchevent.html#touchPoints

    Returns
    -------

    QList[QEventPoint]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<QEventPoint> &QTouchEvent::touchPoints() const
    address = self.uglySide.call('ritual_ZNK11QTouchEvent11touchPointsEv')
    return QList[QEventPoint]._cuteOwning(address)

  def isBeginEvent(self) -> bool:
    """
    Calls Qt's 'bool QTouchEvent::isBeginEvent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtouchevent.html#isBeginEvent
    """
    #  bool QTouchEvent::isBeginEvent() const
    ritual = 'ritual_ZNK11QTouchEvent12isBeginEventEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QTouchEvent12isBeginEventEv'
    return self.uglySide.call(ritual)

  def isUpdateEvent(self) -> bool:
    """
    Calls Qt's 'bool QTouchEvent::isUpdateEvent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtouchevent.html#isUpdateEvent
    """
    #  bool QTouchEvent::isUpdateEvent() const
    ritual = 'ritual_ZNK11QTouchEvent13isUpdateEventEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QTouchEvent13isUpdateEventEv'
    return self.uglySide.call(ritual)

  def isEndEvent(self) -> bool:
    """
    Calls Qt's 'bool QTouchEvent::isEndEvent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtouchevent.html#isEndEvent
    """
    #  bool QTouchEvent::isEndEvent() const
    ritual = 'ritual_ZNK11QTouchEvent10isEndEventEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QTouchEvent10isEndEventEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_target.SET
  def _setM_target(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QTouchEvent::m_target'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('m_target', value, QObject, NoneType)
    #  writes the data member QObject * QTouchEvent::m_target
    self.uglySide.call(
        'ritual_set_11QTouchEvent8m_target', self._addressOf(value),
    )

  @m_touchPointStates.SET
  def _setM_touchPointStates(self, value: QEventPoint.States) -> None:
    """
    Writes Qt's data member 'QEventPoint::States
    QTouchEvent::m_touchPointStates'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QEventPoint.States):
      raise TypeException('m_touchPointStates', value, QEventPoint.States)
    #  writes the data member QEventPoint::States
    #      QTouchEvent::m_touchPointStates
    self.uglySide.call(
        'ritual_set_11QTouchEvent18m_touchPointStates', value.value,
    )

  @m_reserved.SET
  def _setM_reserved(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QTouchEvent::m_reserved'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_reserved', value, int)
    #  writes the data member quint32 QTouchEvent::m_reserved
    self.uglySide.call('ritual_set_11QTouchEvent10m_reserved', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTouchEvent:
    """
    Gives a new QTouchEvent made by Qt's copy constructor: a C++ QTouchEvent
    of its own, which Python owns, holding what this one holds.
    """
    return QTouchEvent(self)

  def __deepcopy__(self, memo: dict) -> QTouchEvent:
    """As '__copy__': C++ copies a QTouchEvent whole."""
    return QTouchEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QTouchEvent) -> None:
    """
    Calls Qt's 'QTouchEvent::QTouchEvent(const QTouchEvent &a0)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qtouchevent.html#QTouchEvent

    Parameters
    ----------

    a0 : QTouchEvent
      Passed on as a value: Qt reads the C++ QTouchEvent, which stays
      Python's own.
    """
    #  QTouchEvent::QTouchEvent(const QTouchEvent &a0)
    self._noteCreation(QTouchEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QTouchEventC1ERKS_', self._valueOf(a0),
    ))
    self._getUglySide()

  @overload(QEvent.Type)
  @overload(QEvent.Type, QPointingDevice)
  @overload(QEvent.Type, NoneType)
  @overload(QEvent.Type, QPointingDevice, Qt.KeyboardModifiers)
  @overload(QEvent.Type, NoneType, Qt.KeyboardModifiers)
  @overload(
      QEvent.Type, QPointingDevice, Qt.KeyboardModifiers, QList[QEventPoint],
  )
  @overload(QEvent.Type, NoneType, Qt.KeyboardModifiers, QList[QEventPoint])
  def __init__(
      self,
      eventType: QEvent.Type,
      device: Optional[QPointingDevice] = None,
      modifiers: Qt.KeyboardModifiers = Qt.KeyboardModifiers.NoModifier,
      touchPoints: Optional[QList[QEventPoint]] = None,
  ) -> None:
    """
    Calls Qt's 'QTouchEvent::QTouchEvent(QEvent::Type eventType, const
    QPointingDevice *device, Qt::KeyboardModifiers modifiers, const
    QList<QEventPoint> &touchPoints)' at once, as C++ does: Qt reads what it
    is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qtouchevent.html#QTouchEvent

    Parameters
    ----------

    eventType : QEvent.Type
      Passed on as its number.

    device : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.KeyboardModifiers.NoModifier.

    touchPoints : Optional[QList[QEventPoint]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QList[QEventPoint]()' is then passed on.
    """
    #  QTouchEvent::QTouchEvent(QEvent::Type eventType, const QPointingDevice
    #      *device, Qt::KeyboardModifiers modifiers, const QList<QEventPoint>
    #      &touchPoints)
    if touchPoints is None:
      touchPoints = QList[QEventPoint]()
    self._noteCreation(QTouchEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QTouchEventC1EN6QEvent4TypeEPK15QPointingDevice6QFlagsI'
        'N2Qt16KeyboardModifierEERK5QListI11QEventPointE',
        eventType.value, self._addressOf(device), modifiers.value,
        self._valueOf(touchPoints),
    ))
    self._getUglySide()

  @overload(
      QEvent.Type, QPointingDevice, Qt.KeyboardModifiers, QEventPoint.States,
  )
  @overload(QEvent.Type, NoneType, Qt.KeyboardModifiers, QEventPoint.States)
  @overload(
      QEvent.Type, QPointingDevice, Qt.KeyboardModifiers, QEventPoint.States,
      QList[QEventPoint],
  )
  @overload(
      QEvent.Type, NoneType, Qt.KeyboardModifiers, QEventPoint.States,
      QList[QEventPoint],
  )
  def __init__(
      self,
      eventType: QEvent.Type,
      device: Optional[QPointingDevice],
      modifiers: Qt.KeyboardModifiers,
      touchPointStates: QEventPoint.States,
      touchPoints: Optional[QList[QEventPoint]] = None,
  ) -> None:
    """
    Calls Qt's 'QTouchEvent::QTouchEvent(QEvent::Type eventType, const
    QPointingDevice *device, Qt::KeyboardModifiers modifiers,
    QEventPoint::States touchPointStates, const QList<QEventPoint>
    &touchPoints)' at once, as C++ does: Qt reads what it is handed as it is
    now.

    Qt's own words: https://doc.qt.io/qt-6/qtouchevent.html#QTouchEvent

    Parameters
    ----------

    eventType : QEvent.Type
      Passed on as its number.

    device : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    touchPointStates : QEventPoint.States
      Passed on as its number.

    touchPoints : Optional[QList[QEventPoint]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QList[QEventPoint]()' is then passed on.
    """
    #  QTouchEvent::QTouchEvent(QEvent::Type eventType, const QPointingDevice
    #      *device, Qt::KeyboardModifiers modifiers, QEventPoint::States
    #      touchPointStates, const QList<QEventPoint> &touchPoints)
    if touchPoints is None:
      touchPoints = QList[QEventPoint]()
    self._noteCreation(QTouchEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QTouchEventC1EN6QEvent4TypeEPK15QPointingDevice6QFlagsI'
        'N2Qt16KeyboardModifierEES5_IN11QEventPoint5StateEERK5QListIS9_E',
        eventType.value, self._addressOf(device), modifiers.value,
        touchPointStates.value, self._valueOf(touchPoints),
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
