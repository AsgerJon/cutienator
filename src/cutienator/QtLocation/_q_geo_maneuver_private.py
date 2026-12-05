"""
QGeoManeuverPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeomaneuver_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QGeoManeuverPrivate to be private: it declares the class in a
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
from ..QtCore import QMap, QSharedData
from . import QGeoManeuver

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QVariant
  from ..QtPositioning import QGeoCoordinate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGeoCoordinate = WAIT['QGeoCoordinate']
  QVariant = WAIT['QVariant']


class QGeoManeuverPrivate(QSharedData):
  """
  The cute side of Qt's QGeoManeuverPrivate: a plain Python object standing
  in front of one C++ QGeoManeuverPrivate.

  It is built on the cute 'QSharedData', as Qt's QGeoManeuverPrivate is built
  on Qt's QSharedData, and has everything that class has.

  C++ hands a QGeoManeuverPrivate around as a copy, so every C++
  QGeoManeuverPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGeoManeuverPrivate that has a ritual and that
  Python can call so far, 19 names in all: 'equals', 'valid', 'setValid',
  'id', 'setId', 'position', 'setPosition', 'text', 'setText', 'direction',
  'setDirection', 'timeToNextInstruction', 'setTimeToNextInstruction',
  'distanceToNextInstruction', 'setDistanceToNextInstruction', 'waypoint',
  'setWaypoint', 'extendedAttributes', 'setExtendedAttributes'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QGeoManeuverPrivate that Python can read are attributes, 9 in all: 'm_id',
  'm_position', 'm_text', 'm_waypoint', 'm_extendedAttributes',
  'm_distanceToNextInstruction', 'm_direction', 'm_timeToNextInstruction',
  'm_valid'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGeoManeuverPrivate::~QGeoManeuverPrivate()': the destructor:
    Python removes its C++ QGeoManeuverPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QGeoManeuverPrivate is created at the first use, not by
    'QGeoManeuverPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGeoManeuverPrivate back gives a copy the ritual made
    for Python, in a new cute QGeoManeuverPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoManeuverPrivate'

  #  Qt's '~QGeoManeuverPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QGeoManeuverPrivate behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QGeoManeuverPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoManeuverPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_id = Field()
  m_position = Field()
  m_text = Field()
  m_waypoint = Field()
  m_extendedAttributes = Field()
  m_distanceToNextInstruction = Field()
  m_direction = Field()
  m_timeToNextInstruction = Field()
  m_valid = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_id.GET
  def _getM_id(self) -> str:
    """
    Reads Qt's data member 'QString QGeoManeuverPrivate::m_id'.
    """
    #  reads the data member QString QGeoManeuverPrivate::m_id
    return self.uglySide.call('ritual_get_19QGeoManeuverPrivate4m_id')

  @m_position.GET
  def _getM_position(self) -> QGeoCoordinate:
    """
    Reads Qt's data member 'QGeoCoordinate QGeoManeuverPrivate::m_position'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGeoManeuverPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QGeoCoordinate QGeoManeuverPrivate::m_position
    address = self.uglySide.call(
        'ritual_get_19QGeoManeuverPrivate10m_position',
    )
    from ..QtPositioning import QGeoCoordinate
    return QGeoCoordinate._cuteInside(address, self)

  @m_text.GET
  def _getM_text(self) -> str:
    """
    Reads Qt's data member 'QString QGeoManeuverPrivate::m_text'.
    """
    #  reads the data member QString QGeoManeuverPrivate::m_text
    return self.uglySide.call('ritual_get_19QGeoManeuverPrivate6m_text')

  @m_waypoint.GET
  def _getM_waypoint(self) -> QGeoCoordinate:
    """
    Reads Qt's data member 'QGeoCoordinate QGeoManeuverPrivate::m_waypoint'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGeoManeuverPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QGeoCoordinate QGeoManeuverPrivate::m_waypoint
    address = self.uglySide.call(
        'ritual_get_19QGeoManeuverPrivate10m_waypoint',
    )
    from ..QtPositioning import QGeoCoordinate
    return QGeoCoordinate._cuteInside(address, self)

  @m_extendedAttributes.GET
  def _getM_extendedAttributes(self) -> QMap[str, QVariant]:
    """
    Reads Qt's data member 'QVariantMap
    QGeoManeuverPrivate::m_extendedAttributes' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGeoManeuverPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVariantMap
    #      QGeoManeuverPrivate::m_extendedAttributes
    address = self.uglySide.call(
        'ritual_get_19QGeoManeuverPrivate20m_extendedAttributes',
    )
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteInside(address, self)

  @m_distanceToNextInstruction.GET
  def _getM_distanceToNextInstruction(self) -> float:
    """
    Reads Qt's data member 'qreal
    QGeoManeuverPrivate::m_distanceToNextInstruction'.
    """
    #  reads the data member qreal
    #      QGeoManeuverPrivate::m_distanceToNextInstruction
    return self.uglySide.call(
        'ritual_get_19QGeoManeuverPrivate27m_distanceToNextInstruction',
    )

  @m_direction.GET
  def _getM_direction(self) -> QGeoManeuver.InstructionDirection:
    """
    Reads Qt's data member 'QGeoManeuver::InstructionDirection
    QGeoManeuverPrivate::m_direction'.
    """
    #  reads the data member QGeoManeuver::InstructionDirection
    #      QGeoManeuverPrivate::m_direction
    return QGeoManeuver.InstructionDirection(self.uglySide.call(
        'ritual_get_19QGeoManeuverPrivate11m_direction',
    ))

  @m_timeToNextInstruction.GET
  def _getM_timeToNextInstruction(self) -> int:
    """
    Reads Qt's data member 'int
    QGeoManeuverPrivate::m_timeToNextInstruction'.
    """
    #  reads the data member int QGeoManeuverPrivate::m_timeToNextInstruction
    return self.uglySide.call(
        'ritual_get_19QGeoManeuverPrivate23m_timeToNextInstruction',
    )

  @m_valid.GET
  def _getM_valid(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoManeuverPrivate::m_valid'.
    """
    #  reads the data member bool QGeoManeuverPrivate::m_valid
    return self.uglySide.call('ritual_get_19QGeoManeuverPrivate7m_valid')

  @overload(THIS)
  def equals(self, other: QGeoManeuverPrivate) -> bool:
    """
    Calls Qt's 'bool QGeoManeuverPrivate::equals(const QGeoManeuverPrivate
    &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomaneuverprivate.html#equals

    Parameters
    ----------

    other : QGeoManeuverPrivate
      Passed on as a value: Qt reads the C++ QGeoManeuverPrivate, which stays
      Python's own.
    """
    #  bool QGeoManeuverPrivate::equals(const QGeoManeuverPrivate &other)
    #      const
    return self.uglySide.call(
        'ritual_ZNK19QGeoManeuverPrivate6equalsERKS_', self._valueOf(other),
    )

  def valid(self) -> bool:
    """
    Calls Qt's 'bool QGeoManeuverPrivate::valid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomaneuverprivate.html#valid
    """
    #  bool QGeoManeuverPrivate::valid() const
    return self.uglySide.call('ritual_ZNK19QGeoManeuverPrivate5validEv')

  def id(self) -> str:
    """
    Calls Qt's 'QString QGeoManeuverPrivate::id() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomaneuverprivate.html#id

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QGeoManeuverPrivate::id() const
    return self.uglySide.call('ritual_ZNK19QGeoManeuverPrivate2idEv')

  def position(self) -> QGeoCoordinate:
    """
    Calls Qt's 'QGeoCoordinate QGeoManeuverPrivate::position() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomaneuverprivate.html#position

    Returns
    -------

    QGeoCoordinate
      A new cute QGeoCoordinate around the copy Qt gave back. Python owns it.
    """
    #  QGeoCoordinate QGeoManeuverPrivate::position() const
    address = self.uglySide.call(
        'ritual_ZNK19QGeoManeuverPrivate8positionEv',
    )
    from ..QtPositioning import QGeoCoordinate
    return QGeoCoordinate._cuteOwning(address)

  def text(self) -> str:
    """
    Calls Qt's 'QString QGeoManeuverPrivate::text() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomaneuverprivate.html#text

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QGeoManeuverPrivate::text() const
    return self.uglySide.call('ritual_ZNK19QGeoManeuverPrivate4textEv')

  def direction(self) -> QGeoManeuver.InstructionDirection:
    """
    Calls Qt's 'QGeoManeuver::InstructionDirection
    QGeoManeuverPrivate::direction() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomaneuverprivate.html#direction

    Returns
    -------

    QGeoManeuver.InstructionDirection
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QGeoManeuver.InstructionDirection(number)' gives.
    """
    #  QGeoManeuver::InstructionDirection QGeoManeuverPrivate::direction()
    #      const
    return QGeoManeuver.InstructionDirection(self.uglySide.call(
        'ritual_ZNK19QGeoManeuverPrivate9directionEv',
    ))

  def timeToNextInstruction(self) -> int:
    """
    Calls Qt's 'int QGeoManeuverPrivate::timeToNextInstruction() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomaneuverprivate.html#timeToNextInstruction
    """
    #  int QGeoManeuverPrivate::timeToNextInstruction() const
    return self.uglySide.call(
        'ritual_ZNK19QGeoManeuverPrivate21timeToNextInstructionEv',
    )

  def distanceToNextInstruction(self) -> float:
    """
    Calls Qt's 'qreal QGeoManeuverPrivate::distanceToNextInstruction()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomaneuverprivate.html#distanceToNextInstruction
    """
    #  qreal QGeoManeuverPrivate::distanceToNextInstruction() const
    return self.uglySide.call(
        'ritual_ZNK19QGeoManeuverPrivate25distanceToNextInstructionEv',
    )

  def waypoint(self) -> QGeoCoordinate:
    """
    Calls Qt's 'QGeoCoordinate QGeoManeuverPrivate::waypoint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomaneuverprivate.html#waypoint

    Returns
    -------

    QGeoCoordinate
      A new cute QGeoCoordinate around the copy Qt gave back. Python owns it.
    """
    #  QGeoCoordinate QGeoManeuverPrivate::waypoint() const
    address = self.uglySide.call(
        'ritual_ZNK19QGeoManeuverPrivate8waypointEv',
    )
    from ..QtPositioning import QGeoCoordinate
    return QGeoCoordinate._cuteOwning(address)

  def extendedAttributes(self) -> QMap[str, QVariant]:
    """
    Calls Qt's 'QVariantMap QGeoManeuverPrivate::extendedAttributes() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomaneuverprivate.html#extendedAttributes

    Returns
    -------

    QMap[str, QVariant]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QVariantMap QGeoManeuverPrivate::extendedAttributes() const
    address = self.uglySide.call(
        'ritual_ZNK19QGeoManeuverPrivate18extendedAttributesEv',
    )
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_id.SET
  def _setM_id(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QGeoManeuverPrivate::m_id'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_id', value, str)
    #  writes the data member QString QGeoManeuverPrivate::m_id
    self.uglySide.call('ritual_set_19QGeoManeuverPrivate4m_id', value)

  @m_position.SET
  def _setM_position(self, value: QGeoCoordinate) -> None:
    """
    Writes Qt's data member 'QGeoCoordinate QGeoManeuverPrivate::m_position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QGeoCoordinate
    if not isinstance(value, QGeoCoordinate):
      raise TypeException('m_position', value, QGeoCoordinate)
    #  writes the data member QGeoCoordinate QGeoManeuverPrivate::m_position
    self.uglySide.call(
        'ritual_set_19QGeoManeuverPrivate10m_position', self._valueOf(value),
    )

  @m_text.SET
  def _setM_text(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QGeoManeuverPrivate::m_text'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_text', value, str)
    #  writes the data member QString QGeoManeuverPrivate::m_text
    self.uglySide.call('ritual_set_19QGeoManeuverPrivate6m_text', value)

  @m_waypoint.SET
  def _setM_waypoint(self, value: QGeoCoordinate) -> None:
    """
    Writes Qt's data member 'QGeoCoordinate QGeoManeuverPrivate::m_waypoint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QGeoCoordinate
    if not isinstance(value, QGeoCoordinate):
      raise TypeException('m_waypoint', value, QGeoCoordinate)
    #  writes the data member QGeoCoordinate QGeoManeuverPrivate::m_waypoint
    self.uglySide.call(
        'ritual_set_19QGeoManeuverPrivate10m_waypoint', self._valueOf(value),
    )

  @m_extendedAttributes.SET
  def _setM_extendedAttributes(self, value: QMap[str, QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantMap
    QGeoManeuverPrivate::m_extendedAttributes'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QMap[str, QVariant](value)
    if not isinstance(value, QMap[str, QVariant]):
      raise TypeException('m_extendedAttributes', value, QMap[str, QVariant])
    #  writes the data member QVariantMap
    #      QGeoManeuverPrivate::m_extendedAttributes
    self.uglySide.call(
        'ritual_set_19QGeoManeuverPrivate20m_extendedAttributes',
        self._valueOf(value),
    )

  @m_distanceToNextInstruction.SET
  def _setM_distanceToNextInstruction(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QGeoManeuverPrivate::m_distanceToNextInstruction'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_distanceToNextInstruction', value, int, float)
    #  writes the data member qreal
    #      QGeoManeuverPrivate::m_distanceToNextInstruction
    self.uglySide.call(
        'ritual_set_19QGeoManeuverPrivate27m_distanceToNextInstruction',
        value,
    )

  @m_direction.SET
  def _setM_direction(
      self,
      value: QGeoManeuver.InstructionDirection,
  ) -> None:
    """
    Writes Qt's data member 'QGeoManeuver::InstructionDirection
    QGeoManeuverPrivate::m_direction'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QGeoManeuver.InstructionDirection):
      raise TypeException(
          'm_direction', value, QGeoManeuver.InstructionDirection)
    #  writes the data member QGeoManeuver::InstructionDirection
    #      QGeoManeuverPrivate::m_direction
    self.uglySide.call(
        'ritual_set_19QGeoManeuverPrivate11m_direction', value.value,
    )

  @m_timeToNextInstruction.SET
  def _setM_timeToNextInstruction(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QGeoManeuverPrivate::m_timeToNextInstruction'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_timeToNextInstruction', value, int)
    #  writes the data member int
    #      QGeoManeuverPrivate::m_timeToNextInstruction
    self.uglySide.call(
        'ritual_set_19QGeoManeuverPrivate23m_timeToNextInstruction', value,
    )

  @m_valid.SET
  def _setM_valid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoManeuverPrivate::m_valid'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_valid', value, bool)
    #  writes the data member bool QGeoManeuverPrivate::m_valid
    self.uglySide.call('ritual_set_19QGeoManeuverPrivate7m_valid', value)

  @overload(bool)
  def setValid(self, valid: bool) -> None:
    """
    Calls Qt's 'void QGeoManeuverPrivate::setValid(bool valid)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomaneuverprivate.html#setValid

    Parameters
    ----------

    valid : bool
      Passed on as it is.
    """
    #  void QGeoManeuverPrivate::setValid(bool valid)
    self.uglySide.call('ritual_ZN19QGeoManeuverPrivate8setValidEb', valid)

  @overload(str)
  def setId(self, id: str) -> None:
    """
    Calls Qt's 'void QGeoManeuverPrivate::setId(const QString &id)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomaneuverprivate.html#setId

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QGeoManeuverPrivate::setId(const QString &id)
    self.uglySide.call('ritual_ZN19QGeoManeuverPrivate5setIdERK7QString', id)

  @overload(QGeoCoordinate)
  def setPosition(self, position: QGeoCoordinate) -> None:
    """
    Calls Qt's 'void QGeoManeuverPrivate::setPosition(const QGeoCoordinate
    &position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomaneuverprivate.html#setPosition

    Parameters
    ----------

    position : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.
    """
    #  void QGeoManeuverPrivate::setPosition(const QGeoCoordinate &position)
    self.uglySide.call(
        'ritual_ZN19QGeoManeuverPrivate11setPositionERK14QGeoCoordinate',
        self._valueOf(position),
    )

  @overload(str)
  def setText(self, text: str) -> None:
    """
    Calls Qt's 'void QGeoManeuverPrivate::setText(const QString &text)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomaneuverprivate.html#setText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QGeoManeuverPrivate::setText(const QString &text)
    self.uglySide.call(
        'ritual_ZN19QGeoManeuverPrivate7setTextERK7QString', text,
    )

  @overload(QGeoManeuver.InstructionDirection)
  def setDirection(
      self,
      direction: QGeoManeuver.InstructionDirection,
  ) -> None:
    """
    Calls Qt's 'void
    QGeoManeuverPrivate::setDirection(QGeoManeuver::InstructionDirection
    direction)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomaneuverprivate.html#setDirection

    Parameters
    ----------

    direction : QGeoManeuver.InstructionDirection
      Passed on as its number.
    """
    #  void QGeoManeuverPrivate::setDirection(QGeoManeuver::
    #      InstructionDirection direction)
    self.uglySide.call(
        'ritual_ZN19QGeoManeuverPrivate12setDirectionEN12QGeoManeuver20Inst'
        'ructionDirectionE',
        direction.value,
    )

  @overload(int)
  def setTimeToNextInstruction(self, timeToNextInstruction: int) -> None:
    """
    Calls Qt's 'void QGeoManeuverPrivate::setTimeToNextInstruction(int
    timeToNextInstruction)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomaneuverprivate.html#setTimeToNextInstruction

    Parameters
    ----------

    timeToNextInstruction : int
      Passed on as it is.
    """
    #  void QGeoManeuverPrivate::setTimeToNextInstruction(int
    #      timeToNextInstruction)
    self.uglySide.call(
        'ritual_ZN19QGeoManeuverPrivate24setTimeToNextInstructionEi',
        timeToNextInstruction,
    )

  @overload(float)
  def setDistanceToNextInstruction(
      self,
      distanceToNextInstruction: float,
  ) -> None:
    """
    Calls Qt's 'void QGeoManeuverPrivate::setDistanceToNextInstruction(qreal
    distanceToNextInstruction)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomaneuverprivate.html

    Parameters
    ----------

    distanceToNextInstruction : float
      Passed on as it is.
    """
    #  void QGeoManeuverPrivate::setDistanceToNextInstruction(qreal
    #      distanceToNextInstruction)
    self.uglySide.call(
        'ritual_ZN19QGeoManeuverPrivate28setDistanceToNextInstructionEd',
        distanceToNextInstruction,
    )

  @overload(QGeoCoordinate)
  def setWaypoint(self, waypoint: QGeoCoordinate) -> None:
    """
    Calls Qt's 'void QGeoManeuverPrivate::setWaypoint(const QGeoCoordinate
    &waypoint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomaneuverprivate.html#setWaypoint

    Parameters
    ----------

    waypoint : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.
    """
    #  void QGeoManeuverPrivate::setWaypoint(const QGeoCoordinate &waypoint)
    self.uglySide.call(
        'ritual_ZN19QGeoManeuverPrivate11setWaypointERK14QGeoCoordinate',
        self._valueOf(waypoint),
    )

  @overload(QMap[str, QVariant])
  def setExtendedAttributes(
      self,
      extendedAttributes: QMap[str, QVariant],
  ) -> None:
    """
    Calls Qt's 'void QGeoManeuverPrivate::setExtendedAttributes(const
    QVariantMap &extendedAttributes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomaneuverprivate.html#setExtendedAttributes

    Parameters
    ----------

    extendedAttributes : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  void QGeoManeuverPrivate::setExtendedAttributes(const QVariantMap
    #      &extendedAttributes)
    self.uglySide.call(
        'ritual_ZN19QGeoManeuverPrivate21setExtendedAttributesERK4QMapI7QSt'
        'ring8QVariantE',
        self._valueOf(extendedAttributes),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGeoManeuverPrivate:
    """
    Gives a new QGeoManeuverPrivate made by Qt's copy constructor: a C++
    QGeoManeuverPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QGeoManeuverPrivate(self)

  def __deepcopy__(self, memo: dict) -> QGeoManeuverPrivate:
    """As '__copy__': C++ copies a QGeoManeuverPrivate whole."""
    return QGeoManeuverPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGeoManeuverPrivate::QGeoManeuverPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomaneuverprivate.html#QGeoManeuverPrivate
    """
    #  QGeoManeuverPrivate::QGeoManeuverPrivate()
    self._noteCreation(QGeoManeuverPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN19QGeoManeuverPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGeoManeuverPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QGeoManeuverPrivate::QGeoManeuverPrivate(const QGeoManeuverPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomaneuverprivate.html#QGeoManeuverPrivate

    Parameters
    ----------

    other : QGeoManeuverPrivate
      Passed on as a value: Qt reads the C++ QGeoManeuverPrivate, which stays
      Python's own.
    """
    #  QGeoManeuverPrivate::QGeoManeuverPrivate(const QGeoManeuverPrivate
    #      &other)
    self._noteCreation(QGeoManeuverPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN19QGeoManeuverPrivateC1ERKS_',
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
