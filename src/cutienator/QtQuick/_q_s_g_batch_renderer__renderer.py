"""
QSGBatchRenderer::Renderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGBatchRenderer::Renderer to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QSet
from ..QtGui import QRhiGraphicsPipeline
from . import QSGBatchRenderer, QSGMaterialShader, QSGNode, QSGRenderer
from . import QSGRendererInterface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray
  from ..QtGui import QRhiCommandBuffer, QRhiTexture
  from . import QSGClipNode, QSGDefaultRenderContext, QSGGeometry
  from . import QSGMaterial
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QRhiCommandBuffer = WAIT['QRhiCommandBuffer']
  QSGClipNode = WAIT['QSGClipNode']
  QSGDefaultRenderContext = WAIT['QSGDefaultRenderContext']
  QSGGeometry = WAIT['QSGGeometry']
  QSGMaterial = WAIT['QSGMaterial']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Renderer(QSGRenderer):
  """
  The cute side of Qt's QSGBatchRenderer::Renderer: a plain Python object
  standing in front of one C++ QSGBatchRenderer::Renderer.

  It is built on the cute 'QSGRenderer', as Qt's QSGBatchRenderer::Renderer
  is built on Qt's QSGRenderer, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGBatchRenderer::Renderer that has a ritual and
  that Python can call so far, 58 names in all: 'nodeChanged', 'render',
  'prepareInline', 'renderInline', 'releaseCachedResources',
  'prepareRenderPass', 'beginRenderPass', 'recordRenderPass',
  'endRenderPass', 'destroyGraphicsResources', 'map', 'unmap',
  'buildRenderListsFromScratch', 'buildRenderListsForTaggedRoots',
  'tagSubRoots', 'buildRenderLists', 'deleteRemovedElements',
  'cleanupBatches', 'prepareOpaqueBatches', 'checkOverlap',
  'prepareAlphaBatches', 'invalidateBatchAndOverlappingRenderOrders',
  'uploadBatch', 'ensurePipelineState', 'dummyTexture',
  'updateMaterialDynamicData', 'updateMaterialStaticData', 'checkLineWidth',
  'prepareRenderMergedBatch', 'renderMergedBatch',
  'prepareRenderUnmergedBatch', 'renderUnmergedBatch',
  'setViewportAndScissors', 'setGraphicsPipeline',
  'applyClipStateToGraphicsState', 'buildStencilPipeline', 'updateClipState',
  'enqueueStencilDraw', 'prepareRhiRenderNode', 'renderRhiRenderNode',
  'setActiveRhiShader', 'changeBatchRoot', 'registerBatchRoot',
  'removeBatchRootFromParent', 'nodeChangedBatchRoot',
  'turnNodeIntoBatchRoot', 'nodeWasTransformed', 'nodeWasRemoved',
  'nodeWasAdded', 'batchRootInfo', 'newBatch', 'invalidateAndRecycleBatch',
  'releaseElement', 'setVisualizationMode',
  'hasVisualizationModeWithContinuousUpdate', 'mergedIndexElemSize',
  'useDepthBuffer', 'setStateForDepthPostPass'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's
  QSGBatchRenderer::Renderer that Python can read are attributes, 29 in all:
  'm_context', 'm_renderMode', 'm_taggedRoots', 'm_nextRenderOrder',
  'm_partialRebuild', 'm_partialRebuildRoot', 'm_forceNoDepthBuffer',
  'm_vboPoolCost', 'm_iboPoolCost', 'm_rebuild', 'm_zRange',
  'm_batchNodeThreshold', 'm_batchVertexThreshold', 'm_srbPoolThreshold',
  'm_bufferPoolSizeLimit', 'm_minimumOrderPadding', 'm_visualizer',
  'm_shaderManager', 'm_currentMaterial', 'm_currentProgram',
  'm_currentShader', 'm_currentClipState', 'm_mainRenderPassContext',
  'm_resourceUpdates', 'm_ubufAlignment', 'm_uint32IndexForRhi', 'm_gstate',
  'm_pstate', 'm_dummyTexture'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGBatchRenderer::Renderer::~Renderer()': the destructor: Python
    never removes a C++ QSGBatchRenderer::Renderer.
  - Qt's 'void QSGBatchRenderer::Renderer::uploadMergedElement(Element *e,
    int vaOffset, char **vertexData, char **zData, char **indexData, void
    *iBasePtr, int *indexCount)': takes a type Python has no way to hand over
    yet.
  - Qt's 'writes the data member ShaderManager::Shader *
    QSGBatchRenderer::Renderer::m_currentShader': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'reads the data member QHash<QSGSamplerDescription, QRhiSampler *>
    QSGBatchRenderer::Renderer::m_samplers': a map of
    'QHash<QSGSamplerDescription, QRhiSampler *>', whose class has no rituals
    of that map, so its cute class makes no kind of map of it.

  What has no ritual
  ------------------

  6 of the 67 functions Qt declares: 6 not a gap.

  What to expect
  --------------

  - The C++ QSGBatchRenderer::Renderer is created at the first use, not by
    'QSGBatchRenderer::Renderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGBatchRenderer::Renderer.
  - Qt tells when it has removed the C++ QSGBatchRenderer::Renderer. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QSGBatchRenderer::Renderer that has no cute function
    yet, 'uploadMergedElement', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QSGBatchRenderer::Renderer, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class RebuildFlag(CuteNum):
    """
    The enum 'QSGBatchRenderer::Renderer::RebuildFlag' of Qt, with the 4
    names Qt gives in it.
    """

    BuildRenderListsForTaggedRoots = Kee[int](1)
    BuildRenderLists = Kee[int](2)
    BuildBatches = Kee[int](4)
    FullRebuild = Kee[int](65535)

  #  The classes Qt writes inside QSGBatchRenderer::Renderer, each a class in
  #  here as in C++.

  class PreparedRenderBatch(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGBatchRenderer::Renderer::PreparedRenderBatch: a
    plain Python object standing in front of one C++
    QSGBatchRenderer::Renderer::PreparedRenderBatch.

    C++ hands a QSGBatchRenderer::Renderer::PreparedRenderBatch around as a
    copy, so every C++ QSGBatchRenderer::Renderer::PreparedRenderBatch behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSGBatchRenderer::Renderer::PreparedRenderBatch yet.
    It can be made from Python, in 2 ways; see '__init__'. The data members
    of Qt's QSGBatchRenderer::Renderer::PreparedRenderBatch that Python can
    read are attributes, 2 in all: 'batch', 'sms'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QSGBatchRenderer::Renderer::PreparedRenderBatch::~PreparedRenderBatch(
      )': the destructor: Python removes its C++
      QSGBatchRenderer::Renderer::PreparedRenderBatch by it, and has no other
      use for it.
    - Qt's 'writes the data member ShaderManager::Shader *
      QSGBatchRenderer::Renderer::PreparedRenderBatch::sms': a data member of
      a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QSGBatchRenderer::Renderer::PreparedRenderBatch is created at
      the first use, not by
      'QSGBatchRenderer::Renderer::PreparedRenderBatch(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGBatchRenderer::Renderer::PreparedRenderBatch
      back gives a copy the ritual made for Python, in a new cute
      QSGBatchRenderer::Renderer::PreparedRenderBatch.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGBatchRenderer::Renderer::PreparedRenderBatch'

    #  Qt's '~QSGBatchRenderer::Renderer::PreparedRenderBatch()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QSGBatchRenderer::Renderer::PreparedRenderBatch behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN16QSGBatchRenderer8Renderer19PreparedRenderBatchD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QSGBatchRenderer::Renderer::PreparedRenderBatch, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    batch = Field()
    sms = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @batch.GET
    def _getBatch(self) -> Optional[QSGBatchRenderer.Batch]:
      """
      Reads Qt's data member 'const QSGBatchRenderer::Batch *
      QSGBatchRenderer::Renderer::PreparedRenderBatch::batch'.
      """
      #  reads the data member const Batch *
      #      QSGBatchRenderer::Renderer::PreparedRenderBatch::batch
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer8Renderer19PreparedRenderBatch5batc'
          'h',
      )
      return QSGBatchRenderer.Batch._cuteAt(address)

    @sms.GET
    def _getSms(self) -> Optional[QSGBatchRenderer.ShaderManagerShader]:
      """
      Reads Qt's data member 'QSGBatchRenderer::ShaderManager::Shader *
      QSGBatchRenderer::Renderer::PreparedRenderBatch::sms'.
      """
      #  reads the data member ShaderManager::Shader *
      #      QSGBatchRenderer::Renderer::PreparedRenderBatch::sms
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer8Renderer19PreparedRenderBatch3sms',
      )
      return QSGBatchRenderer.ShaderManagerShader._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @batch.SET
    def _setBatch(self, value: QSGBatchRenderer.Batch) -> None:
      """
      Writes Qt's data member 'const QSGBatchRenderer::Batch *
      QSGBatchRenderer::Renderer::PreparedRenderBatch::batch'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QSGBatchRenderer.Batch, NoneType)):
        raise TypeException('batch', value, QSGBatchRenderer.Batch, NoneType)
      #  writes the data member const Batch *
      #      QSGBatchRenderer::Renderer::PreparedRenderBatch::batch
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer8Renderer19PreparedRenderBatch5batc'
          'h',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PreparedRenderBatch:
      """
      Gives a new QSGBatchRenderer::Renderer::PreparedRenderBatch made by
      Qt's copy constructor: a C++
      QSGBatchRenderer::Renderer::PreparedRenderBatch of its own, which
      Python owns, holding what this one holds.
      """
      return Renderer.PreparedRenderBatch(self)

    def __deepcopy__(self, memo: dict) -> PreparedRenderBatch:
      """As '__copy__': C++ copies a QSGBatchRenderer::Renderer::PreparedRenderBatch whole."""
      return Renderer.PreparedRenderBatch(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGBatchRenderer::Renderer::PreparedRenderBatch::PreparedRenderBatch(
      )', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-renderer-preparedrenderbatch.html
      """
      #  QSGBatchRenderer::Renderer::PreparedRenderBatch::
      #      PreparedRenderBatch()
      self._noteCreation(
          Renderer.PreparedRenderBatch, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN16QSGBatchRenderer8Renderer19PreparedRenderBatchC1E'
              'v',
          ))

    @overload(THIS)
    def __init__(self, other: Renderer.PreparedRenderBatch) -> None:
      """
      Notes what was given, for Qt's
      'QSGBatchRenderer::Renderer::PreparedRenderBatch::PreparedRenderBatch(
      const QSGBatchRenderer::Renderer::PreparedRenderBatch &other)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-renderer-preparedrenderbatch.html

      Parameters
      ----------

      other : Renderer.PreparedRenderBatch
        Passed on as a value: Qt reads the C++
        QSGBatchRenderer::Renderer::PreparedRenderBatch, which stays Python's
        own.
      """
      #  QSGBatchRenderer::Renderer::PreparedRenderBatch::
      #      PreparedRenderBatch(const
      #      QSGBatchRenderer::Renderer::PreparedRenderBatch &other)
      self._noteCreation(
          Renderer.PreparedRenderBatch, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN16QSGBatchRenderer8Renderer19PreparedRenderBatchC1E'
              'RKS1_',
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

  class RenderPassContext(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGBatchRenderer::Renderer::RenderPassContext: a
    plain Python object standing in front of one C++
    QSGBatchRenderer::Renderer::RenderPassContext.

    C++ hands a QSGBatchRenderer::Renderer::RenderPassContext around as a
    copy, so every C++ QSGBatchRenderer::Renderer::RenderPassContext behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSGBatchRenderer::Renderer::RenderPassContext yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QSGBatchRenderer::Renderer::RenderPassContext that Python can read
    are attributes, 8 in all: 'valid', 'timer', 'timeRenderLists',
    'timePrepareOpaque', 'timePrepareAlpha', 'timeSorting',
    'timeUploadOpaque', 'timeUploadAlpha'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QSGBatchRenderer::Renderer::RenderPassContext::~RenderPassContext()':
      the destructor: Python removes its C++
      QSGBatchRenderer::Renderer::RenderPassContext by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QSGBatchRenderer::Renderer::RenderPassContext is created at the
      first use, not by 'QSGBatchRenderer::Renderer::RenderPassContext(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGBatchRenderer::Renderer::RenderPassContext back
      gives a copy the ritual made for Python, in a new cute
      QSGBatchRenderer::Renderer::RenderPassContext.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGBatchRenderer::Renderer::RenderPassContext'

    #  Qt's '~QSGBatchRenderer::Renderer::RenderPassContext()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QSGBatchRenderer::Renderer::RenderPassContext behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN16QSGBatchRenderer8Renderer17RenderPassContextD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QSGBatchRenderer::Renderer::RenderPassContext, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    valid = Field()
    timer = Field()
    timeRenderLists = Field()
    timePrepareOpaque = Field()
    timePrepareAlpha = Field()
    timeSorting = Field()
    timeUploadOpaque = Field()
    timeUploadAlpha = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @valid.GET
    def _getValid(self) -> bool:
      """
      Reads Qt's data member 'bool
      QSGBatchRenderer::Renderer::RenderPassContext::valid'.
      """
      #  reads the data member bool
      #      QSGBatchRenderer::Renderer::RenderPassContext::valid
      return self.uglySide.call(
          'ritual_get_16QSGBatchRenderer8Renderer17RenderPassContext5valid',
      )

    @timer.GET
    def _getTimer(self) -> QElapsedTimer:
      """
      Reads Qt's data member 'QElapsedTimer
      QSGBatchRenderer::Renderer::RenderPassContext::timer' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSGBatchRenderer::Renderer::RenderPassContext. It keeps
      this object alive while it is held.
      """
      #  reads the data member QElapsedTimer
      #      QSGBatchRenderer::Renderer::RenderPassContext::timer
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer8Renderer17RenderPassContext5timer',
      )
      from ..QtCore import QElapsedTimer
      return QElapsedTimer._cuteInside(address, self)

    @timeRenderLists.GET
    def _getTimeRenderLists(self) -> int:
      """
      Reads Qt's data member 'quint64
      QSGBatchRenderer::Renderer::RenderPassContext::timeRenderLists'.
      """
      #  reads the data member quint64
      #      QSGBatchRenderer::Renderer::RenderPassContext::timeRenderLists
      return self.uglySide.call(
          'ritual_get_16QSGBatchRenderer8Renderer17RenderPassContext15timeR'
          'enderLists',
      )

    @timePrepareOpaque.GET
    def _getTimePrepareOpaque(self) -> int:
      """
      Reads Qt's data member 'quint64
      QSGBatchRenderer::Renderer::RenderPassContext::timePrepareOpaque'.
      """
      #  reads the data member quint64
      #      QSGBatchRenderer::Renderer::RenderPassContext::timePrepareOpaque
      return self.uglySide.call(
          'ritual_get_16QSGBatchRenderer8Renderer17RenderPassContext17timeP'
          'repareOpaque',
      )

    @timePrepareAlpha.GET
    def _getTimePrepareAlpha(self) -> int:
      """
      Reads Qt's data member 'quint64
      QSGBatchRenderer::Renderer::RenderPassContext::timePrepareAlpha'.
      """
      #  reads the data member quint64
      #      QSGBatchRenderer::Renderer::RenderPassContext::timePrepareAlpha
      return self.uglySide.call(
          'ritual_get_16QSGBatchRenderer8Renderer17RenderPassContext16timeP'
          'repareAlpha',
      )

    @timeSorting.GET
    def _getTimeSorting(self) -> int:
      """
      Reads Qt's data member 'quint64
      QSGBatchRenderer::Renderer::RenderPassContext::timeSorting'.
      """
      #  reads the data member quint64
      #      QSGBatchRenderer::Renderer::RenderPassContext::timeSorting
      return self.uglySide.call(
          'ritual_get_16QSGBatchRenderer8Renderer17RenderPassContext11timeS'
          'orting',
      )

    @timeUploadOpaque.GET
    def _getTimeUploadOpaque(self) -> int:
      """
      Reads Qt's data member 'quint64
      QSGBatchRenderer::Renderer::RenderPassContext::timeUploadOpaque'.
      """
      #  reads the data member quint64
      #      QSGBatchRenderer::Renderer::RenderPassContext::timeUploadOpaque
      return self.uglySide.call(
          'ritual_get_16QSGBatchRenderer8Renderer17RenderPassContext16timeU'
          'ploadOpaque',
      )

    @timeUploadAlpha.GET
    def _getTimeUploadAlpha(self) -> int:
      """
      Reads Qt's data member 'quint64
      QSGBatchRenderer::Renderer::RenderPassContext::timeUploadAlpha'.
      """
      #  reads the data member quint64
      #      QSGBatchRenderer::Renderer::RenderPassContext::timeUploadAlpha
      return self.uglySide.call(
          'ritual_get_16QSGBatchRenderer8Renderer17RenderPassContext15timeU'
          'ploadAlpha',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @valid.SET
    def _setValid(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QSGBatchRenderer::Renderer::RenderPassContext::valid'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('valid', value, bool)
      #  writes the data member bool
      #      QSGBatchRenderer::Renderer::RenderPassContext::valid
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer8Renderer17RenderPassContext5valid',
          value,
      )

    @timer.SET
    def _setTimer(self, value: QElapsedTimer) -> None:
      """
      Writes Qt's data member 'QElapsedTimer
      QSGBatchRenderer::Renderer::RenderPassContext::timer'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QElapsedTimer
      if not isinstance(value, QElapsedTimer):
        raise TypeException('timer', value, QElapsedTimer)
      #  writes the data member QElapsedTimer
      #      QSGBatchRenderer::Renderer::RenderPassContext::timer
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer8Renderer17RenderPassContext5timer',
          self._valueOf(value),
      )

    @timeRenderLists.SET
    def _setTimeRenderLists(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QSGBatchRenderer::Renderer::RenderPassContext::timeRenderLists'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('timeRenderLists', value, int)
      #  writes the data member quint64
      #      QSGBatchRenderer::Renderer::RenderPassContext::timeRenderLists
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer8Renderer17RenderPassContext15timeR'
          'enderLists',
          value,
      )

    @timePrepareOpaque.SET
    def _setTimePrepareOpaque(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QSGBatchRenderer::Renderer::RenderPassContext::timePrepareOpaque'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('timePrepareOpaque', value, int)
      #  writes the data member quint64
      #      QSGBatchRenderer::Renderer::RenderPassContext::timePrepareOpaque
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer8Renderer17RenderPassContext17timeP'
          'repareOpaque',
          value,
      )

    @timePrepareAlpha.SET
    def _setTimePrepareAlpha(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QSGBatchRenderer::Renderer::RenderPassContext::timePrepareAlpha'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('timePrepareAlpha', value, int)
      #  writes the data member quint64
      #      QSGBatchRenderer::Renderer::RenderPassContext::timePrepareAlpha
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer8Renderer17RenderPassContext16timeP'
          'repareAlpha',
          value,
      )

    @timeSorting.SET
    def _setTimeSorting(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QSGBatchRenderer::Renderer::RenderPassContext::timeSorting'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('timeSorting', value, int)
      #  writes the data member quint64
      #      QSGBatchRenderer::Renderer::RenderPassContext::timeSorting
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer8Renderer17RenderPassContext11timeS'
          'orting',
          value,
      )

    @timeUploadOpaque.SET
    def _setTimeUploadOpaque(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QSGBatchRenderer::Renderer::RenderPassContext::timeUploadOpaque'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('timeUploadOpaque', value, int)
      #  writes the data member quint64
      #      QSGBatchRenderer::Renderer::RenderPassContext::timeUploadOpaque
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer8Renderer17RenderPassContext16timeU'
          'ploadOpaque',
          value,
      )

    @timeUploadAlpha.SET
    def _setTimeUploadAlpha(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QSGBatchRenderer::Renderer::RenderPassContext::timeUploadAlpha'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('timeUploadAlpha', value, int)
      #  writes the data member quint64
      #      QSGBatchRenderer::Renderer::RenderPassContext::timeUploadAlpha
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer8Renderer17RenderPassContext15timeU'
          'ploadAlpha',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> RenderPassContext:
      """
      Gives a new QSGBatchRenderer::Renderer::RenderPassContext made by Qt's
      copy constructor: a C++ QSGBatchRenderer::Renderer::RenderPassContext
      of its own, which Python owns, holding what this one holds.
      """
      return Renderer.RenderPassContext(self)

    def __deepcopy__(self, memo: dict) -> RenderPassContext:
      """As '__copy__': C++ copies a QSGBatchRenderer::Renderer::RenderPassContext whole."""
      return Renderer.RenderPassContext(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGBatchRenderer::Renderer::RenderPassContext::RenderPassContext()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-renderer-renderpasscontext.html
      """
      #  QSGBatchRenderer::Renderer::RenderPassContext::RenderPassContext()
      self._noteCreation(
          Renderer.RenderPassContext, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN16QSGBatchRenderer8Renderer17RenderPassContextC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Renderer.RenderPassContext) -> None:
      """
      Notes what was given, for Qt's
      'QSGBatchRenderer::Renderer::RenderPassContext::RenderPassContext(const
      QSGBatchRenderer::Renderer::RenderPassContext &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-renderer-renderpasscontext.html

      Parameters
      ----------

      other : Renderer.RenderPassContext
        Passed on as a value: Qt reads the C++
        QSGBatchRenderer::Renderer::RenderPassContext, which stays Python's
        own.
      """
      #  QSGBatchRenderer::Renderer::RenderPassContext::
      #      RenderPassContext(const
      #      QSGBatchRenderer::Renderer::RenderPassContext &other)
      self._noteCreation(
          Renderer.RenderPassContext, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN16QSGBatchRenderer8Renderer17RenderPassContextC1ERK'
              'S1_',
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

  class StencilClipCommonData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGBatchRenderer::Renderer::StencilClipCommonData:
    a plain Python object standing in front of one C++
    QSGBatchRenderer::Renderer::StencilClipCommonData.

    C++ hands a QSGBatchRenderer::Renderer::StencilClipCommonData around as a
    copy, so every C++ QSGBatchRenderer::Renderer::StencilClipCommonData
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QSGBatchRenderer::Renderer::StencilClipCommonData
    that has a ritual and that Python can call so far, 1 name in all:
    'reset'. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QSGBatchRenderer::Renderer::StencilClipCommonData that
    Python can read are attributes, 6 in all: 'replacePs', 'incrPs', 'vs',
    'fs', 'inputLayout', 'topology'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGBatchRenderer::Renderer::StencilClipCommonData::
      ~StencilClipCommonData()': the destructor: Python removes its C++
      QSGBatchRenderer::Renderer::StencilClipCommonData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSGBatchRenderer::Renderer::StencilClipCommonData is created at
      the first use, not by
      'QSGBatchRenderer::Renderer::StencilClipCommonData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGBatchRenderer::Renderer::StencilClipCommonData
      back gives a copy the ritual made for Python, in a new cute
      QSGBatchRenderer::Renderer::StencilClipCommonData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGBatchRenderer::Renderer::StencilClipCommonData'

    #  Qt's '~QSGBatchRenderer::Renderer::StencilClipCommonData()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QSGBatchRenderer::Renderer::StencilClipCommonData behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN16QSGBatchRenderer8Renderer21StencilClipCommonDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QSGBatchRenderer::Renderer::StencilClipCommonData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    replacePs = Field()
    incrPs = Field()
    vs = Field()
    fs = Field()
    inputLayout = Field()
    topology = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @replacePs.GET
    def _getReplacePs(self) -> Optional[QRhiGraphicsPipeline]:
      """
      Reads Qt's data member 'QRhiGraphicsPipeline *
      QSGBatchRenderer::Renderer::StencilClipCommonData::replacePs'.
      """
      #  reads the data member QRhiGraphicsPipeline *
      #      QSGBatchRenderer::Renderer::StencilClipCommonData::replacePs
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer8Renderer21StencilClipCommonData9re'
          'placePs',
      )
      return QRhiGraphicsPipeline._cuteAt(address)

    @incrPs.GET
    def _getIncrPs(self) -> Optional[QRhiGraphicsPipeline]:
      """
      Reads Qt's data member 'QRhiGraphicsPipeline *
      QSGBatchRenderer::Renderer::StencilClipCommonData::incrPs'.
      """
      #  reads the data member QRhiGraphicsPipeline *
      #      QSGBatchRenderer::Renderer::StencilClipCommonData::incrPs
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer8Renderer21StencilClipCommonData6in'
          'crPs',
      )
      return QRhiGraphicsPipeline._cuteAt(address)

    @vs.GET
    def _getVs(self) -> QShader:
      """
      Reads Qt's data member 'QShader
      QSGBatchRenderer::Renderer::StencilClipCommonData::vs' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QSGBatchRenderer::Renderer::StencilClipCommonData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QShader
      #      QSGBatchRenderer::Renderer::StencilClipCommonData::vs
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer8Renderer21StencilClipCommonData2vs',
      )
      from ..QtGui import QShader
      return QShader._cuteInside(address, self)

    @fs.GET
    def _getFs(self) -> QShader:
      """
      Reads Qt's data member 'QShader
      QSGBatchRenderer::Renderer::StencilClipCommonData::fs' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QSGBatchRenderer::Renderer::StencilClipCommonData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QShader
      #      QSGBatchRenderer::Renderer::StencilClipCommonData::fs
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer8Renderer21StencilClipCommonData2fs',
      )
      from ..QtGui import QShader
      return QShader._cuteInside(address, self)

    @inputLayout.GET
    def _getInputLayout(self) -> QRhiVertexInputLayout:
      """
      Reads Qt's data member 'QRhiVertexInputLayout
      QSGBatchRenderer::Renderer::StencilClipCommonData::inputLayout' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      QSGBatchRenderer::Renderer::StencilClipCommonData. It keeps this object
      alive while it is held.
      """
      #  reads the data member QRhiVertexInputLayout
      #      QSGBatchRenderer::Renderer::StencilClipCommonData::inputLayout
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer8Renderer21StencilClipCommonData11i'
          'nputLayout',
      )
      from ..QtGui import QRhiVertexInputLayout
      return QRhiVertexInputLayout._cuteInside(address, self)

    @topology.GET
    def _getTopology(self) -> QRhiGraphicsPipeline.Topology:
      """
      Reads Qt's data member 'QRhiGraphicsPipeline::Topology
      QSGBatchRenderer::Renderer::StencilClipCommonData::topology'.
      """
      #  reads the data member QRhiGraphicsPipeline::Topology
      #      QSGBatchRenderer::Renderer::StencilClipCommonData::topology
      return QRhiGraphicsPipeline.Topology(self.uglySide.call(
          'ritual_get_16QSGBatchRenderer8Renderer21StencilClipCommonData8to'
          'pology',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @replacePs.SET
    def _setReplacePs(self, value: QRhiGraphicsPipeline) -> None:
      """
      Writes Qt's data member 'QRhiGraphicsPipeline *
      QSGBatchRenderer::Renderer::StencilClipCommonData::replacePs'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QRhiGraphicsPipeline, NoneType)):
        raise TypeException(
            'replacePs', value, QRhiGraphicsPipeline, NoneType)
      #  writes the data member QRhiGraphicsPipeline *
      #      QSGBatchRenderer::Renderer::StencilClipCommonData::replacePs
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer8Renderer21StencilClipCommonData9re'
          'placePs',
          self._addressOf(value),
      )

    @incrPs.SET
    def _setIncrPs(self, value: QRhiGraphicsPipeline) -> None:
      """
      Writes Qt's data member 'QRhiGraphicsPipeline *
      QSGBatchRenderer::Renderer::StencilClipCommonData::incrPs'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QRhiGraphicsPipeline, NoneType)):
        raise TypeException('incrPs', value, QRhiGraphicsPipeline, NoneType)
      #  writes the data member QRhiGraphicsPipeline *
      #      QSGBatchRenderer::Renderer::StencilClipCommonData::incrPs
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer8Renderer21StencilClipCommonData6in'
          'crPs',
          self._addressOf(value),
      )

    @vs.SET
    def _setVs(self, value: QShader) -> None:
      """
      Writes Qt's data member 'QShader
      QSGBatchRenderer::Renderer::StencilClipCommonData::vs'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QShader
      if not isinstance(value, QShader):
        raise TypeException('vs', value, QShader)
      #  writes the data member QShader
      #      QSGBatchRenderer::Renderer::StencilClipCommonData::vs
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer8Renderer21StencilClipCommonData2vs',
          self._valueOf(value),
      )

    @fs.SET
    def _setFs(self, value: QShader) -> None:
      """
      Writes Qt's data member 'QShader
      QSGBatchRenderer::Renderer::StencilClipCommonData::fs'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QShader
      if not isinstance(value, QShader):
        raise TypeException('fs', value, QShader)
      #  writes the data member QShader
      #      QSGBatchRenderer::Renderer::StencilClipCommonData::fs
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer8Renderer21StencilClipCommonData2fs',
          self._valueOf(value),
      )

    @inputLayout.SET
    def _setInputLayout(self, value: QRhiVertexInputLayout) -> None:
      """
      Writes Qt's data member 'QRhiVertexInputLayout
      QSGBatchRenderer::Renderer::StencilClipCommonData::inputLayout'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiVertexInputLayout
      if not isinstance(value, QRhiVertexInputLayout):
        raise TypeException('inputLayout', value, QRhiVertexInputLayout)
      #  writes the data member QRhiVertexInputLayout
      #      QSGBatchRenderer::Renderer::StencilClipCommonData::inputLayout
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer8Renderer21StencilClipCommonData11i'
          'nputLayout',
          self._valueOf(value),
      )

    @topology.SET
    def _setTopology(self, value: QRhiGraphicsPipeline.Topology) -> None:
      """
      Writes Qt's data member 'QRhiGraphicsPipeline::Topology
      QSGBatchRenderer::Renderer::StencilClipCommonData::topology'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QRhiGraphicsPipeline.Topology):
        raise TypeException('topology', value, QRhiGraphicsPipeline.Topology)
      #  writes the data member QRhiGraphicsPipeline::Topology
      #      QSGBatchRenderer::Renderer::StencilClipCommonData::topology
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer8Renderer21StencilClipCommonData8to'
          'pology',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> StencilClipCommonData:
      """
      Gives a new QSGBatchRenderer::Renderer::StencilClipCommonData made by
      Qt's copy constructor: a C++
      QSGBatchRenderer::Renderer::StencilClipCommonData of its own, which
      Python owns, holding what this one holds.
      """
      return Renderer.StencilClipCommonData(self)

    def __deepcopy__(self, memo: dict) -> StencilClipCommonData:
      """As '__copy__': C++ copies a QSGBatchRenderer::Renderer::StencilClipCommonData whole."""
      return Renderer.StencilClipCommonData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGBatchRenderer::Renderer::StencilClipCommonData::
      StencilClipCommonData()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-renderer-stencilclipcommondata.html
      """
      #  QSGBatchRenderer::Renderer::StencilClipCommonData::
      #      StencilClipCommonData()
      self._noteCreation(
          Renderer.StencilClipCommonData, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN16QSGBatchRenderer8Renderer21StencilClipCommonDataC'
              '1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Renderer.StencilClipCommonData) -> None:
      """
      Notes what was given, for Qt's
      'QSGBatchRenderer::Renderer::StencilClipCommonData::
      StencilClipCommonData(const
      QSGBatchRenderer::Renderer::StencilClipCommonData &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-renderer-stencilclipcommondata.html

      Parameters
      ----------

      other : Renderer.StencilClipCommonData
        Passed on as a value: Qt reads the C++
        QSGBatchRenderer::Renderer::StencilClipCommonData, which stays
        Python's own.
      """
      #  QSGBatchRenderer::Renderer::StencilClipCommonData::
      #      StencilClipCommonData(const
      #      QSGBatchRenderer::Renderer::StencilClipCommonData &other)
      self._noteCreation(
          Renderer.StencilClipCommonData, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN16QSGBatchRenderer8Renderer21StencilClipCommonDataC'
              '1ERKS1_',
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

    def reset(self) -> None:
      """
      Calls Qt's 'void
      QSGBatchRenderer::Renderer::StencilClipCommonData::reset()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-renderer-stencilclipcommondata.html
      """
      #  void QSGBatchRenderer::Renderer::StencilClipCommonData::reset()
      self.uglySide.call(
          'ritual_ZN16QSGBatchRenderer8Renderer21StencilClipCommonData5rese'
          'tEv',
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGBatchRenderer::Renderer'

  #  What C++ makes a QSGBatchRenderer::Renderer of, unasked, where a
  #  QSGBatchRenderer::Renderer is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QSGBatchRenderer::Renderer is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QSGDefaultRenderContext',)

  #  A C++ QSGBatchRenderer::Renderer Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGBatchRenderer_Renderer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGBatchRenderer::Renderer, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_context = Field()
  m_renderMode = Field()
  m_taggedRoots = Field()
  m_nextRenderOrder = Field()
  m_partialRebuild = Field()
  m_partialRebuildRoot = Field()
  m_forceNoDepthBuffer = Field()
  m_vboPoolCost = Field()
  m_iboPoolCost = Field()
  m_rebuild = Field()
  m_zRange = Field()
  m_batchNodeThreshold = Field()
  m_batchVertexThreshold = Field()
  m_srbPoolThreshold = Field()
  m_bufferPoolSizeLimit = Field()
  m_minimumOrderPadding = Field()
  m_visualizer = Field()
  m_shaderManager = Field()
  m_currentMaterial = Field()
  m_currentProgram = Field()
  m_currentShader = Field()
  m_currentClipState = Field()
  m_mainRenderPassContext = Field()
  m_resourceUpdates = Field()
  m_ubufAlignment = Field()
  m_uint32IndexForRhi = Field()
  m_gstate = Field()
  m_pstate = Field()
  m_dummyTexture = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_context.GET
  def _getM_context(self) -> Optional[QSGDefaultRenderContext]:
    """
    Reads Qt's data member 'QSGDefaultRenderContext *
    QSGBatchRenderer::Renderer::m_context'.
    """
    #  reads the data member QSGDefaultRenderContext *
    #      QSGBatchRenderer::Renderer::m_context
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer9m_context',
    )
    from . import QSGDefaultRenderContext
    return QSGDefaultRenderContext._cuteAt(address)

  @m_renderMode.GET
  def _getM_renderMode(self) -> QSGRendererInterface.RenderMode:
    """
    Reads Qt's data member 'QSGRendererInterface::RenderMode
    QSGBatchRenderer::Renderer::m_renderMode'.
    """
    #  reads the data member QSGRendererInterface::RenderMode
    #      QSGBatchRenderer::Renderer::m_renderMode
    return QSGRendererInterface.RenderMode(self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer12m_renderMode',
    ))

  @m_taggedRoots.GET
  def _getM_taggedRoots(self) -> QSet[QSGBatchRenderer.Node]:
    """
    Reads Qt's data member 'QSet<QSGBatchRenderer::Node *>
    QSGBatchRenderer::Renderer::m_taggedRoots' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSGBatchRenderer::Renderer. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<Node *>
    #      QSGBatchRenderer::Renderer::m_taggedRoots
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer13m_taggedRoots',
    )
    return QSet[QSGBatchRenderer.Node]._cuteInside(address, self)

  @m_nextRenderOrder.GET
  def _getM_nextRenderOrder(self) -> int:
    """
    Reads Qt's data member 'int
    QSGBatchRenderer::Renderer::m_nextRenderOrder'.
    """
    #  reads the data member int
    #      QSGBatchRenderer::Renderer::m_nextRenderOrder
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer17m_nextRenderOrder',
    )

  @m_partialRebuild.GET
  def _getM_partialRebuild(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSGBatchRenderer::Renderer::m_partialRebuild'.
    """
    #  reads the data member bool
    #      QSGBatchRenderer::Renderer::m_partialRebuild
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer16m_partialRebuild',
    )

  @m_partialRebuildRoot.GET
  def _getM_partialRebuildRoot(self) -> Optional[QSGNode]:
    """
    Reads Qt's data member 'QSGNode *
    QSGBatchRenderer::Renderer::m_partialRebuildRoot'.
    """
    #  reads the data member QSGNode *
    #      QSGBatchRenderer::Renderer::m_partialRebuildRoot
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer20m_partialRebuildRoot',
    )
    return QSGNode._cuteAt(address)

  @m_forceNoDepthBuffer.GET
  def _getM_forceNoDepthBuffer(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSGBatchRenderer::Renderer::m_forceNoDepthBuffer'.
    """
    #  reads the data member bool
    #      QSGBatchRenderer::Renderer::m_forceNoDepthBuffer
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer20m_forceNoDepthBuffer',
    )

  @m_vboPoolCost.GET
  def _getM_vboPoolCost(self) -> int:
    """
    Reads Qt's data member 'quint32
    QSGBatchRenderer::Renderer::m_vboPoolCost'.
    """
    #  reads the data member quint32
    #      QSGBatchRenderer::Renderer::m_vboPoolCost
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer13m_vboPoolCost',
    )

  @m_iboPoolCost.GET
  def _getM_iboPoolCost(self) -> int:
    """
    Reads Qt's data member 'quint32
    QSGBatchRenderer::Renderer::m_iboPoolCost'.
    """
    #  reads the data member quint32
    #      QSGBatchRenderer::Renderer::m_iboPoolCost
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer13m_iboPoolCost',
    )

  @m_rebuild.GET
  def _getM_rebuild(self) -> int:
    """
    Reads Qt's data member 'uint QSGBatchRenderer::Renderer::m_rebuild'.
    """
    #  reads the data member uint QSGBatchRenderer::Renderer::m_rebuild
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer9m_rebuild',
    )

  @m_zRange.GET
  def _getM_zRange(self) -> float:
    """
    Reads Qt's data member 'qreal QSGBatchRenderer::Renderer::m_zRange'.
    """
    #  reads the data member qreal QSGBatchRenderer::Renderer::m_zRange
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer8m_zRange',
    )

  @m_batchNodeThreshold.GET
  def _getM_batchNodeThreshold(self) -> int:
    """
    Reads Qt's data member 'int
    QSGBatchRenderer::Renderer::m_batchNodeThreshold'.
    """
    #  reads the data member int
    #      QSGBatchRenderer::Renderer::m_batchNodeThreshold
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer20m_batchNodeThreshold',
    )

  @m_batchVertexThreshold.GET
  def _getM_batchVertexThreshold(self) -> int:
    """
    Reads Qt's data member 'int
    QSGBatchRenderer::Renderer::m_batchVertexThreshold'.
    """
    #  reads the data member int
    #      QSGBatchRenderer::Renderer::m_batchVertexThreshold
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer22m_batchVertexThreshold',
    )

  @m_srbPoolThreshold.GET
  def _getM_srbPoolThreshold(self) -> int:
    """
    Reads Qt's data member 'int
    QSGBatchRenderer::Renderer::m_srbPoolThreshold'.
    """
    #  reads the data member int
    #      QSGBatchRenderer::Renderer::m_srbPoolThreshold
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer18m_srbPoolThreshold',
    )

  @m_bufferPoolSizeLimit.GET
  def _getM_bufferPoolSizeLimit(self) -> int:
    """
    Reads Qt's data member 'int
    QSGBatchRenderer::Renderer::m_bufferPoolSizeLimit'.
    """
    #  reads the data member int
    #      QSGBatchRenderer::Renderer::m_bufferPoolSizeLimit
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer21m_bufferPoolSizeLimit',
    )

  @m_minimumOrderPadding.GET
  def _getM_minimumOrderPadding(self) -> int:
    """
    Reads Qt's data member 'int
    QSGBatchRenderer::Renderer::m_minimumOrderPadding'.
    """
    #  reads the data member int
    #      QSGBatchRenderer::Renderer::m_minimumOrderPadding
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer21m_minimumOrderPadding',
    )

  @m_visualizer.GET
  def _getM_visualizer(self) -> Optional[QSGBatchRenderer.Visualizer]:
    """
    Reads Qt's data member 'QSGBatchRenderer::Visualizer *
    QSGBatchRenderer::Renderer::m_visualizer'.
    """
    #  reads the data member Visualizer *
    #      QSGBatchRenderer::Renderer::m_visualizer
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer12m_visualizer',
    )
    return QSGBatchRenderer.Visualizer._cuteAt(address)

  @m_shaderManager.GET
  def _getM_shaderManager(self) -> Optional[QSGBatchRenderer.ShaderManager]:
    """
    Reads Qt's data member 'QSGBatchRenderer::ShaderManager *
    QSGBatchRenderer::Renderer::m_shaderManager'.
    """
    #  reads the data member ShaderManager *
    #      QSGBatchRenderer::Renderer::m_shaderManager
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer15m_shaderManager',
    )
    return QSGBatchRenderer.ShaderManager._cuteAt(address)

  @m_currentMaterial.GET
  def _getM_currentMaterial(self) -> Optional[QSGMaterial]:
    """
    Reads Qt's data member 'QSGMaterial *
    QSGBatchRenderer::Renderer::m_currentMaterial'.
    """
    #  reads the data member QSGMaterial *
    #      QSGBatchRenderer::Renderer::m_currentMaterial
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer17m_currentMaterial',
    )
    from . import QSGMaterial
    return QSGMaterial._cuteAt(address)

  @m_currentProgram.GET
  def _getM_currentProgram(self) -> Optional[QSGMaterialShader]:
    """
    Reads Qt's data member 'QSGMaterialShader *
    QSGBatchRenderer::Renderer::m_currentProgram'.
    """
    #  reads the data member QSGMaterialShader *
    #      QSGBatchRenderer::Renderer::m_currentProgram
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer16m_currentProgram',
    )
    return QSGMaterialShader._cuteAt(address)

  @m_currentShader.GET
  def _getM_currentShader(
      self,
  ) -> Optional[QSGBatchRenderer.ShaderManagerShader]:
    """
    Reads Qt's data member 'QSGBatchRenderer::ShaderManager::Shader *
    QSGBatchRenderer::Renderer::m_currentShader'.
    """
    #  reads the data member ShaderManager::Shader *
    #      QSGBatchRenderer::Renderer::m_currentShader
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer15m_currentShader',
    )
    return QSGBatchRenderer.ShaderManagerShader._cuteAt(address)

  @m_currentClipState.GET
  def _getM_currentClipState(self) -> QSGBatchRenderer.ClipState:
    """
    Reads Qt's data member 'QSGBatchRenderer::ClipState
    QSGBatchRenderer::Renderer::m_currentClipState' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGBatchRenderer::Renderer. It keeps this object alive while it is held.
    """
    #  reads the data member ClipState
    #      QSGBatchRenderer::Renderer::m_currentClipState
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer18m_currentClipState',
    )
    return QSGBatchRenderer.ClipState._cuteInside(address, self)

  @m_mainRenderPassContext.GET
  def _getM_mainRenderPassContext(self) -> RenderPassContext:
    """
    Reads Qt's data member 'QSGBatchRenderer::Renderer::RenderPassContext
    QSGBatchRenderer::Renderer::m_mainRenderPassContext' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSGBatchRenderer::Renderer. It keeps this object alive while it is
    held.
    """
    #  reads the data member RenderPassContext
    #      QSGBatchRenderer::Renderer::m_mainRenderPassContext
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer23m_mainRenderPassContext',
    )
    return QSGBatchRenderer.Renderer.RenderPassContext._cuteInside(address, self)

  @m_resourceUpdates.GET
  def _getM_resourceUpdates(self) -> Optional[QRhiResourceUpdateBatch]:
    """
    Reads Qt's data member 'QRhiResourceUpdateBatch *
    QSGBatchRenderer::Renderer::m_resourceUpdates'.
    """
    #  reads the data member QRhiResourceUpdateBatch *
    #      QSGBatchRenderer::Renderer::m_resourceUpdates
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer17m_resourceUpdates',
    )
    from ..QtGui import QRhiResourceUpdateBatch
    return QRhiResourceUpdateBatch._cuteAt(address)

  @m_ubufAlignment.GET
  def _getM_ubufAlignment(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGBatchRenderer::Renderer::m_ubufAlignment'.
    """
    #  reads the data member uint QSGBatchRenderer::Renderer::m_ubufAlignment
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer15m_ubufAlignment',
    )

  @m_uint32IndexForRhi.GET
  def _getM_uint32IndexForRhi(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSGBatchRenderer::Renderer::m_uint32IndexForRhi'.
    """
    #  reads the data member bool
    #      QSGBatchRenderer::Renderer::m_uint32IndexForRhi
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer19m_uint32IndexForRhi',
    )

  @m_gstate.GET
  def _getM_gstate(self) -> QSGBatchRenderer.GraphicsState:
    """
    Reads Qt's data member 'QSGBatchRenderer::GraphicsState
    QSGBatchRenderer::Renderer::m_gstate' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSGBatchRenderer::Renderer. It keeps this object alive while it is held.
    """
    #  reads the data member GraphicsState
    #      QSGBatchRenderer::Renderer::m_gstate
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer8m_gstate',
    )
    return QSGBatchRenderer.GraphicsState._cuteInside(address, self)

  @m_pstate.GET
  def _getM_pstate(self) -> QSGBatchRenderer.RenderPassState:
    """
    Reads Qt's data member 'QSGBatchRenderer::RenderPassState
    QSGBatchRenderer::Renderer::m_pstate' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSGBatchRenderer::Renderer. It keeps this object alive while it is held.
    """
    #  reads the data member RenderPassState
    #      QSGBatchRenderer::Renderer::m_pstate
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer8m_pstate',
    )
    return QSGBatchRenderer.RenderPassState._cuteInside(address, self)

  @m_dummyTexture.GET
  def _getM_dummyTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QSGBatchRenderer::Renderer::m_dummyTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QSGBatchRenderer::Renderer::m_dummyTexture
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer8Renderer14m_dummyTexture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def hasVisualizationModeWithContinuousUpdate(self) -> bool:
    """
    Calls Qt's 'bool
    QSGBatchRenderer::Renderer::hasVisualizationModeWithContinuousUpdate()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html
    """
    #  bool QSGBatchRenderer::Renderer::
    #      hasVisualizationModeWithContinuousUpdate() const
    ritual = (
        'ritual_ZNK16QSGBatchRenderer8Renderer40hasVisualizationModeWithCon'
        'tinuousUpdateEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK16QSGBatchRenderer8Renderer40hasVisualizationModeW'
          'ithContinuousUpdateEv')
    return self.uglySide.call(ritual)

  def mergedIndexElemSize(self) -> int:
    """
    Calls Qt's 'int QSGBatchRenderer::Renderer::mergedIndexElemSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#mergedIndexElemSize
    """
    #  int QSGBatchRenderer::Renderer::mergedIndexElemSize() const
    return self.uglySide.call(
        'ritual_ZNK16QSGBatchRenderer8Renderer19mergedIndexElemSizeEv',
    )

  def useDepthBuffer(self) -> bool:
    """
    Calls Qt's 'bool QSGBatchRenderer::Renderer::useDepthBuffer() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#useDepthBuffer
    """
    #  bool QSGBatchRenderer::Renderer::useDepthBuffer() const
    return self.uglySide.call(
        'ritual_ZNK16QSGBatchRenderer8Renderer14useDepthBufferEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_context.SET
  def _setM_context(self, value: QSGDefaultRenderContext) -> None:
    """
    Writes Qt's data member 'QSGDefaultRenderContext *
    QSGBatchRenderer::Renderer::m_context'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSGDefaultRenderContext
    if not isinstance(value, (QSGDefaultRenderContext, NoneType)):
      raise TypeException(
          'm_context', value, QSGDefaultRenderContext, NoneType)
    #  writes the data member QSGDefaultRenderContext *
    #      QSGBatchRenderer::Renderer::m_context
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer9m_context',
        self._addressOf(value),
    )

  @m_renderMode.SET
  def _setM_renderMode(self, value: QSGRendererInterface.RenderMode) -> None:
    """
    Writes Qt's data member 'QSGRendererInterface::RenderMode
    QSGBatchRenderer::Renderer::m_renderMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSGRendererInterface.RenderMode):
      raise TypeException(
          'm_renderMode', value, QSGRendererInterface.RenderMode)
    #  writes the data member QSGRendererInterface::RenderMode
    #      QSGBatchRenderer::Renderer::m_renderMode
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer12m_renderMode', value.value,
    )

  @m_taggedRoots.SET
  def _setM_taggedRoots(self, value: QSet[QSGBatchRenderer.Node]) -> None:
    """
    Writes Qt's data member 'QSet<QSGBatchRenderer::Node *>
    QSGBatchRenderer::Renderer::m_taggedRoots'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[QSGBatchRenderer.Node](value)
    if not isinstance(value, QSet[QSGBatchRenderer.Node]):
      raise TypeException(
          'm_taggedRoots', value, QSet[QSGBatchRenderer.Node])
    #  writes the data member QSet<Node *>
    #      QSGBatchRenderer::Renderer::m_taggedRoots
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer13m_taggedRoots',
        self._valueOf(value),
    )

  @m_nextRenderOrder.SET
  def _setM_nextRenderOrder(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSGBatchRenderer::Renderer::m_nextRenderOrder'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_nextRenderOrder', value, int)
    #  writes the data member int
    #      QSGBatchRenderer::Renderer::m_nextRenderOrder
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer17m_nextRenderOrder', value,
    )

  @m_partialRebuild.SET
  def _setM_partialRebuild(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGBatchRenderer::Renderer::m_partialRebuild'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_partialRebuild', value, bool)
    #  writes the data member bool
    #      QSGBatchRenderer::Renderer::m_partialRebuild
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer16m_partialRebuild', value,
    )

  @m_partialRebuildRoot.SET
  def _setM_partialRebuildRoot(self, value: QSGNode) -> None:
    """
    Writes Qt's data member 'QSGNode *
    QSGBatchRenderer::Renderer::m_partialRebuildRoot'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QSGNode, NoneType)):
      raise TypeException('m_partialRebuildRoot', value, QSGNode, NoneType)
    #  writes the data member QSGNode *
    #      QSGBatchRenderer::Renderer::m_partialRebuildRoot
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer20m_partialRebuildRoot',
        self._addressOf(value, 'QSGNode'),
    )

  @m_forceNoDepthBuffer.SET
  def _setM_forceNoDepthBuffer(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGBatchRenderer::Renderer::m_forceNoDepthBuffer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_forceNoDepthBuffer', value, bool)
    #  writes the data member bool
    #      QSGBatchRenderer::Renderer::m_forceNoDepthBuffer
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer20m_forceNoDepthBuffer',
        value,
    )

  @m_vboPoolCost.SET
  def _setM_vboPoolCost(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QSGBatchRenderer::Renderer::m_vboPoolCost'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_vboPoolCost', value, int)
    #  writes the data member quint32
    #      QSGBatchRenderer::Renderer::m_vboPoolCost
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer13m_vboPoolCost', value,
    )

  @m_iboPoolCost.SET
  def _setM_iboPoolCost(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QSGBatchRenderer::Renderer::m_iboPoolCost'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_iboPoolCost', value, int)
    #  writes the data member quint32
    #      QSGBatchRenderer::Renderer::m_iboPoolCost
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer13m_iboPoolCost', value,
    )

  @m_rebuild.SET
  def _setM_rebuild(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGBatchRenderer::Renderer::m_rebuild'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_rebuild', value, int)
    #  writes the data member uint QSGBatchRenderer::Renderer::m_rebuild
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer9m_rebuild', value,
    )

  @m_zRange.SET
  def _setM_zRange(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSGBatchRenderer::Renderer::m_zRange'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_zRange', value, int, float)
    #  writes the data member qreal QSGBatchRenderer::Renderer::m_zRange
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer8m_zRange', value,
    )

  @m_batchNodeThreshold.SET
  def _setM_batchNodeThreshold(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSGBatchRenderer::Renderer::m_batchNodeThreshold'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_batchNodeThreshold', value, int)
    #  writes the data member int
    #      QSGBatchRenderer::Renderer::m_batchNodeThreshold
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer20m_batchNodeThreshold',
        value,
    )

  @m_batchVertexThreshold.SET
  def _setM_batchVertexThreshold(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSGBatchRenderer::Renderer::m_batchVertexThreshold'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_batchVertexThreshold', value, int)
    #  writes the data member int
    #      QSGBatchRenderer::Renderer::m_batchVertexThreshold
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer22m_batchVertexThreshold',
        value,
    )

  @m_srbPoolThreshold.SET
  def _setM_srbPoolThreshold(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSGBatchRenderer::Renderer::m_srbPoolThreshold'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_srbPoolThreshold', value, int)
    #  writes the data member int
    #      QSGBatchRenderer::Renderer::m_srbPoolThreshold
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer18m_srbPoolThreshold', value,
    )

  @m_bufferPoolSizeLimit.SET
  def _setM_bufferPoolSizeLimit(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSGBatchRenderer::Renderer::m_bufferPoolSizeLimit'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_bufferPoolSizeLimit', value, int)
    #  writes the data member int
    #      QSGBatchRenderer::Renderer::m_bufferPoolSizeLimit
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer21m_bufferPoolSizeLimit',
        value,
    )

  @m_minimumOrderPadding.SET
  def _setM_minimumOrderPadding(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSGBatchRenderer::Renderer::m_minimumOrderPadding'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_minimumOrderPadding', value, int)
    #  writes the data member int
    #      QSGBatchRenderer::Renderer::m_minimumOrderPadding
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer21m_minimumOrderPadding',
        value,
    )

  @m_visualizer.SET
  def _setM_visualizer(self, value: QSGBatchRenderer.Visualizer) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::Visualizer *
    QSGBatchRenderer::Renderer::m_visualizer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QSGBatchRenderer.Visualizer, NoneType)):
      raise TypeException(
          'm_visualizer', value, QSGBatchRenderer.Visualizer, NoneType)
    #  writes the data member Visualizer *
    #      QSGBatchRenderer::Renderer::m_visualizer
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer12m_visualizer',
        self._addressOf(value),
    )

  @m_shaderManager.SET
  def _setM_shaderManager(
      self,
      value: QSGBatchRenderer.ShaderManager,
  ) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::ShaderManager *
    QSGBatchRenderer::Renderer::m_shaderManager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QSGBatchRenderer.ShaderManager, NoneType)):
      raise TypeException(
          'm_shaderManager', value, QSGBatchRenderer.ShaderManager, NoneType)
    #  writes the data member ShaderManager *
    #      QSGBatchRenderer::Renderer::m_shaderManager
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer15m_shaderManager',
        self._addressOf(value),
    )

  @m_currentMaterial.SET
  def _setM_currentMaterial(self, value: QSGMaterial) -> None:
    """
    Writes Qt's data member 'QSGMaterial *
    QSGBatchRenderer::Renderer::m_currentMaterial'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSGMaterial
    if not isinstance(value, (QSGMaterial, NoneType)):
      raise TypeException('m_currentMaterial', value, QSGMaterial, NoneType)
    #  writes the data member QSGMaterial *
    #      QSGBatchRenderer::Renderer::m_currentMaterial
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer17m_currentMaterial',
        self._addressOf(value),
    )

  @m_currentProgram.SET
  def _setM_currentProgram(self, value: QSGMaterialShader) -> None:
    """
    Writes Qt's data member 'QSGMaterialShader *
    QSGBatchRenderer::Renderer::m_currentProgram'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QSGMaterialShader, NoneType)):
      raise TypeException(
          'm_currentProgram', value, QSGMaterialShader, NoneType)
    #  writes the data member QSGMaterialShader *
    #      QSGBatchRenderer::Renderer::m_currentProgram
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer16m_currentProgram',
        self._addressOf(value),
    )

  @m_currentClipState.SET
  def _setM_currentClipState(
      self,
      value: QSGBatchRenderer.ClipState,
  ) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::ClipState
    QSGBatchRenderer::Renderer::m_currentClipState'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSGBatchRenderer.ClipState):
      raise TypeException(
          'm_currentClipState', value, QSGBatchRenderer.ClipState)
    #  writes the data member ClipState
    #      QSGBatchRenderer::Renderer::m_currentClipState
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer18m_currentClipState',
        self._valueOf(value),
    )

  @m_mainRenderPassContext.SET
  def _setM_mainRenderPassContext(self, value: RenderPassContext) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::Renderer::RenderPassContext
    QSGBatchRenderer::Renderer::m_mainRenderPassContext'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSGBatchRenderer.Renderer.RenderPassContext):
      raise TypeException(
          'm_mainRenderPassContext', value, QSGBatchRenderer.Renderer.RenderPassContext)
    #  writes the data member RenderPassContext
    #      QSGBatchRenderer::Renderer::m_mainRenderPassContext
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer23m_mainRenderPassContext',
        self._valueOf(value),
    )

  @m_resourceUpdates.SET
  def _setM_resourceUpdates(self, value: QRhiResourceUpdateBatch) -> None:
    """
    Writes Qt's data member 'QRhiResourceUpdateBatch *
    QSGBatchRenderer::Renderer::m_resourceUpdates'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiResourceUpdateBatch
    if not isinstance(value, (QRhiResourceUpdateBatch, NoneType)):
      raise TypeException(
          'm_resourceUpdates', value, QRhiResourceUpdateBatch, NoneType)
    #  writes the data member QRhiResourceUpdateBatch *
    #      QSGBatchRenderer::Renderer::m_resourceUpdates
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer17m_resourceUpdates',
        self._addressOf(value),
    )

  @m_ubufAlignment.SET
  def _setM_ubufAlignment(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGBatchRenderer::Renderer::m_ubufAlignment'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_ubufAlignment', value, int)
    #  writes the data member uint
    #      QSGBatchRenderer::Renderer::m_ubufAlignment
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer15m_ubufAlignment', value,
    )

  @m_uint32IndexForRhi.SET
  def _setM_uint32IndexForRhi(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGBatchRenderer::Renderer::m_uint32IndexForRhi'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_uint32IndexForRhi', value, bool)
    #  writes the data member bool
    #      QSGBatchRenderer::Renderer::m_uint32IndexForRhi
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer19m_uint32IndexForRhi', value,
    )

  @m_gstate.SET
  def _setM_gstate(self, value: QSGBatchRenderer.GraphicsState) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::GraphicsState
    QSGBatchRenderer::Renderer::m_gstate'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSGBatchRenderer.GraphicsState):
      raise TypeException('m_gstate', value, QSGBatchRenderer.GraphicsState)
    #  writes the data member GraphicsState
    #      QSGBatchRenderer::Renderer::m_gstate
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer8m_gstate',
        self._valueOf(value),
    )

  @m_pstate.SET
  def _setM_pstate(self, value: QSGBatchRenderer.RenderPassState) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::RenderPassState
    QSGBatchRenderer::Renderer::m_pstate'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSGBatchRenderer.RenderPassState):
      raise TypeException(
          'm_pstate', value, QSGBatchRenderer.RenderPassState)
    #  writes the data member RenderPassState
    #      QSGBatchRenderer::Renderer::m_pstate
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer8m_pstate',
        self._valueOf(value),
    )

  @m_dummyTexture.SET
  def _setM_dummyTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSGBatchRenderer::Renderer::m_dummyTexture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_dummyTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QSGBatchRenderer::Renderer::m_dummyTexture
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer8Renderer14m_dummyTexture',
        self._addressOf(value),
    )

  @overload(QRhiCommandBuffer, WAIT['QSGBatchRenderer.Batch'])
  @overload(QRhiCommandBuffer, NoneType)
  @overload(NoneType, WAIT['QSGBatchRenderer.Batch'])
  @overload(NoneType, NoneType)
  def setViewportAndScissors(
      self,
      cb: Optional[QRhiCommandBuffer],
      batch: Optional[QSGBatchRenderer.Batch],
  ) -> None:
    """
    Calls Qt's 'void
    QSGBatchRenderer::Renderer::setViewportAndScissors(QRhiCommandBuffer *cb,
    const Batch *batch)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    batch : Optional[QSGBatchRenderer.Batch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Renderer::setViewportAndScissors(
    #      QRhiCommandBuffer *cb, const Batch *batch)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer22setViewportAndScissorsEP17QR'
        'hiCommandBufferPKNS_5BatchE',
        self._addressOf(cb), self._addressOf(batch),
    )

  @overload(
      QRhiCommandBuffer, WAIT['QSGBatchRenderer.Batch'],
      WAIT['QSGBatchRenderer.Element'],
  )
  @overload(QRhiCommandBuffer, WAIT['QSGBatchRenderer.Batch'], NoneType)
  @overload(QRhiCommandBuffer, NoneType, WAIT['QSGBatchRenderer.Element'])
  @overload(QRhiCommandBuffer, NoneType, NoneType)
  @overload(
      NoneType, WAIT['QSGBatchRenderer.Batch'],
      WAIT['QSGBatchRenderer.Element'],
  )
  @overload(NoneType, WAIT['QSGBatchRenderer.Batch'], NoneType)
  @overload(NoneType, NoneType, WAIT['QSGBatchRenderer.Element'])
  @overload(NoneType, NoneType, NoneType)
  @overload(
      QRhiCommandBuffer, WAIT['QSGBatchRenderer.Batch'],
      WAIT['QSGBatchRenderer.Element'], bool,
  )
  @overload(
      QRhiCommandBuffer, WAIT['QSGBatchRenderer.Batch'], NoneType, bool,
  )
  @overload(
      QRhiCommandBuffer, NoneType, WAIT['QSGBatchRenderer.Element'], bool,
  )
  @overload(QRhiCommandBuffer, NoneType, NoneType, bool)
  @overload(
      NoneType, WAIT['QSGBatchRenderer.Batch'],
      WAIT['QSGBatchRenderer.Element'], bool,
  )
  @overload(NoneType, WAIT['QSGBatchRenderer.Batch'], NoneType, bool)
  @overload(NoneType, NoneType, WAIT['QSGBatchRenderer.Element'], bool)
  @overload(NoneType, NoneType, NoneType, bool)
  def setGraphicsPipeline(
      self,
      cb: Optional[QRhiCommandBuffer],
      batch: Optional[QSGBatchRenderer.Batch],
      e: Optional[QSGBatchRenderer.Element],
      depthPostPass: bool = False,
  ) -> None:
    """
    Calls Qt's 'void
    QSGBatchRenderer::Renderer::setGraphicsPipeline(QRhiCommandBuffer *cb,
    const Batch *batch, Element *e, bool depthPostPass)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#setGraphicsPipeline

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    batch : Optional[QSGBatchRenderer.Batch]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    e : Optional[QSGBatchRenderer.Element]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    depthPostPass : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QSGBatchRenderer::Renderer::setGraphicsPipeline(QRhiCommandBuffer
    #      *cb, const Batch *batch, Element *e, bool depthPostPass)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer19setGraphicsPipelineEP17QRhiC'
        'ommandBufferPKNS_5BatchEPNS_7ElementEb',
        self._addressOf(cb), self._addressOf(batch), self._addressOf(e),
        depthPostPass,
    )

  @overload(QSGMaterialShader, int)
  @overload(QSGMaterialShader, NoneType)
  @overload(NoneType, int)
  @overload(NoneType, NoneType)
  def setActiveRhiShader(
      self,
      program: Optional[QSGMaterialShader],
      shader: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void
    QSGBatchRenderer::Renderer::setActiveRhiShader(QSGMaterialShader
    *program, ShaderManager::Shader *shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#setActiveRhiShader

    Parameters
    ----------

    program : Optional[QSGMaterialShader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    shader : Optional[int]
      The address of a 'QSGBatchRenderer::ShaderManager::Shader', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QSGBatchRenderer::Renderer::setActiveRhiShader(QSGMaterialShader
    #      *program, ShaderManager::Shader *shader)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer18setActiveRhiShaderEP17QSGMat'
        'erialShaderPNS_19ShaderManagerShaderE',
        self._addressOf(program), shader,
    )

  @overload(QByteArray)
  def setVisualizationMode(self, mode: QByteArray) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::setVisualizationMode(const
    QByteArray &mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html

    Parameters
    ----------

    mode : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSGBatchRenderer::Renderer::setVisualizationMode(const QByteArray
    #      &mode)
    ritual = (
        'ritual_ZN16QSGBatchRenderer8Renderer20setVisualizationModeERK10QBy'
        'teArray')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QSGBatchRenderer8Renderer20setVisualizationModeER'
          'K10QByteArray')
    self.uglySide.call(ritual, self._valueOf(mode))

  def setStateForDepthPostPass(self) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::setStateForDepthPostPass()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html
    """
    #  void QSGBatchRenderer::Renderer::setStateForDepthPostPass()
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer24setStateForDepthPostPassEv',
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

  @overload(QSGDefaultRenderContext)
  @overload(NoneType)
  @overload(QSGDefaultRenderContext, QSGRendererInterface.RenderMode)
  @overload(NoneType, QSGRendererInterface.RenderMode)
  def __init__(
      self,
      ctx: Optional[QSGDefaultRenderContext],
      renderMode: QSGRendererInterface.RenderMode = (
          QSGRendererInterface.RenderMode.RenderMode2D),
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSGBatchRenderer::Renderer::Renderer(QSGDefaultRenderContext *ctx,
    QSGRendererInterface::RenderMode renderMode)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#Renderer

    Parameters
    ----------

    ctx : Optional[QSGDefaultRenderContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    renderMode : QSGRendererInterface.RenderMode
      Passed on as its number. May be left out, as in Qt: it is then
      QSGRendererInterface.RenderMode.RenderMode2D.
    """
    #  QSGBatchRenderer::Renderer::Renderer(QSGDefaultRenderContext *ctx,
    #      QSGRendererInterface::RenderMode renderMode)
    self._noteCreation(Renderer, lambda: Rituals.callFrom(
        'QtQuick',
        'ritual_ZN16QSGBatchRenderer8RendererC1EP23QSGDefaultRenderContextN'
        '20QSGRendererInterface10RenderModeE',
        self._addressOf(ctx), renderMode.value,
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

  @overload(QSGNode, QSGNode.DirtyState)
  @overload(NoneType, QSGNode.DirtyState)
  def nodeChanged(
      self,
      node: Optional[QSGNode],
      state: QSGNode.DirtyState,
  ) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::nodeChanged(QSGNode *node,
    QSGNode::DirtyState state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#nodeChanged

    Parameters
    ----------

    node : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    state : QSGNode.DirtyState
      Passed on as its number.
    """
    #  void QSGBatchRenderer::Renderer::nodeChanged(QSGNode *node,
    #      QSGNode::DirtyState state)
    ritual = (
        'ritual_ZN16QSGBatchRenderer8Renderer11nodeChangedEP7QSGNode6QFlags'
        'INS1_13DirtyStateBitEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QSGBatchRenderer8Renderer11nodeChangedEP7QSGNode6'
          'QFlagsINS1_13DirtyStateBitEE')
    self.uglySide.call(ritual, self._addressOf(node, 'QSGNode'), state.value)

  def render(self) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::render()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#render
    """
    #  void QSGBatchRenderer::Renderer::render()
    ritual = 'ritual_ZN16QSGBatchRenderer8Renderer6renderEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGBatchRenderer8Renderer6renderEv'
    self.uglySide.call(ritual)

  def prepareInline(self) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::prepareInline()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#prepareInline
    """
    #  void QSGBatchRenderer::Renderer::prepareInline()
    ritual = 'ritual_ZN16QSGBatchRenderer8Renderer13prepareInlineEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGBatchRenderer8Renderer13prepareInlineEv'
    self.uglySide.call(ritual)

  def renderInline(self) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::renderInline()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#renderInline
    """
    #  void QSGBatchRenderer::Renderer::renderInline()
    ritual = 'ritual_ZN16QSGBatchRenderer8Renderer12renderInlineEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGBatchRenderer8Renderer12renderInlineEv'
    self.uglySide.call(ritual)

  def releaseCachedResources(self) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::releaseCachedResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html
    """
    #  void QSGBatchRenderer::Renderer::releaseCachedResources()
    ritual = 'ritual_ZN16QSGBatchRenderer8Renderer22releaseCachedResourcesEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QSGBatchRenderer8Renderer22releaseCachedResources'
          'Ev')
    self.uglySide.call(ritual)

  @overload(RenderPassContext)
  @overload(NoneType)
  def prepareRenderPass(self, ctx: Optional[RenderPassContext]) -> None:
    """
    Calls Qt's 'void
    QSGBatchRenderer::Renderer::prepareRenderPass(RenderPassContext *ctx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#prepareRenderPass

    Parameters
    ----------

    ctx : Optional[RenderPassContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Renderer::prepareRenderPass(RenderPassContext
    #      *ctx)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer17prepareRenderPassEPNS0_17Ren'
        'derPassContextE',
        self._addressOf(ctx),
    )

  @overload(RenderPassContext)
  @overload(NoneType)
  def beginRenderPass(self, ctx: Optional[RenderPassContext]) -> None:
    """
    Calls Qt's 'void
    QSGBatchRenderer::Renderer::beginRenderPass(RenderPassContext *ctx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#beginRenderPass

    Parameters
    ----------

    ctx : Optional[RenderPassContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Renderer::beginRenderPass(RenderPassContext
    #      *ctx)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer15beginRenderPassEPNS0_17Rende'
        'rPassContextE',
        self._addressOf(ctx),
    )

  @overload(RenderPassContext)
  @overload(NoneType)
  def recordRenderPass(self, ctx: Optional[RenderPassContext]) -> None:
    """
    Calls Qt's 'void
    QSGBatchRenderer::Renderer::recordRenderPass(RenderPassContext *ctx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#recordRenderPass

    Parameters
    ----------

    ctx : Optional[RenderPassContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Renderer::recordRenderPass(RenderPassContext
    #      *ctx)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer16recordRenderPassEPNS0_17Rend'
        'erPassContextE',
        self._addressOf(ctx),
    )

  @overload(RenderPassContext)
  @overload(NoneType)
  def endRenderPass(self, ctx: Optional[RenderPassContext]) -> None:
    """
    Calls Qt's 'void
    QSGBatchRenderer::Renderer::endRenderPass(RenderPassContext *ctx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#endRenderPass

    Parameters
    ----------

    ctx : Optional[RenderPassContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Renderer::endRenderPass(RenderPassContext *ctx)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer13endRenderPassEPNS0_17RenderP'
        'assContextE',
        self._addressOf(ctx),
    )

  def destroyGraphicsResources(self) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::destroyGraphicsResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html
    """
    #  void QSGBatchRenderer::Renderer::destroyGraphicsResources()
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer24destroyGraphicsResourcesEv',
    )

  @overload(WAIT['QSGBatchRenderer.Buffer'], int)
  @overload(NoneType, int)
  @overload(WAIT['QSGBatchRenderer.Buffer'], int, bool)
  @overload(NoneType, int, bool)
  def map(
      self,
      buffer: Optional[QSGBatchRenderer.Buffer],
      byteSize: int,
      isIndexBuf: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::map(Buffer *buffer, quint32
    byteSize, bool isIndexBuf)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#map

    Parameters
    ----------

    buffer : Optional[QSGBatchRenderer.Buffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    byteSize : int
      Passed on as it is.

    isIndexBuf : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QSGBatchRenderer::Renderer::map(Buffer *buffer, quint32 byteSize,
    #      bool isIndexBuf)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer3mapEPNS_6BufferEjb',
        self._addressOf(buffer), byteSize, isIndexBuf,
    )

  @overload(WAIT['QSGBatchRenderer.Buffer'])
  @overload(NoneType)
  @overload(WAIT['QSGBatchRenderer.Buffer'], bool)
  @overload(NoneType, bool)
  def unmap(
      self,
      buffer: Optional[QSGBatchRenderer.Buffer],
      isIndexBuf: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::unmap(Buffer *buffer, bool
    isIndexBuf)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#unmap

    Parameters
    ----------

    buffer : Optional[QSGBatchRenderer.Buffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    isIndexBuf : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QSGBatchRenderer::Renderer::unmap(Buffer *buffer, bool
    #      isIndexBuf)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer5unmapEPNS_6BufferEb',
        self._addressOf(buffer), isIndexBuf,
    )

  def buildRenderListsFromScratch(self) -> None:
    """
    Calls Qt's 'void
    QSGBatchRenderer::Renderer::buildRenderListsFromScratch()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html
    """
    #  void QSGBatchRenderer::Renderer::buildRenderListsFromScratch()
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer27buildRenderListsFromScratchE'
        'v',
    )

  def buildRenderListsForTaggedRoots(self) -> None:
    """
    Calls Qt's 'void
    QSGBatchRenderer::Renderer::buildRenderListsForTaggedRoots()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html
    """
    #  void QSGBatchRenderer::Renderer::buildRenderListsForTaggedRoots()
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer30buildRenderListsForTaggedRoo'
        'tsEv',
    )

  @overload(WAIT['QSGBatchRenderer.Node'])
  @overload(NoneType)
  def tagSubRoots(self, node: Optional[QSGBatchRenderer.Node]) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::tagSubRoots(Node *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#tagSubRoots

    Parameters
    ----------

    node : Optional[QSGBatchRenderer.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Renderer::tagSubRoots(Node *node)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer11tagSubRootsEPNS_4NodeE',
        self._addressOf(node),
    )

  @overload(QSGNode)
  @overload(NoneType)
  def buildRenderLists(self, node: Optional[QSGNode]) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::buildRenderLists(QSGNode
    *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#buildRenderLists

    Parameters
    ----------

    node : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Renderer::buildRenderLists(QSGNode *node)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer16buildRenderListsEP7QSGNode',
        self._addressOf(node, 'QSGNode'),
    )

  def deleteRemovedElements(self) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::deleteRemovedElements()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html
    """
    #  void QSGBatchRenderer::Renderer::deleteRemovedElements()
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer21deleteRemovedElementsEv',
    )

  @overload(object)
  def cleanupBatches(self, batches: object) -> None:
    """
    Calls Qt's 'void
    QSGBatchRenderer::Renderer::cleanupBatches(QDataBuffer<Batch *>
    *batches)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#cleanupBatches

    Parameters
    ----------

    batches : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QSGBatchRenderer::Renderer::cleanupBatches(QDataBuffer<Batch *>
    #      *batches)
    batches = self._memoryOf(batches, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer14cleanupBatchesEP11QDataBuffe'
        'rIPNS_5BatchEE',
        batches[0],
    )

  def prepareOpaqueBatches(self) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::prepareOpaqueBatches()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html
    """
    #  void QSGBatchRenderer::Renderer::prepareOpaqueBatches()
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer20prepareOpaqueBatchesEv',
    )

  @overload(int, int, WAIT['QSGBatchRenderer.Rect'])
  def checkOverlap(
      self,
      first: int,
      last: int,
      bounds: QSGBatchRenderer.Rect,
  ) -> bool:
    """
    Calls Qt's 'bool QSGBatchRenderer::Renderer::checkOverlap(int first, int
    last, const Rect &bounds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#checkOverlap

    Parameters
    ----------

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.

    bounds : QSGBatchRenderer.Rect
      Passed on as a value: Qt reads the C++ QSGBatchRenderer::Rect, which
      stays Python's own.
    """
    #  bool QSGBatchRenderer::Renderer::checkOverlap(int first, int last,
    #      const Rect &bounds)
    return self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer12checkOverlapEiiRKNS_4RectE',
        first, last, self._valueOf(bounds),
    )

  def prepareAlphaBatches(self) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::prepareAlphaBatches()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#prepareAlphaBatches
    """
    #  void QSGBatchRenderer::Renderer::prepareAlphaBatches()
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer19prepareAlphaBatchesEv',
    )

  @overload(WAIT['QSGBatchRenderer.Batch'])
  @overload(NoneType)
  def invalidateBatchAndOverlappingRenderOrders(
      self,
      batch: Optional[QSGBatchRenderer.Batch],
  ) -> None:
    """
    Calls Qt's 'void
    QSGBatchRenderer::Renderer::invalidateBatchAndOverlappingRenderOrders(
    Batch *batch)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html

    Parameters
    ----------

    batch : Optional[QSGBatchRenderer.Batch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Renderer::
    #      invalidateBatchAndOverlappingRenderOrders(Batch *batch)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer41invalidateBatchAndOverlappin'
        'gRenderOrdersEPNS_5BatchE',
        self._addressOf(batch),
    )

  @overload(WAIT['QSGBatchRenderer.Batch'])
  @overload(NoneType)
  def uploadBatch(self, b: Optional[QSGBatchRenderer.Batch]) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::uploadBatch(Batch *b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#uploadBatch

    Parameters
    ----------

    b : Optional[QSGBatchRenderer.Batch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Renderer::uploadBatch(Batch *b)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer11uploadBatchEPNS_5BatchE',
        self._addressOf(b),
    )

  @overload(WAIT['QSGBatchRenderer.Element'], int)
  @overload(WAIT['QSGBatchRenderer.Element'], NoneType)
  @overload(NoneType, int)
  @overload(NoneType, NoneType)
  @overload(WAIT['QSGBatchRenderer.Element'], int, bool)
  @overload(WAIT['QSGBatchRenderer.Element'], NoneType, bool)
  @overload(NoneType, int, bool)
  @overload(NoneType, NoneType, bool)
  def ensurePipelineState(
      self,
      e: Optional[QSGBatchRenderer.Element],
      sms: Optional[int],
      depthPostPass: bool = False,
  ) -> bool:
    """
    Calls Qt's 'bool QSGBatchRenderer::Renderer::ensurePipelineState(Element
    *e, const ShaderManager::Shader *sms, bool depthPostPass)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#ensurePipelineState

    Parameters
    ----------

    e : Optional[QSGBatchRenderer.Element]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    sms : Optional[int]
      The address of a 'QSGBatchRenderer::ShaderManager::Shader', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    depthPostPass : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  bool QSGBatchRenderer::Renderer::ensurePipelineState(Element *e, const
    #      ShaderManager::Shader *sms, bool depthPostPass)
    return self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer19ensurePipelineStateEPNS_7Ele'
        'mentEPKNS_19ShaderManagerShaderEb',
        self._addressOf(e), sms, depthPostPass,
    )

  def dummyTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QSGBatchRenderer::Renderer::dummyTexture()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#dummyTexture

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QSGBatchRenderer::Renderer::dummyTexture()
    address = self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer12dummyTextureEv',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @overload(
      int, QSGMaterialShader.RenderState, QSGMaterial,
      WAIT['QSGBatchRenderer.Batch'], WAIT['QSGBatchRenderer.Element'], int,
      object,
  )
  @overload(
      int, QSGMaterialShader.RenderState, QSGMaterial,
      WAIT['QSGBatchRenderer.Batch'], NoneType, int, object,
  )
  @overload(
      int, QSGMaterialShader.RenderState, QSGMaterial, NoneType,
      WAIT['QSGBatchRenderer.Element'], int, object,
  )
  @overload(
      int, QSGMaterialShader.RenderState, QSGMaterial, NoneType, NoneType,
      int, object,
  )
  @overload(
      int, QSGMaterialShader.RenderState, NoneType,
      WAIT['QSGBatchRenderer.Batch'], WAIT['QSGBatchRenderer.Element'], int,
      object,
  )
  @overload(
      int, QSGMaterialShader.RenderState, NoneType,
      WAIT['QSGBatchRenderer.Batch'], NoneType, int, object,
  )
  @overload(
      int, QSGMaterialShader.RenderState, NoneType, NoneType,
      WAIT['QSGBatchRenderer.Element'], int, object,
  )
  @overload(
      int, QSGMaterialShader.RenderState, NoneType, NoneType, NoneType, int,
      object,
  )
  @overload(
      NoneType, QSGMaterialShader.RenderState, QSGMaterial,
      WAIT['QSGBatchRenderer.Batch'], WAIT['QSGBatchRenderer.Element'], int,
      object,
  )
  @overload(
      NoneType, QSGMaterialShader.RenderState, QSGMaterial,
      WAIT['QSGBatchRenderer.Batch'], NoneType, int, object,
  )
  @overload(
      NoneType, QSGMaterialShader.RenderState, QSGMaterial, NoneType,
      WAIT['QSGBatchRenderer.Element'], int, object,
  )
  @overload(
      NoneType, QSGMaterialShader.RenderState, QSGMaterial, NoneType,
      NoneType, int, object,
  )
  @overload(
      NoneType, QSGMaterialShader.RenderState, NoneType,
      WAIT['QSGBatchRenderer.Batch'], WAIT['QSGBatchRenderer.Element'], int,
      object,
  )
  @overload(
      NoneType, QSGMaterialShader.RenderState, NoneType,
      WAIT['QSGBatchRenderer.Batch'], NoneType, int, object,
  )
  @overload(
      NoneType, QSGMaterialShader.RenderState, NoneType, NoneType,
      WAIT['QSGBatchRenderer.Element'], int, object,
  )
  @overload(
      NoneType, QSGMaterialShader.RenderState, NoneType, NoneType, NoneType,
      int, object,
  )
  def updateMaterialDynamicData(
      self,
      sms: Optional[int],
      renderState: QSGMaterialShader.RenderState,
      material: Optional[QSGMaterial],
      batch: Optional[QSGBatchRenderer.Batch],
      e: Optional[QSGBatchRenderer.Element],
      ubufOffset: int,
      directUpdatePtr: object,
  ) -> None:
    """
    Calls Qt's 'void
    QSGBatchRenderer::Renderer::updateMaterialDynamicData(ShaderManager::
    Shader *sms, QSGMaterialShader::RenderState &renderState, QSGMaterial
    *material, const Batch *batch, Element *e, int ubufOffset, char
    *directUpdatePtr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html

    Parameters
    ----------

    sms : Optional[int]
      The address of a 'QSGBatchRenderer::ShaderManager::Shader', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    renderState : QSGMaterialShader.RenderState
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    material : Optional[QSGMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    batch : Optional[QSGBatchRenderer.Batch]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    e : Optional[QSGBatchRenderer.Element]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ubufOffset : int
      Passed on as it is.

    directUpdatePtr : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QSGBatchRenderer::Renderer::updateMaterialDynamicData(
    #      ShaderManager::Shader *sms, QSGMaterialShader::RenderState
    #      &renderState, QSGMaterial *material, const Batch *batch, Element
    #      *e, int ubufOffset, char *directUpdatePtr)
    directUpdatePtr = self._memoryOf(directUpdatePtr, ctypes.c_char, True)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer25updateMaterialDynamicDataEPN'
        'S_19ShaderManagerShaderERN17QSGMaterialShader11RenderStateEP11QSGM'
        'aterialPKNS_5BatchEPNS_7ElementEiPc',
        sms, self._addressOf(renderState), self._addressOf(material),
        self._addressOf(batch), self._addressOf(e), ubufOffset,
        directUpdatePtr[0],
    )

  @overload(
      int, QSGMaterialShader.RenderState, QSGMaterial,
      WAIT['QSGBatchRenderer.Batch'],
  )
  @overload(int, QSGMaterialShader.RenderState, QSGMaterial, NoneType)
  @overload(
      int, QSGMaterialShader.RenderState, NoneType,
      WAIT['QSGBatchRenderer.Batch'],
  )
  @overload(int, QSGMaterialShader.RenderState, NoneType, NoneType)
  @overload(
      NoneType, QSGMaterialShader.RenderState, QSGMaterial,
      WAIT['QSGBatchRenderer.Batch'],
  )
  @overload(NoneType, QSGMaterialShader.RenderState, QSGMaterial, NoneType)
  @overload(
      NoneType, QSGMaterialShader.RenderState, NoneType,
      WAIT['QSGBatchRenderer.Batch'],
  )
  @overload(NoneType, QSGMaterialShader.RenderState, NoneType, NoneType)
  def updateMaterialStaticData(
      self,
      sms: Optional[int],
      renderState: QSGMaterialShader.RenderState,
      material: Optional[QSGMaterial],
      batch: Optional[QSGBatchRenderer.Batch],
  ) -> bool:
    """
    Calls Qt's 'void
    QSGBatchRenderer::Renderer::updateMaterialStaticData(ShaderManager::
    Shader *sms, QSGMaterialShader::RenderState &renderState, QSGMaterial
    *material, Batch *batch, bool *gstateChanged)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html

    Parameters
    ----------

    sms : Optional[int]
      The address of a 'QSGBatchRenderer::ShaderManager::Shader', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    renderState : QSGMaterialShader.RenderState
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    material : Optional[QSGMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    batch : Optional[QSGBatchRenderer.Batch]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    bool
      What Qt left in 'gstateChanged', in that order.
    """
    #  void QSGBatchRenderer::Renderer::updateMaterialStaticData(
    #      ShaderManager::Shader *sms, QSGMaterialShader::RenderState
    #      &renderState, QSGMaterial *material, Batch *batch, bool
    #      *gstateChanged)
    gstateChanged = ctypes.c_bool()
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer24updateMaterialStaticDataEPNS'
        '_19ShaderManagerShaderERN17QSGMaterialShader11RenderStateEP11QSGMa'
        'terialPNS_5BatchEPb',
        sms, self._addressOf(renderState), self._addressOf(material),
        self._addressOf(batch), ctypes.addressof(gstateChanged),
    )
    return gstateChanged.value

  @overload(QSGGeometry)
  @overload(NoneType)
  def checkLineWidth(self, g: Optional[QSGGeometry]) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::checkLineWidth(QSGGeometry
    *g)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#checkLineWidth

    Parameters
    ----------

    g : Optional[QSGGeometry]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Renderer::checkLineWidth(QSGGeometry *g)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer14checkLineWidthEP11QSGGeometr'
        'y',
        self._addressOf(g),
    )

  @overload(WAIT['QSGBatchRenderer.Batch'], PreparedRenderBatch)
  @overload(WAIT['QSGBatchRenderer.Batch'], NoneType)
  @overload(NoneType, PreparedRenderBatch)
  @overload(NoneType, NoneType)
  def prepareRenderMergedBatch(
      self,
      batch: Optional[QSGBatchRenderer.Batch],
      renderBatch: Optional[PreparedRenderBatch],
  ) -> bool:
    """
    Calls Qt's 'bool
    QSGBatchRenderer::Renderer::prepareRenderMergedBatch(Batch *batch,
    PreparedRenderBatch *renderBatch)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html

    Parameters
    ----------

    batch : Optional[QSGBatchRenderer.Batch]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    renderBatch : Optional[PreparedRenderBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSGBatchRenderer::Renderer::prepareRenderMergedBatch(Batch
    #      *batch, PreparedRenderBatch *renderBatch)
    return self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer24prepareRenderMergedBatchEPNS'
        '_5BatchEPNS0_19PreparedRenderBatchE',
        self._addressOf(batch), self._addressOf(renderBatch),
    )

  @overload(PreparedRenderBatch)
  @overload(NoneType)
  @overload(PreparedRenderBatch, bool)
  @overload(NoneType, bool)
  def renderMergedBatch(
      self,
      renderBatch: Optional[PreparedRenderBatch],
      depthPostPass: bool = False,
  ) -> None:
    """
    Calls Qt's 'void
    QSGBatchRenderer::Renderer::renderMergedBatch(PreparedRenderBatch
    *renderBatch, bool depthPostPass)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#renderMergedBatch

    Parameters
    ----------

    renderBatch : Optional[PreparedRenderBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    depthPostPass : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QSGBatchRenderer::Renderer::renderMergedBatch(PreparedRenderBatch
    #      *renderBatch, bool depthPostPass)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer17renderMergedBatchEPNS0_19Pre'
        'paredRenderBatchEb',
        self._addressOf(renderBatch), depthPostPass,
    )

  @overload(WAIT['QSGBatchRenderer.Batch'], PreparedRenderBatch)
  @overload(WAIT['QSGBatchRenderer.Batch'], NoneType)
  @overload(NoneType, PreparedRenderBatch)
  @overload(NoneType, NoneType)
  def prepareRenderUnmergedBatch(
      self,
      batch: Optional[QSGBatchRenderer.Batch],
      renderBatch: Optional[PreparedRenderBatch],
  ) -> bool:
    """
    Calls Qt's 'bool
    QSGBatchRenderer::Renderer::prepareRenderUnmergedBatch(Batch *batch,
    PreparedRenderBatch *renderBatch)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html

    Parameters
    ----------

    batch : Optional[QSGBatchRenderer.Batch]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    renderBatch : Optional[PreparedRenderBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSGBatchRenderer::Renderer::prepareRenderUnmergedBatch(Batch
    #      *batch, PreparedRenderBatch *renderBatch)
    return self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer26prepareRenderUnmergedBatchEP'
        'NS_5BatchEPNS0_19PreparedRenderBatchE',
        self._addressOf(batch), self._addressOf(renderBatch),
    )

  @overload(PreparedRenderBatch)
  @overload(NoneType)
  @overload(PreparedRenderBatch, bool)
  @overload(NoneType, bool)
  def renderUnmergedBatch(
      self,
      renderBatch: Optional[PreparedRenderBatch],
      depthPostPass: bool = False,
  ) -> None:
    """
    Calls Qt's 'void
    QSGBatchRenderer::Renderer::renderUnmergedBatch(PreparedRenderBatch
    *renderBatch, bool depthPostPass)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#renderUnmergedBatch

    Parameters
    ----------

    renderBatch : Optional[PreparedRenderBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    depthPostPass : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QSGBatchRenderer::Renderer::renderUnmergedBatch(
    #      PreparedRenderBatch *renderBatch, bool depthPostPass)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer19renderUnmergedBatchEPNS0_19P'
        'reparedRenderBatchEb',
        self._addressOf(renderBatch), depthPostPass,
    )

  def applyClipStateToGraphicsState(self) -> None:
    """
    Calls Qt's 'void
    QSGBatchRenderer::Renderer::applyClipStateToGraphicsState()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html
    """
    #  void QSGBatchRenderer::Renderer::applyClipStateToGraphicsState()
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer29applyClipStateToGraphicsStat'
        'eEv',
    )

  @overload(WAIT['QSGBatchRenderer.Batch'], bool)
  @overload(NoneType, bool)
  def buildStencilPipeline(
      self,
      batch: Optional[QSGBatchRenderer.Batch],
      firstStencilClipInBatch: bool,
  ) -> Optional[QRhiGraphicsPipeline]:
    """
    Calls Qt's 'QRhiGraphicsPipeline
    *QSGBatchRenderer::Renderer::buildStencilPipeline(const Batch *batch,
    bool firstStencilClipInBatch)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html

    Parameters
    ----------

    batch : Optional[QSGBatchRenderer.Batch]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstStencilClipInBatch : bool
      Passed on as it is.

    Returns
    -------

    Optional[QRhiGraphicsPipeline]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiGraphicsPipeline
    #      *QSGBatchRenderer::Renderer::buildStencilPipeline(const Batch
    #      *batch, bool firstStencilClipInBatch)
    address = self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer20buildStencilPipelineEPKNS_5B'
        'atchEb',
        self._addressOf(batch), firstStencilClipInBatch,
    )
    from ..QtGui import QRhiGraphicsPipeline
    return QRhiGraphicsPipeline._cuteAt(address)

  @overload(QSGClipNode, WAIT['QSGBatchRenderer.Batch'])
  @overload(QSGClipNode, NoneType)
  @overload(NoneType, WAIT['QSGBatchRenderer.Batch'])
  @overload(NoneType, NoneType)
  def updateClipState(
      self,
      clipList: Optional[QSGClipNode],
      batch: Optional[QSGBatchRenderer.Batch],
  ) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::updateClipState(const
    QSGClipNode *clipList, Batch *batch)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#updateClipState

    Parameters
    ----------

    clipList : Optional[QSGClipNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    batch : Optional[QSGBatchRenderer.Batch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Renderer::updateClipState(const QSGClipNode
    #      *clipList, Batch *batch)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer15updateClipStateEPK11QSGClipN'
        'odePNS_5BatchE',
        self._addressOf(clipList), self._addressOf(batch),
    )

  @overload(WAIT['QSGBatchRenderer.Batch'])
  @overload(NoneType)
  def enqueueStencilDraw(
      self,
      batch: Optional[QSGBatchRenderer.Batch],
  ) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::enqueueStencilDraw(const
    Batch *batch)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#enqueueStencilDraw

    Parameters
    ----------

    batch : Optional[QSGBatchRenderer.Batch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Renderer::enqueueStencilDraw(const Batch
    #      *batch)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer18enqueueStencilDrawEPKNS_5Bat'
        'chE',
        self._addressOf(batch),
    )

  @overload(WAIT['QSGBatchRenderer.Batch'], PreparedRenderBatch)
  @overload(WAIT['QSGBatchRenderer.Batch'], NoneType)
  @overload(NoneType, PreparedRenderBatch)
  @overload(NoneType, NoneType)
  def prepareRhiRenderNode(
      self,
      batch: Optional[QSGBatchRenderer.Batch],
      renderBatch: Optional[PreparedRenderBatch],
  ) -> bool:
    """
    Calls Qt's 'bool QSGBatchRenderer::Renderer::prepareRhiRenderNode(Batch
    *batch, PreparedRenderBatch *renderBatch)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html

    Parameters
    ----------

    batch : Optional[QSGBatchRenderer.Batch]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    renderBatch : Optional[PreparedRenderBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSGBatchRenderer::Renderer::prepareRhiRenderNode(Batch *batch,
    #      PreparedRenderBatch *renderBatch)
    return self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer20prepareRhiRenderNodeEPNS_5Ba'
        'tchEPNS0_19PreparedRenderBatchE',
        self._addressOf(batch), self._addressOf(renderBatch),
    )

  @overload(WAIT['QSGBatchRenderer.Batch'])
  @overload(NoneType)
  def renderRhiRenderNode(
      self,
      batch: Optional[QSGBatchRenderer.Batch],
  ) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::renderRhiRenderNode(const
    Batch *batch)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#renderRhiRenderNode

    Parameters
    ----------

    batch : Optional[QSGBatchRenderer.Batch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Renderer::renderRhiRenderNode(const Batch
    #      *batch)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer19renderRhiRenderNodeEPKNS_5Ba'
        'tchE',
        self._addressOf(batch),
    )

  @overload(WAIT['QSGBatchRenderer.Node'], WAIT['QSGBatchRenderer.Node'])
  @overload(WAIT['QSGBatchRenderer.Node'], NoneType)
  @overload(NoneType, WAIT['QSGBatchRenderer.Node'])
  @overload(NoneType, NoneType)
  def changeBatchRoot(
      self,
      node: Optional[QSGBatchRenderer.Node],
      newRoot: Optional[QSGBatchRenderer.Node],
  ) -> bool:
    """
    Calls Qt's 'bool QSGBatchRenderer::Renderer::changeBatchRoot(Node *node,
    Node *newRoot)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#changeBatchRoot

    Parameters
    ----------

    node : Optional[QSGBatchRenderer.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newRoot : Optional[QSGBatchRenderer.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSGBatchRenderer::Renderer::changeBatchRoot(Node *node, Node
    #      *newRoot)
    return self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer15changeBatchRootEPNS_4NodeES2'
        '_',
        self._addressOf(node), self._addressOf(newRoot),
    )

  @overload(WAIT['QSGBatchRenderer.Node'], WAIT['QSGBatchRenderer.Node'])
  @overload(WAIT['QSGBatchRenderer.Node'], NoneType)
  @overload(NoneType, WAIT['QSGBatchRenderer.Node'])
  @overload(NoneType, NoneType)
  def registerBatchRoot(
      self,
      childRoot: Optional[QSGBatchRenderer.Node],
      parentRoot: Optional[QSGBatchRenderer.Node],
  ) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::registerBatchRoot(Node
    *childRoot, Node *parentRoot)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#registerBatchRoot

    Parameters
    ----------

    childRoot : Optional[QSGBatchRenderer.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parentRoot : Optional[QSGBatchRenderer.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Renderer::registerBatchRoot(Node *childRoot,
    #      Node *parentRoot)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer17registerBatchRootEPNS_4NodeE'
        'S2_',
        self._addressOf(childRoot), self._addressOf(parentRoot),
    )

  @overload(WAIT['QSGBatchRenderer.Node'])
  @overload(NoneType)
  def removeBatchRootFromParent(
      self,
      childRoot: Optional[QSGBatchRenderer.Node],
  ) -> None:
    """
    Calls Qt's 'void
    QSGBatchRenderer::Renderer::removeBatchRootFromParent(Node *childRoot)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html

    Parameters
    ----------

    childRoot : Optional[QSGBatchRenderer.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Renderer::removeBatchRootFromParent(Node
    #      *childRoot)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer25removeBatchRootFromParentEPN'
        'S_4NodeE',
        self._addressOf(childRoot),
    )

  @overload(WAIT['QSGBatchRenderer.Node'], WAIT['QSGBatchRenderer.Node'])
  @overload(WAIT['QSGBatchRenderer.Node'], NoneType)
  @overload(NoneType, WAIT['QSGBatchRenderer.Node'])
  @overload(NoneType, NoneType)
  def nodeChangedBatchRoot(
      self,
      node: Optional[QSGBatchRenderer.Node],
      root: Optional[QSGBatchRenderer.Node],
  ) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::nodeChangedBatchRoot(Node
    *node, Node *root)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html

    Parameters
    ----------

    node : Optional[QSGBatchRenderer.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    root : Optional[QSGBatchRenderer.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Renderer::nodeChangedBatchRoot(Node *node, Node
    #      *root)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer20nodeChangedBatchRootEPNS_4No'
        'deES2_',
        self._addressOf(node), self._addressOf(root),
    )

  @overload(WAIT['QSGBatchRenderer.Node'])
  @overload(NoneType)
  def turnNodeIntoBatchRoot(
      self,
      node: Optional[QSGBatchRenderer.Node],
  ) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::turnNodeIntoBatchRoot(Node
    *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html

    Parameters
    ----------

    node : Optional[QSGBatchRenderer.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Renderer::turnNodeIntoBatchRoot(Node *node)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer21turnNodeIntoBatchRootEPNS_4N'
        'odeE',
        self._addressOf(node),
    )

  @overload(WAIT['QSGBatchRenderer.Node'])
  @overload(NoneType)
  def nodeWasTransformed(self, node: Optional[QSGBatchRenderer.Node]) -> int:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::nodeWasTransformed(Node
    *node, int *vertexCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#nodeWasTransformed

    Parameters
    ----------

    node : Optional[QSGBatchRenderer.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    int
      What Qt left in 'vertexCount', in that order.
    """
    #  void QSGBatchRenderer::Renderer::nodeWasTransformed(Node *node, int
    #      *vertexCount)
    vertexCount = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer18nodeWasTransformedEPNS_4Node'
        'EPi',
        self._addressOf(node), ctypes.addressof(vertexCount),
    )
    return vertexCount.value

  @overload(WAIT['QSGBatchRenderer.Node'])
  @overload(NoneType)
  def nodeWasRemoved(self, node: Optional[QSGBatchRenderer.Node]) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::nodeWasRemoved(Node *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#nodeWasRemoved

    Parameters
    ----------

    node : Optional[QSGBatchRenderer.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Renderer::nodeWasRemoved(Node *node)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer14nodeWasRemovedEPNS_4NodeE',
        self._addressOf(node),
    )

  @overload(QSGNode, WAIT['QSGBatchRenderer.Node'])
  @overload(QSGNode, NoneType)
  @overload(NoneType, WAIT['QSGBatchRenderer.Node'])
  @overload(NoneType, NoneType)
  def nodeWasAdded(
      self,
      node: Optional[QSGNode],
      shadowParent: Optional[QSGBatchRenderer.Node],
  ) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::nodeWasAdded(QSGNode *node,
    Node *shadowParent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#nodeWasAdded

    Parameters
    ----------

    node : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    shadowParent : Optional[QSGBatchRenderer.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Renderer::nodeWasAdded(QSGNode *node, Node
    #      *shadowParent)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer12nodeWasAddedEP7QSGNodePNS_4N'
        'odeE',
        self._addressOf(node, 'QSGNode'), self._addressOf(shadowParent),
    )

  @overload(WAIT['QSGBatchRenderer.Node'])
  @overload(NoneType)
  def batchRootInfo(
      self,
      node: Optional[QSGBatchRenderer.Node],
  ) -> Optional[QSGBatchRenderer.BatchRootInfo]:
    """
    Calls Qt's 'BatchRootInfo *QSGBatchRenderer::Renderer::batchRootInfo(Node
    *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#batchRootInfo

    Parameters
    ----------

    node : Optional[QSGBatchRenderer.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGBatchRenderer.BatchRootInfo]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  BatchRootInfo *QSGBatchRenderer::Renderer::batchRootInfo(Node *node)
    address = self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer13batchRootInfoEPNS_4NodeE',
        self._addressOf(node),
    )
    return QSGBatchRenderer.BatchRootInfo._cuteAt(address)

  def newBatch(self) -> Optional[QSGBatchRenderer.Batch]:
    """
    Calls Qt's 'Batch *QSGBatchRenderer::Renderer::newBatch()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#newBatch

    Returns
    -------

    Optional[QSGBatchRenderer.Batch]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Batch *QSGBatchRenderer::Renderer::newBatch()
    address = self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer8newBatchEv',
    )
    return QSGBatchRenderer.Batch._cuteAt(address)

  @overload(WAIT['QSGBatchRenderer.Batch'])
  @overload(NoneType)
  def invalidateAndRecycleBatch(
      self,
      b: Optional[QSGBatchRenderer.Batch],
  ) -> None:
    """
    Calls Qt's 'void
    QSGBatchRenderer::Renderer::invalidateAndRecycleBatch(Batch *b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html

    Parameters
    ----------

    b : Optional[QSGBatchRenderer.Batch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Renderer::invalidateAndRecycleBatch(Batch *b)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer25invalidateAndRecycleBatchEPN'
        'S_5BatchE',
        self._addressOf(b),
    )

  @overload(WAIT['QSGBatchRenderer.Element'])
  @overload(NoneType)
  @overload(WAIT['QSGBatchRenderer.Element'], bool)
  @overload(NoneType, bool)
  def releaseElement(
      self,
      e: Optional[QSGBatchRenderer.Element],
      inDestructor: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Renderer::releaseElement(Element *e,
    bool inDestructor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderer.html#releaseElement

    Parameters
    ----------

    e : Optional[QSGBatchRenderer.Element]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    inDestructor : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QSGBatchRenderer::Renderer::releaseElement(Element *e, bool
    #      inDestructor)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer8Renderer14releaseElementEPNS_7ElementE'
        'b',
        self._addressOf(e), inDestructor,
    )

  @staticmethod
  def uploadMergedElement(*__, **_) -> Never:
    """
    Qt's 'void QSGBatchRenderer::Renderer::uploadMergedElement(Element *e,
    int vaOffset, char **vertexData, char **zData, char **indexData, void
    *iBasePtr, int *indexCount)': takes a type Python has no way to hand over
    yet.
    """
    raise NotImplementedError(
        "'QSGBatchRenderer.Renderer.uploadMergedElement' has no cute "
        "function yet. Qt's 'void "
        "QSGBatchRenderer::Renderer::uploadMergedElement(Element *e, int "
        "vaOffset, char **vertexData, char **zData, char **indexData, void "
        "*iBasePtr, int *indexCount)': takes a type Python has no way to "
        "hand over yet.")
