"""
QPointerEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qevent.h,
#  Qt 6.12.0. Changes made here are lost, save 'passiveGrabbers', written by
#  hand on 2026-12-06, and 'clone', written by hand on 2026-12-22, and
#  '_needDevice', 'exclusiveGrabber', 'setExclusiveGrabber',
#  'passiveGrabbers', 'addPassiveGrabber', 'removePassiveGrabber',
#  'clearPassiveGrabbers', 'allPointsGrabbed', written by hand on 2026-12-23,
#  and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt, QEvent, QList
from . import QInputEvent, QPointingDevice

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject
  from . import QEventPoint, QInputDevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEventPoint = WAIT['QEventPoint']
  QInputDevice = WAIT['QInputDevice']
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPointerEvent(QInputEvent):
  """
  The cute side of Qt's QPointerEvent: a plain Python object standing in
  front of one C++ QPointerEvent.

  It is built on the cute 'QInputEvent', as Qt's QPointerEvent is built on
  Qt's QInputEvent, and has everything that class has.

  C++ hands a QPointerEvent around as a copy, so every C++ QPointerEvent
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPointerEvent that has a ritual and that Python can
  call so far, 20 names in all: 'clone', 'pointingDevice', 'pointerType',
  'setTimestamp', 'pointCount', 'point', 'points', 'pointById',
  'allPointsGrabbed', 'isBeginEvent', 'isUpdateEvent', 'isEndEvent',
  'allPointsAccepted', 'setAccepted', 'exclusiveGrabber',
  'setExclusiveGrabber', 'clearPassiveGrabbers', 'addPassiveGrabber',
  'removePassiveGrabber', 'passiveGrabbers'. It can be made from Python, in
  3 ways; see '__init__'. The data members of Qt's QPointerEvent that Python
  can read are attributes, 1 in all: 'm_points'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPointerEvent &QPointerEvent::operator=(const QPointerEvent
    &other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QPointerEvent::~QPointerEvent()': the destructor: Python removes
    its C++ QPointerEvent by it, and has no other use for it.

  What has no ritual
  ------------------

  5 of the 30 functions Qt declares: 3 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QPointerEvent is created at the first use, not by
    'QPointerEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPointerEvent back gives a copy the ritual made for
    Python, in a new cute QPointerEvent.
  - Qt's 'passiveGrabbers', which gives a QList of QPointer, is written by
    hand: in Python a name already is what a QPointer is in C++, so it
    gives a QList[QObject], each grabber its cute object, or None where
    the object is gone.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPointerEvent'

  #  A C++ QPointerEvent Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPointerEvent'

  #  The functions Qt calls itself that QPointerEvent is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'isBeginEvent': (
          ('_ZNK13QPointerEvent12isBeginEventEv',
           ('bool', 'number', ''),
           ()),
      ),
      'isUpdateEvent': (
          ('_ZNK13QPointerEvent13isUpdateEventEv',
           ('bool', 'number', ''),
           ()),
      ),
      'isEndEvent': (
          ('_ZNK13QPointerEvent10isEndEventEv',
           ('bool', 'number', ''),
           ()),
      ),
  }

  #  Qt's '~QPointerEvent()'. Naming it makes this a value class: Python owns
  #  every C++ QPointerEvent behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QPointerEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPointerEvent, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_points = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_points.GET
  def _getM_points(self) -> QList[QEventPoint]:
    """
    Reads Qt's data member 'QList<QEventPoint> QPointerEvent::m_points' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPointerEvent. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QEventPoint> QPointerEvent::m_points
    address = self.uglySide.call('ritual_get_13QPointerEvent8m_points')
    from . import QEventPoint
    return QList[QEventPoint]._cuteInside(address, self)

  def clone(self) -> Optional[QPointerEvent]:
    """
    Calls Qt's 'QPointerEvent *QPointerEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpointerevent.html#clone

    Returns
    -------

    Optional[QPointerEvent]
      A new cute object around the copy Qt made, which Python owns.
    """
    #  QPointerEvent *QPointerEvent::clone() const
    ritual = 'ritual_ZNK13QPointerEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QPointerEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QPointerEvent._cuteOwning(address)

  def pointingDevice(self) -> Optional[QPointingDevice]:
    """
    Calls Qt's 'const QPointingDevice *QPointerEvent::pointingDevice()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qpointerevent.html#pointingDevice

    Returns
    -------

    Optional[QPointingDevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QPointingDevice *QPointerEvent::pointingDevice() const
    address = self.uglySide.call(
        'ritual_ZNK13QPointerEvent14pointingDeviceEv',
    )
    return QPointingDevice._cuteAt(address)

  def pointerType(self) -> QPointingDevice.PointerType:
    """
    Calls Qt's 'QPointingDevice::PointerType QPointerEvent::pointerType()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qpointerevent.html#pointerType

    Returns
    -------

    QPointingDevice.PointerType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QPointingDevice.PointerType(number)' gives.
    """
    #  QPointingDevice::PointerType QPointerEvent::pointerType() const
    return QPointingDevice.PointerType(self.uglySide.call(
        'ritual_ZNK13QPointerEvent11pointerTypeEv',
    ))

  def pointCount(self) -> int:
    """
    Calls Qt's 'qsizetype QPointerEvent::pointCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpointerevent.html#pointCount
    """
    #  qsizetype QPointerEvent::pointCount() const
    return self.uglySide.call('ritual_ZNK13QPointerEvent10pointCountEv')

  def points(self) -> QList[QEventPoint]:
    """
    Calls Qt's 'const QList<QEventPoint> &QPointerEvent::points() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpointerevent.html#points

    Returns
    -------

    QList[QEventPoint]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<QEventPoint> &QPointerEvent::points() const
    address = self.uglySide.call('ritual_ZNK13QPointerEvent6pointsEv')
    from . import QEventPoint
    return QList[QEventPoint]._cuteOwning(address)

  def _needDevice(self) -> None:
    """
    Raises RuntimeError for an event that came from no device, as a program
    may make one: the device keeps who grabs its points, and Qt asks it
    without a look. Written by hand on 2026-12-23 (the ledger's P247).
    """
    if QPointerEvent.pointingDevice(self) is None:
      raise RuntimeError('This event came from no device, which would keep '
                         'who grabs its points')

  def allPointsGrabbed(self) -> bool:
    """
    Calls Qt's 'bool QPointerEvent::allPointsGrabbed() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpointerevent.html#allPointsGrabbed
    """
    #  bool QPointerEvent::allPointsGrabbed() const
    if QPointerEvent.pointingDevice(self) is None:
      return QPointerEvent.points(self).isEmpty()
    return self.uglySide.call(
        'ritual_ZNK13QPointerEvent16allPointsGrabbedEv',
    )

  def isBeginEvent(self) -> bool:
    """
    Calls Qt's 'bool QPointerEvent::isBeginEvent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpointerevent.html#isBeginEvent
    """
    #  bool QPointerEvent::isBeginEvent() const
    ritual = 'ritual_ZNK13QPointerEvent12isBeginEventEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QPointerEvent12isBeginEventEv'
    return self.uglySide.call(ritual)

  def isUpdateEvent(self) -> bool:
    """
    Calls Qt's 'bool QPointerEvent::isUpdateEvent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpointerevent.html#isUpdateEvent
    """
    #  bool QPointerEvent::isUpdateEvent() const
    ritual = 'ritual_ZNK13QPointerEvent13isUpdateEventEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QPointerEvent13isUpdateEventEv'
    return self.uglySide.call(ritual)

  def isEndEvent(self) -> bool:
    """
    Calls Qt's 'bool QPointerEvent::isEndEvent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpointerevent.html#isEndEvent
    """
    #  bool QPointerEvent::isEndEvent() const
    ritual = 'ritual_ZNK13QPointerEvent10isEndEventEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QPointerEvent10isEndEventEv'
    return self.uglySide.call(ritual)

  def allPointsAccepted(self) -> bool:
    """
    Calls Qt's 'bool QPointerEvent::allPointsAccepted() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpointerevent.html#allPointsAccepted
    """
    #  bool QPointerEvent::allPointsAccepted() const
    return self.uglySide.call(
        'ritual_ZNK13QPointerEvent17allPointsAcceptedEv',
    )

  @overload(QEventPoint)
  def exclusiveGrabber(self, point: QEventPoint) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QPointerEvent::exclusiveGrabber(const QEventPoint
    &point) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpointerevent.html#exclusiveGrabber

    Parameters
    ----------

    point : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QPointerEvent::exclusiveGrabber(const QEventPoint &point)
    #      const
    if QPointerEvent.pointingDevice(self) is None:
      return None
    address = self.uglySide.call(
        'ritual_ZNK13QPointerEvent16exclusiveGrabberERK11QEventPoint',
        self._valueOf(point),
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_points.SET
  def _setM_points(self, value: QList[QEventPoint]) -> None:
    """
    Writes Qt's data member 'QList<QEventPoint> QPointerEvent::m_points'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QEventPoint
    if isinstance(value, (list, tuple)):
      value = QList[QEventPoint](value)
    if not isinstance(value, QList[QEventPoint]):
      raise TypeException('m_points', value, QList[QEventPoint])
    #  writes the data member QList<QEventPoint> QPointerEvent::m_points
    self.uglySide.call(
        'ritual_set_13QPointerEvent8m_points', self._valueOf(value),
    )

  @overload(int)
  def setTimestamp(self, timestamp: int) -> None:
    """
    Calls Qt's 'void QPointerEvent::setTimestamp(quint64 timestamp)'.

    Qt's own words: https://doc.qt.io/qt-6/qpointerevent.html#setTimestamp

    Parameters
    ----------

    timestamp : int
      Passed on as it is.
    """
    #  void QPointerEvent::setTimestamp(quint64 timestamp)
    ritual = 'ritual_ZN13QPointerEvent12setTimestampEy'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QPointerEvent12setTimestampEy'
    self.uglySide.call(ritual, timestamp)

  @overload(bool)
  def setAccepted(self, accepted: bool) -> None:
    """
    Calls Qt's 'void QPointerEvent::setAccepted(bool accepted)'.

    Qt's own words: https://doc.qt.io/qt-6/qpointerevent.html#setAccepted

    Parameters
    ----------

    accepted : bool
      Passed on as it is.
    """
    #  void QPointerEvent::setAccepted(bool accepted)
    ritual = 'ritual_ZN13QPointerEvent11setAcceptedEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QPointerEvent11setAcceptedEb'
    self.uglySide.call(ritual, accepted)

  @overload(QEventPoint, QObject)
  @overload(QEventPoint, NoneType)
  def setExclusiveGrabber(
      self,
      point: QEventPoint,
      exclusiveGrabber: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void QPointerEvent::setExclusiveGrabber(const QEventPoint
    &point, QObject *exclusiveGrabber)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpointerevent.html#setExclusiveGrabber

    Parameters
    ----------

    point : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.

    exclusiveGrabber : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPointerEvent::setExclusiveGrabber(const QEventPoint &point,
    #      QObject *exclusiveGrabber)
    self._needDevice()
    self.uglySide.call(
        'ritual_ZN13QPointerEvent19setExclusiveGrabberERK11QEventPointP7QOb'
        'ject',
        self._valueOf(point), self._addressOf(exclusiveGrabber),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPointerEvent:
    """
    Gives a new QPointerEvent made by Qt's copy constructor: a C++
    QPointerEvent of its own, which Python owns, holding what this one holds.
    """
    return QPointerEvent(self)

  def __deepcopy__(self, memo: dict) -> QPointerEvent:
    """As '__copy__': C++ copies a QPointerEvent whole."""
    return QPointerEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QPointerEvent) -> None:
    """
    Calls Qt's 'QPointerEvent::QPointerEvent(const QPointerEvent &a0)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qpointerevent.html#QPointerEvent

    Parameters
    ----------

    a0 : QPointerEvent
      Passed on as a value: Qt reads the C++ QPointerEvent, which stays
      Python's own.
    """
    #  QPointerEvent::QPointerEvent(const QPointerEvent &a0)
    self._noteCreation(QPointerEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QPointerEventC1ERKS_', self._valueOf(a0),
    ))
    self._getUglySide()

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
      type: QEvent.Type,
      dev: Optional[QPointingDevice],
      modifiers: Qt.KeyboardModifiers = Qt.KeyboardModifiers.NoModifier,
      points: Optional[QList[QEventPoint]] = None,
  ) -> None:
    """
    Calls Qt's 'QPointerEvent::QPointerEvent(Type type, const QPointingDevice
    *dev, Qt::KeyboardModifiers modifiers, const QList<QEventPoint> &points)'
    at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qpointerevent.html#QPointerEvent

    Parameters
    ----------

    type : QEvent.Type
      Passed on as its number.

    dev : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.KeyboardModifiers.NoModifier.

    points : Optional[QList[QEventPoint]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QList[QEventPoint]()' is then passed on.
    """
    #  QPointerEvent::QPointerEvent(Type type, const QPointingDevice *dev,
    #      Qt::KeyboardModifiers modifiers, const QList<QEventPoint> &points)
    if points is None:
      from . import QEventPoint
      points = QList[QEventPoint]()
    self._noteCreation(QPointerEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN13QPointerEventC1EN6QEvent4TypeEPK15QPointingDevice6QFlag'
        'sIN2Qt16KeyboardModifierEERK5QListI11QEventPointE',
        type.value, self._addressOf(dev), modifiers.value,
        self._valueOf(points),
    ))
    self._getUglySide()

  @overload(QEvent.Type, QEvent.SinglePointEventTag, QInputDevice)
  @overload(QEvent.Type, QEvent.SinglePointEventTag, NoneType)
  @overload(
      QEvent.Type, QEvent.SinglePointEventTag, QInputDevice,
      Qt.KeyboardModifiers,
  )
  @overload(
      QEvent.Type, QEvent.SinglePointEventTag, NoneType,
      Qt.KeyboardModifiers,
  )
  def __init__(
      self,
      type: QEvent.Type,
      a1: QEvent.SinglePointEventTag,
      dev: Optional[QInputDevice],
      modifiers: Qt.KeyboardModifiers = Qt.KeyboardModifiers.NoModifier,
  ) -> None:
    """
    Calls Qt's 'QPointerEvent::QPointerEvent(Type type, SinglePointEventTag
    a1, const QInputDevice *dev, Qt::KeyboardModifiers modifiers)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qpointerevent.html#QPointerEvent

    Parameters
    ----------

    type : QEvent.Type
      Passed on as its number.

    a1 : QEvent.SinglePointEventTag
      Passed on as a value: Qt reads the C++ QEvent::SinglePointEventTag,
      which stays Python's own.

    dev : Optional[QInputDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.KeyboardModifiers.NoModifier.
    """
    #  QPointerEvent::QPointerEvent(Type type, SinglePointEventTag a1, const
    #      QInputDevice *dev, Qt::KeyboardModifiers modifiers)
    self._noteCreation(QPointerEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN13QPointerEventC1EN6QEvent4TypeENS0_19SinglePointEventTag'
        'EPK12QInputDevice6QFlagsIN2Qt16KeyboardModifierEE',
        type.value, self._valueOf(a1), self._addressOf(dev), modifiers.value,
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

  @overload(int)
  def point(self, i: int) -> Optional[QEventPoint]:
    """
    Calls Qt's 'QEventPoint &QPointerEvent::point(qsizetype i)'.

    Qt's own words: https://doc.qt.io/qt-6/qpointerevent.html#point

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    Optional[QEventPoint]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QEventPoint &QPointerEvent::point(qsizetype i)
    address = self.uglySide.call('ritual_ZN13QPointerEvent5pointEx', i)
    from . import QEventPoint
    return QEventPoint._cuteAt(address)

  @overload(int)
  def pointById(self, id: int) -> Optional[QEventPoint]:
    """
    Calls Qt's 'QEventPoint *QPointerEvent::pointById(int id)'.

    Qt's own words: https://doc.qt.io/qt-6/qpointerevent.html#pointById

    Parameters
    ----------

    id : int
      Passed on as it is.

    Returns
    -------

    Optional[QEventPoint]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QEventPoint *QPointerEvent::pointById(int id)
    address = self.uglySide.call('ritual_ZN13QPointerEvent9pointByIdEi', id)
    from . import QEventPoint
    return QEventPoint._cuteAt(address)

  @overload(QEventPoint)
  def clearPassiveGrabbers(self, point: QEventPoint) -> None:
    """
    Calls Qt's 'void QPointerEvent::clearPassiveGrabbers(const QEventPoint
    &point)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpointerevent.html#clearPassiveGrabbers

    Parameters
    ----------

    point : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.
    """
    #  void QPointerEvent::clearPassiveGrabbers(const QEventPoint &point)
    self._needDevice()
    self.uglySide.call(
        'ritual_ZN13QPointerEvent20clearPassiveGrabbersERK11QEventPoint',
        self._valueOf(point),
    )

  @overload(QEventPoint, QObject)
  @overload(QEventPoint, NoneType)
  def addPassiveGrabber(
      self,
      point: QEventPoint,
      grabber: Optional[QObject],
  ) -> bool:
    """
    Calls Qt's 'bool QPointerEvent::addPassiveGrabber(const QEventPoint
    &point, QObject *grabber)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpointerevent.html#addPassiveGrabber

    Parameters
    ----------

    point : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.

    grabber : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QPointerEvent::addPassiveGrabber(const QEventPoint &point,
    #      QObject *grabber)
    self._needDevice()
    return self.uglySide.call(
        'ritual_ZN13QPointerEvent17addPassiveGrabberERK11QEventPointP7QObje'
        'ct',
        self._valueOf(point), self._addressOf(grabber),
    )

  @overload(QEventPoint, QObject)
  @overload(QEventPoint, NoneType)
  def removePassiveGrabber(
      self,
      point: QEventPoint,
      grabber: Optional[QObject],
  ) -> bool:
    """
    Calls Qt's 'bool QPointerEvent::removePassiveGrabber(const QEventPoint
    &point, QObject *grabber)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpointerevent.html#removePassiveGrabber

    Parameters
    ----------

    point : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.

    grabber : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QPointerEvent::removePassiveGrabber(const QEventPoint &point,
    #      QObject *grabber)
    self._needDevice()
    return self.uglySide.call(
        'ritual_ZN13QPointerEvent20removePassiveGrabberERK11QEventPointP7QO'
        'bject',
        self._valueOf(point), self._addressOf(grabber),
    )

  @overload(QEventPoint)
  def passiveGrabbers(self, point: QEventPoint) -> QList[QObject]:
    """
    Gives the objects that grab a point of the event passively, as Qt's
    'QList<QPointer<QObject>> QPointerEvent::passiveGrabbers(const
    QEventPoint &point) const'. Written by hand, on the hand ritual
    'ritual_cute_pointer_event_passive_grabbers': in Python every name
    already is what a QPointer is in C++, so the ritual reads each QPointer
    for the object it points to and gives a QList<QObject *>.

    Qt's own words:
    https://doc.qt.io/qt-6/qpointerevent.html#passiveGrabbers

    Parameters
    ----------

    point : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.

    Returns
    -------

    QList[QObject]
      A new cute list, which Python owns, of the cute object of each
      grabber, as it is when the call returns; None in the place of one
      whose object was gone.
    """
    from ..QtCore import QObject
    #  QList<QPointer<QObject>> QPointerEvent::passiveGrabbers(const
    #      QEventPoint &point) const
    if QPointerEvent.pointingDevice(self) is None:
      return QList[QObject]()
    address = self.uglySide.call(
        'ritual_cute_pointer_event_passive_grabbers', self._valueOf(point))
    return QList[QObject]._cuteOwning(address)
