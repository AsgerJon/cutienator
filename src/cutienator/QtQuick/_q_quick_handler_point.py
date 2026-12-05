"""
QQuickHandlerPoint binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickhandlerpoint_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickHandlerPoint to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF, QSizeF
  from ..QtGui import QEventPoint, QPointerEvent, QPointingDevice
  from ..QtGui import QPointingDeviceUniqueId, QVector2D
  from . import QQuickItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEventPoint = WAIT['QEventPoint']
  QPointerEvent = WAIT['QPointerEvent']
  QQuickItem = WAIT['QQuickItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickHandlerPoint(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickHandlerPoint: a plain Python object standing in
  front of one C++ QQuickHandlerPoint.

  C++ hands a QQuickHandlerPoint around as a copy, so every C++
  QQuickHandlerPoint behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickHandlerPoint that has a ritual and that Python
  can call so far, 16 names in all: 'id', 'pressedButtons', 'modifiers',
  'pressPosition', 'scenePressPosition', 'sceneGrabPosition', 'position',
  'scenePosition', 'velocity', 'rotation', 'pressure', 'ellipseDiameters',
  'uniqueId', 'device', 'localize', 'reset'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QQuickHandlerPoint that
  Python can read are attributes, 14 in all: 'm_id', 'm_device',
  'm_uniqueId', 'm_pressedButtons', 'm_pressedModifiers', 'm_position',
  'm_scenePosition', 'm_pressPosition', 'm_scenePressPosition',
  'm_sceneGrabPosition', 'm_velocity', 'm_rotation', 'm_pressure',
  'm_ellipseDiameters'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQuickHandlerPoint::qt_qmlMarker_anonymous()': one of Qt's own
    inner workings.
  - Qt's 'QQuickHandlerPoint::~QQuickHandlerPoint()': the destructor: Python
    removes its C++ QQuickHandlerPoint by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 25 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQuickHandlerPoint is created at the first use, not by
    'QQuickHandlerPoint(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickHandlerPoint back gives a copy the ritual made
    for Python, in a new cute QQuickHandlerPoint.
  """

  #  The enums Qt writes inside QQuickHandlerPoint, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQuickHandlerPoint::QmlIsAnonymous' of Qt, with the 1 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    yes = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickHandlerPoint'

  #  Qt's '~QQuickHandlerPoint()'. Naming it makes this a value class: Python
  #  owns every C++ QQuickHandlerPoint behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QQuickHandlerPointD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickHandlerPoint, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_id = Field()
  m_device = Field()
  m_uniqueId = Field()
  m_pressedButtons = Field()
  m_pressedModifiers = Field()
  m_position = Field()
  m_scenePosition = Field()
  m_pressPosition = Field()
  m_scenePressPosition = Field()
  m_sceneGrabPosition = Field()
  m_velocity = Field()
  m_rotation = Field()
  m_pressure = Field()
  m_ellipseDiameters = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_id.GET
  def _getM_id(self) -> int:
    """
    Reads Qt's data member 'int QQuickHandlerPoint::m_id'.
    """
    #  reads the data member int QQuickHandlerPoint::m_id
    return self.uglySide.call('ritual_get_18QQuickHandlerPoint4m_id')

  @m_device.GET
  def _getM_device(self) -> Optional[QPointingDevice]:
    """
    Reads Qt's data member 'const QPointingDevice *
    QQuickHandlerPoint::m_device'.
    """
    #  reads the data member const QPointingDevice *
    #      QQuickHandlerPoint::m_device
    address = self.uglySide.call('ritual_get_18QQuickHandlerPoint8m_device')
    from ..QtGui import QPointingDevice
    return QPointingDevice._cuteAt(address)

  @m_uniqueId.GET
  def _getM_uniqueId(self) -> QPointingDeviceUniqueId:
    """
    Reads Qt's data member 'QPointingDeviceUniqueId
    QQuickHandlerPoint::m_uniqueId' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickHandlerPoint. It keeps this object alive while it is held.
    """
    #  reads the data member QPointingDeviceUniqueId
    #      QQuickHandlerPoint::m_uniqueId
    address = self.uglySide.call(
        'ritual_get_18QQuickHandlerPoint10m_uniqueId',
    )
    from ..QtGui import QPointingDeviceUniqueId
    return QPointingDeviceUniqueId._cuteInside(address, self)

  @m_pressedButtons.GET
  def _getM_pressedButtons(self) -> Qt.MouseButtons:
    """
    Reads Qt's data member 'Qt::MouseButtons
    QQuickHandlerPoint::m_pressedButtons'.
    """
    #  reads the data member Qt::MouseButtons
    #      QQuickHandlerPoint::m_pressedButtons
    return Qt.MouseButtons(self.uglySide.call(
        'ritual_get_18QQuickHandlerPoint16m_pressedButtons',
    ))

  @m_pressedModifiers.GET
  def _getM_pressedModifiers(self) -> Qt.KeyboardModifiers:
    """
    Reads Qt's data member 'Qt::KeyboardModifiers
    QQuickHandlerPoint::m_pressedModifiers'.
    """
    #  reads the data member Qt::KeyboardModifiers
    #      QQuickHandlerPoint::m_pressedModifiers
    return Qt.KeyboardModifiers(self.uglySide.call(
        'ritual_get_18QQuickHandlerPoint18m_pressedModifiers',
    ))

  @m_position.GET
  def _getM_position(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickHandlerPoint::m_position' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickHandlerPoint. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF QQuickHandlerPoint::m_position
    address = self.uglySide.call(
        'ritual_get_18QQuickHandlerPoint10m_position',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_scenePosition.GET
  def _getM_scenePosition(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickHandlerPoint::m_scenePosition' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickHandlerPoint. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QQuickHandlerPoint::m_scenePosition
    address = self.uglySide.call(
        'ritual_get_18QQuickHandlerPoint15m_scenePosition',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_pressPosition.GET
  def _getM_pressPosition(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickHandlerPoint::m_pressPosition' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickHandlerPoint. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QQuickHandlerPoint::m_pressPosition
    address = self.uglySide.call(
        'ritual_get_18QQuickHandlerPoint15m_pressPosition',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_scenePressPosition.GET
  def _getM_scenePressPosition(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickHandlerPoint::m_scenePressPosition'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickHandlerPoint. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QQuickHandlerPoint::m_scenePressPosition
    address = self.uglySide.call(
        'ritual_get_18QQuickHandlerPoint20m_scenePressPosition',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_sceneGrabPosition.GET
  def _getM_sceneGrabPosition(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickHandlerPoint::m_sceneGrabPosition'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickHandlerPoint. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QQuickHandlerPoint::m_sceneGrabPosition
    address = self.uglySide.call(
        'ritual_get_18QQuickHandlerPoint19m_sceneGrabPosition',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_velocity.GET
  def _getM_velocity(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D QQuickHandlerPoint::m_velocity' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickHandlerPoint. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector2D QQuickHandlerPoint::m_velocity
    address = self.uglySide.call(
        'ritual_get_18QQuickHandlerPoint10m_velocity',
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  @m_rotation.GET
  def _getM_rotation(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickHandlerPoint::m_rotation'.
    """
    #  reads the data member qreal QQuickHandlerPoint::m_rotation
    return self.uglySide.call('ritual_get_18QQuickHandlerPoint10m_rotation')

  @m_pressure.GET
  def _getM_pressure(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickHandlerPoint::m_pressure'.
    """
    #  reads the data member qreal QQuickHandlerPoint::m_pressure
    return self.uglySide.call('ritual_get_18QQuickHandlerPoint10m_pressure')

  @m_ellipseDiameters.GET
  def _getM_ellipseDiameters(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF QQuickHandlerPoint::m_ellipseDiameters' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickHandlerPoint. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSizeF QQuickHandlerPoint::m_ellipseDiameters
    address = self.uglySide.call(
        'ritual_get_18QQuickHandlerPoint18m_ellipseDiameters',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  def id(self) -> int:
    """
    Calls Qt's 'int QQuickHandlerPoint::id() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickhandlerpoint.html#id
    """
    #  int QQuickHandlerPoint::id() const
    return self.uglySide.call('ritual_ZNK18QQuickHandlerPoint2idEv')

  def pressedButtons(self) -> Qt.MouseButtons:
    """
    Calls Qt's 'Qt::MouseButtons QQuickHandlerPoint::pressedButtons() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickhandlerpoint.html#pressedButtons

    Returns
    -------

    Qt.MouseButtons
      The value standing for the combination Qt gave back.
    """
    #  Qt::MouseButtons QQuickHandlerPoint::pressedButtons() const
    return Qt.MouseButtons(self.uglySide.call(
        'ritual_ZNK18QQuickHandlerPoint14pressedButtonsEv',
    ))

  def modifiers(self) -> Qt.KeyboardModifiers:
    """
    Calls Qt's 'Qt::KeyboardModifiers QQuickHandlerPoint::modifiers() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickhandlerpoint.html#modifiers

    Returns
    -------

    Qt.KeyboardModifiers
      The value standing for the combination Qt gave back.
    """
    #  Qt::KeyboardModifiers QQuickHandlerPoint::modifiers() const
    return Qt.KeyboardModifiers(self.uglySide.call(
        'ritual_ZNK18QQuickHandlerPoint9modifiersEv',
    ))

  def pressPosition(self) -> QPointF:
    """
    Calls Qt's 'QPointF QQuickHandlerPoint::pressPosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickhandlerpoint.html#pressPosition

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QQuickHandlerPoint::pressPosition() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuickHandlerPoint13pressPositionEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def scenePressPosition(self) -> QPointF:
    """
    Calls Qt's 'QPointF QQuickHandlerPoint::scenePressPosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickhandlerpoint.html#scenePressPosition

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QQuickHandlerPoint::scenePressPosition() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuickHandlerPoint18scenePressPositionEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def sceneGrabPosition(self) -> QPointF:
    """
    Calls Qt's 'QPointF QQuickHandlerPoint::sceneGrabPosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickhandlerpoint.html#sceneGrabPosition

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QQuickHandlerPoint::sceneGrabPosition() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuickHandlerPoint17sceneGrabPositionEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def position(self) -> QPointF:
    """
    Calls Qt's 'QPointF QQuickHandlerPoint::position() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickhandlerpoint.html#position

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QQuickHandlerPoint::position() const
    address = self.uglySide.call('ritual_ZNK18QQuickHandlerPoint8positionEv')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def scenePosition(self) -> QPointF:
    """
    Calls Qt's 'QPointF QQuickHandlerPoint::scenePosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickhandlerpoint.html#scenePosition

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QQuickHandlerPoint::scenePosition() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuickHandlerPoint13scenePositionEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def velocity(self) -> QVector2D:
    """
    Calls Qt's 'QVector2D QQuickHandlerPoint::velocity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickhandlerpoint.html#velocity

    Returns
    -------

    QVector2D
      A new cute QVector2D around the copy Qt gave back. Python owns it.
    """
    #  QVector2D QQuickHandlerPoint::velocity() const
    address = self.uglySide.call('ritual_ZNK18QQuickHandlerPoint8velocityEv')
    from ..QtGui import QVector2D
    return QVector2D._cuteOwning(address)

  def rotation(self) -> float:
    """
    Calls Qt's 'qreal QQuickHandlerPoint::rotation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickhandlerpoint.html#rotation
    """
    #  qreal QQuickHandlerPoint::rotation() const
    return self.uglySide.call('ritual_ZNK18QQuickHandlerPoint8rotationEv')

  def pressure(self) -> float:
    """
    Calls Qt's 'qreal QQuickHandlerPoint::pressure() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickhandlerpoint.html#pressure
    """
    #  qreal QQuickHandlerPoint::pressure() const
    return self.uglySide.call('ritual_ZNK18QQuickHandlerPoint8pressureEv')

  def ellipseDiameters(self) -> QSizeF:
    """
    Calls Qt's 'QSizeF QQuickHandlerPoint::ellipseDiameters() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickhandlerpoint.html#ellipseDiameters

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QQuickHandlerPoint::ellipseDiameters() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuickHandlerPoint16ellipseDiametersEv',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  def uniqueId(self) -> QPointingDeviceUniqueId:
    """
    Calls Qt's 'QPointingDeviceUniqueId QQuickHandlerPoint::uniqueId()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickhandlerpoint.html#uniqueId

    Returns
    -------

    QPointingDeviceUniqueId
      A new cute QPointingDeviceUniqueId around the copy Qt gave back. Python
      owns it.
    """
    #  QPointingDeviceUniqueId QQuickHandlerPoint::uniqueId() const
    address = self.uglySide.call('ritual_ZNK18QQuickHandlerPoint8uniqueIdEv')
    from ..QtGui import QPointingDeviceUniqueId
    return QPointingDeviceUniqueId._cuteOwning(address)

  def device(self) -> Optional[QPointingDevice]:
    """
    Calls Qt's 'QPointingDevice *QQuickHandlerPoint::device() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickhandlerpoint.html#device

    Returns
    -------

    Optional[QPointingDevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPointingDevice *QQuickHandlerPoint::device() const
    address = self.uglySide.call('ritual_ZNK18QQuickHandlerPoint6deviceEv')
    from ..QtGui import QPointingDevice
    return QPointingDevice._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_id.SET
  def _setM_id(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickHandlerPoint::m_id'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_id', value, int)
    #  writes the data member int QQuickHandlerPoint::m_id
    self.uglySide.call('ritual_set_18QQuickHandlerPoint4m_id', value)

  @m_device.SET
  def _setM_device(self, value: QPointingDevice) -> None:
    """
    Writes Qt's data member 'const QPointingDevice *
    QQuickHandlerPoint::m_device'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QPointingDevice
    if not isinstance(value, (QPointingDevice, NoneType)):
      raise TypeException('m_device', value, QPointingDevice, NoneType)
    #  writes the data member const QPointingDevice *
    #      QQuickHandlerPoint::m_device
    self.uglySide.call(
        'ritual_set_18QQuickHandlerPoint8m_device', self._addressOf(value),
    )

  @m_uniqueId.SET
  def _setM_uniqueId(self, value: QPointingDeviceUniqueId) -> None:
    """
    Writes Qt's data member 'QPointingDeviceUniqueId
    QQuickHandlerPoint::m_uniqueId'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QPointingDeviceUniqueId
    if not isinstance(value, QPointingDeviceUniqueId):
      raise TypeException('m_uniqueId', value, QPointingDeviceUniqueId)
    #  writes the data member QPointingDeviceUniqueId
    #      QQuickHandlerPoint::m_uniqueId
    self.uglySide.call(
        'ritual_set_18QQuickHandlerPoint10m_uniqueId', self._valueOf(value),
    )

  @m_pressedButtons.SET
  def _setM_pressedButtons(self, value: Qt.MouseButtons) -> None:
    """
    Writes Qt's data member 'Qt::MouseButtons
    QQuickHandlerPoint::m_pressedButtons'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.MouseButtons):
      raise TypeException('m_pressedButtons', value, Qt.MouseButtons)
    #  writes the data member Qt::MouseButtons
    #      QQuickHandlerPoint::m_pressedButtons
    self.uglySide.call(
        'ritual_set_18QQuickHandlerPoint16m_pressedButtons', value.value,
    )

  @m_pressedModifiers.SET
  def _setM_pressedModifiers(self, value: Qt.KeyboardModifiers) -> None:
    """
    Writes Qt's data member 'Qt::KeyboardModifiers
    QQuickHandlerPoint::m_pressedModifiers'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.KeyboardModifiers):
      raise TypeException('m_pressedModifiers', value, Qt.KeyboardModifiers)
    #  writes the data member Qt::KeyboardModifiers
    #      QQuickHandlerPoint::m_pressedModifiers
    self.uglySide.call(
        'ritual_set_18QQuickHandlerPoint18m_pressedModifiers', value.value,
    )

  @m_position.SET
  def _setM_position(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickHandlerPoint::m_position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_position', value, QPointF)
    #  writes the data member QPointF QQuickHandlerPoint::m_position
    self.uglySide.call(
        'ritual_set_18QQuickHandlerPoint10m_position',
        self._valueOf(value, 'QPointF'),
    )

  @m_scenePosition.SET
  def _setM_scenePosition(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickHandlerPoint::m_scenePosition'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_scenePosition', value, QPointF)
    #  writes the data member QPointF QQuickHandlerPoint::m_scenePosition
    self.uglySide.call(
        'ritual_set_18QQuickHandlerPoint15m_scenePosition',
        self._valueOf(value, 'QPointF'),
    )

  @m_pressPosition.SET
  def _setM_pressPosition(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickHandlerPoint::m_pressPosition'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_pressPosition', value, QPointF)
    #  writes the data member QPointF QQuickHandlerPoint::m_pressPosition
    self.uglySide.call(
        'ritual_set_18QQuickHandlerPoint15m_pressPosition',
        self._valueOf(value, 'QPointF'),
    )

  @m_scenePressPosition.SET
  def _setM_scenePressPosition(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QQuickHandlerPoint::m_scenePressPosition'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_scenePressPosition', value, QPointF)
    #  writes the data member QPointF
    #      QQuickHandlerPoint::m_scenePressPosition
    self.uglySide.call(
        'ritual_set_18QQuickHandlerPoint20m_scenePressPosition',
        self._valueOf(value, 'QPointF'),
    )

  @m_sceneGrabPosition.SET
  def _setM_sceneGrabPosition(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QQuickHandlerPoint::m_sceneGrabPosition'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_sceneGrabPosition', value, QPointF)
    #  writes the data member QPointF QQuickHandlerPoint::m_sceneGrabPosition
    self.uglySide.call(
        'ritual_set_18QQuickHandlerPoint19m_sceneGrabPosition',
        self._valueOf(value, 'QPointF'),
    )

  @m_velocity.SET
  def _setM_velocity(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D QQuickHandlerPoint::m_velocity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('m_velocity', value, QVector2D)
    #  writes the data member QVector2D QQuickHandlerPoint::m_velocity
    self.uglySide.call(
        'ritual_set_18QQuickHandlerPoint10m_velocity', self._valueOf(value),
    )

  @m_rotation.SET
  def _setM_rotation(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickHandlerPoint::m_rotation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_rotation', value, int, float)
    #  writes the data member qreal QQuickHandlerPoint::m_rotation
    self.uglySide.call('ritual_set_18QQuickHandlerPoint10m_rotation', value)

  @m_pressure.SET
  def _setM_pressure(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickHandlerPoint::m_pressure'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_pressure', value, int, float)
    #  writes the data member qreal QQuickHandlerPoint::m_pressure
    self.uglySide.call('ritual_set_18QQuickHandlerPoint10m_pressure', value)

  @m_ellipseDiameters.SET
  def _setM_ellipseDiameters(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF QQuickHandlerPoint::m_ellipseDiameters'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('m_ellipseDiameters', value, QSizeF)
    #  writes the data member QSizeF QQuickHandlerPoint::m_ellipseDiameters
    self.uglySide.call(
        'ritual_set_18QQuickHandlerPoint18m_ellipseDiameters',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickHandlerPoint:
    """
    Gives a new QQuickHandlerPoint made by Qt's copy constructor: a C++
    QQuickHandlerPoint of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickHandlerPoint(self)

  def __deepcopy__(self, memo: dict) -> QQuickHandlerPoint:
    """As '__copy__': C++ copies a QQuickHandlerPoint whole."""
    return QQuickHandlerPoint(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickHandlerPoint::QQuickHandlerPoint()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickhandlerpoint.html#QQuickHandlerPoint
    """
    #  QQuickHandlerPoint::QQuickHandlerPoint()
    self._noteCreation(QQuickHandlerPoint, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QQuickHandlerPointC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickHandlerPoint) -> None:
    """
    Notes what was given, for Qt's
    'QQuickHandlerPoint::QQuickHandlerPoint(const QQuickHandlerPoint
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickhandlerpoint.html#QQuickHandlerPoint

    Parameters
    ----------

    other : QQuickHandlerPoint
      Passed on as a value: Qt reads the C++ QQuickHandlerPoint, which stays
      Python's own.
    """
    #  QQuickHandlerPoint::QQuickHandlerPoint(const QQuickHandlerPoint
    #      &other)
    self._noteCreation(QQuickHandlerPoint, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QQuickHandlerPointC1ERKS_',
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

  @overload(QQuickItem)
  @overload(NoneType)
  def localize(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickHandlerPoint::localize(QQuickItem *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickhandlerpoint.html#localize

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickHandlerPoint::localize(QQuickItem *item)
    self.uglySide.call(
        'ritual_ZN18QQuickHandlerPoint8localizeEP10QQuickItem',
        self._addressOf(item),
    )

  @overload()
  def reset(self) -> None:
    """
    Calls Qt's 'void QQuickHandlerPoint::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickhandlerpoint.html#reset
    """
    #  void QQuickHandlerPoint::reset()
    self.uglySide.call('ritual_ZN18QQuickHandlerPoint5resetEv')

  @overload(QPointerEvent, QEventPoint)
  @overload(NoneType, QEventPoint)
  def reset(
      self,
      event: Optional[QPointerEvent],
      point: QEventPoint,
  ) -> None:
    """
    Calls Qt's 'void QQuickHandlerPoint::reset(const QPointerEvent *event,
    const QEventPoint &point)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickhandlerpoint.html#reset

    Parameters
    ----------

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    point : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.
    """
    #  void QQuickHandlerPoint::reset(const QPointerEvent *event, const
    #      QEventPoint &point)
    self.uglySide.call(
        'ritual_ZN18QQuickHandlerPoint5resetEPK13QPointerEventRK11QEventPoi'
        'nt',
        self._addressOf(event), self._valueOf(point),
    )

  @overload(QList[WAIT['QQuickHandlerPoint']])
  def reset(self, points: QList[QQuickHandlerPoint]) -> None:
    """
    Calls Qt's 'void QQuickHandlerPoint::reset(const
    QList<QQuickHandlerPoint> &points)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickhandlerpoint.html#reset

    Parameters
    ----------

    points : QList[QQuickHandlerPoint]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuickHandlerPoint::reset(const QList<QQuickHandlerPoint>
    #      &points)
    self.uglySide.call(
        'ritual_ZN18QQuickHandlerPoint5resetERK5QListIS_E',
        self._valueOf(points),
    )


#  Qt's 'QList<QQuickHandlerPoint>': the list of QQuickHandlerPoint, which
#  'QList[QQuickHandlerPoint]' gives. It is made here, so that there is one
#  as soon as there can be a QQuickHandlerPoint.
QList.createSpecialization(
    QQuickHandlerPoint, 'value',
    make='ritual_list_make_QQuickHandlerPoint',
    add='ritual_list_add_QQuickHandlerPoint',
    size='ritual_list_size_QQuickHandlerPoint',
    at='ritual_list_at_QQuickHandlerPoint',
    drop='ritual_list_drop_QQuickHandlerPoint',
)
