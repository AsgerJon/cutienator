"""
QQuick3DParticleModelBlendParticle binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticlemodelblendparticle_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DParticleModelBlendParticle to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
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
from ..QtQuick3D import QQuick3DObject
from . import QQuick3DParticle

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QMatrix4x4, QVector3D, QVector4D
  from ..QtQml import QQmlComponent
  from ..QtQuick3DRuntimeRender import QSSGParticleBuffer
  from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
  from ..QtQuick3D import QQuick3DNode
  from . import QQuick3DParticleEmitter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']
  QQmlComponent = WAIT['QQmlComponent']
  QQuick3DNode = WAIT['QQuick3DNode']
  QQuick3DParticleEmitter = WAIT['QQuick3DParticleEmitter']
  QSSGParticleBuffer = WAIT['QSSGParticleBuffer']
  QSSGRenderGraphObject = WAIT['QSSGRenderGraphObject']
  QVector3D = WAIT['QVector3D']
  QVector4D = WAIT['QVector4D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DParticleModelBlendParticle(QQuick3DParticle):
  """
  The cute side of Qt's QQuick3DParticleModelBlendParticle: a plain Python
  object standing in front of one C++ QQuick3DParticleModelBlendParticle.

  It is built on the cute 'QQuick3DParticle', as Qt's
  QQuick3DParticleModelBlendParticle is built on Qt's QQuick3DParticle, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DParticleModelBlendParticle that has a ritual
  and that Python can call so far, 39 names in all: 'metaObject', 'tr',
  'delegate', 'endNode', 'modelBlendMode', 'endTime', 'activationNode',
  'emitMode', 'setDelegate', 'setEndNode', 'setEndTime', 'setModelBlendMode',
  'setActivationNode', 'setEmitMode', 'delegateChanged',
  'blendFactorChanged', 'endNodeChanged', 'modelBlendModeChanged',
  'endTimeChanged', 'activationNodeChanged', 'emitModeChanged', 'itemChange',
  'reset', 'lastParticle', 'doSetMaxAmount', 'componentComplete',
  'nextCurrentIndex', 'setParticleData', 'particleCenter',
  'particleEndPosition', 'particleEndRotation', 'randomIndex',
  'commitParticles', 'updateSpatialNode', 'updateParticleBuffer',
  'regenerate', 'updateParticles', 'handleEndNodeChanged', 'perEmitterData'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QQuick3DParticleModelBlendParticle that Python can read are
  attributes, 20 in all: 'm_triangleParticleData', 'm_centerData',
  'm_randomParticles', 'n_noPerEmitterData', 'm_nextEmitterIndex',
  'm_delegate', 'm_model', 'm_modelGeometry', 'm_endNode',
  'm_endNodePosition', 'm_endNodeRotation', 'm_endNodeScale',
  'm_endRotationMatrix', 'm_particleCount', 'm_modelBlendMode', 'm_endTime',
  'm_dataChanged', 'm_emitMode', 'm_activationNode', 'm_maxTriangleRadius';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DParticleModelBlendParticle::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int
    QQuick3DParticleModelBlendParticle::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's
    'QQuick3DParticleModelBlendParticle::~QQuick3DParticleModelBlendParticle(
    )': the destructor: Python never removes a C++
    QQuick3DParticleModelBlendParticle.

  What has no ritual
  ------------------

  2 of the 45 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DParticleModelBlendParticle is created at the first use,
    not by 'QQuick3DParticleModelBlendParticle(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DParticleModelBlendParticle.
  - Qt tells when it has removed the C++ QQuick3DParticleModelBlendParticle.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuick3DParticleModelBlendParticle, each a
  #  class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class ModelBlendEmitMode(CuteNum):
    """
    The enum 'QQuick3DParticleModelBlendParticle::ModelBlendEmitMode' of Qt,
    with the 3 names Qt gives in it.
    """

    Sequential = Kee[int](0)
    Random = Kee[int](1)
    Activation = Kee[int](2)

  class ModelBlendMode(CuteNum):
    """
    The enum 'QQuick3DParticleModelBlendParticle::ModelBlendMode' of Qt, with
    the 3 names Qt gives in it.
    """

    Explode = Kee[int](0)
    Construct = Kee[int](1)
    Transfer = Kee[int](2)

  #  The classes Qt writes inside QQuick3DParticleModelBlendParticle, each a
  #  class in here as in C++.

  class PerEmitterData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DParticleModelBlendParticle::PerEmitterData:
    a plain Python object standing in front of one C++
    QQuick3DParticleModelBlendParticle::PerEmitterData.

    C++ hands a QQuick3DParticleModelBlendParticle::PerEmitterData around as
    a copy, so every C++ QQuick3DParticleModelBlendParticle::PerEmitterData
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuick3DParticleModelBlendParticle::PerEmitterData
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QQuick3DParticleModelBlendParticle::PerEmitterData that
    Python can read are attributes, 3 in all: 'particleCount',
    'emitterIndex', 'emitter'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QQuick3DParticleModelBlendParticle::PerEmitterData::~PerEmitterData(
      )': the destructor: Python removes its C++
      QQuick3DParticleModelBlendParticle::PerEmitterData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QQuick3DParticleModelBlendParticle::PerEmitterData is created
      at the first use, not by
      'QQuick3DParticleModelBlendParticle::PerEmitterData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DParticleModelBlendParticle::PerEmitterData
      back gives a copy the ritual made for Python, in a new cute
      QQuick3DParticleModelBlendParticle::PerEmitterData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DParticleModelBlendParticle::PerEmitterData'

    #  Qt's '~QQuick3DParticleModelBlendParticle::PerEmitterData()'. Naming
    #  it makes this a value class: Python owns every C++
    #  QQuick3DParticleModelBlendParticle::PerEmitterData behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN34QQuick3DParticleModelBlendParticle14PerEmitterDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QQuick3DParticleModelBlendParticle::PerEmitterData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    particleCount = Field()
    emitterIndex = Field()
    emitter = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @particleCount.GET
    def _getParticleCount(self) -> int:
      """
      Reads Qt's data member 'int
      QQuick3DParticleModelBlendParticle::PerEmitterData::particleCount'.
      """
      #  reads the data member int
      #      QQuick3DParticleModelBlendParticle::PerEmitterData::
      #      particleCount
      return self.uglySide.call(
          'ritual_get_34QQuick3DParticleModelBlendParticle14PerEmitterData1'
          '3particleCount',
      )

    @emitterIndex.GET
    def _getEmitterIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QQuick3DParticleModelBlendParticle::PerEmitterData::emitterIndex'.
      """
      #  reads the data member int
      #      QQuick3DParticleModelBlendParticle::PerEmitterData::emitterIndex
      return self.uglySide.call(
          'ritual_get_34QQuick3DParticleModelBlendParticle14PerEmitterData1'
          '2emitterIndex',
      )

    @emitter.GET
    def _getEmitter(self) -> Optional[QQuick3DParticleEmitter]:
      """
      Reads Qt's data member 'const QQuick3DParticleEmitter *
      QQuick3DParticleModelBlendParticle::PerEmitterData::emitter'.
      """
      #  reads the data member const QQuick3DParticleEmitter *
      #      QQuick3DParticleModelBlendParticle::PerEmitterData::emitter
      address = self.uglySide.call(
          'ritual_get_34QQuick3DParticleModelBlendParticle14PerEmitterData7'
          'emitter',
      )
      from . import QQuick3DParticleEmitter
      return QQuick3DParticleEmitter._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @particleCount.SET
    def _setParticleCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuick3DParticleModelBlendParticle::PerEmitterData::particleCount'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('particleCount', value, int)
      #  writes the data member int
      #      QQuick3DParticleModelBlendParticle::PerEmitterData::
      #      particleCount
      self.uglySide.call(
          'ritual_set_34QQuick3DParticleModelBlendParticle14PerEmitterData1'
          '3particleCount',
          value,
      )

    @emitterIndex.SET
    def _setEmitterIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuick3DParticleModelBlendParticle::PerEmitterData::emitterIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('emitterIndex', value, int)
      #  writes the data member int
      #      QQuick3DParticleModelBlendParticle::PerEmitterData::emitterIndex
      self.uglySide.call(
          'ritual_set_34QQuick3DParticleModelBlendParticle14PerEmitterData1'
          '2emitterIndex',
          value,
      )

    @emitter.SET
    def _setEmitter(self, value: QQuick3DParticleEmitter) -> None:
      """
      Writes Qt's data member 'const QQuick3DParticleEmitter *
      QQuick3DParticleModelBlendParticle::PerEmitterData::emitter'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from . import QQuick3DParticleEmitter
      if not isinstance(value, (QQuick3DParticleEmitter, NoneType)):
        raise TypeException(
            'emitter', value, QQuick3DParticleEmitter, NoneType)
      #  writes the data member const QQuick3DParticleEmitter *
      #      QQuick3DParticleModelBlendParticle::PerEmitterData::emitter
      self.uglySide.call(
          'ritual_set_34QQuick3DParticleModelBlendParticle14PerEmitterData7'
          'emitter',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PerEmitterData:
      """
      Gives a new QQuick3DParticleModelBlendParticle::PerEmitterData made by
      Qt's copy constructor: a C++
      QQuick3DParticleModelBlendParticle::PerEmitterData of its own, which
      Python owns, holding what this one holds.
      """
      return QQuick3DParticleModelBlendParticle.PerEmitterData(self)

    def __deepcopy__(self, memo: dict) -> PerEmitterData:
      """As '__copy__': C++ copies a QQuick3DParticleModelBlendParticle::PerEmitterData whole."""
      return QQuick3DParticleModelBlendParticle.PerEmitterData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DParticleModelBlendParticle::PerEmitterData::PerEmitterData()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle-peremitterdata.html
      """
      #  QQuick3DParticleModelBlendParticle::PerEmitterData::PerEmitterData()
      self._noteCreation(
          QQuick3DParticleModelBlendParticle.PerEmitterData,
          lambda: Rituals.callFrom(
              'QtQuick3DParticles',
              'ritual_ZN34QQuick3DParticleModelBlendParticle14PerEmitterDat'
              'aC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuick3DParticleModelBlendParticle.PerEmitterData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DParticleModelBlendParticle::PerEmitterData::PerEmitterData(
      const QQuick3DParticleModelBlendParticle::PerEmitterData &other)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle-peremitterdata.html

      Parameters
      ----------

      other : QQuick3DParticleModelBlendParticle.PerEmitterData
        Passed on as a value: Qt reads the C++
        QQuick3DParticleModelBlendParticle::PerEmitterData, which stays
        Python's own.
      """
      #  QQuick3DParticleModelBlendParticle::PerEmitterData::
      #      PerEmitterData(const
      #      QQuick3DParticleModelBlendParticle::PerEmitterData &other)
      self._noteCreation(
          QQuick3DParticleModelBlendParticle.PerEmitterData,
          lambda: Rituals.callFrom(
              'QtQuick3DParticles',
              'ritual_ZN34QQuick3DParticleModelBlendParticle14PerEmitterDat'
              'aC1ERKS0_',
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

  class TriangleParticleData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QQuick3DParticleModelBlendParticle::TriangleParticleData: a plain Python
    object standing in front of one C++
    QQuick3DParticleModelBlendParticle::TriangleParticleData.

    C++ hands a QQuick3DParticleModelBlendParticle::TriangleParticleData
    around as a copy, so every C++
    QQuick3DParticleModelBlendParticle::TriangleParticleData behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's
    QQuick3DParticleModelBlendParticle::TriangleParticleData yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuick3DParticleModelBlendParticle::TriangleParticleData that Python can
    read are attributes, 7 in all: 'position', 'rotation', 'center', 'color',
    'age', 'size', 'emitterIndex'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuick3DParticleModelBlendParticle::TriangleParticleData::
      ~TriangleParticleData()': the destructor: Python removes its C++
      QQuick3DParticleModelBlendParticle::TriangleParticleData by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QQuick3DParticleModelBlendParticle::TriangleParticleData is
      created at the first use, not by
      'QQuick3DParticleModelBlendParticle::TriangleParticleData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QQuick3DParticleModelBlendParticle::TriangleParticleData back gives a
      copy the ritual made for Python, in a new cute
      QQuick3DParticleModelBlendParticle::TriangleParticleData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DParticleModelBlendParticle::TriangleParticleData'

    #  Qt's '~QQuick3DParticleModelBlendParticle::TriangleParticleData()'.
    #  Naming it makes this a value class: Python owns every C++
    #  QQuick3DParticleModelBlendParticle::TriangleParticleData behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN34QQuick3DParticleModelBlendParticle20TriangleParticleDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QQuick3DParticleModelBlendParticle::TriangleParticleData, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    position = Field()
    rotation = Field()
    center = Field()
    color = Field()
    age = Field()
    size = Field()
    emitterIndex = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @position.GET
    def _getPosition(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QQuick3DParticleModelBlendParticle::TriangleParticleData::position' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      QQuick3DParticleModelBlendParticle::TriangleParticleData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QVector3D
      #      QQuick3DParticleModelBlendParticle::TriangleParticleData::
      #      position
      address = self.uglySide.call(
          'ritual_get_34QQuick3DParticleModelBlendParticle20TriangleParticl'
          'eData8position',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @rotation.GET
    def _getRotation(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QQuick3DParticleModelBlendParticle::TriangleParticleData::rotation' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      QQuick3DParticleModelBlendParticle::TriangleParticleData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QVector3D
      #      QQuick3DParticleModelBlendParticle::TriangleParticleData::
      #      rotation
      address = self.uglySide.call(
          'ritual_get_34QQuick3DParticleModelBlendParticle20TriangleParticl'
          'eData8rotation',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @center.GET
    def _getCenter(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QQuick3DParticleModelBlendParticle::TriangleParticleData::center' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      QQuick3DParticleModelBlendParticle::TriangleParticleData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QVector3D
      #      QQuick3DParticleModelBlendParticle::TriangleParticleData::center
      address = self.uglySide.call(
          'ritual_get_34QQuick3DParticleModelBlendParticle20TriangleParticl'
          'eData6center',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @color.GET
    def _getColor(self) -> QVector4D:
      """
      Reads Qt's data member 'QVector4D
      QQuick3DParticleModelBlendParticle::TriangleParticleData::color' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      QQuick3DParticleModelBlendParticle::TriangleParticleData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QVector4D
      #      QQuick3DParticleModelBlendParticle::TriangleParticleData::color
      address = self.uglySide.call(
          'ritual_get_34QQuick3DParticleModelBlendParticle20TriangleParticl'
          'eData5color',
      )
      from ..QtGui import QVector4D
      return QVector4D._cuteInside(address, self)

    @age.GET
    def _getAge(self) -> float:
      """
      Reads Qt's data member 'float
      QQuick3DParticleModelBlendParticle::TriangleParticleData::age'.
      """
      #  reads the data member float
      #      QQuick3DParticleModelBlendParticle::TriangleParticleData::age
      return self.uglySide.call(
          'ritual_get_34QQuick3DParticleModelBlendParticle20TriangleParticl'
          'eData3age',
      )

    @size.GET
    def _getSize(self) -> float:
      """
      Reads Qt's data member 'float
      QQuick3DParticleModelBlendParticle::TriangleParticleData::size'.
      """
      #  reads the data member float
      #      QQuick3DParticleModelBlendParticle::TriangleParticleData::size
      return self.uglySide.call(
          'ritual_get_34QQuick3DParticleModelBlendParticle20TriangleParticl'
          'eData4size',
      )

    @emitterIndex.GET
    def _getEmitterIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QQuick3DParticleModelBlendParticle::TriangleParticleData::emitterIndex'.
      """
      #  reads the data member int
      #      QQuick3DParticleModelBlendParticle::TriangleParticleData::
      #      emitterIndex
      return self.uglySide.call(
          'ritual_get_34QQuick3DParticleModelBlendParticle20TriangleParticl'
          'eData12emitterIndex',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @position.SET
    def _setPosition(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QQuick3DParticleModelBlendParticle::TriangleParticleData::position'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('position', value, QVector3D)
      #  writes the data member QVector3D
      #      QQuick3DParticleModelBlendParticle::TriangleParticleData::
      #      position
      self.uglySide.call(
          'ritual_set_34QQuick3DParticleModelBlendParticle20TriangleParticl'
          'eData8position',
          self._valueOf(value),
      )

    @rotation.SET
    def _setRotation(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QQuick3DParticleModelBlendParticle::TriangleParticleData::rotation'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('rotation', value, QVector3D)
      #  writes the data member QVector3D
      #      QQuick3DParticleModelBlendParticle::TriangleParticleData::
      #      rotation
      self.uglySide.call(
          'ritual_set_34QQuick3DParticleModelBlendParticle20TriangleParticl'
          'eData8rotation',
          self._valueOf(value),
      )

    @center.SET
    def _setCenter(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QQuick3DParticleModelBlendParticle::TriangleParticleData::center'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('center', value, QVector3D)
      #  writes the data member QVector3D
      #      QQuick3DParticleModelBlendParticle::TriangleParticleData::center
      self.uglySide.call(
          'ritual_set_34QQuick3DParticleModelBlendParticle20TriangleParticl'
          'eData6center',
          self._valueOf(value),
      )

    @color.SET
    def _setColor(self, value: QVector4D) -> None:
      """
      Writes Qt's data member 'QVector4D
      QQuick3DParticleModelBlendParticle::TriangleParticleData::color'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector4D
      if not isinstance(value, QVector4D):
        raise TypeException('color', value, QVector4D)
      #  writes the data member QVector4D
      #      QQuick3DParticleModelBlendParticle::TriangleParticleData::color
      self.uglySide.call(
          'ritual_set_34QQuick3DParticleModelBlendParticle20TriangleParticl'
          'eData5color',
          self._valueOf(value),
      )

    @age.SET
    def _setAge(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QQuick3DParticleModelBlendParticle::TriangleParticleData::age'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('age', value, int, float)
      #  writes the data member float
      #      QQuick3DParticleModelBlendParticle::TriangleParticleData::age
      self.uglySide.call(
          'ritual_set_34QQuick3DParticleModelBlendParticle20TriangleParticl'
          'eData3age',
          value,
      )

    @size.SET
    def _setSize(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QQuick3DParticleModelBlendParticle::TriangleParticleData::size'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('size', value, int, float)
      #  writes the data member float
      #      QQuick3DParticleModelBlendParticle::TriangleParticleData::size
      self.uglySide.call(
          'ritual_set_34QQuick3DParticleModelBlendParticle20TriangleParticl'
          'eData4size',
          value,
      )

    @emitterIndex.SET
    def _setEmitterIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuick3DParticleModelBlendParticle::TriangleParticleData::emitterIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('emitterIndex', value, int)
      #  writes the data member int
      #      QQuick3DParticleModelBlendParticle::TriangleParticleData::
      #      emitterIndex
      self.uglySide.call(
          'ritual_set_34QQuick3DParticleModelBlendParticle20TriangleParticl'
          'eData12emitterIndex',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TriangleParticleData:
      """
      Gives a new QQuick3DParticleModelBlendParticle::TriangleParticleData
      made by Qt's copy constructor: a C++
      QQuick3DParticleModelBlendParticle::TriangleParticleData of its own,
      which Python owns, holding what this one holds.
      """
      return QQuick3DParticleModelBlendParticle.TriangleParticleData(self)

    def __deepcopy__(self, memo: dict) -> TriangleParticleData:
      """As '__copy__': C++ copies a QQuick3DParticleModelBlendParticle::TriangleParticleData whole."""
      return QQuick3DParticleModelBlendParticle.TriangleParticleData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DParticleModelBlendParticle::TriangleParticleData::
      TriangleParticleData()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle-triangleparticledata.html
      """
      #  QQuick3DParticleModelBlendParticle::TriangleParticleData::
      #      TriangleParticleData()
      self._noteCreation(
          QQuick3DParticleModelBlendParticle.TriangleParticleData,
          lambda: Rituals.callFrom(
              'QtQuick3DParticles',
              'ritual_ZN34QQuick3DParticleModelBlendParticle20TriangleParti'
              'cleDataC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuick3DParticleModelBlendParticle.TriangleParticleData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DParticleModelBlendParticle::TriangleParticleData::
      TriangleParticleData(const
      QQuick3DParticleModelBlendParticle::TriangleParticleData &other)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle-triangleparticledata.html

      Parameters
      ----------

      other : QQuick3DParticleModelBlendParticle.TriangleParticleData
        Passed on as a value: Qt reads the C++
        QQuick3DParticleModelBlendParticle::TriangleParticleData, which stays
        Python's own.
      """
      #  QQuick3DParticleModelBlendParticle::TriangleParticleData::
      #      TriangleParticleData(const
      #      QQuick3DParticleModelBlendParticle::TriangleParticleData &other)
      self._noteCreation(
          QQuick3DParticleModelBlendParticle.TriangleParticleData,
          lambda: Rituals.callFrom(
              'QtQuick3DParticles',
              'ritual_ZN34QQuick3DParticleModelBlendParticle20TriangleParti'
              'cleDataC1ERKS0_',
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

  #  Qt's 'QList<QQuick3DParticleModelBlendParticle::TriangleParticleData>':
  #  the list of QQuick3DParticleModelBlendParticle::TriangleParticleData,
  #  which 'QList[TriangleParticleData]' gives. It is made here, so that
  #  there is one as soon as there can be a
  #  QQuick3DParticleModelBlendParticle::TriangleParticleData.
  QList.createSpecialization(
      TriangleParticleData, 'value',
      make='ritual_list_make_QQuick3DParticleModelBlendParticle__TriangleParticleData',
      add='ritual_list_add_QQuick3DParticleModelBlendParticle__TriangleParticleData',
      size='ritual_list_size_QQuick3DParticleModelBlendParticle__TriangleParticleData',
      at='ritual_list_at_QQuick3DParticleModelBlendParticle__TriangleParticleData',
      drop='ritual_list_drop_QQuick3DParticleModelBlendParticle__TriangleParticleData',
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
    Calls Qt's 'QString QQuick3DParticleModelBlendParticle::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html#tr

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
    #  QString QQuick3DParticleModelBlendParticle::tr(const char *s, const
    #      char *c, int n)
    return Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN34QQuick3DParticleModelBlendParticle2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DParticleModelBlendParticle'
  #  The signals Qt declares in QQuick3DParticleModelBlendParticle, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'delegateChanged', 'blendFactorChanged', 'endNodeChanged',
      'modelBlendModeChanged', 'endTimeChanged', 'activationNodeChanged',
      'emitModeChanged',
  )

  #  What C++ makes a QQuick3DParticleModelBlendParticle of, unasked, where a
  #  QQuick3DParticleModelBlendParticle is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQuick3DParticleModelBlendParticle is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QQuick3DNode',)

  #  A C++ QQuick3DParticleModelBlendParticle Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DParticleModelBlendParticle'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DParticleModelBlendParticle, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_triangleParticleData = Field()
  m_centerData = Field()
  m_randomParticles = Field()
  n_noPerEmitterData = Field()
  m_nextEmitterIndex = Field()
  m_delegate = Field()
  m_model = Field()
  m_modelGeometry = Field()
  m_endNode = Field()
  m_endNodePosition = Field()
  m_endNodeRotation = Field()
  m_endNodeScale = Field()
  m_endRotationMatrix = Field()
  m_particleCount = Field()
  m_modelBlendMode = Field()
  m_endTime = Field()
  m_dataChanged = Field()
  m_emitMode = Field()
  m_activationNode = Field()
  m_maxTriangleRadius = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_triangleParticleData.GET
  def _getM_triangleParticleData(self) -> QList[TriangleParticleData]:
    """
    Reads Qt's data member
    'QVector<QQuick3DParticleModelBlendParticle::TriangleParticleData>
    QQuick3DParticleModelBlendParticle::m_triangleParticleData' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuick3DParticleModelBlendParticle. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector<TriangleParticleData>
    #      QQuick3DParticleModelBlendParticle::m_triangleParticleData
    address = self.uglySide.call(
        'ritual_get_34QQuick3DParticleModelBlendParticle22m_triangleParticl'
        'eData',
    )
    return QList[QQuick3DParticleModelBlendParticle.TriangleParticleData]._cuteInside(address, self)

  @m_centerData.GET
  def _getM_centerData(self) -> QList[QVector3D]:
    """
    Reads Qt's data member 'QVector<QVector3D>
    QQuick3DParticleModelBlendParticle::m_centerData' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DParticleModelBlendParticle. It keeps this object alive while it
    is held.
    """
    #  reads the data member QVector<QVector3D>
    #      QQuick3DParticleModelBlendParticle::m_centerData
    address = self.uglySide.call(
        'ritual_get_34QQuick3DParticleModelBlendParticle12m_centerData',
    )
    from ..QtGui import QVector3D
    return QList[QVector3D]._cuteInside(address, self)

  @m_randomParticles.GET
  def _getM_randomParticles(self) -> QList[int]:
    """
    Reads Qt's data member 'QVector<int>
    QQuick3DParticleModelBlendParticle::m_randomParticles' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuick3DParticleModelBlendParticle. It keeps this object alive while
    it is held.
    """
    #  reads the data member QVector<int>
    #      QQuick3DParticleModelBlendParticle::m_randomParticles
    address = self.uglySide.call(
        'ritual_get_34QQuick3DParticleModelBlendParticle17m_randomParticles',
    )
    return QList[int]._cuteInside(address, self)

  @n_noPerEmitterData.GET
  def _getN_noPerEmitterData(self) -> PerEmitterData:
    """
    Reads Qt's data member
    'QQuick3DParticleModelBlendParticle::PerEmitterData
    QQuick3DParticleModelBlendParticle::n_noPerEmitterData' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuick3DParticleModelBlendParticle. It keeps this object alive while
    it is held.
    """
    #  reads the data member PerEmitterData
    #      QQuick3DParticleModelBlendParticle::n_noPerEmitterData
    address = self.uglySide.call(
        'ritual_get_34QQuick3DParticleModelBlendParticle18n_noPerEmitterDat'
        'a',
    )
    return QQuick3DParticleModelBlendParticle.PerEmitterData._cuteInside(address, self)

  @m_nextEmitterIndex.GET
  def _getM_nextEmitterIndex(self) -> int:
    """
    Reads Qt's data member 'int
    QQuick3DParticleModelBlendParticle::m_nextEmitterIndex'.
    """
    #  reads the data member int
    #      QQuick3DParticleModelBlendParticle::m_nextEmitterIndex
    return self.uglySide.call(
        'ritual_get_34QQuick3DParticleModelBlendParticle18m_nextEmitterInde'
        'x',
    )

  @m_delegate.GET
  def _getM_delegate(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent *
    QQuick3DParticleModelBlendParticle::m_delegate'.
    """
    #  reads the data member QQmlComponent *
    #      QQuick3DParticleModelBlendParticle::m_delegate
    address = self.uglySide.call(
        'ritual_get_34QQuick3DParticleModelBlendParticle10m_delegate',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @m_model.GET
  def _getM_model(self) -> Optional[QQuick3DModel]:
    """
    Reads Qt's data member 'QQuick3DModel *
    QQuick3DParticleModelBlendParticle::m_model'.
    """
    #  reads the data member QQuick3DModel *
    #      QQuick3DParticleModelBlendParticle::m_model
    address = self.uglySide.call(
        'ritual_get_34QQuick3DParticleModelBlendParticle7m_model',
    )
    from ..QtQuick3D import QQuick3DModel
    return QQuick3DModel._cuteAt(address)

  @m_modelGeometry.GET
  def _getM_modelGeometry(self) -> Optional[QQuick3DGeometry]:
    """
    Reads Qt's data member 'QQuick3DGeometry *
    QQuick3DParticleModelBlendParticle::m_modelGeometry'.
    """
    #  reads the data member QQuick3DGeometry *
    #      QQuick3DParticleModelBlendParticle::m_modelGeometry
    address = self.uglySide.call(
        'ritual_get_34QQuick3DParticleModelBlendParticle15m_modelGeometry',
    )
    from ..QtQuick3D import QQuick3DGeometry
    return QQuick3DGeometry._cuteAt(address)

  @m_endNode.GET
  def _getM_endNode(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode *
    QQuick3DParticleModelBlendParticle::m_endNode'.
    """
    #  reads the data member QQuick3DNode *
    #      QQuick3DParticleModelBlendParticle::m_endNode
    address = self.uglySide.call(
        'ritual_get_34QQuick3DParticleModelBlendParticle9m_endNode',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @m_endNodePosition.GET
  def _getM_endNodePosition(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QQuick3DParticleModelBlendParticle::m_endNodePosition' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuick3DParticleModelBlendParticle. It keeps this object alive while
    it is held.
    """
    #  reads the data member QVector3D
    #      QQuick3DParticleModelBlendParticle::m_endNodePosition
    address = self.uglySide.call(
        'ritual_get_34QQuick3DParticleModelBlendParticle17m_endNodePosition',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_endNodeRotation.GET
  def _getM_endNodeRotation(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QQuick3DParticleModelBlendParticle::m_endNodeRotation' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuick3DParticleModelBlendParticle. It keeps this object alive while
    it is held.
    """
    #  reads the data member QVector3D
    #      QQuick3DParticleModelBlendParticle::m_endNodeRotation
    address = self.uglySide.call(
        'ritual_get_34QQuick3DParticleModelBlendParticle17m_endNodeRotation',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_endNodeScale.GET
  def _getM_endNodeScale(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QQuick3DParticleModelBlendParticle::m_endNodeScale' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuick3DParticleModelBlendParticle. It keeps this object alive while
    it is held.
    """
    #  reads the data member QVector3D
    #      QQuick3DParticleModelBlendParticle::m_endNodeScale
    address = self.uglySide.call(
        'ritual_get_34QQuick3DParticleModelBlendParticle14m_endNodeScale',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_endRotationMatrix.GET
  def _getM_endRotationMatrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4
    QQuick3DParticleModelBlendParticle::m_endRotationMatrix' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQuick3DParticleModelBlendParticle. It keeps this object
    alive while it is held.
    """
    #  reads the data member QMatrix4x4
    #      QQuick3DParticleModelBlendParticle::m_endRotationMatrix
    address = self.uglySide.call(
        'ritual_get_34QQuick3DParticleModelBlendParticle19m_endRotationMatr'
        'ix',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @m_particleCount.GET
  def _getM_particleCount(self) -> int:
    """
    Reads Qt's data member 'int
    QQuick3DParticleModelBlendParticle::m_particleCount'.
    """
    #  reads the data member int
    #      QQuick3DParticleModelBlendParticle::m_particleCount
    return self.uglySide.call(
        'ritual_get_34QQuick3DParticleModelBlendParticle15m_particleCount',
    )

  @m_modelBlendMode.GET
  def _getM_modelBlendMode(self) -> ModelBlendMode:
    """
    Reads Qt's data member
    'QQuick3DParticleModelBlendParticle::ModelBlendMode
    QQuick3DParticleModelBlendParticle::m_modelBlendMode'.
    """
    #  reads the data member ModelBlendMode
    #      QQuick3DParticleModelBlendParticle::m_modelBlendMode
    return QQuick3DParticleModelBlendParticle.ModelBlendMode(
        self.uglySide.call(
            'ritual_get_34QQuick3DParticleModelBlendParticle16m_modelBlendM'
            'ode',
        ))

  @m_endTime.GET
  def _getM_endTime(self) -> int:
    """
    Reads Qt's data member 'int
    QQuick3DParticleModelBlendParticle::m_endTime'.
    """
    #  reads the data member int
    #      QQuick3DParticleModelBlendParticle::m_endTime
    return self.uglySide.call(
        'ritual_get_34QQuick3DParticleModelBlendParticle9m_endTime',
    )

  @m_dataChanged.GET
  def _getM_dataChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DParticleModelBlendParticle::m_dataChanged'.
    """
    #  reads the data member bool
    #      QQuick3DParticleModelBlendParticle::m_dataChanged
    return self.uglySide.call(
        'ritual_get_34QQuick3DParticleModelBlendParticle13m_dataChanged',
    )

  @m_emitMode.GET
  def _getM_emitMode(self) -> ModelBlendEmitMode:
    """
    Reads Qt's data member
    'QQuick3DParticleModelBlendParticle::ModelBlendEmitMode
    QQuick3DParticleModelBlendParticle::m_emitMode'.
    """
    #  reads the data member ModelBlendEmitMode
    #      QQuick3DParticleModelBlendParticle::m_emitMode
    return QQuick3DParticleModelBlendParticle.ModelBlendEmitMode(
        self.uglySide.call(
            'ritual_get_34QQuick3DParticleModelBlendParticle10m_emitMode',
        ))

  @m_activationNode.GET
  def _getM_activationNode(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode *
    QQuick3DParticleModelBlendParticle::m_activationNode'.
    """
    #  reads the data member QQuick3DNode *
    #      QQuick3DParticleModelBlendParticle::m_activationNode
    address = self.uglySide.call(
        'ritual_get_34QQuick3DParticleModelBlendParticle16m_activationNode',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @m_maxTriangleRadius.GET
  def _getM_maxTriangleRadius(self) -> float:
    """
    Reads Qt's data member 'float
    QQuick3DParticleModelBlendParticle::m_maxTriangleRadius'.
    """
    #  reads the data member float
    #      QQuick3DParticleModelBlendParticle::m_maxTriangleRadius
    return self.uglySide.call(
        'ritual_get_34QQuick3DParticleModelBlendParticle19m_maxTriangleRadi'
        'us',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QQuick3DParticleModelBlendParticle::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DParticleModelBlendParticle::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK34QQuick3DParticleModelBlendParticle10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def delegate(self) -> Optional[QQmlComponent]:
    """
    Calls Qt's 'QQmlComponent *QQuick3DParticleModelBlendParticle::delegate()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html#delegate

    Returns
    -------

    Optional[QQmlComponent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlComponent *QQuick3DParticleModelBlendParticle::delegate() const
    address = self.uglySide.call(
        'ritual_ZNK34QQuick3DParticleModelBlendParticle8delegateEv',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  def endNode(self) -> Optional[QQuick3DNode]:
    """
    Calls Qt's 'QQuick3DNode *QQuick3DParticleModelBlendParticle::endNode()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html#endNode

    Returns
    -------

    Optional[QQuick3DNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DNode *QQuick3DParticleModelBlendParticle::endNode() const
    address = self.uglySide.call(
        'ritual_ZNK34QQuick3DParticleModelBlendParticle7endNodeEv',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  def modelBlendMode(self) -> ModelBlendMode:
    """
    Calls Qt's 'ModelBlendMode
    QQuick3DParticleModelBlendParticle::modelBlendMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html

    Returns
    -------

    ModelBlendMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ModelBlendMode(number)'
      gives.
    """
    #  ModelBlendMode QQuick3DParticleModelBlendParticle::modelBlendMode()
    #      const
    return QQuick3DParticleModelBlendParticle.ModelBlendMode(
        self.uglySide.call(
            'ritual_ZNK34QQuick3DParticleModelBlendParticle14modelBlendMode'
            'Ev',
        ))

  def endTime(self) -> int:
    """
    Calls Qt's 'int QQuick3DParticleModelBlendParticle::endTime() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html#endTime
    """
    #  int QQuick3DParticleModelBlendParticle::endTime() const
    return self.uglySide.call(
        'ritual_ZNK34QQuick3DParticleModelBlendParticle7endTimeEv',
    )

  def activationNode(self) -> Optional[QQuick3DNode]:
    """
    Calls Qt's 'QQuick3DNode
    *QQuick3DParticleModelBlendParticle::activationNode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html

    Returns
    -------

    Optional[QQuick3DNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DNode *QQuick3DParticleModelBlendParticle::activationNode()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK34QQuick3DParticleModelBlendParticle14activationNodeEv',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  def emitMode(self) -> ModelBlendEmitMode:
    """
    Calls Qt's 'ModelBlendEmitMode
    QQuick3DParticleModelBlendParticle::emitMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html#emitMode

    Returns
    -------

    ModelBlendEmitMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'ModelBlendEmitMode(number)' gives.
    """
    #  ModelBlendEmitMode QQuick3DParticleModelBlendParticle::emitMode()
    #      const
    return QQuick3DParticleModelBlendParticle.ModelBlendEmitMode(
        self.uglySide.call(
            'ritual_ZNK34QQuick3DParticleModelBlendParticle8emitModeEv',
        ))

  def lastParticle(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DParticleModelBlendParticle::lastParticle()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html
    """
    #  bool QQuick3DParticleModelBlendParticle::lastParticle() const
    return self.uglySide.call(
        'ritual_ZNK34QQuick3DParticleModelBlendParticle12lastParticleEv',
    )

  @overload(int)
  def particleCenter(self, particleIndex: int) -> QVector3D:
    """
    Calls Qt's 'QVector3D
    QQuick3DParticleModelBlendParticle::particleCenter(int particleIndex)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html

    Parameters
    ----------

    particleIndex : int
      Passed on as it is.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DParticleModelBlendParticle::particleCenter(int
    #      particleIndex) const
    address = self.uglySide.call(
        'ritual_ZNK34QQuick3DParticleModelBlendParticle14particleCenterEi',
        particleIndex,
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(int)
  def particleEndPosition(self, particleIndex: int) -> QVector3D:
    """
    Calls Qt's 'QVector3D
    QQuick3DParticleModelBlendParticle::particleEndPosition(int
    particleIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html

    Parameters
    ----------

    particleIndex : int
      Passed on as it is.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DParticleModelBlendParticle::particleEndPosition(int
    #      particleIndex) const
    address = self.uglySide.call(
        'ritual_ZNK34QQuick3DParticleModelBlendParticle19particleEndPositio'
        'nEi',
        particleIndex,
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(int)
  def particleEndRotation(self, particleIndex: int) -> QVector3D:
    """
    Calls Qt's 'QVector3D
    QQuick3DParticleModelBlendParticle::particleEndRotation(int
    particleIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html

    Parameters
    ----------

    particleIndex : int
      Passed on as it is.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DParticleModelBlendParticle::particleEndRotation(int
    #      particleIndex) const
    address = self.uglySide.call(
        'ritual_ZNK34QQuick3DParticleModelBlendParticle19particleEndRotatio'
        'nEi',
        particleIndex,
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_triangleParticleData.SET
  def _setM_triangleParticleData(
      self,
      value: QList[TriangleParticleData],
  ) -> None:
    """
    Writes Qt's data member
    'QVector<QQuick3DParticleModelBlendParticle::TriangleParticleData>
    QQuick3DParticleModelBlendParticle::m_triangleParticleData'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DParticleModelBlendParticle.TriangleParticleData](value)
    if not isinstance(value, QList[QQuick3DParticleModelBlendParticle.TriangleParticleData]):
      raise TypeException(
          'm_triangleParticleData', value, QList[QQuick3DParticleModelBlendParticle.TriangleParticleData])
    #  writes the data member QVector<TriangleParticleData>
    #      QQuick3DParticleModelBlendParticle::m_triangleParticleData
    self.uglySide.call(
        'ritual_set_34QQuick3DParticleModelBlendParticle22m_triangleParticl'
        'eData',
        self._valueOf(value),
    )

  @m_centerData.SET
  def _setM_centerData(self, value: QList[QVector3D]) -> None:
    """
    Writes Qt's data member 'QVector<QVector3D>
    QQuick3DParticleModelBlendParticle::m_centerData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if isinstance(value, (list, tuple)):
      value = QList[QVector3D](value)
    if not isinstance(value, QList[QVector3D]):
      raise TypeException('m_centerData', value, QList[QVector3D])
    #  writes the data member QVector<QVector3D>
    #      QQuick3DParticleModelBlendParticle::m_centerData
    self.uglySide.call(
        'ritual_set_34QQuick3DParticleModelBlendParticle12m_centerData',
        self._valueOf(value),
    )

  @m_randomParticles.SET
  def _setM_randomParticles(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QVector<int>
    QQuick3DParticleModelBlendParticle::m_randomParticles'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('m_randomParticles', value, QList[int])
    #  writes the data member QVector<int>
    #      QQuick3DParticleModelBlendParticle::m_randomParticles
    self.uglySide.call(
        'ritual_set_34QQuick3DParticleModelBlendParticle17m_randomParticles',
        self._valueOf(value),
    )

  @n_noPerEmitterData.SET
  def _setN_noPerEmitterData(self, value: PerEmitterData) -> None:
    """
    Writes Qt's data member
    'QQuick3DParticleModelBlendParticle::PerEmitterData
    QQuick3DParticleModelBlendParticle::n_noPerEmitterData'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DParticleModelBlendParticle.PerEmitterData):
      raise TypeException(
          'n_noPerEmitterData', value, QQuick3DParticleModelBlendParticle.PerEmitterData)
    #  writes the data member PerEmitterData
    #      QQuick3DParticleModelBlendParticle::n_noPerEmitterData
    self.uglySide.call(
        'ritual_set_34QQuick3DParticleModelBlendParticle18n_noPerEmitterDat'
        'a',
        self._valueOf(value),
    )

  @m_nextEmitterIndex.SET
  def _setM_nextEmitterIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuick3DParticleModelBlendParticle::m_nextEmitterIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_nextEmitterIndex', value, int)
    #  writes the data member int
    #      QQuick3DParticleModelBlendParticle::m_nextEmitterIndex
    self.uglySide.call(
        'ritual_set_34QQuick3DParticleModelBlendParticle18m_nextEmitterInde'
        'x',
        value,
    )

  @m_delegate.SET
  def _setM_delegate(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent *
    QQuick3DParticleModelBlendParticle::m_delegate'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlComponent
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException('m_delegate', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent *
    #      QQuick3DParticleModelBlendParticle::m_delegate
    self.uglySide.call(
        'ritual_set_34QQuick3DParticleModelBlendParticle10m_delegate',
        self._addressOf(value),
    )

  @m_model.SET
  def _setM_model(self, value: QQuick3DModel) -> None:
    """
    Writes Qt's data member 'QQuick3DModel *
    QQuick3DParticleModelBlendParticle::m_model'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DModel
    if not isinstance(value, (QQuick3DModel, NoneType)):
      raise TypeException('m_model', value, QQuick3DModel, NoneType)
    #  writes the data member QQuick3DModel *
    #      QQuick3DParticleModelBlendParticle::m_model
    self.uglySide.call(
        'ritual_set_34QQuick3DParticleModelBlendParticle7m_model',
        self._addressOf(value),
    )

  @m_modelGeometry.SET
  def _setM_modelGeometry(self, value: QQuick3DGeometry) -> None:
    """
    Writes Qt's data member 'QQuick3DGeometry *
    QQuick3DParticleModelBlendParticle::m_modelGeometry'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DGeometry
    if not isinstance(value, (QQuick3DGeometry, NoneType)):
      raise TypeException(
          'm_modelGeometry', value, QQuick3DGeometry, NoneType)
    #  writes the data member QQuick3DGeometry *
    #      QQuick3DParticleModelBlendParticle::m_modelGeometry
    self.uglySide.call(
        'ritual_set_34QQuick3DParticleModelBlendParticle15m_modelGeometry',
        self._addressOf(value),
    )

  @m_endNode.SET
  def _setM_endNode(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode *
    QQuick3DParticleModelBlendParticle::m_endNode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DNode
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException('m_endNode', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode *
    #      QQuick3DParticleModelBlendParticle::m_endNode
    self.uglySide.call(
        'ritual_set_34QQuick3DParticleModelBlendParticle9m_endNode',
        self._addressOf(value),
    )

  @m_endNodePosition.SET
  def _setM_endNodePosition(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuick3DParticleModelBlendParticle::m_endNodePosition'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_endNodePosition', value, QVector3D)
    #  writes the data member QVector3D
    #      QQuick3DParticleModelBlendParticle::m_endNodePosition
    self.uglySide.call(
        'ritual_set_34QQuick3DParticleModelBlendParticle17m_endNodePosition',
        self._valueOf(value),
    )

  @m_endNodeRotation.SET
  def _setM_endNodeRotation(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuick3DParticleModelBlendParticle::m_endNodeRotation'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_endNodeRotation', value, QVector3D)
    #  writes the data member QVector3D
    #      QQuick3DParticleModelBlendParticle::m_endNodeRotation
    self.uglySide.call(
        'ritual_set_34QQuick3DParticleModelBlendParticle17m_endNodeRotation',
        self._valueOf(value),
    )

  @m_endNodeScale.SET
  def _setM_endNodeScale(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuick3DParticleModelBlendParticle::m_endNodeScale'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_endNodeScale', value, QVector3D)
    #  writes the data member QVector3D
    #      QQuick3DParticleModelBlendParticle::m_endNodeScale
    self.uglySide.call(
        'ritual_set_34QQuick3DParticleModelBlendParticle14m_endNodeScale',
        self._valueOf(value),
    )

  @m_endRotationMatrix.SET
  def _setM_endRotationMatrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4
    QQuick3DParticleModelBlendParticle::m_endRotationMatrix'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_endRotationMatrix', value, QMatrix4x4)
    #  writes the data member QMatrix4x4
    #      QQuick3DParticleModelBlendParticle::m_endRotationMatrix
    self.uglySide.call(
        'ritual_set_34QQuick3DParticleModelBlendParticle19m_endRotationMatr'
        'ix',
        self._valueOf(value),
    )

  @m_particleCount.SET
  def _setM_particleCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuick3DParticleModelBlendParticle::m_particleCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_particleCount', value, int)
    #  writes the data member int
    #      QQuick3DParticleModelBlendParticle::m_particleCount
    self.uglySide.call(
        'ritual_set_34QQuick3DParticleModelBlendParticle15m_particleCount',
        value,
    )

  @m_modelBlendMode.SET
  def _setM_modelBlendMode(self, value: ModelBlendMode) -> None:
    """
    Writes Qt's data member
    'QQuick3DParticleModelBlendParticle::ModelBlendMode
    QQuick3DParticleModelBlendParticle::m_modelBlendMode'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DParticleModelBlendParticle.ModelBlendMode):
      raise TypeException(
          'm_modelBlendMode', value, QQuick3DParticleModelBlendParticle.ModelBlendMode)
    #  writes the data member ModelBlendMode
    #      QQuick3DParticleModelBlendParticle::m_modelBlendMode
    self.uglySide.call(
        'ritual_set_34QQuick3DParticleModelBlendParticle16m_modelBlendMode',
        value.value,
    )

  @m_endTime.SET
  def _setM_endTime(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuick3DParticleModelBlendParticle::m_endTime'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_endTime', value, int)
    #  writes the data member int
    #      QQuick3DParticleModelBlendParticle::m_endTime
    self.uglySide.call(
        'ritual_set_34QQuick3DParticleModelBlendParticle9m_endTime', value,
    )

  @m_dataChanged.SET
  def _setM_dataChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DParticleModelBlendParticle::m_dataChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dataChanged', value, bool)
    #  writes the data member bool
    #      QQuick3DParticleModelBlendParticle::m_dataChanged
    self.uglySide.call(
        'ritual_set_34QQuick3DParticleModelBlendParticle13m_dataChanged',
        value,
    )

  @m_emitMode.SET
  def _setM_emitMode(self, value: ModelBlendEmitMode) -> None:
    """
    Writes Qt's data member
    'QQuick3DParticleModelBlendParticle::ModelBlendEmitMode
    QQuick3DParticleModelBlendParticle::m_emitMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DParticleModelBlendParticle.ModelBlendEmitMode):
      raise TypeException(
          'm_emitMode', value, QQuick3DParticleModelBlendParticle.ModelBlendEmitMode)
    #  writes the data member ModelBlendEmitMode
    #      QQuick3DParticleModelBlendParticle::m_emitMode
    self.uglySide.call(
        'ritual_set_34QQuick3DParticleModelBlendParticle10m_emitMode',
        value.value,
    )

  @m_activationNode.SET
  def _setM_activationNode(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode *
    QQuick3DParticleModelBlendParticle::m_activationNode'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DNode
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException('m_activationNode', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode *
    #      QQuick3DParticleModelBlendParticle::m_activationNode
    self.uglySide.call(
        'ritual_set_34QQuick3DParticleModelBlendParticle16m_activationNode',
        self._addressOf(value),
    )

  @m_maxTriangleRadius.SET
  def _setM_maxTriangleRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QQuick3DParticleModelBlendParticle::m_maxTriangleRadius'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxTriangleRadius', value, int, float)
    #  writes the data member float
    #      QQuick3DParticleModelBlendParticle::m_maxTriangleRadius
    self.uglySide.call(
        'ritual_set_34QQuick3DParticleModelBlendParticle19m_maxTriangleRadi'
        'us',
        value,
    )

  @overload(QQmlComponent)
  @overload(NoneType)
  def setDelegate(self, setDelegate: Optional[QQmlComponent]) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleModelBlendParticle::setDelegate(QQmlComponent
    *setDelegate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html

    Parameters
    ----------

    setDelegate : Optional[QQmlComponent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleModelBlendParticle::setDelegate(QQmlComponent
    #      *setDelegate)
    self.uglySide.call(
        'ritual_ZN34QQuick3DParticleModelBlendParticle11setDelegateEP13QQml'
        'Component',
        self._addressOf(setDelegate),
    )

  @overload(QQuick3DNode)
  @overload(NoneType)
  def setEndNode(self, endNode: Optional[QQuick3DNode]) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleModelBlendParticle::setEndNode(QQuick3DNode *endNode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html#setEndNode

    Parameters
    ----------

    endNode : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleModelBlendParticle::setEndNode(QQuick3DNode
    #      *endNode)
    self.uglySide.call(
        'ritual_ZN34QQuick3DParticleModelBlendParticle10setEndNodeEP12QQuic'
        'k3DNode',
        self._addressOf(endNode),
    )

  @overload(int)
  def setEndTime(self, endTime: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleModelBlendParticle::setEndTime(int
    endTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html#setEndTime

    Parameters
    ----------

    endTime : int
      Passed on as it is.
    """
    #  void QQuick3DParticleModelBlendParticle::setEndTime(int endTime)
    self.uglySide.call(
        'ritual_ZN34QQuick3DParticleModelBlendParticle10setEndTimeEi',
        endTime,
    )

  @overload(ModelBlendMode)
  def setModelBlendMode(self, mode: ModelBlendMode) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleModelBlendParticle::setModelBlendMode(ModelBlendMode
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html

    Parameters
    ----------

    mode : ModelBlendMode
      Passed on as its number.
    """
    #  void QQuick3DParticleModelBlendParticle::setModelBlendMode(
    #      ModelBlendMode mode)
    self.uglySide.call(
        'ritual_ZN34QQuick3DParticleModelBlendParticle17setModelBlendModeEN'
        'S_14ModelBlendModeE',
        mode.value,
    )

  @overload(QQuick3DNode)
  @overload(NoneType)
  def setActivationNode(
      self,
      activationNode: Optional[QQuick3DNode],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleModelBlendParticle::setActivationNode(QQuick3DNode
    *activationNode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html

    Parameters
    ----------

    activationNode : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      QQuick3DParticleModelBlendParticle::setActivationNode(QQuick3DNode
    #      *activationNode)
    self.uglySide.call(
        'ritual_ZN34QQuick3DParticleModelBlendParticle17setActivationNodeEP'
        '12QQuick3DNode',
        self._addressOf(activationNode),
    )

  @overload(ModelBlendEmitMode)
  def setEmitMode(self, emitMode: ModelBlendEmitMode) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleModelBlendParticle::setEmitMode(ModelBlendEmitMode
    emitMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html

    Parameters
    ----------

    emitMode : ModelBlendEmitMode
      Passed on as its number.
    """
    #  void
    #      QQuick3DParticleModelBlendParticle::setEmitMode(ModelBlendEmitMode
    #      emitMode)
    self.uglySide.call(
        'ritual_ZN34QQuick3DParticleModelBlendParticle11setEmitModeENS_18Mo'
        'delBlendEmitModeE',
        emitMode.value,
    )

  @overload(int, QVector3D, QVector3D, QVector4D, float, float)
  def setParticleData(
      self,
      particleIndex: int,
      position: QVector3D,
      rotation: QVector3D,
      color: QVector4D,
      size: float,
      age: float,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleModelBlendParticle::setParticleData(int
    particleIndex, const QVector3D &position, const QVector3D &rotation,
    const QVector4D &color, float size, float age)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html

    Parameters
    ----------

    particleIndex : int
      Passed on as it is.

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    rotation : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    color : QVector4D
      Passed on as a value: Qt reads the C++ QVector4D, which stays Python's
      own.

    size : float
      Passed on as it is.

    age : float
      Passed on as it is.
    """
    #  void QQuick3DParticleModelBlendParticle::setParticleData(int
    #      particleIndex, const QVector3D &position, const QVector3D
    #      &rotation, const QVector4D &color, float size, float age)
    self.uglySide.call(
        'ritual_ZN34QQuick3DParticleModelBlendParticle15setParticleDataEiRK'
        '9QVector3DS2_RK9QVector4Dff',
        particleIndex, self._valueOf(position), self._valueOf(rotation),
        self._valueOf(color), size, age,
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
    'QQuick3DParticleModelBlendParticle::QQuick3DParticleModelBlendParticle(
    QQuick3DNode *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html

    Parameters
    ----------

    parent : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DParticleModelBlendParticle::
    #      QQuick3DParticleModelBlendParticle(QQuick3DNode *parent)
    self._noteCreation(
        QQuick3DParticleModelBlendParticle, lambda: Rituals.callFrom(
            'QtQuick3DParticles',
            'ritual_ZN34QQuick3DParticleModelBlendParticleC1EP12QQuick3DNod'
            'e',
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

  def delegateChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleModelBlendParticle::delegateChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html
    """
    #  void QQuick3DParticleModelBlendParticle::delegateChanged()
    self.uglySide.call(
        'ritual_ZN34QQuick3DParticleModelBlendParticle15delegateChangedEv',
    )

  def blendFactorChanged(self) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleModelBlendParticle::blendFactorChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html
    """
    #  void QQuick3DParticleModelBlendParticle::blendFactorChanged()
    self.uglySide.call(
        'ritual_ZN34QQuick3DParticleModelBlendParticle18blendFactorChangedE'
        'v',
    )

  def endNodeChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleModelBlendParticle::endNodeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html
    """
    #  void QQuick3DParticleModelBlendParticle::endNodeChanged()
    self.uglySide.call(
        'ritual_ZN34QQuick3DParticleModelBlendParticle14endNodeChangedEv',
    )

  def modelBlendModeChanged(self) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleModelBlendParticle::modelBlendModeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html
    """
    #  void QQuick3DParticleModelBlendParticle::modelBlendModeChanged()
    self.uglySide.call(
        'ritual_ZN34QQuick3DParticleModelBlendParticle21modelBlendModeChang'
        'edEv',
    )

  def endTimeChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleModelBlendParticle::endTimeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html
    """
    #  void QQuick3DParticleModelBlendParticle::endTimeChanged()
    self.uglySide.call(
        'ritual_ZN34QQuick3DParticleModelBlendParticle14endTimeChangedEv',
    )

  def activationNodeChanged(self) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleModelBlendParticle::activationNodeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html
    """
    #  void QQuick3DParticleModelBlendParticle::activationNodeChanged()
    self.uglySide.call(
        'ritual_ZN34QQuick3DParticleModelBlendParticle21activationNodeChang'
        'edEv',
    )

  def emitModeChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleModelBlendParticle::emitModeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html
    """
    #  void QQuick3DParticleModelBlendParticle::emitModeChanged()
    self.uglySide.call(
        'ritual_ZN34QQuick3DParticleModelBlendParticle15emitModeChangedEv',
    )

  @overload(QQuick3DObject.ItemChange, QQuick3DObject.ItemChangeData)
  def itemChange(
      self,
      change: QQuick3DObject.ItemChange,
      value: QQuick3DObject.ItemChangeData,
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleModelBlendParticle::itemChange(ItemChange a0, const
    ItemChangeData &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html#itemChange

    Parameters
    ----------

    change : QQuick3DObject.ItemChange
      Passed on as its number.

    value : QQuick3DObject.ItemChangeData
      Passed on as a value: Qt reads the C++ QQuick3DObject::ItemChangeData,
      which stays Python's own.
    """
    #  void QQuick3DParticleModelBlendParticle::itemChange(ItemChange a0,
    #      const ItemChangeData &a1)
    ritual = (
        'ritual_ZN34QQuick3DParticleModelBlendParticle10itemChangeEN14QQuic'
        'k3DObject10ItemChangeERKNS0_14ItemChangeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN34QQuick3DParticleModelBlendParticle10itemChangeEN1'
          '4QQuick3DObject10ItemChangeERKNS0_14ItemChangeDataE')
    self.uglySide.call(ritual, change.value, self._valueOf(value))

  def reset(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleModelBlendParticle::reset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html#reset
    """
    #  void QQuick3DParticleModelBlendParticle::reset()
    ritual = 'ritual_ZN34QQuick3DParticleModelBlendParticle5resetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN34QQuick3DParticleModelBlendParticle5resetEv'
    self.uglySide.call(ritual)

  @overload(int)
  def doSetMaxAmount(self, amount: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleModelBlendParticle::doSetMaxAmount(int
    amount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html

    Parameters
    ----------

    amount : int
      Passed on as it is.
    """
    #  void QQuick3DParticleModelBlendParticle::doSetMaxAmount(int amount)
    ritual = (
        'ritual_ZN34QQuick3DParticleModelBlendParticle14doSetMaxAmountEi')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN34QQuick3DParticleModelBlendParticle14doSetMaxAmoun'
          'tEi')
    self.uglySide.call(ritual, amount)

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleModelBlendParticle::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html
    """
    #  void QQuick3DParticleModelBlendParticle::componentComplete()
    ritual = (
        'ritual_ZN34QQuick3DParticleModelBlendParticle17componentCompleteEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN34QQuick3DParticleModelBlendParticle17componentComp'
          'leteEv')
    self.uglySide.call(ritual)

  @overload(QQuick3DParticleEmitter)
  @overload(NoneType)
  def nextCurrentIndex(
      self,
      emitter: Optional[QQuick3DParticleEmitter],
  ) -> int:
    """
    Calls Qt's 'int
    QQuick3DParticleModelBlendParticle::nextCurrentIndex(const
    QQuick3DParticleEmitter *emitter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html

    Parameters
    ----------

    emitter : Optional[QQuick3DParticleEmitter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QQuick3DParticleModelBlendParticle::nextCurrentIndex(const
    #      QQuick3DParticleEmitter *emitter)
    ritual = (
        'ritual_ZN34QQuick3DParticleModelBlendParticle16nextCurrentIndexEPK'
        '23QQuick3DParticleEmitter')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN34QQuick3DParticleModelBlendParticle16nextCurrentIn'
          'dexEPK23QQuick3DParticleEmitter')
    return self.uglySide.call(ritual, self._addressOf(emitter))

  @overload(int)
  def randomIndex(self, particleIndex: int) -> int:
    """
    Calls Qt's 'int QQuick3DParticleModelBlendParticle::randomIndex(int
    particleIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html

    Parameters
    ----------

    particleIndex : int
      Passed on as it is.
    """
    #  int QQuick3DParticleModelBlendParticle::randomIndex(int particleIndex)
    return self.uglySide.call(
        'ritual_ZN34QQuick3DParticleModelBlendParticle11randomIndexEi',
        particleIndex,
    )

  def commitParticles(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleModelBlendParticle::commitParticles()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html
    """
    #  void QQuick3DParticleModelBlendParticle::commitParticles()
    self.uglySide.call(
        'ritual_ZN34QQuick3DParticleModelBlendParticle15commitParticlesEv',
    )

  @overload(QSSGRenderGraphObject)
  @overload(NoneType)
  def updateSpatialNode(
      self,
      node: Optional[QSSGRenderGraphObject],
  ) -> Optional[QSSGRenderGraphObject]:
    """
    Calls Qt's 'QSSGRenderGraphObject
    *QQuick3DParticleModelBlendParticle::updateSpatialNode(
    QSSGRenderGraphObject *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html

    Parameters
    ----------

    node : Optional[QSSGRenderGraphObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSSGRenderGraphObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderGraphObject
    #      *QQuick3DParticleModelBlendParticle::updateSpatialNode(
    #      QSSGRenderGraphObject *node)
    ritual = (
        'ritual_ZN34QQuick3DParticleModelBlendParticle17updateSpatialNodeEP'
        '21QSSGRenderGraphObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN34QQuick3DParticleModelBlendParticle17updateSpatial'
          'NodeEP21QSSGRenderGraphObject')
    address = self.uglySide.call(ritual, self._addressOf(node))
    from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
    return QSSGRenderGraphObject._cuteAt(address)

  @overload(QSSGParticleBuffer, QMatrix4x4)
  @overload(NoneType, QMatrix4x4)
  def updateParticleBuffer(
      self,
      buffer: Optional[QSSGParticleBuffer],
      sceneTransform: QMatrix4x4,
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleModelBlendParticle::updateParticleBuffer(
    QSSGParticleBuffer *buffer, const QMatrix4x4 &sceneTransform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html

    Parameters
    ----------

    buffer : Optional[QSSGParticleBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    sceneTransform : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  void QQuick3DParticleModelBlendParticle::updateParticleBuffer(
    #      QSSGParticleBuffer *buffer, const QMatrix4x4 &sceneTransform)
    self.uglySide.call(
        'ritual_ZN34QQuick3DParticleModelBlendParticle20updateParticleBuffe'
        'rEP18QSSGParticleBufferRK10QMatrix4x4',
        self._addressOf(buffer), self._valueOf(sceneTransform),
    )

  def regenerate(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleModelBlendParticle::regenerate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html#regenerate
    """
    #  void QQuick3DParticleModelBlendParticle::regenerate()
    self.uglySide.call(
        'ritual_ZN34QQuick3DParticleModelBlendParticle10regenerateEv',
    )

  def updateParticles(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleModelBlendParticle::updateParticles()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html
    """
    #  void QQuick3DParticleModelBlendParticle::updateParticles()
    self.uglySide.call(
        'ritual_ZN34QQuick3DParticleModelBlendParticle15updateParticlesEv',
    )

  def handleEndNodeChanged(self) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleModelBlendParticle::handleEndNodeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html
    """
    #  void QQuick3DParticleModelBlendParticle::handleEndNodeChanged()
    self.uglySide.call(
        'ritual_ZN34QQuick3DParticleModelBlendParticle20handleEndNodeChange'
        'dEv',
    )

  @overload(int)
  def perEmitterData(self, emitterIndex: int) -> Optional[PerEmitterData]:
    """
    Calls Qt's 'PerEmitterData
    &QQuick3DParticleModelBlendParticle::perEmitterData(int emitterIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlemodelblendparticle.html

    Parameters
    ----------

    emitterIndex : int
      Passed on as it is.

    Returns
    -------

    Optional[PerEmitterData]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  PerEmitterData &QQuick3DParticleModelBlendParticle::perEmitterData(int
    #      emitterIndex)
    address = self.uglySide.call(
        'ritual_ZN34QQuick3DParticleModelBlendParticle14perEmitterDataEi',
        emitterIndex,
    )
    return QQuick3DParticleModelBlendParticle.PerEmitterData._cuteAt(address)
