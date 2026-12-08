"""
QQuick3DParticleSystem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticlesystem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DParticleSystem to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QMap, QMetaObject
from ..QtQuick3D import QQuick3DNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QPRand, QQuick3DParticle, QQuick3DParticleAffector
  from . import QQuick3DParticleData, QQuick3DParticleDataCurrent
  from . import QQuick3DParticleEmitter, QQuick3DParticleModelBlendParticle
  from . import QQuick3DParticleModelParticle, QQuick3DParticleSpriteParticle
  from . import QQuick3DParticleSystemLogging
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DParticle = WAIT['QQuick3DParticle']
  QQuick3DParticleAffector = WAIT['QQuick3DParticleAffector']
  QQuick3DParticleData = WAIT['QQuick3DParticleData']
  QQuick3DParticleDataCurrent = WAIT['QQuick3DParticleDataCurrent']
  QQuick3DParticleEmitter = WAIT['QQuick3DParticleEmitter']
  QQuick3DParticleModelBlendParticle = WAIT['QQuick3DParticleModelBlendParticle']
  QQuick3DParticleModelParticle = WAIT['QQuick3DParticleModelParticle']
  QQuick3DParticleSpriteParticle = WAIT['QQuick3DParticleSpriteParticle']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DParticleSystem(QQuick3DNode):
  """
  The cute side of Qt's QQuick3DParticleSystem: a plain Python object
  standing in front of one C++ QQuick3DParticleSystem.

  It is built on the cute 'QQuick3DNode', as Qt's QQuick3DParticleSystem is
  built on Qt's QQuick3DNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DParticleSystem that has a ritual and that
  Python can call so far, 52 names in all: 'metaObject', 'tr', 'isRunning',
  'isPaused', 'startTime', 'time', 'useRandomSeed', 'seed', 'particleCount',
  'logging', 'loggingData', 'registerParticle', 'unRegisterParticle',
  'registerParticleEmitter', 'unRegisterParticleEmitter',
  'registerParticleAffector', 'unRegisterParticleAffector',
  'updateCurrentTime', 'rand', 'isShared', 'currentTime', 'reset',
  'setRunning', 'setPaused', 'setStartTime', 'setTime', 'setUseRandomSeed',
  'setSeed', 'setLogging', 'setEditorTime', 'runningChanged',
  'pausedChanged', 'timeChanged', 'startTimeChanged', 'useRandomSeedChanged',
  'seedChanged', 'loggingChanged', 'loggingDataChanged', 'componentComplete',
  'updateLoggingData', 'resetLoggingVariables', 'doSeedRandomization',
  'refresh', 'markDirty', 'processModelParticle', 'processSpriteParticle',
  'processModelBlendParticle', 'processParticleCommon',
  'processParticleFadeInOut', 'processParticleAlignment',
  'isGloballyDisabled', 'isEditorModeOn'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QQuick3DParticleSystem that
  Python can read are attributes, 26 in all: 'm_running', 'm_paused',
  'm_initialized', 'm_componentComplete', 'm_animation', 'm_updateAnimation',
  'm_particles', 'm_emitters', 'm_trailEmitters', 'm_affectors',
  'm_connections', 'm_startTime', 'm_time', 'm_currentTime', 'm_editorTime',
  'm_perfTimer', 'm_timeAnimation', 'm_particlesMax', 'm_particlesUsed',
  'm_updates', 'm_useRandomSeed', 'm_seed', 'm_logging', 'm_loggingData',
  'm_rand', 'm_particleIdIndex'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DParticleSystem::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuick3DParticleSystem::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DParticleSystem::~QQuick3DParticleSystem()': the destructor:
    Python never removes a C++ QQuick3DParticleSystem.

  What has no ritual
  ------------------

  2 of the 58 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DParticleSystem is created at the first use, not by
    'QQuick3DParticleSystem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DParticleSystem.
  - Qt tells when it has removed the C++ QQuick3DParticleSystem. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The classes Qt writes inside QQuick3DParticleSystem, each a class in
  #  here as in C++.

  class TrailEmits(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DParticleSystem::TrailEmits: a plain Python
    object standing in front of one C++ QQuick3DParticleSystem::TrailEmits.

    C++ hands a QQuick3DParticleSystem::TrailEmits around as a copy, so every
    C++ QQuick3DParticleSystem::TrailEmits behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQuick3DParticleSystem::TrailEmits yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuick3DParticleSystem::TrailEmits that Python can read are attributes, 2
    in all: 'emitter', 'amount'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuick3DParticleSystem::TrailEmits::~TrailEmits()': the
      destructor: Python removes its C++ QQuick3DParticleSystem::TrailEmits
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQuick3DParticleSystem::TrailEmits is created at the first use,
      not by 'QQuick3DParticleSystem::TrailEmits(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DParticleSystem::TrailEmits back gives a
      copy the ritual made for Python, in a new cute
      QQuick3DParticleSystem::TrailEmits.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DParticleSystem::TrailEmits'

    #  Qt's '~QQuick3DParticleSystem::TrailEmits()'. Naming it makes this a
    #  value class: Python owns every C++ QQuick3DParticleSystem::TrailEmits
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN22QQuick3DParticleSystem10TrailEmitsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuick3DParticleSystem::TrailEmits, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    emitter = Field()
    amount = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @emitter.GET
    def _getEmitter(self) -> Optional[QQuick3DParticleTrailEmitter]:
      """
      Reads Qt's data member 'QQuick3DParticleTrailEmitter *
      QQuick3DParticleSystem::TrailEmits::emitter'.
      """
      #  reads the data member QQuick3DParticleTrailEmitter *
      #      QQuick3DParticleSystem::TrailEmits::emitter
      address = self.uglySide.call(
          'ritual_get_22QQuick3DParticleSystem10TrailEmits7emitter',
      )
      from . import QQuick3DParticleTrailEmitter
      return QQuick3DParticleTrailEmitter._cuteAt(address)

    @amount.GET
    def _getAmount(self) -> int:
      """
      Reads Qt's data member 'int
      QQuick3DParticleSystem::TrailEmits::amount'.
      """
      #  reads the data member int QQuick3DParticleSystem::TrailEmits::amount
      return self.uglySide.call(
          'ritual_get_22QQuick3DParticleSystem10TrailEmits6amount',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @emitter.SET
    def _setEmitter(self, value: QQuick3DParticleTrailEmitter) -> None:
      """
      Writes Qt's data member 'QQuick3DParticleTrailEmitter *
      QQuick3DParticleSystem::TrailEmits::emitter'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QQuick3DParticleTrailEmitter
      if not isinstance(value, (QQuick3DParticleTrailEmitter, NoneType)):
        raise TypeException(
            'emitter', value, QQuick3DParticleTrailEmitter, NoneType)
      #  writes the data member QQuick3DParticleTrailEmitter *
      #      QQuick3DParticleSystem::TrailEmits::emitter
      self.uglySide.call(
          'ritual_set_22QQuick3DParticleSystem10TrailEmits7emitter',
          self._addressOf(value),
      )

    @amount.SET
    def _setAmount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuick3DParticleSystem::TrailEmits::amount'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('amount', value, int)
      #  writes the data member int
      #      QQuick3DParticleSystem::TrailEmits::amount
      self.uglySide.call(
          'ritual_set_22QQuick3DParticleSystem10TrailEmits6amount', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TrailEmits:
      """
      Gives a new QQuick3DParticleSystem::TrailEmits made by Qt's copy
      constructor: a C++ QQuick3DParticleSystem::TrailEmits of its own, which
      Python owns, holding what this one holds.
      """
      return QQuick3DParticleSystem.TrailEmits(self)

    def __deepcopy__(self, memo: dict) -> TrailEmits:
      """As '__copy__': C++ copies a QQuick3DParticleSystem::TrailEmits whole."""
      return QQuick3DParticleSystem.TrailEmits(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DParticleSystem::TrailEmits::TrailEmits()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticlesystem-trailemits.html
      """
      #  QQuick3DParticleSystem::TrailEmits::TrailEmits()
      self._noteCreation(
          QQuick3DParticleSystem.TrailEmits, lambda: Rituals.callFrom(
              'QtQuick3DParticles',
              'ritual_ZN22QQuick3DParticleSystem10TrailEmitsC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuick3DParticleSystem.TrailEmits) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DParticleSystem::TrailEmits::TrailEmits(const
      QQuick3DParticleSystem::TrailEmits &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticlesystem-trailemits.html

      Parameters
      ----------

      other : QQuick3DParticleSystem.TrailEmits
        Passed on as a value: Qt reads the C++
        QQuick3DParticleSystem::TrailEmits, which stays Python's own.
      """
      #  QQuick3DParticleSystem::TrailEmits::TrailEmits(const
      #      QQuick3DParticleSystem::TrailEmits &other)
      self._noteCreation(
          QQuick3DParticleSystem.TrailEmits, lambda: Rituals.callFrom(
              'QtQuick3DParticles',
              'ritual_ZN22QQuick3DParticleSystem10TrailEmitsC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<QQuick3DParticleSystem::TrailEmits>': the list of
  #  QQuick3DParticleSystem::TrailEmits, which 'QList[TrailEmits]' gives. It
  #  is made here, so that there is one as soon as there can be a
  #  QQuick3DParticleSystem::TrailEmits.
  QList.createSpecialization(
      TrailEmits, 'value',
      make='ritual_list_make_QQuick3DParticleSystem__TrailEmits',
      add='ritual_list_add_QQuick3DParticleSystem__TrailEmits',
      size='ritual_list_size_QQuick3DParticleSystem__TrailEmits',
      at='ritual_list_at_QQuick3DParticleSystem__TrailEmits',
      drop='ritual_list_drop_QQuick3DParticleSystem__TrailEmits',
  )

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
    Calls Qt's 'QString QQuick3DParticleSystem::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dparticlesystem.html#tr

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
    #  QString QQuick3DParticleSystem::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtQuick3DParticles', 'ritual_ZN22QQuick3DParticleSystem2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def isGloballyDisabled() -> bool:
    """
    Calls Qt's 'bool QQuick3DParticleSystem::isGloballyDisabled()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#isGloballyDisabled
    """
    #  bool QQuick3DParticleSystem::isGloballyDisabled()
    return Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN22QQuick3DParticleSystem18isGloballyDisabledEv',
    )

  @staticmethod
  def isEditorModeOn() -> bool:
    """
    Calls Qt's 'bool QQuick3DParticleSystem::isEditorModeOn()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#isEditorModeOn
    """
    #  bool QQuick3DParticleSystem::isEditorModeOn()
    return Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN22QQuick3DParticleSystem14isEditorModeOnEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DParticleSystem'
  #  The signals Qt declares in QQuick3DParticleSystem, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'runningChanged', 'pausedChanged', 'timeChanged', 'startTimeChanged',
      'useRandomSeedChanged', 'seedChanged', 'loggingChanged',
      'loggingDataChanged',
  )

  #  What C++ makes a QQuick3DParticleSystem of, unasked, where a
  #  QQuick3DParticleSystem is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQuick3DParticleSystem is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQuick3DNode',)

  #  A C++ QQuick3DParticleSystem Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DParticleSystem'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DParticleSystem, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_running = Field()
  m_paused = Field()
  m_initialized = Field()
  m_componentComplete = Field()
  m_animation = Field()
  m_updateAnimation = Field()
  m_particles = Field()
  m_emitters = Field()
  m_trailEmitters = Field()
  m_affectors = Field()
  m_connections = Field()
  m_startTime = Field()
  m_time = Field()
  m_currentTime = Field()
  m_editorTime = Field()
  m_perfTimer = Field()
  m_timeAnimation = Field()
  m_particlesMax = Field()
  m_particlesUsed = Field()
  m_updates = Field()
  m_useRandomSeed = Field()
  m_seed = Field()
  m_logging = Field()
  m_loggingData = Field()
  m_rand = Field()
  m_particleIdIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_running.GET
  def _getM_running(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DParticleSystem::m_running'.
    """
    #  reads the data member bool QQuick3DParticleSystem::m_running
    return self.uglySide.call(
        'ritual_get_22QQuick3DParticleSystem9m_running',
    )

  @m_paused.GET
  def _getM_paused(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DParticleSystem::m_paused'.
    """
    #  reads the data member bool QQuick3DParticleSystem::m_paused
    return self.uglySide.call('ritual_get_22QQuick3DParticleSystem8m_paused')

  @m_initialized.GET
  def _getM_initialized(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DParticleSystem::m_initialized'.
    """
    #  reads the data member bool QQuick3DParticleSystem::m_initialized
    return self.uglySide.call(
        'ritual_get_22QQuick3DParticleSystem13m_initialized',
    )

  @m_componentComplete.GET
  def _getM_componentComplete(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DParticleSystem::m_componentComplete'.
    """
    #  reads the data member bool QQuick3DParticleSystem::m_componentComplete
    return self.uglySide.call(
        'ritual_get_22QQuick3DParticleSystem19m_componentComplete',
    )

  @m_animation.GET
  def _getM_animation(self) -> Optional[QQuick3DParticleSystemAnimation]:
    """
    Reads Qt's data member 'QQuick3DParticleSystemAnimation *
    QQuick3DParticleSystem::m_animation'.
    """
    #  reads the data member QQuick3DParticleSystemAnimation *
    #      QQuick3DParticleSystem::m_animation
    address = self.uglySide.call(
        'ritual_get_22QQuick3DParticleSystem11m_animation',
    )
    from . import QQuick3DParticleSystemAnimation
    return QQuick3DParticleSystemAnimation._cuteAt(address)

  @m_updateAnimation.GET
  def _getM_updateAnimation(self) -> Optional[QQuick3DParticleSystemUpdate]:
    """
    Reads Qt's data member 'QQuick3DParticleSystemUpdate *
    QQuick3DParticleSystem::m_updateAnimation'.
    """
    #  reads the data member QQuick3DParticleSystemUpdate *
    #      QQuick3DParticleSystem::m_updateAnimation
    address = self.uglySide.call(
        'ritual_get_22QQuick3DParticleSystem17m_updateAnimation',
    )
    from . import QQuick3DParticleSystemUpdate
    return QQuick3DParticleSystemUpdate._cuteAt(address)

  @m_particles.GET
  def _getM_particles(self) -> QList[QQuick3DParticle]:
    """
    Reads Qt's data member 'QList<QQuick3DParticle *>
    QQuick3DParticleSystem::m_particles' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuick3DParticleSystem. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuick3DParticle *>
    #      QQuick3DParticleSystem::m_particles
    address = self.uglySide.call(
        'ritual_get_22QQuick3DParticleSystem11m_particles',
    )
    from . import QQuick3DParticle
    return QList[QQuick3DParticle]._cuteInside(address, self)

  @m_emitters.GET
  def _getM_emitters(self) -> QList[QQuick3DParticleEmitter]:
    """
    Reads Qt's data member 'QList<QQuick3DParticleEmitter *>
    QQuick3DParticleSystem::m_emitters' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuick3DParticleSystem. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuick3DParticleEmitter *>
    #      QQuick3DParticleSystem::m_emitters
    address = self.uglySide.call(
        'ritual_get_22QQuick3DParticleSystem10m_emitters',
    )
    from . import QQuick3DParticleEmitter
    return QList[QQuick3DParticleEmitter]._cuteInside(address, self)

  @m_trailEmitters.GET
  def _getM_trailEmitters(self) -> QList[QQuick3DParticleTrailEmitter]:
    """
    Reads Qt's data member 'QList<QQuick3DParticleTrailEmitter *>
    QQuick3DParticleSystem::m_trailEmitters' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DParticleSystem. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuick3DParticleTrailEmitter *>
    #      QQuick3DParticleSystem::m_trailEmitters
    address = self.uglySide.call(
        'ritual_get_22QQuick3DParticleSystem15m_trailEmitters',
    )
    from . import QQuick3DParticleTrailEmitter
    return QList[QQuick3DParticleTrailEmitter]._cuteInside(address, self)

  @m_affectors.GET
  def _getM_affectors(self) -> QList[QQuick3DParticleAffector]:
    """
    Reads Qt's data member 'QList<QQuick3DParticleAffector *>
    QQuick3DParticleSystem::m_affectors' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuick3DParticleSystem. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuick3DParticleAffector *>
    #      QQuick3DParticleSystem::m_affectors
    address = self.uglySide.call(
        'ritual_get_22QQuick3DParticleSystem11m_affectors',
    )
    from . import QQuick3DParticleAffector
    return QList[QQuick3DParticleAffector]._cuteInside(address, self)

  @m_connections.GET
  def _getM_connections(
      self,
  ) -> QMap[QQuick3DParticleAffector, QMetaObject.Connection]:
    """
    Reads Qt's data member 'QMap<QQuick3DParticleAffector *,
    QMetaObject::Connection> QQuick3DParticleSystem::m_connections' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuick3DParticleSystem. It keeps this object alive while it
    is held.
    """
    #  reads the data member QMap<QQuick3DParticleAffector *,
    #      QMetaObject::Connection> QQuick3DParticleSystem::m_connections
    address = self.uglySide.call(
        'ritual_get_22QQuick3DParticleSystem13m_connections',
    )
    return QMap[QQuick3DParticleAffector, QMetaObject.Connection]._cuteInside(address, self)

  @m_startTime.GET
  def _getM_startTime(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DParticleSystem::m_startTime'.
    """
    #  reads the data member int QQuick3DParticleSystem::m_startTime
    return self.uglySide.call(
        'ritual_get_22QQuick3DParticleSystem11m_startTime',
    )

  @m_time.GET
  def _getM_time(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DParticleSystem::m_time'.
    """
    #  reads the data member int QQuick3DParticleSystem::m_time
    return self.uglySide.call('ritual_get_22QQuick3DParticleSystem6m_time')

  @m_currentTime.GET
  def _getM_currentTime(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DParticleSystem::m_currentTime'.
    """
    #  reads the data member int QQuick3DParticleSystem::m_currentTime
    return self.uglySide.call(
        'ritual_get_22QQuick3DParticleSystem13m_currentTime',
    )

  @m_editorTime.GET
  def _getM_editorTime(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DParticleSystem::m_editorTime'.
    """
    #  reads the data member int QQuick3DParticleSystem::m_editorTime
    return self.uglySide.call(
        'ritual_get_22QQuick3DParticleSystem12m_editorTime',
    )

  @m_perfTimer.GET
  def _getM_perfTimer(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer
    QQuick3DParticleSystem::m_perfTimer' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuick3DParticleSystem. It keeps this object alive while it is held.
    """
    #  reads the data member QElapsedTimer
    #      QQuick3DParticleSystem::m_perfTimer
    address = self.uglySide.call(
        'ritual_get_22QQuick3DParticleSystem11m_perfTimer',
    )
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @m_timeAnimation.GET
  def _getM_timeAnimation(self) -> int:
    """
    Reads Qt's data member 'qint64 QQuick3DParticleSystem::m_timeAnimation'.
    """
    #  reads the data member qint64 QQuick3DParticleSystem::m_timeAnimation
    return self.uglySide.call(
        'ritual_get_22QQuick3DParticleSystem15m_timeAnimation',
    )

  @m_particlesMax.GET
  def _getM_particlesMax(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DParticleSystem::m_particlesMax'.
    """
    #  reads the data member int QQuick3DParticleSystem::m_particlesMax
    return self.uglySide.call(
        'ritual_get_22QQuick3DParticleSystem14m_particlesMax',
    )

  @m_particlesUsed.GET
  def _getM_particlesUsed(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DParticleSystem::m_particlesUsed'.
    """
    #  reads the data member int QQuick3DParticleSystem::m_particlesUsed
    return self.uglySide.call(
        'ritual_get_22QQuick3DParticleSystem15m_particlesUsed',
    )

  @m_updates.GET
  def _getM_updates(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DParticleSystem::m_updates'.
    """
    #  reads the data member int QQuick3DParticleSystem::m_updates
    return self.uglySide.call(
        'ritual_get_22QQuick3DParticleSystem9m_updates',
    )

  @m_useRandomSeed.GET
  def _getM_useRandomSeed(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DParticleSystem::m_useRandomSeed'.
    """
    #  reads the data member bool QQuick3DParticleSystem::m_useRandomSeed
    return self.uglySide.call(
        'ritual_get_22QQuick3DParticleSystem15m_useRandomSeed',
    )

  @m_seed.GET
  def _getM_seed(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DParticleSystem::m_seed'.
    """
    #  reads the data member int QQuick3DParticleSystem::m_seed
    return self.uglySide.call('ritual_get_22QQuick3DParticleSystem6m_seed')

  @m_logging.GET
  def _getM_logging(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DParticleSystem::m_logging'.
    """
    #  reads the data member bool QQuick3DParticleSystem::m_logging
    return self.uglySide.call(
        'ritual_get_22QQuick3DParticleSystem9m_logging',
    )

  @m_loggingData.GET
  def _getM_loggingData(self) -> Optional[QQuick3DParticleSystemLogging]:
    """
    Reads Qt's data member 'QQuick3DParticleSystemLogging *
    QQuick3DParticleSystem::m_loggingData'.
    """
    #  reads the data member QQuick3DParticleSystemLogging *
    #      QQuick3DParticleSystem::m_loggingData
    address = self.uglySide.call(
        'ritual_get_22QQuick3DParticleSystem13m_loggingData',
    )
    from . import QQuick3DParticleSystemLogging
    return QQuick3DParticleSystemLogging._cuteAt(address)

  @m_rand.GET
  def _getM_rand(self) -> QPRand:
    """
    Reads Qt's data member 'QPRand QQuick3DParticleSystem::m_rand' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuick3DParticleSystem. It keeps this object alive while it
    is held.
    """
    #  reads the data member QPRand QQuick3DParticleSystem::m_rand
    address = self.uglySide.call(
        'ritual_get_22QQuick3DParticleSystem6m_rand',
    )
    from . import QPRand
    return QPRand._cuteInside(address, self)

  @m_particleIdIndex.GET
  def _getM_particleIdIndex(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DParticleSystem::m_particleIdIndex'.
    """
    #  reads the data member int QQuick3DParticleSystem::m_particleIdIndex
    return self.uglySide.call(
        'ritual_get_22QQuick3DParticleSystem17m_particleIdIndex',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DParticleSystem::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DParticleSystem::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK22QQuick3DParticleSystem10metaObjectEv',
    )
    return QMetaObject._cuteAt(address)

  def isRunning(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DParticleSystem::isRunning() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#isRunning
    """
    #  bool QQuick3DParticleSystem::isRunning() const
    return self.uglySide.call(
        'ritual_ZNK22QQuick3DParticleSystem9isRunningEv',
    )

  def isPaused(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DParticleSystem::isPaused() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#isPaused
    """
    #  bool QQuick3DParticleSystem::isPaused() const
    return self.uglySide.call(
        'ritual_ZNK22QQuick3DParticleSystem8isPausedEv',
    )

  def startTime(self) -> int:
    """
    Calls Qt's 'int QQuick3DParticleSystem::startTime() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#startTime
    """
    #  int QQuick3DParticleSystem::startTime() const
    return self.uglySide.call(
        'ritual_ZNK22QQuick3DParticleSystem9startTimeEv',
    )

  def time(self) -> int:
    """
    Calls Qt's 'int QQuick3DParticleSystem::time() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dparticlesystem.html#time
    """
    #  int QQuick3DParticleSystem::time() const
    return self.uglySide.call('ritual_ZNK22QQuick3DParticleSystem4timeEv')

  def useRandomSeed(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DParticleSystem::useRandomSeed() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#useRandomSeed
    """
    #  bool QQuick3DParticleSystem::useRandomSeed() const
    return self.uglySide.call(
        'ritual_ZNK22QQuick3DParticleSystem13useRandomSeedEv',
    )

  def seed(self) -> int:
    """
    Calls Qt's 'int QQuick3DParticleSystem::seed() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dparticlesystem.html#seed
    """
    #  int QQuick3DParticleSystem::seed() const
    return self.uglySide.call('ritual_ZNK22QQuick3DParticleSystem4seedEv')

  def particleCount(self) -> int:
    """
    Calls Qt's 'int QQuick3DParticleSystem::particleCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#particleCount
    """
    #  int QQuick3DParticleSystem::particleCount() const
    return self.uglySide.call(
        'ritual_ZNK22QQuick3DParticleSystem13particleCountEv',
    )

  def logging(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DParticleSystem::logging() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#logging
    """
    #  bool QQuick3DParticleSystem::logging() const
    return self.uglySide.call('ritual_ZNK22QQuick3DParticleSystem7loggingEv')

  def loggingData(self) -> Optional[QQuick3DParticleSystemLogging]:
    """
    Calls Qt's 'QQuick3DParticleSystemLogging
    *QQuick3DParticleSystem::loggingData() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#loggingData

    Returns
    -------

    Optional[QQuick3DParticleSystemLogging]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DParticleSystemLogging *QQuick3DParticleSystem::loggingData()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK22QQuick3DParticleSystem11loggingDataEv',
    )
    from . import QQuick3DParticleSystemLogging
    return QQuick3DParticleSystemLogging._cuteAt(address)

  @overload(QQuick3DParticle)
  @overload(NoneType)
  def isShared(self, particle: Optional[QQuick3DParticle]) -> bool:
    """
    Calls Qt's 'bool QQuick3DParticleSystem::isShared(const QQuick3DParticle
    *particle) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#isShared

    Parameters
    ----------

    particle : Optional[QQuick3DParticle]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuick3DParticleSystem::isShared(const QQuick3DParticle
    #      *particle) const
    return self.uglySide.call(
        'ritual_ZNK22QQuick3DParticleSystem8isSharedEPK16QQuick3DParticle',
        self._addressOf(particle),
    )

  def currentTime(self) -> int:
    """
    Calls Qt's 'int QQuick3DParticleSystem::currentTime() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#currentTime
    """
    #  int QQuick3DParticleSystem::currentTime() const
    return self.uglySide.call(
        'ritual_ZNK22QQuick3DParticleSystem11currentTimeEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_running.SET
  def _setM_running(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DParticleSystem::m_running'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_running', value, bool)
    #  writes the data member bool QQuick3DParticleSystem::m_running
    self.uglySide.call(
        'ritual_set_22QQuick3DParticleSystem9m_running', value,
    )

  @m_paused.SET
  def _setM_paused(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DParticleSystem::m_paused'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_paused', value, bool)
    #  writes the data member bool QQuick3DParticleSystem::m_paused
    self.uglySide.call('ritual_set_22QQuick3DParticleSystem8m_paused', value)

  @m_initialized.SET
  def _setM_initialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DParticleSystem::m_initialized'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_initialized', value, bool)
    #  writes the data member bool QQuick3DParticleSystem::m_initialized
    self.uglySide.call(
        'ritual_set_22QQuick3DParticleSystem13m_initialized', value,
    )

  @m_componentComplete.SET
  def _setM_componentComplete(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DParticleSystem::m_componentComplete'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_componentComplete', value, bool)
    #  writes the data member bool
    #      QQuick3DParticleSystem::m_componentComplete
    self.uglySide.call(
        'ritual_set_22QQuick3DParticleSystem19m_componentComplete', value,
    )

  @m_animation.SET
  def _setM_animation(self, value: QQuick3DParticleSystemAnimation) -> None:
    """
    Writes Qt's data member 'QQuick3DParticleSystemAnimation *
    QQuick3DParticleSystem::m_animation'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuick3DParticleSystemAnimation
    if not isinstance(value, (QQuick3DParticleSystemAnimation, NoneType)):
      raise TypeException(
          'm_animation', value, QQuick3DParticleSystemAnimation, NoneType)
    #  writes the data member QQuick3DParticleSystemAnimation *
    #      QQuick3DParticleSystem::m_animation
    self.uglySide.call(
        'ritual_set_22QQuick3DParticleSystem11m_animation',
        self._addressOf(value),
    )

  @m_updateAnimation.SET
  def _setM_updateAnimation(
      self,
      value: QQuick3DParticleSystemUpdate,
  ) -> None:
    """
    Writes Qt's data member 'QQuick3DParticleSystemUpdate *
    QQuick3DParticleSystem::m_updateAnimation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuick3DParticleSystemUpdate
    if not isinstance(value, (QQuick3DParticleSystemUpdate, NoneType)):
      raise TypeException(
          'm_updateAnimation', value, QQuick3DParticleSystemUpdate, NoneType)
    #  writes the data member QQuick3DParticleSystemUpdate *
    #      QQuick3DParticleSystem::m_updateAnimation
    self.uglySide.call(
        'ritual_set_22QQuick3DParticleSystem17m_updateAnimation',
        self._addressOf(value),
    )

  @m_particles.SET
  def _setM_particles(self, value: QList[QQuick3DParticle]) -> None:
    """
    Writes Qt's data member 'QList<QQuick3DParticle *>
    QQuick3DParticleSystem::m_particles'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuick3DParticle
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DParticle](value)
    if not isinstance(value, QList[QQuick3DParticle]):
      raise TypeException('m_particles', value, QList[QQuick3DParticle])
    #  writes the data member QList<QQuick3DParticle *>
    #      QQuick3DParticleSystem::m_particles
    self.uglySide.call(
        'ritual_set_22QQuick3DParticleSystem11m_particles',
        self._valueOf(value),
    )

  @m_emitters.SET
  def _setM_emitters(self, value: QList[QQuick3DParticleEmitter]) -> None:
    """
    Writes Qt's data member 'QList<QQuick3DParticleEmitter *>
    QQuick3DParticleSystem::m_emitters'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuick3DParticleEmitter
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DParticleEmitter](value)
    if not isinstance(value, QList[QQuick3DParticleEmitter]):
      raise TypeException(
          'm_emitters', value, QList[QQuick3DParticleEmitter])
    #  writes the data member QList<QQuick3DParticleEmitter *>
    #      QQuick3DParticleSystem::m_emitters
    self.uglySide.call(
        'ritual_set_22QQuick3DParticleSystem10m_emitters',
        self._valueOf(value),
    )

  @m_trailEmitters.SET
  def _setM_trailEmitters(
      self,
      value: QList[QQuick3DParticleTrailEmitter],
  ) -> None:
    """
    Writes Qt's data member 'QList<QQuick3DParticleTrailEmitter *>
    QQuick3DParticleSystem::m_trailEmitters'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuick3DParticleTrailEmitter
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DParticleTrailEmitter](value)
    if not isinstance(value, QList[QQuick3DParticleTrailEmitter]):
      raise TypeException(
          'm_trailEmitters', value, QList[QQuick3DParticleTrailEmitter])
    #  writes the data member QList<QQuick3DParticleTrailEmitter *>
    #      QQuick3DParticleSystem::m_trailEmitters
    self.uglySide.call(
        'ritual_set_22QQuick3DParticleSystem15m_trailEmitters',
        self._valueOf(value),
    )

  @m_affectors.SET
  def _setM_affectors(self, value: QList[QQuick3DParticleAffector]) -> None:
    """
    Writes Qt's data member 'QList<QQuick3DParticleAffector *>
    QQuick3DParticleSystem::m_affectors'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuick3DParticleAffector
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DParticleAffector](value)
    if not isinstance(value, QList[QQuick3DParticleAffector]):
      raise TypeException(
          'm_affectors', value, QList[QQuick3DParticleAffector])
    #  writes the data member QList<QQuick3DParticleAffector *>
    #      QQuick3DParticleSystem::m_affectors
    self.uglySide.call(
        'ritual_set_22QQuick3DParticleSystem11m_affectors',
        self._valueOf(value),
    )

  @m_connections.SET
  def _setM_connections(
      self,
      value: QMap[QQuick3DParticleAffector, QMetaObject.Connection],
  ) -> None:
    """
    Writes Qt's data member 'QMap<QQuick3DParticleAffector *,
    QMetaObject::Connection> QQuick3DParticleSystem::m_connections'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QMap[QQuick3DParticleAffector, QMetaObject.Connection](value)
    if not isinstance(value, QMap[QQuick3DParticleAffector, QMetaObject.Connection]):
      raise TypeException(
          'm_connections', value, QMap[QQuick3DParticleAffector, QMetaObject.Connection])
    #  writes the data member QMap<QQuick3DParticleAffector *,
    #      QMetaObject::Connection> QQuick3DParticleSystem::m_connections
    self.uglySide.call(
        'ritual_set_22QQuick3DParticleSystem13m_connections',
        self._valueOf(value),
    )

  @m_startTime.SET
  def _setM_startTime(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DParticleSystem::m_startTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_startTime', value, int)
    #  writes the data member int QQuick3DParticleSystem::m_startTime
    self.uglySide.call(
        'ritual_set_22QQuick3DParticleSystem11m_startTime', value,
    )

  @m_time.SET
  def _setM_time(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DParticleSystem::m_time'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_time', value, int)
    #  writes the data member int QQuick3DParticleSystem::m_time
    self.uglySide.call('ritual_set_22QQuick3DParticleSystem6m_time', value)

  @m_currentTime.SET
  def _setM_currentTime(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DParticleSystem::m_currentTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currentTime', value, int)
    #  writes the data member int QQuick3DParticleSystem::m_currentTime
    self.uglySide.call(
        'ritual_set_22QQuick3DParticleSystem13m_currentTime', value,
    )

  @m_editorTime.SET
  def _setM_editorTime(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DParticleSystem::m_editorTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_editorTime', value, int)
    #  writes the data member int QQuick3DParticleSystem::m_editorTime
    self.uglySide.call(
        'ritual_set_22QQuick3DParticleSystem12m_editorTime', value,
    )

  @m_perfTimer.SET
  def _setM_perfTimer(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer
    QQuick3DParticleSystem::m_perfTimer'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('m_perfTimer', value, QElapsedTimer)
    #  writes the data member QElapsedTimer
    #      QQuick3DParticleSystem::m_perfTimer
    self.uglySide.call(
        'ritual_set_22QQuick3DParticleSystem11m_perfTimer',
        self._valueOf(value),
    )

  @m_timeAnimation.SET
  def _setM_timeAnimation(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QQuick3DParticleSystem::m_timeAnimation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_timeAnimation', value, int)
    #  writes the data member qint64 QQuick3DParticleSystem::m_timeAnimation
    self.uglySide.call(
        'ritual_set_22QQuick3DParticleSystem15m_timeAnimation', value,
    )

  @m_particlesMax.SET
  def _setM_particlesMax(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DParticleSystem::m_particlesMax'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_particlesMax', value, int)
    #  writes the data member int QQuick3DParticleSystem::m_particlesMax
    self.uglySide.call(
        'ritual_set_22QQuick3DParticleSystem14m_particlesMax', value,
    )

  @m_particlesUsed.SET
  def _setM_particlesUsed(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DParticleSystem::m_particlesUsed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_particlesUsed', value, int)
    #  writes the data member int QQuick3DParticleSystem::m_particlesUsed
    self.uglySide.call(
        'ritual_set_22QQuick3DParticleSystem15m_particlesUsed', value,
    )

  @m_updates.SET
  def _setM_updates(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DParticleSystem::m_updates'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_updates', value, int)
    #  writes the data member int QQuick3DParticleSystem::m_updates
    self.uglySide.call(
        'ritual_set_22QQuick3DParticleSystem9m_updates', value,
    )

  @m_useRandomSeed.SET
  def _setM_useRandomSeed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DParticleSystem::m_useRandomSeed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_useRandomSeed', value, bool)
    #  writes the data member bool QQuick3DParticleSystem::m_useRandomSeed
    self.uglySide.call(
        'ritual_set_22QQuick3DParticleSystem15m_useRandomSeed', value,
    )

  @m_seed.SET
  def _setM_seed(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DParticleSystem::m_seed'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_seed', value, int)
    #  writes the data member int QQuick3DParticleSystem::m_seed
    self.uglySide.call('ritual_set_22QQuick3DParticleSystem6m_seed', value)

  @m_logging.SET
  def _setM_logging(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DParticleSystem::m_logging'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_logging', value, bool)
    #  writes the data member bool QQuick3DParticleSystem::m_logging
    self.uglySide.call(
        'ritual_set_22QQuick3DParticleSystem9m_logging', value,
    )

  @m_loggingData.SET
  def _setM_loggingData(self, value: QQuick3DParticleSystemLogging) -> None:
    """
    Writes Qt's data member 'QQuick3DParticleSystemLogging *
    QQuick3DParticleSystem::m_loggingData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuick3DParticleSystemLogging
    if not isinstance(value, (QQuick3DParticleSystemLogging, NoneType)):
      raise TypeException(
          'm_loggingData', value, QQuick3DParticleSystemLogging, NoneType)
    #  writes the data member QQuick3DParticleSystemLogging *
    #      QQuick3DParticleSystem::m_loggingData
    self.uglySide.call(
        'ritual_set_22QQuick3DParticleSystem13m_loggingData',
        self._addressOf(value),
    )

  @m_rand.SET
  def _setM_rand(self, value: QPRand) -> None:
    """
    Writes Qt's data member 'QPRand QQuick3DParticleSystem::m_rand'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QPRand
    if not isinstance(value, QPRand):
      raise TypeException('m_rand', value, QPRand)
    #  writes the data member QPRand QQuick3DParticleSystem::m_rand
    self.uglySide.call(
        'ritual_set_22QQuick3DParticleSystem6m_rand', self._valueOf(value),
    )

  @m_particleIdIndex.SET
  def _setM_particleIdIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DParticleSystem::m_particleIdIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_particleIdIndex', value, int)
    #  writes the data member int QQuick3DParticleSystem::m_particleIdIndex
    self.uglySide.call(
        'ritual_set_22QQuick3DParticleSystem17m_particleIdIndex', value,
    )

  @overload(bool)
  def setRunning(self, running: bool) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::setRunning(bool running)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#setRunning

    Parameters
    ----------

    running : bool
      Passed on as it is.
    """
    #  void QQuick3DParticleSystem::setRunning(bool running)
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem10setRunningEb', running,
    )

  @overload(bool)
  def setPaused(self, paused: bool) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::setPaused(bool paused)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#setPaused

    Parameters
    ----------

    paused : bool
      Passed on as it is.
    """
    #  void QQuick3DParticleSystem::setPaused(bool paused)
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem9setPausedEb', paused,
    )

  @overload(int)
  def setStartTime(self, startTime: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::setStartTime(int startTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#setStartTime

    Parameters
    ----------

    startTime : int
      Passed on as it is.
    """
    #  void QQuick3DParticleSystem::setStartTime(int startTime)
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem12setStartTimeEi', startTime,
    )

  @overload(int)
  def setTime(self, time: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::setTime(int time)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#setTime

    Parameters
    ----------

    time : int
      Passed on as it is.
    """
    #  void QQuick3DParticleSystem::setTime(int time)
    self.uglySide.call('ritual_ZN22QQuick3DParticleSystem7setTimeEi', time)

  @overload(bool)
  def setUseRandomSeed(self, randomize: bool) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::setUseRandomSeed(bool
    randomize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#setUseRandomSeed

    Parameters
    ----------

    randomize : bool
      Passed on as it is.
    """
    #  void QQuick3DParticleSystem::setUseRandomSeed(bool randomize)
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem16setUseRandomSeedEb', randomize,
    )

  @overload(int)
  def setSeed(self, seed: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::setSeed(int seed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#setSeed

    Parameters
    ----------

    seed : int
      Passed on as it is.
    """
    #  void QQuick3DParticleSystem::setSeed(int seed)
    self.uglySide.call('ritual_ZN22QQuick3DParticleSystem7setSeedEi', seed)

  @overload(bool)
  def setLogging(self, logging: bool) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::setLogging(bool logging)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#setLogging

    Parameters
    ----------

    logging : bool
      Passed on as it is.
    """
    #  void QQuick3DParticleSystem::setLogging(bool logging)
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem10setLoggingEb', logging,
    )

  @overload(int)
  def setEditorTime(self, time: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::setEditorTime(int time)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#setEditorTime

    Parameters
    ----------

    time : int
      Passed on as it is.
    """
    #  void QQuick3DParticleSystem::setEditorTime(int time)
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem13setEditorTimeEi', time,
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
  @overload(QQuick3DNode)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuick3DNode] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DParticleSystem::QQuick3DParticleSystem(QQuick3DNode *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#QQuick3DParticleSystem

    Parameters
    ----------

    parent : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DParticleSystem::QQuick3DParticleSystem(QQuick3DNode *parent)
    self._noteCreation(QQuick3DParticleSystem, lambda: Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN22QQuick3DParticleSystemC1EP12QQuick3DNode',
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

  @overload(QQuick3DParticle)
  @overload(NoneType)
  def registerParticle(self, particle: Optional[QQuick3DParticle]) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleSystem::registerParticle(QQuick3DParticle *particle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#registerParticle

    Parameters
    ----------

    particle : Optional[QQuick3DParticle]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleSystem::registerParticle(QQuick3DParticle
    #      *particle)
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem16registerParticleEP16QQuick3DPar'
        'ticle',
        self._addressOf(particle),
    )

  @overload(QQuick3DParticle)
  @overload(NoneType)
  def unRegisterParticle(self, particle: Optional[QQuick3DParticle]) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleSystem::unRegisterParticle(QQuick3DParticle *particle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#unRegisterParticle

    Parameters
    ----------

    particle : Optional[QQuick3DParticle]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleSystem::unRegisterParticle(QQuick3DParticle
    #      *particle)
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem18unRegisterParticleEP16QQuick3DP'
        'article',
        self._addressOf(particle),
    )

  @overload(QQuick3DParticleEmitter)
  @overload(NoneType)
  def registerParticleEmitter(
      self,
      e: Optional[QQuick3DParticleEmitter],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleSystem::registerParticleEmitter(QQuick3DParticleEmitter
    *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html

    Parameters
    ----------

    e : Optional[QQuick3DParticleEmitter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleSystem::registerParticleEmitter(
    #      QQuick3DParticleEmitter *e)
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem23registerParticleEmitterEP23QQui'
        'ck3DParticleEmitter',
        self._addressOf(e),
    )

  @overload(QQuick3DParticleEmitter)
  @overload(NoneType)
  def unRegisterParticleEmitter(
      self,
      e: Optional[QQuick3DParticleEmitter],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleSystem::unRegisterParticleEmitter(QQuick3DParticleEmitter
    *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html

    Parameters
    ----------

    e : Optional[QQuick3DParticleEmitter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleSystem::unRegisterParticleEmitter(
    #      QQuick3DParticleEmitter *e)
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem25unRegisterParticleEmitterEP23QQ'
        'uick3DParticleEmitter',
        self._addressOf(e),
    )

  @overload(QQuick3DParticleAffector)
  @overload(NoneType)
  def registerParticleAffector(
      self,
      a: Optional[QQuick3DParticleAffector],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleSystem::registerParticleAffector(QQuick3DParticleAffector
    *a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html

    Parameters
    ----------

    a : Optional[QQuick3DParticleAffector]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleSystem::registerParticleAffector(
    #      QQuick3DParticleAffector *a)
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem24registerParticleAffectorEP24QQu'
        'ick3DParticleAffector',
        self._addressOf(a),
    )

  @overload(QQuick3DParticleAffector)
  @overload(NoneType)
  def unRegisterParticleAffector(
      self,
      a: Optional[QQuick3DParticleAffector],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::unRegisterParticleAffector(
    QQuick3DParticleAffector *a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html

    Parameters
    ----------

    a : Optional[QQuick3DParticleAffector]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleSystem::unRegisterParticleAffector(
    #      QQuick3DParticleAffector *a)
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem26unRegisterParticleAffectorEP24Q'
        'Quick3DParticleAffector',
        self._addressOf(a),
    )

  @overload(int)
  def updateCurrentTime(self, currentTime: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::updateCurrentTime(int
    currentTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#updateCurrentTime

    Parameters
    ----------

    currentTime : int
      Passed on as it is.
    """
    #  void QQuick3DParticleSystem::updateCurrentTime(int currentTime)
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem17updateCurrentTimeEi',
        currentTime,
    )

  def rand(self) -> Optional[QPRand]:
    """
    Calls Qt's 'QPRand *QQuick3DParticleSystem::rand()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dparticlesystem.html#rand

    Returns
    -------

    Optional[QPRand]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPRand *QQuick3DParticleSystem::rand()
    address = self.uglySide.call('ritual_ZN22QQuick3DParticleSystem4randEv')
    from . import QPRand
    return QPRand._cuteAt(address)

  def reset(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dparticlesystem.html#reset
    """
    #  void QQuick3DParticleSystem::reset()
    self.uglySide.call('ritual_ZN22QQuick3DParticleSystem5resetEv')

  def runningChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::runningChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#runningChanged
    """
    #  void QQuick3DParticleSystem::runningChanged()
    self.uglySide.call('ritual_ZN22QQuick3DParticleSystem14runningChangedEv')

  def pausedChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::pausedChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#pausedChanged
    """
    #  void QQuick3DParticleSystem::pausedChanged()
    self.uglySide.call('ritual_ZN22QQuick3DParticleSystem13pausedChangedEv')

  def timeChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::timeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#timeChanged
    """
    #  void QQuick3DParticleSystem::timeChanged()
    self.uglySide.call('ritual_ZN22QQuick3DParticleSystem11timeChangedEv')

  def startTimeChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::startTimeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#startTimeChanged
    """
    #  void QQuick3DParticleSystem::startTimeChanged()
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem16startTimeChangedEv',
    )

  def useRandomSeedChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::useRandomSeedChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#useRandomSeedChanged
    """
    #  void QQuick3DParticleSystem::useRandomSeedChanged()
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem20useRandomSeedChangedEv',
    )

  def seedChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::seedChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#seedChanged
    """
    #  void QQuick3DParticleSystem::seedChanged()
    self.uglySide.call('ritual_ZN22QQuick3DParticleSystem11seedChangedEv')

  def loggingChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::loggingChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#loggingChanged
    """
    #  void QQuick3DParticleSystem::loggingChanged()
    self.uglySide.call('ritual_ZN22QQuick3DParticleSystem14loggingChangedEv')

  def loggingDataChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::loggingDataChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#loggingDataChanged
    """
    #  void QQuick3DParticleSystem::loggingDataChanged()
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem18loggingDataChangedEv',
    )

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#componentComplete
    """
    #  void QQuick3DParticleSystem::componentComplete()
    ritual = 'ritual_ZN22QQuick3DParticleSystem17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QQuick3DParticleSystem17componentCompleteEv'
    self.uglySide.call(ritual)

  def updateLoggingData(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::updateLoggingData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#updateLoggingData
    """
    #  void QQuick3DParticleSystem::updateLoggingData()
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem17updateLoggingDataEv',
    )

  def resetLoggingVariables(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::resetLoggingVariables()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#resetLoggingVariables
    """
    #  void QQuick3DParticleSystem::resetLoggingVariables()
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem21resetLoggingVariablesEv',
    )

  def doSeedRandomization(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::doSeedRandomization()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#doSeedRandomization
    """
    #  void QQuick3DParticleSystem::doSeedRandomization()
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem19doSeedRandomizationEv',
    )

  def refresh(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::refresh()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#refresh
    """
    #  void QQuick3DParticleSystem::refresh()
    self.uglySide.call('ritual_ZN22QQuick3DParticleSystem7refreshEv')

  def markDirty(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::markDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#markDirty
    """
    #  void QQuick3DParticleSystem::markDirty()
    self.uglySide.call('ritual_ZN22QQuick3DParticleSystem9markDirtyEv')

  @overload(QQuick3DParticleModelParticle, QList[TrailEmits], float)
  @overload(NoneType, QList[TrailEmits], float)
  def processModelParticle(
      self,
      modelParticle: Optional[QQuick3DParticleModelParticle],
      trailEmits: QList[TrailEmits],
      timeS: float,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::processModelParticle(
    QQuick3DParticleModelParticle *modelParticle, const QVector<TrailEmits>
    &trailEmits, float timeS)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#processModelParticle

    Parameters
    ----------

    modelParticle : Optional[QQuick3DParticleModelParticle]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    trailEmits : QList[TrailEmits]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    timeS : float
      Passed on as it is.
    """
    #  void QQuick3DParticleSystem::processModelParticle(
    #      QQuick3DParticleModelParticle *modelParticle, const
    #      QVector<TrailEmits> &trailEmits, float timeS)
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem20processModelParticleEP29QQuick3'
        'DParticleModelParticleRK5QListINS_10TrailEmitsEEf',
        self._addressOf(modelParticle), self._valueOf(trailEmits), timeS,
    )

  @overload(QQuick3DParticleSpriteParticle, QList[TrailEmits], float)
  @overload(NoneType, QList[TrailEmits], float)
  def processSpriteParticle(
      self,
      spriteParticle: Optional[QQuick3DParticleSpriteParticle],
      trailEmits: QList[TrailEmits],
      timeS: float,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::processSpriteParticle(
    QQuick3DParticleSpriteParticle *spriteParticle, const QVector<TrailEmits>
    &trailEmits, float timeS)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#processSpriteParticle

    Parameters
    ----------

    spriteParticle : Optional[QQuick3DParticleSpriteParticle]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    trailEmits : QList[TrailEmits]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    timeS : float
      Passed on as it is.
    """
    #  void QQuick3DParticleSystem::processSpriteParticle(
    #      QQuick3DParticleSpriteParticle *spriteParticle, const
    #      QVector<TrailEmits> &trailEmits, float timeS)
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem21processSpriteParticleEP30QQuick'
        '3DParticleSpriteParticleRK5QListINS_10TrailEmitsEEf',
        self._addressOf(spriteParticle), self._valueOf(trailEmits), timeS,
    )

  @overload(QQuick3DParticleModelBlendParticle, QList[TrailEmits], float)
  @overload(NoneType, QList[TrailEmits], float)
  def processModelBlendParticle(
      self,
      particle: Optional[QQuick3DParticleModelBlendParticle],
      trailEmits: QList[TrailEmits],
      timeS: float,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::processModelBlendParticle(
    QQuick3DParticleModelBlendParticle *particle, const QVector<TrailEmits>
    &trailEmits, float timeS)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html

    Parameters
    ----------

    particle : Optional[QQuick3DParticleModelBlendParticle]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    trailEmits : QList[TrailEmits]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    timeS : float
      Passed on as it is.
    """
    #  void QQuick3DParticleSystem::processModelBlendParticle(
    #      QQuick3DParticleModelBlendParticle *particle, const
    #      QVector<TrailEmits> &trailEmits, float timeS)
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem25processModelBlendParticleEP34QQ'
        'uick3DParticleModelBlendParticleRK5QListINS_10TrailEmitsEEf',
        self._addressOf(particle), self._valueOf(trailEmits), timeS,
    )

  @overload(QQuick3DParticleDataCurrent, QQuick3DParticleData, float)
  @overload(QQuick3DParticleDataCurrent, NoneType, float)
  def processParticleCommon(
      self,
      currentData: QQuick3DParticleDataCurrent,
      d: Optional[QQuick3DParticleData],
      particleTimeS: float,
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleSystem::processParticleCommon(QQuick3DParticleDataCurrent
    &currentData, const QQuick3DParticleData *d, float particleTimeS)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html#processParticleCommon

    Parameters
    ----------

    currentData : QQuick3DParticleDataCurrent
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    d : Optional[QQuick3DParticleData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    particleTimeS : float
      Passed on as it is.
    """
    #  void QQuick3DParticleSystem::processParticleCommon(
    #      QQuick3DParticleDataCurrent &currentData, const
    #      QQuick3DParticleData *d, float particleTimeS)
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem21processParticleCommonER27QQuick'
        '3DParticleDataCurrentPK20QQuick3DParticleDataf',
        self._addressOf(currentData), self._addressOf(d), particleTimeS,
    )

  @overload(QQuick3DParticleDataCurrent, QQuick3DParticle, float, float)
  @overload(QQuick3DParticleDataCurrent, NoneType, float, float)
  def processParticleFadeInOut(
      self,
      currentData: QQuick3DParticleDataCurrent,
      particle: Optional[QQuick3DParticle],
      particleTimeS: float,
      particleTimeLeftS: float,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::processParticleFadeInOut(
    QQuick3DParticleDataCurrent &currentData, const QQuick3DParticle
    *particle, float particleTimeS, float particleTimeLeftS)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html

    Parameters
    ----------

    currentData : QQuick3DParticleDataCurrent
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    particle : Optional[QQuick3DParticle]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    particleTimeS : float
      Passed on as it is.

    particleTimeLeftS : float
      Passed on as it is.
    """
    #  void QQuick3DParticleSystem::processParticleFadeInOut(
    #      QQuick3DParticleDataCurrent &currentData, const QQuick3DParticle
    #      *particle, float particleTimeS, float particleTimeLeftS)
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem24processParticleFadeInOutER27QQu'
        'ick3DParticleDataCurrentPK16QQuick3DParticleff',
        self._addressOf(currentData), self._addressOf(particle),
        particleTimeS, particleTimeLeftS,
    )

  @overload(
      QQuick3DParticleDataCurrent, QQuick3DParticle, QQuick3DParticleData,
  )
  @overload(QQuick3DParticleDataCurrent, QQuick3DParticle, NoneType)
  @overload(QQuick3DParticleDataCurrent, NoneType, QQuick3DParticleData)
  @overload(QQuick3DParticleDataCurrent, NoneType, NoneType)
  def processParticleAlignment(
      self,
      currentData: QQuick3DParticleDataCurrent,
      particle: Optional[QQuick3DParticle],
      d: Optional[QQuick3DParticleData],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSystem::processParticleAlignment(
    QQuick3DParticleDataCurrent &currentData, const QQuick3DParticle
    *particle, const QQuick3DParticleData *d)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlesystem.html

    Parameters
    ----------

    currentData : QQuick3DParticleDataCurrent
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    particle : Optional[QQuick3DParticle]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    d : Optional[QQuick3DParticleData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleSystem::processParticleAlignment(
    #      QQuick3DParticleDataCurrent &currentData, const QQuick3DParticle
    #      *particle, const QQuick3DParticleData *d)
    self.uglySide.call(
        'ritual_ZN22QQuick3DParticleSystem24processParticleAlignmentER27QQu'
        'ick3DParticleDataCurrentPK16QQuick3DParticlePK20QQuick3DParticleDa'
        'ta',
        self._addressOf(currentData), self._addressOf(particle),
        self._addressOf(d),
    )
