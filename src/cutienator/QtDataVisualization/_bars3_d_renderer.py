"""
Bars3DRenderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/bars3drenderer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Bars3DRenderer to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import Abstract3DController, Abstract3DRenderer, Bars3DController
from . import QAbstract3DAxis, QAbstract3DGraph, QAbstract3DSeries

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QPoint, QSizeF
  from ..QtGui import QMatrix4x4, QVector3D, QVector4D
  from . import BarRenderItem, BarSeriesRenderCache, Q3DCamera, Q3DScene
  from . import QBar3DSeries, QBarDataItem, SeriesRenderCache
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  BarRenderItem = WAIT['BarRenderItem']
  BarSeriesRenderCache = WAIT['BarSeriesRenderCache']
  Q3DCamera = WAIT['Q3DCamera']
  Q3DScene = WAIT['QtDataVisualization:Q3DScene']
  QBar3DSeries = WAIT['QtDataVisualization:QBar3DSeries']
  QBarDataItem = WAIT['QtDataVisualization:QBarDataItem']
  QMatrix4x4 = WAIT['QMatrix4x4']
  QPoint = WAIT['QPoint']
  QSizeF = WAIT['QSizeF']
  QVector3D = WAIT['QVector3D']
  QVector4D = WAIT['QVector4D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Bars3DRenderer(Abstract3DRenderer):
  """
  The cute side of Qt's Bars3DRenderer: a plain Python object standing in
  front of one C++ Bars3DRenderer.

  It is built on the cute 'Abstract3DRenderer', as Qt's Bars3DRenderer is
  built on Qt's Abstract3DRenderer, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Bars3DRenderer that has a ritual and that Python can
  call so far, 50 names in all: 'metaObject', 'tr', 'updateData',
  'updateSeries', 'createNewCache', 'updateRows', 'updateItems',
  'updateScene', 'render', 'convertPositionToTranslation',
  'updateAspectRatio', 'updateFloorLevel', 'updateMargin', 'contextCleanup',
  'initializeOpenGL', 'fixCameraTarget', 'getVisibleItemBounds',
  'updateMultiSeriesScaling', 'updateBarSpecs', 'updateBarSeriesMargin',
  'updateSlicingActive', 'updateSelectedBar', 'clickedPosition',
  'resetClickedStatus', 'updateAxisRange', 'updateAxisReversed',
  'initShaders', 'initGradientShaders', 'updateShadowQuality',
  'updateTextures', 'fixMeshFileName', 'drawSlicedScene', 'drawScene',
  'drawLabels', 'drawBars', 'drawBackground', 'drawGridLines',
  'loadBackgroundMesh', 'initSelectionShader', 'initBackgroundShaders',
  'initSelectionBuffer', 'initDepthShader', 'updateDepthBuffer',
  'calculateSceneScalingFactors', 'calculateHeightAdjustment',
  'calculateSeriesStartPosition', 'isSelected',
  'selectionColorToArrayPosition', 'selectionColorToSeries',
  'updateRenderItem'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  Bars3DRenderer that Python can read are attributes, 50 in all:
  'm_cachedBarThickness', 'm_cachedBarSpacing', 'm_cachedIsSlicingActivated',
  'm_cachedRowCount', 'm_cachedColumnCount', 'm_cachedBarSeriesMargin',
  'm_selectedBar', 'm_sliceCache', 'm_sliceTitleItem', 'm_updateLabels',
  'm_barShader', 'm_barGradientShader', 'm_depthShader', 'm_selectionShader',
  'm_backgroundShader', 'm_bgrTexture', 'm_selectionTexture',
  'm_depthFrameBuffer', 'm_selectionFrameBuffer', 'm_selectionDepthBuffer',
  'm_shadowQualityToShader', 'm_shadowQualityMultiplier',
  'm_heightNormalizer', 'm_gradientFraction', 'm_backgroundAdjustment',
  'm_rowWidth', 'm_columnDepth', 'm_maxDimension', 'm_scaleX', 'm_scaleZ',
  'm_scaleFactor', 'm_maxSceneSize', 'm_visualSelectedBarPos',
  'm_selectedBarPos', 'm_selectedSeriesCache', 'm_dummyBarRenderItem',
  'm_noZeroInRange', 'm_seriesScaleX', 'm_seriesScaleZ', 'm_seriesStep',
  'm_seriesStart', 'm_clickedPosition', 'm_keepSeriesUniform',
  'm_haveUniformColorSeries', 'm_haveGradientSeries', 'm_zeroPosition',
  'm_xScaleFactor', 'm_zScaleFactor', 'm_floorLevel', 'm_actualFloorLevel';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Bars3DRenderer::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int Bars3DRenderer::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'Bars3DRenderer::~Bars3DRenderer()': the destructor: Python never
    removes a C++ Bars3DRenderer.
  - Qt's 'void Bars3DRenderer::updateRenderRow(const QBarDataRow *dataRow,
    BarRenderItemRow &renderRow)': names a list of 'BarRenderItem', whose
    class has no rituals of that list, so its cute class makes no kind of
    list of it.

  What has no ritual
  ------------------

  5 of the 59 functions Qt declares: 2 not a gap; 2 forbidden; 1 leans on
  'Abstract3DRenderer.

  What to expect
  --------------

  - The C++ Bars3DRenderer is created at the first use, not by
    'Bars3DRenderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Bars3DRenderer.
  - Qt tells when it has removed the C++ Bars3DRenderer. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's Bars3DRenderer that has no cute function yet,
    '__init__', 'updateRenderRow', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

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
    Calls Qt's 'QString Bars3DRenderer::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/bars3drenderer.html#tr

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
    #  QString Bars3DRenderer::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN14Bars3DRenderer2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Bars3DRenderer'

  #  A C++ Bars3DRenderer Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Bars3DRenderer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Bars3DRenderer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_cachedBarThickness = Field()
  m_cachedBarSpacing = Field()
  m_cachedIsSlicingActivated = Field()
  m_cachedRowCount = Field()
  m_cachedColumnCount = Field()
  m_cachedBarSeriesMargin = Field()
  m_selectedBar = Field()
  m_sliceCache = Field()
  m_sliceTitleItem = Field()
  m_updateLabels = Field()
  m_barShader = Field()
  m_barGradientShader = Field()
  m_depthShader = Field()
  m_selectionShader = Field()
  m_backgroundShader = Field()
  m_bgrTexture = Field()
  m_selectionTexture = Field()
  m_depthFrameBuffer = Field()
  m_selectionFrameBuffer = Field()
  m_selectionDepthBuffer = Field()
  m_shadowQualityToShader = Field()
  m_shadowQualityMultiplier = Field()
  m_heightNormalizer = Field()
  m_gradientFraction = Field()
  m_backgroundAdjustment = Field()
  m_rowWidth = Field()
  m_columnDepth = Field()
  m_maxDimension = Field()
  m_scaleX = Field()
  m_scaleZ = Field()
  m_scaleFactor = Field()
  m_maxSceneSize = Field()
  m_visualSelectedBarPos = Field()
  m_selectedBarPos = Field()
  m_selectedSeriesCache = Field()
  m_dummyBarRenderItem = Field()
  m_noZeroInRange = Field()
  m_seriesScaleX = Field()
  m_seriesScaleZ = Field()
  m_seriesStep = Field()
  m_seriesStart = Field()
  m_clickedPosition = Field()
  m_keepSeriesUniform = Field()
  m_haveUniformColorSeries = Field()
  m_haveGradientSeries = Field()
  m_zeroPosition = Field()
  m_xScaleFactor = Field()
  m_zScaleFactor = Field()
  m_floorLevel = Field()
  m_actualFloorLevel = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_cachedBarThickness.GET
  def _getM_cachedBarThickness(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF Bars3DRenderer::m_cachedBarThickness' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Bars3DRenderer. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSizeF Bars3DRenderer::m_cachedBarThickness
    address = self.uglySide.call(
        'ritual_get_14Bars3DRenderer20m_cachedBarThickness',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @m_cachedBarSpacing.GET
  def _getM_cachedBarSpacing(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF Bars3DRenderer::m_cachedBarSpacing' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Bars3DRenderer. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSizeF Bars3DRenderer::m_cachedBarSpacing
    address = self.uglySide.call(
        'ritual_get_14Bars3DRenderer18m_cachedBarSpacing',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @m_cachedIsSlicingActivated.GET
  def _getM_cachedIsSlicingActivated(self) -> bool:
    """
    Reads Qt's data member 'bool Bars3DRenderer::m_cachedIsSlicingActivated'.
    """
    #  reads the data member bool Bars3DRenderer::m_cachedIsSlicingActivated
    return self.uglySide.call(
        'ritual_get_14Bars3DRenderer26m_cachedIsSlicingActivated',
    )

  @m_cachedRowCount.GET
  def _getM_cachedRowCount(self) -> int:
    """
    Reads Qt's data member 'int Bars3DRenderer::m_cachedRowCount'.
    """
    #  reads the data member int Bars3DRenderer::m_cachedRowCount
    return self.uglySide.call(
        'ritual_get_14Bars3DRenderer16m_cachedRowCount',
    )

  @m_cachedColumnCount.GET
  def _getM_cachedColumnCount(self) -> int:
    """
    Reads Qt's data member 'int Bars3DRenderer::m_cachedColumnCount'.
    """
    #  reads the data member int Bars3DRenderer::m_cachedColumnCount
    return self.uglySide.call(
        'ritual_get_14Bars3DRenderer19m_cachedColumnCount',
    )

  @m_cachedBarSeriesMargin.GET
  def _getM_cachedBarSeriesMargin(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF Bars3DRenderer::m_cachedBarSeriesMargin'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Bars3DRenderer. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSizeF Bars3DRenderer::m_cachedBarSeriesMargin
    address = self.uglySide.call(
        'ritual_get_14Bars3DRenderer23m_cachedBarSeriesMargin',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @m_selectedBar.GET
  def _getM_selectedBar(self) -> Optional[BarRenderItem]:
    """
    Reads Qt's data member 'BarRenderItem * Bars3DRenderer::m_selectedBar'.
    """
    #  reads the data member BarRenderItem * Bars3DRenderer::m_selectedBar
    address = self.uglySide.call(
        'ritual_get_14Bars3DRenderer13m_selectedBar',
    )
    from . import BarRenderItem
    return BarRenderItem._cuteAt(address)

  @m_sliceCache.GET
  def _getM_sliceCache(self) -> Optional[AxisRenderCache]:
    """
    Reads Qt's data member 'AxisRenderCache * Bars3DRenderer::m_sliceCache'.
    """
    #  reads the data member AxisRenderCache * Bars3DRenderer::m_sliceCache
    address = self.uglySide.call('ritual_get_14Bars3DRenderer12m_sliceCache')
    from . import AxisRenderCache
    return AxisRenderCache._cuteAt(address)

  @m_sliceTitleItem.GET
  def _getM_sliceTitleItem(self) -> Optional[LabelItem]:
    """
    Reads Qt's data member 'const LabelItem *
    Bars3DRenderer::m_sliceTitleItem'.
    """
    #  reads the data member const LabelItem *
    #      Bars3DRenderer::m_sliceTitleItem
    address = self.uglySide.call(
        'ritual_get_14Bars3DRenderer16m_sliceTitleItem',
    )
    from . import LabelItem
    return LabelItem._cuteAt(address)

  @m_updateLabels.GET
  def _getM_updateLabels(self) -> bool:
    """
    Reads Qt's data member 'bool Bars3DRenderer::m_updateLabels'.
    """
    #  reads the data member bool Bars3DRenderer::m_updateLabels
    return self.uglySide.call('ritual_get_14Bars3DRenderer14m_updateLabels')

  @m_barShader.GET
  def _getM_barShader(self) -> Optional[ShaderHelper]:
    """
    Reads Qt's data member 'ShaderHelper * Bars3DRenderer::m_barShader'.
    """
    #  reads the data member ShaderHelper * Bars3DRenderer::m_barShader
    address = self.uglySide.call('ritual_get_14Bars3DRenderer11m_barShader')
    from . import ShaderHelper
    return ShaderHelper._cuteAt(address)

  @m_barGradientShader.GET
  def _getM_barGradientShader(self) -> Optional[ShaderHelper]:
    """
    Reads Qt's data member 'ShaderHelper *
    Bars3DRenderer::m_barGradientShader'.
    """
    #  reads the data member ShaderHelper *
    #      Bars3DRenderer::m_barGradientShader
    address = self.uglySide.call(
        'ritual_get_14Bars3DRenderer19m_barGradientShader',
    )
    from . import ShaderHelper
    return ShaderHelper._cuteAt(address)

  @m_depthShader.GET
  def _getM_depthShader(self) -> Optional[ShaderHelper]:
    """
    Reads Qt's data member 'ShaderHelper * Bars3DRenderer::m_depthShader'.
    """
    #  reads the data member ShaderHelper * Bars3DRenderer::m_depthShader
    address = self.uglySide.call(
        'ritual_get_14Bars3DRenderer13m_depthShader',
    )
    from . import ShaderHelper
    return ShaderHelper._cuteAt(address)

  @m_selectionShader.GET
  def _getM_selectionShader(self) -> Optional[ShaderHelper]:
    """
    Reads Qt's data member 'ShaderHelper *
    Bars3DRenderer::m_selectionShader'.
    """
    #  reads the data member ShaderHelper * Bars3DRenderer::m_selectionShader
    address = self.uglySide.call(
        'ritual_get_14Bars3DRenderer17m_selectionShader',
    )
    from . import ShaderHelper
    return ShaderHelper._cuteAt(address)

  @m_backgroundShader.GET
  def _getM_backgroundShader(self) -> Optional[ShaderHelper]:
    """
    Reads Qt's data member 'ShaderHelper *
    Bars3DRenderer::m_backgroundShader'.
    """
    #  reads the data member ShaderHelper *
    #      Bars3DRenderer::m_backgroundShader
    address = self.uglySide.call(
        'ritual_get_14Bars3DRenderer18m_backgroundShader',
    )
    from . import ShaderHelper
    return ShaderHelper._cuteAt(address)

  @m_bgrTexture.GET
  def _getM_bgrTexture(self) -> int:
    """
    Reads Qt's data member 'GLuint Bars3DRenderer::m_bgrTexture'.
    """
    #  reads the data member GLuint Bars3DRenderer::m_bgrTexture
    return self.uglySide.call('ritual_get_14Bars3DRenderer12m_bgrTexture')

  @m_selectionTexture.GET
  def _getM_selectionTexture(self) -> int:
    """
    Reads Qt's data member 'GLuint Bars3DRenderer::m_selectionTexture'.
    """
    #  reads the data member GLuint Bars3DRenderer::m_selectionTexture
    return self.uglySide.call(
        'ritual_get_14Bars3DRenderer18m_selectionTexture',
    )

  @m_depthFrameBuffer.GET
  def _getM_depthFrameBuffer(self) -> int:
    """
    Reads Qt's data member 'GLuint Bars3DRenderer::m_depthFrameBuffer'.
    """
    #  reads the data member GLuint Bars3DRenderer::m_depthFrameBuffer
    return self.uglySide.call(
        'ritual_get_14Bars3DRenderer18m_depthFrameBuffer',
    )

  @m_selectionFrameBuffer.GET
  def _getM_selectionFrameBuffer(self) -> int:
    """
    Reads Qt's data member 'GLuint Bars3DRenderer::m_selectionFrameBuffer'.
    """
    #  reads the data member GLuint Bars3DRenderer::m_selectionFrameBuffer
    return self.uglySide.call(
        'ritual_get_14Bars3DRenderer22m_selectionFrameBuffer',
    )

  @m_selectionDepthBuffer.GET
  def _getM_selectionDepthBuffer(self) -> int:
    """
    Reads Qt's data member 'GLuint Bars3DRenderer::m_selectionDepthBuffer'.
    """
    #  reads the data member GLuint Bars3DRenderer::m_selectionDepthBuffer
    return self.uglySide.call(
        'ritual_get_14Bars3DRenderer22m_selectionDepthBuffer',
    )

  @m_shadowQualityToShader.GET
  def _getM_shadowQualityToShader(self) -> float:
    """
    Reads Qt's data member 'GLfloat Bars3DRenderer::m_shadowQualityToShader'.
    """
    #  reads the data member GLfloat Bars3DRenderer::m_shadowQualityToShader
    return self.uglySide.call(
        'ritual_get_14Bars3DRenderer23m_shadowQualityToShader',
    )

  @m_shadowQualityMultiplier.GET
  def _getM_shadowQualityMultiplier(self) -> int:
    """
    Reads Qt's data member 'GLint Bars3DRenderer::m_shadowQualityMultiplier'.
    """
    #  reads the data member GLint Bars3DRenderer::m_shadowQualityMultiplier
    return self.uglySide.call(
        'ritual_get_14Bars3DRenderer25m_shadowQualityMultiplier',
    )

  @m_heightNormalizer.GET
  def _getM_heightNormalizer(self) -> float:
    """
    Reads Qt's data member 'GLfloat Bars3DRenderer::m_heightNormalizer'.
    """
    #  reads the data member GLfloat Bars3DRenderer::m_heightNormalizer
    return self.uglySide.call(
        'ritual_get_14Bars3DRenderer18m_heightNormalizer',
    )

  @m_gradientFraction.GET
  def _getM_gradientFraction(self) -> float:
    """
    Reads Qt's data member 'GLfloat Bars3DRenderer::m_gradientFraction'.
    """
    #  reads the data member GLfloat Bars3DRenderer::m_gradientFraction
    return self.uglySide.call(
        'ritual_get_14Bars3DRenderer18m_gradientFraction',
    )

  @m_backgroundAdjustment.GET
  def _getM_backgroundAdjustment(self) -> float:
    """
    Reads Qt's data member 'GLfloat Bars3DRenderer::m_backgroundAdjustment'.
    """
    #  reads the data member GLfloat Bars3DRenderer::m_backgroundAdjustment
    return self.uglySide.call(
        'ritual_get_14Bars3DRenderer22m_backgroundAdjustment',
    )

  @m_rowWidth.GET
  def _getM_rowWidth(self) -> float:
    """
    Reads Qt's data member 'GLfloat Bars3DRenderer::m_rowWidth'.
    """
    #  reads the data member GLfloat Bars3DRenderer::m_rowWidth
    return self.uglySide.call('ritual_get_14Bars3DRenderer10m_rowWidth')

  @m_columnDepth.GET
  def _getM_columnDepth(self) -> float:
    """
    Reads Qt's data member 'GLfloat Bars3DRenderer::m_columnDepth'.
    """
    #  reads the data member GLfloat Bars3DRenderer::m_columnDepth
    return self.uglySide.call('ritual_get_14Bars3DRenderer13m_columnDepth')

  @m_maxDimension.GET
  def _getM_maxDimension(self) -> float:
    """
    Reads Qt's data member 'GLfloat Bars3DRenderer::m_maxDimension'.
    """
    #  reads the data member GLfloat Bars3DRenderer::m_maxDimension
    return self.uglySide.call('ritual_get_14Bars3DRenderer14m_maxDimension')

  @m_scaleX.GET
  def _getM_scaleX(self) -> float:
    """
    Reads Qt's data member 'GLfloat Bars3DRenderer::m_scaleX'.
    """
    #  reads the data member GLfloat Bars3DRenderer::m_scaleX
    return self.uglySide.call('ritual_get_14Bars3DRenderer8m_scaleX')

  @m_scaleZ.GET
  def _getM_scaleZ(self) -> float:
    """
    Reads Qt's data member 'GLfloat Bars3DRenderer::m_scaleZ'.
    """
    #  reads the data member GLfloat Bars3DRenderer::m_scaleZ
    return self.uglySide.call('ritual_get_14Bars3DRenderer8m_scaleZ')

  @m_scaleFactor.GET
  def _getM_scaleFactor(self) -> float:
    """
    Reads Qt's data member 'GLfloat Bars3DRenderer::m_scaleFactor'.
    """
    #  reads the data member GLfloat Bars3DRenderer::m_scaleFactor
    return self.uglySide.call('ritual_get_14Bars3DRenderer13m_scaleFactor')

  @m_maxSceneSize.GET
  def _getM_maxSceneSize(self) -> float:
    """
    Reads Qt's data member 'GLfloat Bars3DRenderer::m_maxSceneSize'.
    """
    #  reads the data member GLfloat Bars3DRenderer::m_maxSceneSize
    return self.uglySide.call('ritual_get_14Bars3DRenderer14m_maxSceneSize')

  @m_visualSelectedBarPos.GET
  def _getM_visualSelectedBarPos(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint Bars3DRenderer::m_visualSelectedBarPos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Bars3DRenderer. It keeps this object alive while
    it is held.
    """
    #  reads the data member QPoint Bars3DRenderer::m_visualSelectedBarPos
    address = self.uglySide.call(
        'ritual_get_14Bars3DRenderer22m_visualSelectedBarPos',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_selectedBarPos.GET
  def _getM_selectedBarPos(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint Bars3DRenderer::m_selectedBarPos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Bars3DRenderer. It keeps this object alive while
    it is held.
    """
    #  reads the data member QPoint Bars3DRenderer::m_selectedBarPos
    address = self.uglySide.call(
        'ritual_get_14Bars3DRenderer16m_selectedBarPos',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_selectedSeriesCache.GET
  def _getM_selectedSeriesCache(self) -> Optional[BarSeriesRenderCache]:
    """
    Reads Qt's data member 'BarSeriesRenderCache *
    Bars3DRenderer::m_selectedSeriesCache'.
    """
    #  reads the data member BarSeriesRenderCache *
    #      Bars3DRenderer::m_selectedSeriesCache
    address = self.uglySide.call(
        'ritual_get_14Bars3DRenderer21m_selectedSeriesCache',
    )
    from . import BarSeriesRenderCache
    return BarSeriesRenderCache._cuteAt(address)

  @m_dummyBarRenderItem.GET
  def _getM_dummyBarRenderItem(self) -> BarRenderItem:
    """
    Reads Qt's data member 'BarRenderItem
    Bars3DRenderer::m_dummyBarRenderItem' in place: what it gives stands for
    the member itself, and a change made through it changes this
    Bars3DRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member BarRenderItem
    #      Bars3DRenderer::m_dummyBarRenderItem
    address = self.uglySide.call(
        'ritual_get_14Bars3DRenderer20m_dummyBarRenderItem',
    )
    from . import BarRenderItem
    return BarRenderItem._cuteInside(address, self)

  @m_noZeroInRange.GET
  def _getM_noZeroInRange(self) -> bool:
    """
    Reads Qt's data member 'bool Bars3DRenderer::m_noZeroInRange'.
    """
    #  reads the data member bool Bars3DRenderer::m_noZeroInRange
    return self.uglySide.call('ritual_get_14Bars3DRenderer15m_noZeroInRange')

  @m_seriesScaleX.GET
  def _getM_seriesScaleX(self) -> float:
    """
    Reads Qt's data member 'float Bars3DRenderer::m_seriesScaleX'.
    """
    #  reads the data member float Bars3DRenderer::m_seriesScaleX
    return self.uglySide.call('ritual_get_14Bars3DRenderer14m_seriesScaleX')

  @m_seriesScaleZ.GET
  def _getM_seriesScaleZ(self) -> float:
    """
    Reads Qt's data member 'float Bars3DRenderer::m_seriesScaleZ'.
    """
    #  reads the data member float Bars3DRenderer::m_seriesScaleZ
    return self.uglySide.call('ritual_get_14Bars3DRenderer14m_seriesScaleZ')

  @m_seriesStep.GET
  def _getM_seriesStep(self) -> float:
    """
    Reads Qt's data member 'float Bars3DRenderer::m_seriesStep'.
    """
    #  reads the data member float Bars3DRenderer::m_seriesStep
    return self.uglySide.call('ritual_get_14Bars3DRenderer12m_seriesStep')

  @m_seriesStart.GET
  def _getM_seriesStart(self) -> float:
    """
    Reads Qt's data member 'float Bars3DRenderer::m_seriesStart'.
    """
    #  reads the data member float Bars3DRenderer::m_seriesStart
    return self.uglySide.call('ritual_get_14Bars3DRenderer13m_seriesStart')

  @m_clickedPosition.GET
  def _getM_clickedPosition(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint Bars3DRenderer::m_clickedPosition' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Bars3DRenderer. It keeps this object alive while
    it is held.
    """
    #  reads the data member QPoint Bars3DRenderer::m_clickedPosition
    address = self.uglySide.call(
        'ritual_get_14Bars3DRenderer17m_clickedPosition',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_keepSeriesUniform.GET
  def _getM_keepSeriesUniform(self) -> bool:
    """
    Reads Qt's data member 'bool Bars3DRenderer::m_keepSeriesUniform'.
    """
    #  reads the data member bool Bars3DRenderer::m_keepSeriesUniform
    return self.uglySide.call(
        'ritual_get_14Bars3DRenderer19m_keepSeriesUniform',
    )

  @m_haveUniformColorSeries.GET
  def _getM_haveUniformColorSeries(self) -> bool:
    """
    Reads Qt's data member 'bool Bars3DRenderer::m_haveUniformColorSeries'.
    """
    #  reads the data member bool Bars3DRenderer::m_haveUniformColorSeries
    return self.uglySide.call(
        'ritual_get_14Bars3DRenderer24m_haveUniformColorSeries',
    )

  @m_haveGradientSeries.GET
  def _getM_haveGradientSeries(self) -> bool:
    """
    Reads Qt's data member 'bool Bars3DRenderer::m_haveGradientSeries'.
    """
    #  reads the data member bool Bars3DRenderer::m_haveGradientSeries
    return self.uglySide.call(
        'ritual_get_14Bars3DRenderer20m_haveGradientSeries',
    )

  @m_zeroPosition.GET
  def _getM_zeroPosition(self) -> float:
    """
    Reads Qt's data member 'float Bars3DRenderer::m_zeroPosition'.
    """
    #  reads the data member float Bars3DRenderer::m_zeroPosition
    return self.uglySide.call('ritual_get_14Bars3DRenderer14m_zeroPosition')

  @m_xScaleFactor.GET
  def _getM_xScaleFactor(self) -> float:
    """
    Reads Qt's data member 'float Bars3DRenderer::m_xScaleFactor'.
    """
    #  reads the data member float Bars3DRenderer::m_xScaleFactor
    return self.uglySide.call('ritual_get_14Bars3DRenderer14m_xScaleFactor')

  @m_zScaleFactor.GET
  def _getM_zScaleFactor(self) -> float:
    """
    Reads Qt's data member 'float Bars3DRenderer::m_zScaleFactor'.
    """
    #  reads the data member float Bars3DRenderer::m_zScaleFactor
    return self.uglySide.call('ritual_get_14Bars3DRenderer14m_zScaleFactor')

  @m_floorLevel.GET
  def _getM_floorLevel(self) -> float:
    """
    Reads Qt's data member 'float Bars3DRenderer::m_floorLevel'.
    """
    #  reads the data member float Bars3DRenderer::m_floorLevel
    return self.uglySide.call('ritual_get_14Bars3DRenderer12m_floorLevel')

  @m_actualFloorLevel.GET
  def _getM_actualFloorLevel(self) -> float:
    """
    Reads Qt's data member 'float Bars3DRenderer::m_actualFloorLevel'.
    """
    #  reads the data member float Bars3DRenderer::m_actualFloorLevel
    return self.uglySide.call(
        'ritual_get_14Bars3DRenderer18m_actualFloorLevel',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Bars3DRenderer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/bars3drenderer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Bars3DRenderer::metaObject() const
    address = self.uglySide.call('ritual_ZNK14Bars3DRenderer10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def clickedPosition(self) -> QPoint:
    """
    Calls Qt's 'QPoint Bars3DRenderer::clickedPosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#clickedPosition

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint Bars3DRenderer::clickedPosition() const
    address = self.uglySide.call(
        'ritual_ZNK14Bars3DRenderer15clickedPositionEv',
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_cachedBarThickness.SET
  def _setM_cachedBarThickness(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF Bars3DRenderer::m_cachedBarThickness'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('m_cachedBarThickness', value, QSizeF)
    #  writes the data member QSizeF Bars3DRenderer::m_cachedBarThickness
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer20m_cachedBarThickness',
        self._valueOf(value),
    )

  @m_cachedBarSpacing.SET
  def _setM_cachedBarSpacing(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF Bars3DRenderer::m_cachedBarSpacing'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('m_cachedBarSpacing', value, QSizeF)
    #  writes the data member QSizeF Bars3DRenderer::m_cachedBarSpacing
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer18m_cachedBarSpacing',
        self._valueOf(value),
    )

  @m_cachedIsSlicingActivated.SET
  def _setM_cachedIsSlicingActivated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Bars3DRenderer::m_cachedIsSlicingActivated'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_cachedIsSlicingActivated', value, bool)
    #  writes the data member bool Bars3DRenderer::m_cachedIsSlicingActivated
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer26m_cachedIsSlicingActivated', value,
    )

  @m_cachedRowCount.SET
  def _setM_cachedRowCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int Bars3DRenderer::m_cachedRowCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_cachedRowCount', value, int)
    #  writes the data member int Bars3DRenderer::m_cachedRowCount
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer16m_cachedRowCount', value,
    )

  @m_cachedColumnCount.SET
  def _setM_cachedColumnCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int Bars3DRenderer::m_cachedColumnCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_cachedColumnCount', value, int)
    #  writes the data member int Bars3DRenderer::m_cachedColumnCount
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer19m_cachedColumnCount', value,
    )

  @m_cachedBarSeriesMargin.SET
  def _setM_cachedBarSeriesMargin(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF Bars3DRenderer::m_cachedBarSeriesMargin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('m_cachedBarSeriesMargin', value, QSizeF)
    #  writes the data member QSizeF Bars3DRenderer::m_cachedBarSeriesMargin
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer23m_cachedBarSeriesMargin',
        self._valueOf(value),
    )

  @m_selectedBar.SET
  def _setM_selectedBar(self, value: BarRenderItem) -> None:
    """
    Writes Qt's data member 'BarRenderItem * Bars3DRenderer::m_selectedBar'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import BarRenderItem
    if not isinstance(value, (BarRenderItem, NoneType)):
      raise TypeException('m_selectedBar', value, BarRenderItem, NoneType)
    #  writes the data member BarRenderItem * Bars3DRenderer::m_selectedBar
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer13m_selectedBar', self._addressOf(value),
    )

  @m_sliceCache.SET
  def _setM_sliceCache(self, value: AxisRenderCache) -> None:
    """
    Writes Qt's data member 'AxisRenderCache * Bars3DRenderer::m_sliceCache'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import AxisRenderCache
    if not isinstance(value, (AxisRenderCache, NoneType)):
      raise TypeException('m_sliceCache', value, AxisRenderCache, NoneType)
    #  writes the data member AxisRenderCache * Bars3DRenderer::m_sliceCache
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer12m_sliceCache', self._addressOf(value),
    )

  @m_sliceTitleItem.SET
  def _setM_sliceTitleItem(self, value: LabelItem) -> None:
    """
    Writes Qt's data member 'const LabelItem *
    Bars3DRenderer::m_sliceTitleItem'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import LabelItem
    if not isinstance(value, (LabelItem, NoneType)):
      raise TypeException('m_sliceTitleItem', value, LabelItem, NoneType)
    #  writes the data member const LabelItem *
    #      Bars3DRenderer::m_sliceTitleItem
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer16m_sliceTitleItem',
        self._addressOf(value),
    )

  @m_updateLabels.SET
  def _setM_updateLabels(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Bars3DRenderer::m_updateLabels'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_updateLabels', value, bool)
    #  writes the data member bool Bars3DRenderer::m_updateLabels
    self.uglySide.call('ritual_set_14Bars3DRenderer14m_updateLabels', value)

  @m_barShader.SET
  def _setM_barShader(self, value: ShaderHelper) -> None:
    """
    Writes Qt's data member 'ShaderHelper * Bars3DRenderer::m_barShader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import ShaderHelper
    if not isinstance(value, (ShaderHelper, NoneType)):
      raise TypeException('m_barShader', value, ShaderHelper, NoneType)
    #  writes the data member ShaderHelper * Bars3DRenderer::m_barShader
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer11m_barShader', self._addressOf(value),
    )

  @m_barGradientShader.SET
  def _setM_barGradientShader(self, value: ShaderHelper) -> None:
    """
    Writes Qt's data member 'ShaderHelper *
    Bars3DRenderer::m_barGradientShader'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import ShaderHelper
    if not isinstance(value, (ShaderHelper, NoneType)):
      raise TypeException(
          'm_barGradientShader', value, ShaderHelper, NoneType)
    #  writes the data member ShaderHelper *
    #      Bars3DRenderer::m_barGradientShader
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer19m_barGradientShader',
        self._addressOf(value),
    )

  @m_depthShader.SET
  def _setM_depthShader(self, value: ShaderHelper) -> None:
    """
    Writes Qt's data member 'ShaderHelper * Bars3DRenderer::m_depthShader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import ShaderHelper
    if not isinstance(value, (ShaderHelper, NoneType)):
      raise TypeException('m_depthShader', value, ShaderHelper, NoneType)
    #  writes the data member ShaderHelper * Bars3DRenderer::m_depthShader
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer13m_depthShader', self._addressOf(value),
    )

  @m_selectionShader.SET
  def _setM_selectionShader(self, value: ShaderHelper) -> None:
    """
    Writes Qt's data member 'ShaderHelper *
    Bars3DRenderer::m_selectionShader'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import ShaderHelper
    if not isinstance(value, (ShaderHelper, NoneType)):
      raise TypeException('m_selectionShader', value, ShaderHelper, NoneType)
    #  writes the data member ShaderHelper *
    #      Bars3DRenderer::m_selectionShader
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer17m_selectionShader',
        self._addressOf(value),
    )

  @m_backgroundShader.SET
  def _setM_backgroundShader(self, value: ShaderHelper) -> None:
    """
    Writes Qt's data member 'ShaderHelper *
    Bars3DRenderer::m_backgroundShader'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import ShaderHelper
    if not isinstance(value, (ShaderHelper, NoneType)):
      raise TypeException(
          'm_backgroundShader', value, ShaderHelper, NoneType)
    #  writes the data member ShaderHelper *
    #      Bars3DRenderer::m_backgroundShader
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer18m_backgroundShader',
        self._addressOf(value),
    )

  @m_bgrTexture.SET
  def _setM_bgrTexture(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint Bars3DRenderer::m_bgrTexture'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_bgrTexture', value, int)
    #  writes the data member GLuint Bars3DRenderer::m_bgrTexture
    self.uglySide.call('ritual_set_14Bars3DRenderer12m_bgrTexture', value)

  @m_selectionTexture.SET
  def _setM_selectionTexture(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint Bars3DRenderer::m_selectionTexture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_selectionTexture', value, int)
    #  writes the data member GLuint Bars3DRenderer::m_selectionTexture
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer18m_selectionTexture', value,
    )

  @m_depthFrameBuffer.SET
  def _setM_depthFrameBuffer(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint Bars3DRenderer::m_depthFrameBuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_depthFrameBuffer', value, int)
    #  writes the data member GLuint Bars3DRenderer::m_depthFrameBuffer
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer18m_depthFrameBuffer', value,
    )

  @m_selectionFrameBuffer.SET
  def _setM_selectionFrameBuffer(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint Bars3DRenderer::m_selectionFrameBuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_selectionFrameBuffer', value, int)
    #  writes the data member GLuint Bars3DRenderer::m_selectionFrameBuffer
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer22m_selectionFrameBuffer', value,
    )

  @m_selectionDepthBuffer.SET
  def _setM_selectionDepthBuffer(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint Bars3DRenderer::m_selectionDepthBuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_selectionDepthBuffer', value, int)
    #  writes the data member GLuint Bars3DRenderer::m_selectionDepthBuffer
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer22m_selectionDepthBuffer', value,
    )

  @m_shadowQualityToShader.SET
  def _setM_shadowQualityToShader(self, value: float) -> None:
    """
    Writes Qt's data member 'GLfloat
    Bars3DRenderer::m_shadowQualityToShader'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_shadowQualityToShader', value, int, float)
    #  writes the data member GLfloat Bars3DRenderer::m_shadowQualityToShader
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer23m_shadowQualityToShader', value,
    )

  @m_shadowQualityMultiplier.SET
  def _setM_shadowQualityMultiplier(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint
    Bars3DRenderer::m_shadowQualityMultiplier'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_shadowQualityMultiplier', value, int)
    #  writes the data member GLint Bars3DRenderer::m_shadowQualityMultiplier
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer25m_shadowQualityMultiplier', value,
    )

  @m_heightNormalizer.SET
  def _setM_heightNormalizer(self, value: float) -> None:
    """
    Writes Qt's data member 'GLfloat Bars3DRenderer::m_heightNormalizer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_heightNormalizer', value, int, float)
    #  writes the data member GLfloat Bars3DRenderer::m_heightNormalizer
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer18m_heightNormalizer', value,
    )

  @m_gradientFraction.SET
  def _setM_gradientFraction(self, value: float) -> None:
    """
    Writes Qt's data member 'GLfloat Bars3DRenderer::m_gradientFraction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_gradientFraction', value, int, float)
    #  writes the data member GLfloat Bars3DRenderer::m_gradientFraction
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer18m_gradientFraction', value,
    )

  @m_backgroundAdjustment.SET
  def _setM_backgroundAdjustment(self, value: float) -> None:
    """
    Writes Qt's data member 'GLfloat Bars3DRenderer::m_backgroundAdjustment'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_backgroundAdjustment', value, int, float)
    #  writes the data member GLfloat Bars3DRenderer::m_backgroundAdjustment
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer22m_backgroundAdjustment', value,
    )

  @m_rowWidth.SET
  def _setM_rowWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'GLfloat Bars3DRenderer::m_rowWidth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_rowWidth', value, int, float)
    #  writes the data member GLfloat Bars3DRenderer::m_rowWidth
    self.uglySide.call('ritual_set_14Bars3DRenderer10m_rowWidth', value)

  @m_columnDepth.SET
  def _setM_columnDepth(self, value: float) -> None:
    """
    Writes Qt's data member 'GLfloat Bars3DRenderer::m_columnDepth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_columnDepth', value, int, float)
    #  writes the data member GLfloat Bars3DRenderer::m_columnDepth
    self.uglySide.call('ritual_set_14Bars3DRenderer13m_columnDepth', value)

  @m_maxDimension.SET
  def _setM_maxDimension(self, value: float) -> None:
    """
    Writes Qt's data member 'GLfloat Bars3DRenderer::m_maxDimension'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxDimension', value, int, float)
    #  writes the data member GLfloat Bars3DRenderer::m_maxDimension
    self.uglySide.call('ritual_set_14Bars3DRenderer14m_maxDimension', value)

  @m_scaleX.SET
  def _setM_scaleX(self, value: float) -> None:
    """
    Writes Qt's data member 'GLfloat Bars3DRenderer::m_scaleX'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_scaleX', value, int, float)
    #  writes the data member GLfloat Bars3DRenderer::m_scaleX
    self.uglySide.call('ritual_set_14Bars3DRenderer8m_scaleX', value)

  @m_scaleZ.SET
  def _setM_scaleZ(self, value: float) -> None:
    """
    Writes Qt's data member 'GLfloat Bars3DRenderer::m_scaleZ'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_scaleZ', value, int, float)
    #  writes the data member GLfloat Bars3DRenderer::m_scaleZ
    self.uglySide.call('ritual_set_14Bars3DRenderer8m_scaleZ', value)

  @m_scaleFactor.SET
  def _setM_scaleFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'GLfloat Bars3DRenderer::m_scaleFactor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_scaleFactor', value, int, float)
    #  writes the data member GLfloat Bars3DRenderer::m_scaleFactor
    self.uglySide.call('ritual_set_14Bars3DRenderer13m_scaleFactor', value)

  @m_maxSceneSize.SET
  def _setM_maxSceneSize(self, value: float) -> None:
    """
    Writes Qt's data member 'GLfloat Bars3DRenderer::m_maxSceneSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxSceneSize', value, int, float)
    #  writes the data member GLfloat Bars3DRenderer::m_maxSceneSize
    self.uglySide.call('ritual_set_14Bars3DRenderer14m_maxSceneSize', value)

  @m_visualSelectedBarPos.SET
  def _setM_visualSelectedBarPos(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint Bars3DRenderer::m_visualSelectedBarPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_visualSelectedBarPos', value, QPoint)
    #  writes the data member QPoint Bars3DRenderer::m_visualSelectedBarPos
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer22m_visualSelectedBarPos',
        self._valueOf(value),
    )

  @m_selectedBarPos.SET
  def _setM_selectedBarPos(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint Bars3DRenderer::m_selectedBarPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_selectedBarPos', value, QPoint)
    #  writes the data member QPoint Bars3DRenderer::m_selectedBarPos
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer16m_selectedBarPos',
        self._valueOf(value),
    )

  @m_selectedSeriesCache.SET
  def _setM_selectedSeriesCache(self, value: BarSeriesRenderCache) -> None:
    """
    Writes Qt's data member 'BarSeriesRenderCache *
    Bars3DRenderer::m_selectedSeriesCache'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import BarSeriesRenderCache
    if not isinstance(value, (BarSeriesRenderCache, NoneType)):
      raise TypeException(
          'm_selectedSeriesCache', value, BarSeriesRenderCache, NoneType)
    #  writes the data member BarSeriesRenderCache *
    #      Bars3DRenderer::m_selectedSeriesCache
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer21m_selectedSeriesCache',
        self._addressOf(value),
    )

  @m_dummyBarRenderItem.SET
  def _setM_dummyBarRenderItem(self, value: BarRenderItem) -> None:
    """
    Writes Qt's data member 'BarRenderItem
    Bars3DRenderer::m_dummyBarRenderItem'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import BarRenderItem
    if not isinstance(value, BarRenderItem):
      raise TypeException('m_dummyBarRenderItem', value, BarRenderItem)
    #  writes the data member BarRenderItem
    #      Bars3DRenderer::m_dummyBarRenderItem
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer20m_dummyBarRenderItem',
        self._valueOf(value),
    )

  @m_noZeroInRange.SET
  def _setM_noZeroInRange(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Bars3DRenderer::m_noZeroInRange'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_noZeroInRange', value, bool)
    #  writes the data member bool Bars3DRenderer::m_noZeroInRange
    self.uglySide.call('ritual_set_14Bars3DRenderer15m_noZeroInRange', value)

  @m_seriesScaleX.SET
  def _setM_seriesScaleX(self, value: float) -> None:
    """
    Writes Qt's data member 'float Bars3DRenderer::m_seriesScaleX'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_seriesScaleX', value, int, float)
    #  writes the data member float Bars3DRenderer::m_seriesScaleX
    self.uglySide.call('ritual_set_14Bars3DRenderer14m_seriesScaleX', value)

  @m_seriesScaleZ.SET
  def _setM_seriesScaleZ(self, value: float) -> None:
    """
    Writes Qt's data member 'float Bars3DRenderer::m_seriesScaleZ'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_seriesScaleZ', value, int, float)
    #  writes the data member float Bars3DRenderer::m_seriesScaleZ
    self.uglySide.call('ritual_set_14Bars3DRenderer14m_seriesScaleZ', value)

  @m_seriesStep.SET
  def _setM_seriesStep(self, value: float) -> None:
    """
    Writes Qt's data member 'float Bars3DRenderer::m_seriesStep'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_seriesStep', value, int, float)
    #  writes the data member float Bars3DRenderer::m_seriesStep
    self.uglySide.call('ritual_set_14Bars3DRenderer12m_seriesStep', value)

  @m_seriesStart.SET
  def _setM_seriesStart(self, value: float) -> None:
    """
    Writes Qt's data member 'float Bars3DRenderer::m_seriesStart'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_seriesStart', value, int, float)
    #  writes the data member float Bars3DRenderer::m_seriesStart
    self.uglySide.call('ritual_set_14Bars3DRenderer13m_seriesStart', value)

  @m_clickedPosition.SET
  def _setM_clickedPosition(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint Bars3DRenderer::m_clickedPosition'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_clickedPosition', value, QPoint)
    #  writes the data member QPoint Bars3DRenderer::m_clickedPosition
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer17m_clickedPosition',
        self._valueOf(value),
    )

  @m_keepSeriesUniform.SET
  def _setM_keepSeriesUniform(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Bars3DRenderer::m_keepSeriesUniform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_keepSeriesUniform', value, bool)
    #  writes the data member bool Bars3DRenderer::m_keepSeriesUniform
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer19m_keepSeriesUniform', value,
    )

  @m_haveUniformColorSeries.SET
  def _setM_haveUniformColorSeries(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Bars3DRenderer::m_haveUniformColorSeries'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_haveUniformColorSeries', value, bool)
    #  writes the data member bool Bars3DRenderer::m_haveUniformColorSeries
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer24m_haveUniformColorSeries', value,
    )

  @m_haveGradientSeries.SET
  def _setM_haveGradientSeries(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Bars3DRenderer::m_haveGradientSeries'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_haveGradientSeries', value, bool)
    #  writes the data member bool Bars3DRenderer::m_haveGradientSeries
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer20m_haveGradientSeries', value,
    )

  @m_zeroPosition.SET
  def _setM_zeroPosition(self, value: float) -> None:
    """
    Writes Qt's data member 'float Bars3DRenderer::m_zeroPosition'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_zeroPosition', value, int, float)
    #  writes the data member float Bars3DRenderer::m_zeroPosition
    self.uglySide.call('ritual_set_14Bars3DRenderer14m_zeroPosition', value)

  @m_xScaleFactor.SET
  def _setM_xScaleFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float Bars3DRenderer::m_xScaleFactor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_xScaleFactor', value, int, float)
    #  writes the data member float Bars3DRenderer::m_xScaleFactor
    self.uglySide.call('ritual_set_14Bars3DRenderer14m_xScaleFactor', value)

  @m_zScaleFactor.SET
  def _setM_zScaleFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float Bars3DRenderer::m_zScaleFactor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_zScaleFactor', value, int, float)
    #  writes the data member float Bars3DRenderer::m_zScaleFactor
    self.uglySide.call('ritual_set_14Bars3DRenderer14m_zScaleFactor', value)

  @m_floorLevel.SET
  def _setM_floorLevel(self, value: float) -> None:
    """
    Writes Qt's data member 'float Bars3DRenderer::m_floorLevel'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_floorLevel', value, int, float)
    #  writes the data member float Bars3DRenderer::m_floorLevel
    self.uglySide.call('ritual_set_14Bars3DRenderer12m_floorLevel', value)

  @m_actualFloorLevel.SET
  def _setM_actualFloorLevel(self, value: float) -> None:
    """
    Writes Qt's data member 'float Bars3DRenderer::m_actualFloorLevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_actualFloorLevel', value, int, float)
    #  writes the data member float Bars3DRenderer::m_actualFloorLevel
    self.uglySide.call(
        'ritual_set_14Bars3DRenderer18m_actualFloorLevel', value,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'Bars3DRenderer::Bars3DRenderer(Bars3DController *controller)':
    leans on 'Abstract3DRenderer::needRender()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'Bars3DRenderer.__init__' has no cute function yet. Qt's "
        "'Bars3DRenderer::Bars3DRenderer(Bars3DController *controller)': "
        "leans on 'Abstract3DRenderer::needRender()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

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

  def updateData(self) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::updateData()'.

    Qt's own words: https://doc.qt.io/qt-6/bars3drenderer.html#updateData
    """
    #  void Bars3DRenderer::updateData()
    ritual = 'ritual_ZN14Bars3DRenderer10updateDataEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14Bars3DRenderer10updateDataEv'
    self.uglySide.call(ritual)

  @overload(QList[QAbstract3DSeries])
  def updateSeries(self, seriesList: QList[QAbstract3DSeries]) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::updateSeries(const
    QList<QAbstract3DSeries *> &seriesList)'.

    Qt's own words: https://doc.qt.io/qt-6/bars3drenderer.html#updateSeries

    Parameters
    ----------

    seriesList : QList[QAbstract3DSeries]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Bars3DRenderer::updateSeries(const QList<QAbstract3DSeries *>
    #      &seriesList)
    ritual = (
        'ritual_ZN14Bars3DRenderer12updateSeriesERK5QListIP17QAbstract3DSer'
        'iesE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14Bars3DRenderer12updateSeriesERK5QListIP17QAbstrac'
          't3DSeriesE')
    self.uglySide.call(ritual, self._valueOf(seriesList))

  @overload(QAbstract3DSeries)
  @overload(NoneType)
  def createNewCache(
      self,
      series: Optional[QAbstract3DSeries],
  ) -> Optional[SeriesRenderCache]:
    """
    Calls Qt's 'SeriesRenderCache
    *Bars3DRenderer::createNewCache(QAbstract3DSeries *series)'.

    Qt's own words: https://doc.qt.io/qt-6/bars3drenderer.html#createNewCache

    Parameters
    ----------

    series : Optional[QAbstract3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[SeriesRenderCache]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  SeriesRenderCache *Bars3DRenderer::createNewCache(QAbstract3DSeries
    #      *series)
    ritual = 'ritual_ZN14Bars3DRenderer14createNewCacheEP17QAbstract3DSeries'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14Bars3DRenderer14createNewCacheEP17QAbstract3DSeri'
          'es')
    address = self.uglySide.call(ritual, self._addressOf(series))
    from . import SeriesRenderCache
    return SeriesRenderCache._cuteAt(address)

  @overload(QList[Bars3DController.ChangeRow])
  def updateRows(self, rows: QList[Bars3DController.ChangeRow]) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::updateRows(const
    QList<Bars3DController::ChangeRow> &rows)'.

    Qt's own words: https://doc.qt.io/qt-6/bars3drenderer.html#updateRows

    Parameters
    ----------

    rows : QList[Bars3DController.ChangeRow]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Bars3DRenderer::updateRows(const
    #      QList<Bars3DController::ChangeRow> &rows)
    self.uglySide.call(
        'ritual_ZN14Bars3DRenderer10updateRowsERK5QListIN16Bars3DController'
        '9ChangeRowEE',
        self._valueOf(rows),
    )

  @overload(QList[Bars3DController.ChangeItem])
  def updateItems(self, items: QList[Bars3DController.ChangeItem]) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::updateItems(const
    QList<Bars3DController::ChangeItem> &items)'.

    Qt's own words: https://doc.qt.io/qt-6/bars3drenderer.html#updateItems

    Parameters
    ----------

    items : QList[Bars3DController.ChangeItem]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Bars3DRenderer::updateItems(const
    #      QList<Bars3DController::ChangeItem> &items)
    self.uglySide.call(
        'ritual_ZN14Bars3DRenderer11updateItemsERK5QListIN16Bars3DControlle'
        'r10ChangeItemEE',
        self._valueOf(items),
    )

  @overload(Q3DScene)
  @overload(NoneType)
  def updateScene(self, scene: Optional[Q3DScene]) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::updateScene(Q3DScene *scene)'.

    Qt's own words: https://doc.qt.io/qt-6/bars3drenderer.html#updateScene

    Parameters
    ----------

    scene : Optional[Q3DScene]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Bars3DRenderer::updateScene(Q3DScene *scene)
    ritual = 'ritual_ZN14Bars3DRenderer11updateSceneEP8Q3DScene'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14Bars3DRenderer11updateSceneEP8Q3DScene'
    self.uglySide.call(ritual, self._addressOf(scene))

  @overload()
  @overload(int)
  def render(self, defaultFboHandle: int = 0) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::render(GLuint defaultFboHandle)'.

    Qt's own words: https://doc.qt.io/qt-6/bars3drenderer.html#render

    Parameters
    ----------

    defaultFboHandle : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void Bars3DRenderer::render(GLuint defaultFboHandle)
    ritual = 'ritual_ZN14Bars3DRenderer6renderEj'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14Bars3DRenderer6renderEj'
    self.uglySide.call(ritual, defaultFboHandle)

  @overload(QVector3D, bool)
  def convertPositionToTranslation(
      self,
      position: QVector3D,
      isAbsolute: bool,
  ) -> QVector3D:
    """
    Calls Qt's 'QVector3D Bars3DRenderer::convertPositionToTranslation(const
    QVector3D &position, bool isAbsolute)'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#convertPositionToTranslation

    Parameters
    ----------

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    isAbsolute : bool
      Passed on as it is.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D Bars3DRenderer::convertPositionToTranslation(const QVector3D
    #      &position, bool isAbsolute)
    ritual = (
        'ritual_ZN14Bars3DRenderer28convertPositionToTranslationERK9QVector'
        '3Db')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14Bars3DRenderer28convertPositionToTranslationERK9Q'
          'Vector3Db')
    address = self.uglySide.call(ritual, self._valueOf(position), isAbsolute)
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(float)
  def updateAspectRatio(self, ratio: float) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::updateAspectRatio(float ratio)'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#updateAspectRatio

    Parameters
    ----------

    ratio : float
      Passed on as it is.
    """
    #  void Bars3DRenderer::updateAspectRatio(float ratio)
    ritual = 'ritual_ZN14Bars3DRenderer17updateAspectRatioEf'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14Bars3DRenderer17updateAspectRatioEf'
    self.uglySide.call(ritual, ratio)

  @overload(float)
  def updateFloorLevel(self, level: float) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::updateFloorLevel(float level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#updateFloorLevel

    Parameters
    ----------

    level : float
      Passed on as it is.
    """
    #  void Bars3DRenderer::updateFloorLevel(float level)
    self.uglySide.call(
        'ritual_ZN14Bars3DRenderer16updateFloorLevelEf', level,
    )

  @overload(float)
  def updateMargin(self, margin: float) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::updateMargin(float margin)'.

    Qt's own words: https://doc.qt.io/qt-6/bars3drenderer.html#updateMargin

    Parameters
    ----------

    margin : float
      Passed on as it is.
    """
    #  void Bars3DRenderer::updateMargin(float margin)
    ritual = 'ritual_ZN14Bars3DRenderer12updateMarginEf'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14Bars3DRenderer12updateMarginEf'
    self.uglySide.call(ritual, margin)

  def contextCleanup(self) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::contextCleanup()'.

    Qt's own words: https://doc.qt.io/qt-6/bars3drenderer.html#contextCleanup
    """
    #  void Bars3DRenderer::contextCleanup()
    ritual = 'ritual_ZN14Bars3DRenderer14contextCleanupEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14Bars3DRenderer14contextCleanupEv'
    self.uglySide.call(ritual)

  def initializeOpenGL(self) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::initializeOpenGL()'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#initializeOpenGL
    """
    #  void Bars3DRenderer::initializeOpenGL()
    ritual = 'ritual_ZN14Bars3DRenderer16initializeOpenGLEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14Bars3DRenderer16initializeOpenGLEv'
    self.uglySide.call(ritual)

  @overload(QVector3D)
  def fixCameraTarget(self, target: QVector3D) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::fixCameraTarget(QVector3D &target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#fixCameraTarget

    Parameters
    ----------

    target : QVector3D
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void Bars3DRenderer::fixCameraTarget(QVector3D &target)
    ritual = 'ritual_ZN14Bars3DRenderer15fixCameraTargetER9QVector3D'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14Bars3DRenderer15fixCameraTargetER9QVector3D'
    self.uglySide.call(ritual, self._addressOf(target))

  @overload(QVector3D, QVector3D)
  def getVisibleItemBounds(
      self,
      minBounds: QVector3D,
      maxBounds: QVector3D,
  ) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::getVisibleItemBounds(QVector3D
    &minBounds, QVector3D &maxBounds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#getVisibleItemBounds

    Parameters
    ----------

    minBounds : QVector3D
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    maxBounds : QVector3D
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void Bars3DRenderer::getVisibleItemBounds(QVector3D &minBounds,
    #      QVector3D &maxBounds)
    ritual = 'ritual_ZN14Bars3DRenderer20getVisibleItemBoundsER9QVector3DS1_'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14Bars3DRenderer20getVisibleItemBoundsER9QVector3DS'
          '1_')
    self.uglySide.call(
        ritual, self._addressOf(minBounds), self._addressOf(maxBounds),
    )

  @overload(bool)
  def updateMultiSeriesScaling(self, uniform: bool) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::updateMultiSeriesScaling(bool uniform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#updateMultiSeriesScaling

    Parameters
    ----------

    uniform : bool
      Passed on as it is.
    """
    #  void Bars3DRenderer::updateMultiSeriesScaling(bool uniform)
    self.uglySide.call(
        'ritual_ZN14Bars3DRenderer24updateMultiSeriesScalingEb', uniform,
    )

  @overload()
  @overload(float)
  @overload(float, QSizeF)
  @overload(float, QSizeF, bool)
  def updateBarSpecs(
      self,
      thicknessRatio: float = 1.0,
      spacing: Optional[QSizeF] = None,
      relative: bool = True,
  ) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::updateBarSpecs(GLfloat thicknessRatio,
    const QSizeF &spacing, bool relative)'.

    Qt's own words: https://doc.qt.io/qt-6/bars3drenderer.html#updateBarSpecs

    Parameters
    ----------

    thicknessRatio : float
      Passed on as it is. May be left out, as in Qt: it is then 1.0.

    spacing : Optional[QSizeF]
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own. May be left out, as in Qt: a new 'QSizeF(1.0, 1.0)' is then passed
      on.

    relative : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void Bars3DRenderer::updateBarSpecs(GLfloat thicknessRatio, const
    #      QSizeF &spacing, bool relative)
    if spacing is None:
      from ..QtCore import QSizeF
      spacing = QSizeF(1.0, 1.0)
    self.uglySide.call(
        'ritual_ZN14Bars3DRenderer14updateBarSpecsEfRK6QSizeFb',
        thicknessRatio, self._valueOf(spacing), relative,
    )

  @overload(QSizeF)
  def updateBarSeriesMargin(self, margin: QSizeF) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::updateBarSeriesMargin(const QSizeF
    &margin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#updateBarSeriesMargin

    Parameters
    ----------

    margin : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  void Bars3DRenderer::updateBarSeriesMargin(const QSizeF &margin)
    self.uglySide.call(
        'ritual_ZN14Bars3DRenderer21updateBarSeriesMarginERK6QSizeF',
        self._valueOf(margin),
    )

  @overload(bool)
  def updateSlicingActive(self, isSlicing: bool) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::updateSlicingActive(bool isSlicing)'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#updateSlicingActive

    Parameters
    ----------

    isSlicing : bool
      Passed on as it is.
    """
    #  void Bars3DRenderer::updateSlicingActive(bool isSlicing)
    self.uglySide.call(
        'ritual_ZN14Bars3DRenderer19updateSlicingActiveEb', isSlicing,
    )

  @overload(QPoint, QBar3DSeries)
  @overload(QPoint, NoneType)
  def updateSelectedBar(
      self,
      position: QPoint,
      series: Optional[QBar3DSeries],
  ) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::updateSelectedBar(const QPoint
    &position, QBar3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#updateSelectedBar

    Parameters
    ----------

    position : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    series : Optional[QBar3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Bars3DRenderer::updateSelectedBar(const QPoint &position,
    #      QBar3DSeries *series)
    self.uglySide.call(
        'ritual_ZN14Bars3DRenderer17updateSelectedBarERK6QPointP12QBar3DSer'
        'ies',
        self._valueOf(position), self._addressOf(series),
    )

  def resetClickedStatus(self) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::resetClickedStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#resetClickedStatus
    """
    #  void Bars3DRenderer::resetClickedStatus()
    self.uglySide.call('ritual_ZN14Bars3DRenderer18resetClickedStatusEv')

  @overload(QAbstract3DAxis.AxisOrientation, float, float)
  def updateAxisRange(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      min: float,
      max: float,
  ) -> None:
    """
    Calls Qt's 'void
    Bars3DRenderer::updateAxisRange(QAbstract3DAxis::AxisOrientation
    orientation, float min, float max)'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#updateAxisRange

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    min : float
      Passed on as it is.

    max : float
      Passed on as it is.
    """
    #  void Bars3DRenderer::updateAxisRange(QAbstract3DAxis::AxisOrientation
    #      orientation, float min, float max)
    ritual = (
        'ritual_ZN14Bars3DRenderer15updateAxisRangeEN15QAbstract3DAxis15Axi'
        'sOrientationEff')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14Bars3DRenderer15updateAxisRangeEN15QAbstract3DAxi'
          's15AxisOrientationEff')
    self.uglySide.call(ritual, orientation.value, min, max)

  @overload(QAbstract3DAxis.AxisOrientation, bool)
  def updateAxisReversed(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      enable: bool,
  ) -> None:
    """
    Calls Qt's 'void
    Bars3DRenderer::updateAxisReversed(QAbstract3DAxis::AxisOrientation
    orientation, bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#updateAxisReversed

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    enable : bool
      Passed on as it is.
    """
    #  void Bars3DRenderer::updateAxisReversed(QAbstract3DAxis::
    #      AxisOrientation orientation, bool enable)
    ritual = (
        'ritual_ZN14Bars3DRenderer18updateAxisReversedEN15QAbstract3DAxis15'
        'AxisOrientationEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14Bars3DRenderer18updateAxisReversedEN15QAbstract3D'
          'Axis15AxisOrientationEb')
    self.uglySide.call(ritual, orientation.value, enable)

  @overload(str, str)
  def initShaders(self, vertexShader: str, fragmentShader: str) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::initShaders(const QString &vertexShader,
    const QString &fragmentShader)'.

    Qt's own words: https://doc.qt.io/qt-6/bars3drenderer.html#initShaders

    Parameters
    ----------

    vertexShader : str
      Passed on as it is: a QString is made of it for the call.

    fragmentShader : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Bars3DRenderer::initShaders(const QString &vertexShader, const
    #      QString &fragmentShader)
    ritual = 'ritual_ZN14Bars3DRenderer11initShadersERK7QStringS2_'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14Bars3DRenderer11initShadersERK7QStringS2_'
    self.uglySide.call(ritual, vertexShader, fragmentShader)

  @overload(str, str)
  def initGradientShaders(
      self,
      vertexShader: str,
      fragmentShader: str,
  ) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::initGradientShaders(const QString
    &vertexShader, const QString &fragmentShader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#initGradientShaders

    Parameters
    ----------

    vertexShader : str
      Passed on as it is: a QString is made of it for the call.

    fragmentShader : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Bars3DRenderer::initGradientShaders(const QString &vertexShader,
    #      const QString &fragmentShader)
    ritual = 'ritual_ZN14Bars3DRenderer19initGradientShadersERK7QStringS2_'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14Bars3DRenderer19initGradientShadersERK7QStringS2_')
    self.uglySide.call(ritual, vertexShader, fragmentShader)

  @overload(QAbstract3DGraph.ShadowQuality)
  def updateShadowQuality(
      self,
      quality: QAbstract3DGraph.ShadowQuality,
  ) -> None:
    """
    Calls Qt's 'void
    Bars3DRenderer::updateShadowQuality(QAbstract3DGraph::ShadowQuality
    quality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#updateShadowQuality

    Parameters
    ----------

    quality : QAbstract3DGraph.ShadowQuality
      Passed on as its number.
    """
    #  void Bars3DRenderer::updateShadowQuality(QAbstract3DGraph::
    #      ShadowQuality quality)
    ritual = (
        'ritual_ZN14Bars3DRenderer19updateShadowQualityEN16QAbstract3DGraph'
        '13ShadowQualityE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14Bars3DRenderer19updateShadowQualityEN16QAbstract3'
          'DGraph13ShadowQualityE')
    self.uglySide.call(ritual, quality.value)

  def updateTextures(self) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::updateTextures()'.

    Qt's own words: https://doc.qt.io/qt-6/bars3drenderer.html#updateTextures
    """
    #  void Bars3DRenderer::updateTextures()
    ritual = 'ritual_ZN14Bars3DRenderer14updateTexturesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14Bars3DRenderer14updateTexturesEv'
    self.uglySide.call(ritual)

  @overload(str, QAbstract3DSeries.Mesh)
  def fixMeshFileName(
      self,
      fileName: str,
      mesh: QAbstract3DSeries.Mesh,
  ) -> str:
    """
    Calls Qt's 'void Bars3DRenderer::fixMeshFileName(QString &fileName,
    QAbstract3DSeries::Mesh mesh)'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#fixMeshFileName

    Parameters
    ----------

    fileName : str
      Qt reads the text and may change it: the text as Qt left it is given
      back after the result.

    mesh : QAbstract3DSeries.Mesh
      Passed on as its number.

    Returns
    -------

    str
      What Qt left in 'fileName', in that order.
    """
    #  void Bars3DRenderer::fixMeshFileName(QString &fileName,
    #      QAbstract3DSeries::Mesh mesh)
    fileName = Rituals.holdText(fileName)
    ritual = (
        'ritual_ZN14Bars3DRenderer15fixMeshFileNameER7QStringN17QAbstract3D'
        'Series4MeshE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14Bars3DRenderer15fixMeshFileNameER7QStringN17QAbst'
          'ract3DSeries4MeshE')
    self.uglySide.call(ritual, fileName, mesh.value)
    return Rituals.releaseText(fileName)

  def drawSlicedScene(self) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::drawSlicedScene()'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#drawSlicedScene
    """
    #  void Bars3DRenderer::drawSlicedScene()
    self.uglySide.call('ritual_ZN14Bars3DRenderer15drawSlicedSceneEv')

  @overload(int)
  def drawScene(self, defaultFboHandle: int) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::drawScene(GLuint defaultFboHandle)'.

    Qt's own words: https://doc.qt.io/qt-6/bars3drenderer.html#drawScene

    Parameters
    ----------

    defaultFboHandle : int
      Passed on as it is.
    """
    #  void Bars3DRenderer::drawScene(GLuint defaultFboHandle)
    self.uglySide.call(
        'ritual_ZN14Bars3DRenderer9drawSceneEj', defaultFboHandle,
    )

  @overload(bool, Q3DCamera, QMatrix4x4, QMatrix4x4)
  @overload(bool, NoneType, QMatrix4x4, QMatrix4x4)
  def drawLabels(
      self,
      drawSelection: bool,
      activeCamera: Optional[Q3DCamera],
      viewMatrix: QMatrix4x4,
      projectionMatrix: QMatrix4x4,
  ) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::drawLabels(bool drawSelection, const
    Q3DCamera *activeCamera, const QMatrix4x4 &viewMatrix, const QMatrix4x4
    &projectionMatrix)'.

    Qt's own words: https://doc.qt.io/qt-6/bars3drenderer.html#drawLabels

    Parameters
    ----------

    drawSelection : bool
      Passed on as it is.

    activeCamera : Optional[Q3DCamera]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    viewMatrix : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    projectionMatrix : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  void Bars3DRenderer::drawLabels(bool drawSelection, const Q3DCamera
    #      *activeCamera, const QMatrix4x4 &viewMatrix, const QMatrix4x4
    #      &projectionMatrix)
    self.uglySide.call(
        'ritual_ZN14Bars3DRenderer10drawLabelsEbPK9Q3DCameraRK10QMatrix4x4S'
        '5_',
        drawSelection, self._addressOf(activeCamera),
        self._valueOf(viewMatrix), self._valueOf(projectionMatrix),
    )

  @overload(
      object, QMatrix4x4, QMatrix4x4, QMatrix4x4, int, int, int, int, int,
      int,
  )
  @overload(
      object, QMatrix4x4, QMatrix4x4, QMatrix4x4, int, int, int, int, int,
      int, float,
  )
  def drawBars(
      self,
      selectedBar: object,
      depthProjectionViewMatrix: QMatrix4x4,
      projectionViewMatrix: QMatrix4x4,
      viewMatrix: QMatrix4x4,
      startRow: int,
      stopRow: int,
      stepRow: int,
      startBar: int,
      stopBar: int,
      stepBar: int,
      reflection: float = 1.0,
  ) -> bool:
    """
    Calls Qt's 'bool Bars3DRenderer::drawBars(BarRenderItem **selectedBar,
    const QMatrix4x4 &depthProjectionViewMatrix, const QMatrix4x4
    &projectionViewMatrix, const QMatrix4x4 &viewMatrix, GLint startRow,
    GLint stopRow, GLint stepRow, GLint startBar, GLint stopBar, GLint
    stepBar, GLfloat reflection)'.

    Qt's own words: https://doc.qt.io/qt-6/bars3drenderer.html#drawBars

    Parameters
    ----------

    selectedBar : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    depthProjectionViewMatrix : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    projectionViewMatrix : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    viewMatrix : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    startRow : int
      Passed on as it is.

    stopRow : int
      Passed on as it is.

    stepRow : int
      Passed on as it is.

    startBar : int
      Passed on as it is.

    stopBar : int
      Passed on as it is.

    stepBar : int
      Passed on as it is.

    reflection : float
      Passed on as it is. May be left out, as in Qt: it is then 1.0.
    """
    #  bool Bars3DRenderer::drawBars(BarRenderItem **selectedBar, const
    #      QMatrix4x4 &depthProjectionViewMatrix, const QMatrix4x4
    #      &projectionViewMatrix, const QMatrix4x4 &viewMatrix, GLint
    #      startRow, GLint stopRow, GLint stepRow, GLint startBar, GLint
    #      stopBar, GLint stepBar, GLfloat reflection)
    selectedBar = self._memoryOf(selectedBar, ctypes.c_void_p, True)
    return self.uglySide.call(
        'ritual_ZN14Bars3DRenderer8drawBarsEPP13BarRenderItemRK10QMatrix4x4'
        'S5_S5_iiiiiif',
        selectedBar[0], self._valueOf(depthProjectionViewMatrix),
        self._valueOf(projectionViewMatrix), self._valueOf(viewMatrix),
        startRow, stopRow, stepRow, startBar, stopBar, stepBar, reflection,
    )

  @overload(float, QMatrix4x4, QMatrix4x4, QMatrix4x4)
  @overload(float, QMatrix4x4, QMatrix4x4, QMatrix4x4, bool)
  @overload(float, QMatrix4x4, QMatrix4x4, QMatrix4x4, bool, bool)
  def drawBackground(
      self,
      backgroundRotation: float,
      depthProjectionViewMatrix: QMatrix4x4,
      projectionViewMatrix: QMatrix4x4,
      viewMatrix: QMatrix4x4,
      reflectingDraw: bool = False,
      drawingSelectionBuffer: bool = False,
  ) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::drawBackground(GLfloat
    backgroundRotation, const QMatrix4x4 &depthProjectionViewMatrix, const
    QMatrix4x4 &projectionViewMatrix, const QMatrix4x4 &viewMatrix, bool
    reflectingDraw, bool drawingSelectionBuffer)'.

    Qt's own words: https://doc.qt.io/qt-6/bars3drenderer.html#drawBackground

    Parameters
    ----------

    backgroundRotation : float
      Passed on as it is.

    depthProjectionViewMatrix : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    projectionViewMatrix : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    viewMatrix : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    reflectingDraw : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    drawingSelectionBuffer : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void Bars3DRenderer::drawBackground(GLfloat backgroundRotation, const
    #      QMatrix4x4 &depthProjectionViewMatrix, const QMatrix4x4
    #      &projectionViewMatrix, const QMatrix4x4 &viewMatrix, bool
    #      reflectingDraw, bool drawingSelectionBuffer)
    self.uglySide.call(
        'ritual_ZN14Bars3DRenderer14drawBackgroundEfRK10QMatrix4x4S2_S2_bb',
        backgroundRotation, self._valueOf(depthProjectionViewMatrix),
        self._valueOf(projectionViewMatrix), self._valueOf(viewMatrix),
        reflectingDraw, drawingSelectionBuffer,
    )

  @overload(QMatrix4x4, QMatrix4x4, QMatrix4x4)
  def drawGridLines(
      self,
      depthProjectionViewMatrix: QMatrix4x4,
      projectionViewMatrix: QMatrix4x4,
      viewMatrix: QMatrix4x4,
  ) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::drawGridLines(const QMatrix4x4
    &depthProjectionViewMatrix, const QMatrix4x4 &projectionViewMatrix, const
    QMatrix4x4 &viewMatrix)'.

    Qt's own words: https://doc.qt.io/qt-6/bars3drenderer.html#drawGridLines

    Parameters
    ----------

    depthProjectionViewMatrix : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    projectionViewMatrix : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    viewMatrix : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  void Bars3DRenderer::drawGridLines(const QMatrix4x4
    #      &depthProjectionViewMatrix, const QMatrix4x4
    #      &projectionViewMatrix, const QMatrix4x4 &viewMatrix)
    self.uglySide.call(
        'ritual_ZN14Bars3DRenderer13drawGridLinesERK10QMatrix4x4S2_S2_',
        self._valueOf(depthProjectionViewMatrix),
        self._valueOf(projectionViewMatrix), self._valueOf(viewMatrix),
    )

  def loadBackgroundMesh(self) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::loadBackgroundMesh()'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#loadBackgroundMesh
    """
    #  void Bars3DRenderer::loadBackgroundMesh()
    self.uglySide.call('ritual_ZN14Bars3DRenderer18loadBackgroundMeshEv')

  def initSelectionShader(self) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::initSelectionShader()'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#initSelectionShader
    """
    #  void Bars3DRenderer::initSelectionShader()
    self.uglySide.call('ritual_ZN14Bars3DRenderer19initSelectionShaderEv')

  @overload(str, str)
  def initBackgroundShaders(
      self,
      vertexShader: str,
      fragmentShader: str,
  ) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::initBackgroundShaders(const QString
    &vertexShader, const QString &fragmentShader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#initBackgroundShaders

    Parameters
    ----------

    vertexShader : str
      Passed on as it is: a QString is made of it for the call.

    fragmentShader : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Bars3DRenderer::initBackgroundShaders(const QString
    #      &vertexShader, const QString &fragmentShader)
    ritual = 'ritual_ZN14Bars3DRenderer21initBackgroundShadersERK7QStringS2_'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14Bars3DRenderer21initBackgroundShadersERK7QStringS'
          '2_')
    self.uglySide.call(ritual, vertexShader, fragmentShader)

  def initSelectionBuffer(self) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::initSelectionBuffer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#initSelectionBuffer
    """
    #  void Bars3DRenderer::initSelectionBuffer()
    ritual = 'ritual_ZN14Bars3DRenderer19initSelectionBufferEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14Bars3DRenderer19initSelectionBufferEv'
    self.uglySide.call(ritual)

  def initDepthShader(self) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::initDepthShader()'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#initDepthShader
    """
    #  void Bars3DRenderer::initDepthShader()
    self.uglySide.call('ritual_ZN14Bars3DRenderer15initDepthShaderEv')

  def updateDepthBuffer(self) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::updateDepthBuffer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#updateDepthBuffer
    """
    #  void Bars3DRenderer::updateDepthBuffer()
    ritual = 'ritual_ZN14Bars3DRenderer17updateDepthBufferEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14Bars3DRenderer17updateDepthBufferEv'
    self.uglySide.call(ritual)

  def calculateSceneScalingFactors(self) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::calculateSceneScalingFactors()'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#calculateSceneScalingFactors
    """
    #  void Bars3DRenderer::calculateSceneScalingFactors()
    self.uglySide.call(
        'ritual_ZN14Bars3DRenderer28calculateSceneScalingFactorsEv',
    )

  def calculateHeightAdjustment(self) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::calculateHeightAdjustment()'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#calculateHeightAdjustment
    """
    #  void Bars3DRenderer::calculateHeightAdjustment()
    self.uglySide.call(
        'ritual_ZN14Bars3DRenderer25calculateHeightAdjustmentEv',
    )

  def calculateSeriesStartPosition(self) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::calculateSeriesStartPosition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#calculateSeriesStartPosition
    """
    #  void Bars3DRenderer::calculateSeriesStartPosition()
    self.uglySide.call(
        'ritual_ZN14Bars3DRenderer28calculateSeriesStartPositionEv',
    )

  @overload(int, int, BarSeriesRenderCache)
  @overload(int, int, NoneType)
  def isSelected(
      self,
      row: int,
      bar: int,
      cache: Optional[BarSeriesRenderCache],
  ) -> Abstract3DController.SelectionType:
    """
    Calls Qt's 'Abstract3DController::SelectionType
    Bars3DRenderer::isSelected(int row, int bar, const BarSeriesRenderCache
    *cache)'.

    Qt's own words: https://doc.qt.io/qt-6/bars3drenderer.html#isSelected

    Parameters
    ----------

    row : int
      Passed on as it is.

    bar : int
      Passed on as it is.

    cache : Optional[BarSeriesRenderCache]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Abstract3DController.SelectionType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Abstract3DController.SelectionType(number)' gives.
    """
    #  Abstract3DController::SelectionType Bars3DRenderer::isSelected(int
    #      row, int bar, const BarSeriesRenderCache *cache)
    return Abstract3DController.SelectionType(self.uglySide.call(
        'ritual_ZN14Bars3DRenderer10isSelectedEiiPK20BarSeriesRenderCache',
        row, bar, self._addressOf(cache),
    ))

  @overload(QVector4D)
  def selectionColorToArrayPosition(
      self,
      selectionColor: QVector4D,
  ) -> QPoint:
    """
    Calls Qt's 'QPoint Bars3DRenderer::selectionColorToArrayPosition(const
    QVector4D &selectionColor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#selectionColorToArrayPosition

    Parameters
    ----------

    selectionColor : QVector4D
      Passed on as a value: Qt reads the C++ QVector4D, which stays Python's
      own.

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint Bars3DRenderer::selectionColorToArrayPosition(const QVector4D
    #      &selectionColor)
    address = self.uglySide.call(
        'ritual_ZN14Bars3DRenderer29selectionColorToArrayPositionERK9QVecto'
        'r4D',
        self._valueOf(selectionColor),
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  @overload(QVector4D)
  def selectionColorToSeries(
      self,
      selectionColor: QVector4D,
  ) -> Optional[QBar3DSeries]:
    """
    Calls Qt's 'QBar3DSeries *Bars3DRenderer::selectionColorToSeries(const
    QVector4D &selectionColor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#selectionColorToSeries

    Parameters
    ----------

    selectionColor : QVector4D
      Passed on as a value: Qt reads the C++ QVector4D, which stays Python's
      own.

    Returns
    -------

    Optional[QBar3DSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBar3DSeries *Bars3DRenderer::selectionColorToSeries(const QVector4D
    #      &selectionColor)
    address = self.uglySide.call(
        'ritual_ZN14Bars3DRenderer22selectionColorToSeriesERK9QVector4D',
        self._valueOf(selectionColor),
    )
    from . import QBar3DSeries
    return QBar3DSeries._cuteAt(address)

  @overload(QBarDataItem, BarRenderItem)
  def updateRenderItem(
      self,
      dataItem: QBarDataItem,
      renderItem: BarRenderItem,
  ) -> None:
    """
    Calls Qt's 'void Bars3DRenderer::updateRenderItem(const QBarDataItem
    &dataItem, BarRenderItem &renderItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/bars3drenderer.html#updateRenderItem

    Parameters
    ----------

    dataItem : QBarDataItem
      Passed on as a value: Qt reads the C++ QBarDataItem, which stays
      Python's own.

    renderItem : BarRenderItem
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void Bars3DRenderer::updateRenderItem(const QBarDataItem &dataItem,
    #      BarRenderItem &renderItem)
    self.uglySide.call(
        'ritual_ZN14Bars3DRenderer16updateRenderItemERK12QBarDataItemR13Bar'
        'RenderItem',
        self._valueOf(dataItem), self._addressOf(renderItem),
    )

  @staticmethod
  def updateRenderRow(*__, **_) -> Never:
    """
    Qt's 'void Bars3DRenderer::updateRenderRow(const QBarDataRow *dataRow,
    BarRenderItemRow &renderRow)': names a list of 'BarRenderItem', whose
    class has no rituals of that list, so its cute class makes no kind of
    list of it.
    """
    raise NotImplementedError(
        "'Bars3DRenderer.updateRenderRow' has no cute function yet. Qt's "
        "'void Bars3DRenderer::updateRenderRow(const QBarDataRow *dataRow, "
        "BarRenderItemRow &renderRow)': names a list of 'BarRenderItem', "
        "whose class has no rituals of that list, so its cute class makes "
        "no kind of list of it.")
