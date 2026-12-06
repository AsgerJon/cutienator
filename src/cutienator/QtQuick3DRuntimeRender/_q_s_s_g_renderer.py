"""
QSSGRenderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderer to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRect
  from . import QSSGLayerRenderData, QSSGRenderContextInterface
  from . import QSSGRenderGraphObject, QSSGRenderItem2D, QSSGRenderItem2DData
  from . import QSSGRenderLayer, QSSGRhiCubeRenderer, QSSGRhiQuadRenderer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRect = WAIT['QRect']
  QSSGLayerRenderData = WAIT['QSSGLayerRenderData']
  QSSGRenderGraphObject = WAIT['QSSGRenderGraphObject']
  QSSGRenderItem2D = WAIT['QSSGRenderItem2D']
  QSSGRenderItem2DData = WAIT['QSSGRenderItem2DData']
  QSSGRenderLayer = WAIT['QSSGRenderLayer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderer: a plain Python object standing in front
  of one C++ QSSGRenderer.

  What exists
  -----------

  Every function of Qt's QSSGRenderer that has a ritual and that Python can
  call so far, 29 names in all: 'prepareLayerForRender', 'rhiPrepare',
  'rhiRender', 'beginFrame', 'endFrame', 'frameCount', 'setViewport',
  'viewport', 'setDpr', 'dpr', 'setScissorRect', 'scissorRect', 'frameDepth',
  'rhiQuadRenderer', 'rhiCubeRenderer', 'contextInterface',
  'beginSubLayerRender', 'endSubLayerRender', 'releaseItem2DData',
  'cleanupResources', 'getOrCreateLayerRenderData', 'beginLayerRender',
  'endLayerRender', 'addMaterialDirtyClear', 'cleanupUnreferencedBuffers',
  'resetResourceCounters', 'releaseCachedResources', 'registerItem2DData',
  'unregisterItem2DData'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QSSGRenderer that Python can read are
  attributes, 10 in all: 'm_contextInterface', 'm_globalPickingEnabled',
  'm_currentLayer', 'm_materialClearDirty', 'm_qsgRenderContext',
  'm_activeFrameRef', 'm_frameCount', 'm_viewport', 'm_dpr', 'm_scissorRect';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderer::~QSSGRenderer()': the destructor: Python never
    removes a C++ QSSGRenderer.
  - Qt's 'void QSSGRenderer::cleanupResources(QSet<QSSGRenderGraphObject *>
    &resources)': takes in Python what 'void
    QSSGRenderer::cleanupResources(QList<QSSGRenderGraphObject *>
    &resources)' takes.
  - Qt's 'writes the data member QPointer<QSGRenderContext>
    QSSGRenderer::m_qsgRenderContext': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  2 of the 34 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSSGRenderer is created at the first use, not by
    'QSSGRenderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderer, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_contextInterface = Field()
  m_globalPickingEnabled = Field()
  m_currentLayer = Field()
  m_materialClearDirty = Field()
  m_qsgRenderContext = Field()
  m_activeFrameRef = Field()
  m_frameCount = Field()
  m_viewport = Field()
  m_dpr = Field()
  m_scissorRect = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_contextInterface.GET
  def _getM_contextInterface(self) -> Optional[QSSGRenderContextInterface]:
    """
    Reads Qt's data member 'QSSGRenderContextInterface *
    QSSGRenderer::m_contextInterface'.
    """
    #  reads the data member QSSGRenderContextInterface *
    #      QSSGRenderer::m_contextInterface
    address = self.uglySide.call(
        'ritual_get_12QSSGRenderer18m_contextInterface',
    )
    from . import QSSGRenderContextInterface
    return QSSGRenderContextInterface._cuteAt(address)

  @m_globalPickingEnabled.GET
  def _getM_globalPickingEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderer::m_globalPickingEnabled'.
    """
    #  reads the data member bool QSSGRenderer::m_globalPickingEnabled
    return self.uglySide.call(
        'ritual_get_12QSSGRenderer22m_globalPickingEnabled',
    )

  @m_currentLayer.GET
  def _getM_currentLayer(self) -> Optional[QSSGLayerRenderData]:
    """
    Reads Qt's data member 'QSSGLayerRenderData *
    QSSGRenderer::m_currentLayer'.
    """
    #  reads the data member QSSGLayerRenderData *
    #      QSSGRenderer::m_currentLayer
    address = self.uglySide.call('ritual_get_12QSSGRenderer14m_currentLayer')
    from . import QSSGLayerRenderData
    return QSSGLayerRenderData._cuteAt(address)

  @m_materialClearDirty.GET
  def _getM_materialClearDirty(self) -> QSet[QSSGRenderGraphObject]:
    """
    Reads Qt's data member 'QSet<QSSGRenderGraphObject *>
    QSSGRenderer::m_materialClearDirty' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QSSGRenderGraphObject *>
    #      QSSGRenderer::m_materialClearDirty
    address = self.uglySide.call(
        'ritual_get_12QSSGRenderer20m_materialClearDirty',
    )
    from . import QSSGRenderGraphObject
    return QSet[QSSGRenderGraphObject]._cuteInside(address, self)

  @m_qsgRenderContext.GET
  def _getM_qsgRenderContext(self) -> Optional[QSGRenderContext]:
    """
    Reads Qt's data member 'QPointer<QSGRenderContext>
    QSSGRenderer::m_qsgRenderContext'.
    """
    #  reads the data member QPointer<QSGRenderContext>
    #      QSSGRenderer::m_qsgRenderContext
    address = self.uglySide.call(
        'ritual_get_12QSSGRenderer18m_qsgRenderContext',
    )
    from ..QtQuick import QSGRenderContext
    return QSGRenderContext._cuteAt(address)

  @m_activeFrameRef.GET
  def _getM_activeFrameRef(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGRenderer::m_activeFrameRef'.
    """
    #  reads the data member quint32 QSSGRenderer::m_activeFrameRef
    return self.uglySide.call('ritual_get_12QSSGRenderer16m_activeFrameRef')

  @m_frameCount.GET
  def _getM_frameCount(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGRenderer::m_frameCount'.
    """
    #  reads the data member quint32 QSSGRenderer::m_frameCount
    return self.uglySide.call('ritual_get_12QSSGRenderer12m_frameCount')

  @m_viewport.GET
  def _getM_viewport(self) -> QRect:
    """
    Reads Qt's data member 'QRect QSSGRenderer::m_viewport' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QSSGRenderer::m_viewport
    address = self.uglySide.call('ritual_get_12QSSGRenderer10m_viewport')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_dpr.GET
  def _getM_dpr(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderer::m_dpr'.
    """
    #  reads the data member float QSSGRenderer::m_dpr
    return self.uglySide.call('ritual_get_12QSSGRenderer5m_dpr')

  @m_scissorRect.GET
  def _getM_scissorRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QSSGRenderer::m_scissorRect' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSSGRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QSSGRenderer::m_scissorRect
    address = self.uglySide.call('ritual_get_12QSSGRenderer13m_scissorRect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  def frameCount(self) -> int:
    """
    Calls Qt's 'quint32 QSSGRenderer::frameCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderer.html#frameCount
    """
    #  quint32 QSSGRenderer::frameCount() const
    return self.uglySide.call('ritual_ZNK12QSSGRenderer10frameCountEv')

  def viewport(self) -> QRect:
    """
    Calls Qt's 'QRect QSSGRenderer::viewport() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderer.html#viewport

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QSSGRenderer::viewport() const
    address = self.uglySide.call('ritual_ZNK12QSSGRenderer8viewportEv')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def dpr(self) -> float:
    """
    Calls Qt's 'float QSSGRenderer::dpr() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderer.html#dpr
    """
    #  float QSSGRenderer::dpr() const
    return self.uglySide.call('ritual_ZNK12QSSGRenderer3dprEv')

  def scissorRect(self) -> QRect:
    """
    Calls Qt's 'QRect QSSGRenderer::scissorRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderer.html#scissorRect

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QSSGRenderer::scissorRect() const
    address = self.uglySide.call('ritual_ZNK12QSSGRenderer11scissorRectEv')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def frameDepth(self) -> int:
    """
    Calls Qt's 'quint32 QSSGRenderer::frameDepth() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderer.html#frameDepth
    """
    #  quint32 QSSGRenderer::frameDepth() const
    return self.uglySide.call('ritual_ZNK12QSSGRenderer10frameDepthEv')

  def rhiQuadRenderer(self) -> Optional[QSSGRhiQuadRenderer]:
    """
    Calls Qt's 'const std::unique_ptr<QSSGRhiQuadRenderer>
    &QSSGRenderer::rhiQuadRenderer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderer.html#rhiQuadRenderer

    Returns
    -------

    Optional[QSSGRhiQuadRenderer]
      The cute object standing for the object Qt points at, which stays Qt's;
      None when it points at none.
    """
    #  const std::unique_ptr<QSSGRhiQuadRenderer>
    #      &QSSGRenderer::rhiQuadRenderer() const
    address = self.uglySide.call(
        'ritual_ZNK12QSSGRenderer15rhiQuadRendererEv',
    )
    from . import QSSGRhiQuadRenderer
    return QSSGRhiQuadRenderer._cuteAt(address)

  def rhiCubeRenderer(self) -> Optional[QSSGRhiCubeRenderer]:
    """
    Calls Qt's 'const std::unique_ptr<QSSGRhiCubeRenderer>
    &QSSGRenderer::rhiCubeRenderer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderer.html#rhiCubeRenderer

    Returns
    -------

    Optional[QSSGRhiCubeRenderer]
      The cute object standing for the object Qt points at, which stays Qt's;
      None when it points at none.
    """
    #  const std::unique_ptr<QSSGRhiCubeRenderer>
    #      &QSSGRenderer::rhiCubeRenderer() const
    address = self.uglySide.call(
        'ritual_ZNK12QSSGRenderer15rhiCubeRendererEv',
    )
    from . import QSSGRhiCubeRenderer
    return QSSGRhiCubeRenderer._cuteAt(address)

  def contextInterface(self) -> Optional[QSSGRenderContextInterface]:
    """
    Calls Qt's 'QSSGRenderContextInterface *QSSGRenderer::contextInterface()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderer.html#contextInterface

    Returns
    -------

    Optional[QSSGRenderContextInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderContextInterface *QSSGRenderer::contextInterface() const
    address = self.uglySide.call(
        'ritual_ZNK12QSSGRenderer16contextInterfaceEv',
    )
    from . import QSSGRenderContextInterface
    return QSSGRenderContextInterface._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_contextInterface.SET
  def _setM_contextInterface(
      self,
      value: QSSGRenderContextInterface,
  ) -> None:
    """
    Writes Qt's data member 'QSSGRenderContextInterface *
    QSSGRenderer::m_contextInterface'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderContextInterface
    if not isinstance(value, (QSSGRenderContextInterface, NoneType)):
      raise TypeException(
          'm_contextInterface', value, QSSGRenderContextInterface, NoneType)
    #  writes the data member QSSGRenderContextInterface *
    #      QSSGRenderer::m_contextInterface
    self.uglySide.call(
        'ritual_set_12QSSGRenderer18m_contextInterface',
        self._addressOf(value),
    )

  @m_globalPickingEnabled.SET
  def _setM_globalPickingEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderer::m_globalPickingEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_globalPickingEnabled', value, bool)
    #  writes the data member bool QSSGRenderer::m_globalPickingEnabled
    self.uglySide.call(
        'ritual_set_12QSSGRenderer22m_globalPickingEnabled', value,
    )

  @m_currentLayer.SET
  def _setM_currentLayer(self, value: QSSGLayerRenderData) -> None:
    """
    Writes Qt's data member 'QSSGLayerRenderData *
    QSSGRenderer::m_currentLayer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGLayerRenderData
    if not isinstance(value, (QSSGLayerRenderData, NoneType)):
      raise TypeException(
          'm_currentLayer', value, QSSGLayerRenderData, NoneType)
    #  writes the data member QSSGLayerRenderData *
    #      QSSGRenderer::m_currentLayer
    self.uglySide.call(
        'ritual_set_12QSSGRenderer14m_currentLayer', self._addressOf(value),
    )

  @m_materialClearDirty.SET
  def _setM_materialClearDirty(
      self,
      value: QSet[QSSGRenderGraphObject],
  ) -> None:
    """
    Writes Qt's data member 'QSet<QSSGRenderGraphObject *>
    QSSGRenderer::m_materialClearDirty'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSSGRenderGraphObject
    if isinstance(value, (list, tuple)):
      value = QSet[QSSGRenderGraphObject](value)
    if not isinstance(value, QSet[QSSGRenderGraphObject]):
      raise TypeException(
          'm_materialClearDirty', value, QSet[QSSGRenderGraphObject])
    #  writes the data member QSet<QSSGRenderGraphObject *>
    #      QSSGRenderer::m_materialClearDirty
    self.uglySide.call(
        'ritual_set_12QSSGRenderer20m_materialClearDirty',
        self._valueOf(value),
    )

  @m_activeFrameRef.SET
  def _setM_activeFrameRef(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGRenderer::m_activeFrameRef'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_activeFrameRef', value, int)
    #  writes the data member quint32 QSSGRenderer::m_activeFrameRef
    self.uglySide.call('ritual_set_12QSSGRenderer16m_activeFrameRef', value)

  @m_frameCount.SET
  def _setM_frameCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGRenderer::m_frameCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_frameCount', value, int)
    #  writes the data member quint32 QSSGRenderer::m_frameCount
    self.uglySide.call('ritual_set_12QSSGRenderer12m_frameCount', value)

  @m_viewport.SET
  def _setM_viewport(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QSSGRenderer::m_viewport'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_viewport', value, QRect)
    #  writes the data member QRect QSSGRenderer::m_viewport
    self.uglySide.call(
        'ritual_set_12QSSGRenderer10m_viewport', self._valueOf(value),
    )

  @m_dpr.SET
  def _setM_dpr(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderer::m_dpr'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_dpr', value, int, float)
    #  writes the data member float QSSGRenderer::m_dpr
    self.uglySide.call('ritual_set_12QSSGRenderer5m_dpr', value)

  @m_scissorRect.SET
  def _setM_scissorRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QSSGRenderer::m_scissorRect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_scissorRect', value, QRect)
    #  writes the data member QRect QSSGRenderer::m_scissorRect
    self.uglySide.call(
        'ritual_set_12QSSGRenderer13m_scissorRect', self._valueOf(value),
    )

  @overload(QRect)
  def setViewport(self, inViewport: QRect) -> None:
    """
    Calls Qt's 'void QSSGRenderer::setViewport(QRect inViewport)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderer.html#setViewport

    Parameters
    ----------

    inViewport : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QSSGRenderer::setViewport(QRect inViewport)
    self.uglySide.call(
        'ritual_ZN12QSSGRenderer11setViewportE5QRect',
        self._valueOf(inViewport),
    )

  @overload(float)
  def setDpr(self, dpr: float) -> None:
    """
    Calls Qt's 'void QSSGRenderer::setDpr(float dpr)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderer.html#setDpr

    Parameters
    ----------

    dpr : float
      Passed on as it is.
    """
    #  void QSSGRenderer::setDpr(float dpr)
    self.uglySide.call('ritual_ZN12QSSGRenderer6setDprEf', dpr)

  @overload(QRect)
  def setScissorRect(self, inScissorRect: QRect) -> None:
    """
    Calls Qt's 'void QSSGRenderer::setScissorRect(QRect inScissorRect)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderer.html#setScissorRect

    Parameters
    ----------

    inScissorRect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QSSGRenderer::setScissorRect(QRect inScissorRect)
    self.uglySide.call(
        'ritual_ZN12QSSGRenderer14setScissorRectE5QRect',
        self._valueOf(inScissorRect),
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGRenderer::QSSGRenderer()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderer.html#QSSGRenderer
    """
    #  QSSGRenderer::QSSGRenderer()
    self._noteCreation(QSSGRenderer, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN12QSSGRendererC1Ev',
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

  @overload(QSSGRenderLayer)
  def prepareLayerForRender(self, inLayer: QSSGRenderLayer) -> bool:
    """
    Calls Qt's 'bool QSSGRenderer::prepareLayerForRender(QSSGRenderLayer
    &inLayer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderer.html#prepareLayerForRender

    Parameters
    ----------

    inLayer : QSSGRenderLayer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QSSGRenderer::prepareLayerForRender(QSSGRenderLayer &inLayer)
    return self.uglySide.call(
        'ritual_ZN12QSSGRenderer21prepareLayerForRenderER15QSSGRenderLayer',
        self._addressOf(inLayer),
    )

  @overload(QSSGRenderLayer)
  def rhiPrepare(self, inLayer: QSSGRenderLayer) -> None:
    """
    Calls Qt's 'void QSSGRenderer::rhiPrepare(QSSGRenderLayer &inLayer)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderer.html#rhiPrepare

    Parameters
    ----------

    inLayer : QSSGRenderLayer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRenderer::rhiPrepare(QSSGRenderLayer &inLayer)
    self.uglySide.call(
        'ritual_ZN12QSSGRenderer10rhiPrepareER15QSSGRenderLayer',
        self._addressOf(inLayer),
    )

  @overload(QSSGRenderLayer)
  def rhiRender(self, inLayer: QSSGRenderLayer) -> None:
    """
    Calls Qt's 'void QSSGRenderer::rhiRender(QSSGRenderLayer &inLayer)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderer.html#rhiRender

    Parameters
    ----------

    inLayer : QSSGRenderLayer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRenderer::rhiRender(QSSGRenderLayer &inLayer)
    self.uglySide.call(
        'ritual_ZN12QSSGRenderer9rhiRenderER15QSSGRenderLayer',
        self._addressOf(inLayer),
    )

  @overload(QSSGRenderLayer)
  @overload(QSSGRenderLayer, bool)
  def beginFrame(
      self,
      layer: QSSGRenderLayer,
      allowRecursion: bool = True,
  ) -> None:
    """
    Calls Qt's 'void QSSGRenderer::beginFrame(QSSGRenderLayer &layer, bool
    allowRecursion)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderer.html#beginFrame

    Parameters
    ----------

    layer : QSSGRenderLayer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    allowRecursion : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QSSGRenderer::beginFrame(QSSGRenderLayer &layer, bool
    #      allowRecursion)
    self.uglySide.call(
        'ritual_ZN12QSSGRenderer10beginFrameER15QSSGRenderLayerb',
        self._addressOf(layer), allowRecursion,
    )

  @overload(QSSGRenderLayer)
  @overload(QSSGRenderLayer, bool)
  def endFrame(
      self,
      layer: QSSGRenderLayer,
      allowRecursion: bool = True,
  ) -> bool:
    """
    Calls Qt's 'bool QSSGRenderer::endFrame(QSSGRenderLayer &layer, bool
    allowRecursion)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderer.html#endFrame

    Parameters
    ----------

    layer : QSSGRenderLayer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    allowRecursion : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  bool QSSGRenderer::endFrame(QSSGRenderLayer &layer, bool
    #      allowRecursion)
    return self.uglySide.call(
        'ritual_ZN12QSSGRenderer8endFrameER15QSSGRenderLayerb',
        self._addressOf(layer), allowRecursion,
    )

  @overload(QSSGLayerRenderData)
  def beginSubLayerRender(self, inLayer: QSSGLayerRenderData) -> None:
    """
    Calls Qt's 'void QSSGRenderer::beginSubLayerRender(QSSGLayerRenderData
    &inLayer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderer.html#beginSubLayerRender

    Parameters
    ----------

    inLayer : QSSGLayerRenderData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRenderer::beginSubLayerRender(QSSGLayerRenderData &inLayer)
    self.uglySide.call(
        'ritual_ZN12QSSGRenderer19beginSubLayerRenderER19QSSGLayerRenderDat'
        'a',
        self._addressOf(inLayer),
    )

  @overload(QSSGLayerRenderData)
  def endSubLayerRender(self, inLayer: QSSGLayerRenderData) -> None:
    """
    Calls Qt's 'void QSSGRenderer::endSubLayerRender(QSSGLayerRenderData
    &inLayer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderer.html#endSubLayerRender

    Parameters
    ----------

    inLayer : QSSGLayerRenderData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRenderer::endSubLayerRender(QSSGLayerRenderData &inLayer)
    self.uglySide.call(
        'ritual_ZN12QSSGRenderer17endSubLayerRenderER19QSSGLayerRenderData',
        self._addressOf(inLayer),
    )

  @overload(QSSGRenderItem2D)
  def releaseItem2DData(self, item2D: QSSGRenderItem2D) -> None:
    """
    Calls Qt's 'void QSSGRenderer::releaseItem2DData(const QSSGRenderItem2D
    &item2D)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderer.html#releaseItem2DData

    Parameters
    ----------

    item2D : QSSGRenderItem2D
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRenderer::releaseItem2DData(const QSSGRenderItem2D &item2D)
    self.uglySide.call(
        'ritual_ZN12QSSGRenderer17releaseItem2DDataERK16QSSGRenderItem2D',
        self._addressOf(item2D),
    )

  @overload(QList[QSSGRenderGraphObject])
  def cleanupResources(
      self,
      resources: QList[QSSGRenderGraphObject],
  ) -> QList[QSSGRenderGraphObject]:
    """
    Calls Qt's 'void
    QSSGRenderer::cleanupResources(QList<QSSGRenderGraphObject *>
    &resources)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderer.html#cleanupResources

    Parameters
    ----------

    resources : QList[QSSGRenderGraphObject]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    QList[QSSGRenderGraphObject]
      What Qt left in 'resources', in that order.
    """
    #  void QSSGRenderer::cleanupResources(QList<QSSGRenderGraphObject *>
    #      &resources)
    self.uglySide.call(
        'ritual_ZN12QSSGRenderer16cleanupResourcesER5QListIP21QSSGRenderGra'
        'phObjectE',
        self._valueOf(resources),
    )
    return resources

  @overload(QSSGRenderLayer)
  def getOrCreateLayerRenderData(
      self,
      layer: QSSGRenderLayer,
  ) -> Optional[QSSGLayerRenderData]:
    """
    Calls Qt's 'QSSGLayerRenderData
    *QSSGRenderer::getOrCreateLayerRenderData(QSSGRenderLayer &layer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderer.html#getOrCreateLayerRenderData

    Parameters
    ----------

    layer : QSSGRenderLayer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QSSGLayerRenderData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGLayerRenderData
    #      *QSSGRenderer::getOrCreateLayerRenderData(QSSGRenderLayer &layer)
    address = self.uglySide.call(
        'ritual_ZN12QSSGRenderer26getOrCreateLayerRenderDataER15QSSGRenderL'
        'ayer',
        self._addressOf(layer),
    )
    from . import QSSGLayerRenderData
    return QSSGLayerRenderData._cuteAt(address)

  @overload(QSSGLayerRenderData)
  def beginLayerRender(self, inLayer: QSSGLayerRenderData) -> None:
    """
    Calls Qt's 'void QSSGRenderer::beginLayerRender(QSSGLayerRenderData
    &inLayer)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderer.html#beginLayerRender

    Parameters
    ----------

    inLayer : QSSGLayerRenderData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRenderer::beginLayerRender(QSSGLayerRenderData &inLayer)
    self.uglySide.call(
        'ritual_ZN12QSSGRenderer16beginLayerRenderER19QSSGLayerRenderData',
        self._addressOf(inLayer),
    )

  def endLayerRender(self) -> None:
    """
    Calls Qt's 'void QSSGRenderer::endLayerRender()'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderer.html#endLayerRender
    """
    #  void QSSGRenderer::endLayerRender()
    self.uglySide.call('ritual_ZN12QSSGRenderer14endLayerRenderEv')

  @overload(QSSGRenderGraphObject)
  @overload(NoneType)
  def addMaterialDirtyClear(
      self,
      material: Optional[QSSGRenderGraphObject],
  ) -> None:
    """
    Calls Qt's 'void
    QSSGRenderer::addMaterialDirtyClear(QSSGRenderGraphObject *material)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderer.html#addMaterialDirtyClear

    Parameters
    ----------

    material : Optional[QSSGRenderGraphObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRenderer::addMaterialDirtyClear(QSSGRenderGraphObject
    #      *material)
    self.uglySide.call(
        'ritual_ZN12QSSGRenderer21addMaterialDirtyClearEP21QSSGRenderGraphO'
        'bject',
        self._addressOf(material),
    )

  @overload(QSSGRenderLayer)
  @overload(NoneType)
  def cleanupUnreferencedBuffers(
      self,
      inLayer: Optional[QSSGRenderLayer],
  ) -> None:
    """
    Calls Qt's 'void QSSGRenderer::cleanupUnreferencedBuffers(QSSGRenderLayer
    *inLayer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderer.html#cleanupUnreferencedBuffers

    Parameters
    ----------

    inLayer : Optional[QSSGRenderLayer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRenderer::cleanupUnreferencedBuffers(QSSGRenderLayer
    #      *inLayer)
    self.uglySide.call(
        'ritual_ZN12QSSGRenderer26cleanupUnreferencedBuffersEP15QSSGRenderL'
        'ayer',
        self._addressOf(inLayer),
    )

  @overload(QSSGRenderLayer)
  @overload(NoneType)
  def resetResourceCounters(
      self,
      inLayer: Optional[QSSGRenderLayer],
  ) -> None:
    """
    Calls Qt's 'void QSSGRenderer::resetResourceCounters(QSSGRenderLayer
    *inLayer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderer.html#resetResourceCounters

    Parameters
    ----------

    inLayer : Optional[QSSGRenderLayer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRenderer::resetResourceCounters(QSSGRenderLayer *inLayer)
    self.uglySide.call(
        'ritual_ZN12QSSGRenderer21resetResourceCountersEP15QSSGRenderLayer',
        self._addressOf(inLayer),
    )

  def releaseCachedResources(self) -> None:
    """
    Calls Qt's 'void QSSGRenderer::releaseCachedResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderer.html#releaseCachedResources
    """
    #  void QSSGRenderer::releaseCachedResources()
    self.uglySide.call('ritual_ZN12QSSGRenderer22releaseCachedResourcesEv')

  @overload(QSSGRenderItem2DData)
  def registerItem2DData(self, data: QSSGRenderItem2DData) -> None:
    """
    Calls Qt's 'void QSSGRenderer::registerItem2DData(QSSGRenderItem2DData
    &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderer.html#registerItem2DData

    Parameters
    ----------

    data : QSSGRenderItem2DData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRenderer::registerItem2DData(QSSGRenderItem2DData &data)
    self.uglySide.call(
        'ritual_ZN12QSSGRenderer18registerItem2DDataER20QSSGRenderItem2DDat'
        'a',
        self._addressOf(data),
    )

  @overload(QSSGRenderItem2DData)
  def unregisterItem2DData(self, data: QSSGRenderItem2DData) -> None:
    """
    Calls Qt's 'void QSSGRenderer::unregisterItem2DData(QSSGRenderItem2DData
    &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderer.html#unregisterItem2DData

    Parameters
    ----------

    data : QSSGRenderItem2DData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRenderer::unregisterItem2DData(QSSGRenderItem2DData &data)
    self.uglySide.call(
        'ritual_ZN12QSSGRenderer20unregisterItem2DDataER20QSSGRenderItem2DD'
        'ata',
        self._addressOf(data),
    )
