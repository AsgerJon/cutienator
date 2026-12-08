"""
QSSGRhiContextPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRhiContextPrivate to be private: it declares the class in a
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QRhi, QRhiCommandBuffer, QRhiComputePipeline
  from ..QtGui import QRhiGraphicsPipeline, QRhiRenderPassDescriptor
  from ..QtGui import QRhiRenderTarget, QRhiShaderResourceBindings
  from ..QtGui import QRhiTexture, QShader
  from . import QSSGComputePipelineStateKey, QSSGGraphicsPipelineStateKey
  from . import QSSGRenderGraphObject, QSSGRenderInstanceTable
  from . import QSSGRenderMesh, QSSGRenderModel, QSSGRhiContext
  from . import QSSGRhiDrawCallData, QSSGRhiDrawCallDataKey
  from . import QSSGRhiGraphicsPipelineState, QSSGRhiInstanceBufferData
  from . import QSSGRhiParticleData, QSSGRhiShaderResourceBindingList
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhi = WAIT['QRhi']
  QRhiCommandBuffer = WAIT['QRhiCommandBuffer']
  QRhiRenderPassDescriptor = WAIT['QRhiRenderPassDescriptor']
  QRhiRenderTarget = WAIT['QRhiRenderTarget']
  QRhiShaderResourceBindings = WAIT['QRhiShaderResourceBindings']
  QRhiTexture = WAIT['QRhiTexture']
  QSSGComputePipelineStateKey = WAIT['QSSGComputePipelineStateKey']
  QSSGGraphicsPipelineStateKey = WAIT['QSSGGraphicsPipelineStateKey']
  QSSGRenderGraphObject = WAIT['QSSGRenderGraphObject']
  QSSGRenderInstanceTable = WAIT['QSSGRenderInstanceTable']
  QSSGRenderMesh = WAIT['QSSGRenderMesh']
  QSSGRenderModel = WAIT['QSSGRenderModel']
  QSSGRhiContext = WAIT['QSSGRhiContext']
  QSSGRhiDrawCallData = WAIT['QSSGRhiDrawCallData']
  QSSGRhiDrawCallDataKey = WAIT['QSSGRhiDrawCallDataKey']
  QSSGRhiGraphicsPipelineState = WAIT['QSSGRhiGraphicsPipelineState']
  QSSGRhiShaderResourceBindingList = WAIT['QSSGRhiShaderResourceBindingList']
  QShader = WAIT['QShader']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRhiContextPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRhiContextPrivate: a plain Python object standing
  in front of one C++ QSSGRhiContextPrivate.

  C++ hands a QSSGRhiContextPrivate around as a copy, so every C++
  QSSGRhiContextPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGRhiContextPrivate that has a ritual and that
  Python can call so far, 24 names in all: 'q_func', 'get',
  'shaderDebuggingEnabled', 'editorMode', 'setMainRenderPassDescriptor',
  'setCommandBuffer', 'setRenderTarget', 'setMainPassSampleCount',
  'setMainPassViewCount', 'releaseCachedResources', 'registerTexture',
  'releaseTexture', 'registerMesh', 'releaseMesh', 'srb', 'releaseCachedSrb',
  'pipeline', 'computePipeline', 'drawCallData', 'releaseDrawCallData',
  'cleanupDrawCallData', 'instanceBufferData', 'releaseInstanceBuffer',
  'particleData'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's QSSGRhiContextPrivate that Python can read are
  attributes, 16 in all: 'q_ptr', 'm_rhi', 'm_mainRpDesc', 'm_cb', 'm_rt',
  'm_textures', 'm_meshes', 'm_mainSamples', 'm_mainViewCount',
  'm_drawCallData', 'm_srbCache', 'm_pipelines', 'm_computePipelines',
  'm_dummyTextures', 'm_instanceBuffers', 'm_stats'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSSGRhiContext *QSSGRhiContextPrivate::q_func() const': takes
    in Python what 'QSSGRhiContext *QSSGRhiContextPrivate::q_func()' takes.
  - Qt's 'const QSSGRhiContextPrivate *QSSGRhiContextPrivate::get(const
    QSSGRhiContext *q)': takes in Python what 'QSSGRhiContextPrivate
    *QSSGRhiContextPrivate::get(QSSGRhiContext *q)' takes.
  - Qt's 'QSSGRhiContextPrivate::~QSSGRhiContextPrivate()': the destructor:
    Python removes its C++ QSSGRhiContextPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGRhiContextPrivate is created at the first use, not by
    'QSSGRhiContextPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRhiContextPrivate back gives a copy the ritual
    made for Python, in a new cute QSSGRhiContextPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSSGRhiContext)
  @overload(NoneType)
  def get(q: Optional[QSSGRhiContext]) -> Optional[QSSGRhiContextPrivate]:
    """
    Calls Qt's 'QSSGRhiContextPrivate
    *QSSGRhiContextPrivate::get(QSSGRhiContext *q)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrhicontextprivate.html#get

    Parameters
    ----------

    q : Optional[QSSGRhiContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSSGRhiContextPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRhiContextPrivate *QSSGRhiContextPrivate::get(QSSGRhiContext *q)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN21QSSGRhiContextPrivate3getEP14QSSGRhiContext',
        CuteMixin._addressOf(q),
    )
    return QSSGRhiContextPrivate._cuteAt(address)

  @staticmethod
  def shaderDebuggingEnabled() -> bool:
    """
    Calls Qt's 'bool QSSGRhiContextPrivate::shaderDebuggingEnabled()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#shaderDebuggingEnabled
    """
    #  bool QSSGRhiContextPrivate::shaderDebuggingEnabled()
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN21QSSGRhiContextPrivate22shaderDebuggingEnabledEv',
    )

  @staticmethod
  def editorMode() -> bool:
    """
    Calls Qt's 'bool QSSGRhiContextPrivate::editorMode()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#editorMode
    """
    #  bool QSSGRhiContextPrivate::editorMode()
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN21QSSGRhiContextPrivate10editorModeEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRhiContextPrivate'

  #  Qt's '~QSSGRhiContextPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGRhiContextPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QSSGRhiContextPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRhiContextPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  m_rhi = Field()
  m_mainRpDesc = Field()
  m_cb = Field()
  m_rt = Field()
  m_textures = Field()
  m_meshes = Field()
  m_mainSamples = Field()
  m_mainViewCount = Field()
  m_drawCallData = Field()
  m_srbCache = Field()
  m_pipelines = Field()
  m_computePipelines = Field()
  m_dummyTextures = Field()
  m_instanceBuffers = Field()
  m_stats = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QSSGRhiContext]:
    """
    Reads Qt's data member 'QSSGRhiContext * QSSGRhiContextPrivate::q_ptr'.
    """
    #  reads the data member QSSGRhiContext * QSSGRhiContextPrivate::q_ptr
    address = self.uglySide.call('ritual_get_21QSSGRhiContextPrivate5q_ptr')
    from . import QSSGRhiContext
    return QSSGRhiContext._cuteAt(address)

  @m_rhi.GET
  def _getM_rhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi * QSSGRhiContextPrivate::m_rhi'.
    """
    #  reads the data member QRhi * QSSGRhiContextPrivate::m_rhi
    address = self.uglySide.call('ritual_get_21QSSGRhiContextPrivate5m_rhi')
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  @m_mainRpDesc.GET
  def _getM_mainRpDesc(self) -> Optional[QRhiRenderPassDescriptor]:
    """
    Reads Qt's data member 'QRhiRenderPassDescriptor *
    QSSGRhiContextPrivate::m_mainRpDesc'.
    """
    #  reads the data member QRhiRenderPassDescriptor *
    #      QSSGRhiContextPrivate::m_mainRpDesc
    address = self.uglySide.call(
        'ritual_get_21QSSGRhiContextPrivate12m_mainRpDesc',
    )
    from ..QtGui import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  @m_cb.GET
  def _getM_cb(self) -> Optional[QRhiCommandBuffer]:
    """
    Reads Qt's data member 'QRhiCommandBuffer * QSSGRhiContextPrivate::m_cb'.
    """
    #  reads the data member QRhiCommandBuffer * QSSGRhiContextPrivate::m_cb
    address = self.uglySide.call('ritual_get_21QSSGRhiContextPrivate4m_cb')
    from ..QtGui import QRhiCommandBuffer
    return QRhiCommandBuffer._cuteAt(address)

  @m_rt.GET
  def _getM_rt(self) -> Optional[QRhiRenderTarget]:
    """
    Reads Qt's data member 'QRhiRenderTarget * QSSGRhiContextPrivate::m_rt'.
    """
    #  reads the data member QRhiRenderTarget * QSSGRhiContextPrivate::m_rt
    address = self.uglySide.call('ritual_get_21QSSGRhiContextPrivate4m_rt')
    from ..QtGui import QRhiRenderTarget
    return QRhiRenderTarget._cuteAt(address)

  @m_textures.GET
  def _getM_textures(self) -> QSet[QRhiTexture]:
    """
    Reads Qt's data member 'QSSGRhiContextPrivate::Textures
    QSSGRhiContextPrivate::m_textures' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGRhiContextPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member Textures QSSGRhiContextPrivate::m_textures
    address = self.uglySide.call(
        'ritual_get_21QSSGRhiContextPrivate10m_textures',
    )
    from ..QtGui import QRhiTexture
    return QSet[QRhiTexture]._cuteInside(address, self)

  @m_meshes.GET
  def _getM_meshes(self) -> QSet[QSSGRenderMesh]:
    """
    Reads Qt's data member 'QSSGRhiContextPrivate::Meshes
    QSSGRhiContextPrivate::m_meshes' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGRhiContextPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member Meshes QSSGRhiContextPrivate::m_meshes
    address = self.uglySide.call(
        'ritual_get_21QSSGRhiContextPrivate8m_meshes',
    )
    from . import QSSGRenderMesh
    return QSet[QSSGRenderMesh]._cuteInside(address, self)

  @m_mainSamples.GET
  def _getM_mainSamples(self) -> int:
    """
    Reads Qt's data member 'int QSSGRhiContextPrivate::m_mainSamples'.
    """
    #  reads the data member int QSSGRhiContextPrivate::m_mainSamples
    return self.uglySide.call(
        'ritual_get_21QSSGRhiContextPrivate13m_mainSamples',
    )

  @m_mainViewCount.GET
  def _getM_mainViewCount(self) -> int:
    """
    Reads Qt's data member 'int QSSGRhiContextPrivate::m_mainViewCount'.
    """
    #  reads the data member int QSSGRhiContextPrivate::m_mainViewCount
    return self.uglySide.call(
        'ritual_get_21QSSGRhiContextPrivate15m_mainViewCount',
    )

  @m_drawCallData.GET
  def _getM_drawCallData(
      self,
  ) -> QHash[QSSGRhiDrawCallDataKey, QSSGRhiDrawCallData]:
    """
    Reads Qt's data member 'QHash<QSSGRhiDrawCallDataKey,
    QSSGRhiDrawCallData> QSSGRhiContextPrivate::m_drawCallData' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGRhiContextPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QHash<QSSGRhiDrawCallDataKey,
    #      QSSGRhiDrawCallData> QSSGRhiContextPrivate::m_drawCallData
    address = self.uglySide.call(
        'ritual_get_21QSSGRhiContextPrivate14m_drawCallData',
    )
    from . import QSSGRhiDrawCallData
    return QHash[QSSGRhiDrawCallDataKey, QSSGRhiDrawCallData]._cuteInside(address, self)

  @m_srbCache.GET
  def _getM_srbCache(
      self,
  ) -> QHash[QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings]:
    """
    Reads Qt's data member 'QHash<QSSGRhiShaderResourceBindingList,
    QRhiShaderResourceBindings *> QSSGRhiContextPrivate::m_srbCache' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRhiContextPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QHash<QSSGRhiShaderResourceBindingList,
    #      QRhiShaderResourceBindings *> QSSGRhiContextPrivate::m_srbCache
    address = self.uglySide.call(
        'ritual_get_21QSSGRhiContextPrivate10m_srbCache',
    )
    from ..QtGui import QRhiShaderResourceBindings
    return QHash[QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings]._cuteInside(address, self)

  @m_pipelines.GET
  def _getM_pipelines(
      self,
  ) -> QHash[QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline]:
    """
    Reads Qt's data member 'QHash<QSSGGraphicsPipelineStateKey,
    QRhiGraphicsPipeline *> QSSGRhiContextPrivate::m_pipelines' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGRhiContextPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QHash<QSSGGraphicsPipelineStateKey,
    #      QRhiGraphicsPipeline *> QSSGRhiContextPrivate::m_pipelines
    address = self.uglySide.call(
        'ritual_get_21QSSGRhiContextPrivate11m_pipelines',
    )
    from ..QtGui import QRhiGraphicsPipeline
    return QHash[QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline]._cuteInside(address, self)

  @m_computePipelines.GET
  def _getM_computePipelines(
      self,
  ) -> QHash[QSSGComputePipelineStateKey, QRhiComputePipeline]:
    """
    Reads Qt's data member 'QHash<QSSGComputePipelineStateKey,
    QRhiComputePipeline *> QSSGRhiContextPrivate::m_computePipelines' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRhiContextPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QHash<QSSGComputePipelineStateKey,
    #      QRhiComputePipeline *> QSSGRhiContextPrivate::m_computePipelines
    address = self.uglySide.call(
        'ritual_get_21QSSGRhiContextPrivate18m_computePipelines',
    )
    from ..QtGui import QRhiComputePipeline
    return QHash[QSSGComputePipelineStateKey, QRhiComputePipeline]._cuteInside(address, self)

  @m_dummyTextures.GET
  def _getM_dummyTextures(
      self,
  ) -> QHash[QSSGRhiDummyTextureKey, QRhiTexture]:
    """
    Reads Qt's data member 'QHash<QSSGRhiDummyTextureKey, QRhiTexture *>
    QSSGRhiContextPrivate::m_dummyTextures' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGRhiContextPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QSSGRhiDummyTextureKey, QRhiTexture *>
    #      QSSGRhiContextPrivate::m_dummyTextures
    address = self.uglySide.call(
        'ritual_get_21QSSGRhiContextPrivate15m_dummyTextures',
    )
    from ..QtGui import QRhiTexture
    return QHash[QSSGRhiDummyTextureKey, QRhiTexture]._cuteInside(address, self)

  @m_instanceBuffers.GET
  def _getM_instanceBuffers(
      self,
  ) -> QHash[QSSGRenderInstanceTable, QSSGRhiInstanceBufferData]:
    """
    Reads Qt's data member 'QHash<QSSGRenderInstanceTable *,
    QSSGRhiInstanceBufferData> QSSGRhiContextPrivate::m_instanceBuffers' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRhiContextPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QHash<QSSGRenderInstanceTable *,
    #      QSSGRhiInstanceBufferData>
    #      QSSGRhiContextPrivate::m_instanceBuffers
    address = self.uglySide.call(
        'ritual_get_21QSSGRhiContextPrivate17m_instanceBuffers',
    )
    from . import QSSGRhiInstanceBufferData
    return QHash[QSSGRenderInstanceTable, QSSGRhiInstanceBufferData]._cuteInside(address, self)

  @m_stats.GET
  def _getM_stats(self) -> QSSGRhiContextStats:
    """
    Reads Qt's data member 'QSSGRhiContextStats
    QSSGRhiContextPrivate::m_stats' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGRhiContextPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRhiContextStats
    #      QSSGRhiContextPrivate::m_stats
    address = self.uglySide.call(
        'ritual_get_21QSSGRhiContextPrivate7m_stats',
    )
    from . import QSSGRhiContextStats
    return QSSGRhiContextStats._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QSSGRhiContext) -> None:
    """
    Writes Qt's data member 'QSSGRhiContext * QSSGRhiContextPrivate::q_ptr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRhiContext
    if not isinstance(value, (QSSGRhiContext, NoneType)):
      raise TypeException('q_ptr', value, QSSGRhiContext, NoneType)
    #  writes the data member QSSGRhiContext * QSSGRhiContextPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_21QSSGRhiContextPrivate5q_ptr', self._addressOf(value),
    )

  @m_rhi.SET
  def _setM_rhi(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi * QSSGRhiContextPrivate::m_rhi'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhi
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('m_rhi', value, QRhi, NoneType)
    #  writes the data member QRhi * QSSGRhiContextPrivate::m_rhi
    self.uglySide.call(
        'ritual_set_21QSSGRhiContextPrivate5m_rhi', self._addressOf(value),
    )

  @m_mainRpDesc.SET
  def _setM_mainRpDesc(self, value: QRhiRenderPassDescriptor) -> None:
    """
    Writes Qt's data member 'QRhiRenderPassDescriptor *
    QSSGRhiContextPrivate::m_mainRpDesc'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderPassDescriptor
    if not isinstance(value, (QRhiRenderPassDescriptor, NoneType)):
      raise TypeException(
          'm_mainRpDesc', value, QRhiRenderPassDescriptor, NoneType)
    #  writes the data member QRhiRenderPassDescriptor *
    #      QSSGRhiContextPrivate::m_mainRpDesc
    self.uglySide.call(
        'ritual_set_21QSSGRhiContextPrivate12m_mainRpDesc',
        self._addressOf(value),
    )

  @m_cb.SET
  def _setM_cb(self, value: QRhiCommandBuffer) -> None:
    """
    Writes Qt's data member 'QRhiCommandBuffer *
    QSSGRhiContextPrivate::m_cb'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiCommandBuffer
    if not isinstance(value, (QRhiCommandBuffer, NoneType)):
      raise TypeException('m_cb', value, QRhiCommandBuffer, NoneType)
    #  writes the data member QRhiCommandBuffer * QSSGRhiContextPrivate::m_cb
    self.uglySide.call(
        'ritual_set_21QSSGRhiContextPrivate4m_cb', self._addressOf(value),
    )

  @m_rt.SET
  def _setM_rt(self, value: QRhiRenderTarget) -> None:
    """
    Writes Qt's data member 'QRhiRenderTarget * QSSGRhiContextPrivate::m_rt'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderTarget
    if not isinstance(value, (QRhiRenderTarget, NoneType)):
      raise TypeException('m_rt', value, QRhiRenderTarget, NoneType)
    #  writes the data member QRhiRenderTarget * QSSGRhiContextPrivate::m_rt
    self.uglySide.call(
        'ritual_set_21QSSGRhiContextPrivate4m_rt', self._addressOf(value),
    )

  @m_textures.SET
  def _setM_textures(self, value: QSet[QRhiTexture]) -> None:
    """
    Writes Qt's data member 'QSSGRhiContextPrivate::Textures
    QSSGRhiContextPrivate::m_textures'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if isinstance(value, (list, tuple)):
      value = QSet[QRhiTexture](value)
    if not isinstance(value, QSet[QRhiTexture]):
      raise TypeException('m_textures', value, QSet[QRhiTexture])
    #  writes the data member Textures QSSGRhiContextPrivate::m_textures
    self.uglySide.call(
        'ritual_set_21QSSGRhiContextPrivate10m_textures',
        self._valueOf(value),
    )

  @m_meshes.SET
  def _setM_meshes(self, value: QSet[QSSGRenderMesh]) -> None:
    """
    Writes Qt's data member 'QSSGRhiContextPrivate::Meshes
    QSSGRhiContextPrivate::m_meshes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderMesh
    if isinstance(value, (list, tuple)):
      value = QSet[QSSGRenderMesh](value)
    if not isinstance(value, QSet[QSSGRenderMesh]):
      raise TypeException('m_meshes', value, QSet[QSSGRenderMesh])
    #  writes the data member Meshes QSSGRhiContextPrivate::m_meshes
    self.uglySide.call(
        'ritual_set_21QSSGRhiContextPrivate8m_meshes', self._valueOf(value),
    )

  @m_mainSamples.SET
  def _setM_mainSamples(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRhiContextPrivate::m_mainSamples'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mainSamples', value, int)
    #  writes the data member int QSSGRhiContextPrivate::m_mainSamples
    self.uglySide.call(
        'ritual_set_21QSSGRhiContextPrivate13m_mainSamples', value,
    )

  @m_mainViewCount.SET
  def _setM_mainViewCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRhiContextPrivate::m_mainViewCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mainViewCount', value, int)
    #  writes the data member int QSSGRhiContextPrivate::m_mainViewCount
    self.uglySide.call(
        'ritual_set_21QSSGRhiContextPrivate15m_mainViewCount', value,
    )

  @m_drawCallData.SET
  def _setM_drawCallData(
      self,
      value: QHash[QSSGRhiDrawCallDataKey, QSSGRhiDrawCallData],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QSSGRhiDrawCallDataKey,
    QSSGRhiDrawCallData> QSSGRhiContextPrivate::m_drawCallData'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRhiDrawCallData
    if isinstance(value, (list, tuple)):
      value = QHash[QSSGRhiDrawCallDataKey, QSSGRhiDrawCallData](value)
    if not isinstance(value, QHash[QSSGRhiDrawCallDataKey, QSSGRhiDrawCallData]):
      raise TypeException(
          'm_drawCallData', value, QHash[QSSGRhiDrawCallDataKey, QSSGRhiDrawCallData])
    #  writes the data member QHash<QSSGRhiDrawCallDataKey,
    #      QSSGRhiDrawCallData> QSSGRhiContextPrivate::m_drawCallData
    self.uglySide.call(
        'ritual_set_21QSSGRhiContextPrivate14m_drawCallData',
        self._valueOf(value),
    )

  @m_srbCache.SET
  def _setM_srbCache(
      self,
      value: QHash[QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QSSGRhiShaderResourceBindingList,
    QRhiShaderResourceBindings *> QSSGRhiContextPrivate::m_srbCache'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiShaderResourceBindings
    if isinstance(value, (list, tuple)):
      value = QHash[QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings](value)
    if not isinstance(value, QHash[QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings]):
      raise TypeException(
          'm_srbCache', value, QHash[QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings])
    #  writes the data member QHash<QSSGRhiShaderResourceBindingList,
    #      QRhiShaderResourceBindings *> QSSGRhiContextPrivate::m_srbCache
    self.uglySide.call(
        'ritual_set_21QSSGRhiContextPrivate10m_srbCache',
        self._valueOf(value),
    )

  @m_pipelines.SET
  def _setM_pipelines(
      self,
      value: QHash[QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QSSGGraphicsPipelineStateKey,
    QRhiGraphicsPipeline *> QSSGRhiContextPrivate::m_pipelines'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiGraphicsPipeline
    if isinstance(value, (list, tuple)):
      value = QHash[QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline](value)
    if not isinstance(value, QHash[QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline]):
      raise TypeException(
          'm_pipelines', value, QHash[QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline])
    #  writes the data member QHash<QSSGGraphicsPipelineStateKey,
    #      QRhiGraphicsPipeline *> QSSGRhiContextPrivate::m_pipelines
    self.uglySide.call(
        'ritual_set_21QSSGRhiContextPrivate11m_pipelines',
        self._valueOf(value),
    )

  @m_computePipelines.SET
  def _setM_computePipelines(
      self,
      value: QHash[QSSGComputePipelineStateKey, QRhiComputePipeline],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QSSGComputePipelineStateKey,
    QRhiComputePipeline *> QSSGRhiContextPrivate::m_computePipelines'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiComputePipeline
    if isinstance(value, (list, tuple)):
      value = QHash[QSSGComputePipelineStateKey, QRhiComputePipeline](value)
    if not isinstance(value, QHash[QSSGComputePipelineStateKey, QRhiComputePipeline]):
      raise TypeException(
          'm_computePipelines', value, QHash[QSSGComputePipelineStateKey, QRhiComputePipeline])
    #  writes the data member QHash<QSSGComputePipelineStateKey,
    #      QRhiComputePipeline *> QSSGRhiContextPrivate::m_computePipelines
    self.uglySide.call(
        'ritual_set_21QSSGRhiContextPrivate18m_computePipelines',
        self._valueOf(value),
    )

  @m_dummyTextures.SET
  def _setM_dummyTextures(
      self,
      value: QHash[QSSGRhiDummyTextureKey, QRhiTexture],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QSSGRhiDummyTextureKey, QRhiTexture *>
    QSSGRhiContextPrivate::m_dummyTextures'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if isinstance(value, (list, tuple)):
      value = QHash[QSSGRhiDummyTextureKey, QRhiTexture](value)
    if not isinstance(value, QHash[QSSGRhiDummyTextureKey, QRhiTexture]):
      raise TypeException(
          'm_dummyTextures', value, QHash[QSSGRhiDummyTextureKey, QRhiTexture])
    #  writes the data member QHash<QSSGRhiDummyTextureKey, QRhiTexture *>
    #      QSSGRhiContextPrivate::m_dummyTextures
    self.uglySide.call(
        'ritual_set_21QSSGRhiContextPrivate15m_dummyTextures',
        self._valueOf(value),
    )

  @m_instanceBuffers.SET
  def _setM_instanceBuffers(
      self,
      value: QHash[QSSGRenderInstanceTable, QSSGRhiInstanceBufferData],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QSSGRenderInstanceTable *,
    QSSGRhiInstanceBufferData> QSSGRhiContextPrivate::m_instanceBuffers'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRhiInstanceBufferData
    if isinstance(value, (list, tuple)):
      value = QHash[QSSGRenderInstanceTable, QSSGRhiInstanceBufferData](value)
    if not isinstance(value, QHash[QSSGRenderInstanceTable, QSSGRhiInstanceBufferData]):
      raise TypeException(
          'm_instanceBuffers', value, QHash[QSSGRenderInstanceTable, QSSGRhiInstanceBufferData])
    #  writes the data member QHash<QSSGRenderInstanceTable *,
    #      QSSGRhiInstanceBufferData>
    #      QSSGRhiContextPrivate::m_instanceBuffers
    self.uglySide.call(
        'ritual_set_21QSSGRhiContextPrivate17m_instanceBuffers',
        self._valueOf(value),
    )

  @m_stats.SET
  def _setM_stats(self, value: QSSGRhiContextStats) -> None:
    """
    Writes Qt's data member 'QSSGRhiContextStats
    QSSGRhiContextPrivate::m_stats'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRhiContextStats
    if not isinstance(value, QSSGRhiContextStats):
      raise TypeException('m_stats', value, QSSGRhiContextStats)
    #  writes the data member QSSGRhiContextStats
    #      QSSGRhiContextPrivate::m_stats
    self.uglySide.call(
        'ritual_set_21QSSGRhiContextPrivate7m_stats', self._valueOf(value),
    )

  @overload(QRhiRenderPassDescriptor)
  @overload(NoneType)
  def setMainRenderPassDescriptor(
      self,
      rpDesc: Optional[QRhiRenderPassDescriptor],
  ) -> None:
    """
    Calls Qt's 'void QSSGRhiContextPrivate::setMainRenderPassDescriptor(
    QRhiRenderPassDescriptor *rpDesc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html

    Parameters
    ----------

    rpDesc : Optional[QRhiRenderPassDescriptor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiContextPrivate::setMainRenderPassDescriptor(
    #      QRhiRenderPassDescriptor *rpDesc)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiContextPrivate27setMainRenderPassDescriptorEP24Q'
        'RhiRenderPassDescriptor',
        self._addressOf(rpDesc),
    )

  @overload(QRhiCommandBuffer)
  @overload(NoneType)
  def setCommandBuffer(self, cb: Optional[QRhiCommandBuffer]) -> None:
    """
    Calls Qt's 'void
    QSSGRhiContextPrivate::setCommandBuffer(QRhiCommandBuffer *cb)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#setCommandBuffer

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiContextPrivate::setCommandBuffer(QRhiCommandBuffer *cb)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiContextPrivate16setCommandBufferEP17QRhiCommandB'
        'uffer',
        self._addressOf(cb),
    )

  @overload(QRhiRenderTarget)
  @overload(NoneType)
  def setRenderTarget(self, rt: Optional[QRhiRenderTarget]) -> None:
    """
    Calls Qt's 'void QSSGRhiContextPrivate::setRenderTarget(QRhiRenderTarget
    *rt)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#setRenderTarget

    Parameters
    ----------

    rt : Optional[QRhiRenderTarget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiContextPrivate::setRenderTarget(QRhiRenderTarget *rt)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiContextPrivate15setRenderTargetEP16QRhiRenderTar'
        'get',
        self._addressOf(rt),
    )

  @overload(int)
  def setMainPassSampleCount(self, samples: int) -> None:
    """
    Calls Qt's 'void QSSGRhiContextPrivate::setMainPassSampleCount(int
    samples)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#setMainPassSampleCount

    Parameters
    ----------

    samples : int
      Passed on as it is.
    """
    #  void QSSGRhiContextPrivate::setMainPassSampleCount(int samples)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiContextPrivate22setMainPassSampleCountEi',
        samples,
    )

  @overload(int)
  def setMainPassViewCount(self, viewCount: int) -> None:
    """
    Calls Qt's 'void QSSGRhiContextPrivate::setMainPassViewCount(int
    viewCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#setMainPassViewCount

    Parameters
    ----------

    viewCount : int
      Passed on as it is.
    """
    #  void QSSGRhiContextPrivate::setMainPassViewCount(int viewCount)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiContextPrivate20setMainPassViewCountEi',
        viewCount,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRhiContextPrivate:
    """
    Gives a new QSSGRhiContextPrivate made by Qt's copy constructor: a C++
    QSSGRhiContextPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QSSGRhiContextPrivate(self)

  def __deepcopy__(self, memo: dict) -> QSSGRhiContextPrivate:
    """As '__copy__': C++ copies a QSSGRhiContextPrivate whole."""
    return QSSGRhiContextPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSSGRhiContext, QRhi)
  @overload(QSSGRhiContext, NoneType)
  def __init__(self, rhiCtx: QSSGRhiContext, rhi_: Optional[QRhi]) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiContextPrivate::QSSGRhiContextPrivate(QSSGRhiContext &rhiCtx,
    QRhi *rhi_)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#QSSGRhiContextPrivate

    Parameters
    ----------

    rhiCtx : QSSGRhiContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    rhi_ : Optional[QRhi]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSSGRhiContextPrivate::QSSGRhiContextPrivate(QSSGRhiContext &rhiCtx,
    #      QRhi *rhi_)
    self._noteCreation(QSSGRhiContextPrivate, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN21QSSGRhiContextPrivateC1ER14QSSGRhiContextP4QRhi',
        self._addressOf(rhiCtx), self._addressOf(rhi_),
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRhiContextPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiContextPrivate::QSSGRhiContextPrivate(const QSSGRhiContextPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#QSSGRhiContextPrivate

    Parameters
    ----------

    other : QSSGRhiContextPrivate
      Passed on as a value: Qt reads the C++ QSSGRhiContextPrivate, which
      stays Python's own.
    """
    #  QSSGRhiContextPrivate::QSSGRhiContextPrivate(const
    #      QSSGRhiContextPrivate &other)
    self._noteCreation(QSSGRhiContextPrivate, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN21QSSGRhiContextPrivateC1ERKS_',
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

  def q_func(self) -> Optional[QSSGRhiContext]:
    """
    Calls Qt's 'QSSGRhiContext *QSSGRhiContextPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrhicontextprivate.html#q_func

    Returns
    -------

    Optional[QSSGRhiContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRhiContext *QSSGRhiContextPrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QSSGRhiContextPrivate6q_funcEv')
    from . import QSSGRhiContext
    return QSSGRhiContext._cuteAt(address)

  def releaseCachedResources(self) -> None:
    """
    Calls Qt's 'void QSSGRhiContextPrivate::releaseCachedResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#releaseCachedResources
    """
    #  void QSSGRhiContextPrivate::releaseCachedResources()
    self.uglySide.call(
        'ritual_ZN21QSSGRhiContextPrivate22releaseCachedResourcesEv',
    )

  @overload(QRhiTexture)
  @overload(NoneType)
  def registerTexture(self, texture: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void QSSGRhiContextPrivate::registerTexture(QRhiTexture
    *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#registerTexture

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiContextPrivate::registerTexture(QRhiTexture *texture)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiContextPrivate15registerTextureEP11QRhiTexture',
        self._addressOf(texture),
    )

  @overload(QRhiTexture)
  @overload(NoneType)
  def releaseTexture(self, texture: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void QSSGRhiContextPrivate::releaseTexture(QRhiTexture
    *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#releaseTexture

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiContextPrivate::releaseTexture(QRhiTexture *texture)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiContextPrivate14releaseTextureEP11QRhiTexture',
        self._addressOf(texture),
    )

  @overload(QSSGRenderMesh)
  @overload(NoneType)
  def registerMesh(self, mesh: Optional[QSSGRenderMesh]) -> None:
    """
    Calls Qt's 'void QSSGRhiContextPrivate::registerMesh(QSSGRenderMesh
    *mesh)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#registerMesh

    Parameters
    ----------

    mesh : Optional[QSSGRenderMesh]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiContextPrivate::registerMesh(QSSGRenderMesh *mesh)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiContextPrivate12registerMeshEP14QSSGRenderMesh',
        self._addressOf(mesh),
    )

  @overload(QSSGRenderMesh)
  @overload(NoneType)
  def releaseMesh(self, mesh: Optional[QSSGRenderMesh]) -> None:
    """
    Calls Qt's 'void QSSGRhiContextPrivate::releaseMesh(QSSGRenderMesh
    *mesh)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#releaseMesh

    Parameters
    ----------

    mesh : Optional[QSSGRenderMesh]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiContextPrivate::releaseMesh(QSSGRenderMesh *mesh)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiContextPrivate11releaseMeshEP14QSSGRenderMesh',
        self._addressOf(mesh),
    )

  @overload(QSSGRhiShaderResourceBindingList)
  def srb(
      self,
      bindings: QSSGRhiShaderResourceBindingList,
  ) -> Optional[QRhiShaderResourceBindings]:
    """
    Calls Qt's 'QRhiShaderResourceBindings *QSSGRhiContextPrivate::srb(const
    QSSGRhiShaderResourceBindingList &bindings)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrhicontextprivate.html#srb

    Parameters
    ----------

    bindings : QSSGRhiShaderResourceBindingList
      Passed on as a value: Qt reads the C++
      QSSGRhiShaderResourceBindingList, which stays Python's own.

    Returns
    -------

    Optional[QRhiShaderResourceBindings]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiShaderResourceBindings *QSSGRhiContextPrivate::srb(const
    #      QSSGRhiShaderResourceBindingList &bindings)
    address = self.uglySide.call(
        'ritual_ZN21QSSGRhiContextPrivate3srbERK32QSSGRhiShaderResourceBind'
        'ingList',
        self._valueOf(bindings),
    )
    from ..QtGui import QRhiShaderResourceBindings
    return QRhiShaderResourceBindings._cuteAt(address)

  @overload(QSSGRhiShaderResourceBindingList)
  def releaseCachedSrb(
      self,
      bindings: QSSGRhiShaderResourceBindingList,
  ) -> None:
    """
    Calls Qt's 'void
    QSSGRhiContextPrivate::releaseCachedSrb(QSSGRhiShaderResourceBindingList
    &bindings)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#releaseCachedSrb

    Parameters
    ----------

    bindings : QSSGRhiShaderResourceBindingList
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRhiContextPrivate::releaseCachedSrb(
    #      QSSGRhiShaderResourceBindingList &bindings)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiContextPrivate16releaseCachedSrbER32QSSGRhiShade'
        'rResourceBindingList',
        self._addressOf(bindings),
    )

  @overload(
      QSSGRhiGraphicsPipelineState, QRhiRenderPassDescriptor,
      QRhiShaderResourceBindings,
  )
  @overload(QSSGRhiGraphicsPipelineState, QRhiRenderPassDescriptor, NoneType)
  @overload(
      QSSGRhiGraphicsPipelineState, NoneType, QRhiShaderResourceBindings,
  )
  @overload(QSSGRhiGraphicsPipelineState, NoneType, NoneType)
  def pipeline(
      self,
      ps: QSSGRhiGraphicsPipelineState,
      rpDesc: Optional[QRhiRenderPassDescriptor],
      srb: Optional[QRhiShaderResourceBindings],
  ) -> Optional[QRhiGraphicsPipeline]:
    """
    Calls Qt's 'QRhiGraphicsPipeline *QSSGRhiContextPrivate::pipeline(const
    QSSGRhiGraphicsPipelineState &ps, QRhiRenderPassDescriptor *rpDesc,
    QRhiShaderResourceBindings *srb)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#pipeline

    Parameters
    ----------

    ps : QSSGRhiGraphicsPipelineState
      Passed on as a value: Qt reads the C++ QSSGRhiGraphicsPipelineState,
      which stays Python's own.

    rpDesc : Optional[QRhiRenderPassDescriptor]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    srb : Optional[QRhiShaderResourceBindings]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QRhiGraphicsPipeline]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiGraphicsPipeline *QSSGRhiContextPrivate::pipeline(const
    #      QSSGRhiGraphicsPipelineState &ps, QRhiRenderPassDescriptor
    #      *rpDesc, QRhiShaderResourceBindings *srb)
    address = self.uglySide.call(
        'ritual_ZN21QSSGRhiContextPrivate8pipelineERK28QSSGRhiGraphicsPipel'
        'ineStateP24QRhiRenderPassDescriptorP26QRhiShaderResourceBindings',
        self._valueOf(ps), self._addressOf(rpDesc), self._addressOf(srb),
    )
    from ..QtGui import QRhiGraphicsPipeline
    return QRhiGraphicsPipeline._cuteAt(address)

  @overload(
      QSSGGraphicsPipelineStateKey, QRhiRenderPassDescriptor,
      QRhiShaderResourceBindings,
  )
  @overload(QSSGGraphicsPipelineStateKey, QRhiRenderPassDescriptor, NoneType)
  @overload(
      QSSGGraphicsPipelineStateKey, NoneType, QRhiShaderResourceBindings,
  )
  @overload(QSSGGraphicsPipelineStateKey, NoneType, NoneType)
  def pipeline(
      self,
      key: QSSGGraphicsPipelineStateKey,
      rpDesc: Optional[QRhiRenderPassDescriptor],
      srb: Optional[QRhiShaderResourceBindings],
  ) -> Optional[QRhiGraphicsPipeline]:
    """
    Calls Qt's 'QRhiGraphicsPipeline *QSSGRhiContextPrivate::pipeline(const
    QSSGGraphicsPipelineStateKey &key, QRhiRenderPassDescriptor *rpDesc,
    QRhiShaderResourceBindings *srb)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#pipeline

    Parameters
    ----------

    key : QSSGGraphicsPipelineStateKey
      Passed on as a value: Qt reads the C++ QSSGGraphicsPipelineStateKey,
      which stays Python's own.

    rpDesc : Optional[QRhiRenderPassDescriptor]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    srb : Optional[QRhiShaderResourceBindings]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QRhiGraphicsPipeline]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiGraphicsPipeline *QSSGRhiContextPrivate::pipeline(const
    #      QSSGGraphicsPipelineStateKey &key, QRhiRenderPassDescriptor
    #      *rpDesc, QRhiShaderResourceBindings *srb)
    address = self.uglySide.call(
        'ritual_ZN21QSSGRhiContextPrivate8pipelineERK28QSSGGraphicsPipeline'
        'StateKeyP24QRhiRenderPassDescriptorP26QRhiShaderResourceBindings',
        self._valueOf(key), self._addressOf(rpDesc), self._addressOf(srb),
    )
    from ..QtGui import QRhiGraphicsPipeline
    return QRhiGraphicsPipeline._cuteAt(address)

  @overload(QShader, QRhiShaderResourceBindings)
  @overload(QShader, NoneType)
  def computePipeline(
      self,
      shader: QShader,
      srb: Optional[QRhiShaderResourceBindings],
  ) -> Optional[QRhiComputePipeline]:
    """
    Calls Qt's 'QRhiComputePipeline
    *QSSGRhiContextPrivate::computePipeline(const QShader &shader,
    QRhiShaderResourceBindings *srb)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#computePipeline

    Parameters
    ----------

    shader : QShader
      Passed on as a value: Qt reads the C++ QShader, which stays Python's
      own.

    srb : Optional[QRhiShaderResourceBindings]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QRhiComputePipeline]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiComputePipeline *QSSGRhiContextPrivate::computePipeline(const
    #      QShader &shader, QRhiShaderResourceBindings *srb)
    address = self.uglySide.call(
        'ritual_ZN21QSSGRhiContextPrivate15computePipelineERK7QShaderP26QRh'
        'iShaderResourceBindings',
        self._valueOf(shader), self._addressOf(srb),
    )
    from ..QtGui import QRhiComputePipeline
    return QRhiComputePipeline._cuteAt(address)

  @overload(QSSGComputePipelineStateKey, QRhiShaderResourceBindings)
  @overload(QSSGComputePipelineStateKey, NoneType)
  def computePipeline(
      self,
      key: QSSGComputePipelineStateKey,
      srb: Optional[QRhiShaderResourceBindings],
  ) -> Optional[QRhiComputePipeline]:
    """
    Calls Qt's 'QRhiComputePipeline
    *QSSGRhiContextPrivate::computePipeline(const QSSGComputePipelineStateKey
    &key, QRhiShaderResourceBindings *srb)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#computePipeline

    Parameters
    ----------

    key : QSSGComputePipelineStateKey
      Passed on as a value: Qt reads the C++ QSSGComputePipelineStateKey,
      which stays Python's own.

    srb : Optional[QRhiShaderResourceBindings]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QRhiComputePipeline]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiComputePipeline *QSSGRhiContextPrivate::computePipeline(const
    #      QSSGComputePipelineStateKey &key, QRhiShaderResourceBindings *srb)
    address = self.uglySide.call(
        'ritual_ZN21QSSGRhiContextPrivate15computePipelineERK27QSSGComputeP'
        'ipelineStateKeyP26QRhiShaderResourceBindings',
        self._valueOf(key), self._addressOf(srb),
    )
    from ..QtGui import QRhiComputePipeline
    return QRhiComputePipeline._cuteAt(address)

  @overload(QSSGRhiDrawCallDataKey)
  def drawCallData(
      self,
      key: QSSGRhiDrawCallDataKey,
  ) -> Optional[QSSGRhiDrawCallData]:
    """
    Calls Qt's 'QSSGRhiDrawCallData
    &QSSGRhiContextPrivate::drawCallData(const QSSGRhiDrawCallDataKey &key)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#drawCallData

    Parameters
    ----------

    key : QSSGRhiDrawCallDataKey
      Passed on as a value: Qt reads the C++ QSSGRhiDrawCallDataKey, which
      stays Python's own.

    Returns
    -------

    Optional[QSSGRhiDrawCallData]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QSSGRhiDrawCallData &QSSGRhiContextPrivate::drawCallData(const
    #      QSSGRhiDrawCallDataKey &key)
    address = self.uglySide.call(
        'ritual_ZN21QSSGRhiContextPrivate12drawCallDataERK22QSSGRhiDrawCall'
        'DataKey',
        self._valueOf(key),
    )
    from . import QSSGRhiDrawCallData
    return QSSGRhiDrawCallData._cuteAt(address)

  @overload(QSSGRhiDrawCallData)
  def releaseDrawCallData(self, dcd: QSSGRhiDrawCallData) -> None:
    """
    Calls Qt's 'void
    QSSGRhiContextPrivate::releaseDrawCallData(QSSGRhiDrawCallData &dcd)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#releaseDrawCallData

    Parameters
    ----------

    dcd : QSSGRhiDrawCallData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRhiContextPrivate::releaseDrawCallData(QSSGRhiDrawCallData
    #      &dcd)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiContextPrivate19releaseDrawCallDataER19QSSGRhiDr'
        'awCallData',
        self._addressOf(dcd),
    )

  @overload(QSSGRenderModel)
  @overload(NoneType)
  def cleanupDrawCallData(self, model: Optional[QSSGRenderModel]) -> None:
    """
    Calls Qt's 'void QSSGRhiContextPrivate::cleanupDrawCallData(const
    QSSGRenderModel *model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#cleanupDrawCallData

    Parameters
    ----------

    model : Optional[QSSGRenderModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiContextPrivate::cleanupDrawCallData(const QSSGRenderModel
    #      *model)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiContextPrivate19cleanupDrawCallDataEPK15QSSGRend'
        'erModel',
        self._addressOf(model),
    )

  @overload(QSSGRenderInstanceTable)
  @overload(NoneType)
  def instanceBufferData(
      self,
      instanceTable: Optional[QSSGRenderInstanceTable],
  ) -> Optional[QSSGRhiInstanceBufferData]:
    """
    Calls Qt's 'QSSGRhiInstanceBufferData
    &QSSGRhiContextPrivate::instanceBufferData(QSSGRenderInstanceTable
    *instanceTable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#instanceBufferData

    Parameters
    ----------

    instanceTable : Optional[QSSGRenderInstanceTable]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSSGRhiInstanceBufferData]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QSSGRhiInstanceBufferData
    #      &QSSGRhiContextPrivate::instanceBufferData(QSSGRenderInstanceTable
    #      *instanceTable)
    address = self.uglySide.call(
        'ritual_ZN21QSSGRhiContextPrivate18instanceBufferDataEP23QSSGRender'
        'InstanceTable',
        self._addressOf(instanceTable),
    )
    from . import QSSGRhiInstanceBufferData
    return QSSGRhiInstanceBufferData._cuteAt(address)

  @overload(QSSGRenderModel)
  def instanceBufferData(
      self,
      model: Optional[QSSGRenderModel],
  ) -> Optional[QSSGRhiInstanceBufferData]:
    """
    Calls Qt's 'QSSGRhiInstanceBufferData
    &QSSGRhiContextPrivate::instanceBufferData(const QSSGRenderModel
    *model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#instanceBufferData

    Parameters
    ----------

    model : Optional[QSSGRenderModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSSGRhiInstanceBufferData]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QSSGRhiInstanceBufferData
    #      &QSSGRhiContextPrivate::instanceBufferData(const QSSGRenderModel
    #      *model)
    address = self.uglySide.call(
        'ritual_ZN21QSSGRhiContextPrivate18instanceBufferDataEPK15QSSGRende'
        'rModel',
        self._addressOf(model),
    )
    from . import QSSGRhiInstanceBufferData
    return QSSGRhiInstanceBufferData._cuteAt(address)

  @overload(QSSGRenderInstanceTable)
  @overload(NoneType)
  def releaseInstanceBuffer(
      self,
      instanceTable: Optional[QSSGRenderInstanceTable],
  ) -> None:
    """
    Calls Qt's 'void
    QSSGRhiContextPrivate::releaseInstanceBuffer(QSSGRenderInstanceTable
    *instanceTable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#releaseInstanceBuffer

    Parameters
    ----------

    instanceTable : Optional[QSSGRenderInstanceTable]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiContextPrivate::releaseInstanceBuffer(
    #      QSSGRenderInstanceTable *instanceTable)
    self.uglySide.call(
        'ritual_ZN21QSSGRhiContextPrivate21releaseInstanceBufferEP23QSSGRen'
        'derInstanceTable',
        self._addressOf(instanceTable),
    )

  @overload(QSSGRenderGraphObject)
  @overload(NoneType)
  def particleData(
      self,
      particlesOrModel: Optional[QSSGRenderGraphObject],
  ) -> Optional[QSSGRhiParticleData]:
    """
    Calls Qt's 'QSSGRhiParticleData
    &QSSGRhiContextPrivate::particleData(const QSSGRenderGraphObject
    *particlesOrModel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextprivate.html#particleData

    Parameters
    ----------

    particlesOrModel : Optional[QSSGRenderGraphObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSSGRhiParticleData]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QSSGRhiParticleData &QSSGRhiContextPrivate::particleData(const
    #      QSSGRenderGraphObject *particlesOrModel)
    address = self.uglySide.call(
        'ritual_ZN21QSSGRhiContextPrivate12particleDataEPK21QSSGRenderGraph'
        'Object',
        self._addressOf(particlesOrModel),
    )
    from . import QSSGRhiParticleData
    return QSSGRhiParticleData._cuteAt(address)
