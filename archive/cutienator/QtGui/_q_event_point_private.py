"""
QEventPointPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qeventpoint_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QEventPointPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QSharedData
from . import QEventPoint

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF
  from . import QPointingDevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']
  QPointingDevice = WAIT['QPointingDevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QEventPointPrivate(QSharedData):
  """
  The cute side of Qt's QEventPointPrivate: a plain Python object standing in
  front of one C++ QEventPointPrivate.

  It is built on the cute 'QSharedData', as Qt's QEventPointPrivate is built
  on Qt's QSharedData, and has everything that class has.

  C++ hands a QEventPointPrivate around as a copy, so every C++
  QEventPointPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QEventPointPrivate that has a ritual and that Python
  can call so far, 1 name in all: '__eq__'. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QEventPointPrivate that
  Python can read are attributes, 20 in all: 'device', 'window', 'target',
  'pos', 'scenePos', 'globalPos', 'globalPressPos', 'globalGrabPos',
  'globalLastPos', 'pressure', 'rotation', 'ellipseDiameters', 'velocity',
  'timestamp', 'lastTimestamp', 'pressTimestamp', 'uniqueId', 'pointId',
  'state', 'accept'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QEventPointPrivate::~QEventPointPrivate()': the destructor: Python
    removes its C++ QEventPointPrivate by it, and has no other use for it.
  - Qt's 'writes the data member QPointer<QWindow>
    QEventPointPrivate::window': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member QPointer<QObject>
    QEventPointPrivate::target': a data member of a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ QEventPointPrivate is created at the first use, not by
    'QEventPointPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QEventPointPrivate back gives a copy the ritual made
    for Python, in a new cute QEventPointPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QEventPointPrivate'

  #  Qt's '~QEventPointPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QEventPointPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QEventPointPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QEventPointPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  device = Field()
  window = Field()
  target = Field()
  pos = Field()
  scenePos = Field()
  globalPos = Field()
  globalPressPos = Field()
  globalGrabPos = Field()
  globalLastPos = Field()
  pressure = Field()
  rotation = Field()
  ellipseDiameters = Field()
  velocity = Field()
  timestamp = Field()
  lastTimestamp = Field()
  pressTimestamp = Field()
  uniqueId = Field()
  pointId = Field()
  state = Field()
  accept = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @device.GET
  def _getDevice(self) -> Optional[QPointingDevice]:
    """
    Reads Qt's data member 'const QPointingDevice *
    QEventPointPrivate::device'.
    """
    #  reads the data member const QPointingDevice *
    #      QEventPointPrivate::device
    address = self.uglySide.call('ritual_get_18QEventPointPrivate6device')
    from . import QPointingDevice
    return QPointingDevice._cuteAt(address)

  @window.GET
  def _getWindow(self) -> Optional[QWindow]:
    """
    Reads Qt's data member 'QPointer<QWindow> QEventPointPrivate::window'.
    """
    #  reads the data member QPointer<QWindow> QEventPointPrivate::window
    address = self.uglySide.call('ritual_get_18QEventPointPrivate6window')
    from . import QWindow
    return QWindow._cuteAt(address)

  @target.GET
  def _getTarget(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QPointer<QObject> QEventPointPrivate::target'.
    """
    #  reads the data member QPointer<QObject> QEventPointPrivate::target
    address = self.uglySide.call('ritual_get_18QEventPointPrivate6target')
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @pos.GET
  def _getPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QEventPointPrivate::pos' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QEventPointPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF QEventPointPrivate::pos
    address = self.uglySide.call('ritual_get_18QEventPointPrivate3pos')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @scenePos.GET
  def _getScenePos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QEventPointPrivate::scenePos' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QEventPointPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF QEventPointPrivate::scenePos
    address = self.uglySide.call('ritual_get_18QEventPointPrivate8scenePos')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @globalPos.GET
  def _getGlobalPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QEventPointPrivate::globalPos' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QEventPointPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF QEventPointPrivate::globalPos
    address = self.uglySide.call('ritual_get_18QEventPointPrivate9globalPos')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @globalPressPos.GET
  def _getGlobalPressPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QEventPointPrivate::globalPressPos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QEventPointPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QEventPointPrivate::globalPressPos
    address = self.uglySide.call(
        'ritual_get_18QEventPointPrivate14globalPressPos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @globalGrabPos.GET
  def _getGlobalGrabPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QEventPointPrivate::globalGrabPos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QEventPointPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QEventPointPrivate::globalGrabPos
    address = self.uglySide.call(
        'ritual_get_18QEventPointPrivate13globalGrabPos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @globalLastPos.GET
  def _getGlobalLastPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QEventPointPrivate::globalLastPos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QEventPointPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QEventPointPrivate::globalLastPos
    address = self.uglySide.call(
        'ritual_get_18QEventPointPrivate13globalLastPos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @pressure.GET
  def _getPressure(self) -> float:
    """
    Reads Qt's data member 'qreal QEventPointPrivate::pressure'.
    """
    #  reads the data member qreal QEventPointPrivate::pressure
    return self.uglySide.call('ritual_get_18QEventPointPrivate8pressure')

  @rotation.GET
  def _getRotation(self) -> float:
    """
    Reads Qt's data member 'qreal QEventPointPrivate::rotation'.
    """
    #  reads the data member qreal QEventPointPrivate::rotation
    return self.uglySide.call('ritual_get_18QEventPointPrivate8rotation')

  @ellipseDiameters.GET
  def _getEllipseDiameters(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF QEventPointPrivate::ellipseDiameters' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QEventPointPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSizeF QEventPointPrivate::ellipseDiameters
    address = self.uglySide.call(
        'ritual_get_18QEventPointPrivate16ellipseDiameters',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @velocity.GET
  def _getVelocity(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D QEventPointPrivate::velocity' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QEventPointPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector2D QEventPointPrivate::velocity
    address = self.uglySide.call('ritual_get_18QEventPointPrivate8velocity')
    from . import QVector2D
    return QVector2D._cuteInside(address, self)

  @timestamp.GET
  def _getTimestamp(self) -> int:
    """
    Reads Qt's data member 'ulong QEventPointPrivate::timestamp'.
    """
    #  reads the data member ulong QEventPointPrivate::timestamp
    return self.uglySide.call('ritual_get_18QEventPointPrivate9timestamp')

  @lastTimestamp.GET
  def _getLastTimestamp(self) -> int:
    """
    Reads Qt's data member 'ulong QEventPointPrivate::lastTimestamp'.
    """
    #  reads the data member ulong QEventPointPrivate::lastTimestamp
    return self.uglySide.call(
        'ritual_get_18QEventPointPrivate13lastTimestamp',
    )

  @pressTimestamp.GET
  def _getPressTimestamp(self) -> int:
    """
    Reads Qt's data member 'ulong QEventPointPrivate::pressTimestamp'.
    """
    #  reads the data member ulong QEventPointPrivate::pressTimestamp
    return self.uglySide.call(
        'ritual_get_18QEventPointPrivate14pressTimestamp',
    )

  @uniqueId.GET
  def _getUniqueId(self) -> QPointingDeviceUniqueId:
    """
    Reads Qt's data member 'QPointingDeviceUniqueId
    QEventPointPrivate::uniqueId' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QEventPointPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPointingDeviceUniqueId
    #      QEventPointPrivate::uniqueId
    address = self.uglySide.call('ritual_get_18QEventPointPrivate8uniqueId')
    from . import QPointingDeviceUniqueId
    return QPointingDeviceUniqueId._cuteInside(address, self)

  @pointId.GET
  def _getPointId(self) -> int:
    """
    Reads Qt's data member 'int QEventPointPrivate::pointId'.
    """
    #  reads the data member int QEventPointPrivate::pointId
    return self.uglySide.call('ritual_get_18QEventPointPrivate7pointId')

  @state.GET
  def _getState(self) -> QEventPoint.State:
    """
    Reads Qt's data member 'QEventPoint::State QEventPointPrivate::state'.
    """
    #  reads the data member QEventPoint::State QEventPointPrivate::state
    return QEventPoint.State(self.uglySide.call(
        'ritual_get_18QEventPointPrivate5state',
    ))

  @accept.GET
  def _getAccept(self) -> bool:
    """
    Reads Qt's data member 'bool QEventPointPrivate::accept'.
    """
    #  reads the data member bool QEventPointPrivate::accept
    return self.uglySide.call('ritual_get_18QEventPointPrivate6accept')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @device.SET
  def _setDevice(self, value: QPointingDevice) -> None:
    """
    Writes Qt's data member 'const QPointingDevice *
    QEventPointPrivate::device'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QPointingDevice
    if not isinstance(value, (QPointingDevice, NoneType)):
      raise TypeException('device', value, QPointingDevice, NoneType)
    #  writes the data member const QPointingDevice *
    #      QEventPointPrivate::device
    self.uglySide.call(
        'ritual_set_18QEventPointPrivate6device', self._addressOf(value),
    )

  @pos.SET
  def _setPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QEventPointPrivate::pos'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('pos', value, QPointF)
    #  writes the data member QPointF QEventPointPrivate::pos
    self.uglySide.call(
        'ritual_set_18QEventPointPrivate3pos',
        self._valueOf(value, 'QPointF'),
    )

  @scenePos.SET
  def _setScenePos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QEventPointPrivate::scenePos'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('scenePos', value, QPointF)
    #  writes the data member QPointF QEventPointPrivate::scenePos
    self.uglySide.call(
        'ritual_set_18QEventPointPrivate8scenePos',
        self._valueOf(value, 'QPointF'),
    )

  @globalPos.SET
  def _setGlobalPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QEventPointPrivate::globalPos'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('globalPos', value, QPointF)
    #  writes the data member QPointF QEventPointPrivate::globalPos
    self.uglySide.call(
        'ritual_set_18QEventPointPrivate9globalPos',
        self._valueOf(value, 'QPointF'),
    )

  @globalPressPos.SET
  def _setGlobalPressPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QEventPointPrivate::globalPressPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('globalPressPos', value, QPointF)
    #  writes the data member QPointF QEventPointPrivate::globalPressPos
    self.uglySide.call(
        'ritual_set_18QEventPointPrivate14globalPressPos',
        self._valueOf(value, 'QPointF'),
    )

  @globalGrabPos.SET
  def _setGlobalGrabPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QEventPointPrivate::globalGrabPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('globalGrabPos', value, QPointF)
    #  writes the data member QPointF QEventPointPrivate::globalGrabPos
    self.uglySide.call(
        'ritual_set_18QEventPointPrivate13globalGrabPos',
        self._valueOf(value, 'QPointF'),
    )

  @globalLastPos.SET
  def _setGlobalLastPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QEventPointPrivate::globalLastPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('globalLastPos', value, QPointF)
    #  writes the data member QPointF QEventPointPrivate::globalLastPos
    self.uglySide.call(
        'ritual_set_18QEventPointPrivate13globalLastPos',
        self._valueOf(value, 'QPointF'),
    )

  @pressure.SET
  def _setPressure(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QEventPointPrivate::pressure'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('pressure', value, int, float)
    #  writes the data member qreal QEventPointPrivate::pressure
    self.uglySide.call('ritual_set_18QEventPointPrivate8pressure', value)

  @rotation.SET
  def _setRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QEventPointPrivate::rotation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('rotation', value, int, float)
    #  writes the data member qreal QEventPointPrivate::rotation
    self.uglySide.call('ritual_set_18QEventPointPrivate8rotation', value)

  @ellipseDiameters.SET
  def _setEllipseDiameters(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF QEventPointPrivate::ellipseDiameters'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('ellipseDiameters', value, QSizeF)
    #  writes the data member QSizeF QEventPointPrivate::ellipseDiameters
    self.uglySide.call(
        'ritual_set_18QEventPointPrivate16ellipseDiameters',
        self._valueOf(value),
    )

  @velocity.SET
  def _setVelocity(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D QEventPointPrivate::velocity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('velocity', value, QVector2D)
    #  writes the data member QVector2D QEventPointPrivate::velocity
    self.uglySide.call(
        'ritual_set_18QEventPointPrivate8velocity', self._valueOf(value),
    )

  @timestamp.SET
  def _setTimestamp(self, value: int) -> None:
    """
    Writes Qt's data member 'ulong QEventPointPrivate::timestamp'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('timestamp', value, int)
    #  writes the data member ulong QEventPointPrivate::timestamp
    self.uglySide.call('ritual_set_18QEventPointPrivate9timestamp', value)

  @lastTimestamp.SET
  def _setLastTimestamp(self, value: int) -> None:
    """
    Writes Qt's data member 'ulong QEventPointPrivate::lastTimestamp'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastTimestamp', value, int)
    #  writes the data member ulong QEventPointPrivate::lastTimestamp
    self.uglySide.call(
        'ritual_set_18QEventPointPrivate13lastTimestamp', value,
    )

  @pressTimestamp.SET
  def _setPressTimestamp(self, value: int) -> None:
    """
    Writes Qt's data member 'ulong QEventPointPrivate::pressTimestamp'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pressTimestamp', value, int)
    #  writes the data member ulong QEventPointPrivate::pressTimestamp
    self.uglySide.call(
        'ritual_set_18QEventPointPrivate14pressTimestamp', value,
    )

  @uniqueId.SET
  def _setUniqueId(self, value: QPointingDeviceUniqueId) -> None:
    """
    Writes Qt's data member 'QPointingDeviceUniqueId
    QEventPointPrivate::uniqueId'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QPointingDeviceUniqueId
    if not isinstance(value, QPointingDeviceUniqueId):
      raise TypeException('uniqueId', value, QPointingDeviceUniqueId)
    #  writes the data member QPointingDeviceUniqueId
    #      QEventPointPrivate::uniqueId
    self.uglySide.call(
        'ritual_set_18QEventPointPrivate8uniqueId', self._valueOf(value),
    )

  @pointId.SET
  def _setPointId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QEventPointPrivate::pointId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pointId', value, int)
    #  writes the data member int QEventPointPrivate::pointId
    self.uglySide.call('ritual_set_18QEventPointPrivate7pointId', value)

  @state.SET
  def _setState(self, value: QEventPoint.State) -> None:
    """
    Writes Qt's data member 'QEventPoint::State QEventPointPrivate::state'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QEventPoint.State):
      raise TypeException('state', value, QEventPoint.State)
    #  writes the data member QEventPoint::State QEventPointPrivate::state
    self.uglySide.call('ritual_set_18QEventPointPrivate5state', value.value)

  @accept.SET
  def _setAccept(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QEventPointPrivate::accept'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('accept', value, bool)
    #  writes the data member bool QEventPointPrivate::accept
    self.uglySide.call('ritual_set_18QEventPointPrivate6accept', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QEventPointPrivate:
    """
    Gives a new QEventPointPrivate made by Qt's copy constructor: a C++
    QEventPointPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QEventPointPrivate(self)

  def __deepcopy__(self, memo: dict) -> QEventPointPrivate:
    """As '__copy__': C++ copies a QEventPointPrivate whole."""
    return QEventPointPrivate(self)

  @overload(THIS)
  def __eq__(self, other: QEventPointPrivate) -> bool:
    """
    Calls Qt's 'bool QEventPointPrivate::operator==(const QEventPointPrivate
    &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qeventpointprivate.html#operator==

    Parameters
    ----------

    other : QEventPointPrivate
      Passed on as a value: Qt reads the C++ QEventPointPrivate, which stays
      Python's own.
    """
    #  bool QEventPointPrivate::operator==(const QEventPointPrivate &other)
    #      const
    return self.uglySide.call(
        'ritual_ZNK18QEventPointPrivateeqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, QPointingDevice)
  @overload(int, NoneType)
  def __init__(self, id: int, device: Optional[QPointingDevice]) -> None:
    """
    Notes what was given, for Qt's
    'QEventPointPrivate::QEventPointPrivate(int id, const QPointingDevice
    *device)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventpointprivate.html#QEventPointPrivate

    Parameters
    ----------

    id : int
      Passed on as it is.

    device : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QEventPointPrivate::QEventPointPrivate(int id, const QPointingDevice
    #      *device)
    self._noteCreation(QEventPointPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QEventPointPrivateC1EiPK15QPointingDevice',
        id, self._addressOf(device),
    ))

  @overload(int, QEventPoint.State, QPointF, QPointF)
  def __init__(
      self,
      pointId: int,
      state: QEventPoint.State,
      scenePosition: QPointF,
      globalPosition: QPointF,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QEventPointPrivate::QEventPointPrivate(int pointId, QEventPoint::State
    state, const QPointF &scenePosition, const QPointF &globalPosition)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventpointprivate.html#QEventPointPrivate

    Parameters
    ----------

    pointId : int
      Passed on as it is.

    state : QEventPoint.State
      Passed on as its number.

    scenePosition : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    globalPosition : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  QEventPointPrivate::QEventPointPrivate(int pointId, QEventPoint::State
    #      state, const QPointF &scenePosition, const QPointF
    #      &globalPosition)
    self._noteCreation(QEventPointPrivate, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QEventPointPrivateC1EiN11QEventPoint5StateERK7QPointFS4'
        '_',
        pointId, state.value, self._valueOf(scenePosition, 'QPointF'),
        self._valueOf(globalPosition, 'QPointF'),
    ))

  @overload(THIS)
  def __init__(self, other: QEventPointPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QEventPointPrivate::QEventPointPrivate(const QEventPointPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventpointprivate.html#QEventPointPrivate

    Parameters
    ----------

    other : QEventPointPrivate
      Passed on as a value: Qt reads the C++ QEventPointPrivate, which stays
      Python's own.
    """
    #  QEventPointPrivate::QEventPointPrivate(const QEventPointPrivate
    #      &other)
    self._noteCreation(QEventPointPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QEventPointPrivateC1ERKS_',
        self._valueOf(other),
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
