"""
QSGRenderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgrenderer_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSGRenderer to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QSet
from . import QSGAbstractRenderer, QSGMaterialShader, QSGNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
  from ..QtGui import QMatrix4x4, QRhi, QRhiResourceUpdateBatch
  from . import QSGNodeUpdater, QSGRenderContext, QSGRenderTarget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QSGNodeUpdater = WAIT['QSGNodeUpdater']
  QSGRenderContext = WAIT['QSGRenderContext']
  QSGRenderTarget = WAIT['QSGRenderTarget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGRenderer(QSGAbstractRenderer):
  """
  The cute side of Qt's QSGRenderer: a plain Python object standing in front
  of one C++ QSGRenderer.

  It is built on the cute 'QSGAbstractRenderer', as Qt's QSGRenderer is built
  on Qt's QSGAbstractRenderer, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGRenderer that has a ritual and that Python can
  call so far, 32 names in all: 'currentProjectionMatrix',
  'currentModelViewMatrix', 'currentCombinedMatrix', 'currentOpacity',
  'determinant', 'setDevicePixelRatio', 'devicePixelRatio', 'context',
  'isMirrored', 'renderScene', 'prepareSceneInline', 'renderSceneInline',
  'nodeChanged', 'nodeUpdater', 'setNodeUpdater', 'state',
  'setVisualizationMode', 'hasVisualizationModeWithContinuousUpdate',
  'releaseCachedResources', 'clearChangedFlag', 'currentUniformData',
  'currentResourceUpdateBatch', 'currentRhi', 'setRenderTarget',
  'renderTarget', 'setRenderPassRecordingCallbacks', 'render',
  'prepareInline', 'renderInline', 'preprocess', 'addNodesToPreprocess',
  'removeNodesToPreprocess'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QSGRenderer that Python can read are
  attributes, 15 in all: 'm_current_model_view_matrix', 'm_current_opacity',
  'm_current_determinant', 'm_device_pixel_ratio', 'm_context',
  'm_current_uniform_data', 'm_current_resource_update_batch', 'm_rhi',
  'm_rt', 'm_node_updater', 'm_nodes_to_preprocess',
  'm_nodes_dont_preprocess', 'm_changed_emitted', 'm_is_rendering',
  'm_is_preprocessing'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGRenderer::~QSGRenderer()': the destructor: Python never removes
    a C++ QSGRenderer.

  What to expect
  --------------

  - The C++ QSGRenderer is created at the first use, not by
    'QSGRenderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGRenderer.
  - Qt tells when it has removed the C++ QSGRenderer. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGRenderer'

  #  What C++ makes a QSGRenderer of, unasked, where a QSGRenderer is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QSGRenderer is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('QSGRenderContext',)

  #  A C++ QSGRenderer Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGRenderer'

  #  The functions Qt calls itself that QSGRenderer is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'setVisualizationMode': (
          ('_ZN11QSGRenderer20setVisualizationModeERK10QByteArray',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'hasVisualizationModeWithContinuousUpdate': (
          ('_ZNK11QSGRenderer40hasVisualizationModeWithContinuousUpdateEv',
           ('bool', 'number', ''),
           ()),
      ),
      'releaseCachedResources': (
          ('_ZN11QSGRenderer22releaseCachedResourcesEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'render': (
          ('_ZN11QSGRenderer6renderEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'prepareInline': (
          ('_ZN11QSGRenderer13prepareInlineEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'renderInline': (
          ('_ZN11QSGRenderer12renderInlineEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'preprocess': (
          ('_ZN11QSGRenderer10preprocessEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGRenderer, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_current_model_view_matrix = Field()
  m_current_opacity = Field()
  m_current_determinant = Field()
  m_device_pixel_ratio = Field()
  m_context = Field()
  m_current_uniform_data = Field()
  m_current_resource_update_batch = Field()
  m_rhi = Field()
  m_rt = Field()
  m_node_updater = Field()
  m_nodes_to_preprocess = Field()
  m_nodes_dont_preprocess = Field()
  m_changed_emitted = Field()
  m_is_rendering = Field()
  m_is_preprocessing = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_current_model_view_matrix.GET
  def _getM_current_model_view_matrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4
    QSGRenderer::m_current_model_view_matrix' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSGRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QMatrix4x4
    #      QSGRenderer::m_current_model_view_matrix
    address = self.uglySide.call(
        'ritual_get_11QSGRenderer27m_current_model_view_matrix',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @m_current_opacity.GET
  def _getM_current_opacity(self) -> float:
    """
    Reads Qt's data member 'qreal QSGRenderer::m_current_opacity'.
    """
    #  reads the data member qreal QSGRenderer::m_current_opacity
    return self.uglySide.call('ritual_get_11QSGRenderer17m_current_opacity')

  @m_current_determinant.GET
  def _getM_current_determinant(self) -> float:
    """
    Reads Qt's data member 'qreal QSGRenderer::m_current_determinant'.
    """
    #  reads the data member qreal QSGRenderer::m_current_determinant
    return self.uglySide.call(
        'ritual_get_11QSGRenderer21m_current_determinant',
    )

  @m_device_pixel_ratio.GET
  def _getM_device_pixel_ratio(self) -> float:
    """
    Reads Qt's data member 'qreal QSGRenderer::m_device_pixel_ratio'.
    """
    #  reads the data member qreal QSGRenderer::m_device_pixel_ratio
    return self.uglySide.call(
        'ritual_get_11QSGRenderer20m_device_pixel_ratio',
    )

  @m_context.GET
  def _getM_context(self) -> Optional[QSGRenderContext]:
    """
    Reads Qt's data member 'QSGRenderContext * QSGRenderer::m_context'.
    """
    #  reads the data member QSGRenderContext * QSGRenderer::m_context
    address = self.uglySide.call('ritual_get_11QSGRenderer9m_context')
    from . import QSGRenderContext
    return QSGRenderContext._cuteAt(address)

  @m_current_uniform_data.GET
  def _getM_current_uniform_data(self) -> Optional[QByteArray]:
    """
    Reads Qt's data member 'QByteArray *
    QSGRenderer::m_current_uniform_data'.
    """
    #  reads the data member QByteArray * QSGRenderer::m_current_uniform_data
    address = self.uglySide.call(
        'ritual_get_11QSGRenderer22m_current_uniform_data',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteAt(address)

  @m_current_resource_update_batch.GET
  def _getM_current_resource_update_batch(
      self,
  ) -> Optional[QRhiResourceUpdateBatch]:
    """
    Reads Qt's data member 'QRhiResourceUpdateBatch *
    QSGRenderer::m_current_resource_update_batch'.
    """
    #  reads the data member QRhiResourceUpdateBatch *
    #      QSGRenderer::m_current_resource_update_batch
    address = self.uglySide.call(
        'ritual_get_11QSGRenderer31m_current_resource_update_batch',
    )
    from ..QtGui import QRhiResourceUpdateBatch
    return QRhiResourceUpdateBatch._cuteAt(address)

  @m_rhi.GET
  def _getM_rhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi * QSGRenderer::m_rhi'.
    """
    #  reads the data member QRhi * QSGRenderer::m_rhi
    address = self.uglySide.call('ritual_get_11QSGRenderer5m_rhi')
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  @m_rt.GET
  def _getM_rt(self) -> QSGRenderTarget:
    """
    Reads Qt's data member 'QSGRenderTarget QSGRenderer::m_rt' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSGRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QSGRenderTarget QSGRenderer::m_rt
    address = self.uglySide.call('ritual_get_11QSGRenderer4m_rt')
    from . import QSGRenderTarget
    return QSGRenderTarget._cuteInside(address, self)

  @m_node_updater.GET
  def _getM_node_updater(self) -> Optional[QSGNodeUpdater]:
    """
    Reads Qt's data member 'QSGNodeUpdater * QSGRenderer::m_node_updater'.
    """
    #  reads the data member QSGNodeUpdater * QSGRenderer::m_node_updater
    address = self.uglySide.call('ritual_get_11QSGRenderer14m_node_updater')
    from . import QSGNodeUpdater
    return QSGNodeUpdater._cuteAt(address)

  @m_nodes_to_preprocess.GET
  def _getM_nodes_to_preprocess(self) -> QSet[QSGNode]:
    """
    Reads Qt's data member 'QSet<QSGNode *>
    QSGRenderer::m_nodes_to_preprocess' in place: what it gives stands for
    the member itself, and a change made through it changes this QSGRenderer.
    It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QSGNode *>
    #      QSGRenderer::m_nodes_to_preprocess
    address = self.uglySide.call(
        'ritual_get_11QSGRenderer21m_nodes_to_preprocess',
    )
    return QSet[QSGNode]._cuteInside(address, self)

  @m_nodes_dont_preprocess.GET
  def _getM_nodes_dont_preprocess(self) -> QSet[QSGNode]:
    """
    Reads Qt's data member 'QSet<QSGNode *>
    QSGRenderer::m_nodes_dont_preprocess' in place: what it gives stands for
    the member itself, and a change made through it changes this QSGRenderer.
    It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QSGNode *>
    #      QSGRenderer::m_nodes_dont_preprocess
    address = self.uglySide.call(
        'ritual_get_11QSGRenderer23m_nodes_dont_preprocess',
    )
    return QSet[QSGNode]._cuteInside(address, self)

  @m_changed_emitted.GET
  def _getM_changed_emitted(self) -> int:
    """
    Reads Qt's data member 'uint QSGRenderer::m_changed_emitted'.
    """
    #  reads the data member uint QSGRenderer::m_changed_emitted
    return self.uglySide.call('ritual_get_11QSGRenderer17m_changed_emitted')

  @m_is_rendering.GET
  def _getM_is_rendering(self) -> int:
    """
    Reads Qt's data member 'uint QSGRenderer::m_is_rendering'.
    """
    #  reads the data member uint QSGRenderer::m_is_rendering
    return self.uglySide.call('ritual_get_11QSGRenderer14m_is_rendering')

  @m_is_preprocessing.GET
  def _getM_is_preprocessing(self) -> int:
    """
    Reads Qt's data member 'uint QSGRenderer::m_is_preprocessing'.
    """
    #  reads the data member uint QSGRenderer::m_is_preprocessing
    return self.uglySide.call('ritual_get_11QSGRenderer18m_is_preprocessing')

  @overload(int)
  def currentProjectionMatrix(self, index: int) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QSGRenderer::currentProjectionMatrix(int index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrenderer.html#currentProjectionMatrix

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QSGRenderer::currentProjectionMatrix(int index) const
    address = self.uglySide.call(
        'ritual_ZNK11QSGRenderer23currentProjectionMatrixEi', index,
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  def currentModelViewMatrix(self) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QSGRenderer::currentModelViewMatrix() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrenderer.html#currentModelViewMatrix

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QSGRenderer::currentModelViewMatrix() const
    address = self.uglySide.call(
        'ritual_ZNK11QSGRenderer22currentModelViewMatrixEv',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  @overload(int)
  def currentCombinedMatrix(self, index: int) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QSGRenderer::currentCombinedMatrix(int index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrenderer.html#currentCombinedMatrix

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QSGRenderer::currentCombinedMatrix(int index) const
    address = self.uglySide.call(
        'ritual_ZNK11QSGRenderer21currentCombinedMatrixEi', index,
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  def currentOpacity(self) -> float:
    """
    Calls Qt's 'qreal QSGRenderer::currentOpacity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrenderer.html#currentOpacity
    """
    #  qreal QSGRenderer::currentOpacity() const
    return self.uglySide.call('ritual_ZNK11QSGRenderer14currentOpacityEv')

  def determinant(self) -> float:
    """
    Calls Qt's 'qreal QSGRenderer::determinant() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrenderer.html#determinant
    """
    #  qreal QSGRenderer::determinant() const
    return self.uglySide.call('ritual_ZNK11QSGRenderer11determinantEv')

  def devicePixelRatio(self) -> float:
    """
    Calls Qt's 'qreal QSGRenderer::devicePixelRatio() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrenderer.html#devicePixelRatio
    """
    #  qreal QSGRenderer::devicePixelRatio() const
    return self.uglySide.call('ritual_ZNK11QSGRenderer16devicePixelRatioEv')

  def context(self) -> Optional[QSGRenderContext]:
    """
    Calls Qt's 'QSGRenderContext *QSGRenderer::context() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrenderer.html#context

    Returns
    -------

    Optional[QSGRenderContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGRenderContext *QSGRenderer::context() const
    address = self.uglySide.call('ritual_ZNK11QSGRenderer7contextEv')
    from . import QSGRenderContext
    return QSGRenderContext._cuteAt(address)

  def isMirrored(self) -> bool:
    """
    Calls Qt's 'bool QSGRenderer::isMirrored() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrenderer.html#isMirrored
    """
    #  bool QSGRenderer::isMirrored() const
    return self.uglySide.call('ritual_ZNK11QSGRenderer10isMirroredEv')

  def nodeUpdater(self) -> Optional[QSGNodeUpdater]:
    """
    Calls Qt's 'QSGNodeUpdater *QSGRenderer::nodeUpdater() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrenderer.html#nodeUpdater

    Returns
    -------

    Optional[QSGNodeUpdater]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGNodeUpdater *QSGRenderer::nodeUpdater() const
    address = self.uglySide.call('ritual_ZNK11QSGRenderer11nodeUpdaterEv')
    from . import QSGNodeUpdater
    return QSGNodeUpdater._cuteAt(address)

  @overload(QSGMaterialShader.RenderState.DirtyStates)
  def state(
      self,
      dirty: QSGMaterialShader.RenderState.DirtyStates,
  ) -> QSGMaterialShader.RenderState:
    """
    Calls Qt's 'QSGMaterialShader::RenderState
    QSGRenderer::state(QSGMaterialShader::RenderState::DirtyStates dirty)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrenderer.html#state

    Parameters
    ----------

    dirty : QSGMaterialShader.RenderState.DirtyStates
      Passed on as its number.

    Returns
    -------

    QSGMaterialShader.RenderState
      A new cute QSGMaterialShader::RenderState around the copy Qt gave back.
      Python owns it.
    """
    #  QSGMaterialShader::RenderState
    #      QSGRenderer::state(QSGMaterialShader::RenderState::DirtyStates
    #      dirty) const
    address = self.uglySide.call(
        'ritual_ZNK11QSGRenderer5stateE6QFlagsIN17QSGMaterialShader11Render'
        'State10DirtyStateEE',
        dirty.value,
    )
    return QSGMaterialShader.RenderState._cuteOwning(address)

  def hasVisualizationModeWithContinuousUpdate(self) -> bool:
    """
    Calls Qt's 'bool QSGRenderer::hasVisualizationModeWithContinuousUpdate()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrenderer.html
    """
    #  bool QSGRenderer::hasVisualizationModeWithContinuousUpdate() const
    ritual = (
        'ritual_ZNK11QSGRenderer40hasVisualizationModeWithContinuousUpdateE'
        'v')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QSGRenderer40hasVisualizationModeWithContinuousU'
          'pdateEv')
    return self.uglySide.call(ritual)

  def currentUniformData(self) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray *QSGRenderer::currentUniformData() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrenderer.html#currentUniformData

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QByteArray *QSGRenderer::currentUniformData() const
    address = self.uglySide.call(
        'ritual_ZNK11QSGRenderer18currentUniformDataEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteAt(address)

  def currentResourceUpdateBatch(self) -> Optional[QRhiResourceUpdateBatch]:
    """
    Calls Qt's 'QRhiResourceUpdateBatch
    *QSGRenderer::currentResourceUpdateBatch() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrenderer.html#currentResourceUpdateBatch

    Returns
    -------

    Optional[QRhiResourceUpdateBatch]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiResourceUpdateBatch *QSGRenderer::currentResourceUpdateBatch()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK11QSGRenderer26currentResourceUpdateBatchEv',
    )
    from ..QtGui import QRhiResourceUpdateBatch
    return QRhiResourceUpdateBatch._cuteAt(address)

  def currentRhi(self) -> Optional[QRhi]:
    """
    Calls Qt's 'QRhi *QSGRenderer::currentRhi() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrenderer.html#currentRhi

    Returns
    -------

    Optional[QRhi]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhi *QSGRenderer::currentRhi() const
    address = self.uglySide.call('ritual_ZNK11QSGRenderer10currentRhiEv')
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  def renderTarget(self) -> QSGRenderTarget:
    """
    Calls Qt's 'const QSGRenderTarget &QSGRenderer::renderTarget() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrenderer.html#renderTarget

    Returns
    -------

    QSGRenderTarget
      A new cute QSGRenderTarget around the copy Qt gave back. Python owns
      it.
    """
    #  const QSGRenderTarget &QSGRenderer::renderTarget() const
    address = self.uglySide.call('ritual_ZNK11QSGRenderer12renderTargetEv')
    from . import QSGRenderTarget
    return QSGRenderTarget._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_current_model_view_matrix.SET
  def _setM_current_model_view_matrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4
    QSGRenderer::m_current_model_view_matrix'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_current_model_view_matrix', value, QMatrix4x4)
    #  writes the data member QMatrix4x4
    #      QSGRenderer::m_current_model_view_matrix
    self.uglySide.call(
        'ritual_set_11QSGRenderer27m_current_model_view_matrix',
        self._valueOf(value),
    )

  @m_current_opacity.SET
  def _setM_current_opacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSGRenderer::m_current_opacity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_current_opacity', value, int, float)
    #  writes the data member qreal QSGRenderer::m_current_opacity
    self.uglySide.call('ritual_set_11QSGRenderer17m_current_opacity', value)

  @m_current_determinant.SET
  def _setM_current_determinant(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSGRenderer::m_current_determinant'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_current_determinant', value, int, float)
    #  writes the data member qreal QSGRenderer::m_current_determinant
    self.uglySide.call(
        'ritual_set_11QSGRenderer21m_current_determinant', value,
    )

  @m_device_pixel_ratio.SET
  def _setM_device_pixel_ratio(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSGRenderer::m_device_pixel_ratio'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_device_pixel_ratio', value, int, float)
    #  writes the data member qreal QSGRenderer::m_device_pixel_ratio
    self.uglySide.call(
        'ritual_set_11QSGRenderer20m_device_pixel_ratio', value,
    )

  @m_context.SET
  def _setM_context(self, value: QSGRenderContext) -> None:
    """
    Writes Qt's data member 'QSGRenderContext * QSGRenderer::m_context'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSGRenderContext
    if not isinstance(value, (QSGRenderContext, NoneType)):
      raise TypeException('m_context', value, QSGRenderContext, NoneType)
    #  writes the data member QSGRenderContext * QSGRenderer::m_context
    self.uglySide.call(
        'ritual_set_11QSGRenderer9m_context', self._addressOf(value),
    )

  @m_current_uniform_data.SET
  def _setM_current_uniform_data(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray *
    QSGRenderer::m_current_uniform_data'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, (QByteArray, NoneType)):
      raise TypeException(
          'm_current_uniform_data', value, QByteArray, NoneType)
    #  writes the data member QByteArray *
    #      QSGRenderer::m_current_uniform_data
    self.uglySide.call(
        'ritual_set_11QSGRenderer22m_current_uniform_data',
        self._addressOf(value),
    )

  @m_current_resource_update_batch.SET
  def _setM_current_resource_update_batch(
      self,
      value: QRhiResourceUpdateBatch,
  ) -> None:
    """
    Writes Qt's data member 'QRhiResourceUpdateBatch *
    QSGRenderer::m_current_resource_update_batch'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiResourceUpdateBatch
    if not isinstance(value, (QRhiResourceUpdateBatch, NoneType)):
      raise TypeException(
          'm_current_resource_update_batch', value, QRhiResourceUpdateBatch, NoneType)
    #  writes the data member QRhiResourceUpdateBatch *
    #      QSGRenderer::m_current_resource_update_batch
    self.uglySide.call(
        'ritual_set_11QSGRenderer31m_current_resource_update_batch',
        self._addressOf(value),
    )

  @m_rhi.SET
  def _setM_rhi(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi * QSGRenderer::m_rhi'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhi
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('m_rhi', value, QRhi, NoneType)
    #  writes the data member QRhi * QSGRenderer::m_rhi
    self.uglySide.call(
        'ritual_set_11QSGRenderer5m_rhi', self._addressOf(value),
    )

  @m_rt.SET
  def _setM_rt(self, value: QSGRenderTarget) -> None:
    """
    Writes Qt's data member 'QSGRenderTarget QSGRenderer::m_rt'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QSGRenderTarget
    if not isinstance(value, QSGRenderTarget):
      raise TypeException('m_rt', value, QSGRenderTarget)
    #  writes the data member QSGRenderTarget QSGRenderer::m_rt
    self.uglySide.call('ritual_set_11QSGRenderer4m_rt', self._valueOf(value))

  @m_node_updater.SET
  def _setM_node_updater(self, value: QSGNodeUpdater) -> None:
    """
    Writes Qt's data member 'QSGNodeUpdater * QSGRenderer::m_node_updater'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSGNodeUpdater
    if not isinstance(value, (QSGNodeUpdater, NoneType)):
      raise TypeException('m_node_updater', value, QSGNodeUpdater, NoneType)
    #  writes the data member QSGNodeUpdater * QSGRenderer::m_node_updater
    self.uglySide.call(
        'ritual_set_11QSGRenderer14m_node_updater', self._addressOf(value),
    )

  @m_nodes_to_preprocess.SET
  def _setM_nodes_to_preprocess(self, value: QSet[QSGNode]) -> None:
    """
    Writes Qt's data member 'QSet<QSGNode *>
    QSGRenderer::m_nodes_to_preprocess'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[QSGNode](value)
    if not isinstance(value, QSet[QSGNode]):
      raise TypeException('m_nodes_to_preprocess', value, QSet[QSGNode])
    #  writes the data member QSet<QSGNode *>
    #      QSGRenderer::m_nodes_to_preprocess
    self.uglySide.call(
        'ritual_set_11QSGRenderer21m_nodes_to_preprocess',
        self._valueOf(value),
    )

  @m_nodes_dont_preprocess.SET
  def _setM_nodes_dont_preprocess(self, value: QSet[QSGNode]) -> None:
    """
    Writes Qt's data member 'QSet<QSGNode *>
    QSGRenderer::m_nodes_dont_preprocess'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[QSGNode](value)
    if not isinstance(value, QSet[QSGNode]):
      raise TypeException('m_nodes_dont_preprocess', value, QSet[QSGNode])
    #  writes the data member QSet<QSGNode *>
    #      QSGRenderer::m_nodes_dont_preprocess
    self.uglySide.call(
        'ritual_set_11QSGRenderer23m_nodes_dont_preprocess',
        self._valueOf(value),
    )

  @m_changed_emitted.SET
  def _setM_changed_emitted(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGRenderer::m_changed_emitted'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_changed_emitted', value, int)
    #  writes the data member uint QSGRenderer::m_changed_emitted
    self.uglySide.call('ritual_set_11QSGRenderer17m_changed_emitted', value)

  @m_is_rendering.SET
  def _setM_is_rendering(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGRenderer::m_is_rendering'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_is_rendering', value, int)
    #  writes the data member uint QSGRenderer::m_is_rendering
    self.uglySide.call('ritual_set_11QSGRenderer14m_is_rendering', value)

  @m_is_preprocessing.SET
  def _setM_is_preprocessing(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGRenderer::m_is_preprocessing'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_is_preprocessing', value, int)
    #  writes the data member uint QSGRenderer::m_is_preprocessing
    self.uglySide.call('ritual_set_11QSGRenderer18m_is_preprocessing', value)

  @overload(float)
  def setDevicePixelRatio(self, ratio: float) -> None:
    """
    Calls Qt's 'void QSGRenderer::setDevicePixelRatio(qreal ratio)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrenderer.html#setDevicePixelRatio

    Parameters
    ----------

    ratio : float
      Passed on as it is.
    """
    #  void QSGRenderer::setDevicePixelRatio(qreal ratio)
    self.uglySide.call(
        'ritual_ZN11QSGRenderer19setDevicePixelRatioEd', ratio,
    )

  @overload(QSGNodeUpdater)
  @overload(NoneType)
  def setNodeUpdater(self, updater: Optional[QSGNodeUpdater]) -> None:
    """
    Calls Qt's 'void QSGRenderer::setNodeUpdater(QSGNodeUpdater *updater)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrenderer.html#setNodeUpdater

    Parameters
    ----------

    updater : Optional[QSGNodeUpdater]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGRenderer::setNodeUpdater(QSGNodeUpdater *updater)
    self.uglySide.call(
        'ritual_ZN11QSGRenderer14setNodeUpdaterEP14QSGNodeUpdater',
        self._addressOf(updater),
    )

  @overload(QByteArray)
  def setVisualizationMode(self, mode: QByteArray) -> None:
    """
    Calls Qt's 'void QSGRenderer::setVisualizationMode(const QByteArray
    &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrenderer.html#setVisualizationMode

    Parameters
    ----------

    mode : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSGRenderer::setVisualizationMode(const QByteArray &a0)
    ritual = 'ritual_ZN11QSGRenderer20setVisualizationModeERK10QByteArray'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QSGRenderer20setVisualizationModeERK10QByteArray')
    self.uglySide.call(ritual, self._valueOf(mode))

  @overload(QSGRenderTarget)
  def setRenderTarget(self, rt: QSGRenderTarget) -> None:
    """
    Calls Qt's 'void QSGRenderer::setRenderTarget(const QSGRenderTarget
    &rt)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrenderer.html#setRenderTarget

    Parameters
    ----------

    rt : QSGRenderTarget
      Passed on as a value: Qt reads the C++ QSGRenderTarget, which stays
      Python's own.
    """
    #  void QSGRenderer::setRenderTarget(const QSGRenderTarget &rt)
    self.uglySide.call(
        'ritual_ZN11QSGRenderer15setRenderTargetERK15QSGRenderTarget',
        self._valueOf(rt),
    )

  @overload(int, int, object)
  @overload(int, NoneType, object)
  @overload(NoneType, int, object)
  @overload(NoneType, NoneType, object)
  def setRenderPassRecordingCallbacks(
      self,
      start: Optional[int],
      end: Optional[int],
      userData: object,
  ) -> None:
    """
    Calls Qt's 'void
    QSGRenderer::setRenderPassRecordingCallbacks(QSGRenderContext::
    RenderPassCallback start, QSGRenderContext::RenderPassCallback end, void
    *userData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrenderer.html#setRenderPassRecordingCallbacks

    Parameters
    ----------

    start : Optional[int]
      The address of a 'void (*)(void *)', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    end : Optional[int]
      The address of a 'void (*)(void *)', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    userData : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QSGRenderer::setRenderPassRecordingCallbacks(QSGRenderContext::
    #      RenderPassCallback start, QSGRenderContext::RenderPassCallback
    #      end, void *userData)
    userData = self._memoryOf(userData, None, True)
    self.uglySide.call(
        'ritual_ZN11QSGRenderer31setRenderPassRecordingCallbacksEPFvPvES2_S'
        '0_',
        start, end, userData[0],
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

  @overload(QSGRenderContext)
  @overload(NoneType)
  def __init__(self, context: Optional[QSGRenderContext]) -> None:
    """
    Notes what was given, for Qt's 'QSGRenderer::QSGRenderer(QSGRenderContext
    *context)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsgrenderer.html#QSGRenderer

    Parameters
    ----------

    context : Optional[QSGRenderContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSGRenderer::QSGRenderer(QSGRenderContext *context)
    self._noteCreation(QSGRenderer, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN11QSGRendererC1EP16QSGRenderContext',
        self._addressOf(context),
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

  def renderScene(self) -> None:
    """
    Calls Qt's 'void QSGRenderer::renderScene()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrenderer.html#renderScene
    """
    #  void QSGRenderer::renderScene()
    ritual = 'ritual_ZN11QSGRenderer11renderSceneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSGRenderer11renderSceneEv'
    self.uglySide.call(ritual)

  def prepareSceneInline(self) -> None:
    """
    Calls Qt's 'void QSGRenderer::prepareSceneInline()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrenderer.html#prepareSceneInline
    """
    #  void QSGRenderer::prepareSceneInline()
    ritual = 'ritual_ZN11QSGRenderer18prepareSceneInlineEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSGRenderer18prepareSceneInlineEv'
    self.uglySide.call(ritual)

  def renderSceneInline(self) -> None:
    """
    Calls Qt's 'void QSGRenderer::renderSceneInline()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrenderer.html#renderSceneInline
    """
    #  void QSGRenderer::renderSceneInline()
    ritual = 'ritual_ZN11QSGRenderer17renderSceneInlineEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSGRenderer17renderSceneInlineEv'
    self.uglySide.call(ritual)

  @overload(QSGNode, QSGNode.DirtyState)
  @overload(NoneType, QSGNode.DirtyState)
  def nodeChanged(
      self,
      node: Optional[QSGNode],
      state: QSGNode.DirtyState,
  ) -> None:
    """
    Calls Qt's 'void QSGRenderer::nodeChanged(QSGNode *node,
    QSGNode::DirtyState state)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrenderer.html#nodeChanged

    Parameters
    ----------

    node : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    state : QSGNode.DirtyState
      Passed on as its number.
    """
    #  void QSGRenderer::nodeChanged(QSGNode *node, QSGNode::DirtyState
    #      state)
    ritual = (
        'ritual_ZN11QSGRenderer11nodeChangedEP7QSGNode6QFlagsINS0_13DirtySt'
        'ateBitEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QSGRenderer11nodeChangedEP7QSGNode6QFlagsINS0_13D'
          'irtyStateBitEE')
    self.uglySide.call(ritual, self._addressOf(node, 'QSGNode'), state.value)

  def releaseCachedResources(self) -> None:
    """
    Calls Qt's 'void QSGRenderer::releaseCachedResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrenderer.html#releaseCachedResources
    """
    #  void QSGRenderer::releaseCachedResources()
    ritual = 'ritual_ZN11QSGRenderer22releaseCachedResourcesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSGRenderer22releaseCachedResourcesEv'
    self.uglySide.call(ritual)

  def clearChangedFlag(self) -> None:
    """
    Calls Qt's 'void QSGRenderer::clearChangedFlag()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrenderer.html#clearChangedFlag
    """
    #  void QSGRenderer::clearChangedFlag()
    self.uglySide.call('ritual_ZN11QSGRenderer16clearChangedFlagEv')

  @abstract
  def render(self) -> None:
    """
    Qt's 'void QSGRenderer::render()', an abstract method: a class built on
    QSGRenderer writes it, and Qt calls what it wrote. worktoy's '@abstract'
    makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsgrenderer.html#render
    """

  def prepareInline(self) -> None:
    """
    Calls Qt's 'void QSGRenderer::prepareInline()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrenderer.html#prepareInline
    """
    #  void QSGRenderer::prepareInline()
    ritual = 'ritual_ZN11QSGRenderer13prepareInlineEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSGRenderer13prepareInlineEv'
    self.uglySide.call(ritual)

  def renderInline(self) -> None:
    """
    Calls Qt's 'void QSGRenderer::renderInline()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrenderer.html#renderInline
    """
    #  void QSGRenderer::renderInline()
    ritual = 'ritual_ZN11QSGRenderer12renderInlineEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSGRenderer12renderInlineEv'
    self.uglySide.call(ritual)

  def preprocess(self) -> None:
    """
    Calls Qt's 'void QSGRenderer::preprocess()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrenderer.html#preprocess
    """
    #  void QSGRenderer::preprocess()
    ritual = 'ritual_ZN11QSGRenderer10preprocessEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSGRenderer10preprocessEv'
    self.uglySide.call(ritual)

  @overload(QSGNode)
  @overload(NoneType)
  def addNodesToPreprocess(self, node: Optional[QSGNode]) -> None:
    """
    Calls Qt's 'void QSGRenderer::addNodesToPreprocess(QSGNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrenderer.html#addNodesToPreprocess

    Parameters
    ----------

    node : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGRenderer::addNodesToPreprocess(QSGNode *node)
    self.uglySide.call(
        'ritual_ZN11QSGRenderer20addNodesToPreprocessEP7QSGNode',
        self._addressOf(node, 'QSGNode'),
    )

  @overload(QSGNode)
  @overload(NoneType)
  def removeNodesToPreprocess(self, node: Optional[QSGNode]) -> None:
    """
    Calls Qt's 'void QSGRenderer::removeNodesToPreprocess(QSGNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrenderer.html#removeNodesToPreprocess

    Parameters
    ----------

    node : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGRenderer::removeNodesToPreprocess(QSGNode *node)
    self.uglySide.call(
        'ritual_ZN11QSGRenderer23removeNodesToPreprocessEP7QSGNode',
        self._addressOf(node, 'QSGNode'),
    )
