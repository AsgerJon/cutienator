"""
QQuick3DParticleSpriteParticle binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticlespriteparticle_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DParticleSpriteParticle to be private: it declares the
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
from ..QtCore import QList, QObject
from ..QtQuick3DRuntimeRender import QSSGRenderParticles
from ..QtQuick3D import QQuick3DNode, QQuick3DObject
from . import QQuick3DParticle

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QVector3D, QVector4D
  from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
  from ..QtQuick3D import QQuick3DAbstractLight, QQuick3DSceneManager
  from ..QtQuick3D import QQuick3DTexture
  from . import QQuick3DParticleEmitter, QQuick3DParticleSpriteSequence
  from . import QQuick3DParticleSystem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DAbstractLight = WAIT['QQuick3DAbstractLight']
  QQuick3DParticleEmitter = WAIT['QQuick3DParticleEmitter']
  QQuick3DParticleSpriteSequence = WAIT['QQuick3DParticleSpriteSequence']
  QQuick3DParticleSystem = WAIT['QQuick3DParticleSystem']
  QQuick3DSceneManager = WAIT['QQuick3DSceneManager']
  QQuick3DTexture = WAIT['QQuick3DTexture']
  QSSGRenderGraphObject = WAIT['QSSGRenderGraphObject']
  QVector3D = WAIT['QVector3D']
  QVector4D = WAIT['QVector4D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DParticleSpriteParticle(QQuick3DParticle):
  """
  The cute side of Qt's QQuick3DParticleSpriteParticle: a plain Python object
  standing in front of one C++ QQuick3DParticleSpriteParticle.

  It is built on the cute 'QQuick3DParticle', as Qt's
  QQuick3DParticleSpriteParticle is built on Qt's QQuick3DParticle, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DParticleSpriteParticle that has a ritual and
  that Python can call so far, 56 names in all: 'metaObject', 'tr',
  'blendMode', 'sprite', 'spriteSequence', 'billboard', 'particleScale',
  'colorTable', 'offsetX', 'offsetY', 'castsReflections', 'setBlendMode',
  'setSprite', 'setSpriteSequence', 'setBillboard', 'setParticleScale',
  'setColorTable', 'setOffsetX', 'setOffsetY', 'setCastsReflections',
  'blendModeChanged', 'spriteChanged', 'spriteSequenceChanged',
  'billboardChanged', 'particleScaleChanged', 'colorTableChanged',
  'lightsChanged', 'offsetXChanged', 'offsetYChanged',
  'castsReflectionsChanged', 'itemChange', 'reset', 'componentComplete',
  'nextCurrentIndex', 'setParticleData', 'resetParticleData',
  'commitParticles', 'setDepthBias', 'onLightDestroyed', 'perEmitterData',
  'updateParticleNode', 'handleMaxAmountChanged', 'handleSystemChanged',
  'updateNodes', 'deleteNodes', 'markNodesDirty', 'updateNodeLayers',
  'mapFeatureLevel', 'updateParticleBuffer', 'updateAnimatedParticleBuffer',
  'updateSceneManager', 'updateFeatureLevel', 'qmlAppendLight', 'qmlLightAt',
  'qmlLightsCount', 'qmlClearLights'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QQuick3DParticleSpriteParticle
  that Python can read are attributes, 13 in all: 'm_spriteParticleData',
  'm_nextEmitterIndex', 'm_featureLevel', 'n_noPerEmitterData',
  'm_blendMode', 'm_sprite', 'm_colorTable', 'm_particleScale',
  'm_billboard', 'm_useAnimatedParticle', 'm_lights', 'm_offset',
  'm_castsReflections'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DParticleSpriteParticle::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QQuick3DParticleSpriteParticle::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DParticleSpriteParticle::~QQuick3DParticleSpriteParticle()':
    the destructor: Python never removes a C++
    QQuick3DParticleSpriteParticle.
  - Qt's 'QQmlListProperty<QQuick3DAbstractLight>
    QQuick3DParticleSpriteParticle::lights()': gives a type Python has no way
    to take yet.

  What has no ritual
  ------------------

  2 of the 64 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DParticleSpriteParticle is created at the first use, not
    by 'QQuick3DParticleSpriteParticle(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DParticleSpriteParticle.
  - Qt tells when it has removed the C++ QQuick3DParticleSpriteParticle.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuick3DParticleSpriteParticle that has no cute
    function yet, 'lights', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuick3DParticleSpriteParticle, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class BlendMode(CuteNum):
    """
    The enum 'QQuick3DParticleSpriteParticle::BlendMode' of Qt, with the 3
    names Qt gives in it.
    """

    SourceOver = Kee[int](0)
    Screen = Kee[int](1)
    Multiply = Kee[int](2)

  class FeatureLevel(CuteNum):
    """
    The enum 'QQuick3DParticleSpriteParticle::FeatureLevel' of Qt, with the 6
    names Qt gives in it.
    """

    Simple = Kee[int](0)
    Mapped = Kee[int](1)
    Animated = Kee[int](2)
    SimpleVLight = Kee[int](3)
    MappedVLight = Kee[int](4)
    AnimatedVLight = Kee[int](5)

  #  The classes Qt writes inside QQuick3DParticleSpriteParticle, each a
  #  class in here as in C++.

  class ParticleUpdateNode(QQuick3DNode):
    """
    The cute side of Qt's QQuick3DParticleSpriteParticle::ParticleUpdateNode:
    a plain Python object standing in front of one C++
    QQuick3DParticleSpriteParticle::ParticleUpdateNode.

    It is built on the cute 'QQuick3DNode', as Qt's
    QQuick3DParticleSpriteParticle::ParticleUpdateNode is built on Qt's
    QQuick3DNode, and has everything that class has.

    What exists
    -----------

    Every function of Qt's QQuick3DParticleSpriteParticle::ParticleUpdateNode
    that has a ritual and that Python can call so far, 1 name in all:
    'updateSpatialNode'. It can be made from Python, in 1 way; see
    '__init__'. The data members of Qt's
    QQuick3DParticleSpriteParticle::ParticleUpdateNode that Python can read
    are attributes, 2 in all: 'm_particle', 'm_nodeDirty'; see the section
    'NAMESPACE'.

    What to expect
    --------------

    - The C++ QQuick3DParticleSpriteParticle::ParticleUpdateNode is created
      at the first use, not by
      'QQuick3DParticleSpriteParticle::ParticleUpdateNode(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++
      QQuick3DParticleSpriteParticle::ParticleUpdateNode.
    - Qt tells when it has removed the C++
      QQuick3DParticleSpriteParticle::ParticleUpdateNode. Every call on the
      cute object, and every use of it as an argument, then raises
      'RuntimeError', and nothing reaches C++.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QSSGRenderGraphObject = WAIT['QSSGRenderGraphObject']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DParticleSpriteParticle::ParticleUpdateNode'

    #  What C++ makes a QQuick3DParticleSpriteParticle::ParticleUpdateNode
    #  of, unasked, where a
    #  QQuick3DParticleSpriteParticle::ParticleUpdateNode is taken: the one
    #  argument of each constructor Qt does not declare 'explicit'. A call
    #  given one of these where a
    #  QQuick3DParticleSpriteParticle::ParticleUpdateNode is taken makes one
    #  of it; see 'CuteSpace'.
    __implicit_from__ = ('QQuick3DNode',)

    #  A C++ QQuick3DParticleSpriteParticle::ParticleUpdateNode Python makes
    #  is of a Cute++ class, in which Python can take functions over. This
    #  ritual hands one over; see 'CuteMixin._takeOver'.
    __take_ritual__ = 'ritual_take_QQuick3DParticleSpriteParticle_ParticleUpdateNode'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QQuick3DParticleSpriteParticle::ParticleUpdateNode, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    m_particle = Field()
    m_nodeDirty = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_particle.GET
    def _getM_particle(self) -> Optional[QQuick3DParticleSpriteParticle]:
      """
      Reads Qt's data member 'QQuick3DParticleSpriteParticle *
      QQuick3DParticleSpriteParticle::ParticleUpdateNode::m_particle'.
      """
      #  reads the data member QQuick3DParticleSpriteParticle *
      #      QQuick3DParticleSpriteParticle::ParticleUpdateNode::m_particle
      address = self.uglySide.call(
          'ritual_get_30QQuick3DParticleSpriteParticle18ParticleUpdateNode1'
          '0m_particle',
      )
      return QQuick3DParticleSpriteParticle._cuteAt(address)

    @m_nodeDirty.GET
    def _getM_nodeDirty(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuick3DParticleSpriteParticle::ParticleUpdateNode::m_nodeDirty'.
      """
      #  reads the data member bool
      #      QQuick3DParticleSpriteParticle::ParticleUpdateNode::m_nodeDirty
      return self.uglySide.call(
          'ritual_get_30QQuick3DParticleSpriteParticle18ParticleUpdateNode1'
          '1m_nodeDirty',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_particle.SET
    def _setM_particle(self, value: QQuick3DParticleSpriteParticle) -> None:
      """
      Writes Qt's data member 'QQuick3DParticleSpriteParticle *
      QQuick3DParticleSpriteParticle::ParticleUpdateNode::m_particle'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QQuick3DParticleSpriteParticle, NoneType)):
        raise TypeException(
            'm_particle', value, QQuick3DParticleSpriteParticle, NoneType)
      #  writes the data member QQuick3DParticleSpriteParticle *
      #      QQuick3DParticleSpriteParticle::ParticleUpdateNode::m_particle
      self.uglySide.call(
          'ritual_set_30QQuick3DParticleSpriteParticle18ParticleUpdateNode1'
          '0m_particle',
          self._addressOf(value),
      )

    @m_nodeDirty.SET
    def _setM_nodeDirty(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuick3DParticleSpriteParticle::ParticleUpdateNode::m_nodeDirty'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('m_nodeDirty', value, bool)
      #  writes the data member bool
      #      QQuick3DParticleSpriteParticle::ParticleUpdateNode::m_nodeDirty
      self.uglySide.call(
          'ritual_set_30QQuick3DParticleSpriteParticle18ParticleUpdateNode1'
          '1m_nodeDirty',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    @overload(QQuick3DNode)
    @overload(NoneType)
    def __init__(self, parent: Optional[QQuick3DNode] = None) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DParticleSpriteParticle::ParticleUpdateNode::
      ParticleUpdateNode(QQuick3DNode *parent)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticlespriteparticle-particleupdatenode.html

      Parameters
      ----------

      parent : Optional[QQuick3DNode]
        Passed on as the address of its C++ object. None is passed on as no
        object. May be left out, as in Qt: it is then None.
      """
      #  QQuick3DParticleSpriteParticle::ParticleUpdateNode::
      #      ParticleUpdateNode(QQuick3DNode *parent)
      self._noteCreation(
          QQuick3DParticleSpriteParticle.ParticleUpdateNode,
          lambda: Rituals.callFrom(
              'QtQuick3DParticles',
              'ritual_ZN30QQuick3DParticleSpriteParticle18ParticleUpdateNod'
              'eC1EP12QQuick3DNode',
              self._addressOf(parent),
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

    @overload(QSSGRenderGraphObject)
    @overload(NoneType)
    def updateSpatialNode(
        self,
        node: Optional[QSSGRenderGraphObject],
    ) -> Optional[QSSGRenderGraphObject]:
      """
      Calls Qt's 'QSSGRenderGraphObject
      *QQuick3DParticleSpriteParticle::ParticleUpdateNode::updateSpatialNode(
      QSSGRenderGraphObject *node)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticlespriteparticle-particleupdatenode.html

      Parameters
      ----------

      node : Optional[QSSGRenderGraphObject]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      Returns
      -------

      Optional[QSSGRenderGraphObject]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  QSSGRenderGraphObject
      #      *QQuick3DParticleSpriteParticle::ParticleUpdateNode::
      #      updateSpatialNode(QSSGRenderGraphObject *node)
      ritual = (
          'ritual_ZN30QQuick3DParticleSpriteParticle18ParticleUpdateNode17u'
          'pdateSpatialNodeEP21QSSGRenderGraphObject')
      if self.uglySide.isOurs():
        ritual = (
            'ritual_own_ZN30QQuick3DParticleSpriteParticle18ParticleUpdateN'
            'ode17updateSpatialNodeEP21QSSGRenderGraphObject')
      address = self.uglySide.call(ritual, self._addressOf(node))
      from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
      return QSSGRenderGraphObject._cuteAt(address)

  class PerEmitterData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DParticleSpriteParticle::PerEmitterData: a
    plain Python object standing in front of one C++
    QQuick3DParticleSpriteParticle::PerEmitterData.

    C++ hands a QQuick3DParticleSpriteParticle::PerEmitterData around as a
    copy, so every C++ QQuick3DParticleSpriteParticle::PerEmitterData behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuick3DParticleSpriteParticle::PerEmitterData yet.
    It can be made from Python, in 2 ways; see '__init__'. The data members
    of Qt's QQuick3DParticleSpriteParticle::PerEmitterData that Python can
    read are attributes, 3 in all: 'particleCount', 'emitterIndex',
    'emitter'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QQuick3DParticleSpriteParticle::PerEmitterData::~PerEmitterData()':
      the destructor: Python removes its C++
      QQuick3DParticleSpriteParticle::PerEmitterData by it, and has no other
      use for it.
    - Qt's 'reads the data member ParticleUpdateNode *
      QQuick3DParticleSpriteParticle::PerEmitterData::particleUpdateNode':
      gives 'QQuick3DParticleSpriteParticle::ParticleUpdateNode', which
      stands beside this class inside 'QQuick3DParticleSpriteParticle' and
      cannot be named from here.

    What to expect
    --------------

    - The C++ QQuick3DParticleSpriteParticle::PerEmitterData is created at
      the first use, not by
      'QQuick3DParticleSpriteParticle::PerEmitterData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DParticleSpriteParticle::PerEmitterData back
      gives a copy the ritual made for Python, in a new cute
      QQuick3DParticleSpriteParticle::PerEmitterData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DParticleSpriteParticle::PerEmitterData'

    #  Qt's '~QQuick3DParticleSpriteParticle::PerEmitterData()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QQuick3DParticleSpriteParticle::PerEmitterData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN30QQuick3DParticleSpriteParticle14PerEmitterDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QQuick3DParticleSpriteParticle::PerEmitterData, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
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
      QQuick3DParticleSpriteParticle::PerEmitterData::particleCount'.
      """
      #  reads the data member int
      #      QQuick3DParticleSpriteParticle::PerEmitterData::particleCount
      return self.uglySide.call(
          'ritual_get_30QQuick3DParticleSpriteParticle14PerEmitterData13par'
          'ticleCount',
      )

    @emitterIndex.GET
    def _getEmitterIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QQuick3DParticleSpriteParticle::PerEmitterData::emitterIndex'.
      """
      #  reads the data member int
      #      QQuick3DParticleSpriteParticle::PerEmitterData::emitterIndex
      return self.uglySide.call(
          'ritual_get_30QQuick3DParticleSpriteParticle14PerEmitterData12emi'
          'tterIndex',
      )

    @emitter.GET
    def _getEmitter(self) -> Optional[QQuick3DParticleEmitter]:
      """
      Reads Qt's data member 'const QQuick3DParticleEmitter *
      QQuick3DParticleSpriteParticle::PerEmitterData::emitter'.
      """
      #  reads the data member const QQuick3DParticleEmitter *
      #      QQuick3DParticleSpriteParticle::PerEmitterData::emitter
      address = self.uglySide.call(
          'ritual_get_30QQuick3DParticleSpriteParticle14PerEmitterData7emit'
          'ter',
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
      QQuick3DParticleSpriteParticle::PerEmitterData::particleCount'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('particleCount', value, int)
      #  writes the data member int
      #      QQuick3DParticleSpriteParticle::PerEmitterData::particleCount
      self.uglySide.call(
          'ritual_set_30QQuick3DParticleSpriteParticle14PerEmitterData13par'
          'ticleCount',
          value,
      )

    @emitterIndex.SET
    def _setEmitterIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuick3DParticleSpriteParticle::PerEmitterData::emitterIndex'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('emitterIndex', value, int)
      #  writes the data member int
      #      QQuick3DParticleSpriteParticle::PerEmitterData::emitterIndex
      self.uglySide.call(
          'ritual_set_30QQuick3DParticleSpriteParticle14PerEmitterData12emi'
          'tterIndex',
          value,
      )

    @emitter.SET
    def _setEmitter(self, value: QQuick3DParticleEmitter) -> None:
      """
      Writes Qt's data member 'const QQuick3DParticleEmitter *
      QQuick3DParticleSpriteParticle::PerEmitterData::emitter'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from . import QQuick3DParticleEmitter
      if not isinstance(value, (QQuick3DParticleEmitter, NoneType)):
        raise TypeException(
            'emitter', value, QQuick3DParticleEmitter, NoneType)
      #  writes the data member const QQuick3DParticleEmitter *
      #      QQuick3DParticleSpriteParticle::PerEmitterData::emitter
      self.uglySide.call(
          'ritual_set_30QQuick3DParticleSpriteParticle14PerEmitterData7emit'
          'ter',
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
      Gives a new QQuick3DParticleSpriteParticle::PerEmitterData made by Qt's
      copy constructor: a C++ QQuick3DParticleSpriteParticle::PerEmitterData
      of its own, which Python owns, holding what this one holds.
      """
      return QQuick3DParticleSpriteParticle.PerEmitterData(self)

    def __deepcopy__(self, memo: dict) -> PerEmitterData:
      """As '__copy__': C++ copies a QQuick3DParticleSpriteParticle::PerEmitterData whole."""
      return QQuick3DParticleSpriteParticle.PerEmitterData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DParticleSpriteParticle::PerEmitterData::PerEmitterData()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticlespriteparticle-peremitterdata.html
      """
      #  QQuick3DParticleSpriteParticle::PerEmitterData::PerEmitterData()
      self._noteCreation(
          QQuick3DParticleSpriteParticle.PerEmitterData,
          lambda: Rituals.callFrom(
              'QtQuick3DParticles',
              'ritual_ZN30QQuick3DParticleSpriteParticle14PerEmitterDataC1E'
              'v',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuick3DParticleSpriteParticle.PerEmitterData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DParticleSpriteParticle::PerEmitterData::PerEmitterData(const
      QQuick3DParticleSpriteParticle::PerEmitterData &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticlespriteparticle-peremitterdata.html

      Parameters
      ----------

      other : QQuick3DParticleSpriteParticle.PerEmitterData
        Passed on as a value: Qt reads the C++
        QQuick3DParticleSpriteParticle::PerEmitterData, which stays Python's
        own.
      """
      #  QQuick3DParticleSpriteParticle::PerEmitterData::PerEmitterData(const
      #      QQuick3DParticleSpriteParticle::PerEmitterData &other)
      self._noteCreation(
          QQuick3DParticleSpriteParticle.PerEmitterData,
          lambda: Rituals.callFrom(
              'QtQuick3DParticles',
              'ritual_ZN30QQuick3DParticleSpriteParticle14PerEmitterDataC1E'
              'RKS0_',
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

  class SpriteParticleData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DParticleSpriteParticle::SpriteParticleData:
    a plain Python object standing in front of one C++
    QQuick3DParticleSpriteParticle::SpriteParticleData.

    C++ hands a QQuick3DParticleSpriteParticle::SpriteParticleData around as
    a copy, so every C++ QQuick3DParticleSpriteParticle::SpriteParticleData
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuick3DParticleSpriteParticle::SpriteParticleData
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QQuick3DParticleSpriteParticle::SpriteParticleData that
    Python can read are attributes, 7 in all: 'position', 'rotation',
    'color', 'size', 'age', 'animationFrame', 'emitterIndex'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuick3DParticleSpriteParticle::SpriteParticleData::
      ~SpriteParticleData()': the destructor: Python removes its C++
      QQuick3DParticleSpriteParticle::SpriteParticleData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QQuick3DParticleSpriteParticle::SpriteParticleData is created
      at the first use, not by
      'QQuick3DParticleSpriteParticle::SpriteParticleData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DParticleSpriteParticle::SpriteParticleData
      back gives a copy the ritual made for Python, in a new cute
      QQuick3DParticleSpriteParticle::SpriteParticleData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DParticleSpriteParticle::SpriteParticleData'

    #  Qt's '~QQuick3DParticleSpriteParticle::SpriteParticleData()'. Naming
    #  it makes this a value class: Python owns every C++
    #  QQuick3DParticleSpriteParticle::SpriteParticleData behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN30QQuick3DParticleSpriteParticle18SpriteParticleDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QQuick3DParticleSpriteParticle::SpriteParticleData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    position = Field()
    rotation = Field()
    color = Field()
    size = Field()
    age = Field()
    animationFrame = Field()
    emitterIndex = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @position.GET
    def _getPosition(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QQuick3DParticleSpriteParticle::SpriteParticleData::position' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QQuick3DParticleSpriteParticle::SpriteParticleData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QVector3D
      #      QQuick3DParticleSpriteParticle::SpriteParticleData::position
      address = self.uglySide.call(
          'ritual_get_30QQuick3DParticleSpriteParticle18SpriteParticleData8'
          'position',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @rotation.GET
    def _getRotation(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QQuick3DParticleSpriteParticle::SpriteParticleData::rotation' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QQuick3DParticleSpriteParticle::SpriteParticleData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QVector3D
      #      QQuick3DParticleSpriteParticle::SpriteParticleData::rotation
      address = self.uglySide.call(
          'ritual_get_30QQuick3DParticleSpriteParticle18SpriteParticleData8'
          'rotation',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @color.GET
    def _getColor(self) -> QVector4D:
      """
      Reads Qt's data member 'QVector4D
      QQuick3DParticleSpriteParticle::SpriteParticleData::color' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QQuick3DParticleSpriteParticle::SpriteParticleData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QVector4D
      #      QQuick3DParticleSpriteParticle::SpriteParticleData::color
      address = self.uglySide.call(
          'ritual_get_30QQuick3DParticleSpriteParticle18SpriteParticleData5'
          'color',
      )
      from ..QtGui import QVector4D
      return QVector4D._cuteInside(address, self)

    @size.GET
    def _getSize(self) -> float:
      """
      Reads Qt's data member 'float
      QQuick3DParticleSpriteParticle::SpriteParticleData::size'.
      """
      #  reads the data member float
      #      QQuick3DParticleSpriteParticle::SpriteParticleData::size
      return self.uglySide.call(
          'ritual_get_30QQuick3DParticleSpriteParticle18SpriteParticleData4'
          'size',
      )

    @age.GET
    def _getAge(self) -> float:
      """
      Reads Qt's data member 'float
      QQuick3DParticleSpriteParticle::SpriteParticleData::age'.
      """
      #  reads the data member float
      #      QQuick3DParticleSpriteParticle::SpriteParticleData::age
      return self.uglySide.call(
          'ritual_get_30QQuick3DParticleSpriteParticle18SpriteParticleData3'
          'age',
      )

    @animationFrame.GET
    def _getAnimationFrame(self) -> float:
      """
      Reads Qt's data member 'float
      QQuick3DParticleSpriteParticle::SpriteParticleData::animationFrame'.
      """
      #  reads the data member float
      #      QQuick3DParticleSpriteParticle::SpriteParticleData::
      #      animationFrame
      return self.uglySide.call(
          'ritual_get_30QQuick3DParticleSpriteParticle18SpriteParticleData1'
          '4animationFrame',
      )

    @emitterIndex.GET
    def _getEmitterIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QQuick3DParticleSpriteParticle::SpriteParticleData::emitterIndex'.
      """
      #  reads the data member int
      #      QQuick3DParticleSpriteParticle::SpriteParticleData::emitterIndex
      return self.uglySide.call(
          'ritual_get_30QQuick3DParticleSpriteParticle18SpriteParticleData1'
          '2emitterIndex',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @position.SET
    def _setPosition(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QQuick3DParticleSpriteParticle::SpriteParticleData::position'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('position', value, QVector3D)
      #  writes the data member QVector3D
      #      QQuick3DParticleSpriteParticle::SpriteParticleData::position
      self.uglySide.call(
          'ritual_set_30QQuick3DParticleSpriteParticle18SpriteParticleData8'
          'position',
          self._valueOf(value),
      )

    @rotation.SET
    def _setRotation(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QQuick3DParticleSpriteParticle::SpriteParticleData::rotation'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('rotation', value, QVector3D)
      #  writes the data member QVector3D
      #      QQuick3DParticleSpriteParticle::SpriteParticleData::rotation
      self.uglySide.call(
          'ritual_set_30QQuick3DParticleSpriteParticle18SpriteParticleData8'
          'rotation',
          self._valueOf(value),
      )

    @color.SET
    def _setColor(self, value: QVector4D) -> None:
      """
      Writes Qt's data member 'QVector4D
      QQuick3DParticleSpriteParticle::SpriteParticleData::color'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector4D
      if not isinstance(value, QVector4D):
        raise TypeException('color', value, QVector4D)
      #  writes the data member QVector4D
      #      QQuick3DParticleSpriteParticle::SpriteParticleData::color
      self.uglySide.call(
          'ritual_set_30QQuick3DParticleSpriteParticle18SpriteParticleData5'
          'color',
          self._valueOf(value),
      )

    @size.SET
    def _setSize(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QQuick3DParticleSpriteParticle::SpriteParticleData::size'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('size', value, int, float)
      #  writes the data member float
      #      QQuick3DParticleSpriteParticle::SpriteParticleData::size
      self.uglySide.call(
          'ritual_set_30QQuick3DParticleSpriteParticle18SpriteParticleData4'
          'size',
          value,
      )

    @age.SET
    def _setAge(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QQuick3DParticleSpriteParticle::SpriteParticleData::age'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('age', value, int, float)
      #  writes the data member float
      #      QQuick3DParticleSpriteParticle::SpriteParticleData::age
      self.uglySide.call(
          'ritual_set_30QQuick3DParticleSpriteParticle18SpriteParticleData3'
          'age',
          value,
      )

    @animationFrame.SET
    def _setAnimationFrame(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QQuick3DParticleSpriteParticle::SpriteParticleData::animationFrame'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('animationFrame', value, int, float)
      #  writes the data member float
      #      QQuick3DParticleSpriteParticle::SpriteParticleData::
      #      animationFrame
      self.uglySide.call(
          'ritual_set_30QQuick3DParticleSpriteParticle18SpriteParticleData1'
          '4animationFrame',
          value,
      )

    @emitterIndex.SET
    def _setEmitterIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuick3DParticleSpriteParticle::SpriteParticleData::emitterIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('emitterIndex', value, int)
      #  writes the data member int
      #      QQuick3DParticleSpriteParticle::SpriteParticleData::emitterIndex
      self.uglySide.call(
          'ritual_set_30QQuick3DParticleSpriteParticle18SpriteParticleData1'
          '2emitterIndex',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SpriteParticleData:
      """
      Gives a new QQuick3DParticleSpriteParticle::SpriteParticleData made by
      Qt's copy constructor: a C++
      QQuick3DParticleSpriteParticle::SpriteParticleData of its own, which
      Python owns, holding what this one holds.
      """
      return QQuick3DParticleSpriteParticle.SpriteParticleData(self)

    def __deepcopy__(self, memo: dict) -> SpriteParticleData:
      """As '__copy__': C++ copies a QQuick3DParticleSpriteParticle::SpriteParticleData whole."""
      return QQuick3DParticleSpriteParticle.SpriteParticleData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DParticleSpriteParticle::SpriteParticleData::
      SpriteParticleData()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticlespriteparticle-spriteparticledata.html
      """
      #  QQuick3DParticleSpriteParticle::SpriteParticleData::
      #      SpriteParticleData()
      self._noteCreation(
          QQuick3DParticleSpriteParticle.SpriteParticleData,
          lambda: Rituals.callFrom(
              'QtQuick3DParticles',
              'ritual_ZN30QQuick3DParticleSpriteParticle18SpriteParticleDat'
              'aC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuick3DParticleSpriteParticle.SpriteParticleData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DParticleSpriteParticle::SpriteParticleData::
      SpriteParticleData(const
      QQuick3DParticleSpriteParticle::SpriteParticleData &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticlespriteparticle-spriteparticledata.html

      Parameters
      ----------

      other : QQuick3DParticleSpriteParticle.SpriteParticleData
        Passed on as a value: Qt reads the C++
        QQuick3DParticleSpriteParticle::SpriteParticleData, which stays
        Python's own.
      """
      #  QQuick3DParticleSpriteParticle::SpriteParticleData::
      #      SpriteParticleData(const
      #      QQuick3DParticleSpriteParticle::SpriteParticleData &other)
      self._noteCreation(
          QQuick3DParticleSpriteParticle.SpriteParticleData,
          lambda: Rituals.callFrom(
              'QtQuick3DParticles',
              'ritual_ZN30QQuick3DParticleSpriteParticle18SpriteParticleDat'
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

  #  Qt's 'QList<QQuick3DParticleSpriteParticle::SpriteParticleData>': the
  #  list of QQuick3DParticleSpriteParticle::SpriteParticleData, which
  #  'QList[SpriteParticleData]' gives. It is made here, so that there is one
  #  as soon as there can be a
  #  QQuick3DParticleSpriteParticle::SpriteParticleData.
  QList.createSpecialization(
      SpriteParticleData, 'value',
      make='ritual_list_make_QQuick3DParticleSpriteParticle__SpriteParticleData',
      add='ritual_list_add_QQuick3DParticleSpriteParticle__SpriteParticleData',
      size='ritual_list_size_QQuick3DParticleSpriteParticle__SpriteParticleData',
      at='ritual_list_at_QQuick3DParticleSpriteParticle__SpriteParticleData',
      drop='ritual_list_drop_QQuick3DParticleSpriteParticle__SpriteParticleData',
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
    Calls Qt's 'QString QQuick3DParticleSpriteParticle::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#tr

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
    #  QString QQuick3DParticleSpriteParticle::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN30QQuick3DParticleSpriteParticle2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(FeatureLevel)
  def mapFeatureLevel(
      level: FeatureLevel,
  ) -> QSSGRenderParticles.FeatureLevel:
    """
    Calls Qt's 'QSSGRenderParticles::FeatureLevel
    QQuick3DParticleSpriteParticle::mapFeatureLevel(
    QQuick3DParticleSpriteParticle::FeatureLevel level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html

    Parameters
    ----------

    level : FeatureLevel
      Passed on as its number.

    Returns
    -------

    QSSGRenderParticles.FeatureLevel
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderParticles.FeatureLevel(number)' gives.
    """
    #  QSSGRenderParticles::FeatureLevel
    #      QQuick3DParticleSpriteParticle::mapFeatureLevel(
    #      QQuick3DParticleSpriteParticle::FeatureLevel level)
    return QSSGRenderParticles.FeatureLevel(Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN30QQuick3DParticleSpriteParticle15mapFeatureLevelENS_12Fe'
        'atureLevelE',
        level.value,
    ))

  @staticmethod
  @overload(int, QQuick3DAbstractLight)
  @overload(int, NoneType)
  @overload(NoneType, QQuick3DAbstractLight)
  @overload(NoneType, NoneType)
  def qmlAppendLight(
      list: Optional[int],
      light: Optional[QQuick3DAbstractLight],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::qmlAppendLight(
    QQmlListProperty<QQuick3DAbstractLight> *list, QQuick3DAbstractLight
    *light)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#qmlAppendLight

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DAbstractLight>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    light : Optional[QQuick3DAbstractLight]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleSpriteParticle::qmlAppendLight(
    #      QQmlListProperty<QQuick3DAbstractLight> *list,
    #      QQuick3DAbstractLight *light)
    Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN30QQuick3DParticleSpriteParticle14qmlAppendLightEP16QQmlL'
        'istPropertyI21QQuick3DAbstractLightEPS1_',
        list, CuteMixin._addressOf(light),
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def qmlLightAt(
      list: Optional[int],
      index: int,
  ) -> Optional[QQuick3DAbstractLight]:
    """
    Calls Qt's 'QQuick3DAbstractLight
    *QQuick3DParticleSpriteParticle::qmlLightAt(
    QQmlListProperty<QQuick3DAbstractLight> *list, qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#qmlLightAt

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DAbstractLight>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuick3DAbstractLight]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DAbstractLight *QQuick3DParticleSpriteParticle::qmlLightAt(
    #      QQmlListProperty<QQuick3DAbstractLight> *list, qsizetype index)
    address = Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN30QQuick3DParticleSpriteParticle10qmlLightAtEP16QQmlListP'
        'ropertyI21QQuick3DAbstractLightEx',
        list, index,
    )
    from ..QtQuick3D import QQuick3DAbstractLight
    return QQuick3DAbstractLight._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def qmlLightsCount(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype QQuick3DParticleSpriteParticle::qmlLightsCount(
    QQmlListProperty<QQuick3DAbstractLight> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#qmlLightsCount

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DAbstractLight>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  qsizetype QQuick3DParticleSpriteParticle::qmlLightsCount(
    #      QQmlListProperty<QQuick3DAbstractLight> *list)
    return Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN30QQuick3DParticleSpriteParticle14qmlLightsCountEP16QQmlL'
        'istPropertyI21QQuick3DAbstractLightE',
        list,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def qmlClearLights(list: Optional[int]) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::qmlClearLights(
    QQmlListProperty<QQuick3DAbstractLight> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#qmlClearLights

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DAbstractLight>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QQuick3DParticleSpriteParticle::qmlClearLights(
    #      QQmlListProperty<QQuick3DAbstractLight> *list)
    Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN30QQuick3DParticleSpriteParticle14qmlClearLightsEP16QQmlL'
        'istPropertyI21QQuick3DAbstractLightE',
        list,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DParticleSpriteParticle'
  #  The signals Qt declares in QQuick3DParticleSpriteParticle, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'blendModeChanged', 'spriteChanged', 'spriteSequenceChanged',
      'billboardChanged', 'particleScaleChanged', 'colorTableChanged',
      'lightsChanged', 'offsetXChanged', 'offsetYChanged',
      'castsReflectionsChanged',
  )

  #  What C++ makes a QQuick3DParticleSpriteParticle of, unasked, where a
  #  QQuick3DParticleSpriteParticle is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQuick3DParticleSpriteParticle is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QQuick3DNode',)

  #  A C++ QQuick3DParticleSpriteParticle Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DParticleSpriteParticle'

  #  The functions Qt calls itself that QQuick3DParticleSpriteParticle is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'setParticleData': (
          ('_ZN30QQuick3DParticleSpriteParticle15setParticleDataEiRK9QVecto'
           'r3DS2_RK9QVector4Dfff',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('address', 'value', 'QtGui:QVector3D'),
               ('address', 'value', 'QtGui:QVector3D'),
               ('address', 'value', 'QtGui:QVector4D'),
               ('float', 'number', ''),
               ('float', 'number', ''),
               ('float', 'number', ''),
           )),
      ),
      'resetParticleData': (
          ('_ZN30QQuick3DParticleSpriteParticle17resetParticleDataEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'commitParticles': (
          ('_ZN30QQuick3DParticleSpriteParticle15commitParticlesEf',
           ('nothing', 'nothing', ''),
           (
               ('float', 'number', ''),
           )),
      ),
      'handleMaxAmountChanged': (
          ('_ZN30QQuick3DParticleSpriteParticle22handleMaxAmountChangedEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'handleSystemChanged': (
          ('_ZN30QQuick3DParticleSpriteParticle19handleSystemChangedEP22QQu'
           'ick3DParticleSystem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQuick3DParticles:QQuick3DParticleSystem'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DParticleSpriteParticle, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_spriteParticleData = Field()
  m_nextEmitterIndex = Field()
  m_featureLevel = Field()
  n_noPerEmitterData = Field()
  m_blendMode = Field()
  m_sprite = Field()
  m_colorTable = Field()
  m_particleScale = Field()
  m_billboard = Field()
  m_useAnimatedParticle = Field()
  m_lights = Field()
  m_offset = Field()
  m_castsReflections = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_spriteParticleData.GET
  def _getM_spriteParticleData(self) -> QList[SpriteParticleData]:
    """
    Reads Qt's data member
    'QVector<QQuick3DParticleSpriteParticle::SpriteParticleData>
    QQuick3DParticleSpriteParticle::m_spriteParticleData' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuick3DParticleSpriteParticle. It keeps this object alive while it
    is held.
    """
    #  reads the data member QVector<SpriteParticleData>
    #      QQuick3DParticleSpriteParticle::m_spriteParticleData
    address = self.uglySide.call(
        'ritual_get_30QQuick3DParticleSpriteParticle20m_spriteParticleData',
    )
    return QList[QQuick3DParticleSpriteParticle.SpriteParticleData]._cuteInside(address, self)

  @m_nextEmitterIndex.GET
  def _getM_nextEmitterIndex(self) -> int:
    """
    Reads Qt's data member 'int
    QQuick3DParticleSpriteParticle::m_nextEmitterIndex'.
    """
    #  reads the data member int
    #      QQuick3DParticleSpriteParticle::m_nextEmitterIndex
    return self.uglySide.call(
        'ritual_get_30QQuick3DParticleSpriteParticle18m_nextEmitterIndex',
    )

  @m_featureLevel.GET
  def _getM_featureLevel(self) -> FeatureLevel:
    """
    Reads Qt's data member 'QQuick3DParticleSpriteParticle::FeatureLevel
    QQuick3DParticleSpriteParticle::m_featureLevel'.
    """
    #  reads the data member FeatureLevel
    #      QQuick3DParticleSpriteParticle::m_featureLevel
    return QQuick3DParticleSpriteParticle.FeatureLevel(self.uglySide.call(
        'ritual_get_30QQuick3DParticleSpriteParticle14m_featureLevel',
    ))

  @n_noPerEmitterData.GET
  def _getN_noPerEmitterData(self) -> PerEmitterData:
    """
    Reads Qt's data member 'QQuick3DParticleSpriteParticle::PerEmitterData
    QQuick3DParticleSpriteParticle::n_noPerEmitterData' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuick3DParticleSpriteParticle. It keeps this object alive while it
    is held.
    """
    #  reads the data member PerEmitterData
    #      QQuick3DParticleSpriteParticle::n_noPerEmitterData
    address = self.uglySide.call(
        'ritual_get_30QQuick3DParticleSpriteParticle18n_noPerEmitterData',
    )
    return QQuick3DParticleSpriteParticle.PerEmitterData._cuteInside(address, self)

  @m_blendMode.GET
  def _getM_blendMode(self) -> BlendMode:
    """
    Reads Qt's data member 'QQuick3DParticleSpriteParticle::BlendMode
    QQuick3DParticleSpriteParticle::m_blendMode'.
    """
    #  reads the data member BlendMode
    #      QQuick3DParticleSpriteParticle::m_blendMode
    return QQuick3DParticleSpriteParticle.BlendMode(self.uglySide.call(
        'ritual_get_30QQuick3DParticleSpriteParticle11m_blendMode',
    ))

  @m_sprite.GET
  def _getM_sprite(self) -> Optional[QQuick3DTexture]:
    """
    Reads Qt's data member 'QQuick3DTexture *
    QQuick3DParticleSpriteParticle::m_sprite'.
    """
    #  reads the data member QQuick3DTexture *
    #      QQuick3DParticleSpriteParticle::m_sprite
    address = self.uglySide.call(
        'ritual_get_30QQuick3DParticleSpriteParticle8m_sprite',
    )
    from ..QtQuick3D import QQuick3DTexture
    return QQuick3DTexture._cuteAt(address)

  @m_colorTable.GET
  def _getM_colorTable(self) -> Optional[QQuick3DTexture]:
    """
    Reads Qt's data member 'QQuick3DTexture *
    QQuick3DParticleSpriteParticle::m_colorTable'.
    """
    #  reads the data member QQuick3DTexture *
    #      QQuick3DParticleSpriteParticle::m_colorTable
    address = self.uglySide.call(
        'ritual_get_30QQuick3DParticleSpriteParticle12m_colorTable',
    )
    from ..QtQuick3D import QQuick3DTexture
    return QQuick3DTexture._cuteAt(address)

  @m_particleScale.GET
  def _getM_particleScale(self) -> float:
    """
    Reads Qt's data member 'float
    QQuick3DParticleSpriteParticle::m_particleScale'.
    """
    #  reads the data member float
    #      QQuick3DParticleSpriteParticle::m_particleScale
    return self.uglySide.call(
        'ritual_get_30QQuick3DParticleSpriteParticle15m_particleScale',
    )

  @m_billboard.GET
  def _getM_billboard(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DParticleSpriteParticle::m_billboard'.
    """
    #  reads the data member bool QQuick3DParticleSpriteParticle::m_billboard
    return self.uglySide.call(
        'ritual_get_30QQuick3DParticleSpriteParticle11m_billboard',
    )

  @m_useAnimatedParticle.GET
  def _getM_useAnimatedParticle(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DParticleSpriteParticle::m_useAnimatedParticle'.
    """
    #  reads the data member bool
    #      QQuick3DParticleSpriteParticle::m_useAnimatedParticle
    return self.uglySide.call(
        'ritual_get_30QQuick3DParticleSpriteParticle21m_useAnimatedParticle',
    )

  @m_lights.GET
  def _getM_lights(self) -> QList[QQuick3DAbstractLight]:
    """
    Reads Qt's data member 'QVector<QQuick3DAbstractLight *>
    QQuick3DParticleSpriteParticle::m_lights' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DParticleSpriteParticle. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector<QQuick3DAbstractLight *>
    #      QQuick3DParticleSpriteParticle::m_lights
    address = self.uglySide.call(
        'ritual_get_30QQuick3DParticleSpriteParticle8m_lights',
    )
    from ..QtQuick3D import QQuick3DAbstractLight
    return QList[QQuick3DAbstractLight]._cuteInside(address, self)

  @m_offset.GET
  def _getM_offset(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QQuick3DParticleSpriteParticle::m_offset' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DParticleSpriteParticle. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D
    #      QQuick3DParticleSpriteParticle::m_offset
    address = self.uglySide.call(
        'ritual_get_30QQuick3DParticleSpriteParticle8m_offset',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_castsReflections.GET
  def _getM_castsReflections(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DParticleSpriteParticle::m_castsReflections'.
    """
    #  reads the data member bool
    #      QQuick3DParticleSpriteParticle::m_castsReflections
    return self.uglySide.call(
        'ritual_get_30QQuick3DParticleSpriteParticle18m_castsReflections',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QQuick3DParticleSpriteParticle::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DParticleSpriteParticle::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK30QQuick3DParticleSpriteParticle10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def blendMode(self) -> BlendMode:
    """
    Calls Qt's 'BlendMode QQuick3DParticleSpriteParticle::blendMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#blendMode

    Returns
    -------

    BlendMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'BlendMode(number)' gives.
    """
    #  BlendMode QQuick3DParticleSpriteParticle::blendMode() const
    return QQuick3DParticleSpriteParticle.BlendMode(self.uglySide.call(
        'ritual_ZNK30QQuick3DParticleSpriteParticle9blendModeEv',
    ))

  def sprite(self) -> Optional[QQuick3DTexture]:
    """
    Calls Qt's 'QQuick3DTexture *QQuick3DParticleSpriteParticle::sprite()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#sprite

    Returns
    -------

    Optional[QQuick3DTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DTexture *QQuick3DParticleSpriteParticle::sprite() const
    address = self.uglySide.call(
        'ritual_ZNK30QQuick3DParticleSpriteParticle6spriteEv',
    )
    from ..QtQuick3D import QQuick3DTexture
    return QQuick3DTexture._cuteAt(address)

  def spriteSequence(self) -> Optional[QQuick3DParticleSpriteSequence]:
    """
    Calls Qt's 'QQuick3DParticleSpriteSequence
    *QQuick3DParticleSpriteParticle::spriteSequence() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#spriteSequence

    Returns
    -------

    Optional[QQuick3DParticleSpriteSequence]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DParticleSpriteSequence
    #      *QQuick3DParticleSpriteParticle::spriteSequence() const
    address = self.uglySide.call(
        'ritual_ZNK30QQuick3DParticleSpriteParticle14spriteSequenceEv',
    )
    from . import QQuick3DParticleSpriteSequence
    return QQuick3DParticleSpriteSequence._cuteAt(address)

  def billboard(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DParticleSpriteParticle::billboard() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#billboard
    """
    #  bool QQuick3DParticleSpriteParticle::billboard() const
    return self.uglySide.call(
        'ritual_ZNK30QQuick3DParticleSpriteParticle9billboardEv',
    )

  def particleScale(self) -> float:
    """
    Calls Qt's 'float QQuick3DParticleSpriteParticle::particleScale() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#particleScale
    """
    #  float QQuick3DParticleSpriteParticle::particleScale() const
    return self.uglySide.call(
        'ritual_ZNK30QQuick3DParticleSpriteParticle13particleScaleEv',
    )

  def colorTable(self) -> Optional[QQuick3DTexture]:
    """
    Calls Qt's 'QQuick3DTexture *QQuick3DParticleSpriteParticle::colorTable()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#colorTable

    Returns
    -------

    Optional[QQuick3DTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DTexture *QQuick3DParticleSpriteParticle::colorTable() const
    address = self.uglySide.call(
        'ritual_ZNK30QQuick3DParticleSpriteParticle10colorTableEv',
    )
    from ..QtQuick3D import QQuick3DTexture
    return QQuick3DTexture._cuteAt(address)

  def offsetX(self) -> float:
    """
    Calls Qt's 'float QQuick3DParticleSpriteParticle::offsetX() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#offsetX
    """
    #  float QQuick3DParticleSpriteParticle::offsetX() const
    return self.uglySide.call(
        'ritual_ZNK30QQuick3DParticleSpriteParticle7offsetXEv',
    )

  def offsetY(self) -> float:
    """
    Calls Qt's 'float QQuick3DParticleSpriteParticle::offsetY() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#offsetY
    """
    #  float QQuick3DParticleSpriteParticle::offsetY() const
    return self.uglySide.call(
        'ritual_ZNK30QQuick3DParticleSpriteParticle7offsetYEv',
    )

  def castsReflections(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DParticleSpriteParticle::castsReflections()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html
    """
    #  bool QQuick3DParticleSpriteParticle::castsReflections() const
    return self.uglySide.call(
        'ritual_ZNK30QQuick3DParticleSpriteParticle16castsReflectionsEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_spriteParticleData.SET
  def _setM_spriteParticleData(
      self,
      value: QList[SpriteParticleData],
  ) -> None:
    """
    Writes Qt's data member
    'QVector<QQuick3DParticleSpriteParticle::SpriteParticleData>
    QQuick3DParticleSpriteParticle::m_spriteParticleData'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DParticleSpriteParticle.SpriteParticleData](value)
    if not isinstance(value, QList[QQuick3DParticleSpriteParticle.SpriteParticleData]):
      raise TypeException(
          'm_spriteParticleData', value, QList[QQuick3DParticleSpriteParticle.SpriteParticleData])
    #  writes the data member QVector<SpriteParticleData>
    #      QQuick3DParticleSpriteParticle::m_spriteParticleData
    self.uglySide.call(
        'ritual_set_30QQuick3DParticleSpriteParticle20m_spriteParticleData',
        self._valueOf(value),
    )

  @m_nextEmitterIndex.SET
  def _setM_nextEmitterIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuick3DParticleSpriteParticle::m_nextEmitterIndex'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_nextEmitterIndex', value, int)
    #  writes the data member int
    #      QQuick3DParticleSpriteParticle::m_nextEmitterIndex
    self.uglySide.call(
        'ritual_set_30QQuick3DParticleSpriteParticle18m_nextEmitterIndex',
        value,
    )

  @m_featureLevel.SET
  def _setM_featureLevel(self, value: FeatureLevel) -> None:
    """
    Writes Qt's data member 'QQuick3DParticleSpriteParticle::FeatureLevel
    QQuick3DParticleSpriteParticle::m_featureLevel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DParticleSpriteParticle.FeatureLevel):
      raise TypeException(
          'm_featureLevel', value, QQuick3DParticleSpriteParticle.FeatureLevel)
    #  writes the data member FeatureLevel
    #      QQuick3DParticleSpriteParticle::m_featureLevel
    self.uglySide.call(
        'ritual_set_30QQuick3DParticleSpriteParticle14m_featureLevel',
        value.value,
    )

  @n_noPerEmitterData.SET
  def _setN_noPerEmitterData(self, value: PerEmitterData) -> None:
    """
    Writes Qt's data member 'QQuick3DParticleSpriteParticle::PerEmitterData
    QQuick3DParticleSpriteParticle::n_noPerEmitterData'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DParticleSpriteParticle.PerEmitterData):
      raise TypeException(
          'n_noPerEmitterData', value, QQuick3DParticleSpriteParticle.PerEmitterData)
    #  writes the data member PerEmitterData
    #      QQuick3DParticleSpriteParticle::n_noPerEmitterData
    self.uglySide.call(
        'ritual_set_30QQuick3DParticleSpriteParticle18n_noPerEmitterData',
        self._valueOf(value),
    )

  @m_blendMode.SET
  def _setM_blendMode(self, value: BlendMode) -> None:
    """
    Writes Qt's data member 'QQuick3DParticleSpriteParticle::BlendMode
    QQuick3DParticleSpriteParticle::m_blendMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DParticleSpriteParticle.BlendMode):
      raise TypeException(
          'm_blendMode', value, QQuick3DParticleSpriteParticle.BlendMode)
    #  writes the data member BlendMode
    #      QQuick3DParticleSpriteParticle::m_blendMode
    self.uglySide.call(
        'ritual_set_30QQuick3DParticleSpriteParticle11m_blendMode',
        value.value,
    )

  @m_sprite.SET
  def _setM_sprite(self, value: QQuick3DTexture) -> None:
    """
    Writes Qt's data member 'QQuick3DTexture *
    QQuick3DParticleSpriteParticle::m_sprite'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DTexture
    if not isinstance(value, (QQuick3DTexture, NoneType)):
      raise TypeException('m_sprite', value, QQuick3DTexture, NoneType)
    #  writes the data member QQuick3DTexture *
    #      QQuick3DParticleSpriteParticle::m_sprite
    self.uglySide.call(
        'ritual_set_30QQuick3DParticleSpriteParticle8m_sprite',
        self._addressOf(value),
    )

  @m_colorTable.SET
  def _setM_colorTable(self, value: QQuick3DTexture) -> None:
    """
    Writes Qt's data member 'QQuick3DTexture *
    QQuick3DParticleSpriteParticle::m_colorTable'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DTexture
    if not isinstance(value, (QQuick3DTexture, NoneType)):
      raise TypeException('m_colorTable', value, QQuick3DTexture, NoneType)
    #  writes the data member QQuick3DTexture *
    #      QQuick3DParticleSpriteParticle::m_colorTable
    self.uglySide.call(
        'ritual_set_30QQuick3DParticleSpriteParticle12m_colorTable',
        self._addressOf(value),
    )

  @m_particleScale.SET
  def _setM_particleScale(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QQuick3DParticleSpriteParticle::m_particleScale'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_particleScale', value, int, float)
    #  writes the data member float
    #      QQuick3DParticleSpriteParticle::m_particleScale
    self.uglySide.call(
        'ritual_set_30QQuick3DParticleSpriteParticle15m_particleScale',
        value,
    )

  @m_billboard.SET
  def _setM_billboard(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DParticleSpriteParticle::m_billboard'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_billboard', value, bool)
    #  writes the data member bool
    #      QQuick3DParticleSpriteParticle::m_billboard
    self.uglySide.call(
        'ritual_set_30QQuick3DParticleSpriteParticle11m_billboard', value,
    )

  @m_useAnimatedParticle.SET
  def _setM_useAnimatedParticle(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DParticleSpriteParticle::m_useAnimatedParticle'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_useAnimatedParticle', value, bool)
    #  writes the data member bool
    #      QQuick3DParticleSpriteParticle::m_useAnimatedParticle
    self.uglySide.call(
        'ritual_set_30QQuick3DParticleSpriteParticle21m_useAnimatedParticle',
        value,
    )

  @m_lights.SET
  def _setM_lights(self, value: QList[QQuick3DAbstractLight]) -> None:
    """
    Writes Qt's data member 'QVector<QQuick3DAbstractLight *>
    QQuick3DParticleSpriteParticle::m_lights'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DAbstractLight
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DAbstractLight](value)
    if not isinstance(value, QList[QQuick3DAbstractLight]):
      raise TypeException('m_lights', value, QList[QQuick3DAbstractLight])
    #  writes the data member QVector<QQuick3DAbstractLight *>
    #      QQuick3DParticleSpriteParticle::m_lights
    self.uglySide.call(
        'ritual_set_30QQuick3DParticleSpriteParticle8m_lights',
        self._valueOf(value),
    )

  @m_offset.SET
  def _setM_offset(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuick3DParticleSpriteParticle::m_offset'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_offset', value, QVector3D)
    #  writes the data member QVector3D
    #      QQuick3DParticleSpriteParticle::m_offset
    self.uglySide.call(
        'ritual_set_30QQuick3DParticleSpriteParticle8m_offset',
        self._valueOf(value),
    )

  @m_castsReflections.SET
  def _setM_castsReflections(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DParticleSpriteParticle::m_castsReflections'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_castsReflections', value, bool)
    #  writes the data member bool
    #      QQuick3DParticleSpriteParticle::m_castsReflections
    self.uglySide.call(
        'ritual_set_30QQuick3DParticleSpriteParticle18m_castsReflections',
        value,
    )

  @overload(BlendMode)
  def setBlendMode(self, blendMode: BlendMode) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::setBlendMode(
    QQuick3DParticleSpriteParticle::BlendMode blendMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#setBlendMode

    Parameters
    ----------

    blendMode : BlendMode
      Passed on as its number.
    """
    #  void QQuick3DParticleSpriteParticle::setBlendMode(
    #      QQuick3DParticleSpriteParticle::BlendMode blendMode)
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle12setBlendModeENS_9BlendM'
        'odeE',
        blendMode.value,
    )

  @overload(QQuick3DTexture)
  @overload(NoneType)
  def setSprite(self, sprite: Optional[QQuick3DTexture]) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleSpriteParticle::setSprite(QQuick3DTexture *sprite)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#setSprite

    Parameters
    ----------

    sprite : Optional[QQuick3DTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleSpriteParticle::setSprite(QQuick3DTexture
    #      *sprite)
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle9setSpriteEP15QQuick3DTex'
        'ture',
        self._addressOf(sprite),
    )

  @overload(QQuick3DParticleSpriteSequence)
  @overload(NoneType)
  def setSpriteSequence(
      self,
      spriteSequence: Optional[QQuick3DParticleSpriteSequence],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::setSpriteSequence(
    QQuick3DParticleSpriteSequence *spriteSequence)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html

    Parameters
    ----------

    spriteSequence : Optional[QQuick3DParticleSpriteSequence]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleSpriteParticle::setSpriteSequence(
    #      QQuick3DParticleSpriteSequence *spriteSequence)
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle17setSpriteSequenceEP30QQ'
        'uick3DParticleSpriteSequence',
        self._addressOf(spriteSequence),
    )

  @overload(bool)
  def setBillboard(self, billboard: bool) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::setBillboard(bool
    billboard)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#setBillboard

    Parameters
    ----------

    billboard : bool
      Passed on as it is.
    """
    #  void QQuick3DParticleSpriteParticle::setBillboard(bool billboard)
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle12setBillboardEb',
        billboard,
    )

  @overload(float)
  def setParticleScale(self, scale: float) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::setParticleScale(float
    scale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html

    Parameters
    ----------

    scale : float
      Passed on as it is.
    """
    #  void QQuick3DParticleSpriteParticle::setParticleScale(float scale)
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle16setParticleScaleEf',
        scale,
    )

  @overload(QQuick3DTexture)
  @overload(NoneType)
  def setColorTable(self, colorTable: Optional[QQuick3DTexture]) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleSpriteParticle::setColorTable(QQuick3DTexture
    *colorTable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#setColorTable

    Parameters
    ----------

    colorTable : Optional[QQuick3DTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleSpriteParticle::setColorTable(QQuick3DTexture
    #      *colorTable)
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle13setColorTableEP15QQuick'
        '3DTexture',
        self._addressOf(colorTable),
    )

  @overload(float)
  def setOffsetX(self, value: float) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::setOffsetX(float
    value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#setOffsetX

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuick3DParticleSpriteParticle::setOffsetX(float value)
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle10setOffsetXEf', value,
    )

  @overload(float)
  def setOffsetY(self, value: float) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::setOffsetY(float
    value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#setOffsetY

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuick3DParticleSpriteParticle::setOffsetY(float value)
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle10setOffsetYEf', value,
    )

  @overload(bool)
  def setCastsReflections(self, castsReflections: bool) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::setCastsReflections(bool
    castsReflections)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html

    Parameters
    ----------

    castsReflections : bool
      Passed on as it is.
    """
    #  void QQuick3DParticleSpriteParticle::setCastsReflections(bool
    #      castsReflections)
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle19setCastsReflectionsEb',
        castsReflections,
    )

  @overload(int, QVector3D, QVector3D, QVector4D, float, float, float)
  def setParticleData(
      self,
      particleIndex: int,
      position: QVector3D,
      rotation: QVector3D,
      color: QVector4D,
      size: float,
      age: float,
      animationFrame: float,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::setParticleData(int
    particleIndex, const QVector3D &position, const QVector3D &rotation,
    const QVector4D &color, float size, float age, float animationFrame)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html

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

    animationFrame : float
      Passed on as it is.
    """
    #  void QQuick3DParticleSpriteParticle::setParticleData(int
    #      particleIndex, const QVector3D &position, const QVector3D
    #      &rotation, const QVector4D &color, float size, float age, float
    #      animationFrame)
    ritual = (
        'ritual_ZN30QQuick3DParticleSpriteParticle15setParticleDataEiRK9QVe'
        'ctor3DS2_RK9QVector4Dfff')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QQuick3DParticleSpriteParticle15setParticleDataEi'
          'RK9QVector3DS2_RK9QVector4Dfff')
    self.uglySide.call(
        ritual,
        particleIndex, self._valueOf(position), self._valueOf(rotation),
        self._valueOf(color), size, age, animationFrame,
    )

  @overload(float)
  def setDepthBias(self, bias: float) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::setDepthBias(float
    bias)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#setDepthBias

    Parameters
    ----------

    bias : float
      Passed on as it is.
    """
    #  void QQuick3DParticleSpriteParticle::setDepthBias(float bias)
    ritual = 'ritual_ZN30QQuick3DParticleSpriteParticle12setDepthBiasEf'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QQuick3DParticleSpriteParticle12setDepthBiasEf')
    self.uglySide.call(ritual, bias)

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
    'QQuick3DParticleSpriteParticle::QQuick3DParticleSpriteParticle(
    QQuick3DNode *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html

    Parameters
    ----------

    parent : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DParticleSpriteParticle::QQuick3DParticleSpriteParticle(
    #      QQuick3DNode *parent)
    self._noteCreation(
        QQuick3DParticleSpriteParticle, lambda: Rituals.callFrom(
            'QtQuick3DParticles',
            'ritual_ZN30QQuick3DParticleSpriteParticleC1EP12QQuick3DNode',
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

  def blendModeChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::blendModeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html
    """
    #  void QQuick3DParticleSpriteParticle::blendModeChanged()
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle16blendModeChangedEv',
    )

  def spriteChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::spriteChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#spriteChanged
    """
    #  void QQuick3DParticleSpriteParticle::spriteChanged()
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle13spriteChangedEv',
    )

  def spriteSequenceChanged(self) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleSpriteParticle::spriteSequenceChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html
    """
    #  void QQuick3DParticleSpriteParticle::spriteSequenceChanged()
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle21spriteSequenceChangedEv',
    )

  def billboardChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::billboardChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html
    """
    #  void QQuick3DParticleSpriteParticle::billboardChanged()
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle16billboardChangedEv',
    )

  def particleScaleChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::particleScaleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html
    """
    #  void QQuick3DParticleSpriteParticle::particleScaleChanged()
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle20particleScaleChangedEv',
    )

  def colorTableChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::colorTableChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html
    """
    #  void QQuick3DParticleSpriteParticle::colorTableChanged()
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle17colorTableChangedEv',
    )

  def lightsChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::lightsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#lightsChanged
    """
    #  void QQuick3DParticleSpriteParticle::lightsChanged()
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle13lightsChangedEv',
    )

  def offsetXChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::offsetXChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#offsetXChanged
    """
    #  void QQuick3DParticleSpriteParticle::offsetXChanged()
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle14offsetXChangedEv',
    )

  def offsetYChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::offsetYChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#offsetYChanged
    """
    #  void QQuick3DParticleSpriteParticle::offsetYChanged()
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle14offsetYChangedEv',
    )

  def castsReflectionsChanged(self) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleSpriteParticle::castsReflectionsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html
    """
    #  void QQuick3DParticleSpriteParticle::castsReflectionsChanged()
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle23castsReflectionsChanged'
        'Ev',
    )

  @overload(QQuick3DObject.ItemChange, QQuick3DObject.ItemChangeData)
  def itemChange(
      self,
      change: QQuick3DObject.ItemChange,
      value: QQuick3DObject.ItemChangeData,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::itemChange(ItemChange
    a0, const ItemChangeData &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#itemChange

    Parameters
    ----------

    change : QQuick3DObject.ItemChange
      Passed on as its number.

    value : QQuick3DObject.ItemChangeData
      Passed on as a value: Qt reads the C++ QQuick3DObject::ItemChangeData,
      which stays Python's own.
    """
    #  void QQuick3DParticleSpriteParticle::itemChange(ItemChange a0, const
    #      ItemChangeData &a1)
    ritual = (
        'ritual_ZN30QQuick3DParticleSpriteParticle10itemChangeEN14QQuick3DO'
        'bject10ItemChangeERKNS0_14ItemChangeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QQuick3DParticleSpriteParticle10itemChangeEN14QQu'
          'ick3DObject10ItemChangeERKNS0_14ItemChangeDataE')
    self.uglySide.call(ritual, change.value, self._valueOf(value))

  def reset(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::reset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#reset
    """
    #  void QQuick3DParticleSpriteParticle::reset()
    ritual = 'ritual_ZN30QQuick3DParticleSpriteParticle5resetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN30QQuick3DParticleSpriteParticle5resetEv'
    self.uglySide.call(ritual)

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html
    """
    #  void QQuick3DParticleSpriteParticle::componentComplete()
    ritual = 'ritual_ZN30QQuick3DParticleSpriteParticle17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QQuick3DParticleSpriteParticle17componentComplete'
          'Ev')
    self.uglySide.call(ritual)

  @overload(QQuick3DParticleEmitter)
  @overload(NoneType)
  def nextCurrentIndex(
      self,
      emitter: Optional[QQuick3DParticleEmitter],
  ) -> int:
    """
    Calls Qt's 'int QQuick3DParticleSpriteParticle::nextCurrentIndex(const
    QQuick3DParticleEmitter *emitter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html

    Parameters
    ----------

    emitter : Optional[QQuick3DParticleEmitter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QQuick3DParticleSpriteParticle::nextCurrentIndex(const
    #      QQuick3DParticleEmitter *emitter)
    ritual = (
        'ritual_ZN30QQuick3DParticleSpriteParticle16nextCurrentIndexEPK23QQ'
        'uick3DParticleEmitter')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QQuick3DParticleSpriteParticle16nextCurrentIndexE'
          'PK23QQuick3DParticleEmitter')
    return self.uglySide.call(ritual, self._addressOf(emitter))

  @overload(int)
  def resetParticleData(self, particleIndex: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::resetParticleData(int
    particleIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html

    Parameters
    ----------

    particleIndex : int
      Passed on as it is.
    """
    #  void QQuick3DParticleSpriteParticle::resetParticleData(int
    #      particleIndex)
    ritual = 'ritual_ZN30QQuick3DParticleSpriteParticle17resetParticleDataEi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QQuick3DParticleSpriteParticle17resetParticleData'
          'Ei')
    self.uglySide.call(ritual, particleIndex)

  @overload(float)
  def commitParticles(self, a0: float) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::commitParticles(float
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html

    Parameters
    ----------

    a0 : float
      Passed on as it is.
    """
    #  void QQuick3DParticleSpriteParticle::commitParticles(float a0)
    ritual = 'ritual_ZN30QQuick3DParticleSpriteParticle15commitParticlesEf'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QQuick3DParticleSpriteParticle15commitParticlesEf')
    self.uglySide.call(ritual, a0)

  @overload(QObject)
  @overload(NoneType)
  def onLightDestroyed(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::onLightDestroyed(QObject
    *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleSpriteParticle::onLightDestroyed(QObject *object)
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle16onLightDestroyedEP7QObj'
        'ect',
        self._addressOf(object, 'QObject'),
    )

  @overload(QQuick3DNode)
  @overload(NoneType)
  def perEmitterData(
      self,
      updateNode: Optional[QQuick3DNode],
  ) -> Optional[PerEmitterData]:
    """
    Calls Qt's 'PerEmitterData
    &QQuick3DParticleSpriteParticle::perEmitterData(const QQuick3DNode
    *updateNode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#perEmitterData

    Parameters
    ----------

    updateNode : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[PerEmitterData]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  PerEmitterData &QQuick3DParticleSpriteParticle::perEmitterData(const
    #      QQuick3DNode *updateNode)
    address = self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle14perEmitterDataEPK12QQui'
        'ck3DNode',
        self._addressOf(updateNode),
    )
    return QQuick3DParticleSpriteParticle.PerEmitterData._cuteAt(address)

  @overload(int)
  def perEmitterData(self, emitterIndex: int) -> Optional[PerEmitterData]:
    """
    Calls Qt's 'PerEmitterData
    &QQuick3DParticleSpriteParticle::perEmitterData(int emitterIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#perEmitterData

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
    #  PerEmitterData &QQuick3DParticleSpriteParticle::perEmitterData(int
    #      emitterIndex)
    address = self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle14perEmitterDataEi',
        emitterIndex,
    )
    return QQuick3DParticleSpriteParticle.PerEmitterData._cuteAt(address)

  @overload(ParticleUpdateNode, QSSGRenderGraphObject)
  @overload(ParticleUpdateNode, NoneType)
  @overload(NoneType, QSSGRenderGraphObject)
  @overload(NoneType, NoneType)
  def updateParticleNode(
      self,
      updateNode: Optional[ParticleUpdateNode],
      node: Optional[QSSGRenderGraphObject],
  ) -> Optional[QSSGRenderGraphObject]:
    """
    Calls Qt's 'QSSGRenderGraphObject
    *QQuick3DParticleSpriteParticle::updateParticleNode(const
    ParticleUpdateNode *updateNode, QSSGRenderGraphObject *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html

    Parameters
    ----------

    updateNode : Optional[ParticleUpdateNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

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
    #      *QQuick3DParticleSpriteParticle::updateParticleNode(const
    #      ParticleUpdateNode *updateNode, QSSGRenderGraphObject *node)
    address = self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle18updateParticleNodeEPKNS'
        '_18ParticleUpdateNodeEP21QSSGRenderGraphObject',
        self._addressOf(updateNode), self._addressOf(node),
    )
    from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
    return QSSGRenderGraphObject._cuteAt(address)

  @overload(int)
  def handleMaxAmountChanged(self, amount: int) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleSpriteParticle::handleMaxAmountChanged(int amount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html

    Parameters
    ----------

    amount : int
      Passed on as it is.
    """
    #  void QQuick3DParticleSpriteParticle::handleMaxAmountChanged(int
    #      amount)
    ritual = (
        'ritual_ZN30QQuick3DParticleSpriteParticle22handleMaxAmountChangedE'
        'i')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QQuick3DParticleSpriteParticle22handleMaxAmountCh'
          'angedEi')
    self.uglySide.call(ritual, amount)

  @overload(QQuick3DParticleSystem)
  @overload(NoneType)
  def handleSystemChanged(
      self,
      system: Optional[QQuick3DParticleSystem],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::handleSystemChanged(
    QQuick3DParticleSystem *system)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html

    Parameters
    ----------

    system : Optional[QQuick3DParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleSpriteParticle::handleSystemChanged(
    #      QQuick3DParticleSystem *system)
    ritual = (
        'ritual_ZN30QQuick3DParticleSpriteParticle19handleSystemChangedEP22'
        'QQuick3DParticleSystem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QQuick3DParticleSpriteParticle19handleSystemChang'
          'edEP22QQuick3DParticleSystem')
    self.uglySide.call(ritual, self._addressOf(system))

  def updateNodes(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::updateNodes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#updateNodes
    """
    #  void QQuick3DParticleSpriteParticle::updateNodes()
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle11updateNodesEv',
    )

  def deleteNodes(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::deleteNodes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#deleteNodes
    """
    #  void QQuick3DParticleSpriteParticle::deleteNodes()
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle11deleteNodesEv',
    )

  def markNodesDirty(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::markNodesDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html#markNodesDirty
    """
    #  void QQuick3DParticleSpriteParticle::markNodesDirty()
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle14markNodesDirtyEv',
    )

  def updateNodeLayers(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::updateNodeLayers()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html
    """
    #  void QQuick3DParticleSpriteParticle::updateNodeLayers()
    ritual = 'ritual_ZN30QQuick3DParticleSpriteParticle16updateNodeLayersEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QQuick3DParticleSpriteParticle16updateNodeLayersE'
          'v')
    self.uglySide.call(ritual)

  @overload(ParticleUpdateNode, QSSGRenderGraphObject)
  @overload(ParticleUpdateNode, NoneType)
  @overload(NoneType, QSSGRenderGraphObject)
  @overload(NoneType, NoneType)
  def updateParticleBuffer(
      self,
      updateNode: Optional[ParticleUpdateNode],
      node: Optional[QSSGRenderGraphObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleSpriteParticle::updateParticleBuffer(ParticleUpdateNode
    *updateNode, QSSGRenderGraphObject *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html

    Parameters
    ----------

    updateNode : Optional[ParticleUpdateNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    node : Optional[QSSGRenderGraphObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleSpriteParticle::updateParticleBuffer(
    #      ParticleUpdateNode *updateNode, QSSGRenderGraphObject *node)
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle20updateParticleBufferEPN'
        'S_18ParticleUpdateNodeEP21QSSGRenderGraphObject',
        self._addressOf(updateNode), self._addressOf(node),
    )

  @overload(ParticleUpdateNode, QSSGRenderGraphObject)
  @overload(ParticleUpdateNode, NoneType)
  @overload(NoneType, QSSGRenderGraphObject)
  @overload(NoneType, NoneType)
  def updateAnimatedParticleBuffer(
      self,
      updateNode: Optional[ParticleUpdateNode],
      node: Optional[QSSGRenderGraphObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleSpriteParticle::updateAnimatedParticleBuffer(
    ParticleUpdateNode *updateNode, QSSGRenderGraphObject *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html

    Parameters
    ----------

    updateNode : Optional[ParticleUpdateNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    node : Optional[QSSGRenderGraphObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleSpriteParticle::updateAnimatedParticleBuffer(
    #      ParticleUpdateNode *updateNode, QSSGRenderGraphObject *node)
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle28updateAnimatedParticleB'
        'ufferEPNS_18ParticleUpdateNodeEP21QSSGRenderGraphObject',
        self._addressOf(updateNode), self._addressOf(node),
    )

  @overload(QQuick3DSceneManager)
  @overload(NoneType)
  def updateSceneManager(
      self,
      window: Optional[QQuick3DSceneManager],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleSpriteParticle::updateSceneManager(QQuick3DSceneManager
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html

    Parameters
    ----------

    window : Optional[QQuick3DSceneManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleSpriteParticle::updateSceneManager(
    #      QQuick3DSceneManager *window)
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle18updateSceneManagerEP20Q'
        'Quick3DSceneManager',
        self._addressOf(window),
    )

  def updateFeatureLevel(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleSpriteParticle::updateFeatureLevel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlespriteparticle.html
    """
    #  void QQuick3DParticleSpriteParticle::updateFeatureLevel()
    self.uglySide.call(
        'ritual_ZN30QQuick3DParticleSpriteParticle18updateFeatureLevelEv',
    )

  @staticmethod
  def lights(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuick3DAbstractLight>
    QQuick3DParticleSpriteParticle::lights()': gives a type Python has no way
    to take yet.
    """
    raise NotImplementedError(
        "'QQuick3DParticleSpriteParticle.lights' has no cute function yet. "
        "Qt's 'QQmlListProperty<QQuick3DAbstractLight> "
        "QQuick3DParticleSpriteParticle::lights()': gives a type Python has "
        "no way to take yet.")
