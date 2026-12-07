"""
QQuick3DParticleEmitter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticleemitter_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DParticleEmitter to be private: it declares the class in a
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
from ..QtCore import QList
from ..QtQuick3D import QQuick3DNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QMatrix4x4, QQuaternion, QVector3D
  from . import QQuick3DParticle, QQuick3DParticleAbstractShape
  from . import QQuick3DParticleDirection, QQuick3DParticleEmitBurst
  from . import QQuick3DParticleEmitBurstData
  from . import QQuick3DParticleModelBlendParticle, QQuick3DParticleSystem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']
  QQuaternion = WAIT['QQuaternion']
  QQuick3DParticle = WAIT['QQuick3DParticle']
  QQuick3DParticleAbstractShape = WAIT['QQuick3DParticleAbstractShape']
  QQuick3DParticleDirection = WAIT['QQuick3DParticleDirection']
  QQuick3DParticleEmitBurst = WAIT['QQuick3DParticleEmitBurst']
  QQuick3DParticleEmitBurstData = WAIT['QQuick3DParticleEmitBurstData']
  QQuick3DParticleModelBlendParticle = WAIT['QQuick3DParticleModelBlendParticle']
  QQuick3DParticleSystem = WAIT['QQuick3DParticleSystem']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DParticleEmitter(QQuick3DNode):
  """
  The cute side of Qt's QQuick3DParticleEmitter: a plain Python object
  standing in front of one C++ QQuick3DParticleEmitter.

  It is built on the cute 'QQuick3DNode', as Qt's QQuick3DParticleEmitter is
  built on Qt's QQuick3DNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DParticleEmitter that has a ritual and that
  Python can call so far, 77 names in all: 'metaObject', 'tr', 'enabled',
  'velocity', 'system', 'emitRate', 'particleScale', 'particleEndScale',
  'particleScaleVariation', 'particleEndScaleVariation', 'lifeSpan',
  'lifeSpanVariation', 'particle', 'shape', 'particleRotation',
  'particleRotationVariation', 'particleRotationVelocity',
  'particleRotationVelocityVariation', 'depthBias', 'reversed', 'emitMode',
  'burst', 'setEnabled', 'setVelocity', 'setSystem', 'setEmitRate',
  'setParticleScale', 'setParticleEndScale', 'setParticleScaleVariation',
  'setParticleEndScaleVariation', 'setLifeSpan', 'setLifeSpanVariation',
  'setParticle', 'setShape', 'setParticleRotation',
  'setParticleRotationVariation', 'setParticleRotationVelocity',
  'setParticleRotationVelocityVariation', 'setDepthBias', 'setReversed',
  'setEmitMode', 'velocityChanged', 'systemChanged', 'emitRateChanged',
  'particleScaleChanged', 'particleEndScaleChanged',
  'particleScaleVariationChanged', 'particleEndScaleVariationChanged',
  'lifeSpanChanged', 'lifeSpanVariationChanged', 'particleChanged',
  'shapeChanged', 'particleRotationChanged',
  'particleRotationVariationChanged', 'particleRotationVelocityChanged',
  'particleRotationVariationVelocityChanged', 'enabledChanged',
  'depthBiasChanged', 'reversedChanged', 'emitModeChanged',
  'componentComplete', 'registerEmitBurst', 'unRegisterEmitBurst',
  'generateEmitBursts', 'emitParticle', 'emitParticles',
  'emitActivationNodeParticles', 'emitParticlesBurst', 'getEmitAmount',
  'getEmitAmountFromDynamicBursts', 'reset', 'appendEmitBurst',
  'emitBurstCount', 'emitBurst', 'clearEmitBursts', 'replaceEmitBurst',
  'removeLastEmitBurst'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuick3DParticleEmitter that Python
  can read are attributes, 27 in all: 'm_velocity', 'm_system', 'm_emitRate',
  'm_prevEmitTime', 'm_prevBurstTime', 'm_particleScale',
  'm_particleEndScale', 'm_particleScaleVariation',
  'm_particleEndScaleVariation', 'm_lifeSpan', 'm_lifeSpanVariation',
  'm_unemittedF', 'm_depthBias', 'm_particle', 'm_shape',
  'm_particleRotation', 'm_particleRotationVariation',
  'm_particleRotationVelocity', 'm_particleRotationVelocityVariation',
  'm_enabled', 'm_clearData', 'm_burstGenerated', 'm_systemSharedParent',
  'm_emitBursts', 'm_burstEmitData', 'm_reversed', 'm_emitMode'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DParticleEmitter::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuick3DParticleEmitter::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DParticleEmitter::~QQuick3DParticleEmitter()': the
    destructor: Python never removes a C++ QQuick3DParticleEmitter.
  - Qt's 'QQmlListProperty<QQuick3DParticleEmitBurst>
    QQuick3DParticleEmitter::emitBursts()': gives a type Python has no way to
    take yet.

  What has no ritual
  ------------------

  2 of the 92 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DParticleEmitter is created at the first use, not by
    'QQuick3DParticleEmitter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DParticleEmitter.
  - Qt tells when it has removed the C++ QQuick3DParticleEmitter. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuick3DParticleEmitter that has no cute function yet,
    'emitBursts', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  - Qt's QQuick3DParticleEmitter has static functions beside functions of the
    object at 'appendEmitBurst', 'emitBurstCount', 'emitBurst',
    'clearEmitBursts', 'replaceEmitBurst', 'removeLastEmitBurst'. Through an
    object, as in C++, a call only a static function takes is handed to it,
    through the class.
  """

  #  The enums Qt writes inside QQuick3DParticleEmitter, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class EmitMode(CuteNum):
    """
    The enum 'QQuick3DParticleEmitter::EmitMode' of Qt, with the 3 names Qt
    gives in it.
    """

    Default = Kee[int](0)
    SurfaceNormal = Kee[int](1)
    SurfaceReflected = Kee[int](2)

  #  The classes Qt writes inside QQuick3DParticleEmitter, each a class in
  #  here as in C++.

  class BurstEmitData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DParticleEmitter::BurstEmitData: a plain
    Python object standing in front of one C++
    QQuick3DParticleEmitter::BurstEmitData.

    C++ hands a QQuick3DParticleEmitter::BurstEmitData around as a copy, so
    every C++ QQuick3DParticleEmitter::BurstEmitData behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuick3DParticleEmitter::BurstEmitData yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuick3DParticleEmitter::BurstEmitData that Python can read are
    attributes, 5 in all: 'startTime', 'endTime', 'emitAmount',
    'emitCounter', 'prevBurstTime'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuick3DParticleEmitter::BurstEmitData::~BurstEmitData()': the
      destructor: Python removes its C++
      QQuick3DParticleEmitter::BurstEmitData by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QQuick3DParticleEmitter::BurstEmitData is created at the first
      use, not by 'QQuick3DParticleEmitter::BurstEmitData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DParticleEmitter::BurstEmitData back gives a
      copy the ritual made for Python, in a new cute
      QQuick3DParticleEmitter::BurstEmitData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DParticleEmitter::BurstEmitData'

    #  Qt's '~QQuick3DParticleEmitter::BurstEmitData()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QQuick3DParticleEmitter::BurstEmitData behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN23QQuick3DParticleEmitter13BurstEmitDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuick3DParticleEmitter::BurstEmitData, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    startTime = Field()
    endTime = Field()
    emitAmount = Field()
    emitCounter = Field()
    prevBurstTime = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @startTime.GET
    def _getStartTime(self) -> int:
      """
      Reads Qt's data member 'int
      QQuick3DParticleEmitter::BurstEmitData::startTime'.
      """
      #  reads the data member int
      #      QQuick3DParticleEmitter::BurstEmitData::startTime
      return self.uglySide.call(
          'ritual_get_23QQuick3DParticleEmitter13BurstEmitData9startTime',
      )

    @endTime.GET
    def _getEndTime(self) -> int:
      """
      Reads Qt's data member 'int
      QQuick3DParticleEmitter::BurstEmitData::endTime'.
      """
      #  reads the data member int
      #      QQuick3DParticleEmitter::BurstEmitData::endTime
      return self.uglySide.call(
          'ritual_get_23QQuick3DParticleEmitter13BurstEmitData7endTime',
      )

    @emitAmount.GET
    def _getEmitAmount(self) -> int:
      """
      Reads Qt's data member 'int
      QQuick3DParticleEmitter::BurstEmitData::emitAmount'.
      """
      #  reads the data member int
      #      QQuick3DParticleEmitter::BurstEmitData::emitAmount
      return self.uglySide.call(
          'ritual_get_23QQuick3DParticleEmitter13BurstEmitData10emitAmount',
      )

    @emitCounter.GET
    def _getEmitCounter(self) -> int:
      """
      Reads Qt's data member 'int
      QQuick3DParticleEmitter::BurstEmitData::emitCounter'.
      """
      #  reads the data member int
      #      QQuick3DParticleEmitter::BurstEmitData::emitCounter
      return self.uglySide.call(
          'ritual_get_23QQuick3DParticleEmitter13BurstEmitData11emitCounter',
      )

    @prevBurstTime.GET
    def _getPrevBurstTime(self) -> int:
      """
      Reads Qt's data member 'int
      QQuick3DParticleEmitter::BurstEmitData::prevBurstTime'.
      """
      #  reads the data member int
      #      QQuick3DParticleEmitter::BurstEmitData::prevBurstTime
      return self.uglySide.call(
          'ritual_get_23QQuick3DParticleEmitter13BurstEmitData13prevBurstTi'
          'me',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @startTime.SET
    def _setStartTime(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuick3DParticleEmitter::BurstEmitData::startTime'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('startTime', value, int)
      #  writes the data member int
      #      QQuick3DParticleEmitter::BurstEmitData::startTime
      self.uglySide.call(
          'ritual_set_23QQuick3DParticleEmitter13BurstEmitData9startTime',
          value,
      )

    @endTime.SET
    def _setEndTime(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuick3DParticleEmitter::BurstEmitData::endTime'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('endTime', value, int)
      #  writes the data member int
      #      QQuick3DParticleEmitter::BurstEmitData::endTime
      self.uglySide.call(
          'ritual_set_23QQuick3DParticleEmitter13BurstEmitData7endTime',
          value,
      )

    @emitAmount.SET
    def _setEmitAmount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuick3DParticleEmitter::BurstEmitData::emitAmount'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('emitAmount', value, int)
      #  writes the data member int
      #      QQuick3DParticleEmitter::BurstEmitData::emitAmount
      self.uglySide.call(
          'ritual_set_23QQuick3DParticleEmitter13BurstEmitData10emitAmount',
          value,
      )

    @emitCounter.SET
    def _setEmitCounter(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuick3DParticleEmitter::BurstEmitData::emitCounter'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('emitCounter', value, int)
      #  writes the data member int
      #      QQuick3DParticleEmitter::BurstEmitData::emitCounter
      self.uglySide.call(
          'ritual_set_23QQuick3DParticleEmitter13BurstEmitData11emitCounter',
          value,
      )

    @prevBurstTime.SET
    def _setPrevBurstTime(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuick3DParticleEmitter::BurstEmitData::prevBurstTime'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('prevBurstTime', value, int)
      #  writes the data member int
      #      QQuick3DParticleEmitter::BurstEmitData::prevBurstTime
      self.uglySide.call(
          'ritual_set_23QQuick3DParticleEmitter13BurstEmitData13prevBurstTi'
          'me',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BurstEmitData:
      """
      Gives a new QQuick3DParticleEmitter::BurstEmitData made by Qt's copy
      constructor: a C++ QQuick3DParticleEmitter::BurstEmitData of its own,
      which Python owns, holding what this one holds.
      """
      return QQuick3DParticleEmitter.BurstEmitData(self)

    def __deepcopy__(self, memo: dict) -> BurstEmitData:
      """As '__copy__': C++ copies a QQuick3DParticleEmitter::BurstEmitData whole."""
      return QQuick3DParticleEmitter.BurstEmitData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DParticleEmitter::BurstEmitData::BurstEmitData()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticleemitter-burstemitdata.html
      """
      #  QQuick3DParticleEmitter::BurstEmitData::BurstEmitData()
      self._noteCreation(
          QQuick3DParticleEmitter.BurstEmitData, lambda: Rituals.callFrom(
              'QtQuick3DParticles',
              'ritual_ZN23QQuick3DParticleEmitter13BurstEmitDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuick3DParticleEmitter.BurstEmitData) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DParticleEmitter::BurstEmitData::BurstEmitData(const
      QQuick3DParticleEmitter::BurstEmitData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticleemitter-burstemitdata.html

      Parameters
      ----------

      other : QQuick3DParticleEmitter.BurstEmitData
        Passed on as a value: Qt reads the C++
        QQuick3DParticleEmitter::BurstEmitData, which stays Python's own.
      """
      #  QQuick3DParticleEmitter::BurstEmitData::BurstEmitData(const
      #      QQuick3DParticleEmitter::BurstEmitData &other)
      self._noteCreation(
          QQuick3DParticleEmitter.BurstEmitData, lambda: Rituals.callFrom(
              'QtQuick3DParticles',
              'ritual_ZN23QQuick3DParticleEmitter13BurstEmitDataC1ERKS0_',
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

  #  Qt's 'QList<QQuick3DParticleEmitter::BurstEmitData>': the list of
  #  QQuick3DParticleEmitter::BurstEmitData, which 'QList[BurstEmitData]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QQuick3DParticleEmitter::BurstEmitData.
  QList.createSpecialization(
      BurstEmitData, 'value',
      make='ritual_list_make_QQuick3DParticleEmitter__BurstEmitData',
      add='ritual_list_add_QQuick3DParticleEmitter__BurstEmitData',
      size='ritual_list_size_QQuick3DParticleEmitter__BurstEmitData',
      at='ritual_list_at_QQuick3DParticleEmitter__BurstEmitData',
      drop='ritual_list_drop_QQuick3DParticleEmitter__BurstEmitData',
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
    Calls Qt's 'QString QQuick3DParticleEmitter::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dparticleemitter.html#tr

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
    #  QString QQuick3DParticleEmitter::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN23QQuick3DParticleEmitter2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DParticleEmitter'
  #  The signals Qt declares in QQuick3DParticleEmitter, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'velocityChanged', 'systemChanged', 'emitRateChanged',
      'particleScaleChanged', 'particleEndScaleChanged',
      'particleScaleVariationChanged', 'particleEndScaleVariationChanged',
      'lifeSpanChanged', 'lifeSpanVariationChanged', 'particleChanged',
      'shapeChanged', 'particleRotationChanged',
      'particleRotationVariationChanged', 'particleRotationVelocityChanged',
      'particleRotationVariationVelocityChanged', 'enabledChanged',
      'depthBiasChanged', 'reversedChanged', 'emitModeChanged',
  )

  #  What C++ makes a QQuick3DParticleEmitter of, unasked, where a
  #  QQuick3DParticleEmitter is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QQuick3DParticleEmitter is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQuick3DNode',)

  #  A C++ QQuick3DParticleEmitter Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DParticleEmitter'

  #  The functions Qt calls itself that QQuick3DParticleEmitter is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'burst': (
          ('_ZN23QQuick3DParticleEmitter5burstEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
          ('_ZN23QQuick3DParticleEmitter5burstEii',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
          ('_ZN23QQuick3DParticleEmitter5burstEiiRK9QVector3D',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('address', 'value', 'QtGui:QVector3D'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DParticleEmitter, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_velocity = Field()
  m_system = Field()
  m_emitRate = Field()
  m_prevEmitTime = Field()
  m_prevBurstTime = Field()
  m_particleScale = Field()
  m_particleEndScale = Field()
  m_particleScaleVariation = Field()
  m_particleEndScaleVariation = Field()
  m_lifeSpan = Field()
  m_lifeSpanVariation = Field()
  m_unemittedF = Field()
  m_depthBias = Field()
  m_particle = Field()
  m_shape = Field()
  m_particleRotation = Field()
  m_particleRotationVariation = Field()
  m_particleRotationVelocity = Field()
  m_particleRotationVelocityVariation = Field()
  m_enabled = Field()
  m_clearData = Field()
  m_burstGenerated = Field()
  m_systemSharedParent = Field()
  m_emitBursts = Field()
  m_burstEmitData = Field()
  m_reversed = Field()
  m_emitMode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_velocity.GET
  def _getM_velocity(self) -> Optional[QQuick3DParticleDirection]:
    """
    Reads Qt's data member 'QQuick3DParticleDirection *
    QQuick3DParticleEmitter::m_velocity'.
    """
    #  reads the data member QQuick3DParticleDirection *
    #      QQuick3DParticleEmitter::m_velocity
    address = self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter10m_velocity',
    )
    from . import QQuick3DParticleDirection
    return QQuick3DParticleDirection._cuteAt(address)

  @m_system.GET
  def _getM_system(self) -> Optional[QQuick3DParticleSystem]:
    """
    Reads Qt's data member 'QQuick3DParticleSystem *
    QQuick3DParticleEmitter::m_system'.
    """
    #  reads the data member QQuick3DParticleSystem *
    #      QQuick3DParticleEmitter::m_system
    address = self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter8m_system',
    )
    from . import QQuick3DParticleSystem
    return QQuick3DParticleSystem._cuteAt(address)

  @m_emitRate.GET
  def _getM_emitRate(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DParticleEmitter::m_emitRate'.
    """
    #  reads the data member float QQuick3DParticleEmitter::m_emitRate
    return self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter10m_emitRate',
    )

  @m_prevEmitTime.GET
  def _getM_prevEmitTime(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DParticleEmitter::m_prevEmitTime'.
    """
    #  reads the data member int QQuick3DParticleEmitter::m_prevEmitTime
    return self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter14m_prevEmitTime',
    )

  @m_prevBurstTime.GET
  def _getM_prevBurstTime(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DParticleEmitter::m_prevBurstTime'.
    """
    #  reads the data member int QQuick3DParticleEmitter::m_prevBurstTime
    return self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter15m_prevBurstTime',
    )

  @m_particleScale.GET
  def _getM_particleScale(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DParticleEmitter::m_particleScale'.
    """
    #  reads the data member float QQuick3DParticleEmitter::m_particleScale
    return self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter15m_particleScale',
    )

  @m_particleEndScale.GET
  def _getM_particleEndScale(self) -> float:
    """
    Reads Qt's data member 'float
    QQuick3DParticleEmitter::m_particleEndScale'.
    """
    #  reads the data member float
    #      QQuick3DParticleEmitter::m_particleEndScale
    return self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter18m_particleEndScale',
    )

  @m_particleScaleVariation.GET
  def _getM_particleScaleVariation(self) -> float:
    """
    Reads Qt's data member 'float
    QQuick3DParticleEmitter::m_particleScaleVariation'.
    """
    #  reads the data member float
    #      QQuick3DParticleEmitter::m_particleScaleVariation
    return self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter24m_particleScaleVariation',
    )

  @m_particleEndScaleVariation.GET
  def _getM_particleEndScaleVariation(self) -> float:
    """
    Reads Qt's data member 'float
    QQuick3DParticleEmitter::m_particleEndScaleVariation'.
    """
    #  reads the data member float
    #      QQuick3DParticleEmitter::m_particleEndScaleVariation
    return self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter27m_particleEndScaleVariation',
    )

  @m_lifeSpan.GET
  def _getM_lifeSpan(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DParticleEmitter::m_lifeSpan'.
    """
    #  reads the data member int QQuick3DParticleEmitter::m_lifeSpan
    return self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter10m_lifeSpan',
    )

  @m_lifeSpanVariation.GET
  def _getM_lifeSpanVariation(self) -> int:
    """
    Reads Qt's data member 'int
    QQuick3DParticleEmitter::m_lifeSpanVariation'.
    """
    #  reads the data member int QQuick3DParticleEmitter::m_lifeSpanVariation
    return self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter19m_lifeSpanVariation',
    )

  @m_unemittedF.GET
  def _getM_unemittedF(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DParticleEmitter::m_unemittedF'.
    """
    #  reads the data member float QQuick3DParticleEmitter::m_unemittedF
    return self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter12m_unemittedF',
    )

  @m_depthBias.GET
  def _getM_depthBias(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DParticleEmitter::m_depthBias'.
    """
    #  reads the data member float QQuick3DParticleEmitter::m_depthBias
    return self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter11m_depthBias',
    )

  @m_particle.GET
  def _getM_particle(self) -> Optional[QQuick3DParticle]:
    """
    Reads Qt's data member 'QQuick3DParticle *
    QQuick3DParticleEmitter::m_particle'.
    """
    #  reads the data member QQuick3DParticle *
    #      QQuick3DParticleEmitter::m_particle
    address = self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter10m_particle',
    )
    from . import QQuick3DParticle
    return QQuick3DParticle._cuteAt(address)

  @m_shape.GET
  def _getM_shape(self) -> Optional[QQuick3DParticleAbstractShape]:
    """
    Reads Qt's data member 'QQuick3DParticleAbstractShape *
    QQuick3DParticleEmitter::m_shape'.
    """
    #  reads the data member QQuick3DParticleAbstractShape *
    #      QQuick3DParticleEmitter::m_shape
    address = self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter7m_shape',
    )
    from . import QQuick3DParticleAbstractShape
    return QQuick3DParticleAbstractShape._cuteAt(address)

  @m_particleRotation.GET
  def _getM_particleRotation(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QQuick3DParticleEmitter::m_particleRotation' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DParticleEmitter. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      QQuick3DParticleEmitter::m_particleRotation
    address = self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter18m_particleRotation',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_particleRotationVariation.GET
  def _getM_particleRotationVariation(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QQuick3DParticleEmitter::m_particleRotationVariation' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuick3DParticleEmitter. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D
    #      QQuick3DParticleEmitter::m_particleRotationVariation
    address = self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter27m_particleRotationVariation',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_particleRotationVelocity.GET
  def _getM_particleRotationVelocity(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QQuick3DParticleEmitter::m_particleRotationVelocity' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuick3DParticleEmitter. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D
    #      QQuick3DParticleEmitter::m_particleRotationVelocity
    address = self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter26m_particleRotationVelocity',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_particleRotationVelocityVariation.GET
  def _getM_particleRotationVelocityVariation(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QQuick3DParticleEmitter::m_particleRotationVelocityVariation' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuick3DParticleEmitter. It keeps this object alive while it
    is held.
    """
    #  reads the data member QVector3D
    #      QQuick3DParticleEmitter::m_particleRotationVelocityVariation
    address = self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter35m_particleRotationVelocityVa'
        'riation',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_enabled.GET
  def _getM_enabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DParticleEmitter::m_enabled'.
    """
    #  reads the data member bool QQuick3DParticleEmitter::m_enabled
    return self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter9m_enabled',
    )

  @m_clearData.GET
  def _getM_clearData(self) -> QQuick3DParticleData:
    """
    Reads Qt's data member 'QQuick3DParticleData
    QQuick3DParticleEmitter::m_clearData'.
    """
    #  reads the data member const QQuick3DParticleData
    #      QQuick3DParticleEmitter::m_clearData
    address = self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter11m_clearData',
    )
    from . import QQuick3DParticleData
    return QQuick3DParticleData._cuteOwning(address)

  @m_burstGenerated.GET
  def _getM_burstGenerated(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DParticleEmitter::m_burstGenerated'.
    """
    #  reads the data member bool QQuick3DParticleEmitter::m_burstGenerated
    return self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter16m_burstGenerated',
    )

  @m_systemSharedParent.GET
  def _getM_systemSharedParent(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode *
    QQuick3DParticleEmitter::m_systemSharedParent'.
    """
    #  reads the data member QQuick3DNode *
    #      QQuick3DParticleEmitter::m_systemSharedParent
    address = self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter20m_systemSharedParent',
    )
    return QQuick3DNode._cuteAt(address)

  @m_emitBursts.GET
  def _getM_emitBursts(self) -> QList[QQuick3DParticleEmitBurst]:
    """
    Reads Qt's data member 'QList<QQuick3DParticleEmitBurst *>
    QQuick3DParticleEmitter::m_emitBursts' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuick3DParticleEmitter. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuick3DParticleEmitBurst *>
    #      QQuick3DParticleEmitter::m_emitBursts
    address = self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter12m_emitBursts',
    )
    from . import QQuick3DParticleEmitBurst
    return QList[QQuick3DParticleEmitBurst]._cuteInside(address, self)

  @m_burstEmitData.GET
  def _getM_burstEmitData(self) -> QList[BurstEmitData]:
    """
    Reads Qt's data member 'QList<QQuick3DParticleEmitter::BurstEmitData>
    QQuick3DParticleEmitter::m_burstEmitData' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DParticleEmitter. It keeps this object alive while it is held.
    """
    #  reads the data member QList<BurstEmitData>
    #      QQuick3DParticleEmitter::m_burstEmitData
    address = self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter15m_burstEmitData',
    )
    return QList[QQuick3DParticleEmitter.BurstEmitData]._cuteInside(address, self)

  @m_reversed.GET
  def _getM_reversed(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DParticleEmitter::m_reversed'.
    """
    #  reads the data member bool QQuick3DParticleEmitter::m_reversed
    return self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter10m_reversed',
    )

  @m_emitMode.GET
  def _getM_emitMode(self) -> EmitMode:
    """
    Reads Qt's data member 'QQuick3DParticleEmitter::EmitMode
    QQuick3DParticleEmitter::m_emitMode'.
    """
    #  reads the data member EmitMode QQuick3DParticleEmitter::m_emitMode
    return QQuick3DParticleEmitter.EmitMode(self.uglySide.call(
        'ritual_get_23QQuick3DParticleEmitter10m_emitMode',
    ))

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DParticleEmitter::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DParticleEmitter::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuick3DParticleEmitter10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def enabled(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DParticleEmitter::enabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#enabled
    """
    #  bool QQuick3DParticleEmitter::enabled() const
    return self.uglySide.call(
        'ritual_ZNK23QQuick3DParticleEmitter7enabledEv',
    )

  def velocity(self) -> Optional[QQuick3DParticleDirection]:
    """
    Calls Qt's 'QQuick3DParticleDirection
    *QQuick3DParticleEmitter::velocity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#velocity

    Returns
    -------

    Optional[QQuick3DParticleDirection]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DParticleDirection *QQuick3DParticleEmitter::velocity() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuick3DParticleEmitter8velocityEv',
    )
    from . import QQuick3DParticleDirection
    return QQuick3DParticleDirection._cuteAt(address)

  def system(self) -> Optional[QQuick3DParticleSystem]:
    """
    Calls Qt's 'QQuick3DParticleSystem *QQuick3DParticleEmitter::system()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#system

    Returns
    -------

    Optional[QQuick3DParticleSystem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DParticleSystem *QQuick3DParticleEmitter::system() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuick3DParticleEmitter6systemEv',
    )
    from . import QQuick3DParticleSystem
    return QQuick3DParticleSystem._cuteAt(address)

  def emitRate(self) -> float:
    """
    Calls Qt's 'float QQuick3DParticleEmitter::emitRate() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#emitRate
    """
    #  float QQuick3DParticleEmitter::emitRate() const
    return self.uglySide.call(
        'ritual_ZNK23QQuick3DParticleEmitter8emitRateEv',
    )

  def particleScale(self) -> float:
    """
    Calls Qt's 'float QQuick3DParticleEmitter::particleScale() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#particleScale
    """
    #  float QQuick3DParticleEmitter::particleScale() const
    return self.uglySide.call(
        'ritual_ZNK23QQuick3DParticleEmitter13particleScaleEv',
    )

  def particleEndScale(self) -> float:
    """
    Calls Qt's 'float QQuick3DParticleEmitter::particleEndScale() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#particleEndScale
    """
    #  float QQuick3DParticleEmitter::particleEndScale() const
    return self.uglySide.call(
        'ritual_ZNK23QQuick3DParticleEmitter16particleEndScaleEv',
    )

  def particleScaleVariation(self) -> float:
    """
    Calls Qt's 'float QQuick3DParticleEmitter::particleScaleVariation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html
    """
    #  float QQuick3DParticleEmitter::particleScaleVariation() const
    return self.uglySide.call(
        'ritual_ZNK23QQuick3DParticleEmitter22particleScaleVariationEv',
    )

  def particleEndScaleVariation(self) -> float:
    """
    Calls Qt's 'float QQuick3DParticleEmitter::particleEndScaleVariation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html
    """
    #  float QQuick3DParticleEmitter::particleEndScaleVariation() const
    return self.uglySide.call(
        'ritual_ZNK23QQuick3DParticleEmitter25particleEndScaleVariationEv',
    )

  def lifeSpan(self) -> int:
    """
    Calls Qt's 'int QQuick3DParticleEmitter::lifeSpan() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#lifeSpan
    """
    #  int QQuick3DParticleEmitter::lifeSpan() const
    return self.uglySide.call(
        'ritual_ZNK23QQuick3DParticleEmitter8lifeSpanEv',
    )

  def lifeSpanVariation(self) -> int:
    """
    Calls Qt's 'int QQuick3DParticleEmitter::lifeSpanVariation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#lifeSpanVariation
    """
    #  int QQuick3DParticleEmitter::lifeSpanVariation() const
    return self.uglySide.call(
        'ritual_ZNK23QQuick3DParticleEmitter17lifeSpanVariationEv',
    )

  def particle(self) -> Optional[QQuick3DParticle]:
    """
    Calls Qt's 'QQuick3DParticle *QQuick3DParticleEmitter::particle() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#particle

    Returns
    -------

    Optional[QQuick3DParticle]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DParticle *QQuick3DParticleEmitter::particle() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuick3DParticleEmitter8particleEv',
    )
    from . import QQuick3DParticle
    return QQuick3DParticle._cuteAt(address)

  def shape(self) -> Optional[QQuick3DParticleAbstractShape]:
    """
    Calls Qt's 'QQuick3DParticleAbstractShape
    *QQuick3DParticleEmitter::shape() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dparticleemitter.html#shape

    Returns
    -------

    Optional[QQuick3DParticleAbstractShape]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DParticleAbstractShape *QQuick3DParticleEmitter::shape() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuick3DParticleEmitter5shapeEv',
    )
    from . import QQuick3DParticleAbstractShape
    return QQuick3DParticleAbstractShape._cuteAt(address)

  def particleRotation(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DParticleEmitter::particleRotation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#particleRotation

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DParticleEmitter::particleRotation() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuick3DParticleEmitter16particleRotationEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def particleRotationVariation(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D
    QQuick3DParticleEmitter::particleRotationVariation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DParticleEmitter::particleRotationVariation() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuick3DParticleEmitter25particleRotationVariationEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def particleRotationVelocity(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DParticleEmitter::particleRotationVelocity()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DParticleEmitter::particleRotationVelocity() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuick3DParticleEmitter24particleRotationVelocityEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def particleRotationVelocityVariation(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D
    QQuick3DParticleEmitter::particleRotationVelocityVariation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DParticleEmitter::particleRotationVelocityVariation()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK23QQuick3DParticleEmitter33particleRotationVelocityVaria'
        'tionEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def depthBias(self) -> float:
    """
    Calls Qt's 'float QQuick3DParticleEmitter::depthBias() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#depthBias
    """
    #  float QQuick3DParticleEmitter::depthBias() const
    return self.uglySide.call(
        'ritual_ZNK23QQuick3DParticleEmitter9depthBiasEv',
    )

  def reversed(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DParticleEmitter::reversed() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#reversed
    """
    #  bool QQuick3DParticleEmitter::reversed() const
    return self.uglySide.call(
        'ritual_ZNK23QQuick3DParticleEmitter8reversedEv',
    )

  def emitMode(self) -> EmitMode:
    """
    Calls Qt's 'EmitMode QQuick3DParticleEmitter::emitMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#emitMode

    Returns
    -------

    EmitMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'EmitMode(number)' gives.
    """
    #  EmitMode QQuick3DParticleEmitter::emitMode() const
    return QQuick3DParticleEmitter.EmitMode(self.uglySide.call(
        'ritual_ZNK23QQuick3DParticleEmitter8emitModeEv',
    ))

  @overload()
  def emitBurstCount(self) -> int:
    """
    Calls Qt's 'qsizetype QQuick3DParticleEmitter::emitBurstCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#emitBurstCount
    """
    #  qsizetype QQuick3DParticleEmitter::emitBurstCount() const
    return self.uglySide.call(
        'ritual_ZNK23QQuick3DParticleEmitter14emitBurstCountEv',
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def emitBurstCount(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype QQuick3DParticleEmitter::emitBurstCount(
    QQmlListProperty<QQuick3DParticleEmitBurst> *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#emitBurstCount

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DParticleEmitBurst>', which
      no cute class stands for, as a number: an int, passed on as it is. None
      is passed on as no address.
    """
    #  qsizetype QQuick3DParticleEmitter::emitBurstCount(
    #      QQmlListProperty<QQuick3DParticleEmitBurst> *a0)
    return Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN23QQuick3DParticleEmitter14emitBurstCountEP16QQmlListProp'
        'ertyI25QQuick3DParticleEmitBurstE',
        list,
    )

  @overload(int)
  @overload(NoneType)
  def emitBurstCount(self, *args: object, **kwargs: object) -> int:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QQuick3DParticleEmitter.emitBurstCount(...)', which calls Qt's 'static
    qsizetype QQuick3DParticleEmitter::emitBurstCount(
    QQmlListProperty<QQuick3DParticleEmitBurst> *a0)'.
    """
    return QQuick3DParticleEmitter.emitBurstCount(*args, **kwargs)

  @overload(int)
  def emitBurst(self, index: int) -> Optional[QQuick3DParticleEmitBurst]:
    """
    Calls Qt's 'QQuick3DParticleEmitBurst
    *QQuick3DParticleEmitter::emitBurst(qsizetype a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#emitBurst

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuick3DParticleEmitBurst]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DParticleEmitBurst
    #      *QQuick3DParticleEmitter::emitBurst(qsizetype a0) const
    address = self.uglySide.call(
        'ritual_ZNK23QQuick3DParticleEmitter9emitBurstEx', index,
    )
    from . import QQuick3DParticleEmitBurst
    return QQuick3DParticleEmitBurst._cuteAt(address)

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def emitBurst(
      list: Optional[int],
      i: int,
  ) -> Optional[QQuick3DParticleEmitBurst]:
    """
    Calls Qt's 'QQuick3DParticleEmitBurst
    *QQuick3DParticleEmitter::emitBurst(
    QQmlListProperty<QQuick3DParticleEmitBurst> *a0, qsizetype a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#emitBurst

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DParticleEmitBurst>', which
      no cute class stands for, as a number: an int, passed on as it is. None
      is passed on as no address.

    i : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuick3DParticleEmitBurst]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DParticleEmitBurst *QQuick3DParticleEmitter::emitBurst(
    #      QQmlListProperty<QQuick3DParticleEmitBurst> *a0, qsizetype a1)
    address = Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN23QQuick3DParticleEmitter9emitBurstEP16QQmlListPropertyI2'
        '5QQuick3DParticleEmitBurstEx',
        list, i,
    )
    from . import QQuick3DParticleEmitBurst
    return QQuick3DParticleEmitBurst._cuteAt(address)

  @overload(int, int)
  @overload(NoneType, int)
  def emitBurst(
      self,
      *args: object,
      **kwargs: object,
  ) -> Optional[QQuick3DParticleEmitBurst]:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QQuick3DParticleEmitter.emitBurst(...)', which calls Qt's 'static
    QQuick3DParticleEmitBurst *QQuick3DParticleEmitter::emitBurst(
    QQmlListProperty<QQuick3DParticleEmitBurst> *a0, qsizetype a1)'.
    """
    return QQuick3DParticleEmitter.emitBurst(*args, **kwargs)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_velocity.SET
  def _setM_velocity(self, value: QQuick3DParticleDirection) -> None:
    """
    Writes Qt's data member 'QQuick3DParticleDirection *
    QQuick3DParticleEmitter::m_velocity'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuick3DParticleDirection
    if not isinstance(value, (QQuick3DParticleDirection, NoneType)):
      raise TypeException(
          'm_velocity', value, QQuick3DParticleDirection, NoneType)
    #  writes the data member QQuick3DParticleDirection *
    #      QQuick3DParticleEmitter::m_velocity
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter10m_velocity',
        self._addressOf(value),
    )

  @m_system.SET
  def _setM_system(self, value: QQuick3DParticleSystem) -> None:
    """
    Writes Qt's data member 'QQuick3DParticleSystem *
    QQuick3DParticleEmitter::m_system'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DParticleSystem
    if not isinstance(value, (QQuick3DParticleSystem, NoneType)):
      raise TypeException(
          'm_system', value, QQuick3DParticleSystem, NoneType)
    #  writes the data member QQuick3DParticleSystem *
    #      QQuick3DParticleEmitter::m_system
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter8m_system',
        self._addressOf(value),
    )

  @m_emitRate.SET
  def _setM_emitRate(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DParticleEmitter::m_emitRate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_emitRate', value, int, float)
    #  writes the data member float QQuick3DParticleEmitter::m_emitRate
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter10m_emitRate', value,
    )

  @m_prevEmitTime.SET
  def _setM_prevEmitTime(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DParticleEmitter::m_prevEmitTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_prevEmitTime', value, int)
    #  writes the data member int QQuick3DParticleEmitter::m_prevEmitTime
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter14m_prevEmitTime', value,
    )

  @m_prevBurstTime.SET
  def _setM_prevBurstTime(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DParticleEmitter::m_prevBurstTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_prevBurstTime', value, int)
    #  writes the data member int QQuick3DParticleEmitter::m_prevBurstTime
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter15m_prevBurstTime', value,
    )

  @m_particleScale.SET
  def _setM_particleScale(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DParticleEmitter::m_particleScale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_particleScale', value, int, float)
    #  writes the data member float QQuick3DParticleEmitter::m_particleScale
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter15m_particleScale', value,
    )

  @m_particleEndScale.SET
  def _setM_particleEndScale(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QQuick3DParticleEmitter::m_particleEndScale'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_particleEndScale', value, int, float)
    #  writes the data member float
    #      QQuick3DParticleEmitter::m_particleEndScale
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter18m_particleEndScale', value,
    )

  @m_particleScaleVariation.SET
  def _setM_particleScaleVariation(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QQuick3DParticleEmitter::m_particleScaleVariation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_particleScaleVariation', value, int, float)
    #  writes the data member float
    #      QQuick3DParticleEmitter::m_particleScaleVariation
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter24m_particleScaleVariation',
        value,
    )

  @m_particleEndScaleVariation.SET
  def _setM_particleEndScaleVariation(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QQuick3DParticleEmitter::m_particleEndScaleVariation'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_particleEndScaleVariation', value, int, float)
    #  writes the data member float
    #      QQuick3DParticleEmitter::m_particleEndScaleVariation
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter27m_particleEndScaleVariation',
        value,
    )

  @m_lifeSpan.SET
  def _setM_lifeSpan(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DParticleEmitter::m_lifeSpan'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lifeSpan', value, int)
    #  writes the data member int QQuick3DParticleEmitter::m_lifeSpan
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter10m_lifeSpan', value,
    )

  @m_lifeSpanVariation.SET
  def _setM_lifeSpanVariation(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuick3DParticleEmitter::m_lifeSpanVariation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lifeSpanVariation', value, int)
    #  writes the data member int
    #      QQuick3DParticleEmitter::m_lifeSpanVariation
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter19m_lifeSpanVariation', value,
    )

  @m_unemittedF.SET
  def _setM_unemittedF(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DParticleEmitter::m_unemittedF'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_unemittedF', value, int, float)
    #  writes the data member float QQuick3DParticleEmitter::m_unemittedF
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter12m_unemittedF', value,
    )

  @m_depthBias.SET
  def _setM_depthBias(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DParticleEmitter::m_depthBias'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_depthBias', value, int, float)
    #  writes the data member float QQuick3DParticleEmitter::m_depthBias
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter11m_depthBias', value,
    )

  @m_particle.SET
  def _setM_particle(self, value: QQuick3DParticle) -> None:
    """
    Writes Qt's data member 'QQuick3DParticle *
    QQuick3DParticleEmitter::m_particle'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuick3DParticle
    if not isinstance(value, (QQuick3DParticle, NoneType)):
      raise TypeException('m_particle', value, QQuick3DParticle, NoneType)
    #  writes the data member QQuick3DParticle *
    #      QQuick3DParticleEmitter::m_particle
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter10m_particle',
        self._addressOf(value),
    )

  @m_shape.SET
  def _setM_shape(self, value: QQuick3DParticleAbstractShape) -> None:
    """
    Writes Qt's data member 'QQuick3DParticleAbstractShape *
    QQuick3DParticleEmitter::m_shape'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DParticleAbstractShape
    if not isinstance(value, (QQuick3DParticleAbstractShape, NoneType)):
      raise TypeException(
          'm_shape', value, QQuick3DParticleAbstractShape, NoneType)
    #  writes the data member QQuick3DParticleAbstractShape *
    #      QQuick3DParticleEmitter::m_shape
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter7m_shape',
        self._addressOf(value),
    )

  @m_particleRotation.SET
  def _setM_particleRotation(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuick3DParticleEmitter::m_particleRotation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_particleRotation', value, QVector3D)
    #  writes the data member QVector3D
    #      QQuick3DParticleEmitter::m_particleRotation
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter18m_particleRotation',
        self._valueOf(value),
    )

  @m_particleRotationVariation.SET
  def _setM_particleRotationVariation(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuick3DParticleEmitter::m_particleRotationVariation'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_particleRotationVariation', value, QVector3D)
    #  writes the data member QVector3D
    #      QQuick3DParticleEmitter::m_particleRotationVariation
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter27m_particleRotationVariation',
        self._valueOf(value),
    )

  @m_particleRotationVelocity.SET
  def _setM_particleRotationVelocity(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuick3DParticleEmitter::m_particleRotationVelocity'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_particleRotationVelocity', value, QVector3D)
    #  writes the data member QVector3D
    #      QQuick3DParticleEmitter::m_particleRotationVelocity
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter26m_particleRotationVelocity',
        self._valueOf(value),
    )

  @m_particleRotationVelocityVariation.SET
  def _setM_particleRotationVelocityVariation(
      self,
      value: QVector3D,
  ) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuick3DParticleEmitter::m_particleRotationVelocityVariation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException(
          'm_particleRotationVelocityVariation', value, QVector3D)
    #  writes the data member QVector3D
    #      QQuick3DParticleEmitter::m_particleRotationVelocityVariation
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter35m_particleRotationVelocityVa'
        'riation',
        self._valueOf(value),
    )

  @m_enabled.SET
  def _setM_enabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DParticleEmitter::m_enabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_enabled', value, bool)
    #  writes the data member bool QQuick3DParticleEmitter::m_enabled
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter9m_enabled', value,
    )

  @m_burstGenerated.SET
  def _setM_burstGenerated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DParticleEmitter::m_burstGenerated'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_burstGenerated', value, bool)
    #  writes the data member bool QQuick3DParticleEmitter::m_burstGenerated
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter16m_burstGenerated', value,
    )

  @m_systemSharedParent.SET
  def _setM_systemSharedParent(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode *
    QQuick3DParticleEmitter::m_systemSharedParent'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException(
          'm_systemSharedParent', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode *
    #      QQuick3DParticleEmitter::m_systemSharedParent
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter20m_systemSharedParent',
        self._addressOf(value),
    )

  @m_emitBursts.SET
  def _setM_emitBursts(
      self,
      value: QList[QQuick3DParticleEmitBurst],
  ) -> None:
    """
    Writes Qt's data member 'QList<QQuick3DParticleEmitBurst *>
    QQuick3DParticleEmitter::m_emitBursts'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuick3DParticleEmitBurst
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DParticleEmitBurst](value)
    if not isinstance(value, QList[QQuick3DParticleEmitBurst]):
      raise TypeException(
          'm_emitBursts', value, QList[QQuick3DParticleEmitBurst])
    #  writes the data member QList<QQuick3DParticleEmitBurst *>
    #      QQuick3DParticleEmitter::m_emitBursts
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter12m_emitBursts',
        self._valueOf(value),
    )

  @m_burstEmitData.SET
  def _setM_burstEmitData(self, value: QList[BurstEmitData]) -> None:
    """
    Writes Qt's data member 'QList<QQuick3DParticleEmitter::BurstEmitData>
    QQuick3DParticleEmitter::m_burstEmitData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DParticleEmitter.BurstEmitData](value)
    if not isinstance(value, QList[QQuick3DParticleEmitter.BurstEmitData]):
      raise TypeException(
          'm_burstEmitData', value, QList[QQuick3DParticleEmitter.BurstEmitData])
    #  writes the data member QList<BurstEmitData>
    #      QQuick3DParticleEmitter::m_burstEmitData
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter15m_burstEmitData',
        self._valueOf(value),
    )

  @m_reversed.SET
  def _setM_reversed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DParticleEmitter::m_reversed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_reversed', value, bool)
    #  writes the data member bool QQuick3DParticleEmitter::m_reversed
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter10m_reversed', value,
    )

  @m_emitMode.SET
  def _setM_emitMode(self, value: EmitMode) -> None:
    """
    Writes Qt's data member 'QQuick3DParticleEmitter::EmitMode
    QQuick3DParticleEmitter::m_emitMode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DParticleEmitter.EmitMode):
      raise TypeException(
          'm_emitMode', value, QQuick3DParticleEmitter.EmitMode)
    #  writes the data member EmitMode QQuick3DParticleEmitter::m_emitMode
    self.uglySide.call(
        'ritual_set_23QQuick3DParticleEmitter10m_emitMode', value.value,
    )

  @overload(bool)
  def setEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::setEnabled(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#setEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QQuick3DParticleEmitter::setEnabled(bool enabled)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter10setEnabledEb', enabled,
    )

  @overload(QQuick3DParticleDirection)
  @overload(NoneType)
  def setVelocity(
      self,
      velocity: Optional[QQuick3DParticleDirection],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleEmitter::setVelocity(QQuick3DParticleDirection
    *velocity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#setVelocity

    Parameters
    ----------

    velocity : Optional[QQuick3DParticleDirection]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleEmitter::setVelocity(QQuick3DParticleDirection
    #      *velocity)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter11setVelocityEP25QQuick3DParticl'
        'eDirection',
        self._addressOf(velocity),
    )

  @overload(QQuick3DParticleSystem)
  @overload(NoneType)
  def setSystem(self, system: Optional[QQuick3DParticleSystem]) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleEmitter::setSystem(QQuick3DParticleSystem *system)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#setSystem

    Parameters
    ----------

    system : Optional[QQuick3DParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleEmitter::setSystem(QQuick3DParticleSystem
    #      *system)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter9setSystemEP22QQuick3DParticleSy'
        'stem',
        self._addressOf(system),
    )

  @overload(float)
  def setEmitRate(self, emitRate: float) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::setEmitRate(float emitRate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#setEmitRate

    Parameters
    ----------

    emitRate : float
      Passed on as it is.
    """
    #  void QQuick3DParticleEmitter::setEmitRate(float emitRate)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter11setEmitRateEf', emitRate,
    )

  @overload(float)
  def setParticleScale(self, particleScale: float) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::setParticleScale(float
    particleScale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#setParticleScale

    Parameters
    ----------

    particleScale : float
      Passed on as it is.
    """
    #  void QQuick3DParticleEmitter::setParticleScale(float particleScale)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter16setParticleScaleEf',
        particleScale,
    )

  @overload(float)
  def setParticleEndScale(self, particleEndScale: float) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::setParticleEndScale(float
    particleEndScale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#setParticleEndScale

    Parameters
    ----------

    particleEndScale : float
      Passed on as it is.
    """
    #  void QQuick3DParticleEmitter::setParticleEndScale(float
    #      particleEndScale)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter19setParticleEndScaleEf',
        particleEndScale,
    )

  @overload(float)
  def setParticleScaleVariation(self, particleScaleVariation: float) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::setParticleScaleVariation(float
    particleScaleVariation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html

    Parameters
    ----------

    particleScaleVariation : float
      Passed on as it is.
    """
    #  void QQuick3DParticleEmitter::setParticleScaleVariation(float
    #      particleScaleVariation)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter25setParticleScaleVariationEf',
        particleScaleVariation,
    )

  @overload(float)
  def setParticleEndScaleVariation(
      self,
      particleEndScaleVariation: float,
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleEmitter::setParticleEndScaleVariation(float
    particleEndScaleVariation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html

    Parameters
    ----------

    particleEndScaleVariation : float
      Passed on as it is.
    """
    #  void QQuick3DParticleEmitter::setParticleEndScaleVariation(float
    #      particleEndScaleVariation)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter28setParticleEndScaleVariationEf',
        particleEndScaleVariation,
    )

  @overload(int)
  def setLifeSpan(self, lifeSpan: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::setLifeSpan(int lifeSpan)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#setLifeSpan

    Parameters
    ----------

    lifeSpan : int
      Passed on as it is.
    """
    #  void QQuick3DParticleEmitter::setLifeSpan(int lifeSpan)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter11setLifeSpanEi', lifeSpan,
    )

  @overload(int)
  def setLifeSpanVariation(self, lifeSpanVariation: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::setLifeSpanVariation(int
    lifeSpanVariation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#setLifeSpanVariation

    Parameters
    ----------

    lifeSpanVariation : int
      Passed on as it is.
    """
    #  void QQuick3DParticleEmitter::setLifeSpanVariation(int
    #      lifeSpanVariation)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter20setLifeSpanVariationEi',
        lifeSpanVariation,
    )

  @overload(QQuick3DParticle)
  @overload(NoneType)
  def setParticle(self, particle: Optional[QQuick3DParticle]) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::setParticle(QQuick3DParticle
    *particle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#setParticle

    Parameters
    ----------

    particle : Optional[QQuick3DParticle]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleEmitter::setParticle(QQuick3DParticle *particle)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter11setParticleEP16QQuick3DParticl'
        'e',
        self._addressOf(particle),
    )

  @overload(QQuick3DParticleAbstractShape)
  @overload(NoneType)
  def setShape(self, shape: Optional[QQuick3DParticleAbstractShape]) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleEmitter::setShape(QQuick3DParticleAbstractShape *shape)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#setShape

    Parameters
    ----------

    shape : Optional[QQuick3DParticleAbstractShape]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleEmitter::setShape(QQuick3DParticleAbstractShape
    #      *shape)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter8setShapeEP29QQuick3DParticleAbs'
        'tractShape',
        self._addressOf(shape),
    )

  @overload(QVector3D)
  def setParticleRotation(self, particleRotation: QVector3D) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::setParticleRotation(const
    QVector3D &particleRotation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#setParticleRotation

    Parameters
    ----------

    particleRotation : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuick3DParticleEmitter::setParticleRotation(const QVector3D
    #      &particleRotation)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter19setParticleRotationERK9QVector'
        '3D',
        self._valueOf(particleRotation),
    )

  @overload(QVector3D)
  def setParticleRotationVariation(
      self,
      particleRotationVariation: QVector3D,
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleEmitter::setParticleRotationVariation(const QVector3D
    &particleRotationVariation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html

    Parameters
    ----------

    particleRotationVariation : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuick3DParticleEmitter::setParticleRotationVariation(const
    #      QVector3D &particleRotationVariation)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter28setParticleRotationVariationER'
        'K9QVector3D',
        self._valueOf(particleRotationVariation),
    )

  @overload(QVector3D)
  def setParticleRotationVelocity(
      self,
      particleRotationVelocity: QVector3D,
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleEmitter::setParticleRotationVelocity(const QVector3D
    &particleRotationVelocity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html

    Parameters
    ----------

    particleRotationVelocity : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuick3DParticleEmitter::setParticleRotationVelocity(const
    #      QVector3D &particleRotationVelocity)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter27setParticleRotationVelocityERK'
        '9QVector3D',
        self._valueOf(particleRotationVelocity),
    )

  @overload(QVector3D)
  def setParticleRotationVelocityVariation(
      self,
      particleRotationVelocityVariation: QVector3D,
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleEmitter::setParticleRotationVelocityVariation(const
    QVector3D &particleRotationVelocityVariation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html

    Parameters
    ----------

    particleRotationVelocityVariation : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuick3DParticleEmitter::setParticleRotationVelocityVariation(
    #      const QVector3D &particleRotationVelocityVariation)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter36setParticleRotationVelocityVar'
        'iationERK9QVector3D',
        self._valueOf(particleRotationVelocityVariation),
    )

  @overload(float)
  def setDepthBias(self, bias: float) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::setDepthBias(float bias)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#setDepthBias

    Parameters
    ----------

    bias : float
      Passed on as it is.
    """
    #  void QQuick3DParticleEmitter::setDepthBias(float bias)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter12setDepthBiasEf', bias,
    )

  @overload(bool)
  def setReversed(self, reversed: bool) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::setReversed(bool reversed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#setReversed

    Parameters
    ----------

    reversed : bool
      Passed on as it is.
    """
    #  void QQuick3DParticleEmitter::setReversed(bool reversed)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter11setReversedEb', reversed,
    )

  @overload(EmitMode)
  def setEmitMode(self, mode: EmitMode) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::setEmitMode(EmitMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#setEmitMode

    Parameters
    ----------

    mode : EmitMode
      Passed on as its number.
    """
    #  void QQuick3DParticleEmitter::setEmitMode(EmitMode mode)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter11setEmitModeENS_8EmitModeE',
        mode.value,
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
    'QQuick3DParticleEmitter::QQuick3DParticleEmitter(QQuick3DNode *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html

    Parameters
    ----------

    parent : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DParticleEmitter::QQuick3DParticleEmitter(QQuick3DNode *parent)
    self._noteCreation(QQuick3DParticleEmitter, lambda: Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN23QQuick3DParticleEmitterC1EP12QQuick3DNode',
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
  def burst(self, count: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::burst(int count)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dparticleemitter.html#burst

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void QQuick3DParticleEmitter::burst(int count)
    ritual = 'ritual_ZN23QQuick3DParticleEmitter5burstEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QQuick3DParticleEmitter5burstEi'
    self.uglySide.call(ritual, count)

  @overload(int, int)
  def burst(self, count: int, duration: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::burst(int count, int
    duration)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dparticleemitter.html#burst

    Parameters
    ----------

    count : int
      Passed on as it is.

    duration : int
      Passed on as it is.
    """
    #  void QQuick3DParticleEmitter::burst(int count, int duration)
    ritual = 'ritual_ZN23QQuick3DParticleEmitter5burstEii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QQuick3DParticleEmitter5burstEii'
    self.uglySide.call(ritual, count, duration)

  @overload(int, int, QVector3D)
  def burst(self, count: int, duration: int, position: QVector3D) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::burst(int count, int duration,
    const QVector3D &position)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dparticleemitter.html#burst

    Parameters
    ----------

    count : int
      Passed on as it is.

    duration : int
      Passed on as it is.

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuick3DParticleEmitter::burst(int count, int duration, const
    #      QVector3D &position)
    ritual = 'ritual_ZN23QQuick3DParticleEmitter5burstEiiRK9QVector3D'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QQuick3DParticleEmitter5burstEiiRK9QVector3D'
    self.uglySide.call(ritual, count, duration, self._valueOf(position))

  def velocityChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::velocityChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#velocityChanged
    """
    #  void QQuick3DParticleEmitter::velocityChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter15velocityChangedEv',
    )

  def systemChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::systemChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#systemChanged
    """
    #  void QQuick3DParticleEmitter::systemChanged()
    self.uglySide.call('ritual_ZN23QQuick3DParticleEmitter13systemChangedEv')

  def emitRateChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::emitRateChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#emitRateChanged
    """
    #  void QQuick3DParticleEmitter::emitRateChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter15emitRateChangedEv',
    )

  def particleScaleChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::particleScaleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#particleScaleChanged
    """
    #  void QQuick3DParticleEmitter::particleScaleChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter20particleScaleChangedEv',
    )

  def particleEndScaleChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::particleEndScaleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html
    """
    #  void QQuick3DParticleEmitter::particleEndScaleChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter23particleEndScaleChangedEv',
    )

  def particleScaleVariationChanged(self) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleEmitter::particleScaleVariationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html
    """
    #  void QQuick3DParticleEmitter::particleScaleVariationChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter29particleScaleVariationChangedE'
        'v',
    )

  def particleEndScaleVariationChanged(self) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleEmitter::particleEndScaleVariationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html
    """
    #  void QQuick3DParticleEmitter::particleEndScaleVariationChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter32particleEndScaleVariationChang'
        'edEv',
    )

  def lifeSpanChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::lifeSpanChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#lifeSpanChanged
    """
    #  void QQuick3DParticleEmitter::lifeSpanChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter15lifeSpanChangedEv',
    )

  def lifeSpanVariationChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::lifeSpanVariationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html
    """
    #  void QQuick3DParticleEmitter::lifeSpanVariationChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter24lifeSpanVariationChangedEv',
    )

  def particleChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::particleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#particleChanged
    """
    #  void QQuick3DParticleEmitter::particleChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter15particleChangedEv',
    )

  def shapeChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::shapeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#shapeChanged
    """
    #  void QQuick3DParticleEmitter::shapeChanged()
    self.uglySide.call('ritual_ZN23QQuick3DParticleEmitter12shapeChangedEv')

  def particleRotationChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::particleRotationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html
    """
    #  void QQuick3DParticleEmitter::particleRotationChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter23particleRotationChangedEv',
    )

  def particleRotationVariationChanged(self) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleEmitter::particleRotationVariationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html
    """
    #  void QQuick3DParticleEmitter::particleRotationVariationChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter32particleRotationVariationChang'
        'edEv',
    )

  def particleRotationVelocityChanged(self) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleEmitter::particleRotationVelocityChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html
    """
    #  void QQuick3DParticleEmitter::particleRotationVelocityChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter31particleRotationVelocityChange'
        'dEv',
    )

  def particleRotationVariationVelocityChanged(self) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleEmitter::particleRotationVariationVelocityChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html
    """
    #  void
    #      QQuick3DParticleEmitter::particleRotationVariationVelocityChanged(
    #      )
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter40particleRotationVariationVeloc'
        'ityChangedEv',
    )

  def enabledChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::enabledChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#enabledChanged
    """
    #  void QQuick3DParticleEmitter::enabledChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter14enabledChangedEv',
    )

  def depthBiasChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::depthBiasChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#depthBiasChanged
    """
    #  void QQuick3DParticleEmitter::depthBiasChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter16depthBiasChangedEv',
    )

  def reversedChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::reversedChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#reversedChanged
    """
    #  void QQuick3DParticleEmitter::reversedChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter15reversedChangedEv',
    )

  def emitModeChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::emitModeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#emitModeChanged
    """
    #  void QQuick3DParticleEmitter::emitModeChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter15emitModeChangedEv',
    )

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#componentComplete
    """
    #  void QQuick3DParticleEmitter::componentComplete()
    ritual = 'ritual_ZN23QQuick3DParticleEmitter17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QQuick3DParticleEmitter17componentCompleteEv'
    self.uglySide.call(ritual)

  @overload(QQuick3DParticleEmitBurst)
  @overload(NoneType)
  def registerEmitBurst(
      self,
      emitBurst: Optional[QQuick3DParticleEmitBurst],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleEmitter::registerEmitBurst(QQuick3DParticleEmitBurst
    *emitBurst)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#registerEmitBurst

    Parameters
    ----------

    emitBurst : Optional[QQuick3DParticleEmitBurst]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleEmitter::registerEmitBurst(
    #      QQuick3DParticleEmitBurst *emitBurst)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter17registerEmitBurstEP25QQuick3DP'
        'articleEmitBurst',
        self._addressOf(emitBurst),
    )

  @overload(QQuick3DParticleEmitBurst)
  @overload(NoneType)
  def unRegisterEmitBurst(
      self,
      emitBurst: Optional[QQuick3DParticleEmitBurst],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleEmitter::unRegisterEmitBurst(QQuick3DParticleEmitBurst
    *emitBurst)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#unRegisterEmitBurst

    Parameters
    ----------

    emitBurst : Optional[QQuick3DParticleEmitBurst]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleEmitter::unRegisterEmitBurst(
    #      QQuick3DParticleEmitBurst *emitBurst)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter19unRegisterEmitBurstEP25QQuick3'
        'DParticleEmitBurst',
        self._addressOf(emitBurst),
    )

  def generateEmitBursts(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::generateEmitBursts()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#generateEmitBursts
    """
    #  void QQuick3DParticleEmitter::generateEmitBursts()
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter18generateEmitBurstsEv',
    )

  @overload(QQuick3DParticle, float, QMatrix4x4, QQuaternion, QVector3D)
  @overload(NoneType, float, QMatrix4x4, QQuaternion, QVector3D)
  @overload(QQuick3DParticle, float, QMatrix4x4, QQuaternion, QVector3D, int)
  @overload(NoneType, float, QMatrix4x4, QQuaternion, QVector3D, int)
  @overload(
      QQuick3DParticle, float, QMatrix4x4, QQuaternion, QVector3D, int,
      QVector3D,
  )
  @overload(
      NoneType, float, QMatrix4x4, QQuaternion, QVector3D, int, QVector3D,
  )
  @overload(
      QQuick3DParticle, float, QMatrix4x4, QQuaternion, QVector3D, int,
      QVector3D, QVector3D,
  )
  @overload(
      NoneType, float, QMatrix4x4, QQuaternion, QVector3D, int, QVector3D,
      QVector3D,
  )
  def emitParticle(
      self,
      particle: Optional[QQuick3DParticle],
      startTime: float,
      transform: QMatrix4x4,
      parentRotation: QQuaternion,
      centerPos: QVector3D,
      index: int = -1,
      velocity: Optional[QVector3D] = None,
      normal: Optional[QVector3D] = None,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::emitParticle(QQuick3DParticle
    *particle, float startTime, const QMatrix4x4 &transform, const
    QQuaternion &parentRotation, const QVector3D &centerPos, int index, const
    QVector3D &velocity, const QVector3D &normal)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#emitParticle

    Parameters
    ----------

    particle : Optional[QQuick3DParticle]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    startTime : float
      Passed on as it is.

    transform : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    parentRotation : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.

    centerPos : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    index : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    velocity : Optional[QVector3D]
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own. May be left out, as in Qt: a new 'QVector3D()' is then passed on.

    normal : Optional[QVector3D]
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own. May be left out, as in Qt: a new 'QVector3D()' is then passed on.
    """
    #  void QQuick3DParticleEmitter::emitParticle(QQuick3DParticle *particle,
    #      float startTime, const QMatrix4x4 &transform, const QQuaternion
    #      &parentRotation, const QVector3D &centerPos, int index, const
    #      QVector3D &velocity, const QVector3D &normal)
    if velocity is None:
      from ..QtGui import QVector3D
      velocity = QVector3D()
    if normal is None:
      from ..QtGui import QVector3D
      normal = QVector3D()
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter12emitParticleEP16QQuick3DPartic'
        'lefRK10QMatrix4x4RK11QQuaternionRK9QVector3DiSA_SA_',
        self._addressOf(particle), startTime, self._valueOf(transform),
        self._valueOf(parentRotation), self._valueOf(centerPos), index,
        self._valueOf(velocity), self._valueOf(normal),
    )

  def emitParticles(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::emitParticles()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#emitParticles
    """
    #  void QQuick3DParticleEmitter::emitParticles()
    self.uglySide.call('ritual_ZN23QQuick3DParticleEmitter13emitParticlesEv')

  @overload(QQuick3DParticleModelBlendParticle)
  @overload(NoneType)
  def emitActivationNodeParticles(
      self,
      particle: Optional[QQuick3DParticleModelBlendParticle],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::emitActivationNodeParticles(
    QQuick3DParticleModelBlendParticle *particle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html

    Parameters
    ----------

    particle : Optional[QQuick3DParticleModelBlendParticle]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleEmitter::emitActivationNodeParticles(
    #      QQuick3DParticleModelBlendParticle *particle)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter27emitActivationNodeParticlesEP3'
        '4QQuick3DParticleModelBlendParticle',
        self._addressOf(particle),
    )

  @overload(QQuick3DParticleEmitBurstData)
  def emitParticlesBurst(self, burst: QQuick3DParticleEmitBurstData) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::emitParticlesBurst(const
    QQuick3DParticleEmitBurstData &burst)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#emitParticlesBurst

    Parameters
    ----------

    burst : QQuick3DParticleEmitBurstData
      Passed on as a value: Qt reads the C++ QQuick3DParticleEmitBurstData,
      which stays Python's own.
    """
    #  void QQuick3DParticleEmitter::emitParticlesBurst(const
    #      QQuick3DParticleEmitBurstData &burst)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter18emitParticlesBurstERK29QQuick3'
        'DParticleEmitBurstData',
        self._valueOf(burst),
    )

  def getEmitAmount(self) -> int:
    """
    Calls Qt's 'int QQuick3DParticleEmitter::getEmitAmount()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#getEmitAmount
    """
    #  int QQuick3DParticleEmitter::getEmitAmount()
    return self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter13getEmitAmountEv',
    )

  @overload()
  @overload(int)
  def getEmitAmountFromDynamicBursts(self, triggerType: int = 0) -> int:
    """
    Calls Qt's 'int
    QQuick3DParticleEmitter::getEmitAmountFromDynamicBursts(int
    triggerType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html

    Parameters
    ----------

    triggerType : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  int QQuick3DParticleEmitter::getEmitAmountFromDynamicBursts(int
    #      triggerType)
    return self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter30getEmitAmountFromDynamicBursts'
        'Ei',
        triggerType,
    )

  def reset(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dparticleemitter.html#reset
    """
    #  void QQuick3DParticleEmitter::reset()
    self.uglySide.call('ritual_ZN23QQuick3DParticleEmitter5resetEv')

  @overload(QQuick3DParticleEmitBurst)
  @overload(NoneType)
  def appendEmitBurst(self, n: Optional[QQuick3DParticleEmitBurst]) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleEmitter::appendEmitBurst(QQuick3DParticleEmitBurst *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#appendEmitBurst

    Parameters
    ----------

    n : Optional[QQuick3DParticleEmitBurst]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      QQuick3DParticleEmitter::appendEmitBurst(QQuick3DParticleEmitBurst
    #      *a0)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter15appendEmitBurstEP25QQuick3DPar'
        'ticleEmitBurst',
        self._addressOf(n),
    )

  @staticmethod
  @overload(int, QQuick3DParticleEmitBurst)
  @overload(int, NoneType)
  @overload(NoneType, QQuick3DParticleEmitBurst)
  @overload(NoneType, NoneType)
  def appendEmitBurst(
      list: Optional[int],
      p: Optional[QQuick3DParticleEmitBurst],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::appendEmitBurst(
    QQmlListProperty<QQuick3DParticleEmitBurst> *a0,
    QQuick3DParticleEmitBurst *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#appendEmitBurst

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DParticleEmitBurst>', which
      no cute class stands for, as a number: an int, passed on as it is. None
      is passed on as no address.

    p : Optional[QQuick3DParticleEmitBurst]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleEmitter::appendEmitBurst(
    #      QQmlListProperty<QQuick3DParticleEmitBurst> *a0,
    #      QQuick3DParticleEmitBurst *a1)
    Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN23QQuick3DParticleEmitter15appendEmitBurstEP16QQmlListPro'
        'pertyI25QQuick3DParticleEmitBurstEPS1_',
        list, CuteMixin._addressOf(p),
    )

  @overload(int, QQuick3DParticleEmitBurst)
  @overload(int, NoneType)
  @overload(NoneType, QQuick3DParticleEmitBurst)
  @overload(NoneType, NoneType)
  def appendEmitBurst(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QQuick3DParticleEmitter.appendEmitBurst(...)', which calls Qt's 'static
    void QQuick3DParticleEmitter::appendEmitBurst(
    QQmlListProperty<QQuick3DParticleEmitBurst> *a0,
    QQuick3DParticleEmitBurst *a1)'.
    """
    return QQuick3DParticleEmitter.appendEmitBurst(*args, **kwargs)

  @overload()
  def clearEmitBursts(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::clearEmitBursts()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#clearEmitBursts
    """
    #  void QQuick3DParticleEmitter::clearEmitBursts()
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter15clearEmitBurstsEv',
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def clearEmitBursts(list: Optional[int]) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::clearEmitBursts(
    QQmlListProperty<QQuick3DParticleEmitBurst> *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#clearEmitBursts

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DParticleEmitBurst>', which
      no cute class stands for, as a number: an int, passed on as it is. None
      is passed on as no address.
    """
    #  void QQuick3DParticleEmitter::clearEmitBursts(
    #      QQmlListProperty<QQuick3DParticleEmitBurst> *a0)
    Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN23QQuick3DParticleEmitter15clearEmitBurstsEP16QQmlListPro'
        'pertyI25QQuick3DParticleEmitBurstE',
        list,
    )

  @overload(int)
  @overload(NoneType)
  def clearEmitBursts(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QQuick3DParticleEmitter.clearEmitBursts(...)', which calls Qt's 'static
    void QQuick3DParticleEmitter::clearEmitBursts(
    QQmlListProperty<QQuick3DParticleEmitBurst> *a0)'.
    """
    return QQuick3DParticleEmitter.clearEmitBursts(*args, **kwargs)

  @overload(int, QQuick3DParticleEmitBurst)
  @overload(int, NoneType)
  def replaceEmitBurst(
      self,
      index: int,
      n: Optional[QQuick3DParticleEmitBurst],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::replaceEmitBurst(qsizetype a0,
    QQuick3DParticleEmitBurst *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#replaceEmitBurst

    Parameters
    ----------

    index : int
      Passed on as it is.

    n : Optional[QQuick3DParticleEmitBurst]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleEmitter::replaceEmitBurst(qsizetype a0,
    #      QQuick3DParticleEmitBurst *a1)
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter16replaceEmitBurstExP25QQuick3DP'
        'articleEmitBurst',
        index, self._addressOf(n),
    )

  @staticmethod
  @overload(int, int, QQuick3DParticleEmitBurst)
  @overload(int, int, NoneType)
  @overload(NoneType, int, QQuick3DParticleEmitBurst)
  @overload(NoneType, int, NoneType)
  def replaceEmitBurst(
      list: Optional[int],
      i: int,
      p: Optional[QQuick3DParticleEmitBurst],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::replaceEmitBurst(
    QQmlListProperty<QQuick3DParticleEmitBurst> *a0, qsizetype a1,
    QQuick3DParticleEmitBurst *a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#replaceEmitBurst

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DParticleEmitBurst>', which
      no cute class stands for, as a number: an int, passed on as it is. None
      is passed on as no address.

    i : int
      Passed on as it is.

    p : Optional[QQuick3DParticleEmitBurst]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleEmitter::replaceEmitBurst(
    #      QQmlListProperty<QQuick3DParticleEmitBurst> *a0, qsizetype a1,
    #      QQuick3DParticleEmitBurst *a2)
    Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN23QQuick3DParticleEmitter16replaceEmitBurstEP16QQmlListPr'
        'opertyI25QQuick3DParticleEmitBurstExPS1_',
        list, i, CuteMixin._addressOf(p),
    )

  @overload(int, int, QQuick3DParticleEmitBurst)
  @overload(int, int, NoneType)
  @overload(NoneType, int, QQuick3DParticleEmitBurst)
  @overload(NoneType, int, NoneType)
  def replaceEmitBurst(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QQuick3DParticleEmitter.replaceEmitBurst(...)', which calls Qt's 'static
    void QQuick3DParticleEmitter::replaceEmitBurst(
    QQmlListProperty<QQuick3DParticleEmitBurst> *a0, qsizetype a1,
    QQuick3DParticleEmitBurst *a2)'.
    """
    return QQuick3DParticleEmitter.replaceEmitBurst(*args, **kwargs)

  @overload()
  def removeLastEmitBurst(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::removeLastEmitBurst()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#removeLastEmitBurst
    """
    #  void QQuick3DParticleEmitter::removeLastEmitBurst()
    self.uglySide.call(
        'ritual_ZN23QQuick3DParticleEmitter19removeLastEmitBurstEv',
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def removeLastEmitBurst(list: Optional[int]) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitter::removeLastEmitBurst(
    QQmlListProperty<QQuick3DParticleEmitBurst> *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitter.html#removeLastEmitBurst

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DParticleEmitBurst>', which
      no cute class stands for, as a number: an int, passed on as it is. None
      is passed on as no address.
    """
    #  void QQuick3DParticleEmitter::removeLastEmitBurst(
    #      QQmlListProperty<QQuick3DParticleEmitBurst> *a0)
    Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN23QQuick3DParticleEmitter19removeLastEmitBurstEP16QQmlLis'
        'tPropertyI25QQuick3DParticleEmitBurstE',
        list,
    )

  @overload(int)
  @overload(NoneType)
  def removeLastEmitBurst(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QQuick3DParticleEmitter.removeLastEmitBurst(...)', which calls Qt's
    'static void QQuick3DParticleEmitter::removeLastEmitBurst(
    QQmlListProperty<QQuick3DParticleEmitBurst> *a0)'.
    """
    return QQuick3DParticleEmitter.removeLastEmitBurst(*args, **kwargs)

  @staticmethod
  def emitBursts(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuick3DParticleEmitBurst>
    QQuick3DParticleEmitter::emitBursts()': gives a type Python has no way to
    take yet.
    """
    raise NotImplementedError(
        "'QQuick3DParticleEmitter.emitBursts' has no cute function yet. "
        "Qt's 'QQmlListProperty<QQuick3DParticleEmitBurst> "
        "QQuick3DParticleEmitter::emitBursts()': gives a type Python has no "
        "way to take yet.")


#  Qt's 'QList<QQuick3DParticleEmitter *>': the list of
#  QQuick3DParticleEmitter, which 'QList[QQuick3DParticleEmitter]' gives. It
#  is made here, so that there is one as soon as there can be a
#  QQuick3DParticleEmitter.
QList.createSpecialization(
    QQuick3DParticleEmitter, 'address',
    make='ritual_list_make_QQuick3DParticleEmitter_ptr',
    add='ritual_list_add_QQuick3DParticleEmitter_ptr',
    size='ritual_list_size_QQuick3DParticleEmitter_ptr',
    at='ritual_list_at_QQuick3DParticleEmitter_ptr',
    drop='ritual_list_drop_QQuick3DParticleEmitter_ptr',
)
