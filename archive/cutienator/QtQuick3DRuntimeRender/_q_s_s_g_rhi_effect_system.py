"""
QSSGRhiEffectSystem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhieffectsystem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRhiEffectSystem to be private: it declares the class in a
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
from ..QtCore import QHash, QSet
from ..QtGui import QRhiTexture
from ..QtQuick3DUtils import QSSGRenderTextureFormat

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QSize
  from . import QSSGAllocateBuffer, QSSGApplyInstanceValue, QSSGApplyValue
  from . import QSSGBindShader, QSSGProgramGenerator
  from . import QSSGRenderContextInterface, QSSGRenderEffect, QSSGRenderLayer
  from . import QSSGRhiSamplerDescription, QSSGRhiShaderPipeline
  from . import QSSGShaderCache, QSSGShaderLibraryManager
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QSSGAllocateBuffer = WAIT['QSSGAllocateBuffer']
  QSSGApplyInstanceValue = WAIT['QSSGApplyInstanceValue']
  QSSGApplyValue = WAIT['QSSGApplyValue']
  QSSGBindShader = WAIT['QSSGBindShader']
  QSSGProgramGenerator = WAIT['QSSGProgramGenerator']
  QSSGRenderContextInterface = WAIT['QSSGRenderContextInterface']
  QSSGRenderEffect = WAIT['QSSGRenderEffect']
  QSSGRenderLayer = WAIT['QSSGRenderLayer']
  QSSGRhiSamplerDescription = WAIT['QSSGRhiSamplerDescription']
  QSSGShaderCache = WAIT['QSSGShaderCache']
  QSSGShaderLibraryManager = WAIT['QSSGShaderLibraryManager']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRhiEffectSystem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRhiEffectSystem: a plain Python object standing
  in front of one C++ QSSGRhiEffectSystem.

  C++ hands a QSSGRhiEffectSystem around as a copy, so every C++
  QSSGRhiEffectSystem behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGRhiEffectSystem that has a ritual and that
  Python can call so far, 17 names in all: 'setup', 'process',
  'overriddenOutputFormat', 'buildShaderForEffect', 'releaseResources',
  'doRenderEffect', 'allocateBufferCmd', 'applyInstanceValueCmd',
  'applyValueCmd', 'bindShaderCmd', 'renderCmd', 'addCommonEffectUniforms',
  'addTextureToShaderPipeline', 'findTexture', 'getTexture',
  'releaseTexture', 'releaseTextures'. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QSSGRhiEffectSystem that Python
  can read are attributes, 11 in all: 'm_outSize', 'm_sgContext',
  'm_depthTexture', 'm_normalTexture', 'm_motionVectorTexture',
  'm_cameraClipRange', 'm_currentUbufIndex', 'm_currentShaderPipeline',
  'm_currentUBufData', 'm_currentTextures', 'm_pendingClears'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRhiEffectSystem::~QSSGRhiEffectSystem()': the destructor:
    Python removes its C++ QSSGRhiEffectSystem by it, and has no other use
    for it.
  - Qt's 'writes the data member std::shared_ptr<QSSGRenderContextInterface>
    QSSGRhiEffectSystem::m_sgContext': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member char *
    QSSGRhiEffectSystem::m_currentUBufData': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QSSGRhiEffectSystem is created at the first use, not by
    'QSSGRhiEffectSystem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRhiEffectSystem back gives a copy the ritual made
    for Python, in a new cute QSSGRhiEffectSystem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSSGRenderEffect)
  @overload(NoneType)
  def overriddenOutputFormat(
      inEffect: Optional[QSSGRenderEffect],
  ) -> QSSGRenderTextureFormat.Format:
    """
    Calls Qt's 'QSSGRenderTextureFormat::Format
    QSSGRhiEffectSystem::overriddenOutputFormat(const QSSGRenderEffect
    *inEffect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhieffectsystem.html#overriddenOutputFormat

    Parameters
    ----------

    inEffect : Optional[QSSGRenderEffect]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QSSGRenderTextureFormat.Format
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderTextureFormat.Format(number)' gives.
    """
    #  QSSGRenderTextureFormat::Format
    #      QSSGRhiEffectSystem::overriddenOutputFormat(const QSSGRenderEffect
    #      *inEffect)
    return QSSGRenderTextureFormat.Format(Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRhiEffectSystem22overriddenOutputFormatEPK16QSSGRen'
        'derEffect',
        CuteMixin._addressOf(inEffect),
    ))

  @staticmethod
  @overload(
      QSSGBindShader, QSSGProgramGenerator, QSSGShaderLibraryManager,
      QSSGShaderCache, bool, int,
  )
  def buildShaderForEffect(
      inCmd: QSSGBindShader,
      generator: QSSGProgramGenerator,
      shaderLib: QSSGShaderLibraryManager,
      shaderCache: QSSGShaderCache,
      isYUpInFramebuffer: bool,
      viewCount: int,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGRhiEffectSystem::buildShaderForEffect(const QSSGBindShader &inCmd,
    QSSGProgramGenerator &generator, QSSGShaderLibraryManager &shaderLib,
    QSSGShaderCache &shaderCache, bool isYUpInFramebuffer, int viewCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhieffectsystem.html#buildShaderForEffect

    Parameters
    ----------

    inCmd : QSSGBindShader
      Passed on as a value: Qt reads the C++ QSSGBindShader, which stays
      Python's own.

    generator : QSSGProgramGenerator
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    shaderLib : QSSGShaderLibraryManager
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    shaderCache : QSSGShaderCache
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    isYUpInFramebuffer : bool
      Passed on as it is.

    viewCount : int
      Passed on as it is.

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGRhiEffectSystem::buildShaderForEffect(const QSSGBindShader
    #      &inCmd, QSSGProgramGenerator &generator, QSSGShaderLibraryManager
    #      &shaderLib, QSSGShaderCache &shaderCache, bool isYUpInFramebuffer,
    #      int viewCount)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRhiEffectSystem20buildShaderForEffectERK14QSSGBindS'
        'haderR20QSSGProgramGeneratorR24QSSGShaderLibraryManagerR15QSSGShad'
        'erCachebi',
        CuteMixin._valueOf(inCmd), CuteMixin._addressOf(generator),
        CuteMixin._addressOf(shaderLib), CuteMixin._addressOf(shaderCache),
        isYUpInFramebuffer, viewCount,
    )
    from . import QSSGRhiShaderPipeline
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGRhiEffectSystem__ssp_QSSGRhiShaderPipeline')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRhiEffectSystem'

  #  Qt's '~QSSGRhiEffectSystem()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGRhiEffectSystem behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QSSGRhiEffectSystemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRhiEffectSystem, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_outSize = Field()
  m_sgContext = Field()
  m_depthTexture = Field()
  m_normalTexture = Field()
  m_motionVectorTexture = Field()
  m_cameraClipRange = Field()
  m_currentUbufIndex = Field()
  m_currentShaderPipeline = Field()
  m_currentUBufData = Field()
  m_currentTextures = Field()
  m_pendingClears = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_outSize.GET
  def _getM_outSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QSSGRhiEffectSystem::m_outSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGRhiEffectSystem. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize QSSGRhiEffectSystem::m_outSize
    address = self.uglySide.call(
        'ritual_get_19QSSGRhiEffectSystem9m_outSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_sgContext.GET
  def _getM_sgContext(self) -> Optional[QSSGRenderContextInterface]:
    """
    Reads Qt's data member 'std::shared_ptr<QSSGRenderContextInterface>
    QSSGRhiEffectSystem::m_sgContext'.
    """
    #  reads the data member std::shared_ptr<QSSGRenderContextInterface>
    #      QSSGRhiEffectSystem::m_sgContext
    address = self.uglySide.call(
        'ritual_get_19QSSGRhiEffectSystem11m_sgContext',
    )
    from . import QSSGRenderContextInterface
    return QSSGRenderContextInterface._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGRhiEffectSystem__ssp_QSSGRenderContextInterface')

  @m_depthTexture.GET
  def _getM_depthTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QSSGRhiEffectSystem::m_depthTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QSSGRhiEffectSystem::m_depthTexture
    address = self.uglySide.call(
        'ritual_get_19QSSGRhiEffectSystem14m_depthTexture',
    )
    return QRhiTexture._cuteAt(address)

  @m_normalTexture.GET
  def _getM_normalTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QSSGRhiEffectSystem::m_normalTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QSSGRhiEffectSystem::m_normalTexture
    address = self.uglySide.call(
        'ritual_get_19QSSGRhiEffectSystem15m_normalTexture',
    )
    return QRhiTexture._cuteAt(address)

  @m_motionVectorTexture.GET
  def _getM_motionVectorTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QSSGRhiEffectSystem::m_motionVectorTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QSSGRhiEffectSystem::m_motionVectorTexture
    address = self.uglySide.call(
        'ritual_get_19QSSGRhiEffectSystem21m_motionVectorTexture',
    )
    return QRhiTexture._cuteAt(address)

  @m_cameraClipRange.GET
  def _getM_cameraClipRange(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D QSSGRhiEffectSystem::m_cameraClipRange'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRhiEffectSystem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector2D QSSGRhiEffectSystem::m_cameraClipRange
    address = self.uglySide.call(
        'ritual_get_19QSSGRhiEffectSystem17m_cameraClipRange',
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  @m_currentUbufIndex.GET
  def _getM_currentUbufIndex(self) -> int:
    """
    Reads Qt's data member 'int QSSGRhiEffectSystem::m_currentUbufIndex'.
    """
    #  reads the data member int QSSGRhiEffectSystem::m_currentUbufIndex
    return self.uglySide.call(
        'ritual_get_19QSSGRhiEffectSystem18m_currentUbufIndex',
    )

  @m_currentShaderPipeline.GET
  def _getM_currentShaderPipeline(self) -> Optional[QSSGRhiShaderPipeline]:
    """
    Reads Qt's data member 'QSSGRhiShaderPipeline *
    QSSGRhiEffectSystem::m_currentShaderPipeline'.
    """
    #  reads the data member QSSGRhiShaderPipeline *
    #      QSSGRhiEffectSystem::m_currentShaderPipeline
    address = self.uglySide.call(
        'ritual_get_19QSSGRhiEffectSystem23m_currentShaderPipeline',
    )
    from . import QSSGRhiShaderPipeline
    return QSSGRhiShaderPipeline._cuteAt(address)

  @m_currentUBufData.GET
  def _getM_currentUBufData(self) -> Optional[int]:
    """
    Reads Qt's data member 'char * QSSGRhiEffectSystem::m_currentUBufData'.
    """
    #  reads the data member char * QSSGRhiEffectSystem::m_currentUBufData
    return self.uglySide.call(
        'ritual_get_19QSSGRhiEffectSystem17m_currentUBufData',
    )

  @m_currentTextures.GET
  def _getM_currentTextures(self) -> QHash[QByteArray, QSSGRhiTexture]:
    """
    Reads Qt's data member 'QHash<QByteArray, QSSGRhiTexture>
    QSSGRhiEffectSystem::m_currentTextures' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGRhiEffectSystem. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QByteArray, QSSGRhiTexture>
    #      QSSGRhiEffectSystem::m_currentTextures
    address = self.uglySide.call(
        'ritual_get_19QSSGRhiEffectSystem17m_currentTextures',
    )
    from . import QSSGRhiTexture
    return QHash[QByteArray, QSSGRhiTexture]._cuteInside(address, self)

  @m_pendingClears.GET
  def _getM_pendingClears(self) -> QSet[QRhiTextureRenderTarget]:
    """
    Reads Qt's data member 'QSet<QRhiTextureRenderTarget *>
    QSSGRhiEffectSystem::m_pendingClears' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGRhiEffectSystem. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QRhiTextureRenderTarget *>
    #      QSSGRhiEffectSystem::m_pendingClears
    address = self.uglySide.call(
        'ritual_get_19QSSGRhiEffectSystem15m_pendingClears',
    )
    from ..QtGui import QRhiTextureRenderTarget
    return QSet[QRhiTextureRenderTarget]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_outSize.SET
  def _setM_outSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QSSGRhiEffectSystem::m_outSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_outSize', value, QSize)
    #  writes the data member QSize QSSGRhiEffectSystem::m_outSize
    self.uglySide.call(
        'ritual_set_19QSSGRhiEffectSystem9m_outSize', self._valueOf(value),
    )

  @m_depthTexture.SET
  def _setM_depthTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSSGRhiEffectSystem::m_depthTexture'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_depthTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QSSGRhiEffectSystem::m_depthTexture
    self.uglySide.call(
        'ritual_set_19QSSGRhiEffectSystem14m_depthTexture',
        self._addressOf(value),
    )

  @m_normalTexture.SET
  def _setM_normalTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSSGRhiEffectSystem::m_normalTexture'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_normalTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QSSGRhiEffectSystem::m_normalTexture
    self.uglySide.call(
        'ritual_set_19QSSGRhiEffectSystem15m_normalTexture',
        self._addressOf(value),
    )

  @m_motionVectorTexture.SET
  def _setM_motionVectorTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSSGRhiEffectSystem::m_motionVectorTexture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException(
          'm_motionVectorTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QSSGRhiEffectSystem::m_motionVectorTexture
    self.uglySide.call(
        'ritual_set_19QSSGRhiEffectSystem21m_motionVectorTexture',
        self._addressOf(value),
    )

  @m_cameraClipRange.SET
  def _setM_cameraClipRange(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D
    QSSGRhiEffectSystem::m_cameraClipRange'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('m_cameraClipRange', value, QVector2D)
    #  writes the data member QVector2D
    #      QSSGRhiEffectSystem::m_cameraClipRange
    self.uglySide.call(
        'ritual_set_19QSSGRhiEffectSystem17m_cameraClipRange',
        self._valueOf(value),
    )

  @m_currentUbufIndex.SET
  def _setM_currentUbufIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRhiEffectSystem::m_currentUbufIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currentUbufIndex', value, int)
    #  writes the data member int QSSGRhiEffectSystem::m_currentUbufIndex
    self.uglySide.call(
        'ritual_set_19QSSGRhiEffectSystem18m_currentUbufIndex', value,
    )

  @m_currentShaderPipeline.SET
  def _setM_currentShaderPipeline(
      self,
      value: QSSGRhiShaderPipeline,
  ) -> None:
    """
    Writes Qt's data member 'QSSGRhiShaderPipeline *
    QSSGRhiEffectSystem::m_currentShaderPipeline'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSSGRhiShaderPipeline
    if not isinstance(value, (QSSGRhiShaderPipeline, NoneType)):
      raise TypeException(
          'm_currentShaderPipeline', value, QSSGRhiShaderPipeline, NoneType)
    #  writes the data member QSSGRhiShaderPipeline *
    #      QSSGRhiEffectSystem::m_currentShaderPipeline
    self.uglySide.call(
        'ritual_set_19QSSGRhiEffectSystem23m_currentShaderPipeline',
        self._addressOf(value),
    )

  @m_currentTextures.SET
  def _setM_currentTextures(
      self,
      value: QHash[QByteArray, QSSGRhiTexture],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QByteArray, QSSGRhiTexture>
    QSSGRhiEffectSystem::m_currentTextures'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRhiTexture
    if isinstance(value, (list, tuple)):
      value = QHash[QByteArray, QSSGRhiTexture](value)
    if not isinstance(value, QHash[QByteArray, QSSGRhiTexture]):
      raise TypeException(
          'm_currentTextures', value, QHash[QByteArray, QSSGRhiTexture])
    #  writes the data member QHash<QByteArray, QSSGRhiTexture>
    #      QSSGRhiEffectSystem::m_currentTextures
    self.uglySide.call(
        'ritual_set_19QSSGRhiEffectSystem17m_currentTextures',
        self._valueOf(value),
    )

  @m_pendingClears.SET
  def _setM_pendingClears(
      self,
      value: QSet[QRhiTextureRenderTarget],
  ) -> None:
    """
    Writes Qt's data member 'QSet<QRhiTextureRenderTarget *>
    QSSGRhiEffectSystem::m_pendingClears'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTextureRenderTarget
    if isinstance(value, (list, tuple)):
      value = QSet[QRhiTextureRenderTarget](value)
    if not isinstance(value, QSet[QRhiTextureRenderTarget]):
      raise TypeException(
          'm_pendingClears', value, QSet[QRhiTextureRenderTarget])
    #  writes the data member QSet<QRhiTextureRenderTarget *>
    #      QSSGRhiEffectSystem::m_pendingClears
    self.uglySide.call(
        'ritual_set_19QSSGRhiEffectSystem15m_pendingClears',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRhiEffectSystem:
    """
    Gives a new QSSGRhiEffectSystem made by Qt's copy constructor: a C++
    QSSGRhiEffectSystem of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGRhiEffectSystem(self)

  def __deepcopy__(self, memo: dict) -> QSSGRhiEffectSystem:
    """As '__copy__': C++ copies a QSSGRhiEffectSystem whole."""
    return QSSGRhiEffectSystem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSSGRenderContextInterface)
  @overload(NoneType)
  def __init__(
      self,
      sgContext: Optional[QSSGRenderContextInterface],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiEffectSystem::QSSGRhiEffectSystem(const
    std::shared_ptr<QSSGRenderContextInterface> &sgContext)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhieffectsystem.html#QSSGRhiEffectSystem

    Parameters
    ----------

    sgContext : Optional[QSSGRenderContextInterface]
      Passed on as a std::shared_ptr<QSSGRenderContextInterface> Qt shares
      the object by: the one the object holds, or, for an object Python owned
      alone, a first one, which takes the object over. None is passed on as
      no object.
    """
    #  QSSGRhiEffectSystem::QSSGRhiEffectSystem(const
    #      std::shared_ptr<QSSGRenderContextInterface> &sgContext)
    self._noteCreation(QSSGRhiEffectSystem, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRhiEffectSystemC1ERKSt10shared_ptrI26QSSGRenderCont'
        'extInterfaceE',
        self._sharedOf(sgContext, 'QtQuick3DRuntimeRender',
        'QSSGRhiEffectSystem__ssp_QSSGRenderContextInterface'),
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRhiEffectSystem) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiEffectSystem::QSSGRhiEffectSystem(const QSSGRhiEffectSystem
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhieffectsystem.html#QSSGRhiEffectSystem

    Parameters
    ----------

    other : QSSGRhiEffectSystem
      Passed on as a value: Qt reads the C++ QSSGRhiEffectSystem, which stays
      Python's own.
    """
    #  QSSGRhiEffectSystem::QSSGRhiEffectSystem(const QSSGRhiEffectSystem
    #      &other)
    self._noteCreation(QSSGRhiEffectSystem, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN19QSSGRhiEffectSystemC1ERKS_',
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

  @overload(QSize)
  def setup(self, outputSize: QSize) -> None:
    """
    Calls Qt's 'void QSSGRhiEffectSystem::setup(QSize outputSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrhieffectsystem.html#setup

    Parameters
    ----------

    outputSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QSSGRhiEffectSystem::setup(QSize outputSize)
    self.uglySide.call(
        'ritual_ZN19QSSGRhiEffectSystem5setupE5QSize',
        self._valueOf(outputSize),
    )

  @overload(
      QSSGRenderLayer, QRhiTexture, QRhiTexture, QRhiTexture, QRhiTexture,
  )
  @overload(QSSGRenderLayer, QRhiTexture, QRhiTexture, QRhiTexture, NoneType)
  @overload(QSSGRenderLayer, QRhiTexture, QRhiTexture, NoneType, QRhiTexture)
  @overload(QSSGRenderLayer, QRhiTexture, QRhiTexture, NoneType, NoneType)
  @overload(QSSGRenderLayer, QRhiTexture, NoneType, QRhiTexture, QRhiTexture)
  @overload(QSSGRenderLayer, QRhiTexture, NoneType, QRhiTexture, NoneType)
  @overload(QSSGRenderLayer, QRhiTexture, NoneType, NoneType, QRhiTexture)
  @overload(QSSGRenderLayer, QRhiTexture, NoneType, NoneType, NoneType)
  @overload(QSSGRenderLayer, NoneType, QRhiTexture, QRhiTexture, QRhiTexture)
  @overload(QSSGRenderLayer, NoneType, QRhiTexture, QRhiTexture, NoneType)
  @overload(QSSGRenderLayer, NoneType, QRhiTexture, NoneType, QRhiTexture)
  @overload(QSSGRenderLayer, NoneType, QRhiTexture, NoneType, NoneType)
  @overload(QSSGRenderLayer, NoneType, NoneType, QRhiTexture, QRhiTexture)
  @overload(QSSGRenderLayer, NoneType, NoneType, QRhiTexture, NoneType)
  @overload(QSSGRenderLayer, NoneType, NoneType, NoneType, QRhiTexture)
  @overload(QSSGRenderLayer, NoneType, NoneType, NoneType, NoneType)
  def process(
      self,
      layer: QSSGRenderLayer,
      inTexture: Optional[QRhiTexture],
      inDepthTexture: Optional[QRhiTexture],
      inNormalTexture: Optional[QRhiTexture],
      inMotionVectorTexture: Optional[QRhiTexture],
  ) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QSSGRhiEffectSystem::process(const
    QSSGRenderLayer &layer, QRhiTexture *inTexture, QRhiTexture
    *inDepthTexture, QRhiTexture *inNormalTexture, QRhiTexture
    *inMotionVectorTexture)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrhieffectsystem.html#process

    Parameters
    ----------

    layer : QSSGRenderLayer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inTexture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    inDepthTexture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    inNormalTexture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    inMotionVectorTexture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QSSGRhiEffectSystem::process(const QSSGRenderLayer
    #      &layer, QRhiTexture *inTexture, QRhiTexture *inDepthTexture,
    #      QRhiTexture *inNormalTexture, QRhiTexture *inMotionVectorTexture)
    address = self.uglySide.call(
        'ritual_ZN19QSSGRhiEffectSystem7processERK15QSSGRenderLayerP11QRhiT'
        'extureS4_S4_S4_',
        self._addressOf(layer), self._addressOf(inTexture),
        self._addressOf(inDepthTexture), self._addressOf(inNormalTexture),
        self._addressOf(inMotionVectorTexture),
    )
    return QRhiTexture._cuteAt(address)

  def releaseResources(self) -> None:
    """
    Calls Qt's 'void QSSGRhiEffectSystem::releaseResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhieffectsystem.html#releaseResources
    """
    #  void QSSGRhiEffectSystem::releaseResources()
    self.uglySide.call('ritual_ZN19QSSGRhiEffectSystem16releaseResourcesEv')

  @overload(QSSGRenderEffect, int, int)
  @overload(QSSGRenderEffect, NoneType, int)
  @overload(NoneType, int, int)
  @overload(NoneType, NoneType, int)
  def doRenderEffect(
      self,
      inEffect: Optional[QSSGRenderEffect],
      inTexture: Optional[int],
      viewCount: int,
  ) -> Optional[int]:
    """
    Calls Qt's 'QSSGRhiEffectTexture
    *QSSGRhiEffectSystem::doRenderEffect(const QSSGRenderEffect *inEffect,
    QSSGRhiEffectTexture *inTexture, quint8 viewCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhieffectsystem.html#doRenderEffect

    Parameters
    ----------

    inEffect : Optional[QSSGRenderEffect]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    inTexture : Optional[int]
      The address of a 'QSSGRhiEffectTexture', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address.

    viewCount : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QSSGRhiEffectTexture *', as a number; None
      when Qt gave back no address.
    """
    #  QSSGRhiEffectTexture *QSSGRhiEffectSystem::doRenderEffect(const
    #      QSSGRenderEffect *inEffect, QSSGRhiEffectTexture *inTexture,
    #      quint8 viewCount)
    return self.uglySide.call(
        'ritual_ZN19QSSGRhiEffectSystem14doRenderEffectEPK16QSSGRenderEffec'
        'tP20QSSGRhiEffectTextureh',
        self._addressOf(inEffect), inTexture, viewCount,
    )

  @overload(QSSGAllocateBuffer, int, QSSGRenderEffect, int)
  @overload(QSSGAllocateBuffer, int, NoneType, int)
  @overload(QSSGAllocateBuffer, NoneType, QSSGRenderEffect, int)
  @overload(QSSGAllocateBuffer, NoneType, NoneType, int)
  @overload(NoneType, int, QSSGRenderEffect, int)
  @overload(NoneType, int, NoneType, int)
  @overload(NoneType, NoneType, QSSGRenderEffect, int)
  @overload(NoneType, NoneType, NoneType, int)
  def allocateBufferCmd(
      self,
      inCmd: Optional[QSSGAllocateBuffer],
      inTexture: Optional[int],
      inEffect: Optional[QSSGRenderEffect],
      viewCount: int,
  ) -> None:
    """
    Calls Qt's 'void QSSGRhiEffectSystem::allocateBufferCmd(const
    QSSGAllocateBuffer *inCmd, QSSGRhiEffectTexture *inTexture, const
    QSSGRenderEffect *inEffect, quint8 viewCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhieffectsystem.html#allocateBufferCmd

    Parameters
    ----------

    inCmd : Optional[QSSGAllocateBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    inTexture : Optional[int]
      The address of a 'QSSGRhiEffectTexture', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address.

    inEffect : Optional[QSSGRenderEffect]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    viewCount : int
      Passed on as it is.
    """
    #  void QSSGRhiEffectSystem::allocateBufferCmd(const QSSGAllocateBuffer
    #      *inCmd, QSSGRhiEffectTexture *inTexture, const QSSGRenderEffect
    #      *inEffect, quint8 viewCount)
    self.uglySide.call(
        'ritual_ZN19QSSGRhiEffectSystem17allocateBufferCmdEPK18QSSGAllocate'
        'BufferP20QSSGRhiEffectTexturePK16QSSGRenderEffecth',
        self._addressOf(inCmd), inTexture, self._addressOf(inEffect),
        viewCount,
    )

  @overload(QSSGApplyInstanceValue, QSSGRenderEffect)
  @overload(QSSGApplyInstanceValue, NoneType)
  @overload(NoneType, QSSGRenderEffect)
  @overload(NoneType, NoneType)
  def applyInstanceValueCmd(
      self,
      inCmd: Optional[QSSGApplyInstanceValue],
      inEffect: Optional[QSSGRenderEffect],
  ) -> None:
    """
    Calls Qt's 'void QSSGRhiEffectSystem::applyInstanceValueCmd(const
    QSSGApplyInstanceValue *inCmd, const QSSGRenderEffect *inEffect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhieffectsystem.html#applyInstanceValueCmd

    Parameters
    ----------

    inCmd : Optional[QSSGApplyInstanceValue]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    inEffect : Optional[QSSGRenderEffect]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiEffectSystem::applyInstanceValueCmd(const
    #      QSSGApplyInstanceValue *inCmd, const QSSGRenderEffect *inEffect)
    self.uglySide.call(
        'ritual_ZN19QSSGRhiEffectSystem21applyInstanceValueCmdEPK22QSSGAppl'
        'yInstanceValuePK16QSSGRenderEffect',
        self._addressOf(inCmd), self._addressOf(inEffect),
    )

  @overload(QSSGApplyValue, QSSGRenderEffect)
  @overload(QSSGApplyValue, NoneType)
  @overload(NoneType, QSSGRenderEffect)
  @overload(NoneType, NoneType)
  def applyValueCmd(
      self,
      inCmd: Optional[QSSGApplyValue],
      inEffect: Optional[QSSGRenderEffect],
  ) -> None:
    """
    Calls Qt's 'void QSSGRhiEffectSystem::applyValueCmd(const QSSGApplyValue
    *inCmd, const QSSGRenderEffect *inEffect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhieffectsystem.html#applyValueCmd

    Parameters
    ----------

    inCmd : Optional[QSSGApplyValue]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    inEffect : Optional[QSSGRenderEffect]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiEffectSystem::applyValueCmd(const QSSGApplyValue *inCmd,
    #      const QSSGRenderEffect *inEffect)
    self.uglySide.call(
        'ritual_ZN19QSSGRhiEffectSystem13applyValueCmdEPK14QSSGApplyValuePK'
        '16QSSGRenderEffect',
        self._addressOf(inCmd), self._addressOf(inEffect),
    )

  @overload(QSSGBindShader, QSSGRenderEffect, int)
  @overload(QSSGBindShader, NoneType, int)
  @overload(NoneType, QSSGRenderEffect, int)
  @overload(NoneType, NoneType, int)
  def bindShaderCmd(
      self,
      inCmd: Optional[QSSGBindShader],
      inEffect: Optional[QSSGRenderEffect],
      viewCount: int,
  ) -> None:
    """
    Calls Qt's 'void QSSGRhiEffectSystem::bindShaderCmd(const QSSGBindShader
    *inCmd, const QSSGRenderEffect *inEffect, quint8 viewCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhieffectsystem.html#bindShaderCmd

    Parameters
    ----------

    inCmd : Optional[QSSGBindShader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    inEffect : Optional[QSSGRenderEffect]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    viewCount : int
      Passed on as it is.
    """
    #  void QSSGRhiEffectSystem::bindShaderCmd(const QSSGBindShader *inCmd,
    #      const QSSGRenderEffect *inEffect, quint8 viewCount)
    self.uglySide.call(
        'ritual_ZN19QSSGRhiEffectSystem13bindShaderCmdEPK14QSSGBindShaderPK'
        '16QSSGRenderEffecth',
        self._addressOf(inCmd), self._addressOf(inEffect), viewCount,
    )

  @overload(QSSGRenderEffect, int, int, int)
  @overload(QSSGRenderEffect, int, NoneType, int)
  @overload(QSSGRenderEffect, NoneType, int, int)
  @overload(QSSGRenderEffect, NoneType, NoneType, int)
  @overload(NoneType, int, int, int)
  @overload(NoneType, int, NoneType, int)
  @overload(NoneType, NoneType, int, int)
  @overload(NoneType, NoneType, NoneType, int)
  def renderCmd(
      self,
      inEffect: Optional[QSSGRenderEffect],
      inTexture: Optional[int],
      target: Optional[int],
      viewCount: int,
  ) -> None:
    """
    Calls Qt's 'void QSSGRhiEffectSystem::renderCmd(const QSSGRenderEffect
    *inEffect, QSSGRhiEffectTexture *inTexture, QSSGRhiEffectTexture *target,
    quint8 viewCount)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrhieffectsystem.html#renderCmd

    Parameters
    ----------

    inEffect : Optional[QSSGRenderEffect]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    inTexture : Optional[int]
      The address of a 'QSSGRhiEffectTexture', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address.

    target : Optional[int]
      The address of a 'QSSGRhiEffectTexture', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address.

    viewCount : int
      Passed on as it is.
    """
    #  void QSSGRhiEffectSystem::renderCmd(const QSSGRenderEffect *inEffect,
    #      QSSGRhiEffectTexture *inTexture, QSSGRhiEffectTexture *target,
    #      quint8 viewCount)
    self.uglySide.call(
        'ritual_ZN19QSSGRhiEffectSystem9renderCmdEPK16QSSGRenderEffectP20QS'
        'SGRhiEffectTextureS4_h',
        self._addressOf(inEffect), inTexture, target, viewCount,
    )

  @overload(QSSGRenderEffect, QSize, QSize, int)
  @overload(NoneType, QSize, QSize, int)
  def addCommonEffectUniforms(
      self,
      inEffect: Optional[QSSGRenderEffect],
      inputSize: QSize,
      outputSize: QSize,
      viewCount: int,
  ) -> None:
    """
    Calls Qt's 'void QSSGRhiEffectSystem::addCommonEffectUniforms(const
    QSSGRenderEffect *inEffect, const QSize &inputSize, const QSize
    &outputSize, quint8 viewCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhieffectsystem.html#addCommonEffectUniforms

    Parameters
    ----------

    inEffect : Optional[QSSGRenderEffect]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    inputSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    outputSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    viewCount : int
      Passed on as it is.
    """
    #  void QSSGRhiEffectSystem::addCommonEffectUniforms(const
    #      QSSGRenderEffect *inEffect, const QSize &inputSize, const QSize
    #      &outputSize, quint8 viewCount)
    self.uglySide.call(
        'ritual_ZN19QSSGRhiEffectSystem23addCommonEffectUniformsEPK16QSSGRe'
        'nderEffectRK5QSizeS5_h',
        self._addressOf(inEffect), self._valueOf(inputSize),
        self._valueOf(outputSize), viewCount,
    )

  @overload(QByteArray, QRhiTexture, QSSGRhiSamplerDescription)
  @overload(QByteArray, NoneType, QSSGRhiSamplerDescription)
  def addTextureToShaderPipeline(
      self,
      name: QByteArray,
      texture: Optional[QRhiTexture],
      samplerDesc: QSSGRhiSamplerDescription,
  ) -> None:
    """
    Calls Qt's 'void QSSGRhiEffectSystem::addTextureToShaderPipeline(const
    QByteArray &name, QRhiTexture *texture, const QSSGRhiSamplerDescription
    &samplerDesc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhieffectsystem.html

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    samplerDesc : QSSGRhiSamplerDescription
      Passed on as a value: Qt reads the C++ QSSGRhiSamplerDescription, which
      stays Python's own.
    """
    #  void QSSGRhiEffectSystem::addTextureToShaderPipeline(const QByteArray
    #      &name, QRhiTexture *texture, const QSSGRhiSamplerDescription
    #      &samplerDesc)
    self.uglySide.call(
        'ritual_ZN19QSSGRhiEffectSystem26addTextureToShaderPipelineERK10QBy'
        'teArrayP11QRhiTextureRK25QSSGRhiSamplerDescription',
        self._valueOf(name), self._addressOf(texture),
        self._valueOf(samplerDesc),
    )

  @overload(QByteArray)
  def findTexture(self, bufferName: QByteArray) -> Optional[int]:
    """
    Calls Qt's 'QSSGRhiEffectTexture *QSSGRhiEffectSystem::findTexture(const
    QByteArray &bufferName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhieffectsystem.html#findTexture

    Parameters
    ----------

    bufferName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QSSGRhiEffectTexture *', as a number; None
      when Qt gave back no address.
    """
    #  QSSGRhiEffectTexture *QSSGRhiEffectSystem::findTexture(const
    #      QByteArray &bufferName)
    return self.uglySide.call(
        'ritual_ZN19QSSGRhiEffectSystem11findTextureERK10QByteArray',
        self._valueOf(bufferName),
    )

  @overload(
      QByteArray, QSize, QRhiTexture.Format, bool, QSSGRenderEffect, int,
  )
  @overload(QByteArray, QSize, QRhiTexture.Format, bool, NoneType, int)
  def getTexture(
      self,
      bufferName: QByteArray,
      size: QSize,
      format: QRhiTexture.Format,
      isFinalOutput: bool,
      inEffect: Optional[QSSGRenderEffect],
      viewCount: int,
  ) -> Optional[int]:
    """
    Calls Qt's 'QSSGRhiEffectTexture *QSSGRhiEffectSystem::getTexture(const
    QByteArray &bufferName, const QSize &size, QRhiTexture::Format format,
    bool isFinalOutput, const QSSGRenderEffect *inEffect, quint8 viewCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhieffectsystem.html#getTexture

    Parameters
    ----------

    bufferName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    format : QRhiTexture.Format
      Passed on as its number.

    isFinalOutput : bool
      Passed on as it is.

    inEffect : Optional[QSSGRenderEffect]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    viewCount : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QSSGRhiEffectTexture *', as a number; None
      when Qt gave back no address.
    """
    #  QSSGRhiEffectTexture *QSSGRhiEffectSystem::getTexture(const QByteArray
    #      &bufferName, const QSize &size, QRhiTexture::Format format, bool
    #      isFinalOutput, const QSSGRenderEffect *inEffect, quint8 viewCount)
    return self.uglySide.call(
        'ritual_ZN19QSSGRhiEffectSystem10getTextureERK10QByteArrayRK5QSizeN'
        '11QRhiTexture6FormatEbPK16QSSGRenderEffecth',
        self._valueOf(bufferName), self._valueOf(size), format.value,
        isFinalOutput, self._addressOf(inEffect), viewCount,
    )

  @overload(int)
  @overload(NoneType)
  def releaseTexture(self, texture: Optional[int]) -> None:
    """
    Calls Qt's 'void QSSGRhiEffectSystem::releaseTexture(QSSGRhiEffectTexture
    *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhieffectsystem.html#releaseTexture

    Parameters
    ----------

    texture : Optional[int]
      The address of a 'QSSGRhiEffectTexture', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address.
    """
    #  void QSSGRhiEffectSystem::releaseTexture(QSSGRhiEffectTexture
    #      *texture)
    self.uglySide.call(
        'ritual_ZN19QSSGRhiEffectSystem14releaseTextureEP20QSSGRhiEffectTex'
        'ture',
        texture,
    )

  def releaseTextures(self) -> None:
    """
    Calls Qt's 'void QSSGRhiEffectSystem::releaseTextures()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhieffectsystem.html#releaseTextures
    """
    #  void QSSGRhiEffectSystem::releaseTextures()
    self.uglySide.call('ritual_ZN19QSSGRhiEffectSystem15releaseTexturesEv')
