"""
QTabletEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qevent.h,
#  Qt 6.12.0. Changes made here are lost, save 'clone', written by hand on
#  2026-12-22, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt, QEvent
from . import QSinglePointEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPoint, QPointF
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


class QTabletEvent(QSinglePointEvent):
  """
  The cute side of Qt's QTabletEvent: a plain Python object standing in front
  of one C++ QTabletEvent.

  It is built on the cute 'QSinglePointEvent', as Qt's QTabletEvent is built
  on Qt's QSinglePointEvent, and has everything that class has.

  C++ hands a QTabletEvent around as a copy, so every C++ QTabletEvent behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTabletEvent that has a ritual and that Python can
  call so far, 18 names in all: 'clone', 'pos', 'globalPos', 'posF',
  'globalPosF', 'x', 'y', 'globalX', 'globalY', 'hiResGlobalX',
  'hiResGlobalY', 'uniqueId', 'pressure', 'rotation', 'z',
  'tangentialPressure', 'xTilt', 'yTilt'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QTabletEvent that Python can
  read are attributes, 4 in all: 'm_tangential', 'm_xTilt', 'm_yTilt', 'm_z';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTabletEvent &QTabletEvent::operator=(const QTabletEvent &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QTabletEvent::~QTabletEvent()': the destructor: Python removes its
    C++ QTabletEvent by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 24 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QTabletEvent is created by 'QTabletEvent(...)' at once, as C++
    creates it: Qt reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTabletEvent back gives a copy the ritual made for
    Python, in a new cute QTabletEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTabletEvent'

  #  A C++ QTabletEvent Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTabletEvent'

  #  Qt's '~QTabletEvent()'. Naming it makes this a value class: Python owns
  #  every C++ QTabletEvent behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QTabletEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTabletEvent, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_tangential = Field()
  m_xTilt = Field()
  m_yTilt = Field()
  m_z = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_tangential.GET
  def _getM_tangential(self) -> float:
    """
    Reads Qt's data member 'float QTabletEvent::m_tangential'.
    """
    #  reads the data member float QTabletEvent::m_tangential
    return self.uglySide.call('ritual_get_12QTabletEvent12m_tangential')

  @m_xTilt.GET
  def _getM_xTilt(self) -> float:
    """
    Reads Qt's data member 'float QTabletEvent::m_xTilt'.
    """
    #  reads the data member float QTabletEvent::m_xTilt
    return self.uglySide.call('ritual_get_12QTabletEvent7m_xTilt')

  @m_yTilt.GET
  def _getM_yTilt(self) -> float:
    """
    Reads Qt's data member 'float QTabletEvent::m_yTilt'.
    """
    #  reads the data member float QTabletEvent::m_yTilt
    return self.uglySide.call('ritual_get_12QTabletEvent7m_yTilt')

  @m_z.GET
  def _getM_z(self) -> float:
    """
    Reads Qt's data member 'float QTabletEvent::m_z'.
    """
    #  reads the data member float QTabletEvent::m_z
    return self.uglySide.call('ritual_get_12QTabletEvent3m_z')

  def clone(self) -> Optional[QTabletEvent]:
    """
    Calls Qt's 'QTabletEvent *QTabletEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtabletevent.html#clone

    Returns
    -------

    Optional[QTabletEvent]
      A new cute object around the copy Qt made, which Python owns.
    """
    #  QTabletEvent *QTabletEvent::clone() const
    ritual = 'ritual_ZNK12QTabletEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QTabletEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QTabletEvent._cuteOwning(address)

  def pos(self) -> QPoint:
    """
    Calls Qt's 'QPoint QTabletEvent::pos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtabletevent.html#pos

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QTabletEvent::pos() const
    address = self.uglySide.call('ritual_ZNK12QTabletEvent3posEv')
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def globalPos(self) -> QPoint:
    """
    Calls Qt's 'QPoint QTabletEvent::globalPos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtabletevent.html#globalPos

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QTabletEvent::globalPos() const
    address = self.uglySide.call('ritual_ZNK12QTabletEvent9globalPosEv')
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def posF(self) -> QPointF:
    """
    Calls Qt's 'const QPointF QTabletEvent::posF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtabletevent.html#posF

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  const QPointF QTabletEvent::posF() const
    address = self.uglySide.call('ritual_ZNK12QTabletEvent4posFEv')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def globalPosF(self) -> QPointF:
    """
    Calls Qt's 'const QPointF QTabletEvent::globalPosF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtabletevent.html#globalPosF

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  const QPointF QTabletEvent::globalPosF() const
    address = self.uglySide.call('ritual_ZNK12QTabletEvent10globalPosFEv')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def x(self) -> int:
    """
    Calls Qt's 'int QTabletEvent::x() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtabletevent.html#x
    """
    #  int QTabletEvent::x() const
    return self.uglySide.call('ritual_ZNK12QTabletEvent1xEv')

  def y(self) -> int:
    """
    Calls Qt's 'int QTabletEvent::y() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtabletevent.html#y
    """
    #  int QTabletEvent::y() const
    return self.uglySide.call('ritual_ZNK12QTabletEvent1yEv')

  def globalX(self) -> int:
    """
    Calls Qt's 'int QTabletEvent::globalX() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtabletevent.html#globalX
    """
    #  int QTabletEvent::globalX() const
    return self.uglySide.call('ritual_ZNK12QTabletEvent7globalXEv')

  def globalY(self) -> int:
    """
    Calls Qt's 'int QTabletEvent::globalY() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtabletevent.html#globalY
    """
    #  int QTabletEvent::globalY() const
    return self.uglySide.call('ritual_ZNK12QTabletEvent7globalYEv')

  def hiResGlobalX(self) -> float:
    """
    Calls Qt's 'qreal QTabletEvent::hiResGlobalX() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtabletevent.html#hiResGlobalX
    """
    #  qreal QTabletEvent::hiResGlobalX() const
    return self.uglySide.call('ritual_ZNK12QTabletEvent12hiResGlobalXEv')

  def hiResGlobalY(self) -> float:
    """
    Calls Qt's 'qreal QTabletEvent::hiResGlobalY() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtabletevent.html#hiResGlobalY
    """
    #  qreal QTabletEvent::hiResGlobalY() const
    return self.uglySide.call('ritual_ZNK12QTabletEvent12hiResGlobalYEv')

  def uniqueId(self) -> int:
    """
    Calls Qt's 'qint64 QTabletEvent::uniqueId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtabletevent.html#uniqueId
    """
    #  qint64 QTabletEvent::uniqueId() const
    return self.uglySide.call('ritual_ZNK12QTabletEvent8uniqueIdEv')

  def pressure(self) -> float:
    """
    Calls Qt's 'qreal QTabletEvent::pressure() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtabletevent.html#pressure
    """
    #  qreal QTabletEvent::pressure() const
    return self.uglySide.call('ritual_ZNK12QTabletEvent8pressureEv')

  def rotation(self) -> float:
    """
    Calls Qt's 'qreal QTabletEvent::rotation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtabletevent.html#rotation
    """
    #  qreal QTabletEvent::rotation() const
    return self.uglySide.call('ritual_ZNK12QTabletEvent8rotationEv')

  def z(self) -> float:
    """
    Calls Qt's 'qreal QTabletEvent::z() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtabletevent.html#z
    """
    #  qreal QTabletEvent::z() const
    return self.uglySide.call('ritual_ZNK12QTabletEvent1zEv')

  def tangentialPressure(self) -> float:
    """
    Calls Qt's 'qreal QTabletEvent::tangentialPressure() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabletevent.html#tangentialPressure
    """
    #  qreal QTabletEvent::tangentialPressure() const
    return self.uglySide.call(
        'ritual_ZNK12QTabletEvent18tangentialPressureEv',
    )

  def xTilt(self) -> float:
    """
    Calls Qt's 'qreal QTabletEvent::xTilt() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtabletevent.html#xTilt
    """
    #  qreal QTabletEvent::xTilt() const
    return self.uglySide.call('ritual_ZNK12QTabletEvent5xTiltEv')

  def yTilt(self) -> float:
    """
    Calls Qt's 'qreal QTabletEvent::yTilt() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtabletevent.html#yTilt
    """
    #  qreal QTabletEvent::yTilt() const
    return self.uglySide.call('ritual_ZNK12QTabletEvent5yTiltEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_tangential.SET
  def _setM_tangential(self, value: float) -> None:
    """
    Writes Qt's data member 'float QTabletEvent::m_tangential'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_tangential', value, int, float)
    #  writes the data member float QTabletEvent::m_tangential
    self.uglySide.call('ritual_set_12QTabletEvent12m_tangential', value)

  @m_xTilt.SET
  def _setM_xTilt(self, value: float) -> None:
    """
    Writes Qt's data member 'float QTabletEvent::m_xTilt'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_xTilt', value, int, float)
    #  writes the data member float QTabletEvent::m_xTilt
    self.uglySide.call('ritual_set_12QTabletEvent7m_xTilt', value)

  @m_yTilt.SET
  def _setM_yTilt(self, value: float) -> None:
    """
    Writes Qt's data member 'float QTabletEvent::m_yTilt'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_yTilt', value, int, float)
    #  writes the data member float QTabletEvent::m_yTilt
    self.uglySide.call('ritual_set_12QTabletEvent7m_yTilt', value)

  @m_z.SET
  def _setM_z(self, value: float) -> None:
    """
    Writes Qt's data member 'float QTabletEvent::m_z'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_z', value, int, float)
    #  writes the data member float QTabletEvent::m_z
    self.uglySide.call('ritual_set_12QTabletEvent3m_z', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTabletEvent:
    """
    Gives a new QTabletEvent made by Qt's copy constructor: a C++
    QTabletEvent of its own, which Python owns, holding what this one holds.
    """
    return QTabletEvent(self)

  def __deepcopy__(self, memo: dict) -> QTabletEvent:
    """As '__copy__': C++ copies a QTabletEvent whole."""
    return QTabletEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QTabletEvent) -> None:
    """
    Calls Qt's 'QTabletEvent::QTabletEvent(const QTabletEvent &a0)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qtabletevent.html#QTabletEvent

    Parameters
    ----------

    a0 : QTabletEvent
      Passed on as a value: Qt reads the C++ QTabletEvent, which stays
      Python's own.
    """
    #  QTabletEvent::QTabletEvent(const QTabletEvent &a0)
    self._noteCreation(QTabletEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QTabletEventC1ERKS_', self._valueOf(a0),
    ))
    self._getUglySide()

  @overload(
      QEvent.Type, QPointingDevice, QPointF, QPointF, float, float, float,
      float, float, float, Qt.KeyboardModifiers, Qt.MouseButton,
      Qt.MouseButtons,
  )
  @overload(
      QEvent.Type, NoneType, QPointF, QPointF, float, float, float, float,
      float, float, Qt.KeyboardModifiers, Qt.MouseButton, Qt.MouseButtons,
  )
  def __init__(
      self,
      t: QEvent.Type,
      device: Optional[QPointingDevice],
      pos: QPointF,
      globalPos: QPointF,
      pressure: float,
      xTilt: float,
      yTilt: float,
      tangentialPressure: float,
      rotation: float,
      z: float,
      keyState: Qt.KeyboardModifiers,
      button: Qt.MouseButton,
      buttons: Qt.MouseButtons,
  ) -> None:
    """
    Calls Qt's 'QTabletEvent::QTabletEvent(Type t, const QPointingDevice
    *device, const QPointF &pos, const QPointF &globalPos, qreal pressure,
    float xTilt, float yTilt, float tangentialPressure, qreal rotation, float
    z, Qt::KeyboardModifiers keyState, Qt::MouseButton button,
    Qt::MouseButtons buttons)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qtabletevent.html#QTabletEvent

    Parameters
    ----------

    t : QEvent.Type
      Passed on as its number.

    device : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    globalPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    pressure : float
      Passed on as it is.

    xTilt : float
      Passed on as it is.

    yTilt : float
      Passed on as it is.

    tangentialPressure : float
      Passed on as it is.

    rotation : float
      Passed on as it is.

    z : float
      Passed on as it is.

    keyState : Qt.KeyboardModifiers
      Passed on as its number.

    button : Qt.MouseButton
      Passed on as its number.

    buttons : Qt.MouseButtons
      Passed on as its number.
    """
    #  QTabletEvent::QTabletEvent(Type t, const QPointingDevice *device,
    #      const QPointF &pos, const QPointF &globalPos, qreal pressure,
    #      float xTilt, float yTilt, float tangentialPressure, qreal
    #      rotation, float z, Qt::KeyboardModifiers keyState, Qt::MouseButton
    #      button, Qt::MouseButtons buttons)
    self._noteCreation(QTabletEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN12QTabletEventC1EN6QEvent4TypeEPK15QPointingDeviceRK7QPoi'
        'ntFS7_dfffdf6QFlagsIN2Qt16KeyboardModifierEENS9_11MouseButtonES8_I'
        'SC_E',
        t.value, self._addressOf(device), self._valueOf(pos),
        self._valueOf(globalPos), pressure, xTilt, yTilt, tangentialPressure,
        rotation, z, keyState.value, button.value, buttons.value,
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
