"""
QQuickParticleEmitter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickparticleemitter_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickParticleEmitter to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtQuick import QQuickItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QQuickDirection, QQuickParticleExtruder, QQuickParticleSystem
  from . import QQuickV4ParticleData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickDirection = WAIT['QQuickDirection']
  QQuickParticleExtruder = WAIT['QQuickParticleExtruder']
  QQuickParticleSystem = WAIT['QQuickParticleSystem']
  QQuickV4ParticleData = WAIT['QQuickV4ParticleData']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickParticleEmitter(QQuickItem):
  """
  The cute side of Qt's QQuickParticleEmitter: a plain Python object standing
  in front of one C++ QQuickParticleEmitter.

  It is built on the cute 'QQuickItem', as Qt's QQuickParticleEmitter is
  built on Qt's QQuickItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickParticleEmitter that has a ritual and that
  Python can call so far, 60 names in all: 'metaObject', 'tr', 'emitWindow',
  'enabled', 'particlesPerSecond', 'particleDuration', 'system', 'group',
  'groupId', 'particleDurationVariation', 'velocityFromMovement',
  'setVelocityFromMovement', 'componentComplete', 'emitParticles',
  'particlesPerSecondChanged', 'particleDurationChanged', 'enabledChanged',
  'systemChanged', 'groupChanged', 'particleDurationVariationChanged',
  'extruderChanged', 'particleSizeChanged', 'particleEndSizeChanged',
  'particleSizeVariationChanged', 'velocityChanged', 'accelerationChanged',
  'maximumEmittedChanged', 'particleCountChanged',
  'velocityFromMovementChanged', 'startTimeChanged', 'pulse', 'burst',
  'setEnabled', 'setParticlesPerSecond', 'setParticleDuration', 'setSystem',
  'setGroup', 'setParticleDurationVariation', 'setExtruder',
  'setParticleSize', 'setParticleEndSize', 'setParticleSizeVariation',
  'setVelocity', 'setAcceleration', 'setMaxParticleCount', 'setStartTime',
  'reset', 'particleCount', 'extruder', 'particleSize', 'particleEndSize',
  'particleSizeVariation', 'velocity', 'acceleration', 'maxParticleCount',
  'startTime', 'reclaculateGroupId', 'effectiveExtruder', 'isEmitConnected',
  'callSystemEmittersChanged'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickParticleEmitter that Python can
  read are attributes, 26 in all: 'm_particlesPerSecond',
  'm_particleDuration', 'm_particleDurationVariation', 'm_enabled',
  'm_system', 'm_extruder', 'm_defaultExtruder', 'm_velocity',
  'm_acceleration', 'm_particleSize', 'm_particleEndSize',
  'm_particleSizeVariation', 'm_startTime', 'm_overwrite', 'm_pulseLeft',
  'm_maxParticleCount', 'm_velocity_from_movement', 'm_emitCap',
  'm_reset_last', 'm_last_timestamp', 'm_last_emission', 'm_last_emitter',
  'm_last_last_emitter', 'm_group', 'm_groupIdNeedRecalculation',
  'm_groupId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickParticleEmitter::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickParticleEmitter::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuickParticleEmitter::~QQuickParticleEmitter()': the destructor:
    Python never removes a C++ QQuickParticleEmitter.

  What has no ritual
  ------------------

  2 of the 67 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickParticleEmitter is created at the first use, not by
    'QQuickParticleEmitter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickParticleEmitter.
  - Qt tells when it has removed the C++ QQuickParticleEmitter. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuickParticleEmitter, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Lifetime(CuteNum):
    """
    The enum 'QQuickParticleEmitter::Lifetime' of Qt, with the 1 names Qt
    gives in it.
    """

    InfiniteLife = Kee[int](600000)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QQuickParticleEmitter::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticleemitter.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickParticleEmitter::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN21QQuickParticleEmitter2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickParticleEmitter'
  #  The signals Qt declares in QQuickParticleEmitter, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'emitParticles', 'particlesPerSecondChanged',
      'particleDurationChanged', 'enabledChanged', 'systemChanged',
      'groupChanged', 'particleDurationVariationChanged', 'extruderChanged',
      'particleSizeChanged', 'particleEndSizeChanged',
      'particleSizeVariationChanged', 'velocityChanged',
      'accelerationChanged', 'maximumEmittedChanged', 'particleCountChanged',
      'velocityFromMovementChanged', 'startTimeChanged',
  )

  #  A C++ QQuickParticleEmitter Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickParticleEmitter'

  #  The functions Qt calls itself that QQuickParticleEmitter is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'emitWindow': (
          ('_ZN21QQuickParticleEmitter10emitWindowEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'reset': (
          ('_ZN21QQuickParticleEmitter5resetEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickParticleEmitter, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_particlesPerSecond = Field()
  m_particleDuration = Field()
  m_particleDurationVariation = Field()
  m_enabled = Field()
  m_system = Field()
  m_extruder = Field()
  m_defaultExtruder = Field()
  m_velocity = Field()
  m_acceleration = Field()
  m_particleSize = Field()
  m_particleEndSize = Field()
  m_particleSizeVariation = Field()
  m_startTime = Field()
  m_overwrite = Field()
  m_pulseLeft = Field()
  m_maxParticleCount = Field()
  m_velocity_from_movement = Field()
  m_emitCap = Field()
  m_reset_last = Field()
  m_last_timestamp = Field()
  m_last_emission = Field()
  m_last_emitter = Field()
  m_last_last_emitter = Field()
  m_group = Field()
  m_groupIdNeedRecalculation = Field()
  m_groupId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_particlesPerSecond.GET
  def _getM_particlesPerSecond(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickParticleEmitter::m_particlesPerSecond'.
    """
    #  reads the data member qreal
    #      QQuickParticleEmitter::m_particlesPerSecond
    return self.uglySide.call(
        'ritual_get_21QQuickParticleEmitter20m_particlesPerSecond',
    )

  @m_particleDuration.GET
  def _getM_particleDuration(self) -> int:
    """
    Reads Qt's data member 'int QQuickParticleEmitter::m_particleDuration'.
    """
    #  reads the data member int QQuickParticleEmitter::m_particleDuration
    return self.uglySide.call(
        'ritual_get_21QQuickParticleEmitter18m_particleDuration',
    )

  @m_particleDurationVariation.GET
  def _getM_particleDurationVariation(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickParticleEmitter::m_particleDurationVariation'.
    """
    #  reads the data member int
    #      QQuickParticleEmitter::m_particleDurationVariation
    return self.uglySide.call(
        'ritual_get_21QQuickParticleEmitter27m_particleDurationVariation',
    )

  @m_enabled.GET
  def _getM_enabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickParticleEmitter::m_enabled'.
    """
    #  reads the data member bool QQuickParticleEmitter::m_enabled
    return self.uglySide.call('ritual_get_21QQuickParticleEmitter9m_enabled')

  @m_system.GET
  def _getM_system(self) -> Optional[QQuickParticleSystem]:
    """
    Reads Qt's data member 'QQuickParticleSystem *
    QQuickParticleEmitter::m_system'.
    """
    #  reads the data member QQuickParticleSystem *
    #      QQuickParticleEmitter::m_system
    address = self.uglySide.call(
        'ritual_get_21QQuickParticleEmitter8m_system',
    )
    from . import QQuickParticleSystem
    return QQuickParticleSystem._cuteAt(address)

  @m_extruder.GET
  def _getM_extruder(self) -> Optional[QQuickParticleExtruder]:
    """
    Reads Qt's data member 'QQuickParticleExtruder *
    QQuickParticleEmitter::m_extruder'.
    """
    #  reads the data member QQuickParticleExtruder *
    #      QQuickParticleEmitter::m_extruder
    address = self.uglySide.call(
        'ritual_get_21QQuickParticleEmitter10m_extruder',
    )
    from . import QQuickParticleExtruder
    return QQuickParticleExtruder._cuteAt(address)

  @m_defaultExtruder.GET
  def _getM_defaultExtruder(self) -> Optional[QQuickParticleExtruder]:
    """
    Reads Qt's data member 'QQuickParticleExtruder *
    QQuickParticleEmitter::m_defaultExtruder'.
    """
    #  reads the data member QQuickParticleExtruder *
    #      QQuickParticleEmitter::m_defaultExtruder
    address = self.uglySide.call(
        'ritual_get_21QQuickParticleEmitter17m_defaultExtruder',
    )
    from . import QQuickParticleExtruder
    return QQuickParticleExtruder._cuteAt(address)

  @m_velocity.GET
  def _getM_velocity(self) -> Optional[QQuickDirection]:
    """
    Reads Qt's data member 'QQuickDirection *
    QQuickParticleEmitter::m_velocity'.
    """
    #  reads the data member QQuickDirection *
    #      QQuickParticleEmitter::m_velocity
    address = self.uglySide.call(
        'ritual_get_21QQuickParticleEmitter10m_velocity',
    )
    from . import QQuickDirection
    return QQuickDirection._cuteAt(address)

  @m_acceleration.GET
  def _getM_acceleration(self) -> Optional[QQuickDirection]:
    """
    Reads Qt's data member 'QQuickDirection *
    QQuickParticleEmitter::m_acceleration'.
    """
    #  reads the data member QQuickDirection *
    #      QQuickParticleEmitter::m_acceleration
    address = self.uglySide.call(
        'ritual_get_21QQuickParticleEmitter14m_acceleration',
    )
    from . import QQuickDirection
    return QQuickDirection._cuteAt(address)

  @m_particleSize.GET
  def _getM_particleSize(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickParticleEmitter::m_particleSize'.
    """
    #  reads the data member qreal QQuickParticleEmitter::m_particleSize
    return self.uglySide.call(
        'ritual_get_21QQuickParticleEmitter14m_particleSize',
    )

  @m_particleEndSize.GET
  def _getM_particleEndSize(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickParticleEmitter::m_particleEndSize'.
    """
    #  reads the data member qreal QQuickParticleEmitter::m_particleEndSize
    return self.uglySide.call(
        'ritual_get_21QQuickParticleEmitter17m_particleEndSize',
    )

  @m_particleSizeVariation.GET
  def _getM_particleSizeVariation(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickParticleEmitter::m_particleSizeVariation'.
    """
    #  reads the data member qreal
    #      QQuickParticleEmitter::m_particleSizeVariation
    return self.uglySide.call(
        'ritual_get_21QQuickParticleEmitter23m_particleSizeVariation',
    )

  @m_startTime.GET
  def _getM_startTime(self) -> int:
    """
    Reads Qt's data member 'int QQuickParticleEmitter::m_startTime'.
    """
    #  reads the data member int QQuickParticleEmitter::m_startTime
    return self.uglySide.call(
        'ritual_get_21QQuickParticleEmitter11m_startTime',
    )

  @m_overwrite.GET
  def _getM_overwrite(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickParticleEmitter::m_overwrite'.
    """
    #  reads the data member bool QQuickParticleEmitter::m_overwrite
    return self.uglySide.call(
        'ritual_get_21QQuickParticleEmitter11m_overwrite',
    )

  @m_pulseLeft.GET
  def _getM_pulseLeft(self) -> int:
    """
    Reads Qt's data member 'int QQuickParticleEmitter::m_pulseLeft'.
    """
    #  reads the data member int QQuickParticleEmitter::m_pulseLeft
    return self.uglySide.call(
        'ritual_get_21QQuickParticleEmitter11m_pulseLeft',
    )

  @m_maxParticleCount.GET
  def _getM_maxParticleCount(self) -> int:
    """
    Reads Qt's data member 'int QQuickParticleEmitter::m_maxParticleCount'.
    """
    #  reads the data member int QQuickParticleEmitter::m_maxParticleCount
    return self.uglySide.call(
        'ritual_get_21QQuickParticleEmitter18m_maxParticleCount',
    )

  @m_velocity_from_movement.GET
  def _getM_velocity_from_movement(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickParticleEmitter::m_velocity_from_movement'.
    """
    #  reads the data member qreal
    #      QQuickParticleEmitter::m_velocity_from_movement
    return self.uglySide.call(
        'ritual_get_21QQuickParticleEmitter24m_velocity_from_movement',
    )

  @m_emitCap.GET
  def _getM_emitCap(self) -> int:
    """
    Reads Qt's data member 'int QQuickParticleEmitter::m_emitCap'.
    """
    #  reads the data member int QQuickParticleEmitter::m_emitCap
    return self.uglySide.call('ritual_get_21QQuickParticleEmitter9m_emitCap')

  @m_reset_last.GET
  def _getM_reset_last(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickParticleEmitter::m_reset_last'.
    """
    #  reads the data member bool QQuickParticleEmitter::m_reset_last
    return self.uglySide.call(
        'ritual_get_21QQuickParticleEmitter12m_reset_last',
    )

  @m_last_timestamp.GET
  def _getM_last_timestamp(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickParticleEmitter::m_last_timestamp'.
    """
    #  reads the data member qreal QQuickParticleEmitter::m_last_timestamp
    return self.uglySide.call(
        'ritual_get_21QQuickParticleEmitter16m_last_timestamp',
    )

  @m_last_emission.GET
  def _getM_last_emission(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickParticleEmitter::m_last_emission'.
    """
    #  reads the data member qreal QQuickParticleEmitter::m_last_emission
    return self.uglySide.call(
        'ritual_get_21QQuickParticleEmitter15m_last_emission',
    )

  @m_last_emitter.GET
  def _getM_last_emitter(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickParticleEmitter::m_last_emitter' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickParticleEmitter. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QQuickParticleEmitter::m_last_emitter
    address = self.uglySide.call(
        'ritual_get_21QQuickParticleEmitter14m_last_emitter',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_last_last_emitter.GET
  def _getM_last_last_emitter(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF
    QQuickParticleEmitter::m_last_last_emitter' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickParticleEmitter. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF
    #      QQuickParticleEmitter::m_last_last_emitter
    address = self.uglySide.call(
        'ritual_get_21QQuickParticleEmitter19m_last_last_emitter',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_group.GET
  def _getM_group(self) -> str:
    """
    Reads Qt's data member 'QString QQuickParticleEmitter::m_group'.
    """
    #  reads the data member QString QQuickParticleEmitter::m_group
    return self.uglySide.call('ritual_get_21QQuickParticleEmitter7m_group')

  @m_groupIdNeedRecalculation.GET
  def _getM_groupIdNeedRecalculation(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickParticleEmitter::m_groupIdNeedRecalculation'.
    """
    #  reads the data member bool
    #      QQuickParticleEmitter::m_groupIdNeedRecalculation
    return self.uglySide.call(
        'ritual_get_21QQuickParticleEmitter26m_groupIdNeedRecalculation',
    )

  @m_groupId.GET
  def _getM_groupId(self) -> int:
    """
    Reads Qt's data member 'QQuickParticleGroupData::ID
    QQuickParticleEmitter::m_groupId'.
    """
    #  reads the data member QQuickParticleGroupData::ID
    #      QQuickParticleEmitter::m_groupId
    return self.uglySide.call('ritual_get_21QQuickParticleEmitter9m_groupId')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickParticleEmitter::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickParticleEmitter::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuickParticleEmitter10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def enabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickParticleEmitter::enabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticleemitter.html#enabled
    """
    #  bool QQuickParticleEmitter::enabled() const
    return self.uglySide.call('ritual_ZNK21QQuickParticleEmitter7enabledEv')

  def particlesPerSecond(self) -> float:
    """
    Calls Qt's 'qreal QQuickParticleEmitter::particlesPerSecond() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#particlesPerSecond
    """
    #  qreal QQuickParticleEmitter::particlesPerSecond() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickParticleEmitter18particlesPerSecondEv',
    )

  def particleDuration(self) -> int:
    """
    Calls Qt's 'int QQuickParticleEmitter::particleDuration() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#particleDuration
    """
    #  int QQuickParticleEmitter::particleDuration() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickParticleEmitter16particleDurationEv',
    )

  def system(self) -> Optional[QQuickParticleSystem]:
    """
    Calls Qt's 'QQuickParticleSystem *QQuickParticleEmitter::system() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticleemitter.html#system

    Returns
    -------

    Optional[QQuickParticleSystem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickParticleSystem *QQuickParticleEmitter::system() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuickParticleEmitter6systemEv',
    )
    from . import QQuickParticleSystem
    return QQuickParticleSystem._cuteAt(address)

  def group(self) -> str:
    """
    Calls Qt's 'QString QQuickParticleEmitter::group() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticleemitter.html#group

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickParticleEmitter::group() const
    return self.uglySide.call('ritual_ZNK21QQuickParticleEmitter5groupEv')

  def groupId(self) -> int:
    """
    Calls Qt's 'QQuickParticleGroupData::ID QQuickParticleEmitter::groupId()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticleemitter.html#groupId
    """
    #  QQuickParticleGroupData::ID QQuickParticleEmitter::groupId() const
    return self.uglySide.call('ritual_ZNK21QQuickParticleEmitter7groupIdEv')

  def particleDurationVariation(self) -> int:
    """
    Calls Qt's 'int QQuickParticleEmitter::particleDurationVariation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html
    """
    #  int QQuickParticleEmitter::particleDurationVariation() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickParticleEmitter25particleDurationVariationEv',
    )

  def velocityFromMovement(self) -> float:
    """
    Calls Qt's 'qreal QQuickParticleEmitter::velocityFromMovement() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#velocityFromMovement
    """
    #  qreal QQuickParticleEmitter::velocityFromMovement() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickParticleEmitter20velocityFromMovementEv',
    )

  def particleCount(self) -> int:
    """
    Calls Qt's 'int QQuickParticleEmitter::particleCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#particleCount
    """
    #  int QQuickParticleEmitter::particleCount() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickParticleEmitter13particleCountEv',
    )

  def extruder(self) -> Optional[QQuickParticleExtruder]:
    """
    Calls Qt's 'QQuickParticleExtruder *QQuickParticleEmitter::extruder()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#extruder

    Returns
    -------

    Optional[QQuickParticleExtruder]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickParticleExtruder *QQuickParticleEmitter::extruder() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuickParticleEmitter8extruderEv',
    )
    from . import QQuickParticleExtruder
    return QQuickParticleExtruder._cuteAt(address)

  def particleSize(self) -> float:
    """
    Calls Qt's 'qreal QQuickParticleEmitter::particleSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#particleSize
    """
    #  qreal QQuickParticleEmitter::particleSize() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickParticleEmitter12particleSizeEv',
    )

  def particleEndSize(self) -> float:
    """
    Calls Qt's 'qreal QQuickParticleEmitter::particleEndSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#particleEndSize
    """
    #  qreal QQuickParticleEmitter::particleEndSize() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickParticleEmitter15particleEndSizeEv',
    )

  def particleSizeVariation(self) -> float:
    """
    Calls Qt's 'qreal QQuickParticleEmitter::particleSizeVariation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#particleSizeVariation
    """
    #  qreal QQuickParticleEmitter::particleSizeVariation() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickParticleEmitter21particleSizeVariationEv',
    )

  def velocity(self) -> Optional[QQuickDirection]:
    """
    Calls Qt's 'QQuickDirection *QQuickParticleEmitter::velocity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#velocity

    Returns
    -------

    Optional[QQuickDirection]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickDirection *QQuickParticleEmitter::velocity() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuickParticleEmitter8velocityEv',
    )
    from . import QQuickDirection
    return QQuickDirection._cuteAt(address)

  def acceleration(self) -> Optional[QQuickDirection]:
    """
    Calls Qt's 'QQuickDirection *QQuickParticleEmitter::acceleration()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#acceleration

    Returns
    -------

    Optional[QQuickDirection]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickDirection *QQuickParticleEmitter::acceleration() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuickParticleEmitter12accelerationEv',
    )
    from . import QQuickDirection
    return QQuickDirection._cuteAt(address)

  def maxParticleCount(self) -> int:
    """
    Calls Qt's 'int QQuickParticleEmitter::maxParticleCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#maxParticleCount
    """
    #  int QQuickParticleEmitter::maxParticleCount() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickParticleEmitter16maxParticleCountEv',
    )

  def startTime(self) -> int:
    """
    Calls Qt's 'int QQuickParticleEmitter::startTime() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#startTime
    """
    #  int QQuickParticleEmitter::startTime() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickParticleEmitter9startTimeEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_particlesPerSecond.SET
  def _setM_particlesPerSecond(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickParticleEmitter::m_particlesPerSecond'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_particlesPerSecond', value, int, float)
    #  writes the data member qreal
    #      QQuickParticleEmitter::m_particlesPerSecond
    self.uglySide.call(
        'ritual_set_21QQuickParticleEmitter20m_particlesPerSecond', value,
    )

  @m_particleDuration.SET
  def _setM_particleDuration(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickParticleEmitter::m_particleDuration'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_particleDuration', value, int)
    #  writes the data member int QQuickParticleEmitter::m_particleDuration
    self.uglySide.call(
        'ritual_set_21QQuickParticleEmitter18m_particleDuration', value,
    )

  @m_particleDurationVariation.SET
  def _setM_particleDurationVariation(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickParticleEmitter::m_particleDurationVariation'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_particleDurationVariation', value, int)
    #  writes the data member int
    #      QQuickParticleEmitter::m_particleDurationVariation
    self.uglySide.call(
        'ritual_set_21QQuickParticleEmitter27m_particleDurationVariation',
        value,
    )

  @m_enabled.SET
  def _setM_enabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickParticleEmitter::m_enabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_enabled', value, bool)
    #  writes the data member bool QQuickParticleEmitter::m_enabled
    self.uglySide.call('ritual_set_21QQuickParticleEmitter9m_enabled', value)

  @m_system.SET
  def _setM_system(self, value: QQuickParticleSystem) -> None:
    """
    Writes Qt's data member 'QQuickParticleSystem *
    QQuickParticleEmitter::m_system'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickParticleSystem
    if not isinstance(value, (QQuickParticleSystem, NoneType)):
      raise TypeException('m_system', value, QQuickParticleSystem, NoneType)
    #  writes the data member QQuickParticleSystem *
    #      QQuickParticleEmitter::m_system
    self.uglySide.call(
        'ritual_set_21QQuickParticleEmitter8m_system',
        self._addressOf(value),
    )

  @m_extruder.SET
  def _setM_extruder(self, value: QQuickParticleExtruder) -> None:
    """
    Writes Qt's data member 'QQuickParticleExtruder *
    QQuickParticleEmitter::m_extruder'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickParticleExtruder
    if not isinstance(value, (QQuickParticleExtruder, NoneType)):
      raise TypeException(
          'm_extruder', value, QQuickParticleExtruder, NoneType)
    #  writes the data member QQuickParticleExtruder *
    #      QQuickParticleEmitter::m_extruder
    self.uglySide.call(
        'ritual_set_21QQuickParticleEmitter10m_extruder',
        self._addressOf(value),
    )

  @m_defaultExtruder.SET
  def _setM_defaultExtruder(self, value: QQuickParticleExtruder) -> None:
    """
    Writes Qt's data member 'QQuickParticleExtruder *
    QQuickParticleEmitter::m_defaultExtruder'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickParticleExtruder
    if not isinstance(value, (QQuickParticleExtruder, NoneType)):
      raise TypeException(
          'm_defaultExtruder', value, QQuickParticleExtruder, NoneType)
    #  writes the data member QQuickParticleExtruder *
    #      QQuickParticleEmitter::m_defaultExtruder
    self.uglySide.call(
        'ritual_set_21QQuickParticleEmitter17m_defaultExtruder',
        self._addressOf(value),
    )

  @m_velocity.SET
  def _setM_velocity(self, value: QQuickDirection) -> None:
    """
    Writes Qt's data member 'QQuickDirection *
    QQuickParticleEmitter::m_velocity'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickDirection
    if not isinstance(value, (QQuickDirection, NoneType)):
      raise TypeException('m_velocity', value, QQuickDirection, NoneType)
    #  writes the data member QQuickDirection *
    #      QQuickParticleEmitter::m_velocity
    self.uglySide.call(
        'ritual_set_21QQuickParticleEmitter10m_velocity',
        self._addressOf(value),
    )

  @m_acceleration.SET
  def _setM_acceleration(self, value: QQuickDirection) -> None:
    """
    Writes Qt's data member 'QQuickDirection *
    QQuickParticleEmitter::m_acceleration'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickDirection
    if not isinstance(value, (QQuickDirection, NoneType)):
      raise TypeException('m_acceleration', value, QQuickDirection, NoneType)
    #  writes the data member QQuickDirection *
    #      QQuickParticleEmitter::m_acceleration
    self.uglySide.call(
        'ritual_set_21QQuickParticleEmitter14m_acceleration',
        self._addressOf(value),
    )

  @m_particleSize.SET
  def _setM_particleSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickParticleEmitter::m_particleSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_particleSize', value, int, float)
    #  writes the data member qreal QQuickParticleEmitter::m_particleSize
    self.uglySide.call(
        'ritual_set_21QQuickParticleEmitter14m_particleSize', value,
    )

  @m_particleEndSize.SET
  def _setM_particleEndSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickParticleEmitter::m_particleEndSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_particleEndSize', value, int, float)
    #  writes the data member qreal QQuickParticleEmitter::m_particleEndSize
    self.uglySide.call(
        'ritual_set_21QQuickParticleEmitter17m_particleEndSize', value,
    )

  @m_particleSizeVariation.SET
  def _setM_particleSizeVariation(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickParticleEmitter::m_particleSizeVariation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_particleSizeVariation', value, int, float)
    #  writes the data member qreal
    #      QQuickParticleEmitter::m_particleSizeVariation
    self.uglySide.call(
        'ritual_set_21QQuickParticleEmitter23m_particleSizeVariation', value,
    )

  @m_startTime.SET
  def _setM_startTime(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickParticleEmitter::m_startTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_startTime', value, int)
    #  writes the data member int QQuickParticleEmitter::m_startTime
    self.uglySide.call(
        'ritual_set_21QQuickParticleEmitter11m_startTime', value,
    )

  @m_overwrite.SET
  def _setM_overwrite(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickParticleEmitter::m_overwrite'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_overwrite', value, bool)
    #  writes the data member bool QQuickParticleEmitter::m_overwrite
    self.uglySide.call(
        'ritual_set_21QQuickParticleEmitter11m_overwrite', value,
    )

  @m_pulseLeft.SET
  def _setM_pulseLeft(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickParticleEmitter::m_pulseLeft'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_pulseLeft', value, int)
    #  writes the data member int QQuickParticleEmitter::m_pulseLeft
    self.uglySide.call(
        'ritual_set_21QQuickParticleEmitter11m_pulseLeft', value,
    )

  @m_maxParticleCount.SET
  def _setM_maxParticleCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickParticleEmitter::m_maxParticleCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxParticleCount', value, int)
    #  writes the data member int QQuickParticleEmitter::m_maxParticleCount
    self.uglySide.call(
        'ritual_set_21QQuickParticleEmitter18m_maxParticleCount', value,
    )

  @m_velocity_from_movement.SET
  def _setM_velocity_from_movement(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickParticleEmitter::m_velocity_from_movement'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_velocity_from_movement', value, int, float)
    #  writes the data member qreal
    #      QQuickParticleEmitter::m_velocity_from_movement
    self.uglySide.call(
        'ritual_set_21QQuickParticleEmitter24m_velocity_from_movement',
        value,
    )

  @m_emitCap.SET
  def _setM_emitCap(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickParticleEmitter::m_emitCap'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_emitCap', value, int)
    #  writes the data member int QQuickParticleEmitter::m_emitCap
    self.uglySide.call('ritual_set_21QQuickParticleEmitter9m_emitCap', value)

  @m_reset_last.SET
  def _setM_reset_last(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickParticleEmitter::m_reset_last'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_reset_last', value, bool)
    #  writes the data member bool QQuickParticleEmitter::m_reset_last
    self.uglySide.call(
        'ritual_set_21QQuickParticleEmitter12m_reset_last', value,
    )

  @m_last_timestamp.SET
  def _setM_last_timestamp(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickParticleEmitter::m_last_timestamp'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_last_timestamp', value, int, float)
    #  writes the data member qreal QQuickParticleEmitter::m_last_timestamp
    self.uglySide.call(
        'ritual_set_21QQuickParticleEmitter16m_last_timestamp', value,
    )

  @m_last_emission.SET
  def _setM_last_emission(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickParticleEmitter::m_last_emission'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_last_emission', value, int, float)
    #  writes the data member qreal QQuickParticleEmitter::m_last_emission
    self.uglySide.call(
        'ritual_set_21QQuickParticleEmitter15m_last_emission', value,
    )

  @m_last_emitter.SET
  def _setM_last_emitter(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickParticleEmitter::m_last_emitter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_last_emitter', value, QPointF)
    #  writes the data member QPointF QQuickParticleEmitter::m_last_emitter
    self.uglySide.call(
        'ritual_set_21QQuickParticleEmitter14m_last_emitter',
        self._valueOf(value, 'QPointF'),
    )

  @m_last_last_emitter.SET
  def _setM_last_last_emitter(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QQuickParticleEmitter::m_last_last_emitter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_last_last_emitter', value, QPointF)
    #  writes the data member QPointF
    #      QQuickParticleEmitter::m_last_last_emitter
    self.uglySide.call(
        'ritual_set_21QQuickParticleEmitter19m_last_last_emitter',
        self._valueOf(value, 'QPointF'),
    )

  @m_group.SET
  def _setM_group(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickParticleEmitter::m_group'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_group', value, str)
    #  writes the data member QString QQuickParticleEmitter::m_group
    self.uglySide.call('ritual_set_21QQuickParticleEmitter7m_group', value)

  @m_groupIdNeedRecalculation.SET
  def _setM_groupIdNeedRecalculation(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickParticleEmitter::m_groupIdNeedRecalculation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_groupIdNeedRecalculation', value, bool)
    #  writes the data member bool
    #      QQuickParticleEmitter::m_groupIdNeedRecalculation
    self.uglySide.call(
        'ritual_set_21QQuickParticleEmitter26m_groupIdNeedRecalculation',
        value,
    )

  @m_groupId.SET
  def _setM_groupId(self, value: int) -> None:
    """
    Writes Qt's data member 'QQuickParticleGroupData::ID
    QQuickParticleEmitter::m_groupId'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_groupId', value, int)
    #  writes the data member QQuickParticleGroupData::ID
    #      QQuickParticleEmitter::m_groupId
    self.uglySide.call('ritual_set_21QQuickParticleEmitter9m_groupId', value)

  @overload(float)
  def setVelocityFromMovement(self, s: float) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::setVelocityFromMovement(qreal
    s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#setVelocityFromMovement

    Parameters
    ----------

    s : float
      Passed on as it is.
    """
    #  void QQuickParticleEmitter::setVelocityFromMovement(qreal s)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter23setVelocityFromMovementEd', s,
    )

  @overload(bool)
  def setEnabled(self, arg: bool) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::setEnabled(bool arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#setEnabled

    Parameters
    ----------

    arg : bool
      Passed on as it is.
    """
    #  void QQuickParticleEmitter::setEnabled(bool arg)
    self.uglySide.call('ritual_ZN21QQuickParticleEmitter10setEnabledEb', arg)

  @overload(float)
  def setParticlesPerSecond(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::setParticlesPerSecond(qreal
    arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#setParticlesPerSecond

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickParticleEmitter::setParticlesPerSecond(qreal arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter21setParticlesPerSecondEd', arg,
    )

  @overload(int)
  def setParticleDuration(self, arg: int) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::setParticleDuration(int arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#setParticleDuration

    Parameters
    ----------

    arg : int
      Passed on as it is.
    """
    #  void QQuickParticleEmitter::setParticleDuration(int arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter19setParticleDurationEi', arg,
    )

  @overload(QQuickParticleSystem)
  @overload(NoneType)
  def setSystem(self, arg: Optional[QQuickParticleSystem]) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::setSystem(QQuickParticleSystem
    *arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#setSystem

    Parameters
    ----------

    arg : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParticleEmitter::setSystem(QQuickParticleSystem *arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter9setSystemEP20QQuickParticleSystem',
        self._addressOf(arg),
    )

  @overload(str)
  def setGroup(self, arg: str) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::setGroup(const QString &arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#setGroup

    Parameters
    ----------

    arg : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickParticleEmitter::setGroup(const QString &arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter8setGroupERK7QString', arg,
    )

  @overload(int)
  def setParticleDurationVariation(self, arg: int) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::setParticleDurationVariation(int
    arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html

    Parameters
    ----------

    arg : int
      Passed on as it is.
    """
    #  void QQuickParticleEmitter::setParticleDurationVariation(int arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter28setParticleDurationVariationEi',
        arg,
    )

  @overload(QQuickParticleExtruder)
  @overload(NoneType)
  def setExtruder(self, arg: Optional[QQuickParticleExtruder]) -> None:
    """
    Calls Qt's 'void
    QQuickParticleEmitter::setExtruder(QQuickParticleExtruder *arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#setExtruder

    Parameters
    ----------

    arg : Optional[QQuickParticleExtruder]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParticleEmitter::setExtruder(QQuickParticleExtruder *arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter11setExtruderEP22QQuickParticleExt'
        'ruder',
        self._addressOf(arg),
    )

  @overload(float)
  def setParticleSize(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::setParticleSize(qreal arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#setParticleSize

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickParticleEmitter::setParticleSize(qreal arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter15setParticleSizeEd', arg,
    )

  @overload(float)
  def setParticleEndSize(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::setParticleEndSize(qreal arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#setParticleEndSize

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickParticleEmitter::setParticleEndSize(qreal arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter18setParticleEndSizeEd', arg,
    )

  @overload(float)
  def setParticleSizeVariation(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::setParticleSizeVariation(qreal
    arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickParticleEmitter::setParticleSizeVariation(qreal arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter24setParticleSizeVariationEd', arg,
    )

  @overload(QQuickDirection)
  @overload(NoneType)
  def setVelocity(self, arg: Optional[QQuickDirection]) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::setVelocity(QQuickDirection
    *arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#setVelocity

    Parameters
    ----------

    arg : Optional[QQuickDirection]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParticleEmitter::setVelocity(QQuickDirection *arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter11setVelocityEP15QQuickDirection',
        self._addressOf(arg),
    )

  @overload(QQuickDirection)
  @overload(NoneType)
  def setAcceleration(self, arg: Optional[QQuickDirection]) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::setAcceleration(QQuickDirection
    *arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#setAcceleration

    Parameters
    ----------

    arg : Optional[QQuickDirection]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParticleEmitter::setAcceleration(QQuickDirection *arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter15setAccelerationEP15QQuickDirecti'
        'on',
        self._addressOf(arg),
    )

  @overload(int)
  def setMaxParticleCount(self, arg: int) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::setMaxParticleCount(int arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#setMaxParticleCount

    Parameters
    ----------

    arg : int
      Passed on as it is.
    """
    #  void QQuickParticleEmitter::setMaxParticleCount(int arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter19setMaxParticleCountEi', arg,
    )

  @overload(int)
  def setStartTime(self, arg: int) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::setStartTime(int arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#setStartTime

    Parameters
    ----------

    arg : int
      Passed on as it is.
    """
    #  void QQuickParticleEmitter::setStartTime(int arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter12setStartTimeEi', arg,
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

  @overload()
  @overload(QQuickItem)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuickItem] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuickParticleEmitter::QQuickParticleEmitter(QQuickItem *parent)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#QQuickParticleEmitter

    Parameters
    ----------

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickParticleEmitter::QQuickParticleEmitter(QQuickItem *parent)
    self._noteCreation(QQuickParticleEmitter, lambda: Rituals.callFrom(
        'QtQuickParticles',
        'ritual_ZN21QQuickParticleEmitterC1EP10QQuickItem',
        self._addressOf(parent),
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

  @overload(int)
  def emitWindow(self, timeStamp: int) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::emitWindow(int timeStamp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#emitWindow

    Parameters
    ----------

    timeStamp : int
      Passed on as it is.
    """
    #  void QQuickParticleEmitter::emitWindow(int timeStamp)
    ritual = 'ritual_ZN21QQuickParticleEmitter10emitWindowEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQuickParticleEmitter10emitWindowEi'
    self.uglySide.call(ritual, timeStamp)

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#componentComplete
    """
    #  void QQuickParticleEmitter::componentComplete()
    ritual = 'ritual_ZN21QQuickParticleEmitter17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQuickParticleEmitter17componentCompleteEv'
    self.uglySide.call(ritual)

  @overload(QList[QQuickV4ParticleData])
  def emitParticles(self, particles: QList[QQuickV4ParticleData]) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::emitParticles(const
    QList<QQuickV4ParticleData> &particles)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#emitParticles

    Parameters
    ----------

    particles : QList[QQuickV4ParticleData]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuickParticleEmitter::emitParticles(const
    #      QList<QQuickV4ParticleData> &particles)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter13emitParticlesERK5QListI20QQuickV'
        '4ParticleDataE',
        self._valueOf(particles),
    )

  @overload(float)
  def particlesPerSecondChanged(self, a0: float) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::particlesPerSecondChanged(qreal
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html

    Parameters
    ----------

    a0 : float
      Passed on as it is.
    """
    #  void QQuickParticleEmitter::particlesPerSecondChanged(qreal a0)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter25particlesPerSecondChangedEd', a0,
    )

  @overload(int)
  def particleDurationChanged(self, a0: int) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::particleDurationChanged(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#particleDurationChanged

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  void QQuickParticleEmitter::particleDurationChanged(int a0)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter23particleDurationChangedEi', a0,
    )

  @overload(bool)
  def enabledChanged(self, a0: bool) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::enabledChanged(bool a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#enabledChanged

    Parameters
    ----------

    a0 : bool
      Passed on as it is.
    """
    #  void QQuickParticleEmitter::enabledChanged(bool a0)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter14enabledChangedEb', a0,
    )

  @overload(QQuickParticleSystem)
  @overload(NoneType)
  def systemChanged(self, arg: Optional[QQuickParticleSystem]) -> None:
    """
    Calls Qt's 'void
    QQuickParticleEmitter::systemChanged(QQuickParticleSystem *arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#systemChanged

    Parameters
    ----------

    arg : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParticleEmitter::systemChanged(QQuickParticleSystem *arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter13systemChangedEP20QQuickParticleS'
        'ystem',
        self._addressOf(arg),
    )

  @overload(str)
  def groupChanged(self, arg: str) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::groupChanged(const QString
    &arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#groupChanged

    Parameters
    ----------

    arg : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickParticleEmitter::groupChanged(const QString &arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter12groupChangedERK7QString', arg,
    )

  @overload(int)
  def particleDurationVariationChanged(self, arg: int) -> None:
    """
    Calls Qt's 'void
    QQuickParticleEmitter::particleDurationVariationChanged(int arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html

    Parameters
    ----------

    arg : int
      Passed on as it is.
    """
    #  void QQuickParticleEmitter::particleDurationVariationChanged(int arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter32particleDurationVariationChanged'
        'Ei',
        arg,
    )

  @overload(QQuickParticleExtruder)
  @overload(NoneType)
  def extruderChanged(self, arg: Optional[QQuickParticleExtruder]) -> None:
    """
    Calls Qt's 'void
    QQuickParticleEmitter::extruderChanged(QQuickParticleExtruder *arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#extruderChanged

    Parameters
    ----------

    arg : Optional[QQuickParticleExtruder]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParticleEmitter::extruderChanged(QQuickParticleExtruder
    #      *arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter15extruderChangedEP22QQuickParticl'
        'eExtruder',
        self._addressOf(arg),
    )

  @overload(float)
  def particleSizeChanged(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::particleSizeChanged(qreal arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#particleSizeChanged

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickParticleEmitter::particleSizeChanged(qreal arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter19particleSizeChangedEd', arg,
    )

  @overload(float)
  def particleEndSizeChanged(self, arg: float) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::particleEndSizeChanged(qreal
    arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#particleEndSizeChanged

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickParticleEmitter::particleEndSizeChanged(qreal arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter22particleEndSizeChangedEd', arg,
    )

  @overload(float)
  def particleSizeVariationChanged(self, arg: float) -> None:
    """
    Calls Qt's 'void
    QQuickParticleEmitter::particleSizeVariationChanged(qreal arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html

    Parameters
    ----------

    arg : float
      Passed on as it is.
    """
    #  void QQuickParticleEmitter::particleSizeVariationChanged(qreal arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter28particleSizeVariationChangedEd',
        arg,
    )

  @overload(QQuickDirection)
  @overload(NoneType)
  def velocityChanged(self, arg: Optional[QQuickDirection]) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::velocityChanged(QQuickDirection
    *arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#velocityChanged

    Parameters
    ----------

    arg : Optional[QQuickDirection]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParticleEmitter::velocityChanged(QQuickDirection *arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter15velocityChangedEP15QQuickDirecti'
        'on',
        self._addressOf(arg),
    )

  @overload(QQuickDirection)
  @overload(NoneType)
  def accelerationChanged(self, arg: Optional[QQuickDirection]) -> None:
    """
    Calls Qt's 'void
    QQuickParticleEmitter::accelerationChanged(QQuickDirection *arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#accelerationChanged

    Parameters
    ----------

    arg : Optional[QQuickDirection]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParticleEmitter::accelerationChanged(QQuickDirection *arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter19accelerationChangedEP15QQuickDir'
        'ection',
        self._addressOf(arg),
    )

  @overload(int)
  def maximumEmittedChanged(self, arg: int) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::maximumEmittedChanged(int arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#maximumEmittedChanged

    Parameters
    ----------

    arg : int
      Passed on as it is.
    """
    #  void QQuickParticleEmitter::maximumEmittedChanged(int arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter21maximumEmittedChangedEi', arg,
    )

  def particleCountChanged(self) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::particleCountChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#particleCountChanged
    """
    #  void QQuickParticleEmitter::particleCountChanged()
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter20particleCountChangedEv',
    )

  def velocityFromMovementChanged(self) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::velocityFromMovementChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html
    """
    #  void QQuickParticleEmitter::velocityFromMovementChanged()
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter27velocityFromMovementChangedEv',
    )

  @overload(int)
  def startTimeChanged(self, arg: int) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::startTimeChanged(int arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#startTimeChanged

    Parameters
    ----------

    arg : int
      Passed on as it is.
    """
    #  void QQuickParticleEmitter::startTimeChanged(int arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter16startTimeChangedEi', arg,
    )

  @overload(int)
  def pulse(self, milliseconds: int) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::pulse(int milliseconds)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticleemitter.html#pulse

    Parameters
    ----------

    milliseconds : int
      Passed on as it is.
    """
    #  void QQuickParticleEmitter::pulse(int milliseconds)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter5pulseEi', milliseconds,
    )

  @overload(int)
  def burst(self, num: int) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::burst(int num)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticleemitter.html#burst

    Parameters
    ----------

    num : int
      Passed on as it is.
    """
    #  void QQuickParticleEmitter::burst(int num)
    self.uglySide.call('ritual_ZN21QQuickParticleEmitter5burstEi', num)

  @overload(int, float, float)
  def burst(self, num: int, x: float, y: float) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::burst(int num, qreal x, qreal
    y)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticleemitter.html#burst

    Parameters
    ----------

    num : int
      Passed on as it is.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QQuickParticleEmitter::burst(int num, qreal x, qreal y)
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter5burstEidd', num, x, y,
    )

  def reset(self) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticleemitter.html#reset
    """
    #  void QQuickParticleEmitter::reset()
    ritual = 'ritual_ZN21QQuickParticleEmitter5resetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQuickParticleEmitter5resetEv'
    self.uglySide.call(ritual)

  def reclaculateGroupId(self) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::reclaculateGroupId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#reclaculateGroupId
    """
    #  void QQuickParticleEmitter::reclaculateGroupId() const
    self.uglySide.call(
        'ritual_ZNK21QQuickParticleEmitter18reclaculateGroupIdEv',
    )

  def effectiveExtruder(self) -> Optional[QQuickParticleExtruder]:
    """
    Calls Qt's 'QQuickParticleExtruder
    *QQuickParticleEmitter::effectiveExtruder()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#effectiveExtruder

    Returns
    -------

    Optional[QQuickParticleExtruder]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickParticleExtruder *QQuickParticleEmitter::effectiveExtruder()
    address = self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter17effectiveExtruderEv',
    )
    from . import QQuickParticleExtruder
    return QQuickParticleExtruder._cuteAt(address)

  def isEmitConnected(self) -> bool:
    """
    Calls Qt's 'bool QQuickParticleEmitter::isEmitConnected()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html#isEmitConnected
    """
    #  bool QQuickParticleEmitter::isEmitConnected()
    return self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter15isEmitConnectedEv',
    )

  def callSystemEmittersChanged(self) -> None:
    """
    Calls Qt's 'void QQuickParticleEmitter::callSystemEmittersChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticleemitter.html
    """
    #  void QQuickParticleEmitter::callSystemEmittersChanged()
    self.uglySide.call(
        'ritual_ZN21QQuickParticleEmitter25callSystemEmittersChangedEv',
    )
