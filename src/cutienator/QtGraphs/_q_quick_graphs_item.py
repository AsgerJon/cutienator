"""
QQuickGraphsItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/qquickgraphsitem_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickGraphsItem to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QHash, QList, QStringList
from ..QtQuick import QQuickItem
from . import QtGraphs3D, QAbstract3DAxis, QAbstract3DSeries, QGraphsTheme

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QEvent, QLocale, QMetaObject, QObject, QPoint, QPointF
  from ..QtCore import QRect, QRectF, QSizeF
  from ..QtGui import QColor, QEventPoint, QFont, QImage, QKeyEvent
  from ..QtGui import QLinearGradient, QQuaternion, QVector2D, QVector3D
  from ..QtQml import QQmlComponent
  from ..QtQuick import QQuickWheelEvent, QQuickWindow
  from . import Q3DScene, QCategory3DAxis, QCustom3DItem, QCustom3DVolume
  from . import QGraphsInputHandler, QValue3DAxis
  from ..QtQuick3D import QQuick3DCustomMaterial, QQuick3DDirectionalLight
  from ..QtQuick3D import QQuick3DModel, QQuick3DNode
  from ..QtQuick3D import QQuick3DPrincipledMaterial, QQuick3DRepeater
  from ..QtQuick3D import QQuick3DViewport
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QCustom3DItem = WAIT['QtGraphs:QCustom3DItem']
  QCustom3DVolume = WAIT['QtGraphs:QCustom3DVolume']
  QEvent = WAIT['QEvent']
  QEventPoint = WAIT['QEventPoint']
  QFont = WAIT['QFont']
  QKeyEvent = WAIT['QKeyEvent']
  QLinearGradient = WAIT['QLinearGradient']
  QLocale = WAIT['QLocale']
  QObject = WAIT['QObject']
  QPoint = WAIT['QPoint']
  QPointF = WAIT['QPointF']
  QQuaternion = WAIT['QQuaternion']
  QQuick3DModel = WAIT['QQuick3DModel']
  QQuick3DNode = WAIT['QQuick3DNode']
  QQuick3DRepeater = WAIT['QQuick3DRepeater']
  QQuick3DViewport = WAIT['QQuick3DViewport']
  QQuickWheelEvent = WAIT['QQuickWheelEvent']
  QQuickWindow = WAIT['QQuickWindow']
  QRect = WAIT['QRect']
  QRectF = WAIT['QRectF']
  QSizeF = WAIT['QSizeF']
  QVector2D = WAIT['QVector2D']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickGraphsItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickGraphsItem: a plain Python object standing in
  front of one C++ QQuickGraphsItem.

  What exists
  -----------

  Every function of Qt's QQuickGraphsItem that has a ritual and that Python
  can call so far, 415 names in all: 'metaObject', 'tr', 'markDataDirty',
  'markSeriesVisualsDirty', 'markSeriesItemLabelsDirty', 'emitNeedRender',
  'setQueriedGraphPosition', 'handleAxisTitleChangedBySender',
  'handleAxisLabelsChangedBySender', 'handleAxisRangeChangedBySender',
  'handleAxisSegmentCountChangedBySender',
  'handleAxisSubSegmentCountChangedBySender',
  'handleAxisAutoAdjustRangeChangedInOrientation',
  'handleAxisLabelFormatChangedBySender',
  'handleAxisReversedChangedBySender', 'handleAxisFormatterDirtyBySender',
  'handleAxisLabelAutoRotationChangedBySender',
  'handleAxisScaleLabelsByCountChangedBySender',
  'handleAxisLabelSizeChangedBySender',
  'handleAxisTitleVisibilityChangedBySender',
  'handleAxisLabelVisibilityChangedBySender',
  'handleAxisTitleFixedChangedBySender',
  'handleAxisTitleOffsetChangedBySender',
  'handleSeriesVisibilityChangedBySender', 'handleLightingModeChanged',
  'adjustAxisRanges', 'handleMultiAxisChanged', 'handleMultiAxisDirty',
  'graphPositionQueryPending', 'setGraphPositionQueryPending',
  'addSeriesInternal', 'insertSeries', 'removeSeriesInternal', 'seriesList',
  'setAxisX', 'axisX', 'setAxisY', 'axisY', 'setAxisZ', 'axisZ', 'addAxis',
  'releaseAxis', 'axes', 'setRenderingMode', 'renderingMode',
  'setTransparencyTechnique', 'transparencyTechnique', 'setSelectionMode',
  'selectionMode', 'doSetShadowQuality', 'setShadowQuality', 'shadowQuality',
  'selectedElement', 'setMsaaSamples', 'msaaSamples', 'addTheme',
  'releaseTheme', 'setTheme', 'theme', 'themes', 'isSlicingActive',
  'setSlicingActive', 'isCustomDataDirty', 'setCustomDataDirty',
  'isCustomItemDirty', 'setCustomItemDirty', 'isCustomLabelItem',
  'isCustomVolumeItem', 'customTextureImage', 'scene', 'hasSeries',
  'clearSelection', 'deleteCustomItems', 'deleteCustomItem', 'customItems',
  'addCustomItem', 'removeCustomItems', 'removeCustomItem',
  'removeCustomItemAt', 'releaseCustomItem', 'selectedLabelIndex',
  'selectedAxis', 'selectedCustomItemIndex', 'selectedCustomItem',
  'appendCustomItemFunc', 'countCustomItemFunc', 'atCustomItemFunc',
  'clearCustomItemFunc', 'geometryChange', 'resizeViewports',
  'checkWindowList', 'setMeasureFps', 'measureFps', 'currentFps',
  'setOrthoProjection', 'isOrthoProjection', 'setAspectRatio', 'aspectRatio',
  'setOptimizationHint', 'optimizationHint', 'setPolar', 'isPolar',
  'setLabelMargin', 'labelMargin', 'setRadialLabelOffset',
  'radialLabelOffset', 'setHorizontalAspectRatio', 'horizontalAspectRatio',
  'setLocale', 'locale', 'queriedGraphPosition', 'setMargin', 'margin',
  'setCutoffMargin', 'cutoffMargin', 'isReady', 'rootNode', 'cameraTarget',
  'setCameraTarget', 'background', 'setBackground', 'backgroundBB', 'light',
  'createQmlCustomMaterial', 'createPrincipledMaterial', 'itemLabel',
  'sliceItemLabel', 'repeaterX', 'repeaterY', 'repeaterZ', 'titleLabelX',
  'titleLabelY', 'titleLabelZ', 'isXFlipped', 'setXFlipped', 'isYFlipped',
  'setYFlipped', 'isZFlipped', 'setZFlipped', 'scaleWithBackground',
  'backgroundScaleMargin', 'setScaleWithBackground',
  'setBackgroundScaleMargin', 'rotation', 'setRotation', 'scale', 'setScale',
  'translate', 'setTranslate', 'lineLengthScaleFactor',
  'setLineLengthScaleFactor', 'lineWidthScaleFactor',
  'setLineWidthScaleFactor', 'gridOffset', 'cameraPreset', 'setCameraPreset',
  'cameraXRotation', 'setCameraXRotation', 'cameraYRotation',
  'setCameraYRotation', 'minCameraXRotation', 'setMinCameraXRotation',
  'maxCameraXRotation', 'setMaxCameraXRotation', 'minCameraYRotation',
  'setMinCameraYRotation', 'maxCameraYRotation', 'setMaxCameraYRotation',
  'setZoomAtTargetEnabled', 'zoomAtTargetEnabled', 'setZoomEnabled',
  'zoomEnabled', 'setSelectionEnabled', 'selectionEnabled',
  'setRotationEnabled', 'rotationEnabled', 'setPanEnabled', 'panEnabled',
  'setDragMode', 'dragMode', 'setDefaultInputHandler',
  'unsetDefaultInputHandler', 'unsetDefaultTapHandler',
  'unsetDefaultDragHandler', 'unsetDefaultWheelHandler',
  'unsetDefaultPinchHandler', 'setDragButton', 'setPanButton',
  'cameraZoomLevel', 'setCameraZoomLevel', 'minCameraZoomLevel',
  'setMinCameraZoomLevel', 'maxCameraZoomLevel', 'setMaxCameraZoomLevel',
  'setCameraTargetPosition', 'cameraTargetPosition', 'wrapCameraXRotation',
  'setWrapCameraXRotation', 'wrapCameraYRotation', 'setWrapCameraYRotation',
  'graphPositionAt', 'setCameraPosition', 'changeLabelBackgroundColor',
  'changeLabelBackgroundVisible', 'changeLabelBorderVisible',
  'changeLabelTextColor', 'changeLabelFont', 'changeLabelsVisible',
  'changeGridLineColor', 'updateTitleLabels', 'updateSelectionMode',
  'setSliceActivatedChanged', 'doPicking', 'doRayPicking',
  'minimizeMainGraph', 'horizontalFlipFactor', 'setHorizontalFlipFactor',
  'ambientLightStrength', 'setAmbientLightStrength', 'lightStrength',
  'setLightStrength', 'shadowStrength', 'setShadowStrength', 'lightColor',
  'setLightColor', 'gridLineType', 'handleAxisXChanged',
  'handleAxisYChanged', 'handleAxisZChanged', 'handleFpsChanged',
  'windowDestroyed', 'handleAxisTitleChanged', 'handleAxisLabelsChanged',
  'handleAxisRangeChanged', 'handleAxisSegmentCountChanged',
  'handleAxisSubSegmentCountChanged', 'handleAxisAutoAdjustRangeChanged',
  'handleAxisScaleLabelsByCountChanged', 'handleAxisLabelSizeChanged',
  'handleAxisLabelFormatChanged', 'handleAxisReversedChanged',
  'handleAxisFormatterDirty', 'handleAxisLabelAutoRotationChanged',
  'handleAxisTitleVisibilityChanged', 'handleAxisLabelVisibilityChanged',
  'handleAxisTitleFixedChanged', 'handleAxisTitleOffsetChanged',
  'handleInputPositionChanged', 'handleSeriesVisibilityChanged',
  'handleItemLabelVisibleChanged', 'handleItemLabelVisibleChangedBySender',
  'handleThemeColorStyleChanged', 'handleThemeBaseColorsChanged',
  'handleThemeBaseGradientsChanged',
  'handleThemeSingleHighlightColorChanged',
  'handleThemeSingleHighlightGradientChanged',
  'handleThemeMultiHighlightColorChanged',
  'handleThemeMultiHighlightGradientChanged', 'handleThemeTypeChanged',
  'handleRequestShadowQuality', 'updateCustomItem', 'selectionModeChanged',
  'shadowQualityChanged', 'shadowsSupportedChanged', 'msaaSamplesChanged',
  'themeChanged', 'renderingModeChanged', 'transparencyTechniqueChanged',
  'measureFpsChanged', 'currentFpsChanged', 'selectedElementChanged',
  'orthoProjectionChanged', 'aspectRatioChanged', 'optimizationHintChanged',
  'polarChanged', 'labelMarginChanged', 'radialLabelOffsetChanged',
  'horizontalAspectRatioChanged', 'localeChanged',
  'queriedGraphPositionChanged', 'marginChanged', 'cutoffMarginChanged',
  'cameraPresetChanged', 'cameraXRotationChanged', 'cameraYRotationChanged',
  'cameraZoomLevelChanged', 'cameraTargetPositionChanged',
  'minCameraZoomLevelChanged', 'maxCameraZoomLevelChanged',
  'minCameraXRotationChanged', 'minCameraYRotationChanged',
  'maxCameraXRotationChanged', 'maxCameraYRotationChanged',
  'wrapCameraXRotationChanged', 'wrapCameraYRotationChanged', 'needRender',
  'themeTypeChanged', 'axisXChanged', 'axisYChanged', 'axisZChanged',
  'activeThemeChanged', 'tapped', 'doubleTapped', 'longPressed', 'dragged',
  'wheel', 'pinch', 'mouseMove', 'zoomEnabledChanged',
  'zoomAtTargetEnabledChanged', 'rotationEnabledChanged',
  'panEnabledChanged', 'dragModeChanged', 'selectionEnabledChanged',
  'ambientLightStrengthChanged', 'lightStrengthChanged',
  'shadowStrengthChanged', 'lightColorChanged', 'gridLineTypeChanged',
  'event', 'setParentNode', 'handleWindowChanged', 'itemChange',
  'updateWindowParameters', 'handleSelectionModeChange',
  'handleShadowQualityChange', 'handleSelectedElementChange',
  'handleOptimizationHintChange', 'keyPressEvent', 'handleThemeTypeChange',
  'handleParentWidthChange', 'handleParentHeightChange', 'componentComplete',
  'checkSliceEnabled', 'isUserCameraRotationRange',
  'setUserCameraRotationRange', 'createSliceView',
  'createOffscreenSliceView', 'handleGraphQueryPositionChanged',
  'handleSelectionQueryPositionChanged', 'handlePrimarySubViewportChanged',
  'handleSecondarySubViewportChanged', 'graphNode', 'sliceView',
  'createRepeaterDelegateComponent', 'createRepeater', 'createTitleLabel',
  'createItemLabel', 'updateXTitle', 'updateYTitle', 'updateZTitle',
  'calculateSceneScalingFactors', 'positionAndScaleLine',
  'findLabelsMaxWidth', 'calculateCategoryLabelPosition',
  'calculateCategoryGridLinePosition', 'calculatePolarBackgroundMargin',
  'setFloorGridInRange', 'setVerticalSegmentLine', 'updateGrid',
  'updateGridLineType', 'updateLabels', 'calculateLabelRotation',
  'updateSliceGrid', 'updateSliceLabels', 'updateBackgroundColor',
  'setItemSelected', 'updateShadowQuality', 'updateItemLabel',
  'updateSliceItemLabel', 'synchData', 'updateGraph', 'isSliceEnabled',
  'setSliceEnabled', 'isSliceActivatedChanged', 'toggleSliceGraph',
  'createSliceCamera', 'isSliceOrthoProjection', 'setSliceOrthoProjection',
  'updateAxisRange', 'updateAxisReversed', 'updateSingleHighlightColor',
  'updateLightStrength', 'handleLabelCountChanged', 'updateMultiAxis',
  'updateMultiAxisLabels', 'getMultiAxis', 'createMultiAxis',
  'updateMultiAxisGrid', 'releaseMultiAxis', 'connectMultiAxis',
  'getSeriesMultiAxis', 'isGridUpdated', 'setGridUpdated',
  'graphsInputHandler', 'createDefaultAxis', 'createDefaultValueAxis',
  'createDefaultCategoryAxis', 'setAxisHelper',
  'startRecordingRemovesAndInserts', 'setUpCamera', 'setUpLight',
  'updateCamera', 'updateRadialLabelOffset', 'updateCustomData',
  'updateCustomLabelsRotation', 'fontScaleFactor', 'labelAdjustment',
  'gridLineCountHelper', 'graphPosToAbsolute', 'createVolumeMaterial',
  'createSliceFrame', 'updateSliceFrameMaterials', 'updateSubViews',
  'updateCustomVolumes'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickGraphsItem that Python can read
  are attributes, 135 in all: 'm_targetVisualizer', 'm_graphType', 'm_scene',
  'm_axisX', 'm_axisY', 'm_axisZ', 'm_axes', 'm_isDataDirty',
  'm_isCustomDataDirty', 'm_isCustomItemDirty', 'm_isSeriesVisualsDirty',
  'm_renderPending', 'm_graphInitialized', 'm_isPolar',
  'm_radialLabelOffset', 'm_polarRadius', 'm_userRotationRange',
  'm_seriesList', 'm_changedSeriesList', 'm_customItems', 'm_clickedType',
  'm_selectedLabelIndex', 'm_selectedCustomItemIndex', 'm_margin',
  'm_cutoffMargin', 'm_qml', 'm_customView', 'm_parentNode',
  'angularLineOffset', 'rotationOffset', 'm_gridGeometryModel',
  'm_subgridGeometryModel', 'm_sliceGridGeometryModel', 'm_changeTracker',
  'm_selectionMode', 'm_shadowQuality', 'm_useOrthoProjection',
  'm_aspectRatio', 'm_horizontalAspectRatio', 'm_optimizationHint',
  'm_locale', 'm_queriedGraphPosition', 'm_graphPositionQueryPending',
  'm_graphNode', 'm_background', 'm_backgroundBB', 'm_backgroundScale',
  'm_backgroundRotation', 'm_repeaterX', 'm_repeaterY', 'm_repeaterZ',
  'm_titleLabelX', 'm_titleLabelY', 'm_titleLabelZ', 'm_multiAxesX',
  'm_multiAxesY', 'm_multiAxesZ', 'm_itemLabel', 'm_sliceItemLabel',
  'm_sliceView', 'm_sliceHorizontalLabelRepeater',
  'm_sliceVerticalLabelRepeater', 'm_sliceHorizontalTitleLabel',
  'm_sliceVerticalTitleLabel', 'm_cameraTarget', 'm_light', 'm_pCamera',
  'm_oCamera', 'm_cachedGeometry', 'm_renderMode', 'm_transparencyTechnique',
  'm_samples', 'm_windowSamples', 'm_initialisedSize', 'm_runningInDesigner',
  'm_xFlipped', 'm_yFlipped', 'm_zFlipped', 'm_flipScales',
  'm_horizontalFlipFactor', 'm_isFloorGridInRange',
  'm_hasVerticalSegmentLine', 'm_scaleWithBackground',
  'm_backgroundScaleMargin', 'm_rot', 'm_scale', 'm_translate',
  'm_labelScale', 'm_gridOffset', 'm_lineWidthScaleFactor',
  'm_lineLengthScaleFactor', 'm_labelMargin', 'm_itemSelected',
  'm_sliceEnabled', 'm_sliceActivatedChanged', 'm_primarySubView',
  'm_secondarySubView', 'm_gridUpdated', 'm_gridLineType',
  'm_gridLineTypeDirty', 'm_validVolumeSlice', 'm_labelPosition',
  'm_fontScaled', 'm_labelsNeedupdate', 'm_initialZoomLevel',
  'm_sliceUseOrthoProjection', 'm_graphWindowList',
  'm_pendingCustomItemList', 'm_currentFps', 'm_measureFps',
  'm_activePreset', 'm_xRotation', 'm_yRotation', 'm_minXRotation',
  'm_maxXRotation', 'm_minYRotation', 'm_maxYRotation', 'm_wrapXRotation',
  'm_wrapYRotation', 'm_zoomLevel', 'm_minZoomLevel', 'm_maxZoomLevel',
  'm_lightColor', 'm_ambientLightStrength', 'm_lightStrength',
  'm_shadowStrength', 'm_lightColorDirty', 'm_ambientLightStrengthDirty',
  'm_lightStrengthDirty', 'm_shadowStrengthDirty', 'm_gridUpdate',
  'm_requestedTarget', 'm_inputHandler', 'm_themes', 'm_activeTheme'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickGraphsItem::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQuickGraphsItem::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'void QQuickGraphsItem::qt_qmlMarker_uncreatable()': one of Qt's own
    inner workings.
  - Qt's 'QQuickGraphsItem::~QQuickGraphsItem()': the destructor: Python
    never removes a C++ QQuickGraphsItem.
  - Qt's 'QQmlListProperty<QCustom3DItem>
    QQuickGraphsItem::customItemList()': gives a type Python has no way to
    take yet.
  - Qt's 'void QQuickGraphsItem::setGridLineType(const
    QtGraphs3D::GridLineType &gridLineType)': names
    'QtGraphs3D::GridLineType', which has no cute class yet.

  What has no ritual
  ------------------

  2 of the 426 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickGraphsItem is created at the first use, not by
    'QQuickGraphsItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickGraphsItem.
  - Qt tells when it has removed the C++ QQuickGraphsItem. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickGraphsItem that has no cute function yet,
    'customItemList', 'setGridLineType', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuickGraphsItem, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QQuickGraphsItem::QmlIsUncreatable' of Qt, with the 1 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    yes = Kee[int](1)

  #  The classes Qt writes inside QQuickGraphsItem, each a class in here as
  #  in C++.

  class MultiAxis(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickGraphsItem::MultiAxis: a plain Python object
    standing in front of one C++ QQuickGraphsItem::MultiAxis.

    C++ hands a QQuickGraphsItem::MultiAxis around as a copy, so every C++
    QQuickGraphsItem::MultiAxis behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQuickGraphsItem::MultiAxis yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickGraphsItem::MultiAxis that Python can read are attributes, 5 in
    all: 'repeater', 'titleLabel', 'delegateModel', 'grid', 'seriesIndex';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickGraphsItem::MultiAxis::~MultiAxis()': the destructor:
      Python removes its C++ QQuickGraphsItem::MultiAxis by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QQuickGraphsItem::MultiAxis is created at the first use, not by
      'QQuickGraphsItem::MultiAxis(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickGraphsItem::MultiAxis back gives a copy the
      ritual made for Python, in a new cute QQuickGraphsItem::MultiAxis.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickGraphsItem::MultiAxis'

    #  Qt's '~QQuickGraphsItem::MultiAxis()'. Naming it makes this a value
    #  class: Python owns every C++ QQuickGraphsItem::MultiAxis behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QQuickGraphsItem9MultiAxisD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickGraphsItem::MultiAxis, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    repeater = Field()
    titleLabel = Field()
    delegateModel = Field()
    grid = Field()
    seriesIndex = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @repeater.GET
    def _getRepeater(self) -> Optional[QQuick3DRepeater]:
      """
      Reads Qt's data member 'QQuick3DRepeater *
      QQuickGraphsItem::MultiAxis::repeater'.
      """
      #  reads the data member QQuick3DRepeater *
      #      QQuickGraphsItem::MultiAxis::repeater
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsItem9MultiAxis8repeater',
      )
      from ..QtQuick3D import QQuick3DRepeater
      return QQuick3DRepeater._cuteAt(address)

    @titleLabel.GET
    def _getTitleLabel(self) -> Optional[QQuick3DNode]:
      """
      Reads Qt's data member 'QQuick3DNode *
      QQuickGraphsItem::MultiAxis::titleLabel'.
      """
      #  reads the data member QQuick3DNode *
      #      QQuickGraphsItem::MultiAxis::titleLabel
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsItem9MultiAxis10titleLabel',
      )
      from ..QtQuick3D import QQuick3DNode
      return QQuick3DNode._cuteAt(address)

    @delegateModel.GET
    def _getDelegateModel(self) -> Optional[QQmlComponent]:
      """
      Reads Qt's data member 'QQmlComponent *
      QQuickGraphsItem::MultiAxis::delegateModel'.
      """
      #  reads the data member QQmlComponent *
      #      QQuickGraphsItem::MultiAxis::delegateModel
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsItem9MultiAxis13delegateModel',
      )
      from ..QtQml import QQmlComponent
      return QQmlComponent._cuteAt(address)

    @grid.GET
    def _getGrid(self) -> Optional[QQuick3DModel]:
      """
      Reads Qt's data member 'QQuick3DModel *
      QQuickGraphsItem::MultiAxis::grid'.
      """
      #  reads the data member QQuick3DModel *
      #      QQuickGraphsItem::MultiAxis::grid
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsItem9MultiAxis4grid',
      )
      from ..QtQuick3D import QQuick3DModel
      return QQuick3DModel._cuteAt(address)

    @seriesIndex.GET
    def _getSeriesIndex(self) -> int:
      """
      Reads Qt's data member 'qsizetype
      QQuickGraphsItem::MultiAxis::seriesIndex'.
      """
      #  reads the data member qsizetype
      #      QQuickGraphsItem::MultiAxis::seriesIndex
      return self.uglySide.call(
          'ritual_get_16QQuickGraphsItem9MultiAxis11seriesIndex',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @repeater.SET
    def _setRepeater(self, value: QQuick3DRepeater) -> None:
      """
      Writes Qt's data member 'QQuick3DRepeater *
      QQuickGraphsItem::MultiAxis::repeater'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DRepeater
      if not isinstance(value, (QQuick3DRepeater, NoneType)):
        raise TypeException('repeater', value, QQuick3DRepeater, NoneType)
      #  writes the data member QQuick3DRepeater *
      #      QQuickGraphsItem::MultiAxis::repeater
      self.uglySide.call(
          'ritual_set_16QQuickGraphsItem9MultiAxis8repeater',
          self._addressOf(value),
      )

    @titleLabel.SET
    def _setTitleLabel(self, value: QQuick3DNode) -> None:
      """
      Writes Qt's data member 'QQuick3DNode *
      QQuickGraphsItem::MultiAxis::titleLabel'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DNode
      if not isinstance(value, (QQuick3DNode, NoneType)):
        raise TypeException('titleLabel', value, QQuick3DNode, NoneType)
      #  writes the data member QQuick3DNode *
      #      QQuickGraphsItem::MultiAxis::titleLabel
      self.uglySide.call(
          'ritual_set_16QQuickGraphsItem9MultiAxis10titleLabel',
          self._addressOf(value),
      )

    @delegateModel.SET
    def _setDelegateModel(self, value: QQmlComponent) -> None:
      """
      Writes Qt's data member 'QQmlComponent *
      QQuickGraphsItem::MultiAxis::delegateModel'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtQml import QQmlComponent
      if not isinstance(value, (QQmlComponent, NoneType)):
        raise TypeException('delegateModel', value, QQmlComponent, NoneType)
      #  writes the data member QQmlComponent *
      #      QQuickGraphsItem::MultiAxis::delegateModel
      self.uglySide.call(
          'ritual_set_16QQuickGraphsItem9MultiAxis13delegateModel',
          self._addressOf(value),
      )

    @grid.SET
    def _setGrid(self, value: QQuick3DModel) -> None:
      """
      Writes Qt's data member 'QQuick3DModel *
      QQuickGraphsItem::MultiAxis::grid'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DModel
      if not isinstance(value, (QQuick3DModel, NoneType)):
        raise TypeException('grid', value, QQuick3DModel, NoneType)
      #  writes the data member QQuick3DModel *
      #      QQuickGraphsItem::MultiAxis::grid
      self.uglySide.call(
          'ritual_set_16QQuickGraphsItem9MultiAxis4grid',
          self._addressOf(value),
      )

    @seriesIndex.SET
    def _setSeriesIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      QQuickGraphsItem::MultiAxis::seriesIndex'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('seriesIndex', value, int)
      #  writes the data member qsizetype
      #      QQuickGraphsItem::MultiAxis::seriesIndex
      self.uglySide.call(
          'ritual_set_16QQuickGraphsItem9MultiAxis11seriesIndex', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> MultiAxis:
      """
      Gives a new QQuickGraphsItem::MultiAxis made by Qt's copy constructor:
      a C++ QQuickGraphsItem::MultiAxis of its own, which Python owns,
      holding what this one holds.
      """
      return QQuickGraphsItem.MultiAxis(self)

    def __deepcopy__(self, memo: dict) -> MultiAxis:
      """As '__copy__': C++ copies a QQuickGraphsItem::MultiAxis whole."""
      return QQuickGraphsItem.MultiAxis(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsItem::MultiAxis::MultiAxis()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphsitem-multiaxis.html#MultiAxis
      """
      #  QQuickGraphsItem::MultiAxis::MultiAxis()
      self._noteCreation(
          QQuickGraphsItem.MultiAxis, lambda: Rituals.callFrom(
              'QtGraphs', 'ritual_ZN16QQuickGraphsItem9MultiAxisC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickGraphsItem.MultiAxis) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsItem::MultiAxis::MultiAxis(const
      QQuickGraphsItem::MultiAxis &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphsitem-multiaxis.html#MultiAxis

      Parameters
      ----------

      other : QQuickGraphsItem.MultiAxis
        Passed on as a value: Qt reads the C++ QQuickGraphsItem::MultiAxis,
        which stays Python's own.
      """
      #  QQuickGraphsItem::MultiAxis::MultiAxis(const
      #      QQuickGraphsItem::MultiAxis &other)
      self._noteCreation(
          QQuickGraphsItem.MultiAxis, lambda: Rituals.callFrom(
              'QtGraphs', 'ritual_ZN16QQuickGraphsItem9MultiAxisC1ERKS0_',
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

  #  Qt's 'QList<QQuickGraphsItem::MultiAxis>': the list of
  #  QQuickGraphsItem::MultiAxis, which 'QList[MultiAxis]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  QQuickGraphsItem::MultiAxis.
  QList.createSpecialization(
      MultiAxis, 'value',
      make='ritual_list_make_QQuickGraphsItem__MultiAxis',
      add='ritual_list_add_QQuickGraphsItem__MultiAxis',
      size='ritual_list_size_QQuickGraphsItem__MultiAxis',
      at='ritual_list_at_QQuickGraphsItem__MultiAxis',
      drop='ritual_list_drop_QQuickGraphsItem__MultiAxis',
  )

  class Volume(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickGraphsItem::Volume: a plain Python object
    standing in front of one C++ QQuickGraphsItem::Volume.

    C++ hands a QQuickGraphsItem::Volume around as a copy, so every C++
    QQuickGraphsItem::Volume behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQuickGraphsItem::Volume yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickGraphsItem::Volume that Python can read are attributes, 14 in all:
    'model', 'texture', 'textureData', 'colorTexture', 'colorTextureData',
    'updateTextureData', 'updateColorTextureData', 'useHighDefShader',
    'drawSlices', 'drawSliceFrames', 'sliceFrameX', 'sliceFrameY',
    'sliceFrameZ', 'sliceFrameTexture'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickGraphsItem::Volume::~Volume()': the destructor: Python
      removes its C++ QQuickGraphsItem::Volume by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QQuickGraphsItem::Volume is created at the first use, not by
      'QQuickGraphsItem::Volume(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickGraphsItem::Volume back gives a copy the
      ritual made for Python, in a new cute QQuickGraphsItem::Volume.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickGraphsItem::Volume'

    #  Qt's '~QQuickGraphsItem::Volume()'. Naming it makes this a value
    #  class: Python owns every C++ QQuickGraphsItem::Volume behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QQuickGraphsItem6VolumeD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickGraphsItem::Volume, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    model = Field()
    texture = Field()
    textureData = Field()
    colorTexture = Field()
    colorTextureData = Field()
    updateTextureData = Field()
    updateColorTextureData = Field()
    useHighDefShader = Field()
    drawSlices = Field()
    drawSliceFrames = Field()
    sliceFrameX = Field()
    sliceFrameY = Field()
    sliceFrameZ = Field()
    sliceFrameTexture = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @model.GET
    def _getModel(self) -> Optional[QQuick3DModel]:
      """
      Reads Qt's data member 'QQuick3DModel *
      QQuickGraphsItem::Volume::model'.
      """
      #  reads the data member QQuick3DModel *
      #      QQuickGraphsItem::Volume::model
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsItem6Volume5model',
      )
      from ..QtQuick3D import QQuick3DModel
      return QQuick3DModel._cuteAt(address)

    @texture.GET
    def _getTexture(self) -> Optional[QQuick3DTexture]:
      """
      Reads Qt's data member 'QQuick3DTexture *
      QQuickGraphsItem::Volume::texture'.
      """
      #  reads the data member QQuick3DTexture *
      #      QQuickGraphsItem::Volume::texture
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsItem6Volume7texture',
      )
      from ..QtQuick3D import QQuick3DTexture
      return QQuick3DTexture._cuteAt(address)

    @textureData.GET
    def _getTextureData(self) -> Optional[QQuick3DTextureData]:
      """
      Reads Qt's data member 'QQuick3DTextureData *
      QQuickGraphsItem::Volume::textureData'.
      """
      #  reads the data member QQuick3DTextureData *
      #      QQuickGraphsItem::Volume::textureData
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsItem6Volume11textureData',
      )
      from ..QtQuick3D import QQuick3DTextureData
      return QQuick3DTextureData._cuteAt(address)

    @colorTexture.GET
    def _getColorTexture(self) -> Optional[QQuick3DTexture]:
      """
      Reads Qt's data member 'QQuick3DTexture *
      QQuickGraphsItem::Volume::colorTexture'.
      """
      #  reads the data member QQuick3DTexture *
      #      QQuickGraphsItem::Volume::colorTexture
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsItem6Volume12colorTexture',
      )
      from ..QtQuick3D import QQuick3DTexture
      return QQuick3DTexture._cuteAt(address)

    @colorTextureData.GET
    def _getColorTextureData(self) -> Optional[QQuick3DTextureData]:
      """
      Reads Qt's data member 'QQuick3DTextureData *
      QQuickGraphsItem::Volume::colorTextureData'.
      """
      #  reads the data member QQuick3DTextureData *
      #      QQuickGraphsItem::Volume::colorTextureData
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsItem6Volume16colorTextureData',
      )
      from ..QtQuick3D import QQuick3DTextureData
      return QQuick3DTextureData._cuteAt(address)

    @updateTextureData.GET
    def _getUpdateTextureData(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickGraphsItem::Volume::updateTextureData'.
      """
      #  reads the data member bool
      #      QQuickGraphsItem::Volume::updateTextureData
      return self.uglySide.call(
          'ritual_get_16QQuickGraphsItem6Volume17updateTextureData',
      )

    @updateColorTextureData.GET
    def _getUpdateColorTextureData(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickGraphsItem::Volume::updateColorTextureData'.
      """
      #  reads the data member bool
      #      QQuickGraphsItem::Volume::updateColorTextureData
      return self.uglySide.call(
          'ritual_get_16QQuickGraphsItem6Volume22updateColorTextureData',
      )

    @useHighDefShader.GET
    def _getUseHighDefShader(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickGraphsItem::Volume::useHighDefShader'.
      """
      #  reads the data member bool
      #      QQuickGraphsItem::Volume::useHighDefShader
      return self.uglySide.call(
          'ritual_get_16QQuickGraphsItem6Volume16useHighDefShader',
      )

    @drawSlices.GET
    def _getDrawSlices(self) -> bool:
      """
      Reads Qt's data member 'bool QQuickGraphsItem::Volume::drawSlices'.
      """
      #  reads the data member bool QQuickGraphsItem::Volume::drawSlices
      return self.uglySide.call(
          'ritual_get_16QQuickGraphsItem6Volume10drawSlices',
      )

    @drawSliceFrames.GET
    def _getDrawSliceFrames(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickGraphsItem::Volume::drawSliceFrames'.
      """
      #  reads the data member bool QQuickGraphsItem::Volume::drawSliceFrames
      return self.uglySide.call(
          'ritual_get_16QQuickGraphsItem6Volume15drawSliceFrames',
      )

    @sliceFrameX.GET
    def _getSliceFrameX(self) -> Optional[QQuick3DModel]:
      """
      Reads Qt's data member 'QQuick3DModel *
      QQuickGraphsItem::Volume::sliceFrameX'.
      """
      #  reads the data member QQuick3DModel *
      #      QQuickGraphsItem::Volume::sliceFrameX
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsItem6Volume11sliceFrameX',
      )
      from ..QtQuick3D import QQuick3DModel
      return QQuick3DModel._cuteAt(address)

    @sliceFrameY.GET
    def _getSliceFrameY(self) -> Optional[QQuick3DModel]:
      """
      Reads Qt's data member 'QQuick3DModel *
      QQuickGraphsItem::Volume::sliceFrameY'.
      """
      #  reads the data member QQuick3DModel *
      #      QQuickGraphsItem::Volume::sliceFrameY
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsItem6Volume11sliceFrameY',
      )
      from ..QtQuick3D import QQuick3DModel
      return QQuick3DModel._cuteAt(address)

    @sliceFrameZ.GET
    def _getSliceFrameZ(self) -> Optional[QQuick3DModel]:
      """
      Reads Qt's data member 'QQuick3DModel *
      QQuickGraphsItem::Volume::sliceFrameZ'.
      """
      #  reads the data member QQuick3DModel *
      #      QQuickGraphsItem::Volume::sliceFrameZ
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsItem6Volume11sliceFrameZ',
      )
      from ..QtQuick3D import QQuick3DModel
      return QQuick3DModel._cuteAt(address)

    @sliceFrameTexture.GET
    def _getSliceFrameTexture(self) -> Optional[QQuick3DTexture]:
      """
      Reads Qt's data member 'QQuick3DTexture *
      QQuickGraphsItem::Volume::sliceFrameTexture'.
      """
      #  reads the data member QQuick3DTexture *
      #      QQuickGraphsItem::Volume::sliceFrameTexture
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsItem6Volume17sliceFrameTexture',
      )
      from ..QtQuick3D import QQuick3DTexture
      return QQuick3DTexture._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @model.SET
    def _setModel(self, value: QQuick3DModel) -> None:
      """
      Writes Qt's data member 'QQuick3DModel *
      QQuickGraphsItem::Volume::model'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DModel
      if not isinstance(value, (QQuick3DModel, NoneType)):
        raise TypeException('model', value, QQuick3DModel, NoneType)
      #  writes the data member QQuick3DModel *
      #      QQuickGraphsItem::Volume::model
      self.uglySide.call(
          'ritual_set_16QQuickGraphsItem6Volume5model',
          self._addressOf(value),
      )

    @texture.SET
    def _setTexture(self, value: QQuick3DTexture) -> None:
      """
      Writes Qt's data member 'QQuick3DTexture *
      QQuickGraphsItem::Volume::texture'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DTexture
      if not isinstance(value, (QQuick3DTexture, NoneType)):
        raise TypeException('texture', value, QQuick3DTexture, NoneType)
      #  writes the data member QQuick3DTexture *
      #      QQuickGraphsItem::Volume::texture
      self.uglySide.call(
          'ritual_set_16QQuickGraphsItem6Volume7texture',
          self._addressOf(value),
      )

    @textureData.SET
    def _setTextureData(self, value: QQuick3DTextureData) -> None:
      """
      Writes Qt's data member 'QQuick3DTextureData *
      QQuickGraphsItem::Volume::textureData'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DTextureData
      if not isinstance(value, (QQuick3DTextureData, NoneType)):
        raise TypeException(
            'textureData', value, QQuick3DTextureData, NoneType)
      #  writes the data member QQuick3DTextureData *
      #      QQuickGraphsItem::Volume::textureData
      self.uglySide.call(
          'ritual_set_16QQuickGraphsItem6Volume11textureData',
          self._addressOf(value),
      )

    @colorTexture.SET
    def _setColorTexture(self, value: QQuick3DTexture) -> None:
      """
      Writes Qt's data member 'QQuick3DTexture *
      QQuickGraphsItem::Volume::colorTexture'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DTexture
      if not isinstance(value, (QQuick3DTexture, NoneType)):
        raise TypeException('colorTexture', value, QQuick3DTexture, NoneType)
      #  writes the data member QQuick3DTexture *
      #      QQuickGraphsItem::Volume::colorTexture
      self.uglySide.call(
          'ritual_set_16QQuickGraphsItem6Volume12colorTexture',
          self._addressOf(value),
      )

    @colorTextureData.SET
    def _setColorTextureData(self, value: QQuick3DTextureData) -> None:
      """
      Writes Qt's data member 'QQuick3DTextureData *
      QQuickGraphsItem::Volume::colorTextureData'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DTextureData
      if not isinstance(value, (QQuick3DTextureData, NoneType)):
        raise TypeException(
            'colorTextureData', value, QQuick3DTextureData, NoneType)
      #  writes the data member QQuick3DTextureData *
      #      QQuickGraphsItem::Volume::colorTextureData
      self.uglySide.call(
          'ritual_set_16QQuickGraphsItem6Volume16colorTextureData',
          self._addressOf(value),
      )

    @updateTextureData.SET
    def _setUpdateTextureData(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickGraphsItem::Volume::updateTextureData'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('updateTextureData', value, bool)
      #  writes the data member bool
      #      QQuickGraphsItem::Volume::updateTextureData
      self.uglySide.call(
          'ritual_set_16QQuickGraphsItem6Volume17updateTextureData', value,
      )

    @updateColorTextureData.SET
    def _setUpdateColorTextureData(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickGraphsItem::Volume::updateColorTextureData'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('updateColorTextureData', value, bool)
      #  writes the data member bool
      #      QQuickGraphsItem::Volume::updateColorTextureData
      self.uglySide.call(
          'ritual_set_16QQuickGraphsItem6Volume22updateColorTextureData',
          value,
      )

    @useHighDefShader.SET
    def _setUseHighDefShader(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickGraphsItem::Volume::useHighDefShader'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('useHighDefShader', value, bool)
      #  writes the data member bool
      #      QQuickGraphsItem::Volume::useHighDefShader
      self.uglySide.call(
          'ritual_set_16QQuickGraphsItem6Volume16useHighDefShader', value,
      )

    @drawSlices.SET
    def _setDrawSlices(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QQuickGraphsItem::Volume::drawSlices'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('drawSlices', value, bool)
      #  writes the data member bool QQuickGraphsItem::Volume::drawSlices
      self.uglySide.call(
          'ritual_set_16QQuickGraphsItem6Volume10drawSlices', value,
      )

    @drawSliceFrames.SET
    def _setDrawSliceFrames(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickGraphsItem::Volume::drawSliceFrames'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('drawSliceFrames', value, bool)
      #  writes the data member bool
      #      QQuickGraphsItem::Volume::drawSliceFrames
      self.uglySide.call(
          'ritual_set_16QQuickGraphsItem6Volume15drawSliceFrames', value,
      )

    @sliceFrameX.SET
    def _setSliceFrameX(self, value: QQuick3DModel) -> None:
      """
      Writes Qt's data member 'QQuick3DModel *
      QQuickGraphsItem::Volume::sliceFrameX'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DModel
      if not isinstance(value, (QQuick3DModel, NoneType)):
        raise TypeException('sliceFrameX', value, QQuick3DModel, NoneType)
      #  writes the data member QQuick3DModel *
      #      QQuickGraphsItem::Volume::sliceFrameX
      self.uglySide.call(
          'ritual_set_16QQuickGraphsItem6Volume11sliceFrameX',
          self._addressOf(value),
      )

    @sliceFrameY.SET
    def _setSliceFrameY(self, value: QQuick3DModel) -> None:
      """
      Writes Qt's data member 'QQuick3DModel *
      QQuickGraphsItem::Volume::sliceFrameY'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DModel
      if not isinstance(value, (QQuick3DModel, NoneType)):
        raise TypeException('sliceFrameY', value, QQuick3DModel, NoneType)
      #  writes the data member QQuick3DModel *
      #      QQuickGraphsItem::Volume::sliceFrameY
      self.uglySide.call(
          'ritual_set_16QQuickGraphsItem6Volume11sliceFrameY',
          self._addressOf(value),
      )

    @sliceFrameZ.SET
    def _setSliceFrameZ(self, value: QQuick3DModel) -> None:
      """
      Writes Qt's data member 'QQuick3DModel *
      QQuickGraphsItem::Volume::sliceFrameZ'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DModel
      if not isinstance(value, (QQuick3DModel, NoneType)):
        raise TypeException('sliceFrameZ', value, QQuick3DModel, NoneType)
      #  writes the data member QQuick3DModel *
      #      QQuickGraphsItem::Volume::sliceFrameZ
      self.uglySide.call(
          'ritual_set_16QQuickGraphsItem6Volume11sliceFrameZ',
          self._addressOf(value),
      )

    @sliceFrameTexture.SET
    def _setSliceFrameTexture(self, value: QQuick3DTexture) -> None:
      """
      Writes Qt's data member 'QQuick3DTexture *
      QQuickGraphsItem::Volume::sliceFrameTexture'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DTexture
      if not isinstance(value, (QQuick3DTexture, NoneType)):
        raise TypeException(
            'sliceFrameTexture', value, QQuick3DTexture, NoneType)
      #  writes the data member QQuick3DTexture *
      #      QQuickGraphsItem::Volume::sliceFrameTexture
      self.uglySide.call(
          'ritual_set_16QQuickGraphsItem6Volume17sliceFrameTexture',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Volume:
      """
      Gives a new QQuickGraphsItem::Volume made by Qt's copy constructor: a
      C++ QQuickGraphsItem::Volume of its own, which Python owns, holding
      what this one holds.
      """
      return QQuickGraphsItem.Volume(self)

    def __deepcopy__(self, memo: dict) -> Volume:
      """As '__copy__': C++ copies a QQuickGraphsItem::Volume whole."""
      return QQuickGraphsItem.Volume(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QQuickGraphsItem::Volume::Volume()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphsitem-volume.html#Volume
      """
      #  QQuickGraphsItem::Volume::Volume()
      self._noteCreation(QQuickGraphsItem.Volume, lambda: Rituals.callFrom(
          'QtGraphs', 'ritual_ZN16QQuickGraphsItem6VolumeC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QQuickGraphsItem.Volume) -> None:
      """
      Notes what was given, for Qt's 'QQuickGraphsItem::Volume::Volume(const
      QQuickGraphsItem::Volume &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphsitem-volume.html#Volume

      Parameters
      ----------

      other : QQuickGraphsItem.Volume
        Passed on as a value: Qt reads the C++ QQuickGraphsItem::Volume,
        which stays Python's own.
      """
      #  QQuickGraphsItem::Volume::Volume(const QQuickGraphsItem::Volume
      #      &other)
      self._noteCreation(QQuickGraphsItem.Volume, lambda: Rituals.callFrom(
          'QtGraphs', 'ritual_ZN16QQuickGraphsItem6VolumeC1ERKS0_',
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
    Calls Qt's 'QString QQuickGraphsItem::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#tr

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
    #  QString QQuickGraphsItem::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtGraphs', 'ritual_ZN16QQuickGraphsItem2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(int, QCustom3DItem)
  @overload(int, NoneType)
  @overload(NoneType, QCustom3DItem)
  @overload(NoneType, NoneType)
  def appendCustomItemFunc(
      list: Optional[int],
      item: Optional[QCustom3DItem],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::appendCustomItemFunc(QQmlListProperty<QCustom3DItem>
    *list, QCustom3DItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#appendCustomItemFunc

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QCustom3DItem>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    item : Optional[QCustom3DItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::appendCustomItemFunc(
    #      QQmlListProperty<QCustom3DItem> *list, QCustom3DItem *item)
    Rituals.callFrom(
        'QtGraphs',
        'ritual_ZN16QQuickGraphsItem20appendCustomItemFuncEP16QQmlListPrope'
        'rtyI13QCustom3DItemEPS1_',
        list, CuteMixin._addressOf(item),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def countCustomItemFunc(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQuickGraphsItem::countCustomItemFunc(QQmlListProperty<QCustom3DItem>
    *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#countCustomItemFunc

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QCustom3DItem>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  qsizetype QQuickGraphsItem::countCustomItemFunc(
    #      QQmlListProperty<QCustom3DItem> *list)
    return Rituals.callFrom(
        'QtGraphs',
        'ritual_ZN16QQuickGraphsItem19countCustomItemFuncEP16QQmlListProper'
        'tyI13QCustom3DItemE',
        list,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def atCustomItemFunc(
      list: Optional[int],
      index: int,
  ) -> Optional[QCustom3DItem]:
    """
    Calls Qt's 'QCustom3DItem
    *QQuickGraphsItem::atCustomItemFunc(QQmlListProperty<QCustom3DItem>
    *list, qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#atCustomItemFunc

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QCustom3DItem>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QCustom3DItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCustom3DItem *QQuickGraphsItem::atCustomItemFunc(
    #      QQmlListProperty<QCustom3DItem> *list, qsizetype index)
    address = Rituals.callFrom(
        'QtGraphs',
        'ritual_ZN16QQuickGraphsItem16atCustomItemFuncEP16QQmlListPropertyI'
        '13QCustom3DItemEx',
        list, index,
    )
    from . import QCustom3DItem
    return QCustom3DItem._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def clearCustomItemFunc(list: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::clearCustomItemFunc(QQmlListProperty<QCustom3DItem>
    *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#clearCustomItemFunc

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QCustom3DItem>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQuickGraphsItem::clearCustomItemFunc(
    #      QQmlListProperty<QCustom3DItem> *list)
    Rituals.callFrom(
        'QtGraphs',
        'ritual_ZN16QQuickGraphsItem19clearCustomItemFuncEP16QQmlListProper'
        'tyI13QCustom3DItemE',
        list,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickGraphsItem'
  #  The signals Qt declares in QQuickGraphsItem, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'selectionModeChanged', 'shadowQualityChanged',
      'shadowsSupportedChanged', 'msaaSamplesChanged', 'themeChanged',
      'renderingModeChanged', 'transparencyTechniqueChanged',
      'measureFpsChanged', 'currentFpsChanged', 'selectedElementChanged',
      'orthoProjectionChanged', 'aspectRatioChanged',
      'optimizationHintChanged', 'polarChanged', 'labelMarginChanged',
      'radialLabelOffsetChanged', 'horizontalAspectRatioChanged',
      'localeChanged', 'queriedGraphPositionChanged', 'marginChanged',
      'cutoffMarginChanged', 'cameraPresetChanged', 'cameraXRotationChanged',
      'cameraYRotationChanged', 'cameraZoomLevelChanged',
      'cameraTargetPositionChanged', 'minCameraZoomLevelChanged',
      'maxCameraZoomLevelChanged', 'minCameraXRotationChanged',
      'minCameraYRotationChanged', 'maxCameraXRotationChanged',
      'maxCameraYRotationChanged', 'wrapCameraXRotationChanged',
      'wrapCameraYRotationChanged', 'needRender', 'themeTypeChanged',
      'axisXChanged', 'axisYChanged', 'axisZChanged', 'activeThemeChanged',
      'tapped', 'doubleTapped', 'longPressed', 'dragged', 'wheel', 'pinch',
      'mouseMove', 'zoomEnabledChanged', 'zoomAtTargetEnabledChanged',
      'rotationEnabledChanged', 'panEnabledChanged', 'dragModeChanged',
      'selectionEnabledChanged', 'ambientLightStrengthChanged',
      'lightStrengthChanged', 'shadowStrengthChanged', 'lightColorChanged',
      'gridLineTypeChanged',
  )

  #  A C++ QQuickGraphsItem Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickGraphsItem'

  #  The functions Qt calls itself that QQuickGraphsItem is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'handleAxisTitleChangedBySender': (
          ('_ZN16QQuickGraphsItem30handleAxisTitleChangedBySenderEP7QObject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisLabelsChangedBySender': (
          ('_ZN16QQuickGraphsItem31handleAxisLabelsChangedBySenderEP7QObjec'
           't',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisRangeChangedBySender': (
          ('_ZN16QQuickGraphsItem30handleAxisRangeChangedBySenderEP7QObject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisSegmentCountChangedBySender': (
          ('_ZN16QQuickGraphsItem37handleAxisSegmentCountChangedBySenderEP7'
           'QObject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisSubSegmentCountChangedBySender': (
          ('_ZN16QQuickGraphsItem40handleAxisSubSegmentCountChangedBySender'
           'EP7QObject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisAutoAdjustRangeChangedInOrientation': (
          ('_ZN16QQuickGraphsItem45handleAxisAutoAdjustRangeChangedInOrient'
           'ationEN15QAbstract3DAxis15AxisOrientationEb',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtGraphs:QAbstract3DAxis.AxisOrientation'),
               ('bool', 'number', ''),
           )),
      ),
      'handleAxisLabelFormatChangedBySender': (
          ('_ZN16QQuickGraphsItem36handleAxisLabelFormatChangedBySenderEP7Q'
           'Object',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisReversedChangedBySender': (
          ('_ZN16QQuickGraphsItem33handleAxisReversedChangedBySenderEP7QObj'
           'ect',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisFormatterDirtyBySender': (
          ('_ZN16QQuickGraphsItem32handleAxisFormatterDirtyBySenderEP7QObje'
           'ct',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisLabelAutoRotationChangedBySender': (
          ('_ZN16QQuickGraphsItem42handleAxisLabelAutoRotationChangedBySend'
           'erEP7QObject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisScaleLabelsByCountChangedBySender': (
          ('_ZN16QQuickGraphsItem43handleAxisScaleLabelsByCountChangedBySen'
           'derEP7QObject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisLabelSizeChangedBySender': (
          ('_ZN16QQuickGraphsItem34handleAxisLabelSizeChangedBySenderEP7QOb'
           'ject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisTitleVisibilityChangedBySender': (
          ('_ZN16QQuickGraphsItem40handleAxisTitleVisibilityChangedBySender'
           'EP7QObject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisLabelVisibilityChangedBySender': (
          ('_ZN16QQuickGraphsItem40handleAxisLabelVisibilityChangedBySender'
           'EP7QObject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisTitleFixedChangedBySender': (
          ('_ZN16QQuickGraphsItem35handleAxisTitleFixedChangedBySenderEP7QO'
           'bject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisTitleOffsetChangedBySender': (
          ('_ZN16QQuickGraphsItem36handleAxisTitleOffsetChangedBySenderEP7Q'
           'Object',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleSeriesVisibilityChangedBySender': (
          ('_ZN16QQuickGraphsItem37handleSeriesVisibilityChangedBySenderEP7'
           'QObject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleLightingModeChanged': (
          ('_ZN16QQuickGraphsItem25handleLightingModeChangedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'adjustAxisRanges': (
          ('_ZN16QQuickGraphsItem16adjustAxisRangesEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'handleMultiAxisChanged': (
          ('_ZN16QQuickGraphsItem22handleMultiAxisChangedEP15QAbstract3DAxi'
           's',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGraphs:QAbstract3DAxis'),
           )),
      ),
      'addSeriesInternal': (
          ('_ZN16QQuickGraphsItem17addSeriesInternalEP17QAbstract3DSeries',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGraphs:QAbstract3DSeries'),
           )),
      ),
      'removeSeriesInternal': (
          ('_ZN16QQuickGraphsItem20removeSeriesInternalEP17QAbstract3DSerie'
           's',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGraphs:QAbstract3DSeries'),
           )),
      ),
      'addAxis': (
          ('_ZN16QQuickGraphsItem7addAxisEP15QAbstract3DAxis',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGraphs:QAbstract3DAxis'),
           )),
      ),
      'releaseAxis': (
          ('_ZN16QQuickGraphsItem11releaseAxisEP15QAbstract3DAxis',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGraphs:QAbstract3DAxis'),
           )),
      ),
      'axes': (
          ('_ZNK16QQuickGraphsItem4axesEv',
           ('address', 'list', 'QList|QtGraphs:QAbstract3DAxis'),
           ()),
      ),
      'setRenderingMode': (
          ('_ZN16QQuickGraphsItem16setRenderingModeEN10QtGraphs3D13Renderin'
           'gModeE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtGraphs:QtGraphs3D.RenderingMode'),
           )),
      ),
      'renderingMode': (
          ('_ZNK16QQuickGraphsItem13renderingModeEv',
           ('int', 'enum', 'QtGraphs:QtGraphs3D.RenderingMode'),
           ()),
      ),
      'setTransparencyTechnique': (
          ('_ZN16QQuickGraphsItem24setTransparencyTechniqueEN10QtGraphs3D21'
           'TransparencyTechniqueE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtGraphs:QtGraphs3D.TransparencyTechnique'),
           )),
      ),
      'transparencyTechnique': (
          ('_ZNK16QQuickGraphsItem21transparencyTechniqueEv',
           ('int', 'enum', 'QtGraphs:QtGraphs3D.TransparencyTechnique'),
           ()),
      ),
      'setSelectionMode': (
          ('_ZN16QQuickGraphsItem16setSelectionModeE6QFlagsIN10QtGraphs3D13'
           'SelectionFlagEE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'flags', 'QtGraphs:QtGraphs3D.SelectionFlag'),
           )),
      ),
      'selectionMode': (
          ('_ZNK16QQuickGraphsItem13selectionModeEv',
           ('int', 'flags', 'QtGraphs:QtGraphs3D.SelectionFlag'),
           ()),
      ),
      'setShadowQuality': (
          ('_ZN16QQuickGraphsItem16setShadowQualityEN10QtGraphs3D13ShadowQu'
           'alityE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtGraphs:QtGraphs3D.ShadowQuality'),
           )),
      ),
      'shadowQuality': (
          ('_ZNK16QQuickGraphsItem13shadowQualityEv',
           ('int', 'enum', 'QtGraphs:QtGraphs3D.ShadowQuality'),
           ()),
      ),
      'selectedElement': (
          ('_ZNK16QQuickGraphsItem15selectedElementEv',
           ('int', 'enum', 'QtGraphs:QtGraphs3D.ElementType'),
           ()),
      ),
      'setMsaaSamples': (
          ('_ZN16QQuickGraphsItem14setMsaaSamplesEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'msaaSamples': (
          ('_ZNK16QQuickGraphsItem11msaaSamplesEv',
           ('int', 'number', ''),
           ()),
      ),
      'hasSeries': (
          ('_ZN16QQuickGraphsItem9hasSeriesEP17QAbstract3DSeries',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtGraphs:QAbstract3DSeries'),
           )),
      ),
      'clearSelection': (
          ('_ZN16QQuickGraphsItem14clearSelectionEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'addCustomItem': (
          ('_ZN16QQuickGraphsItem13addCustomItemEP13QCustom3DItem',
           ('long long', 'number', ''),
           (
               ('address', 'address', 'QtGraphs:QCustom3DItem'),
           )),
      ),
      'removeCustomItems': (
          ('_ZN16QQuickGraphsItem17removeCustomItemsEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'removeCustomItem': (
          ('_ZN16QQuickGraphsItem16removeCustomItemEP13QCustom3DItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGraphs:QCustom3DItem'),
           )),
      ),
      'removeCustomItemAt': (
          ('_ZN16QQuickGraphsItem18removeCustomItemAtE9QVector3D',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QVector3D'),
           )),
      ),
      'releaseCustomItem': (
          ('_ZN16QQuickGraphsItem17releaseCustomItemEP13QCustom3DItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGraphs:QCustom3DItem'),
           )),
      ),
      'selectedLabelIndex': (
          ('_ZNK16QQuickGraphsItem18selectedLabelIndexEv',
           ('int', 'number', ''),
           ()),
      ),
      'selectedAxis': (
          ('_ZNK16QQuickGraphsItem12selectedAxisEv',
           ('address', 'address', 'QtGraphs:QAbstract3DAxis'),
           ()),
      ),
      'selectedCustomItemIndex': (
          ('_ZNK16QQuickGraphsItem23selectedCustomItemIndexEv',
           ('long long', 'number', ''),
           ()),
      ),
      'selectedCustomItem': (
          ('_ZNK16QQuickGraphsItem18selectedCustomItemEv',
           ('address', 'address', 'QtGraphs:QCustom3DItem'),
           ()),
      ),
      'updateSelectionMode': (
          ('_ZN16QQuickGraphsItem19updateSelectionModeE6QFlagsIN10QtGraphs3'
           'D13SelectionFlagEE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'flags', 'QtGraphs:QtGraphs3D.SelectionFlag'),
           )),
      ),
      'doPicking': (
          ('_ZN16QQuickGraphsItem9doPickingE7QPointF',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QPointF'),
           )),
      ),
      'doRayPicking': (
          ('_ZN16QQuickGraphsItem12doRayPickingE9QVector3DS0_',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtGui:QVector3D'),
               ('address', 'value', 'QtGui:QVector3D'),
           )),
      ),
      'handleAxisXChanged': (
          ('_ZN16QQuickGraphsItem18handleAxisXChangedEP15QAbstract3DAxis',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGraphs:QAbstract3DAxis'),
           )),
      ),
      'handleAxisYChanged': (
          ('_ZN16QQuickGraphsItem18handleAxisYChangedEP15QAbstract3DAxis',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGraphs:QAbstract3DAxis'),
           )),
      ),
      'handleAxisZChanged': (
          ('_ZN16QQuickGraphsItem18handleAxisZChangedEP15QAbstract3DAxis',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGraphs:QAbstract3DAxis'),
           )),
      ),
      'handleItemLabelVisibleChangedBySender': (
          ('_ZN16QQuickGraphsItem37handleItemLabelVisibleChangedBySenderEbP'
           '7QObject',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleWindowChanged': (
          ('_ZN16QQuickGraphsItem19handleWindowChangedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'updateWindowParameters': (
          ('_ZN16QQuickGraphsItem22updateWindowParametersEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'handleSelectionModeChange': (
          ('_ZN16QQuickGraphsItem25handleSelectionModeChangeE6QFlagsIN10QtG'
           'raphs3D13SelectionFlagEE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'flags', 'QtGraphs:QtGraphs3D.SelectionFlag'),
           )),
      ),
      'handleShadowQualityChange': (
          ('_ZN16QQuickGraphsItem25handleShadowQualityChangeEN10QtGraphs3D1'
           '3ShadowQualityE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtGraphs:QtGraphs3D.ShadowQuality'),
           )),
      ),
      'handleSelectedElementChange': (
          ('_ZN16QQuickGraphsItem27handleSelectedElementChangeEN10QtGraphs3'
           'D11ElementTypeE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtGraphs:QtGraphs3D.ElementType'),
           )),
      ),
      'handleOptimizationHintChange': (
          ('_ZN16QQuickGraphsItem28handleOptimizationHintChangeEN10QtGraphs'
           '3D16OptimizationHintE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtGraphs:QtGraphs3D.OptimizationHint'),
           )),
      ),
      'handleThemeTypeChange': (
          ('_ZN16QQuickGraphsItem21handleThemeTypeChangeEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'handleParentWidthChange': (
          ('_ZN16QQuickGraphsItem23handleParentWidthChangeEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'handleParentHeightChange': (
          ('_ZN16QQuickGraphsItem24handleParentHeightChangeEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'createSliceView': (
          ('_ZN16QQuickGraphsItem15createSliceViewEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'calculateSceneScalingFactors': (
          ('_ZN16QQuickGraphsItem28calculateSceneScalingFactorsEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'calculateCategoryLabelPosition': (
          ('_ZN16QQuickGraphsItem30calculateCategoryLabelPositionEP15QAbstr'
           'act3DAxis9QVector3Di',
           ('address', 'value', 'QtGui:QVector3D'),
           (
               ('address', 'address', 'QtGraphs:QAbstract3DAxis'),
               ('address', 'value', 'QtGui:QVector3D'),
               ('int', 'number', ''),
           )),
      ),
      'calculateCategoryGridLinePosition': (
          ('_ZN16QQuickGraphsItem33calculateCategoryGridLinePositionEP15QAb'
           'stract3DAxisi',
           ('float', 'number', ''),
           (
               ('address', 'address', 'QtGraphs:QAbstract3DAxis'),
               ('int', 'number', ''),
           )),
      ),
      'updateShadowQuality': (
          ('_ZN16QQuickGraphsItem19updateShadowQualityEN10QtGraphs3D13Shado'
           'wQualityE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtGraphs:QtGraphs3D.ShadowQuality'),
           )),
      ),
      'updateSliceItemLabel': (
          ('_ZN16QQuickGraphsItem20updateSliceItemLabelERK7QString9QVector3'
           'D',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('address', 'value', 'QtGui:QVector3D'),
           )),
      ),
      'synchData': (
          ('_ZN16QQuickGraphsItem9synchDataEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'updateGraph': (
          ('_ZN16QQuickGraphsItem11updateGraphEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'toggleSliceGraph': (
          ('_ZN16QQuickGraphsItem16toggleSliceGraphEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'updateAxisRange': (
          ('_ZN16QQuickGraphsItem15updateAxisRangeEff',
           ('nothing', 'nothing', ''),
           (
               ('float', 'number', ''),
               ('float', 'number', ''),
           )),
      ),
      'updateAxisReversed': (
          ('_ZN16QQuickGraphsItem18updateAxisReversedEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'updateSingleHighlightColor': (
          ('_ZN16QQuickGraphsItem26updateSingleHighlightColorEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'updateLightStrength': (
          ('_ZN16QQuickGraphsItem19updateLightStrengthEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'handleLabelCountChanged': (
          ('_ZN16QQuickGraphsItem23handleLabelCountChangedEP16QQuick3DRepea'
           'ter6QColor',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick3D:QQuick3DRepeater'),
               ('address', 'value', 'QtGui:QColor'),
           )),
      ),
      'getSeriesMultiAxis': (
          ('_ZN16QQuickGraphsItem18getSeriesMultiAxisEP17QAbstract3DSeriesN'
           '15QAbstract3DAxis15AxisOrientationE',
           ('address', 'address', 'QtGraphs:QAbstract3DAxis'),
           (
               ('address', 'address', 'QtGraphs:QAbstract3DSeries'),
               ('int', 'enum', 'QtGraphs:QAbstract3DAxis.AxisOrientation'),
           )),
      ),
      'createDefaultAxis': (
          ('_ZN16QQuickGraphsItem17createDefaultAxisEN15QAbstract3DAxis15Ax'
           'isOrientationE',
           ('address', 'address', 'QtGraphs:QAbstract3DAxis'),
           (
               ('int', 'enum', 'QtGraphs:QAbstract3DAxis.AxisOrientation'),
           )),
      ),
      'startRecordingRemovesAndInserts': (
          ('_ZN16QQuickGraphsItem31startRecordingRemovesAndInsertsEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickGraphsItem, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_targetVisualizer = Field()
  m_graphType = Field()
  m_scene = Field()
  m_axisX = Field()
  m_axisY = Field()
  m_axisZ = Field()
  m_axes = Field()
  m_isDataDirty = Field()
  m_isCustomDataDirty = Field()
  m_isCustomItemDirty = Field()
  m_isSeriesVisualsDirty = Field()
  m_renderPending = Field()
  m_graphInitialized = Field()
  m_isPolar = Field()
  m_radialLabelOffset = Field()
  m_polarRadius = Field()
  m_userRotationRange = Field()
  m_seriesList = Field()
  m_changedSeriesList = Field()
  m_customItems = Field()
  m_clickedType = Field()
  m_selectedLabelIndex = Field()
  m_selectedCustomItemIndex = Field()
  m_margin = Field()
  m_cutoffMargin = Field()
  m_qml = Field()
  m_customView = Field()
  m_parentNode = Field()
  angularLineOffset = Field()
  rotationOffset = Field()
  m_gridGeometryModel = Field()
  m_subgridGeometryModel = Field()
  m_sliceGridGeometryModel = Field()
  m_changeTracker = Field()
  m_selectionMode = Field()
  m_shadowQuality = Field()
  m_useOrthoProjection = Field()
  m_aspectRatio = Field()
  m_horizontalAspectRatio = Field()
  m_optimizationHint = Field()
  m_locale = Field()
  m_queriedGraphPosition = Field()
  m_graphPositionQueryPending = Field()
  m_graphNode = Field()
  m_background = Field()
  m_backgroundBB = Field()
  m_backgroundScale = Field()
  m_backgroundRotation = Field()
  m_repeaterX = Field()
  m_repeaterY = Field()
  m_repeaterZ = Field()
  m_titleLabelX = Field()
  m_titleLabelY = Field()
  m_titleLabelZ = Field()
  m_multiAxesX = Field()
  m_multiAxesY = Field()
  m_multiAxesZ = Field()
  m_itemLabel = Field()
  m_sliceItemLabel = Field()
  m_sliceView = Field()
  m_sliceHorizontalLabelRepeater = Field()
  m_sliceVerticalLabelRepeater = Field()
  m_sliceHorizontalTitleLabel = Field()
  m_sliceVerticalTitleLabel = Field()
  m_cameraTarget = Field()
  m_light = Field()
  m_pCamera = Field()
  m_oCamera = Field()
  m_cachedGeometry = Field()
  m_renderMode = Field()
  m_transparencyTechnique = Field()
  m_samples = Field()
  m_windowSamples = Field()
  m_initialisedSize = Field()
  m_runningInDesigner = Field()
  m_xFlipped = Field()
  m_yFlipped = Field()
  m_zFlipped = Field()
  m_flipScales = Field()
  m_horizontalFlipFactor = Field()
  m_isFloorGridInRange = Field()
  m_hasVerticalSegmentLine = Field()
  m_scaleWithBackground = Field()
  m_backgroundScaleMargin = Field()
  m_rot = Field()
  m_scale = Field()
  m_translate = Field()
  m_labelScale = Field()
  m_gridOffset = Field()
  m_lineWidthScaleFactor = Field()
  m_lineLengthScaleFactor = Field()
  m_labelMargin = Field()
  m_itemSelected = Field()
  m_sliceEnabled = Field()
  m_sliceActivatedChanged = Field()
  m_primarySubView = Field()
  m_secondarySubView = Field()
  m_gridUpdated = Field()
  m_gridLineType = Field()
  m_gridLineTypeDirty = Field()
  m_validVolumeSlice = Field()
  m_labelPosition = Field()
  m_fontScaled = Field()
  m_labelsNeedupdate = Field()
  m_initialZoomLevel = Field()
  m_sliceUseOrthoProjection = Field()
  m_graphWindowList = Field()
  m_pendingCustomItemList = Field()
  m_currentFps = Field()
  m_measureFps = Field()
  m_activePreset = Field()
  m_xRotation = Field()
  m_yRotation = Field()
  m_minXRotation = Field()
  m_maxXRotation = Field()
  m_minYRotation = Field()
  m_maxYRotation = Field()
  m_wrapXRotation = Field()
  m_wrapYRotation = Field()
  m_zoomLevel = Field()
  m_minZoomLevel = Field()
  m_maxZoomLevel = Field()
  m_lightColor = Field()
  m_ambientLightStrength = Field()
  m_lightStrength = Field()
  m_shadowStrength = Field()
  m_lightColorDirty = Field()
  m_ambientLightStrengthDirty = Field()
  m_lightStrengthDirty = Field()
  m_shadowStrengthDirty = Field()
  m_gridUpdate = Field()
  m_requestedTarget = Field()
  m_inputHandler = Field()
  m_themes = Field()
  m_activeTheme = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_targetVisualizer.GET
  def _getM_targetVisualizer(self) -> Optional[QQuick3DModel]:
    """
    Reads Qt's data member 'QQuick3DModel *
    QQuickGraphsItem::m_targetVisualizer'.
    """
    #  reads the data member QQuick3DModel *
    #      QQuickGraphsItem::m_targetVisualizer
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem18m_targetVisualizer',
    )
    from ..QtQuick3D import QQuick3DModel
    return QQuick3DModel._cuteAt(address)

  @m_graphType.GET
  def _getM_graphType(self) -> QAbstract3DSeries.SeriesType:
    """
    Reads Qt's data member 'QAbstract3DSeries::SeriesType
    QQuickGraphsItem::m_graphType'.
    """
    #  reads the data member QAbstract3DSeries::SeriesType
    #      QQuickGraphsItem::m_graphType
    return QAbstract3DSeries.SeriesType(self.uglySide.call(
        'ritual_get_16QQuickGraphsItem11m_graphType',
    ))

  @m_scene.GET
  def _getM_scene(self) -> Optional[Q3DScene]:
    """
    Reads Qt's data member 'Q3DScene * QQuickGraphsItem::m_scene'.
    """
    #  reads the data member Q3DScene * QQuickGraphsItem::m_scene
    address = self.uglySide.call('ritual_get_16QQuickGraphsItem7m_scene')
    from . import Q3DScene
    return Q3DScene._cuteAt(address)

  @m_axisX.GET
  def _getM_axisX(self) -> Optional[QAbstract3DAxis]:
    """
    Reads Qt's data member 'QAbstract3DAxis * QQuickGraphsItem::m_axisX'.
    """
    #  reads the data member QAbstract3DAxis * QQuickGraphsItem::m_axisX
    address = self.uglySide.call('ritual_get_16QQuickGraphsItem7m_axisX')
    return QAbstract3DAxis._cuteAt(address)

  @m_axisY.GET
  def _getM_axisY(self) -> Optional[QAbstract3DAxis]:
    """
    Reads Qt's data member 'QAbstract3DAxis * QQuickGraphsItem::m_axisY'.
    """
    #  reads the data member QAbstract3DAxis * QQuickGraphsItem::m_axisY
    address = self.uglySide.call('ritual_get_16QQuickGraphsItem7m_axisY')
    return QAbstract3DAxis._cuteAt(address)

  @m_axisZ.GET
  def _getM_axisZ(self) -> Optional[QAbstract3DAxis]:
    """
    Reads Qt's data member 'QAbstract3DAxis * QQuickGraphsItem::m_axisZ'.
    """
    #  reads the data member QAbstract3DAxis * QQuickGraphsItem::m_axisZ
    address = self.uglySide.call('ritual_get_16QQuickGraphsItem7m_axisZ')
    return QAbstract3DAxis._cuteAt(address)

  @m_axes.GET
  def _getM_axes(self) -> QList[QAbstract3DAxis]:
    """
    Reads Qt's data member 'QList<QAbstract3DAxis *>
    QQuickGraphsItem::m_axes' in place: what it gives stands for the member
    itself, and a change made through it changes this QQuickGraphsItem. It
    keeps this object alive while it is held.
    """
    #  reads the data member QList<QAbstract3DAxis *>
    #      QQuickGraphsItem::m_axes
    address = self.uglySide.call('ritual_get_16QQuickGraphsItem6m_axes')
    return QList[QAbstract3DAxis]._cuteInside(address, self)

  @m_isDataDirty.GET
  def _getM_isDataDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_isDataDirty'.
    """
    #  reads the data member bool QQuickGraphsItem::m_isDataDirty
    return self.uglySide.call('ritual_get_16QQuickGraphsItem13m_isDataDirty')

  @m_isCustomDataDirty.GET
  def _getM_isCustomDataDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_isCustomDataDirty'.
    """
    #  reads the data member bool QQuickGraphsItem::m_isCustomDataDirty
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem19m_isCustomDataDirty',
    )

  @m_isCustomItemDirty.GET
  def _getM_isCustomItemDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_isCustomItemDirty'.
    """
    #  reads the data member bool QQuickGraphsItem::m_isCustomItemDirty
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem19m_isCustomItemDirty',
    )

  @m_isSeriesVisualsDirty.GET
  def _getM_isSeriesVisualsDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_isSeriesVisualsDirty'.
    """
    #  reads the data member bool QQuickGraphsItem::m_isSeriesVisualsDirty
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem22m_isSeriesVisualsDirty',
    )

  @m_renderPending.GET
  def _getM_renderPending(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_renderPending'.
    """
    #  reads the data member bool QQuickGraphsItem::m_renderPending
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem15m_renderPending',
    )

  @m_graphInitialized.GET
  def _getM_graphInitialized(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_graphInitialized'.
    """
    #  reads the data member bool QQuickGraphsItem::m_graphInitialized
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem18m_graphInitialized',
    )

  @m_isPolar.GET
  def _getM_isPolar(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_isPolar'.
    """
    #  reads the data member bool QQuickGraphsItem::m_isPolar
    return self.uglySide.call('ritual_get_16QQuickGraphsItem9m_isPolar')

  @m_radialLabelOffset.GET
  def _getM_radialLabelOffset(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsItem::m_radialLabelOffset'.
    """
    #  reads the data member float QQuickGraphsItem::m_radialLabelOffset
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem19m_radialLabelOffset',
    )

  @m_polarRadius.GET
  def _getM_polarRadius(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsItem::m_polarRadius'.
    """
    #  reads the data member float QQuickGraphsItem::m_polarRadius
    return self.uglySide.call('ritual_get_16QQuickGraphsItem13m_polarRadius')

  @m_userRotationRange.GET
  def _getM_userRotationRange(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_userRotationRange'.
    """
    #  reads the data member bool QQuickGraphsItem::m_userRotationRange
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem19m_userRotationRange',
    )

  @m_seriesList.GET
  def _getM_seriesList(self) -> QList[QAbstract3DSeries]:
    """
    Reads Qt's data member 'QList<QAbstract3DSeries *>
    QQuickGraphsItem::m_seriesList' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickGraphsItem. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAbstract3DSeries *>
    #      QQuickGraphsItem::m_seriesList
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem12m_seriesList',
    )
    return QList[QAbstract3DSeries]._cuteInside(address, self)

  @m_changedSeriesList.GET
  def _getM_changedSeriesList(self) -> QList[QAbstract3DSeries]:
    """
    Reads Qt's data member 'QList<QAbstract3DSeries *>
    QQuickGraphsItem::m_changedSeriesList' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickGraphsItem. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAbstract3DSeries *>
    #      QQuickGraphsItem::m_changedSeriesList
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem19m_changedSeriesList',
    )
    return QList[QAbstract3DSeries]._cuteInside(address, self)

  @m_customItems.GET
  def _getM_customItems(self) -> QList[QCustom3DItem]:
    """
    Reads Qt's data member 'QList<QCustom3DItem *>
    QQuickGraphsItem::m_customItems' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickGraphsItem. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QCustom3DItem *>
    #      QQuickGraphsItem::m_customItems
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem13m_customItems',
    )
    from . import QCustom3DItem
    return QList[QCustom3DItem]._cuteInside(address, self)

  @m_clickedType.GET
  def _getM_clickedType(self) -> QtGraphs3D.ElementType:
    """
    Reads Qt's data member 'QtGraphs3D::ElementType
    QQuickGraphsItem::m_clickedType'.
    """
    #  reads the data member QtGraphs3D::ElementType
    #      QQuickGraphsItem::m_clickedType
    return QtGraphs3D.ElementType(self.uglySide.call(
        'ritual_get_16QQuickGraphsItem13m_clickedType',
    ))

  @m_selectedLabelIndex.GET
  def _getM_selectedLabelIndex(self) -> int:
    """
    Reads Qt's data member 'int QQuickGraphsItem::m_selectedLabelIndex'.
    """
    #  reads the data member int QQuickGraphsItem::m_selectedLabelIndex
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem20m_selectedLabelIndex',
    )

  @m_selectedCustomItemIndex.GET
  def _getM_selectedCustomItemIndex(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    QQuickGraphsItem::m_selectedCustomItemIndex'.
    """
    #  reads the data member qsizetype
    #      QQuickGraphsItem::m_selectedCustomItemIndex
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem25m_selectedCustomItemIndex',
    )

  @m_margin.GET
  def _getM_margin(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickGraphsItem::m_margin'.
    """
    #  reads the data member qreal QQuickGraphsItem::m_margin
    return self.uglySide.call('ritual_get_16QQuickGraphsItem8m_margin')

  @m_cutoffMargin.GET
  def _getM_cutoffMargin(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickGraphsItem::m_cutoffMargin'.
    """
    #  reads the data member qreal QQuickGraphsItem::m_cutoffMargin
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem14m_cutoffMargin',
    )

  @m_qml.GET
  def _getM_qml(self) -> Optional[QQuickGraphsItem]:
    """
    Reads Qt's data member 'QQuickGraphsItem * QQuickGraphsItem::m_qml'.
    """
    #  reads the data member QQuickGraphsItem * QQuickGraphsItem::m_qml
    address = self.uglySide.call('ritual_get_16QQuickGraphsItem5m_qml')
    return QQuickGraphsItem._cuteAt(address)

  @m_customView.GET
  def _getM_customView(self) -> Optional[QQuick3DViewport]:
    """
    Reads Qt's data member 'QQuick3DViewport *
    QQuickGraphsItem::m_customView'.
    """
    #  reads the data member QQuick3DViewport *
    #      QQuickGraphsItem::m_customView
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem12m_customView',
    )
    from ..QtQuick3D import QQuick3DViewport
    return QQuick3DViewport._cuteAt(address)

  @m_parentNode.GET
  def _getM_parentNode(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode * QQuickGraphsItem::m_parentNode'.
    """
    #  reads the data member QQuick3DNode * QQuickGraphsItem::m_parentNode
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem12m_parentNode',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @angularLineOffset.GET
  def _getAngularLineOffset(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsItem::angularLineOffset'.
    """
    #  reads the data member const float QQuickGraphsItem::angularLineOffset
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem17angularLineOffset',
    )

  @rotationOffset.GET
  def _getRotationOffset(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsItem::rotationOffset'.
    """
    #  reads the data member const float QQuickGraphsItem::rotationOffset
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem14rotationOffset',
    )

  @m_gridGeometryModel.GET
  def _getM_gridGeometryModel(self) -> Optional[QQuick3DModel]:
    """
    Reads Qt's data member 'QQuick3DModel *
    QQuickGraphsItem::m_gridGeometryModel'.
    """
    #  reads the data member QQuick3DModel *
    #      QQuickGraphsItem::m_gridGeometryModel
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem19m_gridGeometryModel',
    )
    from ..QtQuick3D import QQuick3DModel
    return QQuick3DModel._cuteAt(address)

  @m_subgridGeometryModel.GET
  def _getM_subgridGeometryModel(self) -> Optional[QQuick3DModel]:
    """
    Reads Qt's data member 'QQuick3DModel *
    QQuickGraphsItem::m_subgridGeometryModel'.
    """
    #  reads the data member QQuick3DModel *
    #      QQuickGraphsItem::m_subgridGeometryModel
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem22m_subgridGeometryModel',
    )
    from ..QtQuick3D import QQuick3DModel
    return QQuick3DModel._cuteAt(address)

  @m_sliceGridGeometryModel.GET
  def _getM_sliceGridGeometryModel(self) -> Optional[QQuick3DModel]:
    """
    Reads Qt's data member 'QQuick3DModel *
    QQuickGraphsItem::m_sliceGridGeometryModel'.
    """
    #  reads the data member QQuick3DModel *
    #      QQuickGraphsItem::m_sliceGridGeometryModel
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem24m_sliceGridGeometryModel',
    )
    from ..QtQuick3D import QQuick3DModel
    return QQuick3DModel._cuteAt(address)

  @m_changeTracker.GET
  def _getM_changeTracker(self) -> Abstract3DChangeBitField:
    """
    Reads Qt's data member 'Abstract3DChangeBitField
    QQuickGraphsItem::m_changeTracker' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickGraphsItem. It keeps this object alive while it is held.
    """
    #  reads the data member Abstract3DChangeBitField
    #      QQuickGraphsItem::m_changeTracker
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem15m_changeTracker',
    )
    from . import Abstract3DChangeBitField
    return Abstract3DChangeBitField._cuteInside(address, self)

  @m_selectionMode.GET
  def _getM_selectionMode(self) -> QtGraphs3D.SelectionFlags:
    """
    Reads Qt's data member 'QtGraphs3D::SelectionFlags
    QQuickGraphsItem::m_selectionMode'.
    """
    #  reads the data member QtGraphs3D::SelectionFlags
    #      QQuickGraphsItem::m_selectionMode
    return QtGraphs3D.SelectionFlags(self.uglySide.call(
        'ritual_get_16QQuickGraphsItem15m_selectionMode',
    ))

  @m_shadowQuality.GET
  def _getM_shadowQuality(self) -> QtGraphs3D.ShadowQuality:
    """
    Reads Qt's data member 'QtGraphs3D::ShadowQuality
    QQuickGraphsItem::m_shadowQuality'.
    """
    #  reads the data member QtGraphs3D::ShadowQuality
    #      QQuickGraphsItem::m_shadowQuality
    return QtGraphs3D.ShadowQuality(self.uglySide.call(
        'ritual_get_16QQuickGraphsItem15m_shadowQuality',
    ))

  @m_useOrthoProjection.GET
  def _getM_useOrthoProjection(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_useOrthoProjection'.
    """
    #  reads the data member bool QQuickGraphsItem::m_useOrthoProjection
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem20m_useOrthoProjection',
    )

  @m_aspectRatio.GET
  def _getM_aspectRatio(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickGraphsItem::m_aspectRatio'.
    """
    #  reads the data member qreal QQuickGraphsItem::m_aspectRatio
    return self.uglySide.call('ritual_get_16QQuickGraphsItem13m_aspectRatio')

  @m_horizontalAspectRatio.GET
  def _getM_horizontalAspectRatio(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickGraphsItem::m_horizontalAspectRatio'.
    """
    #  reads the data member qreal QQuickGraphsItem::m_horizontalAspectRatio
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem23m_horizontalAspectRatio',
    )

  @m_optimizationHint.GET
  def _getM_optimizationHint(self) -> QtGraphs3D.OptimizationHint:
    """
    Reads Qt's data member 'QtGraphs3D::OptimizationHint
    QQuickGraphsItem::m_optimizationHint'.
    """
    #  reads the data member QtGraphs3D::OptimizationHint
    #      QQuickGraphsItem::m_optimizationHint
    return QtGraphs3D.OptimizationHint(self.uglySide.call(
        'ritual_get_16QQuickGraphsItem18m_optimizationHint',
    ))

  @m_locale.GET
  def _getM_locale(self) -> QLocale:
    """
    Reads Qt's data member 'QLocale QQuickGraphsItem::m_locale' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickGraphsItem. It keeps this object alive while it is
    held.
    """
    #  reads the data member QLocale QQuickGraphsItem::m_locale
    address = self.uglySide.call('ritual_get_16QQuickGraphsItem8m_locale')
    from ..QtCore import QLocale
    return QLocale._cuteInside(address, self)

  @m_queriedGraphPosition.GET
  def _getM_queriedGraphPosition(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QQuickGraphsItem::m_queriedGraphPosition' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickGraphsItem. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      QQuickGraphsItem::m_queriedGraphPosition
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem22m_queriedGraphPosition',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_graphPositionQueryPending.GET
  def _getM_graphPositionQueryPending(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickGraphsItem::m_graphPositionQueryPending'.
    """
    #  reads the data member bool
    #      QQuickGraphsItem::m_graphPositionQueryPending
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem27m_graphPositionQueryPending',
    )

  @m_graphNode.GET
  def _getM_graphNode(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode * QQuickGraphsItem::m_graphNode'.
    """
    #  reads the data member QQuick3DNode * QQuickGraphsItem::m_graphNode
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem11m_graphNode',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @m_background.GET
  def _getM_background(self) -> Optional[QQuick3DModel]:
    """
    Reads Qt's data member 'QQuick3DModel * QQuickGraphsItem::m_background'.
    """
    #  reads the data member QQuick3DModel * QQuickGraphsItem::m_background
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem12m_background',
    )
    from ..QtQuick3D import QQuick3DModel
    return QQuick3DModel._cuteAt(address)

  @m_backgroundBB.GET
  def _getM_backgroundBB(self) -> Optional[QQuick3DModel]:
    """
    Reads Qt's data member 'QQuick3DModel *
    QQuickGraphsItem::m_backgroundBB'.
    """
    #  reads the data member QQuick3DModel * QQuickGraphsItem::m_backgroundBB
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem14m_backgroundBB',
    )
    from ..QtQuick3D import QQuick3DModel
    return QQuick3DModel._cuteAt(address)

  @m_backgroundScale.GET
  def _getM_backgroundScale(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode *
    QQuickGraphsItem::m_backgroundScale'.
    """
    #  reads the data member QQuick3DNode *
    #      QQuickGraphsItem::m_backgroundScale
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem17m_backgroundScale',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @m_backgroundRotation.GET
  def _getM_backgroundRotation(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode *
    QQuickGraphsItem::m_backgroundRotation'.
    """
    #  reads the data member QQuick3DNode *
    #      QQuickGraphsItem::m_backgroundRotation
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem20m_backgroundRotation',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @m_repeaterX.GET
  def _getM_repeaterX(self) -> Optional[QQuick3DRepeater]:
    """
    Reads Qt's data member 'QQuick3DRepeater *
    QQuickGraphsItem::m_repeaterX'.
    """
    #  reads the data member QQuick3DRepeater * QQuickGraphsItem::m_repeaterX
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem11m_repeaterX',
    )
    from ..QtQuick3D import QQuick3DRepeater
    return QQuick3DRepeater._cuteAt(address)

  @m_repeaterY.GET
  def _getM_repeaterY(self) -> Optional[QQuick3DRepeater]:
    """
    Reads Qt's data member 'QQuick3DRepeater *
    QQuickGraphsItem::m_repeaterY'.
    """
    #  reads the data member QQuick3DRepeater * QQuickGraphsItem::m_repeaterY
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem11m_repeaterY',
    )
    from ..QtQuick3D import QQuick3DRepeater
    return QQuick3DRepeater._cuteAt(address)

  @m_repeaterZ.GET
  def _getM_repeaterZ(self) -> Optional[QQuick3DRepeater]:
    """
    Reads Qt's data member 'QQuick3DRepeater *
    QQuickGraphsItem::m_repeaterZ'.
    """
    #  reads the data member QQuick3DRepeater * QQuickGraphsItem::m_repeaterZ
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem11m_repeaterZ',
    )
    from ..QtQuick3D import QQuick3DRepeater
    return QQuick3DRepeater._cuteAt(address)

  @m_titleLabelX.GET
  def _getM_titleLabelX(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode * QQuickGraphsItem::m_titleLabelX'.
    """
    #  reads the data member QQuick3DNode * QQuickGraphsItem::m_titleLabelX
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem13m_titleLabelX',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @m_titleLabelY.GET
  def _getM_titleLabelY(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode * QQuickGraphsItem::m_titleLabelY'.
    """
    #  reads the data member QQuick3DNode * QQuickGraphsItem::m_titleLabelY
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem13m_titleLabelY',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @m_titleLabelZ.GET
  def _getM_titleLabelZ(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode * QQuickGraphsItem::m_titleLabelZ'.
    """
    #  reads the data member QQuick3DNode * QQuickGraphsItem::m_titleLabelZ
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem13m_titleLabelZ',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @m_multiAxesX.GET
  def _getM_multiAxesX(self) -> QList[MultiAxis]:
    """
    Reads Qt's data member 'QList<QQuickGraphsItem::MultiAxis>
    QQuickGraphsItem::m_multiAxesX' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickGraphsItem. It keeps this object alive while it is held.
    """
    #  reads the data member QList<MultiAxis> QQuickGraphsItem::m_multiAxesX
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem12m_multiAxesX',
    )
    return QList[QQuickGraphsItem.MultiAxis]._cuteInside(address, self)

  @m_multiAxesY.GET
  def _getM_multiAxesY(self) -> QList[MultiAxis]:
    """
    Reads Qt's data member 'QList<QQuickGraphsItem::MultiAxis>
    QQuickGraphsItem::m_multiAxesY' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickGraphsItem. It keeps this object alive while it is held.
    """
    #  reads the data member QList<MultiAxis> QQuickGraphsItem::m_multiAxesY
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem12m_multiAxesY',
    )
    return QList[QQuickGraphsItem.MultiAxis]._cuteInside(address, self)

  @m_multiAxesZ.GET
  def _getM_multiAxesZ(self) -> QList[MultiAxis]:
    """
    Reads Qt's data member 'QList<QQuickGraphsItem::MultiAxis>
    QQuickGraphsItem::m_multiAxesZ' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickGraphsItem. It keeps this object alive while it is held.
    """
    #  reads the data member QList<MultiAxis> QQuickGraphsItem::m_multiAxesZ
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem12m_multiAxesZ',
    )
    return QList[QQuickGraphsItem.MultiAxis]._cuteInside(address, self)

  @m_itemLabel.GET
  def _getM_itemLabel(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickGraphsItem::m_itemLabel'.
    """
    #  reads the data member QQuickItem * QQuickGraphsItem::m_itemLabel
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem11m_itemLabel',
    )
    return QQuickItem._cuteAt(address)

  @m_sliceItemLabel.GET
  def _getM_sliceItemLabel(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode *
    QQuickGraphsItem::m_sliceItemLabel'.
    """
    #  reads the data member QQuick3DNode *
    #      QQuickGraphsItem::m_sliceItemLabel
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem16m_sliceItemLabel',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @m_sliceView.GET
  def _getM_sliceView(self) -> Optional[QQuick3DViewport]:
    """
    Reads Qt's data member 'QQuick3DViewport *
    QQuickGraphsItem::m_sliceView'.
    """
    #  reads the data member QQuick3DViewport * QQuickGraphsItem::m_sliceView
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem11m_sliceView',
    )
    from ..QtQuick3D import QQuick3DViewport
    return QQuick3DViewport._cuteAt(address)

  @m_sliceHorizontalLabelRepeater.GET
  def _getM_sliceHorizontalLabelRepeater(self) -> Optional[QQuick3DRepeater]:
    """
    Reads Qt's data member 'QQuick3DRepeater *
    QQuickGraphsItem::m_sliceHorizontalLabelRepeater'.
    """
    #  reads the data member QQuick3DRepeater *
    #      QQuickGraphsItem::m_sliceHorizontalLabelRepeater
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem30m_sliceHorizontalLabelRepeater',
    )
    from ..QtQuick3D import QQuick3DRepeater
    return QQuick3DRepeater._cuteAt(address)

  @m_sliceVerticalLabelRepeater.GET
  def _getM_sliceVerticalLabelRepeater(self) -> Optional[QQuick3DRepeater]:
    """
    Reads Qt's data member 'QQuick3DRepeater *
    QQuickGraphsItem::m_sliceVerticalLabelRepeater'.
    """
    #  reads the data member QQuick3DRepeater *
    #      QQuickGraphsItem::m_sliceVerticalLabelRepeater
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem28m_sliceVerticalLabelRepeater',
    )
    from ..QtQuick3D import QQuick3DRepeater
    return QQuick3DRepeater._cuteAt(address)

  @m_sliceHorizontalTitleLabel.GET
  def _getM_sliceHorizontalTitleLabel(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode *
    QQuickGraphsItem::m_sliceHorizontalTitleLabel'.
    """
    #  reads the data member QQuick3DNode *
    #      QQuickGraphsItem::m_sliceHorizontalTitleLabel
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem27m_sliceHorizontalTitleLabel',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @m_sliceVerticalTitleLabel.GET
  def _getM_sliceVerticalTitleLabel(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode *
    QQuickGraphsItem::m_sliceVerticalTitleLabel'.
    """
    #  reads the data member QQuick3DNode *
    #      QQuickGraphsItem::m_sliceVerticalTitleLabel
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem25m_sliceVerticalTitleLabel',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @m_cameraTarget.GET
  def _getM_cameraTarget(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode * QQuickGraphsItem::m_cameraTarget'.
    """
    #  reads the data member QQuick3DNode * QQuickGraphsItem::m_cameraTarget
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem14m_cameraTarget',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @m_light.GET
  def _getM_light(self) -> Optional[QQuick3DDirectionalLight]:
    """
    Reads Qt's data member 'QQuick3DDirectionalLight *
    QQuickGraphsItem::m_light'.
    """
    #  reads the data member QQuick3DDirectionalLight *
    #      QQuickGraphsItem::m_light
    address = self.uglySide.call('ritual_get_16QQuickGraphsItem7m_light')
    from ..QtQuick3D import QQuick3DDirectionalLight
    return QQuick3DDirectionalLight._cuteAt(address)

  @m_pCamera.GET
  def _getM_pCamera(self) -> Optional[QQuick3DPerspectiveCamera]:
    """
    Reads Qt's data member 'QQuick3DPerspectiveCamera *
    QQuickGraphsItem::m_pCamera'.
    """
    #  reads the data member QQuick3DPerspectiveCamera *
    #      QQuickGraphsItem::m_pCamera
    address = self.uglySide.call('ritual_get_16QQuickGraphsItem9m_pCamera')
    from ..QtQuick3D import QQuick3DPerspectiveCamera
    return QQuick3DPerspectiveCamera._cuteAt(address)

  @m_oCamera.GET
  def _getM_oCamera(self) -> Optional[QQuick3DOrthographicCamera]:
    """
    Reads Qt's data member 'QQuick3DOrthographicCamera *
    QQuickGraphsItem::m_oCamera'.
    """
    #  reads the data member QQuick3DOrthographicCamera *
    #      QQuickGraphsItem::m_oCamera
    address = self.uglySide.call('ritual_get_16QQuickGraphsItem9m_oCamera')
    from ..QtQuick3D import QQuick3DOrthographicCamera
    return QQuick3DOrthographicCamera._cuteAt(address)

  @m_cachedGeometry.GET
  def _getM_cachedGeometry(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QQuickGraphsItem::m_cachedGeometry' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickGraphsItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRectF QQuickGraphsItem::m_cachedGeometry
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem16m_cachedGeometry',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_renderMode.GET
  def _getM_renderMode(self) -> QtGraphs3D.RenderingMode:
    """
    Reads Qt's data member 'QtGraphs3D::RenderingMode
    QQuickGraphsItem::m_renderMode'.
    """
    #  reads the data member QtGraphs3D::RenderingMode
    #      QQuickGraphsItem::m_renderMode
    return QtGraphs3D.RenderingMode(self.uglySide.call(
        'ritual_get_16QQuickGraphsItem12m_renderMode',
    ))

  @m_transparencyTechnique.GET
  def _getM_transparencyTechnique(self) -> QtGraphs3D.TransparencyTechnique:
    """
    Reads Qt's data member 'QtGraphs3D::TransparencyTechnique
    QQuickGraphsItem::m_transparencyTechnique'.
    """
    #  reads the data member QtGraphs3D::TransparencyTechnique
    #      QQuickGraphsItem::m_transparencyTechnique
    return QtGraphs3D.TransparencyTechnique(self.uglySide.call(
        'ritual_get_16QQuickGraphsItem23m_transparencyTechnique',
    ))

  @m_samples.GET
  def _getM_samples(self) -> int:
    """
    Reads Qt's data member 'int QQuickGraphsItem::m_samples'.
    """
    #  reads the data member int QQuickGraphsItem::m_samples
    return self.uglySide.call('ritual_get_16QQuickGraphsItem9m_samples')

  @m_windowSamples.GET
  def _getM_windowSamples(self) -> int:
    """
    Reads Qt's data member 'int QQuickGraphsItem::m_windowSamples'.
    """
    #  reads the data member int QQuickGraphsItem::m_windowSamples
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem15m_windowSamples',
    )

  @m_initialisedSize.GET
  def _getM_initialisedSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQuickGraphsItem::m_initialisedSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickGraphsItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSize QQuickGraphsItem::m_initialisedSize
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem17m_initialisedSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_runningInDesigner.GET
  def _getM_runningInDesigner(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_runningInDesigner'.
    """
    #  reads the data member bool QQuickGraphsItem::m_runningInDesigner
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem19m_runningInDesigner',
    )

  @m_xFlipped.GET
  def _getM_xFlipped(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_xFlipped'.
    """
    #  reads the data member bool QQuickGraphsItem::m_xFlipped
    return self.uglySide.call('ritual_get_16QQuickGraphsItem10m_xFlipped')

  @m_yFlipped.GET
  def _getM_yFlipped(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_yFlipped'.
    """
    #  reads the data member bool QQuickGraphsItem::m_yFlipped
    return self.uglySide.call('ritual_get_16QQuickGraphsItem10m_yFlipped')

  @m_zFlipped.GET
  def _getM_zFlipped(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_zFlipped'.
    """
    #  reads the data member bool QQuickGraphsItem::m_zFlipped
    return self.uglySide.call('ritual_get_16QQuickGraphsItem10m_zFlipped')

  @m_flipScales.GET
  def _getM_flipScales(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_flipScales'.
    """
    #  reads the data member bool QQuickGraphsItem::m_flipScales
    return self.uglySide.call('ritual_get_16QQuickGraphsItem12m_flipScales')

  @m_horizontalFlipFactor.GET
  def _getM_horizontalFlipFactor(self) -> int:
    """
    Reads Qt's data member 'int QQuickGraphsItem::m_horizontalFlipFactor'.
    """
    #  reads the data member int QQuickGraphsItem::m_horizontalFlipFactor
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem22m_horizontalFlipFactor',
    )

  @m_isFloorGridInRange.GET
  def _getM_isFloorGridInRange(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_isFloorGridInRange'.
    """
    #  reads the data member bool QQuickGraphsItem::m_isFloorGridInRange
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem20m_isFloorGridInRange',
    )

  @m_hasVerticalSegmentLine.GET
  def _getM_hasVerticalSegmentLine(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_hasVerticalSegmentLine'.
    """
    #  reads the data member bool QQuickGraphsItem::m_hasVerticalSegmentLine
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem24m_hasVerticalSegmentLine',
    )

  @m_scaleWithBackground.GET
  def _getM_scaleWithBackground(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QQuickGraphsItem::m_scaleWithBackground' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickGraphsItem. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      QQuickGraphsItem::m_scaleWithBackground
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem21m_scaleWithBackground',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_backgroundScaleMargin.GET
  def _getM_backgroundScaleMargin(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QQuickGraphsItem::m_backgroundScaleMargin' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickGraphsItem. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      QQuickGraphsItem::m_backgroundScaleMargin
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem23m_backgroundScaleMargin',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_rot.GET
  def _getM_rot(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuickGraphsItem::m_rot' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQuickGraphsItem. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D QQuickGraphsItem::m_rot
    address = self.uglySide.call('ritual_get_16QQuickGraphsItem5m_rot')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_scale.GET
  def _getM_scale(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuickGraphsItem::m_scale' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickGraphsItem. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D QQuickGraphsItem::m_scale
    address = self.uglySide.call('ritual_get_16QQuickGraphsItem7m_scale')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_translate.GET
  def _getM_translate(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuickGraphsItem::m_translate' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickGraphsItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QQuickGraphsItem::m_translate
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem11m_translate',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_labelScale.GET
  def _getM_labelScale(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuickGraphsItem::m_labelScale' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickGraphsItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QQuickGraphsItem::m_labelScale
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem12m_labelScale',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_gridOffset.GET
  def _getM_gridOffset(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsItem::m_gridOffset'.
    """
    #  reads the data member float QQuickGraphsItem::m_gridOffset
    return self.uglySide.call('ritual_get_16QQuickGraphsItem12m_gridOffset')

  @m_lineWidthScaleFactor.GET
  def _getM_lineWidthScaleFactor(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsItem::m_lineWidthScaleFactor'.
    """
    #  reads the data member float QQuickGraphsItem::m_lineWidthScaleFactor
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem22m_lineWidthScaleFactor',
    )

  @m_lineLengthScaleFactor.GET
  def _getM_lineLengthScaleFactor(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsItem::m_lineLengthScaleFactor'.
    """
    #  reads the data member float QQuickGraphsItem::m_lineLengthScaleFactor
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem23m_lineLengthScaleFactor',
    )

  @m_labelMargin.GET
  def _getM_labelMargin(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsItem::m_labelMargin'.
    """
    #  reads the data member float QQuickGraphsItem::m_labelMargin
    return self.uglySide.call('ritual_get_16QQuickGraphsItem13m_labelMargin')

  @m_itemSelected.GET
  def _getM_itemSelected(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_itemSelected'.
    """
    #  reads the data member bool QQuickGraphsItem::m_itemSelected
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem14m_itemSelected',
    )

  @m_sliceEnabled.GET
  def _getM_sliceEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_sliceEnabled'.
    """
    #  reads the data member bool QQuickGraphsItem::m_sliceEnabled
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem14m_sliceEnabled',
    )

  @m_sliceActivatedChanged.GET
  def _getM_sliceActivatedChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_sliceActivatedChanged'.
    """
    #  reads the data member bool QQuickGraphsItem::m_sliceActivatedChanged
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem23m_sliceActivatedChanged',
    )

  @m_primarySubView.GET
  def _getM_primarySubView(self) -> QRect:
    """
    Reads Qt's data member 'QRect QQuickGraphsItem::m_primarySubView' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickGraphsItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRect QQuickGraphsItem::m_primarySubView
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem16m_primarySubView',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_secondarySubView.GET
  def _getM_secondarySubView(self) -> QRect:
    """
    Reads Qt's data member 'QRect QQuickGraphsItem::m_secondarySubView' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickGraphsItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRect QQuickGraphsItem::m_secondarySubView
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem18m_secondarySubView',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_gridUpdated.GET
  def _getM_gridUpdated(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_gridUpdated'.
    """
    #  reads the data member bool QQuickGraphsItem::m_gridUpdated
    return self.uglySide.call('ritual_get_16QQuickGraphsItem13m_gridUpdated')

  @m_gridLineType.GET
  def _getM_gridLineType(self) -> QtGraphs3D.GridLineType:
    """
    Reads Qt's data member 'QtGraphs3D::GridLineType
    QQuickGraphsItem::m_gridLineType'.
    """
    #  reads the data member QtGraphs3D::GridLineType
    #      QQuickGraphsItem::m_gridLineType
    return QtGraphs3D.GridLineType(self.uglySide.call(
        'ritual_get_16QQuickGraphsItem14m_gridLineType',
    ))

  @m_gridLineTypeDirty.GET
  def _getM_gridLineTypeDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_gridLineTypeDirty'.
    """
    #  reads the data member bool QQuickGraphsItem::m_gridLineTypeDirty
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem19m_gridLineTypeDirty',
    )

  @m_validVolumeSlice.GET
  def _getM_validVolumeSlice(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_validVolumeSlice'.
    """
    #  reads the data member bool QQuickGraphsItem::m_validVolumeSlice
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem18m_validVolumeSlice',
    )

  @m_labelPosition.GET
  def _getM_labelPosition(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuickGraphsItem::m_labelPosition' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickGraphsItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QQuickGraphsItem::m_labelPosition
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem15m_labelPosition',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_fontScaled.GET
  def _getM_fontScaled(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuickGraphsItem::m_fontScaled' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickGraphsItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QQuickGraphsItem::m_fontScaled
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem12m_fontScaled',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_labelsNeedupdate.GET
  def _getM_labelsNeedupdate(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_labelsNeedupdate'.
    """
    #  reads the data member bool QQuickGraphsItem::m_labelsNeedupdate
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem18m_labelsNeedupdate',
    )

  @m_initialZoomLevel.GET
  def _getM_initialZoomLevel(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsItem::m_initialZoomLevel'.
    """
    #  reads the data member float QQuickGraphsItem::m_initialZoomLevel
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem18m_initialZoomLevel',
    )

  @m_sliceUseOrthoProjection.GET
  def _getM_sliceUseOrthoProjection(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickGraphsItem::m_sliceUseOrthoProjection'.
    """
    #  reads the data member bool QQuickGraphsItem::m_sliceUseOrthoProjection
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem25m_sliceUseOrthoProjection',
    )

  @m_graphWindowList.GET
  def _getM_graphWindowList(self) -> QHash[QQuickGraphsItem, QQuickWindow]:
    """
    Reads Qt's data member 'QHash<QQuickGraphsItem *, QQuickWindow *>
    QQuickGraphsItem::m_graphWindowList' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickGraphsItem. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QQuickGraphsItem *, QQuickWindow *>
    #      QQuickGraphsItem::m_graphWindowList
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem17m_graphWindowList',
    )
    from ..QtQuick import QQuickWindow
    return QHash[QQuickGraphsItem, QQuickWindow]._cuteInside(address, self)

  @m_pendingCustomItemList.GET
  def _getM_pendingCustomItemList(self) -> QList[QCustom3DItem]:
    """
    Reads Qt's data member 'QList<QCustom3DItem *>
    QQuickGraphsItem::m_pendingCustomItemList' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickGraphsItem. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QCustom3DItem *>
    #      QQuickGraphsItem::m_pendingCustomItemList
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem23m_pendingCustomItemList',
    )
    from . import QCustom3DItem
    return QList[QCustom3DItem]._cuteInside(address, self)

  @m_currentFps.GET
  def _getM_currentFps(self) -> int:
    """
    Reads Qt's data member 'int QQuickGraphsItem::m_currentFps'.
    """
    #  reads the data member int QQuickGraphsItem::m_currentFps
    return self.uglySide.call('ritual_get_16QQuickGraphsItem12m_currentFps')

  @m_measureFps.GET
  def _getM_measureFps(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_measureFps'.
    """
    #  reads the data member bool QQuickGraphsItem::m_measureFps
    return self.uglySide.call('ritual_get_16QQuickGraphsItem12m_measureFps')

  @m_activePreset.GET
  def _getM_activePreset(self) -> QtGraphs3D.CameraPreset:
    """
    Reads Qt's data member 'QtGraphs3D::CameraPreset
    QQuickGraphsItem::m_activePreset'.
    """
    #  reads the data member QtGraphs3D::CameraPreset
    #      QQuickGraphsItem::m_activePreset
    return QtGraphs3D.CameraPreset(self.uglySide.call(
        'ritual_get_16QQuickGraphsItem14m_activePreset',
    ))

  @m_xRotation.GET
  def _getM_xRotation(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsItem::m_xRotation'.
    """
    #  reads the data member float QQuickGraphsItem::m_xRotation
    return self.uglySide.call('ritual_get_16QQuickGraphsItem11m_xRotation')

  @m_yRotation.GET
  def _getM_yRotation(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsItem::m_yRotation'.
    """
    #  reads the data member float QQuickGraphsItem::m_yRotation
    return self.uglySide.call('ritual_get_16QQuickGraphsItem11m_yRotation')

  @m_minXRotation.GET
  def _getM_minXRotation(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsItem::m_minXRotation'.
    """
    #  reads the data member float QQuickGraphsItem::m_minXRotation
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem14m_minXRotation',
    )

  @m_maxXRotation.GET
  def _getM_maxXRotation(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsItem::m_maxXRotation'.
    """
    #  reads the data member float QQuickGraphsItem::m_maxXRotation
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem14m_maxXRotation',
    )

  @m_minYRotation.GET
  def _getM_minYRotation(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsItem::m_minYRotation'.
    """
    #  reads the data member float QQuickGraphsItem::m_minYRotation
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem14m_minYRotation',
    )

  @m_maxYRotation.GET
  def _getM_maxYRotation(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsItem::m_maxYRotation'.
    """
    #  reads the data member float QQuickGraphsItem::m_maxYRotation
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem14m_maxYRotation',
    )

  @m_wrapXRotation.GET
  def _getM_wrapXRotation(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_wrapXRotation'.
    """
    #  reads the data member bool QQuickGraphsItem::m_wrapXRotation
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem15m_wrapXRotation',
    )

  @m_wrapYRotation.GET
  def _getM_wrapYRotation(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_wrapYRotation'.
    """
    #  reads the data member bool QQuickGraphsItem::m_wrapYRotation
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem15m_wrapYRotation',
    )

  @m_zoomLevel.GET
  def _getM_zoomLevel(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsItem::m_zoomLevel'.
    """
    #  reads the data member float QQuickGraphsItem::m_zoomLevel
    return self.uglySide.call('ritual_get_16QQuickGraphsItem11m_zoomLevel')

  @m_minZoomLevel.GET
  def _getM_minZoomLevel(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsItem::m_minZoomLevel'.
    """
    #  reads the data member float QQuickGraphsItem::m_minZoomLevel
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem14m_minZoomLevel',
    )

  @m_maxZoomLevel.GET
  def _getM_maxZoomLevel(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsItem::m_maxZoomLevel'.
    """
    #  reads the data member float QQuickGraphsItem::m_maxZoomLevel
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem14m_maxZoomLevel',
    )

  @m_lightColor.GET
  def _getM_lightColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickGraphsItem::m_lightColor' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickGraphsItem. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor QQuickGraphsItem::m_lightColor
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem12m_lightColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_ambientLightStrength.GET
  def _getM_ambientLightStrength(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsItem::m_ambientLightStrength'.
    """
    #  reads the data member float QQuickGraphsItem::m_ambientLightStrength
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem22m_ambientLightStrength',
    )

  @m_lightStrength.GET
  def _getM_lightStrength(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsItem::m_lightStrength'.
    """
    #  reads the data member float QQuickGraphsItem::m_lightStrength
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem15m_lightStrength',
    )

  @m_shadowStrength.GET
  def _getM_shadowStrength(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsItem::m_shadowStrength'.
    """
    #  reads the data member float QQuickGraphsItem::m_shadowStrength
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem16m_shadowStrength',
    )

  @m_lightColorDirty.GET
  def _getM_lightColorDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_lightColorDirty'.
    """
    #  reads the data member bool QQuickGraphsItem::m_lightColorDirty
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem17m_lightColorDirty',
    )

  @m_ambientLightStrengthDirty.GET
  def _getM_ambientLightStrengthDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickGraphsItem::m_ambientLightStrengthDirty'.
    """
    #  reads the data member bool
    #      QQuickGraphsItem::m_ambientLightStrengthDirty
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem27m_ambientLightStrengthDirty',
    )

  @m_lightStrengthDirty.GET
  def _getM_lightStrengthDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_lightStrengthDirty'.
    """
    #  reads the data member bool QQuickGraphsItem::m_lightStrengthDirty
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem20m_lightStrengthDirty',
    )

  @m_shadowStrengthDirty.GET
  def _getM_shadowStrengthDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_shadowStrengthDirty'.
    """
    #  reads the data member bool QQuickGraphsItem::m_shadowStrengthDirty
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsItem21m_shadowStrengthDirty',
    )

  @m_gridUpdate.GET
  def _getM_gridUpdate(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsItem::m_gridUpdate'.
    """
    #  reads the data member bool QQuickGraphsItem::m_gridUpdate
    return self.uglySide.call('ritual_get_16QQuickGraphsItem12m_gridUpdate')

  @m_requestedTarget.GET
  def _getM_requestedTarget(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuickGraphsItem::m_requestedTarget' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickGraphsItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QQuickGraphsItem::m_requestedTarget
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem17m_requestedTarget',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_inputHandler.GET
  def _getM_inputHandler(self) -> Optional[QGraphsInputHandler]:
    """
    Reads Qt's data member 'QGraphsInputHandler *
    QQuickGraphsItem::m_inputHandler'.
    """
    #  reads the data member QGraphsInputHandler *
    #      QQuickGraphsItem::m_inputHandler
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem14m_inputHandler',
    )
    from . import QGraphsInputHandler
    return QGraphsInputHandler._cuteAt(address)

  @m_themes.GET
  def _getM_themes(self) -> QList[QGraphsTheme]:
    """
    Reads Qt's data member 'QList<QGraphsTheme *> QQuickGraphsItem::m_themes'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickGraphsItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QGraphsTheme *> QQuickGraphsItem::m_themes
    address = self.uglySide.call('ritual_get_16QQuickGraphsItem8m_themes')
    return QList[QGraphsTheme]._cuteInside(address, self)

  @m_activeTheme.GET
  def _getM_activeTheme(self) -> Optional[QGraphsTheme]:
    """
    Reads Qt's data member 'QGraphsTheme * QQuickGraphsItem::m_activeTheme'.
    """
    #  reads the data member QGraphsTheme * QQuickGraphsItem::m_activeTheme
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsItem13m_activeTheme',
    )
    return QGraphsTheme._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickGraphsItem::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickGraphsItem::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def graphPositionQueryPending(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::graphPositionQueryPending() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#graphPositionQueryPending
    """
    #  bool QQuickGraphsItem::graphPositionQueryPending() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem25graphPositionQueryPendingEv',
    )

  def axisX(self) -> Optional[QAbstract3DAxis]:
    """
    Calls Qt's 'QAbstract3DAxis *QQuickGraphsItem::axisX() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#axisX

    Returns
    -------

    Optional[QAbstract3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstract3DAxis *QQuickGraphsItem::axisX() const
    address = self.uglySide.call('ritual_ZNK16QQuickGraphsItem5axisXEv')
    return QAbstract3DAxis._cuteAt(address)

  def axisY(self) -> Optional[QAbstract3DAxis]:
    """
    Calls Qt's 'QAbstract3DAxis *QQuickGraphsItem::axisY() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#axisY

    Returns
    -------

    Optional[QAbstract3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstract3DAxis *QQuickGraphsItem::axisY() const
    address = self.uglySide.call('ritual_ZNK16QQuickGraphsItem5axisYEv')
    return QAbstract3DAxis._cuteAt(address)

  def axisZ(self) -> Optional[QAbstract3DAxis]:
    """
    Calls Qt's 'QAbstract3DAxis *QQuickGraphsItem::axisZ() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#axisZ

    Returns
    -------

    Optional[QAbstract3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstract3DAxis *QQuickGraphsItem::axisZ() const
    address = self.uglySide.call('ritual_ZNK16QQuickGraphsItem5axisZEv')
    return QAbstract3DAxis._cuteAt(address)

  def axes(self) -> QList[QAbstract3DAxis]:
    """
    Calls Qt's 'QList<QAbstract3DAxis *> QQuickGraphsItem::axes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#axes

    Returns
    -------

    QList[QAbstract3DAxis]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QAbstract3DAxis *> QQuickGraphsItem::axes() const
    ritual = 'ritual_ZNK16QQuickGraphsItem4axesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QQuickGraphsItem4axesEv'
    address = self.uglySide.call(ritual)
    return QList[QAbstract3DAxis]._cuteOwning(address)

  def renderingMode(self) -> QtGraphs3D.RenderingMode:
    """
    Calls Qt's 'QtGraphs3D::RenderingMode QQuickGraphsItem::renderingMode()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#renderingMode

    Returns
    -------

    QtGraphs3D.RenderingMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QtGraphs3D.RenderingMode(number)' gives.
    """
    #  QtGraphs3D::RenderingMode QQuickGraphsItem::renderingMode() const
    ritual = 'ritual_ZNK16QQuickGraphsItem13renderingModeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QQuickGraphsItem13renderingModeEv'
    return QtGraphs3D.RenderingMode(self.uglySide.call(ritual))

  def transparencyTechnique(self) -> QtGraphs3D.TransparencyTechnique:
    """
    Calls Qt's 'QtGraphs3D::TransparencyTechnique
    QQuickGraphsItem::transparencyTechnique() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#transparencyTechnique

    Returns
    -------

    QtGraphs3D.TransparencyTechnique
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QtGraphs3D.TransparencyTechnique(number)' gives.
    """
    #  QtGraphs3D::TransparencyTechnique
    #      QQuickGraphsItem::transparencyTechnique() const
    ritual = 'ritual_ZNK16QQuickGraphsItem21transparencyTechniqueEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QQuickGraphsItem21transparencyTechniqueEv'
    return QtGraphs3D.TransparencyTechnique(self.uglySide.call(ritual))

  def selectionMode(self) -> QtGraphs3D.SelectionFlags:
    """
    Calls Qt's 'QtGraphs3D::SelectionFlags QQuickGraphsItem::selectionMode()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#selectionMode

    Returns
    -------

    QtGraphs3D.SelectionFlags
      The value standing for the combination Qt gave back.
    """
    #  QtGraphs3D::SelectionFlags QQuickGraphsItem::selectionMode() const
    ritual = 'ritual_ZNK16QQuickGraphsItem13selectionModeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QQuickGraphsItem13selectionModeEv'
    return QtGraphs3D.SelectionFlags(self.uglySide.call(ritual))

  def shadowQuality(self) -> QtGraphs3D.ShadowQuality:
    """
    Calls Qt's 'QtGraphs3D::ShadowQuality QQuickGraphsItem::shadowQuality()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#shadowQuality

    Returns
    -------

    QtGraphs3D.ShadowQuality
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QtGraphs3D.ShadowQuality(number)' gives.
    """
    #  QtGraphs3D::ShadowQuality QQuickGraphsItem::shadowQuality() const
    ritual = 'ritual_ZNK16QQuickGraphsItem13shadowQualityEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QQuickGraphsItem13shadowQualityEv'
    return QtGraphs3D.ShadowQuality(self.uglySide.call(ritual))

  def selectedElement(self) -> QtGraphs3D.ElementType:
    """
    Calls Qt's 'QtGraphs3D::ElementType QQuickGraphsItem::selectedElement()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#selectedElement

    Returns
    -------

    QtGraphs3D.ElementType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QtGraphs3D.ElementType(number)' gives.
    """
    #  QtGraphs3D::ElementType QQuickGraphsItem::selectedElement() const
    ritual = 'ritual_ZNK16QQuickGraphsItem15selectedElementEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QQuickGraphsItem15selectedElementEv'
    return QtGraphs3D.ElementType(self.uglySide.call(ritual))

  def msaaSamples(self) -> int:
    """
    Calls Qt's 'int QQuickGraphsItem::msaaSamples() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#msaaSamples
    """
    #  int QQuickGraphsItem::msaaSamples() const
    ritual = 'ritual_ZNK16QQuickGraphsItem11msaaSamplesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QQuickGraphsItem11msaaSamplesEv'
    return self.uglySide.call(ritual)

  def theme(self) -> Optional[QGraphsTheme]:
    """
    Calls Qt's 'QGraphsTheme *QQuickGraphsItem::theme() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#theme

    Returns
    -------

    Optional[QGraphsTheme]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphsTheme *QQuickGraphsItem::theme() const
    address = self.uglySide.call('ritual_ZNK16QQuickGraphsItem5themeEv')
    return QGraphsTheme._cuteAt(address)

  def themes(self) -> QList[QGraphsTheme]:
    """
    Calls Qt's 'QList<QGraphsTheme *> QQuickGraphsItem::themes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#themes

    Returns
    -------

    QList[QGraphsTheme]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGraphsTheme *> QQuickGraphsItem::themes() const
    address = self.uglySide.call('ritual_ZNK16QQuickGraphsItem6themesEv')
    return QList[QGraphsTheme]._cuteOwning(address)

  def isSlicingActive(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::isSlicingActive() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#isSlicingActive
    """
    #  bool QQuickGraphsItem::isSlicingActive() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem15isSlicingActiveEv',
    )

  def isCustomDataDirty(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::isCustomDataDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#isCustomDataDirty
    """
    #  bool QQuickGraphsItem::isCustomDataDirty() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem17isCustomDataDirtyEv',
    )

  def isCustomItemDirty(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::isCustomItemDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#isCustomItemDirty
    """
    #  bool QQuickGraphsItem::isCustomItemDirty() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem17isCustomItemDirtyEv',
    )

  @overload(QCustom3DItem)
  @overload(NoneType)
  def isCustomLabelItem(self, item: Optional[QCustom3DItem]) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::isCustomLabelItem(QCustom3DItem *item)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#isCustomLabelItem

    Parameters
    ----------

    item : Optional[QCustom3DItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickGraphsItem::isCustomLabelItem(QCustom3DItem *item) const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem17isCustomLabelItemEP13QCustom3DItem',
        self._addressOf(item),
    )

  @overload(QCustom3DItem)
  @overload(NoneType)
  def isCustomVolumeItem(self, item: Optional[QCustom3DItem]) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::isCustomVolumeItem(QCustom3DItem
    *item) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#isCustomVolumeItem

    Parameters
    ----------

    item : Optional[QCustom3DItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickGraphsItem::isCustomVolumeItem(QCustom3DItem *item) const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem18isCustomVolumeItemEP13QCustom3DItem',
        self._addressOf(item),
    )

  def customItems(self) -> QList[QCustom3DItem]:
    """
    Calls Qt's 'QList<QCustom3DItem *> QQuickGraphsItem::customItems()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#customItems

    Returns
    -------

    QList[QCustom3DItem]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QCustom3DItem *> QQuickGraphsItem::customItems() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem11customItemsEv',
    )
    from . import QCustom3DItem
    return QList[QCustom3DItem]._cuteOwning(address)

  def selectedLabelIndex(self) -> int:
    """
    Calls Qt's 'int QQuickGraphsItem::selectedLabelIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#selectedLabelIndex
    """
    #  int QQuickGraphsItem::selectedLabelIndex() const
    ritual = 'ritual_ZNK16QQuickGraphsItem18selectedLabelIndexEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QQuickGraphsItem18selectedLabelIndexEv'
    return self.uglySide.call(ritual)

  def selectedAxis(self) -> Optional[QAbstract3DAxis]:
    """
    Calls Qt's 'QAbstract3DAxis *QQuickGraphsItem::selectedAxis() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#selectedAxis

    Returns
    -------

    Optional[QAbstract3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstract3DAxis *QQuickGraphsItem::selectedAxis() const
    ritual = 'ritual_ZNK16QQuickGraphsItem12selectedAxisEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QQuickGraphsItem12selectedAxisEv'
    address = self.uglySide.call(ritual)
    return QAbstract3DAxis._cuteAt(address)

  def selectedCustomItemIndex(self) -> int:
    """
    Calls Qt's 'qsizetype QQuickGraphsItem::selectedCustomItemIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#selectedCustomItemIndex
    """
    #  qsizetype QQuickGraphsItem::selectedCustomItemIndex() const
    ritual = 'ritual_ZNK16QQuickGraphsItem23selectedCustomItemIndexEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QQuickGraphsItem23selectedCustomItemIndexEv'
    return self.uglySide.call(ritual)

  def selectedCustomItem(self) -> Optional[QCustom3DItem]:
    """
    Calls Qt's 'QCustom3DItem *QQuickGraphsItem::selectedCustomItem() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#selectedCustomItem

    Returns
    -------

    Optional[QCustom3DItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCustom3DItem *QQuickGraphsItem::selectedCustomItem() const
    ritual = 'ritual_ZNK16QQuickGraphsItem18selectedCustomItemEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QQuickGraphsItem18selectedCustomItemEv'
    address = self.uglySide.call(ritual)
    from . import QCustom3DItem
    return QCustom3DItem._cuteAt(address)

  def measureFps(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::measureFps() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#measureFps
    """
    #  bool QQuickGraphsItem::measureFps() const
    return self.uglySide.call('ritual_ZNK16QQuickGraphsItem10measureFpsEv')

  def currentFps(self) -> int:
    """
    Calls Qt's 'int QQuickGraphsItem::currentFps() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#currentFps
    """
    #  int QQuickGraphsItem::currentFps() const
    return self.uglySide.call('ritual_ZNK16QQuickGraphsItem10currentFpsEv')

  def isOrthoProjection(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::isOrthoProjection() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#isOrthoProjection
    """
    #  bool QQuickGraphsItem::isOrthoProjection() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem17isOrthoProjectionEv',
    )

  def aspectRatio(self) -> float:
    """
    Calls Qt's 'qreal QQuickGraphsItem::aspectRatio() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#aspectRatio
    """
    #  qreal QQuickGraphsItem::aspectRatio() const
    return self.uglySide.call('ritual_ZNK16QQuickGraphsItem11aspectRatioEv')

  def optimizationHint(self) -> QtGraphs3D.OptimizationHint:
    """
    Calls Qt's 'QtGraphs3D::OptimizationHint
    QQuickGraphsItem::optimizationHint() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#optimizationHint

    Returns
    -------

    QtGraphs3D.OptimizationHint
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QtGraphs3D.OptimizationHint(number)' gives.
    """
    #  QtGraphs3D::OptimizationHint QQuickGraphsItem::optimizationHint()
    #      const
    return QtGraphs3D.OptimizationHint(self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem16optimizationHintEv',
    ))

  def isPolar(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::isPolar() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#isPolar
    """
    #  bool QQuickGraphsItem::isPolar() const
    return self.uglySide.call('ritual_ZNK16QQuickGraphsItem7isPolarEv')

  def labelMargin(self) -> float:
    """
    Calls Qt's 'float QQuickGraphsItem::labelMargin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#labelMargin
    """
    #  float QQuickGraphsItem::labelMargin() const
    return self.uglySide.call('ritual_ZNK16QQuickGraphsItem11labelMarginEv')

  def radialLabelOffset(self) -> float:
    """
    Calls Qt's 'float QQuickGraphsItem::radialLabelOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#radialLabelOffset
    """
    #  float QQuickGraphsItem::radialLabelOffset() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem17radialLabelOffsetEv',
    )

  def horizontalAspectRatio(self) -> float:
    """
    Calls Qt's 'qreal QQuickGraphsItem::horizontalAspectRatio() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#horizontalAspectRatio
    """
    #  qreal QQuickGraphsItem::horizontalAspectRatio() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem21horizontalAspectRatioEv',
    )

  def locale(self) -> QLocale:
    """
    Calls Qt's 'QLocale QQuickGraphsItem::locale() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#locale

    Returns
    -------

    QLocale
      A new cute QLocale around the copy Qt gave back. Python owns it.
    """
    #  QLocale QQuickGraphsItem::locale() const
    address = self.uglySide.call('ritual_ZNK16QQuickGraphsItem6localeEv')
    from ..QtCore import QLocale
    return QLocale._cuteOwning(address)

  def queriedGraphPosition(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuickGraphsItem::queriedGraphPosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#queriedGraphPosition

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuickGraphsItem::queriedGraphPosition() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem20queriedGraphPositionEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def margin(self) -> float:
    """
    Calls Qt's 'qreal QQuickGraphsItem::margin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#margin
    """
    #  qreal QQuickGraphsItem::margin() const
    return self.uglySide.call('ritual_ZNK16QQuickGraphsItem6marginEv')

  def cutoffMargin(self) -> float:
    """
    Calls Qt's 'qreal QQuickGraphsItem::cutoffMargin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#cutoffMargin
    """
    #  qreal QQuickGraphsItem::cutoffMargin() const
    return self.uglySide.call('ritual_ZNK16QQuickGraphsItem12cutoffMarginEv')

  def rootNode(self) -> Optional[QQuick3DNode]:
    """
    Calls Qt's 'QQuick3DNode *QQuickGraphsItem::rootNode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#rootNode

    Returns
    -------

    Optional[QQuick3DNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DNode *QQuickGraphsItem::rootNode() const
    address = self.uglySide.call('ritual_ZNK16QQuickGraphsItem8rootNodeEv')
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  def background(self) -> Optional[QQuick3DModel]:
    """
    Calls Qt's 'QQuick3DModel *QQuickGraphsItem::background() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#background

    Returns
    -------

    Optional[QQuick3DModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DModel *QQuickGraphsItem::background() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem10backgroundEv',
    )
    from ..QtQuick3D import QQuick3DModel
    return QQuick3DModel._cuteAt(address)

  def backgroundBB(self) -> Optional[QQuick3DModel]:
    """
    Calls Qt's 'QQuick3DModel *QQuickGraphsItem::backgroundBB() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#backgroundBB

    Returns
    -------

    Optional[QQuick3DModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DModel *QQuickGraphsItem::backgroundBB() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem12backgroundBBEv',
    )
    from ..QtQuick3D import QQuick3DModel
    return QQuick3DModel._cuteAt(address)

  def light(self) -> Optional[QQuick3DDirectionalLight]:
    """
    Calls Qt's 'QQuick3DDirectionalLight *QQuickGraphsItem::light() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#light

    Returns
    -------

    Optional[QQuick3DDirectionalLight]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DDirectionalLight *QQuickGraphsItem::light() const
    address = self.uglySide.call('ritual_ZNK16QQuickGraphsItem5lightEv')
    from ..QtQuick3D import QQuick3DDirectionalLight
    return QQuick3DDirectionalLight._cuteAt(address)

  def repeaterX(self) -> Optional[QQuick3DRepeater]:
    """
    Calls Qt's 'QQuick3DRepeater *QQuickGraphsItem::repeaterX() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#repeaterX

    Returns
    -------

    Optional[QQuick3DRepeater]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DRepeater *QQuickGraphsItem::repeaterX() const
    address = self.uglySide.call('ritual_ZNK16QQuickGraphsItem9repeaterXEv')
    from ..QtQuick3D import QQuick3DRepeater
    return QQuick3DRepeater._cuteAt(address)

  def repeaterY(self) -> Optional[QQuick3DRepeater]:
    """
    Calls Qt's 'QQuick3DRepeater *QQuickGraphsItem::repeaterY() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#repeaterY

    Returns
    -------

    Optional[QQuick3DRepeater]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DRepeater *QQuickGraphsItem::repeaterY() const
    address = self.uglySide.call('ritual_ZNK16QQuickGraphsItem9repeaterYEv')
    from ..QtQuick3D import QQuick3DRepeater
    return QQuick3DRepeater._cuteAt(address)

  def repeaterZ(self) -> Optional[QQuick3DRepeater]:
    """
    Calls Qt's 'QQuick3DRepeater *QQuickGraphsItem::repeaterZ() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#repeaterZ

    Returns
    -------

    Optional[QQuick3DRepeater]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DRepeater *QQuickGraphsItem::repeaterZ() const
    address = self.uglySide.call('ritual_ZNK16QQuickGraphsItem9repeaterZEv')
    from ..QtQuick3D import QQuick3DRepeater
    return QQuick3DRepeater._cuteAt(address)

  def titleLabelX(self) -> Optional[QQuick3DNode]:
    """
    Calls Qt's 'QQuick3DNode *QQuickGraphsItem::titleLabelX() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#titleLabelX

    Returns
    -------

    Optional[QQuick3DNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DNode *QQuickGraphsItem::titleLabelX() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem11titleLabelXEv',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  def titleLabelY(self) -> Optional[QQuick3DNode]:
    """
    Calls Qt's 'QQuick3DNode *QQuickGraphsItem::titleLabelY() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#titleLabelY

    Returns
    -------

    Optional[QQuick3DNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DNode *QQuickGraphsItem::titleLabelY() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem11titleLabelYEv',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  def titleLabelZ(self) -> Optional[QQuick3DNode]:
    """
    Calls Qt's 'QQuick3DNode *QQuickGraphsItem::titleLabelZ() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#titleLabelZ

    Returns
    -------

    Optional[QQuick3DNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DNode *QQuickGraphsItem::titleLabelZ() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem11titleLabelZEv',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  def isXFlipped(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::isXFlipped() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#isXFlipped
    """
    #  bool QQuickGraphsItem::isXFlipped() const
    return self.uglySide.call('ritual_ZNK16QQuickGraphsItem10isXFlippedEv')

  def isYFlipped(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::isYFlipped() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#isYFlipped
    """
    #  bool QQuickGraphsItem::isYFlipped() const
    return self.uglySide.call('ritual_ZNK16QQuickGraphsItem10isYFlippedEv')

  def isZFlipped(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::isZFlipped() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#isZFlipped
    """
    #  bool QQuickGraphsItem::isZFlipped() const
    return self.uglySide.call('ritual_ZNK16QQuickGraphsItem10isZFlippedEv')

  def scaleWithBackground(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuickGraphsItem::scaleWithBackground() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#scaleWithBackground

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuickGraphsItem::scaleWithBackground() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem19scaleWithBackgroundEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def backgroundScaleMargin(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuickGraphsItem::backgroundScaleMargin() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#backgroundScaleMargin

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuickGraphsItem::backgroundScaleMargin() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem21backgroundScaleMarginEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def rotation(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuickGraphsItem::rotation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#rotation

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuickGraphsItem::rotation() const
    address = self.uglySide.call('ritual_ZNK16QQuickGraphsItem8rotationEv')
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def scale(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuickGraphsItem::scale() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#scale

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuickGraphsItem::scale() const
    address = self.uglySide.call('ritual_ZNK16QQuickGraphsItem5scaleEv')
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def translate(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuickGraphsItem::translate() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#translate

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuickGraphsItem::translate() const
    address = self.uglySide.call('ritual_ZNK16QQuickGraphsItem9translateEv')
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def lineLengthScaleFactor(self) -> float:
    """
    Calls Qt's 'float QQuickGraphsItem::lineLengthScaleFactor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#lineLengthScaleFactor
    """
    #  float QQuickGraphsItem::lineLengthScaleFactor() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem21lineLengthScaleFactorEv',
    )

  def lineWidthScaleFactor(self) -> float:
    """
    Calls Qt's 'float QQuickGraphsItem::lineWidthScaleFactor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#lineWidthScaleFactor
    """
    #  float QQuickGraphsItem::lineWidthScaleFactor() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem20lineWidthScaleFactorEv',
    )

  def gridOffset(self) -> float:
    """
    Calls Qt's 'float QQuickGraphsItem::gridOffset() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#gridOffset
    """
    #  float QQuickGraphsItem::gridOffset() const
    return self.uglySide.call('ritual_ZNK16QQuickGraphsItem10gridOffsetEv')

  def cameraPreset(self) -> QtGraphs3D.CameraPreset:
    """
    Calls Qt's 'QtGraphs3D::CameraPreset QQuickGraphsItem::cameraPreset()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#cameraPreset

    Returns
    -------

    QtGraphs3D.CameraPreset
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QtGraphs3D.CameraPreset(number)' gives.
    """
    #  QtGraphs3D::CameraPreset QQuickGraphsItem::cameraPreset() const
    return QtGraphs3D.CameraPreset(self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem12cameraPresetEv',
    ))

  def cameraXRotation(self) -> float:
    """
    Calls Qt's 'float QQuickGraphsItem::cameraXRotation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#cameraXRotation
    """
    #  float QQuickGraphsItem::cameraXRotation() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem15cameraXRotationEv',
    )

  def cameraYRotation(self) -> float:
    """
    Calls Qt's 'float QQuickGraphsItem::cameraYRotation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#cameraYRotation
    """
    #  float QQuickGraphsItem::cameraYRotation() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem15cameraYRotationEv',
    )

  def minCameraXRotation(self) -> float:
    """
    Calls Qt's 'float QQuickGraphsItem::minCameraXRotation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#minCameraXRotation
    """
    #  float QQuickGraphsItem::minCameraXRotation() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem18minCameraXRotationEv',
    )

  def maxCameraXRotation(self) -> float:
    """
    Calls Qt's 'float QQuickGraphsItem::maxCameraXRotation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#maxCameraXRotation
    """
    #  float QQuickGraphsItem::maxCameraXRotation() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem18maxCameraXRotationEv',
    )

  def minCameraYRotation(self) -> float:
    """
    Calls Qt's 'float QQuickGraphsItem::minCameraYRotation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#minCameraYRotation
    """
    #  float QQuickGraphsItem::minCameraYRotation() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem18minCameraYRotationEv',
    )

  def maxCameraYRotation(self) -> float:
    """
    Calls Qt's 'float QQuickGraphsItem::maxCameraYRotation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#maxCameraYRotation
    """
    #  float QQuickGraphsItem::maxCameraYRotation() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem18maxCameraYRotationEv',
    )

  def dragMode(self) -> QtGraphs3D.DragMode:
    """
    Calls Qt's 'QtGraphs3D::DragMode QQuickGraphsItem::dragMode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#dragMode

    Returns
    -------

    QtGraphs3D.DragMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QtGraphs3D.DragMode(number)' gives.
    """
    #  QtGraphs3D::DragMode QQuickGraphsItem::dragMode() const
    return QtGraphs3D.DragMode(self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem8dragModeEv',
    ))

  def cameraZoomLevel(self) -> float:
    """
    Calls Qt's 'float QQuickGraphsItem::cameraZoomLevel() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#cameraZoomLevel
    """
    #  float QQuickGraphsItem::cameraZoomLevel() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem15cameraZoomLevelEv',
    )

  def minCameraZoomLevel(self) -> float:
    """
    Calls Qt's 'float QQuickGraphsItem::minCameraZoomLevel() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#minCameraZoomLevel
    """
    #  float QQuickGraphsItem::minCameraZoomLevel() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem18minCameraZoomLevelEv',
    )

  def maxCameraZoomLevel(self) -> float:
    """
    Calls Qt's 'float QQuickGraphsItem::maxCameraZoomLevel() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#maxCameraZoomLevel
    """
    #  float QQuickGraphsItem::maxCameraZoomLevel() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem18maxCameraZoomLevelEv',
    )

  def cameraTargetPosition(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuickGraphsItem::cameraTargetPosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#cameraTargetPosition

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuickGraphsItem::cameraTargetPosition() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem20cameraTargetPositionEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def wrapCameraXRotation(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::wrapCameraXRotation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#wrapCameraXRotation
    """
    #  bool QQuickGraphsItem::wrapCameraXRotation() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem19wrapCameraXRotationEv',
    )

  def wrapCameraYRotation(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::wrapCameraYRotation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#wrapCameraYRotation
    """
    #  bool QQuickGraphsItem::wrapCameraYRotation() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem19wrapCameraYRotationEv',
    )

  def horizontalFlipFactor(self) -> int:
    """
    Calls Qt's 'int QQuickGraphsItem::horizontalFlipFactor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#horizontalFlipFactor
    """
    #  int QQuickGraphsItem::horizontalFlipFactor() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem20horizontalFlipFactorEv',
    )

  def ambientLightStrength(self) -> float:
    """
    Calls Qt's 'float QQuickGraphsItem::ambientLightStrength() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#ambientLightStrength
    """
    #  float QQuickGraphsItem::ambientLightStrength() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem20ambientLightStrengthEv',
    )

  def lightStrength(self) -> float:
    """
    Calls Qt's 'float QQuickGraphsItem::lightStrength() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#lightStrength
    """
    #  float QQuickGraphsItem::lightStrength() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem13lightStrengthEv',
    )

  def shadowStrength(self) -> float:
    """
    Calls Qt's 'float QQuickGraphsItem::shadowStrength() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#shadowStrength
    """
    #  float QQuickGraphsItem::shadowStrength() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem14shadowStrengthEv',
    )

  def lightColor(self) -> QColor:
    """
    Calls Qt's 'QColor QQuickGraphsItem::lightColor() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#lightColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QQuickGraphsItem::lightColor() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem10lightColorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def gridLineType(self) -> QtGraphs3D.GridLineType:
    """
    Calls Qt's 'QtGraphs3D::GridLineType QQuickGraphsItem::gridLineType()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#gridLineType

    Returns
    -------

    QtGraphs3D.GridLineType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QtGraphs3D.GridLineType(number)' gives.
    """
    #  QtGraphs3D::GridLineType QQuickGraphsItem::gridLineType() const
    return QtGraphs3D.GridLineType(self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem12gridLineTypeEv',
    ))

  def isSliceEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::isSliceEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#isSliceEnabled
    """
    #  bool QQuickGraphsItem::isSliceEnabled() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem14isSliceEnabledEv',
    )

  def isSliceActivatedChanged(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::isSliceActivatedChanged() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#isSliceActivatedChanged
    """
    #  bool QQuickGraphsItem::isSliceActivatedChanged() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem23isSliceActivatedChangedEv',
    )

  def isSliceOrthoProjection(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::isSliceOrthoProjection() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#isSliceOrthoProjection
    """
    #  bool QQuickGraphsItem::isSliceOrthoProjection() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem22isSliceOrthoProjectionEv',
    )

  def graphsInputHandler(self) -> Optional[QGraphsInputHandler]:
    """
    Calls Qt's 'QGraphsInputHandler *QQuickGraphsItem::graphsInputHandler()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#graphsInputHandler

    Returns
    -------

    Optional[QGraphsInputHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphsInputHandler *QQuickGraphsItem::graphsInputHandler() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickGraphsItem18graphsInputHandlerEv',
    )
    from . import QGraphsInputHandler
    return QGraphsInputHandler._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_targetVisualizer.SET
  def _setM_targetVisualizer(self, value: QQuick3DModel) -> None:
    """
    Writes Qt's data member 'QQuick3DModel *
    QQuickGraphsItem::m_targetVisualizer'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DModel
    if not isinstance(value, (QQuick3DModel, NoneType)):
      raise TypeException(
          'm_targetVisualizer', value, QQuick3DModel, NoneType)
    #  writes the data member QQuick3DModel *
    #      QQuickGraphsItem::m_targetVisualizer
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem18m_targetVisualizer',
        self._addressOf(value),
    )

  @m_graphType.SET
  def _setM_graphType(self, value: QAbstract3DSeries.SeriesType) -> None:
    """
    Writes Qt's data member 'QAbstract3DSeries::SeriesType
    QQuickGraphsItem::m_graphType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QAbstract3DSeries.SeriesType):
      raise TypeException('m_graphType', value, QAbstract3DSeries.SeriesType)
    #  writes the data member QAbstract3DSeries::SeriesType
    #      QQuickGraphsItem::m_graphType
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem11m_graphType', value.value,
    )

  @m_scene.SET
  def _setM_scene(self, value: Q3DScene) -> None:
    """
    Writes Qt's data member 'Q3DScene * QQuickGraphsItem::m_scene'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import Q3DScene
    if not isinstance(value, (Q3DScene, NoneType)):
      raise TypeException('m_scene', value, Q3DScene, NoneType)
    #  writes the data member Q3DScene * QQuickGraphsItem::m_scene
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem7m_scene', self._addressOf(value),
    )

  @m_axisX.SET
  def _setM_axisX(self, value: QAbstract3DAxis) -> None:
    """
    Writes Qt's data member 'QAbstract3DAxis * QQuickGraphsItem::m_axisX'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QAbstract3DAxis, NoneType)):
      raise TypeException('m_axisX', value, QAbstract3DAxis, NoneType)
    #  writes the data member QAbstract3DAxis * QQuickGraphsItem::m_axisX
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem7m_axisX', self._addressOf(value),
    )

  @m_axisY.SET
  def _setM_axisY(self, value: QAbstract3DAxis) -> None:
    """
    Writes Qt's data member 'QAbstract3DAxis * QQuickGraphsItem::m_axisY'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QAbstract3DAxis, NoneType)):
      raise TypeException('m_axisY', value, QAbstract3DAxis, NoneType)
    #  writes the data member QAbstract3DAxis * QQuickGraphsItem::m_axisY
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem7m_axisY', self._addressOf(value),
    )

  @m_axisZ.SET
  def _setM_axisZ(self, value: QAbstract3DAxis) -> None:
    """
    Writes Qt's data member 'QAbstract3DAxis * QQuickGraphsItem::m_axisZ'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QAbstract3DAxis, NoneType)):
      raise TypeException('m_axisZ', value, QAbstract3DAxis, NoneType)
    #  writes the data member QAbstract3DAxis * QQuickGraphsItem::m_axisZ
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem7m_axisZ', self._addressOf(value),
    )

  @m_axes.SET
  def _setM_axes(self, value: QList[QAbstract3DAxis]) -> None:
    """
    Writes Qt's data member 'QList<QAbstract3DAxis *>
    QQuickGraphsItem::m_axes'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QAbstract3DAxis](value)
    if not isinstance(value, QList[QAbstract3DAxis]):
      raise TypeException('m_axes', value, QList[QAbstract3DAxis])
    #  writes the data member QList<QAbstract3DAxis *>
    #      QQuickGraphsItem::m_axes
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem6m_axes', self._valueOf(value),
    )

  @m_isDataDirty.SET
  def _setM_isDataDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_isDataDirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isDataDirty', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_isDataDirty
    self.uglySide.call('ritual_set_16QQuickGraphsItem13m_isDataDirty', value)

  @m_isCustomDataDirty.SET
  def _setM_isCustomDataDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_isCustomDataDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isCustomDataDirty', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_isCustomDataDirty
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem19m_isCustomDataDirty', value,
    )

  @m_isCustomItemDirty.SET
  def _setM_isCustomItemDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_isCustomItemDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isCustomItemDirty', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_isCustomItemDirty
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem19m_isCustomItemDirty', value,
    )

  @m_isSeriesVisualsDirty.SET
  def _setM_isSeriesVisualsDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_isSeriesVisualsDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isSeriesVisualsDirty', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_isSeriesVisualsDirty
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem22m_isSeriesVisualsDirty', value,
    )

  @m_renderPending.SET
  def _setM_renderPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_renderPending'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_renderPending', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_renderPending
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem15m_renderPending', value,
    )

  @m_graphInitialized.SET
  def _setM_graphInitialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_graphInitialized'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_graphInitialized', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_graphInitialized
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem18m_graphInitialized', value,
    )

  @m_isPolar.SET
  def _setM_isPolar(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_isPolar'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isPolar', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_isPolar
    self.uglySide.call('ritual_set_16QQuickGraphsItem9m_isPolar', value)

  @m_radialLabelOffset.SET
  def _setM_radialLabelOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsItem::m_radialLabelOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_radialLabelOffset', value, int, float)
    #  writes the data member float QQuickGraphsItem::m_radialLabelOffset
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem19m_radialLabelOffset', value,
    )

  @m_polarRadius.SET
  def _setM_polarRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsItem::m_polarRadius'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_polarRadius', value, int, float)
    #  writes the data member float QQuickGraphsItem::m_polarRadius
    self.uglySide.call('ritual_set_16QQuickGraphsItem13m_polarRadius', value)

  @m_userRotationRange.SET
  def _setM_userRotationRange(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_userRotationRange'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_userRotationRange', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_userRotationRange
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem19m_userRotationRange', value,
    )

  @m_seriesList.SET
  def _setM_seriesList(self, value: QList[QAbstract3DSeries]) -> None:
    """
    Writes Qt's data member 'QList<QAbstract3DSeries *>
    QQuickGraphsItem::m_seriesList'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QAbstract3DSeries](value)
    if not isinstance(value, QList[QAbstract3DSeries]):
      raise TypeException('m_seriesList', value, QList[QAbstract3DSeries])
    #  writes the data member QList<QAbstract3DSeries *>
    #      QQuickGraphsItem::m_seriesList
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem12m_seriesList', self._valueOf(value),
    )

  @m_changedSeriesList.SET
  def _setM_changedSeriesList(self, value: QList[QAbstract3DSeries]) -> None:
    """
    Writes Qt's data member 'QList<QAbstract3DSeries *>
    QQuickGraphsItem::m_changedSeriesList'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QAbstract3DSeries](value)
    if not isinstance(value, QList[QAbstract3DSeries]):
      raise TypeException(
          'm_changedSeriesList', value, QList[QAbstract3DSeries])
    #  writes the data member QList<QAbstract3DSeries *>
    #      QQuickGraphsItem::m_changedSeriesList
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem19m_changedSeriesList',
        self._valueOf(value),
    )

  @m_customItems.SET
  def _setM_customItems(self, value: QList[QCustom3DItem]) -> None:
    """
    Writes Qt's data member 'QList<QCustom3DItem *>
    QQuickGraphsItem::m_customItems'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QCustom3DItem
    if isinstance(value, (list, tuple)):
      value = QList[QCustom3DItem](value)
    if not isinstance(value, QList[QCustom3DItem]):
      raise TypeException('m_customItems', value, QList[QCustom3DItem])
    #  writes the data member QList<QCustom3DItem *>
    #      QQuickGraphsItem::m_customItems
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem13m_customItems', self._valueOf(value),
    )

  @m_clickedType.SET
  def _setM_clickedType(self, value: QtGraphs3D.ElementType) -> None:
    """
    Writes Qt's data member 'QtGraphs3D::ElementType
    QQuickGraphsItem::m_clickedType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QtGraphs3D.ElementType):
      raise TypeException('m_clickedType', value, QtGraphs3D.ElementType)
    #  writes the data member QtGraphs3D::ElementType
    #      QQuickGraphsItem::m_clickedType
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem13m_clickedType', value.value,
    )

  @m_selectedLabelIndex.SET
  def _setM_selectedLabelIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickGraphsItem::m_selectedLabelIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_selectedLabelIndex', value, int)
    #  writes the data member int QQuickGraphsItem::m_selectedLabelIndex
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem20m_selectedLabelIndex', value,
    )

  @m_selectedCustomItemIndex.SET
  def _setM_selectedCustomItemIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QQuickGraphsItem::m_selectedCustomItemIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_selectedCustomItemIndex', value, int)
    #  writes the data member qsizetype
    #      QQuickGraphsItem::m_selectedCustomItemIndex
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem25m_selectedCustomItemIndex', value,
    )

  @m_margin.SET
  def _setM_margin(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickGraphsItem::m_margin'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_margin', value, int, float)
    #  writes the data member qreal QQuickGraphsItem::m_margin
    self.uglySide.call('ritual_set_16QQuickGraphsItem8m_margin', value)

  @m_cutoffMargin.SET
  def _setM_cutoffMargin(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickGraphsItem::m_cutoffMargin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_cutoffMargin', value, int, float)
    #  writes the data member qreal QQuickGraphsItem::m_cutoffMargin
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem14m_cutoffMargin', value,
    )

  @m_qml.SET
  def _setM_qml(self, value: QQuickGraphsItem) -> None:
    """
    Writes Qt's data member 'QQuickGraphsItem * QQuickGraphsItem::m_qml'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQuickGraphsItem, NoneType)):
      raise TypeException('m_qml', value, QQuickGraphsItem, NoneType)
    #  writes the data member QQuickGraphsItem * QQuickGraphsItem::m_qml
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem5m_qml', self._addressOf(value),
    )

  @m_customView.SET
  def _setM_customView(self, value: QQuick3DViewport) -> None:
    """
    Writes Qt's data member 'QQuick3DViewport *
    QQuickGraphsItem::m_customView'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DViewport
    if not isinstance(value, (QQuick3DViewport, NoneType)):
      raise TypeException('m_customView', value, QQuick3DViewport, NoneType)
    #  writes the data member QQuick3DViewport *
    #      QQuickGraphsItem::m_customView
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem12m_customView',
        self._addressOf(value),
    )

  @m_parentNode.SET
  def _setM_parentNode(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode * QQuickGraphsItem::m_parentNode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DNode
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException('m_parentNode', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode * QQuickGraphsItem::m_parentNode
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem12m_parentNode',
        self._addressOf(value),
    )

  @m_gridGeometryModel.SET
  def _setM_gridGeometryModel(self, value: QQuick3DModel) -> None:
    """
    Writes Qt's data member 'QQuick3DModel *
    QQuickGraphsItem::m_gridGeometryModel'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DModel
    if not isinstance(value, (QQuick3DModel, NoneType)):
      raise TypeException(
          'm_gridGeometryModel', value, QQuick3DModel, NoneType)
    #  writes the data member QQuick3DModel *
    #      QQuickGraphsItem::m_gridGeometryModel
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem19m_gridGeometryModel',
        self._addressOf(value),
    )

  @m_subgridGeometryModel.SET
  def _setM_subgridGeometryModel(self, value: QQuick3DModel) -> None:
    """
    Writes Qt's data member 'QQuick3DModel *
    QQuickGraphsItem::m_subgridGeometryModel'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DModel
    if not isinstance(value, (QQuick3DModel, NoneType)):
      raise TypeException(
          'm_subgridGeometryModel', value, QQuick3DModel, NoneType)
    #  writes the data member QQuick3DModel *
    #      QQuickGraphsItem::m_subgridGeometryModel
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem22m_subgridGeometryModel',
        self._addressOf(value),
    )

  @m_sliceGridGeometryModel.SET
  def _setM_sliceGridGeometryModel(self, value: QQuick3DModel) -> None:
    """
    Writes Qt's data member 'QQuick3DModel *
    QQuickGraphsItem::m_sliceGridGeometryModel'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DModel
    if not isinstance(value, (QQuick3DModel, NoneType)):
      raise TypeException(
          'm_sliceGridGeometryModel', value, QQuick3DModel, NoneType)
    #  writes the data member QQuick3DModel *
    #      QQuickGraphsItem::m_sliceGridGeometryModel
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem24m_sliceGridGeometryModel',
        self._addressOf(value),
    )

  @m_changeTracker.SET
  def _setM_changeTracker(self, value: Abstract3DChangeBitField) -> None:
    """
    Writes Qt's data member 'Abstract3DChangeBitField
    QQuickGraphsItem::m_changeTracker'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import Abstract3DChangeBitField
    if not isinstance(value, Abstract3DChangeBitField):
      raise TypeException('m_changeTracker', value, Abstract3DChangeBitField)
    #  writes the data member Abstract3DChangeBitField
    #      QQuickGraphsItem::m_changeTracker
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem15m_changeTracker',
        self._valueOf(value),
    )

  @m_selectionMode.SET
  def _setM_selectionMode(self, value: QtGraphs3D.SelectionFlags) -> None:
    """
    Writes Qt's data member 'QtGraphs3D::SelectionFlags
    QQuickGraphsItem::m_selectionMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QtGraphs3D.SelectionFlags):
      raise TypeException(
          'm_selectionMode', value, QtGraphs3D.SelectionFlags)
    #  writes the data member QtGraphs3D::SelectionFlags
    #      QQuickGraphsItem::m_selectionMode
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem15m_selectionMode', value.value,
    )

  @m_shadowQuality.SET
  def _setM_shadowQuality(self, value: QtGraphs3D.ShadowQuality) -> None:
    """
    Writes Qt's data member 'QtGraphs3D::ShadowQuality
    QQuickGraphsItem::m_shadowQuality'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QtGraphs3D.ShadowQuality):
      raise TypeException('m_shadowQuality', value, QtGraphs3D.ShadowQuality)
    #  writes the data member QtGraphs3D::ShadowQuality
    #      QQuickGraphsItem::m_shadowQuality
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem15m_shadowQuality', value.value,
    )

  @m_useOrthoProjection.SET
  def _setM_useOrthoProjection(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_useOrthoProjection'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_useOrthoProjection', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_useOrthoProjection
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem20m_useOrthoProjection', value,
    )

  @m_aspectRatio.SET
  def _setM_aspectRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickGraphsItem::m_aspectRatio'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_aspectRatio', value, int, float)
    #  writes the data member qreal QQuickGraphsItem::m_aspectRatio
    self.uglySide.call('ritual_set_16QQuickGraphsItem13m_aspectRatio', value)

  @m_horizontalAspectRatio.SET
  def _setM_horizontalAspectRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickGraphsItem::m_horizontalAspectRatio'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_horizontalAspectRatio', value, int, float)
    #  writes the data member qreal QQuickGraphsItem::m_horizontalAspectRatio
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem23m_horizontalAspectRatio', value,
    )

  @m_optimizationHint.SET
  def _setM_optimizationHint(
      self,
      value: QtGraphs3D.OptimizationHint,
  ) -> None:
    """
    Writes Qt's data member 'QtGraphs3D::OptimizationHint
    QQuickGraphsItem::m_optimizationHint'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QtGraphs3D.OptimizationHint):
      raise TypeException(
          'm_optimizationHint', value, QtGraphs3D.OptimizationHint)
    #  writes the data member QtGraphs3D::OptimizationHint
    #      QQuickGraphsItem::m_optimizationHint
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem18m_optimizationHint', value.value,
    )

  @m_locale.SET
  def _setM_locale(self, value: QLocale) -> None:
    """
    Writes Qt's data member 'QLocale QQuickGraphsItem::m_locale'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QLocale
    if not isinstance(value, QLocale):
      raise TypeException('m_locale', value, QLocale)
    #  writes the data member QLocale QQuickGraphsItem::m_locale
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem8m_locale', self._valueOf(value),
    )

  @m_queriedGraphPosition.SET
  def _setM_queriedGraphPosition(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuickGraphsItem::m_queriedGraphPosition'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_queriedGraphPosition', value, QVector3D)
    #  writes the data member QVector3D
    #      QQuickGraphsItem::m_queriedGraphPosition
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem22m_queriedGraphPosition',
        self._valueOf(value),
    )

  @m_graphPositionQueryPending.SET
  def _setM_graphPositionQueryPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickGraphsItem::m_graphPositionQueryPending'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_graphPositionQueryPending', value, bool)
    #  writes the data member bool
    #      QQuickGraphsItem::m_graphPositionQueryPending
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem27m_graphPositionQueryPending', value,
    )

  @m_graphNode.SET
  def _setM_graphNode(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode * QQuickGraphsItem::m_graphNode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DNode
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException('m_graphNode', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode * QQuickGraphsItem::m_graphNode
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem11m_graphNode', self._addressOf(value),
    )

  @m_background.SET
  def _setM_background(self, value: QQuick3DModel) -> None:
    """
    Writes Qt's data member 'QQuick3DModel * QQuickGraphsItem::m_background'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DModel
    if not isinstance(value, (QQuick3DModel, NoneType)):
      raise TypeException('m_background', value, QQuick3DModel, NoneType)
    #  writes the data member QQuick3DModel * QQuickGraphsItem::m_background
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem12m_background',
        self._addressOf(value),
    )

  @m_backgroundBB.SET
  def _setM_backgroundBB(self, value: QQuick3DModel) -> None:
    """
    Writes Qt's data member 'QQuick3DModel *
    QQuickGraphsItem::m_backgroundBB'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DModel
    if not isinstance(value, (QQuick3DModel, NoneType)):
      raise TypeException('m_backgroundBB', value, QQuick3DModel, NoneType)
    #  writes the data member QQuick3DModel *
    #      QQuickGraphsItem::m_backgroundBB
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem14m_backgroundBB',
        self._addressOf(value),
    )

  @m_backgroundScale.SET
  def _setM_backgroundScale(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode *
    QQuickGraphsItem::m_backgroundScale'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DNode
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException('m_backgroundScale', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode *
    #      QQuickGraphsItem::m_backgroundScale
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem17m_backgroundScale',
        self._addressOf(value),
    )

  @m_backgroundRotation.SET
  def _setM_backgroundRotation(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode *
    QQuickGraphsItem::m_backgroundRotation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DNode
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException(
          'm_backgroundRotation', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode *
    #      QQuickGraphsItem::m_backgroundRotation
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem20m_backgroundRotation',
        self._addressOf(value),
    )

  @m_repeaterX.SET
  def _setM_repeaterX(self, value: QQuick3DRepeater) -> None:
    """
    Writes Qt's data member 'QQuick3DRepeater *
    QQuickGraphsItem::m_repeaterX'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DRepeater
    if not isinstance(value, (QQuick3DRepeater, NoneType)):
      raise TypeException('m_repeaterX', value, QQuick3DRepeater, NoneType)
    #  writes the data member QQuick3DRepeater *
    #      QQuickGraphsItem::m_repeaterX
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem11m_repeaterX', self._addressOf(value),
    )

  @m_repeaterY.SET
  def _setM_repeaterY(self, value: QQuick3DRepeater) -> None:
    """
    Writes Qt's data member 'QQuick3DRepeater *
    QQuickGraphsItem::m_repeaterY'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DRepeater
    if not isinstance(value, (QQuick3DRepeater, NoneType)):
      raise TypeException('m_repeaterY', value, QQuick3DRepeater, NoneType)
    #  writes the data member QQuick3DRepeater *
    #      QQuickGraphsItem::m_repeaterY
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem11m_repeaterY', self._addressOf(value),
    )

  @m_repeaterZ.SET
  def _setM_repeaterZ(self, value: QQuick3DRepeater) -> None:
    """
    Writes Qt's data member 'QQuick3DRepeater *
    QQuickGraphsItem::m_repeaterZ'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DRepeater
    if not isinstance(value, (QQuick3DRepeater, NoneType)):
      raise TypeException('m_repeaterZ', value, QQuick3DRepeater, NoneType)
    #  writes the data member QQuick3DRepeater *
    #      QQuickGraphsItem::m_repeaterZ
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem11m_repeaterZ', self._addressOf(value),
    )

  @m_titleLabelX.SET
  def _setM_titleLabelX(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode * QQuickGraphsItem::m_titleLabelX'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DNode
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException('m_titleLabelX', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode * QQuickGraphsItem::m_titleLabelX
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem13m_titleLabelX',
        self._addressOf(value),
    )

  @m_titleLabelY.SET
  def _setM_titleLabelY(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode * QQuickGraphsItem::m_titleLabelY'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DNode
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException('m_titleLabelY', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode * QQuickGraphsItem::m_titleLabelY
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem13m_titleLabelY',
        self._addressOf(value),
    )

  @m_titleLabelZ.SET
  def _setM_titleLabelZ(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode * QQuickGraphsItem::m_titleLabelZ'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DNode
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException('m_titleLabelZ', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode * QQuickGraphsItem::m_titleLabelZ
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem13m_titleLabelZ',
        self._addressOf(value),
    )

  @m_multiAxesX.SET
  def _setM_multiAxesX(self, value: QList[MultiAxis]) -> None:
    """
    Writes Qt's data member 'QList<QQuickGraphsItem::MultiAxis>
    QQuickGraphsItem::m_multiAxesX'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickGraphsItem.MultiAxis](value)
    if not isinstance(value, QList[QQuickGraphsItem.MultiAxis]):
      raise TypeException(
          'm_multiAxesX', value, QList[QQuickGraphsItem.MultiAxis])
    #  writes the data member QList<MultiAxis> QQuickGraphsItem::m_multiAxesX
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem12m_multiAxesX', self._valueOf(value),
    )

  @m_multiAxesY.SET
  def _setM_multiAxesY(self, value: QList[MultiAxis]) -> None:
    """
    Writes Qt's data member 'QList<QQuickGraphsItem::MultiAxis>
    QQuickGraphsItem::m_multiAxesY'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickGraphsItem.MultiAxis](value)
    if not isinstance(value, QList[QQuickGraphsItem.MultiAxis]):
      raise TypeException(
          'm_multiAxesY', value, QList[QQuickGraphsItem.MultiAxis])
    #  writes the data member QList<MultiAxis> QQuickGraphsItem::m_multiAxesY
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem12m_multiAxesY', self._valueOf(value),
    )

  @m_multiAxesZ.SET
  def _setM_multiAxesZ(self, value: QList[MultiAxis]) -> None:
    """
    Writes Qt's data member 'QList<QQuickGraphsItem::MultiAxis>
    QQuickGraphsItem::m_multiAxesZ'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickGraphsItem.MultiAxis](value)
    if not isinstance(value, QList[QQuickGraphsItem.MultiAxis]):
      raise TypeException(
          'm_multiAxesZ', value, QList[QQuickGraphsItem.MultiAxis])
    #  writes the data member QList<MultiAxis> QQuickGraphsItem::m_multiAxesZ
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem12m_multiAxesZ', self._valueOf(value),
    )

  @m_itemLabel.SET
  def _setM_itemLabel(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem * QQuickGraphsItem::m_itemLabel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('m_itemLabel', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickGraphsItem::m_itemLabel
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem11m_itemLabel', self._addressOf(value),
    )

  @m_sliceItemLabel.SET
  def _setM_sliceItemLabel(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode *
    QQuickGraphsItem::m_sliceItemLabel'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DNode
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException('m_sliceItemLabel', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode *
    #      QQuickGraphsItem::m_sliceItemLabel
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem16m_sliceItemLabel',
        self._addressOf(value),
    )

  @m_sliceView.SET
  def _setM_sliceView(self, value: QQuick3DViewport) -> None:
    """
    Writes Qt's data member 'QQuick3DViewport *
    QQuickGraphsItem::m_sliceView'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DViewport
    if not isinstance(value, (QQuick3DViewport, NoneType)):
      raise TypeException('m_sliceView', value, QQuick3DViewport, NoneType)
    #  writes the data member QQuick3DViewport *
    #      QQuickGraphsItem::m_sliceView
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem11m_sliceView', self._addressOf(value),
    )

  @m_sliceHorizontalLabelRepeater.SET
  def _setM_sliceHorizontalLabelRepeater(
      self,
      value: QQuick3DRepeater,
  ) -> None:
    """
    Writes Qt's data member 'QQuick3DRepeater *
    QQuickGraphsItem::m_sliceHorizontalLabelRepeater'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DRepeater
    if not isinstance(value, (QQuick3DRepeater, NoneType)):
      raise TypeException(
          'm_sliceHorizontalLabelRepeater', value, QQuick3DRepeater, NoneType)
    #  writes the data member QQuick3DRepeater *
    #      QQuickGraphsItem::m_sliceHorizontalLabelRepeater
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem30m_sliceHorizontalLabelRepeater',
        self._addressOf(value),
    )

  @m_sliceVerticalLabelRepeater.SET
  def _setM_sliceVerticalLabelRepeater(
      self,
      value: QQuick3DRepeater,
  ) -> None:
    """
    Writes Qt's data member 'QQuick3DRepeater *
    QQuickGraphsItem::m_sliceVerticalLabelRepeater'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DRepeater
    if not isinstance(value, (QQuick3DRepeater, NoneType)):
      raise TypeException(
          'm_sliceVerticalLabelRepeater', value, QQuick3DRepeater, NoneType)
    #  writes the data member QQuick3DRepeater *
    #      QQuickGraphsItem::m_sliceVerticalLabelRepeater
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem28m_sliceVerticalLabelRepeater',
        self._addressOf(value),
    )

  @m_sliceHorizontalTitleLabel.SET
  def _setM_sliceHorizontalTitleLabel(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode *
    QQuickGraphsItem::m_sliceHorizontalTitleLabel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DNode
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException(
          'm_sliceHorizontalTitleLabel', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode *
    #      QQuickGraphsItem::m_sliceHorizontalTitleLabel
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem27m_sliceHorizontalTitleLabel',
        self._addressOf(value),
    )

  @m_sliceVerticalTitleLabel.SET
  def _setM_sliceVerticalTitleLabel(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode *
    QQuickGraphsItem::m_sliceVerticalTitleLabel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DNode
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException(
          'm_sliceVerticalTitleLabel', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode *
    #      QQuickGraphsItem::m_sliceVerticalTitleLabel
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem25m_sliceVerticalTitleLabel',
        self._addressOf(value),
    )

  @m_cameraTarget.SET
  def _setM_cameraTarget(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode *
    QQuickGraphsItem::m_cameraTarget'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DNode
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException('m_cameraTarget', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode * QQuickGraphsItem::m_cameraTarget
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem14m_cameraTarget',
        self._addressOf(value),
    )

  @m_light.SET
  def _setM_light(self, value: QQuick3DDirectionalLight) -> None:
    """
    Writes Qt's data member 'QQuick3DDirectionalLight *
    QQuickGraphsItem::m_light'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DDirectionalLight
    if not isinstance(value, (QQuick3DDirectionalLight, NoneType)):
      raise TypeException(
          'm_light', value, QQuick3DDirectionalLight, NoneType)
    #  writes the data member QQuick3DDirectionalLight *
    #      QQuickGraphsItem::m_light
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem7m_light', self._addressOf(value),
    )

  @m_pCamera.SET
  def _setM_pCamera(self, value: QQuick3DPerspectiveCamera) -> None:
    """
    Writes Qt's data member 'QQuick3DPerspectiveCamera *
    QQuickGraphsItem::m_pCamera'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DPerspectiveCamera
    if not isinstance(value, (QQuick3DPerspectiveCamera, NoneType)):
      raise TypeException(
          'm_pCamera', value, QQuick3DPerspectiveCamera, NoneType)
    #  writes the data member QQuick3DPerspectiveCamera *
    #      QQuickGraphsItem::m_pCamera
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem9m_pCamera', self._addressOf(value),
    )

  @m_oCamera.SET
  def _setM_oCamera(self, value: QQuick3DOrthographicCamera) -> None:
    """
    Writes Qt's data member 'QQuick3DOrthographicCamera *
    QQuickGraphsItem::m_oCamera'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DOrthographicCamera
    if not isinstance(value, (QQuick3DOrthographicCamera, NoneType)):
      raise TypeException(
          'm_oCamera', value, QQuick3DOrthographicCamera, NoneType)
    #  writes the data member QQuick3DOrthographicCamera *
    #      QQuickGraphsItem::m_oCamera
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem9m_oCamera', self._addressOf(value),
    )

  @m_cachedGeometry.SET
  def _setM_cachedGeometry(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QQuickGraphsItem::m_cachedGeometry'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_cachedGeometry', value, QRectF)
    #  writes the data member QRectF QQuickGraphsItem::m_cachedGeometry
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem16m_cachedGeometry',
        self._valueOf(value),
    )

  @m_renderMode.SET
  def _setM_renderMode(self, value: QtGraphs3D.RenderingMode) -> None:
    """
    Writes Qt's data member 'QtGraphs3D::RenderingMode
    QQuickGraphsItem::m_renderMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QtGraphs3D.RenderingMode):
      raise TypeException('m_renderMode', value, QtGraphs3D.RenderingMode)
    #  writes the data member QtGraphs3D::RenderingMode
    #      QQuickGraphsItem::m_renderMode
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem12m_renderMode', value.value,
    )

  @m_transparencyTechnique.SET
  def _setM_transparencyTechnique(
      self,
      value: QtGraphs3D.TransparencyTechnique,
  ) -> None:
    """
    Writes Qt's data member 'QtGraphs3D::TransparencyTechnique
    QQuickGraphsItem::m_transparencyTechnique'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtGraphs3D.TransparencyTechnique):
      raise TypeException(
          'm_transparencyTechnique', value, QtGraphs3D.TransparencyTechnique)
    #  writes the data member QtGraphs3D::TransparencyTechnique
    #      QQuickGraphsItem::m_transparencyTechnique
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem23m_transparencyTechnique',
        value.value,
    )

  @m_samples.SET
  def _setM_samples(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickGraphsItem::m_samples'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_samples', value, int)
    #  writes the data member int QQuickGraphsItem::m_samples
    self.uglySide.call('ritual_set_16QQuickGraphsItem9m_samples', value)

  @m_windowSamples.SET
  def _setM_windowSamples(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickGraphsItem::m_windowSamples'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_windowSamples', value, int)
    #  writes the data member int QQuickGraphsItem::m_windowSamples
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem15m_windowSamples', value,
    )

  @m_initialisedSize.SET
  def _setM_initialisedSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QQuickGraphsItem::m_initialisedSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_initialisedSize', value, QSize)
    #  writes the data member QSize QQuickGraphsItem::m_initialisedSize
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem17m_initialisedSize',
        self._valueOf(value),
    )

  @m_runningInDesigner.SET
  def _setM_runningInDesigner(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_runningInDesigner'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_runningInDesigner', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_runningInDesigner
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem19m_runningInDesigner', value,
    )

  @m_xFlipped.SET
  def _setM_xFlipped(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_xFlipped'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_xFlipped', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_xFlipped
    self.uglySide.call('ritual_set_16QQuickGraphsItem10m_xFlipped', value)

  @m_yFlipped.SET
  def _setM_yFlipped(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_yFlipped'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_yFlipped', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_yFlipped
    self.uglySide.call('ritual_set_16QQuickGraphsItem10m_yFlipped', value)

  @m_zFlipped.SET
  def _setM_zFlipped(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_zFlipped'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_zFlipped', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_zFlipped
    self.uglySide.call('ritual_set_16QQuickGraphsItem10m_zFlipped', value)

  @m_flipScales.SET
  def _setM_flipScales(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_flipScales'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_flipScales', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_flipScales
    self.uglySide.call('ritual_set_16QQuickGraphsItem12m_flipScales', value)

  @m_horizontalFlipFactor.SET
  def _setM_horizontalFlipFactor(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickGraphsItem::m_horizontalFlipFactor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_horizontalFlipFactor', value, int)
    #  writes the data member int QQuickGraphsItem::m_horizontalFlipFactor
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem22m_horizontalFlipFactor', value,
    )

  @m_isFloorGridInRange.SET
  def _setM_isFloorGridInRange(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_isFloorGridInRange'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isFloorGridInRange', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_isFloorGridInRange
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem20m_isFloorGridInRange', value,
    )

  @m_hasVerticalSegmentLine.SET
  def _setM_hasVerticalSegmentLine(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickGraphsItem::m_hasVerticalSegmentLine'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasVerticalSegmentLine', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_hasVerticalSegmentLine
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem24m_hasVerticalSegmentLine', value,
    )

  @m_scaleWithBackground.SET
  def _setM_scaleWithBackground(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuickGraphsItem::m_scaleWithBackground'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_scaleWithBackground', value, QVector3D)
    #  writes the data member QVector3D
    #      QQuickGraphsItem::m_scaleWithBackground
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem21m_scaleWithBackground',
        self._valueOf(value),
    )

  @m_backgroundScaleMargin.SET
  def _setM_backgroundScaleMargin(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuickGraphsItem::m_backgroundScaleMargin'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_backgroundScaleMargin', value, QVector3D)
    #  writes the data member QVector3D
    #      QQuickGraphsItem::m_backgroundScaleMargin
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem23m_backgroundScaleMargin',
        self._valueOf(value),
    )

  @m_rot.SET
  def _setM_rot(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuickGraphsItem::m_rot'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_rot', value, QVector3D)
    #  writes the data member QVector3D QQuickGraphsItem::m_rot
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem5m_rot', self._valueOf(value),
    )

  @m_scale.SET
  def _setM_scale(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuickGraphsItem::m_scale'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_scale', value, QVector3D)
    #  writes the data member QVector3D QQuickGraphsItem::m_scale
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem7m_scale', self._valueOf(value),
    )

  @m_translate.SET
  def _setM_translate(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuickGraphsItem::m_translate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_translate', value, QVector3D)
    #  writes the data member QVector3D QQuickGraphsItem::m_translate
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem11m_translate', self._valueOf(value),
    )

  @m_labelScale.SET
  def _setM_labelScale(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuickGraphsItem::m_labelScale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_labelScale', value, QVector3D)
    #  writes the data member QVector3D QQuickGraphsItem::m_labelScale
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem12m_labelScale', self._valueOf(value),
    )

  @m_gridOffset.SET
  def _setM_gridOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsItem::m_gridOffset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_gridOffset', value, int, float)
    #  writes the data member float QQuickGraphsItem::m_gridOffset
    self.uglySide.call('ritual_set_16QQuickGraphsItem12m_gridOffset', value)

  @m_lineWidthScaleFactor.SET
  def _setM_lineWidthScaleFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsItem::m_lineWidthScaleFactor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_lineWidthScaleFactor', value, int, float)
    #  writes the data member float QQuickGraphsItem::m_lineWidthScaleFactor
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem22m_lineWidthScaleFactor', value,
    )

  @m_lineLengthScaleFactor.SET
  def _setM_lineLengthScaleFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QQuickGraphsItem::m_lineLengthScaleFactor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_lineLengthScaleFactor', value, int, float)
    #  writes the data member float QQuickGraphsItem::m_lineLengthScaleFactor
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem23m_lineLengthScaleFactor', value,
    )

  @m_labelMargin.SET
  def _setM_labelMargin(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsItem::m_labelMargin'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_labelMargin', value, int, float)
    #  writes the data member float QQuickGraphsItem::m_labelMargin
    self.uglySide.call('ritual_set_16QQuickGraphsItem13m_labelMargin', value)

  @m_itemSelected.SET
  def _setM_itemSelected(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_itemSelected'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_itemSelected', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_itemSelected
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem14m_itemSelected', value,
    )

  @m_sliceEnabled.SET
  def _setM_sliceEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_sliceEnabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_sliceEnabled', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_sliceEnabled
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem14m_sliceEnabled', value,
    )

  @m_sliceActivatedChanged.SET
  def _setM_sliceActivatedChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_sliceActivatedChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_sliceActivatedChanged', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_sliceActivatedChanged
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem23m_sliceActivatedChanged', value,
    )

  @m_primarySubView.SET
  def _setM_primarySubView(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QQuickGraphsItem::m_primarySubView'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_primarySubView', value, QRect)
    #  writes the data member QRect QQuickGraphsItem::m_primarySubView
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem16m_primarySubView',
        self._valueOf(value),
    )

  @m_secondarySubView.SET
  def _setM_secondarySubView(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QQuickGraphsItem::m_secondarySubView'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_secondarySubView', value, QRect)
    #  writes the data member QRect QQuickGraphsItem::m_secondarySubView
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem18m_secondarySubView',
        self._valueOf(value),
    )

  @m_gridUpdated.SET
  def _setM_gridUpdated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_gridUpdated'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_gridUpdated', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_gridUpdated
    self.uglySide.call('ritual_set_16QQuickGraphsItem13m_gridUpdated', value)

  @m_gridLineType.SET
  def _setM_gridLineType(self, value: QtGraphs3D.GridLineType) -> None:
    """
    Writes Qt's data member 'QtGraphs3D::GridLineType
    QQuickGraphsItem::m_gridLineType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QtGraphs3D.GridLineType):
      raise TypeException('m_gridLineType', value, QtGraphs3D.GridLineType)
    #  writes the data member QtGraphs3D::GridLineType
    #      QQuickGraphsItem::m_gridLineType
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem14m_gridLineType', value.value,
    )

  @m_gridLineTypeDirty.SET
  def _setM_gridLineTypeDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_gridLineTypeDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_gridLineTypeDirty', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_gridLineTypeDirty
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem19m_gridLineTypeDirty', value,
    )

  @m_validVolumeSlice.SET
  def _setM_validVolumeSlice(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_validVolumeSlice'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_validVolumeSlice', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_validVolumeSlice
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem18m_validVolumeSlice', value,
    )

  @m_labelPosition.SET
  def _setM_labelPosition(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuickGraphsItem::m_labelPosition'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_labelPosition', value, QVector3D)
    #  writes the data member QVector3D QQuickGraphsItem::m_labelPosition
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem15m_labelPosition',
        self._valueOf(value),
    )

  @m_fontScaled.SET
  def _setM_fontScaled(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuickGraphsItem::m_fontScaled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_fontScaled', value, QVector3D)
    #  writes the data member QVector3D QQuickGraphsItem::m_fontScaled
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem12m_fontScaled', self._valueOf(value),
    )

  @m_labelsNeedupdate.SET
  def _setM_labelsNeedupdate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_labelsNeedupdate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_labelsNeedupdate', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_labelsNeedupdate
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem18m_labelsNeedupdate', value,
    )

  @m_initialZoomLevel.SET
  def _setM_initialZoomLevel(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsItem::m_initialZoomLevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_initialZoomLevel', value, int, float)
    #  writes the data member float QQuickGraphsItem::m_initialZoomLevel
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem18m_initialZoomLevel', value,
    )

  @m_sliceUseOrthoProjection.SET
  def _setM_sliceUseOrthoProjection(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickGraphsItem::m_sliceUseOrthoProjection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_sliceUseOrthoProjection', value, bool)
    #  writes the data member bool
    #      QQuickGraphsItem::m_sliceUseOrthoProjection
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem25m_sliceUseOrthoProjection', value,
    )

  @m_graphWindowList.SET
  def _setM_graphWindowList(
      self,
      value: QHash[QQuickGraphsItem, QQuickWindow],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QQuickGraphsItem *, QQuickWindow *>
    QQuickGraphsItem::m_graphWindowList'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickWindow
    if isinstance(value, (list, tuple)):
      value = QHash[QQuickGraphsItem, QQuickWindow](value)
    if not isinstance(value, QHash[QQuickGraphsItem, QQuickWindow]):
      raise TypeException(
          'm_graphWindowList', value, QHash[QQuickGraphsItem, QQuickWindow])
    #  writes the data member QHash<QQuickGraphsItem *, QQuickWindow *>
    #      QQuickGraphsItem::m_graphWindowList
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem17m_graphWindowList',
        self._valueOf(value),
    )

  @m_pendingCustomItemList.SET
  def _setM_pendingCustomItemList(self, value: QList[QCustom3DItem]) -> None:
    """
    Writes Qt's data member 'QList<QCustom3DItem *>
    QQuickGraphsItem::m_pendingCustomItemList'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QCustom3DItem
    if isinstance(value, (list, tuple)):
      value = QList[QCustom3DItem](value)
    if not isinstance(value, QList[QCustom3DItem]):
      raise TypeException(
          'm_pendingCustomItemList', value, QList[QCustom3DItem])
    #  writes the data member QList<QCustom3DItem *>
    #      QQuickGraphsItem::m_pendingCustomItemList
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem23m_pendingCustomItemList',
        self._valueOf(value),
    )

  @m_currentFps.SET
  def _setM_currentFps(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickGraphsItem::m_currentFps'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currentFps', value, int)
    #  writes the data member int QQuickGraphsItem::m_currentFps
    self.uglySide.call('ritual_set_16QQuickGraphsItem12m_currentFps', value)

  @m_measureFps.SET
  def _setM_measureFps(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_measureFps'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_measureFps', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_measureFps
    self.uglySide.call('ritual_set_16QQuickGraphsItem12m_measureFps', value)

  @m_activePreset.SET
  def _setM_activePreset(self, value: QtGraphs3D.CameraPreset) -> None:
    """
    Writes Qt's data member 'QtGraphs3D::CameraPreset
    QQuickGraphsItem::m_activePreset'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QtGraphs3D.CameraPreset):
      raise TypeException('m_activePreset', value, QtGraphs3D.CameraPreset)
    #  writes the data member QtGraphs3D::CameraPreset
    #      QQuickGraphsItem::m_activePreset
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem14m_activePreset', value.value,
    )

  @m_xRotation.SET
  def _setM_xRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsItem::m_xRotation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_xRotation', value, int, float)
    #  writes the data member float QQuickGraphsItem::m_xRotation
    self.uglySide.call('ritual_set_16QQuickGraphsItem11m_xRotation', value)

  @m_yRotation.SET
  def _setM_yRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsItem::m_yRotation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_yRotation', value, int, float)
    #  writes the data member float QQuickGraphsItem::m_yRotation
    self.uglySide.call('ritual_set_16QQuickGraphsItem11m_yRotation', value)

  @m_minXRotation.SET
  def _setM_minXRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsItem::m_minXRotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minXRotation', value, int, float)
    #  writes the data member float QQuickGraphsItem::m_minXRotation
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem14m_minXRotation', value,
    )

  @m_maxXRotation.SET
  def _setM_maxXRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsItem::m_maxXRotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxXRotation', value, int, float)
    #  writes the data member float QQuickGraphsItem::m_maxXRotation
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem14m_maxXRotation', value,
    )

  @m_minYRotation.SET
  def _setM_minYRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsItem::m_minYRotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minYRotation', value, int, float)
    #  writes the data member float QQuickGraphsItem::m_minYRotation
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem14m_minYRotation', value,
    )

  @m_maxYRotation.SET
  def _setM_maxYRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsItem::m_maxYRotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxYRotation', value, int, float)
    #  writes the data member float QQuickGraphsItem::m_maxYRotation
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem14m_maxYRotation', value,
    )

  @m_wrapXRotation.SET
  def _setM_wrapXRotation(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_wrapXRotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_wrapXRotation', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_wrapXRotation
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem15m_wrapXRotation', value,
    )

  @m_wrapYRotation.SET
  def _setM_wrapYRotation(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_wrapYRotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_wrapYRotation', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_wrapYRotation
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem15m_wrapYRotation', value,
    )

  @m_zoomLevel.SET
  def _setM_zoomLevel(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsItem::m_zoomLevel'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_zoomLevel', value, int, float)
    #  writes the data member float QQuickGraphsItem::m_zoomLevel
    self.uglySide.call('ritual_set_16QQuickGraphsItem11m_zoomLevel', value)

  @m_minZoomLevel.SET
  def _setM_minZoomLevel(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsItem::m_minZoomLevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minZoomLevel', value, int, float)
    #  writes the data member float QQuickGraphsItem::m_minZoomLevel
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem14m_minZoomLevel', value,
    )

  @m_maxZoomLevel.SET
  def _setM_maxZoomLevel(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsItem::m_maxZoomLevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxZoomLevel', value, int, float)
    #  writes the data member float QQuickGraphsItem::m_maxZoomLevel
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem14m_maxZoomLevel', value,
    )

  @m_lightColor.SET
  def _setM_lightColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuickGraphsItem::m_lightColor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_lightColor', value, QColor)
    #  writes the data member QColor QQuickGraphsItem::m_lightColor
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem12m_lightColor', self._valueOf(value),
    )

  @m_ambientLightStrength.SET
  def _setM_ambientLightStrength(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsItem::m_ambientLightStrength'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_ambientLightStrength', value, int, float)
    #  writes the data member float QQuickGraphsItem::m_ambientLightStrength
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem22m_ambientLightStrength', value,
    )

  @m_lightStrength.SET
  def _setM_lightStrength(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsItem::m_lightStrength'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_lightStrength', value, int, float)
    #  writes the data member float QQuickGraphsItem::m_lightStrength
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem15m_lightStrength', value,
    )

  @m_shadowStrength.SET
  def _setM_shadowStrength(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsItem::m_shadowStrength'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_shadowStrength', value, int, float)
    #  writes the data member float QQuickGraphsItem::m_shadowStrength
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem16m_shadowStrength', value,
    )

  @m_lightColorDirty.SET
  def _setM_lightColorDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_lightColorDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_lightColorDirty', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_lightColorDirty
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem17m_lightColorDirty', value,
    )

  @m_ambientLightStrengthDirty.SET
  def _setM_ambientLightStrengthDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickGraphsItem::m_ambientLightStrengthDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_ambientLightStrengthDirty', value, bool)
    #  writes the data member bool
    #      QQuickGraphsItem::m_ambientLightStrengthDirty
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem27m_ambientLightStrengthDirty', value,
    )

  @m_lightStrengthDirty.SET
  def _setM_lightStrengthDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_lightStrengthDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_lightStrengthDirty', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_lightStrengthDirty
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem20m_lightStrengthDirty', value,
    )

  @m_shadowStrengthDirty.SET
  def _setM_shadowStrengthDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_shadowStrengthDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_shadowStrengthDirty', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_shadowStrengthDirty
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem21m_shadowStrengthDirty', value,
    )

  @m_gridUpdate.SET
  def _setM_gridUpdate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsItem::m_gridUpdate'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_gridUpdate', value, bool)
    #  writes the data member bool QQuickGraphsItem::m_gridUpdate
    self.uglySide.call('ritual_set_16QQuickGraphsItem12m_gridUpdate', value)

  @m_requestedTarget.SET
  def _setM_requestedTarget(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuickGraphsItem::m_requestedTarget'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_requestedTarget', value, QVector3D)
    #  writes the data member QVector3D QQuickGraphsItem::m_requestedTarget
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem17m_requestedTarget',
        self._valueOf(value),
    )

  @m_inputHandler.SET
  def _setM_inputHandler(self, value: QGraphsInputHandler) -> None:
    """
    Writes Qt's data member 'QGraphsInputHandler *
    QQuickGraphsItem::m_inputHandler'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGraphsInputHandler
    if not isinstance(value, (QGraphsInputHandler, NoneType)):
      raise TypeException(
          'm_inputHandler', value, QGraphsInputHandler, NoneType)
    #  writes the data member QGraphsInputHandler *
    #      QQuickGraphsItem::m_inputHandler
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem14m_inputHandler',
        self._addressOf(value),
    )

  @m_themes.SET
  def _setM_themes(self, value: QList[QGraphsTheme]) -> None:
    """
    Writes Qt's data member 'QList<QGraphsTheme *>
    QQuickGraphsItem::m_themes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QGraphsTheme](value)
    if not isinstance(value, QList[QGraphsTheme]):
      raise TypeException('m_themes', value, QList[QGraphsTheme])
    #  writes the data member QList<QGraphsTheme *>
    #      QQuickGraphsItem::m_themes
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem8m_themes', self._valueOf(value),
    )

  @m_activeTheme.SET
  def _setM_activeTheme(self, value: QGraphsTheme) -> None:
    """
    Writes Qt's data member 'QGraphsTheme * QQuickGraphsItem::m_activeTheme'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QGraphsTheme, NoneType)):
      raise TypeException('m_activeTheme', value, QGraphsTheme, NoneType)
    #  writes the data member QGraphsTheme * QQuickGraphsItem::m_activeTheme
    self.uglySide.call(
        'ritual_set_16QQuickGraphsItem13m_activeTheme',
        self._addressOf(value),
    )

  @overload(QVector3D)
  def setQueriedGraphPosition(self, position: QVector3D) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setQueriedGraphPosition(QVector3D
    position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setQueriedGraphPosition

    Parameters
    ----------

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::setQueriedGraphPosition(QVector3D position)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem23setQueriedGraphPositionE9QVector3D',
        self._valueOf(position),
    )

  @overload(bool)
  def setGraphPositionQueryPending(self, pending: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setGraphPositionQueryPending(const
    bool &pending)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setGraphPositionQueryPending

    Parameters
    ----------

    pending : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setGraphPositionQueryPending(const bool
    #      &pending)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem28setGraphPositionQueryPendingERKb',
        pending,
    )

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def setAxisX(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setAxisX(QAbstract3DAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#setAxisX

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::setAxisX(QAbstract3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem8setAxisXEP15QAbstract3DAxis',
        self._addressOf(axis),
    )

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def setAxisY(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setAxisY(QAbstract3DAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#setAxisY

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::setAxisY(QAbstract3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem8setAxisYEP15QAbstract3DAxis',
        self._addressOf(axis),
    )

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def setAxisZ(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setAxisZ(QAbstract3DAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#setAxisZ

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::setAxisZ(QAbstract3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem8setAxisZEP15QAbstract3DAxis',
        self._addressOf(axis),
    )

  @overload(QtGraphs3D.RenderingMode)
  def setRenderingMode(self, mode: QtGraphs3D.RenderingMode) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::setRenderingMode(QtGraphs3D::RenderingMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setRenderingMode

    Parameters
    ----------

    mode : QtGraphs3D.RenderingMode
      Passed on as its number.
    """
    #  void QQuickGraphsItem::setRenderingMode(QtGraphs3D::RenderingMode
    #      mode)
    ritual = (
        'ritual_ZN16QQuickGraphsItem16setRenderingModeEN10QtGraphs3D13Rende'
        'ringModeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem16setRenderingModeEN10QtGraphs3D1'
          '3RenderingModeE')
    self.uglySide.call(ritual, mode.value)

  @overload(QtGraphs3D.TransparencyTechnique)
  def setTransparencyTechnique(
      self,
      technique: QtGraphs3D.TransparencyTechnique,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setTransparencyTechnique(QtGraphs3D::
    TransparencyTechnique technique)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setTransparencyTechnique

    Parameters
    ----------

    technique : QtGraphs3D.TransparencyTechnique
      Passed on as its number.
    """
    #  void QQuickGraphsItem::setTransparencyTechnique(QtGraphs3D::
    #      TransparencyTechnique technique)
    ritual = (
        'ritual_ZN16QQuickGraphsItem24setTransparencyTechniqueEN10QtGraphs3'
        'D21TransparencyTechniqueE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem24setTransparencyTechniqueEN10QtG'
          'raphs3D21TransparencyTechniqueE')
    self.uglySide.call(ritual, technique.value)

  @overload(QtGraphs3D.SelectionFlags)
  def setSelectionMode(self, mode: QtGraphs3D.SelectionFlags) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::setSelectionMode(QtGraphs3D::SelectionFlags mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setSelectionMode

    Parameters
    ----------

    mode : QtGraphs3D.SelectionFlags
      Passed on as its number.
    """
    #  void QQuickGraphsItem::setSelectionMode(QtGraphs3D::SelectionFlags
    #      mode)
    ritual = (
        'ritual_ZN16QQuickGraphsItem16setSelectionModeE6QFlagsIN10QtGraphs3'
        'D13SelectionFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem16setSelectionModeE6QFlagsIN10QtG'
          'raphs3D13SelectionFlagEE')
    self.uglySide.call(ritual, mode.value)

  @overload(QtGraphs3D.ShadowQuality)
  def setShadowQuality(self, quality: QtGraphs3D.ShadowQuality) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::setShadowQuality(QtGraphs3D::ShadowQuality quality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setShadowQuality

    Parameters
    ----------

    quality : QtGraphs3D.ShadowQuality
      Passed on as its number.
    """
    #  void QQuickGraphsItem::setShadowQuality(QtGraphs3D::ShadowQuality
    #      quality)
    ritual = (
        'ritual_ZN16QQuickGraphsItem16setShadowQualityEN10QtGraphs3D13Shado'
        'wQualityE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem16setShadowQualityEN10QtGraphs3D1'
          '3ShadowQualityE')
    self.uglySide.call(ritual, quality.value)

  @overload(int)
  def setMsaaSamples(self, samples: int) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setMsaaSamples(int samples)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setMsaaSamples

    Parameters
    ----------

    samples : int
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setMsaaSamples(int samples)
    ritual = 'ritual_ZN16QQuickGraphsItem14setMsaaSamplesEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsItem14setMsaaSamplesEi'
    self.uglySide.call(ritual, samples)

  @overload(QGraphsTheme)
  @overload(NoneType)
  def setTheme(self, theme: Optional[QGraphsTheme]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setTheme(QGraphsTheme *theme)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#setTheme

    Parameters
    ----------

    theme : Optional[QGraphsTheme]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::setTheme(QGraphsTheme *theme)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem8setThemeEP12QGraphsTheme',
        self._addressOf(theme),
    )

  @overload(bool)
  def setSlicingActive(self, isSlicing: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setSlicingActive(bool isSlicing)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setSlicingActive

    Parameters
    ----------

    isSlicing : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setSlicingActive(bool isSlicing)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem16setSlicingActiveEb', isSlicing,
    )

  @overload(bool)
  def setCustomDataDirty(self, dirty: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setCustomDataDirty(bool dirty)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setCustomDataDirty

    Parameters
    ----------

    dirty : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setCustomDataDirty(bool dirty)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem18setCustomDataDirtyEb', dirty,
    )

  @overload(bool)
  def setCustomItemDirty(self, dirty: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setCustomItemDirty(bool dirty)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setCustomItemDirty

    Parameters
    ----------

    dirty : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setCustomItemDirty(bool dirty)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem18setCustomItemDirtyEb', dirty,
    )

  @overload(bool)
  def setMeasureFps(self, enable: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setMeasureFps(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setMeasureFps

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setMeasureFps(bool enable)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem13setMeasureFpsEb', enable,
    )

  @overload(bool)
  def setOrthoProjection(self, enable: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setOrthoProjection(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setOrthoProjection

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setOrthoProjection(bool enable)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem18setOrthoProjectionEb', enable,
    )

  @overload(float)
  def setAspectRatio(self, ratio: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setAspectRatio(qreal ratio)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setAspectRatio

    Parameters
    ----------

    ratio : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setAspectRatio(qreal ratio)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem14setAspectRatioEd', ratio,
    )

  @overload(QtGraphs3D.OptimizationHint)
  def setOptimizationHint(self, hint: QtGraphs3D.OptimizationHint) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::setOptimizationHint(QtGraphs3D::OptimizationHint
    hint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setOptimizationHint

    Parameters
    ----------

    hint : QtGraphs3D.OptimizationHint
      Passed on as its number.
    """
    #  void
    #      QQuickGraphsItem::setOptimizationHint(QtGraphs3D::OptimizationHint
    #      hint)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem19setOptimizationHintEN10QtGraphs3D16Op'
        'timizationHintE',
        hint.value,
    )

  @overload(bool)
  def setPolar(self, enable: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setPolar(bool enable)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#setPolar

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setPolar(bool enable)
    self.uglySide.call('ritual_ZN16QQuickGraphsItem8setPolarEb', enable)

  @overload(float)
  def setLabelMargin(self, offset: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setLabelMargin(float offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setLabelMargin

    Parameters
    ----------

    offset : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setLabelMargin(float offset)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem14setLabelMarginEf', offset,
    )

  @overload(float)
  def setRadialLabelOffset(self, offset: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setRadialLabelOffset(float offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setRadialLabelOffset

    Parameters
    ----------

    offset : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setRadialLabelOffset(float offset)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem20setRadialLabelOffsetEf', offset,
    )

  @overload(float)
  def setHorizontalAspectRatio(self, ratio: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setHorizontalAspectRatio(qreal
    ratio)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setHorizontalAspectRatio

    Parameters
    ----------

    ratio : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setHorizontalAspectRatio(qreal ratio)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem24setHorizontalAspectRatioEd', ratio,
    )

  @overload(QLocale)
  def setLocale(self, locale: QLocale) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setLocale(const QLocale &locale)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#setLocale

    Parameters
    ----------

    locale : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::setLocale(const QLocale &locale)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem9setLocaleERK7QLocale',
        self._valueOf(locale),
    )

  @overload(float)
  def setMargin(self, margin: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setMargin(qreal margin)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#setMargin

    Parameters
    ----------

    margin : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setMargin(qreal margin)
    self.uglySide.call('ritual_ZN16QQuickGraphsItem9setMarginEd', margin)

  @overload(float)
  def setCutoffMargin(self, margin: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setCutoffMargin(qreal margin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setCutoffMargin

    Parameters
    ----------

    margin : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setCutoffMargin(qreal margin)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem15setCutoffMarginEd', margin,
    )

  @overload(QQuick3DNode)
  @overload(NoneType)
  def setCameraTarget(self, target: Optional[QQuick3DNode]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setCameraTarget(QQuick3DNode
    *target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setCameraTarget

    Parameters
    ----------

    target : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::setCameraTarget(QQuick3DNode *target)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem15setCameraTargetEP12QQuick3DNode',
        self._addressOf(target),
    )

  @overload(QQuick3DModel)
  @overload(NoneType)
  def setBackground(self, newBackground: Optional[QQuick3DModel]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setBackground(QQuick3DModel
    *newBackground)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setBackground

    Parameters
    ----------

    newBackground : Optional[QQuick3DModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::setBackground(QQuick3DModel *newBackground)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem13setBackgroundEP13QQuick3DModel',
        self._addressOf(newBackground),
    )

  @overload(bool)
  def setXFlipped(self, xFlipped: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setXFlipped(bool xFlipped)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#setXFlipped

    Parameters
    ----------

    xFlipped : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setXFlipped(bool xFlipped)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem11setXFlippedEb', xFlipped,
    )

  @overload(bool)
  def setYFlipped(self, yFlipped: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setYFlipped(bool yFlipped)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#setYFlipped

    Parameters
    ----------

    yFlipped : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setYFlipped(bool yFlipped)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem11setYFlippedEb', yFlipped,
    )

  @overload(bool)
  def setZFlipped(self, zFlipped: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setZFlipped(bool zFlipped)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#setZFlipped

    Parameters
    ----------

    zFlipped : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setZFlipped(bool zFlipped)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem11setZFlippedEb', zFlipped,
    )

  @overload(QVector3D)
  def setScaleWithBackground(self, scale: QVector3D) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setScaleWithBackground(QVector3D
    scale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setScaleWithBackground

    Parameters
    ----------

    scale : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::setScaleWithBackground(QVector3D scale)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem22setScaleWithBackgroundE9QVector3D',
        self._valueOf(scale),
    )

  @overload(QVector3D)
  def setBackgroundScaleMargin(self, margin: QVector3D) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setBackgroundScaleMargin(QVector3D
    margin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setBackgroundScaleMargin

    Parameters
    ----------

    margin : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::setBackgroundScaleMargin(QVector3D margin)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem24setBackgroundScaleMarginE9QVector3D',
        self._valueOf(margin),
    )

  @overload(QVector3D)
  def setRotation(self, rotation: QVector3D) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setRotation(QVector3D rotation)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#setRotation

    Parameters
    ----------

    rotation : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::setRotation(QVector3D rotation)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem11setRotationE9QVector3D',
        self._valueOf(rotation),
    )

  @overload(QVector3D)
  def setScale(self, scale: QVector3D) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setScale(QVector3D scale)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#setScale

    Parameters
    ----------

    scale : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::setScale(QVector3D scale)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem8setScaleE9QVector3D',
        self._valueOf(scale),
    )

  @overload(QVector3D)
  def setTranslate(self, translate: QVector3D) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setTranslate(QVector3D translate)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#setTranslate

    Parameters
    ----------

    translate : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::setTranslate(QVector3D translate)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem12setTranslateE9QVector3D',
        self._valueOf(translate),
    )

  @overload(float)
  def setLineLengthScaleFactor(self, scaleFactor: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setLineLengthScaleFactor(float
    scaleFactor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setLineLengthScaleFactor

    Parameters
    ----------

    scaleFactor : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setLineLengthScaleFactor(float scaleFactor)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem24setLineLengthScaleFactorEf',
        scaleFactor,
    )

  @overload(float)
  def setLineWidthScaleFactor(self, scaleFactor: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setLineWidthScaleFactor(float
    scaleFactor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setLineWidthScaleFactor

    Parameters
    ----------

    scaleFactor : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setLineWidthScaleFactor(float scaleFactor)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem23setLineWidthScaleFactorEf',
        scaleFactor,
    )

  @overload(QtGraphs3D.CameraPreset)
  def setCameraPreset(self, preset: QtGraphs3D.CameraPreset) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::setCameraPreset(QtGraphs3D::CameraPreset preset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setCameraPreset

    Parameters
    ----------

    preset : QtGraphs3D.CameraPreset
      Passed on as its number.
    """
    #  void QQuickGraphsItem::setCameraPreset(QtGraphs3D::CameraPreset
    #      preset)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem15setCameraPresetEN10QtGraphs3D12Camera'
        'PresetE',
        preset.value,
    )

  @overload(float)
  def setCameraXRotation(self, rotation: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setCameraXRotation(float rotation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setCameraXRotation

    Parameters
    ----------

    rotation : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setCameraXRotation(float rotation)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem18setCameraXRotationEf', rotation,
    )

  @overload(float)
  def setCameraYRotation(self, rotation: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setCameraYRotation(float rotation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setCameraYRotation

    Parameters
    ----------

    rotation : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setCameraYRotation(float rotation)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem18setCameraYRotationEf', rotation,
    )

  @overload(float)
  def setMinCameraXRotation(self, rotation: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setMinCameraXRotation(float
    rotation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setMinCameraXRotation

    Parameters
    ----------

    rotation : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setMinCameraXRotation(float rotation)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem21setMinCameraXRotationEf', rotation,
    )

  @overload(float)
  def setMaxCameraXRotation(self, rotation: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setMaxCameraXRotation(float
    rotation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setMaxCameraXRotation

    Parameters
    ----------

    rotation : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setMaxCameraXRotation(float rotation)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem21setMaxCameraXRotationEf', rotation,
    )

  @overload(float)
  def setMinCameraYRotation(self, rotation: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setMinCameraYRotation(float
    rotation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setMinCameraYRotation

    Parameters
    ----------

    rotation : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setMinCameraYRotation(float rotation)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem21setMinCameraYRotationEf', rotation,
    )

  @overload(float)
  def setMaxCameraYRotation(self, rotation: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setMaxCameraYRotation(float
    rotation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setMaxCameraYRotation

    Parameters
    ----------

    rotation : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setMaxCameraYRotation(float rotation)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem21setMaxCameraYRotationEf', rotation,
    )

  @overload(bool)
  def setZoomAtTargetEnabled(self, enable: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setZoomAtTargetEnabled(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setZoomAtTargetEnabled

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setZoomAtTargetEnabled(bool enable)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem22setZoomAtTargetEnabledEb', enable,
    )

  @overload(bool)
  def setZoomEnabled(self, enable: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setZoomEnabled(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setZoomEnabled

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setZoomEnabled(bool enable)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem14setZoomEnabledEb', enable,
    )

  @overload(bool)
  def setSelectionEnabled(self, enable: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setSelectionEnabled(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setSelectionEnabled

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setSelectionEnabled(bool enable)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem19setSelectionEnabledEb', enable,
    )

  @overload(bool)
  def setRotationEnabled(self, enable: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setRotationEnabled(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setRotationEnabled

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setRotationEnabled(bool enable)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem18setRotationEnabledEb', enable,
    )

  @overload(bool)
  def setPanEnabled(self, enable: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setPanEnabled(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setPanEnabled

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setPanEnabled(bool enable)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem13setPanEnabledEb', enable,
    )

  @overload(QtGraphs3D.DragMode)
  def setDragMode(self, newDragMode: QtGraphs3D.DragMode) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setDragMode(QtGraphs3D::DragMode
    newDragMode)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#setDragMode

    Parameters
    ----------

    newDragMode : QtGraphs3D.DragMode
      Passed on as its number.
    """
    #  void QQuickGraphsItem::setDragMode(QtGraphs3D::DragMode newDragMode)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem11setDragModeEN10QtGraphs3D8DragModeE',
        newDragMode.value,
    )

  def setDefaultInputHandler(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setDefaultInputHandler()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setDefaultInputHandler
    """
    #  void QQuickGraphsItem::setDefaultInputHandler()
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem22setDefaultInputHandlerEv',
    )

  @overload(Qt.MouseButtons)
  def setDragButton(self, button: Qt.MouseButtons) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setDragButton(Qt::MouseButtons
    button)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setDragButton

    Parameters
    ----------

    button : Qt.MouseButtons
      Passed on as its number.
    """
    #  void QQuickGraphsItem::setDragButton(Qt::MouseButtons button)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem13setDragButtonE6QFlagsIN2Qt11MouseButt'
        'onEE',
        button.value,
    )

  @overload(Qt.MouseButtons)
  def setPanButton(self, button: Qt.MouseButtons) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setPanButton(Qt::MouseButtons
    button)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#setPanButton

    Parameters
    ----------

    button : Qt.MouseButtons
      Passed on as its number.
    """
    #  void QQuickGraphsItem::setPanButton(Qt::MouseButtons button)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem12setPanButtonE6QFlagsIN2Qt11MouseButto'
        'nEE',
        button.value,
    )

  @overload(float)
  def setCameraZoomLevel(self, level: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setCameraZoomLevel(float level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setCameraZoomLevel

    Parameters
    ----------

    level : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setCameraZoomLevel(float level)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem18setCameraZoomLevelEf', level,
    )

  @overload(float)
  def setMinCameraZoomLevel(self, level: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setMinCameraZoomLevel(float level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setMinCameraZoomLevel

    Parameters
    ----------

    level : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setMinCameraZoomLevel(float level)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem21setMinCameraZoomLevelEf', level,
    )

  @overload(float)
  def setMaxCameraZoomLevel(self, level: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setMaxCameraZoomLevel(float level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setMaxCameraZoomLevel

    Parameters
    ----------

    level : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setMaxCameraZoomLevel(float level)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem21setMaxCameraZoomLevelEf', level,
    )

  @overload(QVector3D)
  def setCameraTargetPosition(self, target: QVector3D) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setCameraTargetPosition(QVector3D
    target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setCameraTargetPosition

    Parameters
    ----------

    target : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::setCameraTargetPosition(QVector3D target)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem23setCameraTargetPositionE9QVector3D',
        self._valueOf(target),
    )

  @overload(bool)
  def setWrapCameraXRotation(self, wrap: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setWrapCameraXRotation(bool wrap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setWrapCameraXRotation

    Parameters
    ----------

    wrap : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setWrapCameraXRotation(bool wrap)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem22setWrapCameraXRotationEb', wrap,
    )

  @overload(bool)
  def setWrapCameraYRotation(self, wrap: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setWrapCameraYRotation(bool wrap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setWrapCameraYRotation

    Parameters
    ----------

    wrap : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setWrapCameraYRotation(bool wrap)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem22setWrapCameraYRotationEb', wrap,
    )

  @overload(float, float)
  @overload(float, float, float)
  def setCameraPosition(
      self,
      horizontal: float,
      vertical: float,
      zoom: float = 100.0,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setCameraPosition(float horizontal,
    float vertical, float zoom)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setCameraPosition

    Parameters
    ----------

    horizontal : float
      Passed on as it is.

    vertical : float
      Passed on as it is.

    zoom : float
      Passed on as it is. May be left out, as in Qt: it is then 100.0.
    """
    #  void QQuickGraphsItem::setCameraPosition(float horizontal, float
    #      vertical, float zoom)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem17setCameraPositionEfff',
        horizontal, vertical, zoom,
    )

  @overload(bool)
  def setSliceActivatedChanged(self, changed: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setSliceActivatedChanged(bool
    changed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setSliceActivatedChanged

    Parameters
    ----------

    changed : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setSliceActivatedChanged(bool changed)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem24setSliceActivatedChangedEb', changed,
    )

  @overload(int)
  def setHorizontalFlipFactor(self, newHorizontalFlipFactor: int) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setHorizontalFlipFactor(int
    newHorizontalFlipFactor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setHorizontalFlipFactor

    Parameters
    ----------

    newHorizontalFlipFactor : int
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setHorizontalFlipFactor(int
    #      newHorizontalFlipFactor)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem23setHorizontalFlipFactorEi',
        newHorizontalFlipFactor,
    )

  @overload(float)
  def setAmbientLightStrength(self, newAmbientLightStrength: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setAmbientLightStrength(float
    newAmbientLightStrength)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setAmbientLightStrength

    Parameters
    ----------

    newAmbientLightStrength : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setAmbientLightStrength(float
    #      newAmbientLightStrength)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem23setAmbientLightStrengthEf',
        newAmbientLightStrength,
    )

  @overload(float)
  def setLightStrength(self, newLightStrength: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setLightStrength(float
    newLightStrength)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setLightStrength

    Parameters
    ----------

    newLightStrength : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setLightStrength(float newLightStrength)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem16setLightStrengthEf', newLightStrength,
    )

  @overload(float)
  def setShadowStrength(self, newShadowStrength: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setShadowStrength(float
    newShadowStrength)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setShadowStrength

    Parameters
    ----------

    newShadowStrength : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setShadowStrength(float newShadowStrength)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem17setShadowStrengthEf',
        newShadowStrength,
    )

  @overload(QColor)
  def setLightColor(self, newLightColor: QColor) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setLightColor(QColor newLightColor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setLightColor

    Parameters
    ----------

    newLightColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::setLightColor(QColor newLightColor)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem13setLightColorE6QColor',
        self._valueOf(newLightColor),
    )

  @overload(QQuick3DNode)
  @overload(NoneType)
  def setParentNode(self, node: Optional[QQuick3DNode]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setParentNode(QQuick3DNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setParentNode

    Parameters
    ----------

    node : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::setParentNode(QQuick3DNode *node)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem13setParentNodeEP12QQuick3DNode',
        self._addressOf(node),
    )

  @overload(bool)
  def setUserCameraRotationRange(self, userRotationRange: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setUserCameraRotationRange(bool
    userRotationRange)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setUserCameraRotationRange

    Parameters
    ----------

    userRotationRange : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setUserCameraRotationRange(bool
    #      userRotationRange)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem26setUserCameraRotationRangeEb',
        userRotationRange,
    )

  @overload(bool)
  def setFloorGridInRange(self, inRange: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setFloorGridInRange(bool inRange)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setFloorGridInRange

    Parameters
    ----------

    inRange : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setFloorGridInRange(bool inRange)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem19setFloorGridInRangeEb', inRange,
    )

  @overload(bool)
  def setVerticalSegmentLine(self, hasVerticalLine: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setVerticalSegmentLine(bool
    hasVerticalLine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setVerticalSegmentLine

    Parameters
    ----------

    hasVerticalLine : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setVerticalSegmentLine(bool hasVerticalLine)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem22setVerticalSegmentLineEb',
        hasVerticalLine,
    )

  @overload(bool)
  def setItemSelected(self, selected: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setItemSelected(bool selected)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setItemSelected

    Parameters
    ----------

    selected : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setItemSelected(bool selected)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem15setItemSelectedEb', selected,
    )

  @overload(bool)
  def setSliceEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setSliceEnabled(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setSliceEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setSliceEnabled(bool enabled)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem15setSliceEnabledEb', enabled,
    )

  @overload(bool)
  def setSliceOrthoProjection(self, enable: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setSliceOrthoProjection(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setSliceOrthoProjection

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setSliceOrthoProjection(bool enable)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem23setSliceOrthoProjectionEb', enable,
    )

  @overload(bool)
  def setGridUpdated(self, updated: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setGridUpdated(bool updated)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setGridUpdated

    Parameters
    ----------

    updated : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::setGridUpdated(bool updated)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem14setGridUpdatedEb', updated,
    )

  @overload(QAbstract3DAxis.AxisOrientation, QAbstract3DAxis, object)
  @overload(QAbstract3DAxis.AxisOrientation, NoneType, object)
  def setAxisHelper(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      axis: Optional[QAbstract3DAxis],
      axisPtr: object,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::setAxisHelper(QAbstract3DAxis::AxisOrientation
    orientation, QAbstract3DAxis *axis, QAbstract3DAxis **axisPtr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#setAxisHelper

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    axisPtr : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QQuickGraphsItem::setAxisHelper(QAbstract3DAxis::AxisOrientation
    #      orientation, QAbstract3DAxis *axis, QAbstract3DAxis **axisPtr)
    axisPtr = self._memoryOf(axisPtr, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem13setAxisHelperEN15QAbstract3DAxis15Axi'
        'sOrientationEPS0_PS2_',
        orientation.value, self._addressOf(axis), axisPtr[0],
    )

  def setUpCamera(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setUpCamera()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#setUpCamera
    """
    #  void QQuickGraphsItem::setUpCamera()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem11setUpCameraEv')

  def setUpLight(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::setUpLight()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#setUpLight
    """
    #  void QQuickGraphsItem::setUpLight()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem10setUpLightEv')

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
  @overload(QQuickItem)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuickItem] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuickGraphsItem::QQuickGraphsItem(QQuickItem *parent)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#QQuickGraphsItem

    Parameters
    ----------

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickGraphsItem::QQuickGraphsItem(QQuickItem *parent)
    self._noteCreation(QQuickGraphsItem, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN16QQuickGraphsItemC1EP10QQuickItem',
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

  def markDataDirty(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::markDataDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#markDataDirty
    """
    #  void QQuickGraphsItem::markDataDirty()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem13markDataDirtyEv')

  def markSeriesVisualsDirty(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::markSeriesVisualsDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#markSeriesVisualsDirty
    """
    #  void QQuickGraphsItem::markSeriesVisualsDirty()
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem22markSeriesVisualsDirtyEv',
    )

  def markSeriesItemLabelsDirty(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::markSeriesItemLabelsDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#markSeriesItemLabelsDirty
    """
    #  void QQuickGraphsItem::markSeriesItemLabelsDirty()
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem25markSeriesItemLabelsDirtyEv',
    )

  def emitNeedRender(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::emitNeedRender()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#emitNeedRender
    """
    #  void QQuickGraphsItem::emitNeedRender()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem14emitNeedRenderEv')

  @overload(QObject)
  @overload(NoneType)
  def handleAxisTitleChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleAxisTitleChangedBySender(QObject
    *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::handleAxisTitleChangedBySender(QObject *sender)
    ritual = (
        'ritual_ZN16QQuickGraphsItem30handleAxisTitleChangedBySenderEP7QObj'
        'ect')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem30handleAxisTitleChangedBySenderE'
          'P7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisLabelsChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleAxisLabelsChangedBySender(QObject *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::handleAxisLabelsChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN16QQuickGraphsItem31handleAxisLabelsChangedBySenderEP7QOb'
        'ject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem31handleAxisLabelsChangedBySender'
          'EP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisRangeChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleAxisRangeChangedBySender(QObject
    *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::handleAxisRangeChangedBySender(QObject *sender)
    ritual = (
        'ritual_ZN16QQuickGraphsItem30handleAxisRangeChangedBySenderEP7QObj'
        'ect')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem30handleAxisRangeChangedBySenderE'
          'P7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisSegmentCountChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleAxisSegmentCountChangedBySender(QObject
    *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::handleAxisSegmentCountChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN16QQuickGraphsItem37handleAxisSegmentCountChangedBySender'
        'EP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem37handleAxisSegmentCountChangedBy'
          'SenderEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisSubSegmentCountChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleAxisSubSegmentCountChangedBySender(QObject
    *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      QQuickGraphsItem::handleAxisSubSegmentCountChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN16QQuickGraphsItem40handleAxisSubSegmentCountChangedBySen'
        'derEP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem40handleAxisSubSegmentCountChange'
          'dBySenderEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QAbstract3DAxis.AxisOrientation, bool)
  @abstract
  def handleAxisAutoAdjustRangeChangedInOrientation(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      autoAdjust: bool,
  ) -> None:
    """
    Qt's 'void
    QQuickGraphsItem::handleAxisAutoAdjustRangeChangedInOrientation(
    QAbstract3DAxis::AxisOrientation orientation, bool autoAdjust)', an
    abstract method: a class built on QQuickGraphsItem writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    autoAdjust : bool
      Passed on as it is.
    """

  @overload(QObject)
  @overload(NoneType)
  def handleAxisLabelFormatChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleAxisLabelFormatChangedBySender(QObject *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::handleAxisLabelFormatChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN16QQuickGraphsItem36handleAxisLabelFormatChangedBySenderE'
        'P7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem36handleAxisLabelFormatChangedByS'
          'enderEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisReversedChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleAxisReversedChangedBySender(QObject *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::handleAxisReversedChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN16QQuickGraphsItem33handleAxisReversedChangedBySenderEP7Q'
        'Object')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem33handleAxisReversedChangedBySend'
          'erEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisFormatterDirtyBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleAxisFormatterDirtyBySender(QObject *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::handleAxisFormatterDirtyBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN16QQuickGraphsItem32handleAxisFormatterDirtyBySenderEP7QO'
        'bject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem32handleAxisFormatterDirtyBySende'
          'rEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisLabelAutoRotationChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleAxisLabelAutoRotationChangedBySender(QObject
    *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::handleAxisLabelAutoRotationChangedBySender(
    #      QObject *sender)
    ritual = (
        'ritual_ZN16QQuickGraphsItem42handleAxisLabelAutoRotationChangedByS'
        'enderEP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem42handleAxisLabelAutoRotationChan'
          'gedBySenderEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisScaleLabelsByCountChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleAxisScaleLabelsByCountChangedBySender(QObject
    *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::handleAxisScaleLabelsByCountChangedBySender(
    #      QObject *sender)
    ritual = (
        'ritual_ZN16QQuickGraphsItem43handleAxisScaleLabelsByCountChangedBy'
        'SenderEP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem43handleAxisScaleLabelsByCountCha'
          'ngedBySenderEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisLabelSizeChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleAxisLabelSizeChangedBySender(QObject *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::handleAxisLabelSizeChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN16QQuickGraphsItem34handleAxisLabelSizeChangedBySenderEP7'
        'QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem34handleAxisLabelSizeChangedBySen'
          'derEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisTitleVisibilityChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleAxisTitleVisibilityChangedBySender(QObject
    *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      QQuickGraphsItem::handleAxisTitleVisibilityChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN16QQuickGraphsItem40handleAxisTitleVisibilityChangedBySen'
        'derEP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem40handleAxisTitleVisibilityChange'
          'dBySenderEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisLabelVisibilityChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleAxisLabelVisibilityChangedBySender(QObject
    *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      QQuickGraphsItem::handleAxisLabelVisibilityChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN16QQuickGraphsItem40handleAxisLabelVisibilityChangedBySen'
        'derEP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem40handleAxisLabelVisibilityChange'
          'dBySenderEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisTitleFixedChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleAxisTitleFixedChangedBySender(QObject *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::handleAxisTitleFixedChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN16QQuickGraphsItem35handleAxisTitleFixedChangedBySenderEP'
        '7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem35handleAxisTitleFixedChangedBySe'
          'nderEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisTitleOffsetChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleAxisTitleOffsetChangedBySender(QObject *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::handleAxisTitleOffsetChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN16QQuickGraphsItem36handleAxisTitleOffsetChangedBySenderE'
        'P7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem36handleAxisTitleOffsetChangedByS'
          'enderEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleSeriesVisibilityChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleSeriesVisibilityChangedBySender(QObject
    *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::handleSeriesVisibilityChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN16QQuickGraphsItem37handleSeriesVisibilityChangedBySender'
        'EP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem37handleSeriesVisibilityChangedBy'
          'SenderEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @abstract
  def handleLightingModeChanged(self) -> None:
    """
    Qt's 'void QQuickGraphsItem::handleLightingModeChanged()', an abstract
    method: a class built on QQuickGraphsItem writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleLightingModeChanged
    """

  @abstract
  def adjustAxisRanges(self) -> None:
    """
    Qt's 'void QQuickGraphsItem::adjustAxisRanges()', an abstract method: a
    class built on QQuickGraphsItem writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#adjustAxisRanges
    """

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def handleMultiAxisChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleMultiAxisChanged(QAbstract3DAxis
    *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleMultiAxisChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::handleMultiAxisChanged(QAbstract3DAxis *axis)
    ritual = (
        'ritual_ZN16QQuickGraphsItem22handleMultiAxisChangedEP15QAbstract3D'
        'Axis')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem22handleMultiAxisChangedEP15QAbst'
          'ract3DAxis')
    self.uglySide.call(ritual, self._addressOf(axis))

  def handleMultiAxisDirty(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleMultiAxisDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleMultiAxisDirty
    """
    #  void QQuickGraphsItem::handleMultiAxisDirty()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem20handleMultiAxisDirtyEv')

  @overload(QAbstract3DSeries)
  @overload(NoneType)
  def addSeriesInternal(self, series: Optional[QAbstract3DSeries]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::addSeriesInternal(QAbstract3DSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#addSeriesInternal

    Parameters
    ----------

    series : Optional[QAbstract3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::addSeriesInternal(QAbstract3DSeries *series)
    ritual = (
        'ritual_ZN16QQuickGraphsItem17addSeriesInternalEP17QAbstract3DSerie'
        's')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem17addSeriesInternalEP17QAbstract3'
          'DSeries')
    self.uglySide.call(ritual, self._addressOf(series))

  @overload(int, QAbstract3DSeries)
  @overload(int, NoneType)
  def insertSeries(
      self,
      index: int,
      series: Optional[QAbstract3DSeries],
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::insertSeries(qsizetype index,
    QAbstract3DSeries *series)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#insertSeries

    Parameters
    ----------

    index : int
      Passed on as it is.

    series : Optional[QAbstract3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::insertSeries(qsizetype index, QAbstract3DSeries
    #      *series)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem12insertSeriesExP17QAbstract3DSeries',
        index, self._addressOf(series),
    )

  @overload(QAbstract3DSeries)
  @overload(NoneType)
  def removeSeriesInternal(
      self,
      series: Optional[QAbstract3DSeries],
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::removeSeriesInternal(QAbstract3DSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#removeSeriesInternal

    Parameters
    ----------

    series : Optional[QAbstract3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::removeSeriesInternal(QAbstract3DSeries *series)
    ritual = (
        'ritual_ZN16QQuickGraphsItem20removeSeriesInternalEP17QAbstract3DSe'
        'ries')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem20removeSeriesInternalEP17QAbstra'
          'ct3DSeries')
    self.uglySide.call(ritual, self._addressOf(series))

  def seriesList(self) -> QList[QAbstract3DSeries]:
    """
    Calls Qt's 'QList<QAbstract3DSeries *> QQuickGraphsItem::seriesList()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#seriesList

    Returns
    -------

    QList[QAbstract3DSeries]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QAbstract3DSeries *> QQuickGraphsItem::seriesList()
    address = self.uglySide.call('ritual_ZN16QQuickGraphsItem10seriesListEv')
    return QList[QAbstract3DSeries]._cuteOwning(address)

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def addAxis(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::addAxis(QAbstract3DAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#addAxis

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::addAxis(QAbstract3DAxis *axis)
    ritual = 'ritual_ZN16QQuickGraphsItem7addAxisEP15QAbstract3DAxis'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsItem7addAxisEP15QAbstract3DAxis'
    self.uglySide.call(ritual, self._addressOf(axis))

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def releaseAxis(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::releaseAxis(QAbstract3DAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#releaseAxis

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::releaseAxis(QAbstract3DAxis *axis)
    ritual = 'ritual_ZN16QQuickGraphsItem11releaseAxisEP15QAbstract3DAxis'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem11releaseAxisEP15QAbstract3DAxis')
    self.uglySide.call(ritual, self._addressOf(axis))

  @overload(QtGraphs3D.ShadowQuality)
  def doSetShadowQuality(self, quality: QtGraphs3D.ShadowQuality) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::doSetShadowQuality(QtGraphs3D::ShadowQuality quality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#doSetShadowQuality

    Parameters
    ----------

    quality : QtGraphs3D.ShadowQuality
      Passed on as its number.
    """
    #  void QQuickGraphsItem::doSetShadowQuality(QtGraphs3D::ShadowQuality
    #      quality)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem18doSetShadowQualityEN10QtGraphs3D13Sha'
        'dowQualityE',
        quality.value,
    )

  @overload(QGraphsTheme)
  @overload(NoneType)
  def addTheme(self, theme: Optional[QGraphsTheme]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::addTheme(QGraphsTheme *theme)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#addTheme

    Parameters
    ----------

    theme : Optional[QGraphsTheme]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::addTheme(QGraphsTheme *theme)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem8addThemeEP12QGraphsTheme',
        self._addressOf(theme),
    )

  @overload(QGraphsTheme)
  @overload(NoneType)
  def releaseTheme(self, theme: Optional[QGraphsTheme]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::releaseTheme(QGraphsTheme *theme)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#releaseTheme

    Parameters
    ----------

    theme : Optional[QGraphsTheme]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::releaseTheme(QGraphsTheme *theme)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem12releaseThemeEP12QGraphsTheme',
        self._addressOf(theme),
    )

  @overload(QCustom3DItem)
  @overload(NoneType)
  def customTextureImage(self, item: Optional[QCustom3DItem]) -> QImage:
    """
    Calls Qt's 'QImage QQuickGraphsItem::customTextureImage(QCustom3DItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#customTextureImage

    Parameters
    ----------

    item : Optional[QCustom3DItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QQuickGraphsItem::customTextureImage(QCustom3DItem *item)
    address = self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem18customTextureImageEP13QCustom3DItem',
        self._addressOf(item),
    )
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  def scene(self) -> Optional[Q3DScene]:
    """
    Calls Qt's 'Q3DScene *QQuickGraphsItem::scene()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#scene

    Returns
    -------

    Optional[Q3DScene]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Q3DScene *QQuickGraphsItem::scene()
    address = self.uglySide.call('ritual_ZN16QQuickGraphsItem5sceneEv')
    from . import Q3DScene
    return Q3DScene._cuteAt(address)

  @overload(QAbstract3DSeries)
  @overload(NoneType)
  def hasSeries(self, series: Optional[QAbstract3DSeries]) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::hasSeries(QAbstract3DSeries *series)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#hasSeries

    Parameters
    ----------

    series : Optional[QAbstract3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickGraphsItem::hasSeries(QAbstract3DSeries *series)
    ritual = 'ritual_ZN16QQuickGraphsItem9hasSeriesEP17QAbstract3DSeries'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem9hasSeriesEP17QAbstract3DSeries')
    return self.uglySide.call(ritual, self._addressOf(series))

  @abstract
  def clearSelection(self) -> None:
    """
    Qt's 'void QQuickGraphsItem::clearSelection()', an abstract method: a
    class built on QQuickGraphsItem writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#clearSelection
    """

  def deleteCustomItems(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::deleteCustomItems()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#deleteCustomItems
    """
    #  void QQuickGraphsItem::deleteCustomItems()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem17deleteCustomItemsEv')

  @overload(QCustom3DItem)
  @overload(NoneType)
  def deleteCustomItem(self, item: Optional[QCustom3DItem]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::deleteCustomItem(QCustom3DItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#deleteCustomItem

    Parameters
    ----------

    item : Optional[QCustom3DItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::deleteCustomItem(QCustom3DItem *item)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem16deleteCustomItemEP13QCustom3DItem',
        self._addressOf(item),
    )

  @overload(QVector3D)
  def deleteCustomItem(self, position: QVector3D) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::deleteCustomItem(QVector3D position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#deleteCustomItem

    Parameters
    ----------

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::deleteCustomItem(QVector3D position)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem16deleteCustomItemE9QVector3D',
        self._valueOf(position),
    )

  @overload(QCustom3DItem)
  @overload(NoneType)
  def addCustomItem(self, item: Optional[QCustom3DItem]) -> int:
    """
    Calls Qt's 'qsizetype QQuickGraphsItem::addCustomItem(QCustom3DItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#addCustomItem

    Parameters
    ----------

    item : Optional[QCustom3DItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qsizetype QQuickGraphsItem::addCustomItem(QCustom3DItem *item)
    ritual = 'ritual_ZN16QQuickGraphsItem13addCustomItemEP13QCustom3DItem'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem13addCustomItemEP13QCustom3DItem')
    return self.uglySide.call(ritual, self._addressOf(item))

  def removeCustomItems(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::removeCustomItems()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#removeCustomItems
    """
    #  void QQuickGraphsItem::removeCustomItems()
    ritual = 'ritual_ZN16QQuickGraphsItem17removeCustomItemsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsItem17removeCustomItemsEv'
    self.uglySide.call(ritual)

  @overload(QCustom3DItem)
  @overload(NoneType)
  def removeCustomItem(self, item: Optional[QCustom3DItem]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::removeCustomItem(QCustom3DItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#removeCustomItem

    Parameters
    ----------

    item : Optional[QCustom3DItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::removeCustomItem(QCustom3DItem *item)
    ritual = 'ritual_ZN16QQuickGraphsItem16removeCustomItemEP13QCustom3DItem'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem16removeCustomItemEP13QCustom3DIt'
          'em')
    self.uglySide.call(ritual, self._addressOf(item))

  @overload(QVector3D)
  def removeCustomItemAt(self, position: QVector3D) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::removeCustomItemAt(QVector3D
    position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#removeCustomItemAt

    Parameters
    ----------

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::removeCustomItemAt(QVector3D position)
    ritual = 'ritual_ZN16QQuickGraphsItem18removeCustomItemAtE9QVector3D'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem18removeCustomItemAtE9QVector3D')
    self.uglySide.call(ritual, self._valueOf(position))

  @overload(QCustom3DItem)
  @overload(NoneType)
  def releaseCustomItem(self, item: Optional[QCustom3DItem]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::releaseCustomItem(QCustom3DItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#releaseCustomItem

    Parameters
    ----------

    item : Optional[QCustom3DItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::releaseCustomItem(QCustom3DItem *item)
    ritual = (
        'ritual_ZN16QQuickGraphsItem17releaseCustomItemEP13QCustom3DItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem17releaseCustomItemEP13QCustom3DI'
          'tem')
    self.uglySide.call(ritual, self._addressOf(item))

  @overload(QRectF, QRectF)
  def geometryChange(self, newGeometry: QRectF, oldGeometry: QRectF) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::geometryChange(const QRectF
    &newGeometry, const QRectF &oldGeometry)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#geometryChange

    Parameters
    ----------

    newGeometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    oldGeometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::geometryChange(const QRectF &newGeometry, const
    #      QRectF &oldGeometry)
    ritual = 'ritual_ZN16QQuickGraphsItem14geometryChangeERK6QRectFS2_'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsItem14geometryChangeERK6QRectFS2_'
    self.uglySide.call(
        ritual, self._valueOf(newGeometry), self._valueOf(oldGeometry),
    )

  @overload(QSizeF)
  def resizeViewports(self, viewportSize: QSizeF) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::resizeViewports(QSizeF viewportSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#resizeViewports

    Parameters
    ----------

    viewportSize : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::resizeViewports(QSizeF viewportSize)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem15resizeViewportsE6QSizeF',
        self._valueOf(viewportSize),
    )

  @overload(QQuickWindow)
  @overload(NoneType)
  def checkWindowList(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::checkWindowList(QQuickWindow
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#checkWindowList

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::checkWindowList(QQuickWindow *window)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem15checkWindowListEP12QQuickWindow',
        self._addressOf(window),
    )

  def isReady(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::isReady()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#isReady
    """
    #  bool QQuickGraphsItem::isReady()
    return self.uglySide.call('ritual_ZN16QQuickGraphsItem7isReadyEv')

  def cameraTarget(self) -> Optional[QQuick3DNode]:
    """
    Calls Qt's 'QQuick3DNode *QQuickGraphsItem::cameraTarget()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#cameraTarget

    Returns
    -------

    Optional[QQuick3DNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DNode *QQuickGraphsItem::cameraTarget()
    address = self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem12cameraTargetEv',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @overload(str)
  def createQmlCustomMaterial(
      self,
      fileName: str,
  ) -> Optional[QQuick3DCustomMaterial]:
    """
    Calls Qt's 'QQuick3DCustomMaterial
    *QQuickGraphsItem::createQmlCustomMaterial(const QString &fileName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#createQmlCustomMaterial

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QQuick3DCustomMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DCustomMaterial
    #      *QQuickGraphsItem::createQmlCustomMaterial(const QString
    #      &fileName)
    address = self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem23createQmlCustomMaterialERK7QString',
        fileName,
    )
    from ..QtQuick3D import QQuick3DCustomMaterial
    return QQuick3DCustomMaterial._cuteAt(address)

  def createPrincipledMaterial(self) -> Optional[QQuick3DPrincipledMaterial]:
    """
    Calls Qt's 'QQuick3DPrincipledMaterial
    *QQuickGraphsItem::createPrincipledMaterial()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#createPrincipledMaterial

    Returns
    -------

    Optional[QQuick3DPrincipledMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DPrincipledMaterial
    #      *QQuickGraphsItem::createPrincipledMaterial()
    address = self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem24createPrincipledMaterialEv',
    )
    from ..QtQuick3D import QQuick3DPrincipledMaterial
    return QQuick3DPrincipledMaterial._cuteAt(address)

  def itemLabel(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QQuickGraphsItem::itemLabel()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#itemLabel

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickGraphsItem::itemLabel()
    address = self.uglySide.call('ritual_ZN16QQuickGraphsItem9itemLabelEv')
    return QQuickItem._cuteAt(address)

  def sliceItemLabel(self) -> Optional[QQuick3DNode]:
    """
    Calls Qt's 'QQuick3DNode *QQuickGraphsItem::sliceItemLabel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#sliceItemLabel

    Returns
    -------

    Optional[QQuick3DNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DNode *QQuickGraphsItem::sliceItemLabel()
    address = self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem14sliceItemLabelEv',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  def zoomAtTargetEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::zoomAtTargetEnabled()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#zoomAtTargetEnabled
    """
    #  bool QQuickGraphsItem::zoomAtTargetEnabled()
    return self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem19zoomAtTargetEnabledEv',
    )

  def zoomEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::zoomEnabled()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#zoomEnabled
    """
    #  bool QQuickGraphsItem::zoomEnabled()
    return self.uglySide.call('ritual_ZN16QQuickGraphsItem11zoomEnabledEv')

  def selectionEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::selectionEnabled()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#selectionEnabled
    """
    #  bool QQuickGraphsItem::selectionEnabled()
    return self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem16selectionEnabledEv',
    )

  def rotationEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::rotationEnabled()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#rotationEnabled
    """
    #  bool QQuickGraphsItem::rotationEnabled()
    return self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem15rotationEnabledEv',
    )

  def panEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::panEnabled()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#panEnabled
    """
    #  bool QQuickGraphsItem::panEnabled()
    return self.uglySide.call('ritual_ZN16QQuickGraphsItem10panEnabledEv')

  def unsetDefaultInputHandler(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::unsetDefaultInputHandler()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#unsetDefaultInputHandler
    """
    #  void QQuickGraphsItem::unsetDefaultInputHandler()
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem24unsetDefaultInputHandlerEv',
    )

  def unsetDefaultTapHandler(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::unsetDefaultTapHandler()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#unsetDefaultTapHandler
    """
    #  void QQuickGraphsItem::unsetDefaultTapHandler()
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem22unsetDefaultTapHandlerEv',
    )

  def unsetDefaultDragHandler(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::unsetDefaultDragHandler()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#unsetDefaultDragHandler
    """
    #  void QQuickGraphsItem::unsetDefaultDragHandler()
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem23unsetDefaultDragHandlerEv',
    )

  def unsetDefaultWheelHandler(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::unsetDefaultWheelHandler()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#unsetDefaultWheelHandler
    """
    #  void QQuickGraphsItem::unsetDefaultWheelHandler()
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem24unsetDefaultWheelHandlerEv',
    )

  def unsetDefaultPinchHandler(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::unsetDefaultPinchHandler()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#unsetDefaultPinchHandler
    """
    #  void QQuickGraphsItem::unsetDefaultPinchHandler()
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem24unsetDefaultPinchHandlerEv',
    )

  @overload(QPoint)
  def graphPositionAt(self, point: QPoint) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuickGraphsItem::graphPositionAt(QPoint point)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#graphPositionAt

    Parameters
    ----------

    point : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuickGraphsItem::graphPositionAt(QPoint point)
    address = self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem15graphPositionAtE6QPoint',
        self._valueOf(point),
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(QQuick3DRepeater, QColor)
  @overload(NoneType, QColor)
  def changeLabelBackgroundColor(
      self,
      repeater: Optional[QQuick3DRepeater],
      color: QColor,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::changeLabelBackgroundColor(QQuick3DRepeater *repeater,
    QColor color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#changeLabelBackgroundColor

    Parameters
    ----------

    repeater : Optional[QQuick3DRepeater]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::changeLabelBackgroundColor(QQuick3DRepeater
    #      *repeater, QColor color)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem26changeLabelBackgroundColorEP16QQuick3'
        'DRepeater6QColor',
        self._addressOf(repeater), self._valueOf(color),
    )

  @overload(QQuick3DRepeater, bool)
  @overload(NoneType, bool)
  def changeLabelBackgroundVisible(
      self,
      repeater: Optional[QQuick3DRepeater],
      visible: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::changeLabelBackgroundVisible(QQuick3DRepeater
    *repeater, const bool &visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#changeLabelBackgroundVisible

    Parameters
    ----------

    repeater : Optional[QQuick3DRepeater]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    visible : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::changeLabelBackgroundVisible(QQuick3DRepeater
    #      *repeater, const bool &visible)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem28changeLabelBackgroundVisibleEP16QQuic'
        'k3DRepeaterRKb',
        self._addressOf(repeater), visible,
    )

  @overload(QQuick3DRepeater, bool)
  @overload(NoneType, bool)
  def changeLabelBorderVisible(
      self,
      repeater: Optional[QQuick3DRepeater],
      visible: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::changeLabelBorderVisible(QQuick3DRepeater *repeater,
    const bool &visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#changeLabelBorderVisible

    Parameters
    ----------

    repeater : Optional[QQuick3DRepeater]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    visible : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::changeLabelBorderVisible(QQuick3DRepeater
    #      *repeater, const bool &visible)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem24changeLabelBorderVisibleEP16QQuick3DR'
        'epeaterRKb',
        self._addressOf(repeater), visible,
    )

  @overload(QQuick3DRepeater, QColor)
  @overload(NoneType, QColor)
  def changeLabelTextColor(
      self,
      repeater: Optional[QQuick3DRepeater],
      color: QColor,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::changeLabelTextColor(QQuick3DRepeater
    *repeater, QColor color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#changeLabelTextColor

    Parameters
    ----------

    repeater : Optional[QQuick3DRepeater]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::changeLabelTextColor(QQuick3DRepeater
    #      *repeater, QColor color)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem20changeLabelTextColorEP16QQuick3DRepea'
        'ter6QColor',
        self._addressOf(repeater), self._valueOf(color),
    )

  @overload(QQuick3DRepeater, QFont)
  @overload(NoneType, QFont)
  def changeLabelFont(
      self,
      repeater: Optional[QQuick3DRepeater],
      font: QFont,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::changeLabelFont(QQuick3DRepeater
    *repeater, const QFont &font)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#changeLabelFont

    Parameters
    ----------

    repeater : Optional[QQuick3DRepeater]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QQuickGraphsItem::changeLabelFont(QQuick3DRepeater *repeater,
    #      const QFont &font)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem15changeLabelFontEP16QQuick3DRepeaterRK'
        '5QFont',
        self._addressOf(repeater), self._valueOf(font),
    )

  @overload(QQuick3DRepeater, bool)
  @overload(NoneType, bool)
  def changeLabelsVisible(
      self,
      repeater: Optional[QQuick3DRepeater],
      visible: bool,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::changeLabelsVisible(QQuick3DRepeater
    *repeater, const bool &visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#changeLabelsVisible

    Parameters
    ----------

    repeater : Optional[QQuick3DRepeater]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    visible : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::changeLabelsVisible(QQuick3DRepeater *repeater,
    #      const bool &visible)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem19changeLabelsVisibleEP16QQuick3DRepeat'
        'erRKb',
        self._addressOf(repeater), visible,
    )

  @overload(QQuick3DRepeater, QColor)
  @overload(NoneType, QColor)
  def changeGridLineColor(
      self,
      repeater: Optional[QQuick3DRepeater],
      color: QColor,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::changeGridLineColor(QQuick3DRepeater
    *repeater, QColor color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#changeGridLineColor

    Parameters
    ----------

    repeater : Optional[QQuick3DRepeater]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::changeGridLineColor(QQuick3DRepeater *repeater,
    #      QColor color)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem19changeGridLineColorEP16QQuick3DRepeat'
        'er6QColor',
        self._addressOf(repeater), self._valueOf(color),
    )

  def updateTitleLabels(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateTitleLabels()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateTitleLabels
    """
    #  void QQuickGraphsItem::updateTitleLabels()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem17updateTitleLabelsEv')

  @overload(QtGraphs3D.SelectionFlags)
  def updateSelectionMode(self, newMode: QtGraphs3D.SelectionFlags) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::updateSelectionMode(QtGraphs3D::SelectionFlags
    newMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateSelectionMode

    Parameters
    ----------

    newMode : QtGraphs3D.SelectionFlags
      Passed on as its number.
    """
    #  void QQuickGraphsItem::updateSelectionMode(QtGraphs3D::SelectionFlags
    #      newMode)
    ritual = (
        'ritual_ZN16QQuickGraphsItem19updateSelectionModeE6QFlagsIN10QtGrap'
        'hs3D13SelectionFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem19updateSelectionModeE6QFlagsIN10'
          'QtGraphs3D13SelectionFlagEE')
    self.uglySide.call(ritual, newMode.value)

  @overload(QPointF)
  def doPicking(self, point: QPointF) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::doPicking(QPointF point)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#doPicking

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  bool QQuickGraphsItem::doPicking(QPointF point)
    ritual = 'ritual_ZN16QQuickGraphsItem9doPickingE7QPointF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsItem9doPickingE7QPointF'
    return self.uglySide.call(ritual, self._valueOf(point, 'QPointF'))

  @overload(QVector3D, QVector3D)
  def doRayPicking(self, origin: QVector3D, direction: QVector3D) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::doRayPicking(QVector3D origin,
    QVector3D direction)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#doRayPicking

    Parameters
    ----------

    origin : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    direction : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  bool QQuickGraphsItem::doRayPicking(QVector3D origin, QVector3D
    #      direction)
    ritual = 'ritual_ZN16QQuickGraphsItem12doRayPickingE9QVector3DS0_'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsItem12doRayPickingE9QVector3DS0_'
    return self.uglySide.call(
        ritual, self._valueOf(origin), self._valueOf(direction),
    )

  def minimizeMainGraph(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::minimizeMainGraph()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#minimizeMainGraph
    """
    #  void QQuickGraphsItem::minimizeMainGraph()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem17minimizeMainGraphEv')

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  @abstract
  def handleAxisXChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Qt's 'void QQuickGraphsItem::handleAxisXChanged(QAbstract3DAxis *axis)',
    an abstract method: a class built on QQuickGraphsItem writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleAxisXChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  @abstract
  def handleAxisYChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Qt's 'void QQuickGraphsItem::handleAxisYChanged(QAbstract3DAxis *axis)',
    an abstract method: a class built on QQuickGraphsItem writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleAxisYChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  @abstract
  def handleAxisZChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Qt's 'void QQuickGraphsItem::handleAxisZChanged(QAbstract3DAxis *axis)',
    an abstract method: a class built on QQuickGraphsItem writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleAxisZChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  def handleFpsChanged(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleFpsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleFpsChanged
    """
    #  void QQuickGraphsItem::handleFpsChanged()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem16handleFpsChangedEv')

  @overload(QObject)
  @overload(NoneType)
  def windowDestroyed(self, obj: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::windowDestroyed(QObject *obj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#windowDestroyed

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::windowDestroyed(QObject *obj)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem15windowDestroyedEP7QObject',
        self._addressOf(obj, 'QObject'),
    )

  @overload(str)
  def handleAxisTitleChanged(self, title: str) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleAxisTitleChanged(const QString
    &title)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleAxisTitleChanged

    Parameters
    ----------

    title : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickGraphsItem::handleAxisTitleChanged(const QString &title)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem22handleAxisTitleChangedERK7QString',
        title,
    )

  def handleAxisLabelsChanged(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleAxisLabelsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleAxisLabelsChanged
    """
    #  void QQuickGraphsItem::handleAxisLabelsChanged()
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem23handleAxisLabelsChangedEv',
    )

  @overload(float, float)
  def handleAxisRangeChanged(self, min: float, max: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleAxisRangeChanged(float min,
    float max)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleAxisRangeChanged

    Parameters
    ----------

    min : float
      Passed on as it is.

    max : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::handleAxisRangeChanged(float min, float max)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem22handleAxisRangeChangedEff', min, max,
    )

  @overload(int)
  def handleAxisSegmentCountChanged(self, count: int) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleAxisSegmentCountChanged(qsizetype count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void QQuickGraphsItem::handleAxisSegmentCountChanged(qsizetype count)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem29handleAxisSegmentCountChangedEx',
        count,
    )

  @overload(int)
  def handleAxisSubSegmentCountChanged(self, count: int) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleAxisSubSegmentCountChanged(qsizetype count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void QQuickGraphsItem::handleAxisSubSegmentCountChanged(qsizetype
    #      count)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem32handleAxisSubSegmentCountChangedEx',
        count,
    )

  @overload(bool)
  def handleAxisAutoAdjustRangeChanged(self, autoAdjust: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleAxisAutoAdjustRangeChanged(bool
    autoAdjust)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    autoAdjust : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::handleAxisAutoAdjustRangeChanged(bool
    #      autoAdjust)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem32handleAxisAutoAdjustRangeChangedEb',
        autoAdjust,
    )

  @overload(bool)
  def handleAxisScaleLabelsByCountChanged(self, adjust: bool) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleAxisScaleLabelsByCountChanged(bool adjust)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    adjust : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::handleAxisScaleLabelsByCountChanged(bool
    #      adjust)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem35handleAxisScaleLabelsByCountChangedEb',
        adjust,
    )

  @overload(float)
  def handleAxisLabelSizeChanged(self, size: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleAxisLabelSizeChanged(qreal
    size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleAxisLabelSizeChanged

    Parameters
    ----------

    size : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::handleAxisLabelSizeChanged(qreal size)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem26handleAxisLabelSizeChangedEd', size,
    )

  @overload(str)
  def handleAxisLabelFormatChanged(self, format: str) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleAxisLabelFormatChanged(const
    QString &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleAxisLabelFormatChanged

    Parameters
    ----------

    format : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickGraphsItem::handleAxisLabelFormatChanged(const QString
    #      &format)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem28handleAxisLabelFormatChangedERK7QStri'
        'ng',
        format,
    )

  @overload(bool)
  def handleAxisReversedChanged(self, enable: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleAxisReversedChanged(bool
    enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleAxisReversedChanged

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::handleAxisReversedChanged(bool enable)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem25handleAxisReversedChangedEb', enable,
    )

  def handleAxisFormatterDirty(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleAxisFormatterDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleAxisFormatterDirty
    """
    #  void QQuickGraphsItem::handleAxisFormatterDirty()
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem24handleAxisFormatterDirtyEv',
    )

  @overload(float)
  def handleAxisLabelAutoRotationChanged(self, angle: float) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleAxisLabelAutoRotationChanged(float angle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    angle : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::handleAxisLabelAutoRotationChanged(float angle)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem34handleAxisLabelAutoRotationChangedEf',
        angle,
    )

  @overload(bool)
  def handleAxisTitleVisibilityChanged(self, visible: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleAxisTitleVisibilityChanged(bool
    visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::handleAxisTitleVisibilityChanged(bool visible)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem32handleAxisTitleVisibilityChangedEb',
        visible,
    )

  @overload(bool)
  def handleAxisLabelVisibilityChanged(self, visible: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleAxisLabelVisibilityChanged(bool
    visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::handleAxisLabelVisibilityChanged(bool visible)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem32handleAxisLabelVisibilityChangedEb',
        visible,
    )

  @overload(bool)
  def handleAxisTitleFixedChanged(self, fixed: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleAxisTitleFixedChanged(bool
    fixed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleAxisTitleFixedChanged

    Parameters
    ----------

    fixed : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::handleAxisTitleFixedChanged(bool fixed)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem27handleAxisTitleFixedChangedEb', fixed,
    )

  @overload(float)
  def handleAxisTitleOffsetChanged(self, offset: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleAxisTitleOffsetChanged(float
    offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleAxisTitleOffsetChanged

    Parameters
    ----------

    offset : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::handleAxisTitleOffsetChanged(float offset)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem28handleAxisTitleOffsetChangedEf',
        offset,
    )

  @overload(QPoint)
  def handleInputPositionChanged(self, position: QPoint) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleInputPositionChanged(QPoint
    position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleInputPositionChanged

    Parameters
    ----------

    position : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::handleInputPositionChanged(QPoint position)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem26handleInputPositionChangedE6QPoint',
        self._valueOf(position),
    )

  @overload(bool)
  def handleSeriesVisibilityChanged(self, visible: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleSeriesVisibilityChanged(bool
    visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::handleSeriesVisibilityChanged(bool visible)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem29handleSeriesVisibilityChangedEb',
        visible,
    )

  @overload(bool)
  def handleItemLabelVisibleChanged(self, visible: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleItemLabelVisibleChanged(bool
    visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::handleItemLabelVisibleChanged(bool visible)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem29handleItemLabelVisibleChangedEb',
        visible,
    )

  @overload(bool, QObject)
  @overload(bool, NoneType)
  @abstract
  def handleItemLabelVisibleChangedBySender(
      self,
      visible: bool,
      sender: Optional[QObject],
  ) -> None:
    """
    Qt's 'void QQuickGraphsItem::handleItemLabelVisibleChangedBySender(bool
    visible, QObject *sender)', an abstract method: a class built on
    QQuickGraphsItem writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    visible : bool
      Passed on as it is.

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QGraphsTheme.ColorStyle)
  def handleThemeColorStyleChanged(
      self,
      style: QGraphsTheme.ColorStyle,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleThemeColorStyleChanged(QGraphsTheme::ColorStyle
    style)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleThemeColorStyleChanged

    Parameters
    ----------

    style : QGraphsTheme.ColorStyle
      Passed on as its number.
    """
    #  void QQuickGraphsItem::handleThemeColorStyleChanged(QGraphsTheme::
    #      ColorStyle style)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem28handleThemeColorStyleChangedEN12QGrap'
        'hsTheme10ColorStyleE',
        style.value,
    )

  @overload(QList[QColor])
  def handleThemeBaseColorsChanged(self, color: QList[QColor]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleThemeBaseColorsChanged(const
    QList<QColor> &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleThemeBaseColorsChanged

    Parameters
    ----------

    color : QList[QColor]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuickGraphsItem::handleThemeBaseColorsChanged(const
    #      QList<QColor> &color)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem28handleThemeBaseColorsChangedERK5QList'
        'I6QColorE',
        self._valueOf(color),
    )

  @overload(QList[QLinearGradient])
  def handleThemeBaseGradientsChanged(
      self,
      gradient: QList[QLinearGradient],
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleThemeBaseGradientsChanged(const
    QList<QLinearGradient> &gradient)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    gradient : QList[QLinearGradient]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuickGraphsItem::handleThemeBaseGradientsChanged(const
    #      QList<QLinearGradient> &gradient)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem31handleThemeBaseGradientsChangedERK5QL'
        'istI15QLinearGradientE',
        self._valueOf(gradient),
    )

  @overload(QColor)
  def handleThemeSingleHighlightColorChanged(self, color: QColor) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleThemeSingleHighlightColorChanged(QColor color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::handleThemeSingleHighlightColorChanged(QColor
    #      color)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem38handleThemeSingleHighlightColorChange'
        'dE6QColor',
        self._valueOf(color),
    )

  @overload(QLinearGradient)
  def handleThemeSingleHighlightGradientChanged(
      self,
      gradient: QLinearGradient,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleThemeSingleHighlightGradientChanged(const
    QLinearGradient &gradient)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    gradient : QLinearGradient
      Passed on as a value: Qt reads the C++ QLinearGradient, which stays
      Python's own.
    """
    #  void QQuickGraphsItem::handleThemeSingleHighlightGradientChanged(const
    #      QLinearGradient &gradient)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem41handleThemeSingleHighlightGradientCha'
        'ngedERK15QLinearGradient',
        self._valueOf(gradient),
    )

  @overload(QColor)
  def handleThemeMultiHighlightColorChanged(self, color: QColor) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleThemeMultiHighlightColorChanged(QColor color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::handleThemeMultiHighlightColorChanged(QColor
    #      color)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem37handleThemeMultiHighlightColorChanged'
        'E6QColor',
        self._valueOf(color),
    )

  @overload(QLinearGradient)
  def handleThemeMultiHighlightGradientChanged(
      self,
      gradient: QLinearGradient,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleThemeMultiHighlightGradientChanged(const
    QLinearGradient &gradient)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    gradient : QLinearGradient
      Passed on as a value: Qt reads the C++ QLinearGradient, which stays
      Python's own.
    """
    #  void QQuickGraphsItem::handleThemeMultiHighlightGradientChanged(const
    #      QLinearGradient &gradient)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem40handleThemeMultiHighlightGradientChan'
        'gedERK15QLinearGradient',
        self._valueOf(gradient),
    )

  @overload(QGraphsTheme.Theme)
  def handleThemeTypeChanged(self, theme: QGraphsTheme.Theme) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleThemeTypeChanged(QGraphsTheme::Theme theme)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleThemeTypeChanged

    Parameters
    ----------

    theme : QGraphsTheme.Theme
      Passed on as its number.
    """
    #  void QQuickGraphsItem::handleThemeTypeChanged(QGraphsTheme::Theme
    #      theme)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem22handleThemeTypeChangedEN12QGraphsThem'
        'e5ThemeE',
        theme.value,
    )

  @overload(QtGraphs3D.ShadowQuality)
  def handleRequestShadowQuality(
      self,
      quality: QtGraphs3D.ShadowQuality,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleRequestShadowQuality(QtGraphs3D::ShadowQuality
    quality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleRequestShadowQuality

    Parameters
    ----------

    quality : QtGraphs3D.ShadowQuality
      Passed on as its number.
    """
    #  void QQuickGraphsItem::handleRequestShadowQuality(QtGraphs3D::
    #      ShadowQuality quality)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem26handleRequestShadowQualityEN10QtGraph'
        's3D13ShadowQualityE',
        quality.value,
    )

  def updateCustomItem(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateCustomItem()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateCustomItem
    """
    #  void QQuickGraphsItem::updateCustomItem()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem16updateCustomItemEv')

  @overload(QtGraphs3D.SelectionFlags)
  def selectionModeChanged(self, mode: QtGraphs3D.SelectionFlags) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::selectionModeChanged(QtGraphs3D::SelectionFlags mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#selectionModeChanged

    Parameters
    ----------

    mode : QtGraphs3D.SelectionFlags
      Passed on as its number.
    """
    #  void QQuickGraphsItem::selectionModeChanged(QtGraphs3D::SelectionFlags
    #      mode)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem20selectionModeChangedE6QFlagsIN10QtGra'
        'phs3D13SelectionFlagEE',
        mode.value,
    )

  @overload(QtGraphs3D.ShadowQuality)
  def shadowQualityChanged(self, quality: QtGraphs3D.ShadowQuality) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::shadowQualityChanged(QtGraphs3D::ShadowQuality
    quality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#shadowQualityChanged

    Parameters
    ----------

    quality : QtGraphs3D.ShadowQuality
      Passed on as its number.
    """
    #  void QQuickGraphsItem::shadowQualityChanged(QtGraphs3D::ShadowQuality
    #      quality)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem20shadowQualityChangedEN10QtGraphs3D13S'
        'hadowQualityE',
        quality.value,
    )

  @overload(bool)
  def shadowsSupportedChanged(self, supported: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::shadowsSupportedChanged(bool
    supported)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#shadowsSupportedChanged

    Parameters
    ----------

    supported : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::shadowsSupportedChanged(bool supported)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem23shadowsSupportedChangedEb', supported,
    )

  @overload(int)
  def msaaSamplesChanged(self, samples: int) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::msaaSamplesChanged(int samples)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#msaaSamplesChanged

    Parameters
    ----------

    samples : int
      Passed on as it is.
    """
    #  void QQuickGraphsItem::msaaSamplesChanged(int samples)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem18msaaSamplesChangedEi', samples,
    )

  @overload(QGraphsTheme)
  @overload(NoneType)
  def themeChanged(self, theme: Optional[QGraphsTheme]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::themeChanged(QGraphsTheme *theme)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#themeChanged

    Parameters
    ----------

    theme : Optional[QGraphsTheme]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::themeChanged(QGraphsTheme *theme)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem12themeChangedEP12QGraphsTheme',
        self._addressOf(theme),
    )

  @overload(QtGraphs3D.RenderingMode)
  def renderingModeChanged(self, mode: QtGraphs3D.RenderingMode) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::renderingModeChanged(QtGraphs3D::RenderingMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#renderingModeChanged

    Parameters
    ----------

    mode : QtGraphs3D.RenderingMode
      Passed on as its number.
    """
    #  void QQuickGraphsItem::renderingModeChanged(QtGraphs3D::RenderingMode
    #      mode)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem20renderingModeChangedEN10QtGraphs3D13R'
        'enderingModeE',
        mode.value,
    )

  @overload(QtGraphs3D.TransparencyTechnique)
  def transparencyTechniqueChanged(
      self,
      technique: QtGraphs3D.TransparencyTechnique,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::transparencyTechniqueChanged(QtGraphs3D::
    TransparencyTechnique technique)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#transparencyTechniqueChanged

    Parameters
    ----------

    technique : QtGraphs3D.TransparencyTechnique
      Passed on as its number.
    """
    #  void QQuickGraphsItem::transparencyTechniqueChanged(QtGraphs3D::
    #      TransparencyTechnique technique)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem28transparencyTechniqueChangedEN10QtGra'
        'phs3D21TransparencyTechniqueE',
        technique.value,
    )

  @overload(bool)
  def measureFpsChanged(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::measureFpsChanged(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#measureFpsChanged

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::measureFpsChanged(bool enabled)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem17measureFpsChangedEb', enabled,
    )

  @overload(int)
  def currentFpsChanged(self, fps: int) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::currentFpsChanged(int fps)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#currentFpsChanged

    Parameters
    ----------

    fps : int
      Passed on as it is.
    """
    #  void QQuickGraphsItem::currentFpsChanged(int fps)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem17currentFpsChangedEi', fps,
    )

  @overload(QtGraphs3D.ElementType)
  def selectedElementChanged(self, type: QtGraphs3D.ElementType) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::selectedElementChanged(QtGraphs3D::ElementType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#selectedElementChanged

    Parameters
    ----------

    type : QtGraphs3D.ElementType
      Passed on as its number.
    """
    #  void QQuickGraphsItem::selectedElementChanged(QtGraphs3D::ElementType
    #      type)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem22selectedElementChangedEN10QtGraphs3D1'
        '1ElementTypeE',
        type.value,
    )

  @overload(bool)
  def orthoProjectionChanged(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::orthoProjectionChanged(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#orthoProjectionChanged

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::orthoProjectionChanged(bool enabled)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem22orthoProjectionChangedEb', enabled,
    )

  @overload(float)
  def aspectRatioChanged(self, ratio: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::aspectRatioChanged(qreal ratio)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#aspectRatioChanged

    Parameters
    ----------

    ratio : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::aspectRatioChanged(qreal ratio)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem18aspectRatioChangedEd', ratio,
    )

  @overload(QtGraphs3D.OptimizationHint)
  def optimizationHintChanged(
      self,
      hint: QtGraphs3D.OptimizationHint,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::optimizationHintChanged(QtGraphs3D::OptimizationHint
    hint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#optimizationHintChanged

    Parameters
    ----------

    hint : QtGraphs3D.OptimizationHint
      Passed on as its number.
    """
    #  void QQuickGraphsItem::optimizationHintChanged(QtGraphs3D::
    #      OptimizationHint hint)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem23optimizationHintChangedEN10QtGraphs3D'
        '16OptimizationHintE',
        hint.value,
    )

  @overload(bool)
  def polarChanged(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::polarChanged(bool enabled)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#polarChanged

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::polarChanged(bool enabled)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem12polarChangedEb', enabled,
    )

  @overload(float)
  def labelMarginChanged(self, margin: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::labelMarginChanged(float margin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#labelMarginChanged

    Parameters
    ----------

    margin : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::labelMarginChanged(float margin)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem18labelMarginChangedEf', margin,
    )

  @overload(float)
  def radialLabelOffsetChanged(self, offset: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::radialLabelOffsetChanged(float
    offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#radialLabelOffsetChanged

    Parameters
    ----------

    offset : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::radialLabelOffsetChanged(float offset)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem24radialLabelOffsetChangedEf', offset,
    )

  @overload(float)
  def horizontalAspectRatioChanged(self, ratio: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::horizontalAspectRatioChanged(qreal
    ratio)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#horizontalAspectRatioChanged

    Parameters
    ----------

    ratio : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::horizontalAspectRatioChanged(qreal ratio)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem28horizontalAspectRatioChangedEd', ratio,
    )

  @overload(QLocale)
  def localeChanged(self, locale: QLocale) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::localeChanged(const QLocale &locale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#localeChanged

    Parameters
    ----------

    locale : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::localeChanged(const QLocale &locale)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem13localeChangedERK7QLocale',
        self._valueOf(locale),
    )

  @overload(QVector3D)
  def queriedGraphPositionChanged(self, data: QVector3D) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::queriedGraphPositionChanged(QVector3D
    data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#queriedGraphPositionChanged

    Parameters
    ----------

    data : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::queriedGraphPositionChanged(QVector3D data)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem27queriedGraphPositionChangedE9QVector3'
        'D',
        self._valueOf(data),
    )

  @overload(float)
  def marginChanged(self, margin: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::marginChanged(qreal margin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#marginChanged

    Parameters
    ----------

    margin : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::marginChanged(qreal margin)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem13marginChangedEd', margin,
    )

  @overload(float)
  def cutoffMarginChanged(self, newMargin: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::cutoffMarginChanged(qreal newMargin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#cutoffMarginChanged

    Parameters
    ----------

    newMargin : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::cutoffMarginChanged(qreal newMargin)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem19cutoffMarginChangedEd', newMargin,
    )

  @overload(QtGraphs3D.CameraPreset)
  def cameraPresetChanged(self, preset: QtGraphs3D.CameraPreset) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::cameraPresetChanged(QtGraphs3D::CameraPreset preset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#cameraPresetChanged

    Parameters
    ----------

    preset : QtGraphs3D.CameraPreset
      Passed on as its number.
    """
    #  void QQuickGraphsItem::cameraPresetChanged(QtGraphs3D::CameraPreset
    #      preset)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem19cameraPresetChangedEN10QtGraphs3D12Ca'
        'meraPresetE',
        preset.value,
    )

  @overload(float)
  def cameraXRotationChanged(self, rotation: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::cameraXRotationChanged(float
    rotation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#cameraXRotationChanged

    Parameters
    ----------

    rotation : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::cameraXRotationChanged(float rotation)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem22cameraXRotationChangedEf', rotation,
    )

  @overload(float)
  def cameraYRotationChanged(self, rotation: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::cameraYRotationChanged(float
    rotation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#cameraYRotationChanged

    Parameters
    ----------

    rotation : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::cameraYRotationChanged(float rotation)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem22cameraYRotationChangedEf', rotation,
    )

  @overload(float)
  def cameraZoomLevelChanged(self, zoomLevel: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::cameraZoomLevelChanged(float
    zoomLevel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#cameraZoomLevelChanged

    Parameters
    ----------

    zoomLevel : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::cameraZoomLevelChanged(float zoomLevel)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem22cameraZoomLevelChangedEf', zoomLevel,
    )

  @overload(QVector3D)
  def cameraTargetPositionChanged(self, target: QVector3D) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::cameraTargetPositionChanged(QVector3D
    target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#cameraTargetPositionChanged

    Parameters
    ----------

    target : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::cameraTargetPositionChanged(QVector3D target)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem27cameraTargetPositionChangedE9QVector3'
        'D',
        self._valueOf(target),
    )

  @overload(float)
  def minCameraZoomLevelChanged(self, zoomLevel: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::minCameraZoomLevelChanged(float
    zoomLevel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#minCameraZoomLevelChanged

    Parameters
    ----------

    zoomLevel : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::minCameraZoomLevelChanged(float zoomLevel)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem25minCameraZoomLevelChangedEf',
        zoomLevel,
    )

  @overload(float)
  def maxCameraZoomLevelChanged(self, zoomLevel: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::maxCameraZoomLevelChanged(float
    zoomLevel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#maxCameraZoomLevelChanged

    Parameters
    ----------

    zoomLevel : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::maxCameraZoomLevelChanged(float zoomLevel)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem25maxCameraZoomLevelChangedEf',
        zoomLevel,
    )

  @overload(float)
  def minCameraXRotationChanged(self, rotation: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::minCameraXRotationChanged(float
    rotation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#minCameraXRotationChanged

    Parameters
    ----------

    rotation : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::minCameraXRotationChanged(float rotation)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem25minCameraXRotationChangedEf', rotation,
    )

  @overload(float)
  def minCameraYRotationChanged(self, rotation: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::minCameraYRotationChanged(float
    rotation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#minCameraYRotationChanged

    Parameters
    ----------

    rotation : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::minCameraYRotationChanged(float rotation)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem25minCameraYRotationChangedEf', rotation,
    )

  @overload(float)
  def maxCameraXRotationChanged(self, rotation: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::maxCameraXRotationChanged(float
    rotation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#maxCameraXRotationChanged

    Parameters
    ----------

    rotation : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::maxCameraXRotationChanged(float rotation)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem25maxCameraXRotationChangedEf', rotation,
    )

  @overload(float)
  def maxCameraYRotationChanged(self, rotation: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::maxCameraYRotationChanged(float
    rotation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#maxCameraYRotationChanged

    Parameters
    ----------

    rotation : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::maxCameraYRotationChanged(float rotation)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem25maxCameraYRotationChangedEf', rotation,
    )

  @overload(bool)
  def wrapCameraXRotationChanged(self, wrap: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::wrapCameraXRotationChanged(bool
    wrap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#wrapCameraXRotationChanged

    Parameters
    ----------

    wrap : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::wrapCameraXRotationChanged(bool wrap)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem26wrapCameraXRotationChangedEb', wrap,
    )

  @overload(bool)
  def wrapCameraYRotationChanged(self, wrap: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::wrapCameraYRotationChanged(bool
    wrap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#wrapCameraYRotationChanged

    Parameters
    ----------

    wrap : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::wrapCameraYRotationChanged(bool wrap)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem26wrapCameraYRotationChangedEb', wrap,
    )

  def needRender(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::needRender()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#needRender
    """
    #  void QQuickGraphsItem::needRender()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem10needRenderEv')

  def themeTypeChanged(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::themeTypeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#themeTypeChanged
    """
    #  void QQuickGraphsItem::themeTypeChanged()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem16themeTypeChangedEv')

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def axisXChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::axisXChanged(QAbstract3DAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#axisXChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::axisXChanged(QAbstract3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem12axisXChangedEP15QAbstract3DAxis',
        self._addressOf(axis),
    )

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def axisYChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::axisYChanged(QAbstract3DAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#axisYChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::axisYChanged(QAbstract3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem12axisYChangedEP15QAbstract3DAxis',
        self._addressOf(axis),
    )

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def axisZChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::axisZChanged(QAbstract3DAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#axisZChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::axisZChanged(QAbstract3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem12axisZChangedEP15QAbstract3DAxis',
        self._addressOf(axis),
    )

  @overload(QGraphsTheme)
  @overload(NoneType)
  def activeThemeChanged(self, activeTheme: Optional[QGraphsTheme]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::activeThemeChanged(QGraphsTheme
    *activeTheme)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#activeThemeChanged

    Parameters
    ----------

    activeTheme : Optional[QGraphsTheme]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::activeThemeChanged(QGraphsTheme *activeTheme)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem18activeThemeChangedEP12QGraphsTheme',
        self._addressOf(activeTheme),
    )

  @overload(QEventPoint, Qt.MouseButton)
  def tapped(self, eventPoint: QEventPoint, button: Qt.MouseButton) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::tapped(QEventPoint eventPoint,
    Qt::MouseButton button)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#tapped

    Parameters
    ----------

    eventPoint : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.

    button : Qt.MouseButton
      Passed on as its number.
    """
    #  void QQuickGraphsItem::tapped(QEventPoint eventPoint, Qt::MouseButton
    #      button)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem6tappedE11QEventPointN2Qt11MouseButtonE',
        self._valueOf(eventPoint), button.value,
    )

  @overload(QEventPoint, Qt.MouseButton)
  def doubleTapped(
      self,
      eventPoint: QEventPoint,
      button: Qt.MouseButton,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::doubleTapped(QEventPoint eventPoint,
    Qt::MouseButton button)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#doubleTapped

    Parameters
    ----------

    eventPoint : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.

    button : Qt.MouseButton
      Passed on as its number.
    """
    #  void QQuickGraphsItem::doubleTapped(QEventPoint eventPoint,
    #      Qt::MouseButton button)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem12doubleTappedE11QEventPointN2Qt11Mouse'
        'ButtonE',
        self._valueOf(eventPoint), button.value,
    )

  def longPressed(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::longPressed()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#longPressed
    """
    #  void QQuickGraphsItem::longPressed()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem11longPressedEv')

  @overload(QVector2D)
  def dragged(self, delta: QVector2D) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::dragged(QVector2D delta)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#dragged

    Parameters
    ----------

    delta : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::dragged(QVector2D delta)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem7draggedE9QVector2D',
        self._valueOf(delta),
    )

  @overload(QQuickWheelEvent)
  @overload(NoneType)
  def wheel(self, event: Optional[QQuickWheelEvent]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::wheel(QQuickWheelEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#wheel

    Parameters
    ----------

    event : Optional[QQuickWheelEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::wheel(QQuickWheelEvent *event)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem5wheelEP16QQuickWheelEvent',
        self._addressOf(event),
    )

  @overload(float)
  def pinch(self, delta: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::pinch(qreal delta)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#pinch

    Parameters
    ----------

    delta : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::pinch(qreal delta)
    self.uglySide.call('ritual_ZN16QQuickGraphsItem5pinchEd', delta)

  @overload(QPoint)
  def mouseMove(self, mousePos: QPoint) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::mouseMove(QPoint mousePos)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#mouseMove

    Parameters
    ----------

    mousePos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::mouseMove(QPoint mousePos)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem9mouseMoveE6QPoint',
        self._valueOf(mousePos),
    )

  @overload(bool)
  def zoomEnabledChanged(self, enable: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::zoomEnabledChanged(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#zoomEnabledChanged

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::zoomEnabledChanged(bool enable)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem18zoomEnabledChangedEb', enable,
    )

  @overload(bool)
  def zoomAtTargetEnabledChanged(self, enable: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::zoomAtTargetEnabledChanged(bool
    enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#zoomAtTargetEnabledChanged

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::zoomAtTargetEnabledChanged(bool enable)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem26zoomAtTargetEnabledChangedEb', enable,
    )

  @overload(bool)
  def rotationEnabledChanged(self, enable: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::rotationEnabledChanged(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#rotationEnabledChanged

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::rotationEnabledChanged(bool enable)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem22rotationEnabledChangedEb', enable,
    )

  @overload(bool)
  def panEnabledChanged(self, enable: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::panEnabledChanged(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#panEnabledChanged

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::panEnabledChanged(bool enable)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem17panEnabledChangedEb', enable,
    )

  @overload(QtGraphs3D.DragMode)
  def dragModeChanged(self, newDragMode: QtGraphs3D.DragMode) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::dragModeChanged(QtGraphs3D::DragMode
    newDragMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#dragModeChanged

    Parameters
    ----------

    newDragMode : QtGraphs3D.DragMode
      Passed on as its number.
    """
    #  void QQuickGraphsItem::dragModeChanged(QtGraphs3D::DragMode
    #      newDragMode)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem15dragModeChangedEN10QtGraphs3D8DragMod'
        'eE',
        newDragMode.value,
    )

  @overload(bool)
  def selectionEnabledChanged(self, enable: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::selectionEnabledChanged(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#selectionEnabledChanged

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::selectionEnabledChanged(bool enable)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem23selectionEnabledChangedEb', enable,
    )

  def ambientLightStrengthChanged(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::ambientLightStrengthChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#ambientLightStrengthChanged
    """
    #  void QQuickGraphsItem::ambientLightStrengthChanged()
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem27ambientLightStrengthChangedEv',
    )

  def lightStrengthChanged(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::lightStrengthChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#lightStrengthChanged
    """
    #  void QQuickGraphsItem::lightStrengthChanged()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem20lightStrengthChangedEv')

  def shadowStrengthChanged(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::shadowStrengthChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#shadowStrengthChanged
    """
    #  void QQuickGraphsItem::shadowStrengthChanged()
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem21shadowStrengthChangedEv',
    )

  def lightColorChanged(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::lightColorChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#lightColorChanged
    """
    #  void QQuickGraphsItem::lightColorChanged()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem17lightColorChangedEv')

  def gridLineTypeChanged(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::gridLineTypeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#gridLineTypeChanged
    """
    #  void QQuickGraphsItem::gridLineTypeChanged()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem19gridLineTypeChangedEv')

  @overload(QEvent)
  @overload(NoneType)
  def event(self, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::event(QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#event

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickGraphsItem::event(QEvent *event)
    ritual = 'ritual_ZN16QQuickGraphsItem5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsItem5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(event))

  def handleWindowChanged(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleWindowChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleWindowChanged
    """
    #  void QQuickGraphsItem::handleWindowChanged()
    ritual = 'ritual_ZN16QQuickGraphsItem19handleWindowChangedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsItem19handleWindowChangedEv'
    self.uglySide.call(ritual)

  @overload(QQuickItem.ItemChange, QQuickItem.ItemChangeData)
  def itemChange(
      self,
      change: QQuickItem.ItemChange,
      value: QQuickItem.ItemChangeData,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::itemChange(ItemChange change, const
    ItemChangeData &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#itemChange

    Parameters
    ----------

    change : QQuickItem.ItemChange
      Passed on as its number.

    value : QQuickItem.ItemChangeData
      Passed on as a value: Qt reads the C++ QQuickItem::ItemChangeData,
      which stays Python's own.
    """
    #  void QQuickGraphsItem::itemChange(ItemChange change, const
    #      ItemChangeData &value)
    ritual = (
        'ritual_ZN16QQuickGraphsItem10itemChangeEN10QQuickItem10ItemChangeE'
        'RKNS0_14ItemChangeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem10itemChangeEN10QQuickItem10ItemC'
          'hangeERKNS0_14ItemChangeDataE')
    self.uglySide.call(ritual, change.value, self._valueOf(value))

  def updateWindowParameters(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateWindowParameters()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateWindowParameters
    """
    #  void QQuickGraphsItem::updateWindowParameters()
    ritual = 'ritual_ZN16QQuickGraphsItem22updateWindowParametersEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsItem22updateWindowParametersEv'
    self.uglySide.call(ritual)

  @overload(QtGraphs3D.SelectionFlags)
  def handleSelectionModeChange(
      self,
      mode: QtGraphs3D.SelectionFlags,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleSelectionModeChange(QtGraphs3D::SelectionFlags
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleSelectionModeChange

    Parameters
    ----------

    mode : QtGraphs3D.SelectionFlags
      Passed on as its number.
    """
    #  void QQuickGraphsItem::handleSelectionModeChange(QtGraphs3D::
    #      SelectionFlags mode)
    ritual = (
        'ritual_ZN16QQuickGraphsItem25handleSelectionModeChangeE6QFlagsIN10'
        'QtGraphs3D13SelectionFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem25handleSelectionModeChangeE6QFla'
          'gsIN10QtGraphs3D13SelectionFlagEE')
    self.uglySide.call(ritual, mode.value)

  @overload(QtGraphs3D.ShadowQuality)
  def handleShadowQualityChange(
      self,
      quality: QtGraphs3D.ShadowQuality,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleShadowQualityChange(QtGraphs3D::ShadowQuality
    quality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleShadowQualityChange

    Parameters
    ----------

    quality : QtGraphs3D.ShadowQuality
      Passed on as its number.
    """
    #  void QQuickGraphsItem::handleShadowQualityChange(QtGraphs3D::
    #      ShadowQuality quality)
    ritual = (
        'ritual_ZN16QQuickGraphsItem25handleShadowQualityChangeEN10QtGraphs'
        '3D13ShadowQualityE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem25handleShadowQualityChangeEN10Qt'
          'Graphs3D13ShadowQualityE')
    self.uglySide.call(ritual, quality.value)

  @overload(QtGraphs3D.ElementType)
  def handleSelectedElementChange(
      self,
      type: QtGraphs3D.ElementType,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleSelectedElementChange(QtGraphs3D::ElementType
    type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleSelectedElementChange

    Parameters
    ----------

    type : QtGraphs3D.ElementType
      Passed on as its number.
    """
    #  void QQuickGraphsItem::handleSelectedElementChange(QtGraphs3D::
    #      ElementType type)
    ritual = (
        'ritual_ZN16QQuickGraphsItem27handleSelectedElementChangeEN10QtGrap'
        'hs3D11ElementTypeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem27handleSelectedElementChangeEN10'
          'QtGraphs3D11ElementTypeE')
    self.uglySide.call(ritual, type.value)

  @overload(QtGraphs3D.OptimizationHint)
  def handleOptimizationHintChange(
      self,
      hint: QtGraphs3D.OptimizationHint,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleOptimizationHintChange(QtGraphs3D::
    OptimizationHint hint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleOptimizationHintChange

    Parameters
    ----------

    hint : QtGraphs3D.OptimizationHint
      Passed on as its number.
    """
    #  void QQuickGraphsItem::handleOptimizationHintChange(QtGraphs3D::
    #      OptimizationHint hint)
    ritual = (
        'ritual_ZN16QQuickGraphsItem28handleOptimizationHintChangeEN10QtGra'
        'phs3D16OptimizationHintE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem28handleOptimizationHintChangeEN1'
          '0QtGraphs3D16OptimizationHintE')
    self.uglySide.call(ritual, hint.value)

  @overload(QKeyEvent)
  @overload(NoneType)
  def keyPressEvent(self, ev: Optional[QKeyEvent]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::keyPressEvent(QKeyEvent *ev)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#keyPressEvent

    Parameters
    ----------

    ev : Optional[QKeyEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::keyPressEvent(QKeyEvent *ev)
    ritual = 'ritual_ZN16QQuickGraphsItem13keyPressEventEP9QKeyEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsItem13keyPressEventEP9QKeyEvent'
    self.uglySide.call(ritual, self._addressOf(ev))

  def handleThemeTypeChange(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleThemeTypeChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleThemeTypeChange
    """
    #  void QQuickGraphsItem::handleThemeTypeChange()
    ritual = 'ritual_ZN16QQuickGraphsItem21handleThemeTypeChangeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsItem21handleThemeTypeChangeEv'
    self.uglySide.call(ritual)

  def handleParentWidthChange(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleParentWidthChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleParentWidthChange
    """
    #  void QQuickGraphsItem::handleParentWidthChange()
    ritual = 'ritual_ZN16QQuickGraphsItem23handleParentWidthChangeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsItem23handleParentWidthChangeEv'
    self.uglySide.call(ritual)

  def handleParentHeightChange(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleParentHeightChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleParentHeightChange
    """
    #  void QQuickGraphsItem::handleParentHeightChange()
    ritual = 'ritual_ZN16QQuickGraphsItem24handleParentHeightChangeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsItem24handleParentHeightChangeEv'
    self.uglySide.call(ritual)

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#componentComplete
    """
    #  void QQuickGraphsItem::componentComplete()
    ritual = 'ritual_ZN16QQuickGraphsItem17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsItem17componentCompleteEv'
    self.uglySide.call(ritual)

  def checkSliceEnabled(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::checkSliceEnabled()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#checkSliceEnabled
    """
    #  void QQuickGraphsItem::checkSliceEnabled()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem17checkSliceEnabledEv')

  def isUserCameraRotationRange(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::isUserCameraRotationRange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#isUserCameraRotationRange
    """
    #  bool QQuickGraphsItem::isUserCameraRotationRange()
    return self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem25isUserCameraRotationRangeEv',
    )

  def createSliceView(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::createSliceView()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#createSliceView
    """
    #  void QQuickGraphsItem::createSliceView()
    ritual = 'ritual_ZN16QQuickGraphsItem15createSliceViewEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsItem15createSliceViewEv'
    self.uglySide.call(ritual)

  @overload(QtGraphs3D.SliceCaptureType)
  def createOffscreenSliceView(
      self,
      sliceType: QtGraphs3D.SliceCaptureType,
  ) -> Optional[QQuick3DViewport]:
    """
    Calls Qt's 'QQuick3DViewport
    *QQuickGraphsItem::createOffscreenSliceView(QtGraphs3D::SliceCaptureType
    sliceType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#createOffscreenSliceView

    Parameters
    ----------

    sliceType : QtGraphs3D.SliceCaptureType
      Passed on as its number.

    Returns
    -------

    Optional[QQuick3DViewport]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DViewport
    #      *QQuickGraphsItem::createOffscreenSliceView(QtGraphs3D::
    #      SliceCaptureType sliceType)
    address = self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem24createOffscreenSliceViewEN10QtGraphs3'
        'D16SliceCaptureTypeE',
        sliceType.value,
    )
    from ..QtQuick3D import QQuick3DViewport
    return QQuick3DViewport._cuteAt(address)

  @overload(QPoint)
  def handleGraphQueryPositionChanged(self, position: QPoint) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handleGraphQueryPositionChanged(QPoint
    position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    position : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::handleGraphQueryPositionChanged(QPoint
    #      position)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem31handleGraphQueryPositionChangedE6QPoi'
        'nt',
        self._valueOf(position),
    )

  @overload(QPoint)
  def handleSelectionQueryPositionChanged(self, position: QPoint) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleSelectionQueryPositionChanged(QPoint position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    position : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::handleSelectionQueryPositionChanged(QPoint
    #      position)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem35handleSelectionQueryPositionChangedE6'
        'QPoint',
        self._valueOf(position),
    )

  @overload(QRect)
  def handlePrimarySubViewportChanged(self, rect: QRect) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::handlePrimarySubViewportChanged(const
    QRect rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QQuickGraphsItem::handlePrimarySubViewportChanged(const QRect
    #      rect)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem31handlePrimarySubViewportChangedE5QRec'
        't',
        self._valueOf(rect),
    )

  @overload(QRect)
  def handleSecondarySubViewportChanged(self, rect: QRect) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleSecondarySubViewportChanged(const QRect rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QQuickGraphsItem::handleSecondarySubViewportChanged(const QRect
    #      rect)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem33handleSecondarySubViewportChangedE5QR'
        'ect',
        self._valueOf(rect),
    )

  def graphNode(self) -> Optional[QQuick3DNode]:
    """
    Calls Qt's 'QQuick3DNode *QQuickGraphsItem::graphNode()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#graphNode

    Returns
    -------

    Optional[QQuick3DNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DNode *QQuickGraphsItem::graphNode()
    address = self.uglySide.call('ritual_ZN16QQuickGraphsItem9graphNodeEv')
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  def sliceView(self) -> Optional[QQuick3DViewport]:
    """
    Calls Qt's 'QQuick3DViewport *QQuickGraphsItem::sliceView()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#sliceView

    Returns
    -------

    Optional[QQuick3DViewport]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DViewport *QQuickGraphsItem::sliceView()
    address = self.uglySide.call('ritual_ZN16QQuickGraphsItem9sliceViewEv')
    from ..QtQuick3D import QQuick3DViewport
    return QQuick3DViewport._cuteAt(address)

  @overload(str)
  def createRepeaterDelegateComponent(
      self,
      fileName: str,
  ) -> Optional[QQmlComponent]:
    """
    Calls Qt's 'QQmlComponent
    *QQuickGraphsItem::createRepeaterDelegateComponent(const QString
    &fileName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QQmlComponent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlComponent *QQuickGraphsItem::createRepeaterDelegateComponent(const
    #      QString &fileName)
    address = self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem31createRepeaterDelegateComponentERK7QS'
        'tring',
        fileName,
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @overload()
  @overload(QQuick3DNode)
  @overload(NoneType)
  def createRepeater(
      self,
      parent: Optional[QQuick3DNode] = None,
  ) -> Optional[QQuick3DRepeater]:
    """
    Calls Qt's 'QQuick3DRepeater
    *QQuickGraphsItem::createRepeater(QQuick3DNode *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#createRepeater

    Parameters
    ----------

    parent : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QQuick3DRepeater]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DRepeater *QQuickGraphsItem::createRepeater(QQuick3DNode
    #      *parent)
    address = self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem14createRepeaterEP12QQuick3DNode',
        self._addressOf(parent),
    )
    from ..QtQuick3D import QQuick3DRepeater
    return QQuick3DRepeater._cuteAt(address)

  @overload()
  @overload(QQuick3DNode)
  @overload(NoneType)
  def createTitleLabel(
      self,
      parent: Optional[QQuick3DNode] = None,
  ) -> Optional[QQuick3DNode]:
    """
    Calls Qt's 'QQuick3DNode *QQuickGraphsItem::createTitleLabel(QQuick3DNode
    *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#createTitleLabel

    Parameters
    ----------

    parent : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QQuick3DNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DNode *QQuickGraphsItem::createTitleLabel(QQuick3DNode *parent)
    address = self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem16createTitleLabelEP12QQuick3DNode',
        self._addressOf(parent),
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  def createItemLabel(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::createItemLabel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#createItemLabel
    """
    #  void QQuickGraphsItem::createItemLabel()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem15createItemLabelEv')

  @overload(QVector3D, QVector3D, QQuaternion, float, QVector3D)
  @overload(
      QVector3D, QVector3D, QQuaternion, float, QVector3D, QAbstract3DAxis,
  )
  @overload(QVector3D, QVector3D, QQuaternion, float, QVector3D, NoneType)
  @overload(
      QVector3D, QVector3D, QQuaternion, float, QVector3D, QAbstract3DAxis,
      QQuick3DNode,
  )
  @overload(
      QVector3D, QVector3D, QQuaternion, float, QVector3D, QAbstract3DAxis,
      NoneType,
  )
  @overload(
      QVector3D, QVector3D, QQuaternion, float, QVector3D, NoneType,
      QQuick3DNode,
  )
  @overload(
      QVector3D, QVector3D, QQuaternion, float, QVector3D, NoneType,
      NoneType,
  )
  def updateXTitle(
      self,
      labelRotation: QVector3D,
      labelTrans: QVector3D,
      totalRotation: QQuaternion,
      labelsMaxWidth: float,
      scale: QVector3D,
      axis: Optional[QAbstract3DAxis] = None,
      label: Optional[QQuick3DNode] = None,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateXTitle(QVector3D labelRotation,
    QVector3D labelTrans, const QQuaternion &totalRotation, float
    labelsMaxWidth, QVector3D scale, QAbstract3DAxis *axis, QQuick3DNode
    *label)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#updateXTitle

    Parameters
    ----------

    labelRotation : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    labelTrans : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    totalRotation : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.

    labelsMaxWidth : float
      Passed on as it is.

    scale : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    label : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QQuickGraphsItem::updateXTitle(QVector3D labelRotation, QVector3D
    #      labelTrans, const QQuaternion &totalRotation, float
    #      labelsMaxWidth, QVector3D scale, QAbstract3DAxis *axis,
    #      QQuick3DNode *label)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem12updateXTitleE9QVector3DS0_RK11QQuater'
        'nionfS0_P15QAbstract3DAxisP12QQuick3DNode',
        self._valueOf(labelRotation), self._valueOf(labelTrans),
        self._valueOf(totalRotation), labelsMaxWidth, self._valueOf(scale),
        self._addressOf(axis), self._addressOf(label),
    )

  @overload(
      QVector3D, QVector3D, QVector3D, QVector3D, QQuaternion, QQuaternion,
      float, QVector3D,
  )
  @overload(
      QVector3D, QVector3D, QVector3D, QVector3D, QQuaternion, QQuaternion,
      float, QVector3D, QAbstract3DAxis,
  )
  @overload(
      QVector3D, QVector3D, QVector3D, QVector3D, QQuaternion, QQuaternion,
      float, QVector3D, NoneType,
  )
  @overload(
      QVector3D, QVector3D, QVector3D, QVector3D, QQuaternion, QQuaternion,
      float, QVector3D, QAbstract3DAxis, QQuick3DNode,
  )
  @overload(
      QVector3D, QVector3D, QVector3D, QVector3D, QQuaternion, QQuaternion,
      float, QVector3D, QAbstract3DAxis, NoneType,
  )
  @overload(
      QVector3D, QVector3D, QVector3D, QVector3D, QQuaternion, QQuaternion,
      float, QVector3D, NoneType, QQuick3DNode,
  )
  @overload(
      QVector3D, QVector3D, QVector3D, QVector3D, QQuaternion, QQuaternion,
      float, QVector3D, NoneType, NoneType,
  )
  def updateYTitle(
      self,
      sideLabelRotation: QVector3D,
      backLabelRotation: QVector3D,
      sideLabelTrans: QVector3D,
      backLabelTrans: QVector3D,
      totalSideRotation: QQuaternion,
      totalBackRotation: QQuaternion,
      labelsMaxWidth: float,
      scale: QVector3D,
      axis: Optional[QAbstract3DAxis] = None,
      label: Optional[QQuick3DNode] = None,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateYTitle(QVector3D
    sideLabelRotation, QVector3D backLabelRotation, QVector3D sideLabelTrans,
    QVector3D backLabelTrans, const QQuaternion &totalSideRotation, const
    QQuaternion &totalBackRotation, float labelsMaxWidth, QVector3D scale,
    QAbstract3DAxis *axis, QQuick3DNode *label)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#updateYTitle

    Parameters
    ----------

    sideLabelRotation : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    backLabelRotation : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    sideLabelTrans : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    backLabelTrans : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    totalSideRotation : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.

    totalBackRotation : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.

    labelsMaxWidth : float
      Passed on as it is.

    scale : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    label : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QQuickGraphsItem::updateYTitle(QVector3D sideLabelRotation,
    #      QVector3D backLabelRotation, QVector3D sideLabelTrans, QVector3D
    #      backLabelTrans, const QQuaternion &totalSideRotation, const
    #      QQuaternion &totalBackRotation, float labelsMaxWidth, QVector3D
    #      scale, QAbstract3DAxis *axis, QQuick3DNode *label)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem12updateYTitleE9QVector3DS0_S0_S0_RK11Q'
        'QuaternionS3_fS0_P15QAbstract3DAxisP12QQuick3DNode',
        self._valueOf(sideLabelRotation), self._valueOf(backLabelRotation),
        self._valueOf(sideLabelTrans), self._valueOf(backLabelTrans),
        self._valueOf(totalSideRotation), self._valueOf(totalBackRotation),
        labelsMaxWidth, self._valueOf(scale), self._addressOf(axis),
        self._addressOf(label),
    )

  @overload(QVector3D, QVector3D, QQuaternion, float, QVector3D)
  @overload(
      QVector3D, QVector3D, QQuaternion, float, QVector3D, QAbstract3DAxis,
  )
  @overload(QVector3D, QVector3D, QQuaternion, float, QVector3D, NoneType)
  @overload(
      QVector3D, QVector3D, QQuaternion, float, QVector3D, QAbstract3DAxis,
      QQuick3DNode,
  )
  @overload(
      QVector3D, QVector3D, QQuaternion, float, QVector3D, QAbstract3DAxis,
      NoneType,
  )
  @overload(
      QVector3D, QVector3D, QQuaternion, float, QVector3D, NoneType,
      QQuick3DNode,
  )
  @overload(
      QVector3D, QVector3D, QQuaternion, float, QVector3D, NoneType,
      NoneType,
  )
  def updateZTitle(
      self,
      labelRotation: QVector3D,
      labelTrans: QVector3D,
      totalRotation: QQuaternion,
      labelsMaxWidth: float,
      scale: QVector3D,
      axis: Optional[QAbstract3DAxis] = None,
      label: Optional[QQuick3DNode] = None,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateZTitle(QVector3D labelRotation,
    QVector3D labelTrans, const QQuaternion &totalRotation, float
    labelsMaxWidth, QVector3D scale, QAbstract3DAxis *axis, QQuick3DNode
    *label)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#updateZTitle

    Parameters
    ----------

    labelRotation : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    labelTrans : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    totalRotation : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.

    labelsMaxWidth : float
      Passed on as it is.

    scale : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    label : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QQuickGraphsItem::updateZTitle(QVector3D labelRotation, QVector3D
    #      labelTrans, const QQuaternion &totalRotation, float
    #      labelsMaxWidth, QVector3D scale, QAbstract3DAxis *axis,
    #      QQuick3DNode *label)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem12updateZTitleE9QVector3DS0_RK11QQuater'
        'nionfS0_P15QAbstract3DAxisP12QQuick3DNode',
        self._valueOf(labelRotation), self._valueOf(labelTrans),
        self._valueOf(totalRotation), labelsMaxWidth, self._valueOf(scale),
        self._addressOf(axis), self._addressOf(label),
    )

  @abstract
  def calculateSceneScalingFactors(self) -> None:
    """
    Qt's 'void QQuickGraphsItem::calculateSceneScalingFactors()', an abstract
    method: a class built on QQuickGraphsItem writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#calculateSceneScalingFactors
    """

  @overload(QQuick3DNode, QVector3D, QVector3D)
  @overload(NoneType, QVector3D, QVector3D)
  def positionAndScaleLine(
      self,
      lineNode: Optional[QQuick3DNode],
      scale: QVector3D,
      position: QVector3D,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::positionAndScaleLine(QQuick3DNode
    *lineNode, QVector3D scale, QVector3D position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#positionAndScaleLine

    Parameters
    ----------

    lineNode : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    scale : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::positionAndScaleLine(QQuick3DNode *lineNode,
    #      QVector3D scale, QVector3D position)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem20positionAndScaleLineEP12QQuick3DNode9'
        'QVector3DS2_',
        self._addressOf(lineNode), self._valueOf(scale),
        self._valueOf(position),
    )

  @overload(QStringList)
  def findLabelsMaxWidth(self, labels: QStringList) -> int:
    """
    Calls Qt's 'int QQuickGraphsItem::findLabelsMaxWidth(const QStringList
    &labels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#findLabelsMaxWidth

    Parameters
    ----------

    labels : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  int QQuickGraphsItem::findLabelsMaxWidth(const QStringList &labels)
    return self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem18findLabelsMaxWidthERK5QListI7QStringE',
        self._valueOf(labels),
    )

  @overload(QAbstract3DAxis, QVector3D, int)
  @overload(NoneType, QVector3D, int)
  def calculateCategoryLabelPosition(
      self,
      axis: Optional[QAbstract3DAxis],
      labelPosition: QVector3D,
      index: int,
  ) -> QVector3D:
    """
    Calls Qt's 'QVector3D
    QQuickGraphsItem::calculateCategoryLabelPosition(QAbstract3DAxis *axis,
    QVector3D labelPosition, int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    labelPosition : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    index : int
      Passed on as it is.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D
    #      QQuickGraphsItem::calculateCategoryLabelPosition(QAbstract3DAxis
    #      *axis, QVector3D labelPosition, int index)
    ritual = (
        'ritual_ZN16QQuickGraphsItem30calculateCategoryLabelPositionEP15QAb'
        'stract3DAxis9QVector3Di')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem30calculateCategoryLabelPositionE'
          'P15QAbstract3DAxis9QVector3Di')
    address = self.uglySide.call(
        ritual, self._addressOf(axis), self._valueOf(labelPosition), index,
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(QAbstract3DAxis, int)
  @overload(NoneType, int)
  def calculateCategoryGridLinePosition(
      self,
      axis: Optional[QAbstract3DAxis],
      index: int,
  ) -> float:
    """
    Calls Qt's 'float
    QQuickGraphsItem::calculateCategoryGridLinePosition(QAbstract3DAxis
    *axis, int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    index : int
      Passed on as it is.
    """
    #  float QQuickGraphsItem::calculateCategoryGridLinePosition(
    #      QAbstract3DAxis *axis, int index)
    ritual = (
        'ritual_ZN16QQuickGraphsItem33calculateCategoryGridLinePositionEP15'
        'QAbstract3DAxisi')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem33calculateCategoryGridLinePositi'
          'onEP15QAbstract3DAxisi')
    return self.uglySide.call(ritual, self._addressOf(axis), index)

  def calculatePolarBackgroundMargin(self) -> float:
    """
    Calls Qt's 'float QQuickGraphsItem::calculatePolarBackgroundMargin()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html
    """
    #  float QQuickGraphsItem::calculatePolarBackgroundMargin()
    return self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem30calculatePolarBackgroundMarginEv',
    )

  def updateGrid(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateGrid()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#updateGrid
    """
    #  void QQuickGraphsItem::updateGrid()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem10updateGridEv')

  def updateGridLineType(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateGridLineType()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateGridLineType
    """
    #  void QQuickGraphsItem::updateGridLineType()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem18updateGridLineTypeEv')

  def updateLabels(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateLabels()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#updateLabels
    """
    #  void QQuickGraphsItem::updateLabels()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem12updateLabelsEv')

  @overload(float, float, float, Qt.Axis)
  def calculateLabelRotation(
      self,
      labelAutoAngle: float,
      fractionCamX: float,
      fractionCamY: float,
      axis: Qt.Axis,
  ) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuickGraphsItem::calculateLabelRotation(float
    labelAutoAngle, float fractionCamX, float fractionCamY, Qt::Axis axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#calculateLabelRotation

    Parameters
    ----------

    labelAutoAngle : float
      Passed on as it is.

    fractionCamX : float
      Passed on as it is.

    fractionCamY : float
      Passed on as it is.

    axis : Qt.Axis
      Passed on as its number.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuickGraphsItem::calculateLabelRotation(float
    #      labelAutoAngle, float fractionCamX, float fractionCamY, Qt::Axis
    #      axis)
    address = self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem22calculateLabelRotationEfffN2Qt4AxisE',
        labelAutoAngle, fractionCamX, fractionCamY, axis.value,
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(float)
  def calculateLabelRotation(self, labelAutoAngle: float) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuickGraphsItem::calculateLabelRotation(float
    labelAutoAngle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#calculateLabelRotation

    Parameters
    ----------

    labelAutoAngle : float
      Passed on as it is.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuickGraphsItem::calculateLabelRotation(float
    #      labelAutoAngle)
    address = self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem22calculateLabelRotationEf',
        labelAutoAngle,
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @overload()
  @overload(QQuick3DModel)
  @overload(NoneType)
  @overload(QQuick3DModel, QtGraphs3D.SliceCaptureType)
  @overload(NoneType, QtGraphs3D.SliceCaptureType)
  def updateSliceGrid(
      self,
      sliceGrid: Optional[QQuick3DModel] = None,
      selectedFlag: QtGraphs3D.SliceCaptureType = (
          QtGraphs3D.SliceCaptureType.NoImage),
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateSliceGrid(QQuick3DModel
    *sliceGrid, QtGraphs3D::SliceCaptureType selectedFlag)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateSliceGrid

    Parameters
    ----------

    sliceGrid : Optional[QQuick3DModel]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    selectedFlag : QtGraphs3D.SliceCaptureType
      Passed on as its number. May be left out, as in Qt: it is then
      QtGraphs3D.SliceCaptureType.NoImage.
    """
    #  void QQuickGraphsItem::updateSliceGrid(QQuick3DModel *sliceGrid,
    #      QtGraphs3D::SliceCaptureType selectedFlag)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem15updateSliceGridEP13QQuick3DModelN10Qt'
        'Graphs3D16SliceCaptureTypeE',
        self._addressOf(sliceGrid), selectedFlag.value,
    )

  @overload()
  @overload(QQuick3DRepeater)
  @overload(NoneType)
  @overload(QQuick3DRepeater, QQuick3DRepeater)
  @overload(QQuick3DRepeater, NoneType)
  @overload(NoneType, QQuick3DRepeater)
  @overload(NoneType, NoneType)
  @overload(QQuick3DRepeater, QQuick3DRepeater, QQuick3DNode)
  @overload(QQuick3DRepeater, QQuick3DRepeater, NoneType)
  @overload(QQuick3DRepeater, NoneType, QQuick3DNode)
  @overload(QQuick3DRepeater, NoneType, NoneType)
  @overload(NoneType, QQuick3DRepeater, QQuick3DNode)
  @overload(NoneType, QQuick3DRepeater, NoneType)
  @overload(NoneType, NoneType, QQuick3DNode)
  @overload(NoneType, NoneType, NoneType)
  @overload(QQuick3DRepeater, QQuick3DRepeater, QQuick3DNode, QQuick3DNode)
  @overload(QQuick3DRepeater, QQuick3DRepeater, QQuick3DNode, NoneType)
  @overload(QQuick3DRepeater, QQuick3DRepeater, NoneType, QQuick3DNode)
  @overload(QQuick3DRepeater, QQuick3DRepeater, NoneType, NoneType)
  @overload(QQuick3DRepeater, NoneType, QQuick3DNode, QQuick3DNode)
  @overload(QQuick3DRepeater, NoneType, QQuick3DNode, NoneType)
  @overload(QQuick3DRepeater, NoneType, NoneType, QQuick3DNode)
  @overload(QQuick3DRepeater, NoneType, NoneType, NoneType)
  @overload(NoneType, QQuick3DRepeater, QQuick3DNode, QQuick3DNode)
  @overload(NoneType, QQuick3DRepeater, QQuick3DNode, NoneType)
  @overload(NoneType, QQuick3DRepeater, NoneType, QQuick3DNode)
  @overload(NoneType, QQuick3DRepeater, NoneType, NoneType)
  @overload(NoneType, NoneType, QQuick3DNode, QQuick3DNode)
  @overload(NoneType, NoneType, QQuick3DNode, NoneType)
  @overload(NoneType, NoneType, NoneType, QQuick3DNode)
  @overload(NoneType, NoneType, NoneType, NoneType)
  @overload(
      QQuick3DRepeater, QQuick3DRepeater, QQuick3DNode, QQuick3DNode,
      QQuick3DNode,
  )
  @overload(
      QQuick3DRepeater, QQuick3DRepeater, QQuick3DNode, QQuick3DNode,
      NoneType,
  )
  @overload(
      QQuick3DRepeater, QQuick3DRepeater, QQuick3DNode, NoneType,
      QQuick3DNode,
  )
  @overload(
      QQuick3DRepeater, QQuick3DRepeater, QQuick3DNode, NoneType, NoneType,
  )
  @overload(
      QQuick3DRepeater, QQuick3DRepeater, NoneType, QQuick3DNode,
      QQuick3DNode,
  )
  @overload(
      QQuick3DRepeater, QQuick3DRepeater, NoneType, QQuick3DNode, NoneType,
  )
  @overload(
      QQuick3DRepeater, QQuick3DRepeater, NoneType, NoneType, QQuick3DNode,
  )
  @overload(QQuick3DRepeater, QQuick3DRepeater, NoneType, NoneType, NoneType)
  @overload(
      QQuick3DRepeater, NoneType, QQuick3DNode, QQuick3DNode, QQuick3DNode,
  )
  @overload(QQuick3DRepeater, NoneType, QQuick3DNode, QQuick3DNode, NoneType)
  @overload(QQuick3DRepeater, NoneType, QQuick3DNode, NoneType, QQuick3DNode)
  @overload(QQuick3DRepeater, NoneType, QQuick3DNode, NoneType, NoneType)
  @overload(QQuick3DRepeater, NoneType, NoneType, QQuick3DNode, QQuick3DNode)
  @overload(QQuick3DRepeater, NoneType, NoneType, QQuick3DNode, NoneType)
  @overload(QQuick3DRepeater, NoneType, NoneType, NoneType, QQuick3DNode)
  @overload(QQuick3DRepeater, NoneType, NoneType, NoneType, NoneType)
  @overload(
      NoneType, QQuick3DRepeater, QQuick3DNode, QQuick3DNode, QQuick3DNode,
  )
  @overload(NoneType, QQuick3DRepeater, QQuick3DNode, QQuick3DNode, NoneType)
  @overload(NoneType, QQuick3DRepeater, QQuick3DNode, NoneType, QQuick3DNode)
  @overload(NoneType, QQuick3DRepeater, QQuick3DNode, NoneType, NoneType)
  @overload(NoneType, QQuick3DRepeater, NoneType, QQuick3DNode, QQuick3DNode)
  @overload(NoneType, QQuick3DRepeater, NoneType, QQuick3DNode, NoneType)
  @overload(NoneType, QQuick3DRepeater, NoneType, NoneType, QQuick3DNode)
  @overload(NoneType, QQuick3DRepeater, NoneType, NoneType, NoneType)
  @overload(NoneType, NoneType, QQuick3DNode, QQuick3DNode, QQuick3DNode)
  @overload(NoneType, NoneType, QQuick3DNode, QQuick3DNode, NoneType)
  @overload(NoneType, NoneType, QQuick3DNode, NoneType, QQuick3DNode)
  @overload(NoneType, NoneType, QQuick3DNode, NoneType, NoneType)
  @overload(NoneType, NoneType, NoneType, QQuick3DNode, QQuick3DNode)
  @overload(NoneType, NoneType, NoneType, QQuick3DNode, NoneType)
  @overload(NoneType, NoneType, NoneType, NoneType, QQuick3DNode)
  @overload(NoneType, NoneType, NoneType, NoneType, NoneType)
  @overload(
      QQuick3DRepeater, QQuick3DRepeater, QQuick3DNode, QQuick3DNode,
      QQuick3DNode, QtGraphs3D.SliceCaptureType,
  )
  @overload(
      QQuick3DRepeater, QQuick3DRepeater, QQuick3DNode, QQuick3DNode,
      NoneType, QtGraphs3D.SliceCaptureType,
  )
  @overload(
      QQuick3DRepeater, QQuick3DRepeater, QQuick3DNode, NoneType,
      QQuick3DNode, QtGraphs3D.SliceCaptureType,
  )
  @overload(
      QQuick3DRepeater, QQuick3DRepeater, QQuick3DNode, NoneType, NoneType,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      QQuick3DRepeater, QQuick3DRepeater, NoneType, QQuick3DNode,
      QQuick3DNode, QtGraphs3D.SliceCaptureType,
  )
  @overload(
      QQuick3DRepeater, QQuick3DRepeater, NoneType, QQuick3DNode, NoneType,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      QQuick3DRepeater, QQuick3DRepeater, NoneType, NoneType, QQuick3DNode,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      QQuick3DRepeater, QQuick3DRepeater, NoneType, NoneType, NoneType,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      QQuick3DRepeater, NoneType, QQuick3DNode, QQuick3DNode, QQuick3DNode,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      QQuick3DRepeater, NoneType, QQuick3DNode, QQuick3DNode, NoneType,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      QQuick3DRepeater, NoneType, QQuick3DNode, NoneType, QQuick3DNode,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      QQuick3DRepeater, NoneType, QQuick3DNode, NoneType, NoneType,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      QQuick3DRepeater, NoneType, NoneType, QQuick3DNode, QQuick3DNode,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      QQuick3DRepeater, NoneType, NoneType, QQuick3DNode, NoneType,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      QQuick3DRepeater, NoneType, NoneType, NoneType, QQuick3DNode,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      QQuick3DRepeater, NoneType, NoneType, NoneType, NoneType,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      NoneType, QQuick3DRepeater, QQuick3DNode, QQuick3DNode, QQuick3DNode,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      NoneType, QQuick3DRepeater, QQuick3DNode, QQuick3DNode, NoneType,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      NoneType, QQuick3DRepeater, QQuick3DNode, NoneType, QQuick3DNode,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      NoneType, QQuick3DRepeater, QQuick3DNode, NoneType, NoneType,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      NoneType, QQuick3DRepeater, NoneType, QQuick3DNode, QQuick3DNode,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      NoneType, QQuick3DRepeater, NoneType, QQuick3DNode, NoneType,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      NoneType, QQuick3DRepeater, NoneType, NoneType, QQuick3DNode,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      NoneType, QQuick3DRepeater, NoneType, NoneType, NoneType,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      NoneType, NoneType, QQuick3DNode, QQuick3DNode, QQuick3DNode,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      NoneType, NoneType, QQuick3DNode, QQuick3DNode, NoneType,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      NoneType, NoneType, QQuick3DNode, NoneType, QQuick3DNode,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      NoneType, NoneType, QQuick3DNode, NoneType, NoneType,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      NoneType, NoneType, NoneType, QQuick3DNode, QQuick3DNode,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      NoneType, NoneType, NoneType, QQuick3DNode, NoneType,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, QQuick3DNode,
      QtGraphs3D.SliceCaptureType,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, NoneType,
      QtGraphs3D.SliceCaptureType,
  )
  def updateSliceLabels(
      self,
      horizontalLabel: Optional[QQuick3DRepeater] = None,
      verticalLabel: Optional[QQuick3DRepeater] = None,
      horizontalTitle: Optional[QQuick3DNode] = None,
      verticalTitle: Optional[QQuick3DNode] = None,
      itemLabel: Optional[QQuick3DNode] = None,
      selectedFlag: QtGraphs3D.SliceCaptureType = (
          QtGraphs3D.SliceCaptureType.NoImage),
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateSliceLabels(QQuick3DRepeater
    *horizontalLabel, QQuick3DRepeater *verticalLabel, QQuick3DNode
    *horizontalTitle, QQuick3DNode *verticalTitle, QQuick3DNode *itemLabel,
    QtGraphs3D::SliceCaptureType selectedFlag)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateSliceLabels

    Parameters
    ----------

    horizontalLabel : Optional[QQuick3DRepeater]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    verticalLabel : Optional[QQuick3DRepeater]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    horizontalTitle : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    verticalTitle : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    itemLabel : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    selectedFlag : QtGraphs3D.SliceCaptureType
      Passed on as its number. May be left out, as in Qt: it is then
      QtGraphs3D.SliceCaptureType.NoImage.
    """
    #  void QQuickGraphsItem::updateSliceLabels(QQuick3DRepeater
    #      *horizontalLabel, QQuick3DRepeater *verticalLabel, QQuick3DNode
    #      *horizontalTitle, QQuick3DNode *verticalTitle, QQuick3DNode
    #      *itemLabel, QtGraphs3D::SliceCaptureType selectedFlag)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem17updateSliceLabelsEP16QQuick3DRepeater'
        'S1_P12QQuick3DNodeS3_S3_N10QtGraphs3D16SliceCaptureTypeE',
        self._addressOf(horizontalLabel), self._addressOf(verticalLabel),
        self._addressOf(horizontalTitle), self._addressOf(verticalTitle),
        self._addressOf(itemLabel), selectedFlag.value,
    )

  def updateBackgroundColor(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateBackgroundColor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateBackgroundColor
    """
    #  void QQuickGraphsItem::updateBackgroundColor()
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem21updateBackgroundColorEv',
    )

  @overload(QtGraphs3D.ShadowQuality)
  def updateShadowQuality(self, quality: QtGraphs3D.ShadowQuality) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::updateShadowQuality(QtGraphs3D::ShadowQuality
    quality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateShadowQuality

    Parameters
    ----------

    quality : QtGraphs3D.ShadowQuality
      Passed on as its number.
    """
    #  void QQuickGraphsItem::updateShadowQuality(QtGraphs3D::ShadowQuality
    #      quality)
    ritual = (
        'ritual_ZN16QQuickGraphsItem19updateShadowQualityEN10QtGraphs3D13Sh'
        'adowQualityE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem19updateShadowQualityEN10QtGraphs'
          '3D13ShadowQualityE')
    self.uglySide.call(ritual, quality.value)

  @overload(QVector3D)
  def updateItemLabel(self, position: QVector3D) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateItemLabel(QVector3D position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateItemLabel

    Parameters
    ----------

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::updateItemLabel(QVector3D position)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem15updateItemLabelE9QVector3D',
        self._valueOf(position),
    )

  @overload(str, QVector3D)
  def updateSliceItemLabel(self, label: str, position: QVector3D) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateSliceItemLabel(const QString
    &label, QVector3D position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateSliceItemLabel

    Parameters
    ----------

    label : str
      Passed on as it is: a QString is made of it for the call.

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::updateSliceItemLabel(const QString &label,
    #      QVector3D position)
    ritual = (
        'ritual_ZN16QQuickGraphsItem20updateSliceItemLabelERK7QString9QVect'
        'or3D')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem20updateSliceItemLabelERK7QString'
          '9QVector3D')
    self.uglySide.call(ritual, label, self._valueOf(position))

  def synchData(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::synchData()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#synchData
    """
    #  void QQuickGraphsItem::synchData()
    ritual = 'ritual_ZN16QQuickGraphsItem9synchDataEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsItem9synchDataEv'
    self.uglySide.call(ritual)

  def updateGraph(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateGraph()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#updateGraph
    """
    #  void QQuickGraphsItem::updateGraph()
    ritual = 'ritual_ZN16QQuickGraphsItem11updateGraphEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsItem11updateGraphEv'
    self.uglySide.call(ritual)

  def toggleSliceGraph(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::toggleSliceGraph()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#toggleSliceGraph
    """
    #  void QQuickGraphsItem::toggleSliceGraph()
    ritual = 'ritual_ZN16QQuickGraphsItem16toggleSliceGraphEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsItem16toggleSliceGraphEv'
    self.uglySide.call(ritual)

  @overload(QQuick3DViewport)
  @overload(NoneType)
  def createSliceCamera(self, sliceView: Optional[QQuick3DViewport]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::createSliceCamera(QQuick3DViewport
    *sliceView)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#createSliceCamera

    Parameters
    ----------

    sliceView : Optional[QQuick3DViewport]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::createSliceCamera(QQuick3DViewport *sliceView)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem17createSliceCameraEP16QQuick3DViewport',
        self._addressOf(sliceView),
    )

  @overload(float, float)
  def updateAxisRange(self, min: float, max: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateAxisRange(float min, float
    max)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateAxisRange

    Parameters
    ----------

    min : float
      Passed on as it is.

    max : float
      Passed on as it is.
    """
    #  void QQuickGraphsItem::updateAxisRange(float min, float max)
    ritual = 'ritual_ZN16QQuickGraphsItem15updateAxisRangeEff'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsItem15updateAxisRangeEff'
    self.uglySide.call(ritual, min, max)

  @overload(bool)
  def updateAxisReversed(self, enable: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateAxisReversed(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateAxisReversed

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QQuickGraphsItem::updateAxisReversed(bool enable)
    ritual = 'ritual_ZN16QQuickGraphsItem18updateAxisReversedEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsItem18updateAxisReversedEb'
    self.uglySide.call(ritual, enable)

  def updateSingleHighlightColor(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateSingleHighlightColor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateSingleHighlightColor
    """
    #  void QQuickGraphsItem::updateSingleHighlightColor()
    ritual = 'ritual_ZN16QQuickGraphsItem26updateSingleHighlightColorEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem26updateSingleHighlightColorEv')
    self.uglySide.call(ritual)

  def updateLightStrength(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateLightStrength()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateLightStrength
    """
    #  void QQuickGraphsItem::updateLightStrength()
    ritual = 'ritual_ZN16QQuickGraphsItem19updateLightStrengthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsItem19updateLightStrengthEv'
    self.uglySide.call(ritual)

  @overload(QQuick3DRepeater, QColor)
  @overload(NoneType, QColor)
  def handleLabelCountChanged(
      self,
      repeater: Optional[QQuick3DRepeater],
      axisLabelColor: QColor,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::handleLabelCountChanged(QQuick3DRepeater *repeater,
    QColor axisLabelColor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#handleLabelCountChanged

    Parameters
    ----------

    repeater : Optional[QQuick3DRepeater]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    axisLabelColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickGraphsItem::handleLabelCountChanged(QQuick3DRepeater
    #      *repeater, QColor axisLabelColor)
    ritual = (
        'ritual_ZN16QQuickGraphsItem23handleLabelCountChangedEP16QQuick3DRe'
        'peater6QColor')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem23handleLabelCountChangedEP16QQui'
          'ck3DRepeater6QColor')
    self.uglySide.call(
        ritual, self._addressOf(repeater), self._valueOf(axisLabelColor),
    )

  def updateMultiAxis(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateMultiAxis()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateMultiAxis
    """
    #  void QQuickGraphsItem::updateMultiAxis()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem15updateMultiAxisEv')

  @overload(int, QAbstract3DAxis)
  @overload(int, NoneType)
  def updateMultiAxisLabels(
      self,
      axisIndex: int,
      axis: Optional[QAbstract3DAxis],
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateMultiAxisLabels(qsizetype
    axisIndex, QAbstract3DAxis *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateMultiAxisLabels

    Parameters
    ----------

    axisIndex : int
      Passed on as it is.

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::updateMultiAxisLabels(qsizetype axisIndex,
    #      QAbstract3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem21updateMultiAxisLabelsExP15QAbstract3D'
        'Axis',
        axisIndex, self._addressOf(axis),
    )

  @overload(int, QAbstract3DAxis)
  @overload(int, NoneType)
  def getMultiAxis(
      self,
      axisIndex: int,
      axis: Optional[QAbstract3DAxis],
  ) -> MultiAxis:
    """
    Calls Qt's 'MultiAxis QQuickGraphsItem::getMultiAxis(qsizetype axisIndex,
    QAbstract3DAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#getMultiAxis

    Parameters
    ----------

    axisIndex : int
      Passed on as it is.

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    MultiAxis
      A new cute QQuickGraphsItem::MultiAxis around the copy Qt gave back.
      Python owns it.
    """
    #  MultiAxis QQuickGraphsItem::getMultiAxis(qsizetype axisIndex,
    #      QAbstract3DAxis *axis)
    address = self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem12getMultiAxisExP15QAbstract3DAxis',
        axisIndex, self._addressOf(axis),
    )
    return QQuickGraphsItem.MultiAxis._cuteOwning(address)

  @overload(int)
  def createMultiAxis(self, axisIndex: int) -> MultiAxis:
    """
    Calls Qt's 'MultiAxis QQuickGraphsItem::createMultiAxis(qsizetype
    axisIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#createMultiAxis

    Parameters
    ----------

    axisIndex : int
      Passed on as it is.

    Returns
    -------

    MultiAxis
      A new cute QQuickGraphsItem::MultiAxis around the copy Qt gave back.
      Python owns it.
    """
    #  MultiAxis QQuickGraphsItem::createMultiAxis(qsizetype axisIndex)
    address = self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem15createMultiAxisEx', axisIndex,
    )
    return QQuickGraphsItem.MultiAxis._cuteOwning(address)

  @overload(int, QAbstract3DAxis)
  @overload(int, NoneType)
  def updateMultiAxisGrid(
      self,
      axisIndex: int,
      axis: Optional[QAbstract3DAxis],
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateMultiAxisGrid(qsizetype
    axisIndex, QAbstract3DAxis *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateMultiAxisGrid

    Parameters
    ----------

    axisIndex : int
      Passed on as it is.

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::updateMultiAxisGrid(qsizetype axisIndex,
    #      QAbstract3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem19updateMultiAxisGridExP15QAbstract3DAx'
        'is',
        axisIndex, self._addressOf(axis),
    )

  @overload(QAbstract3DAxis.AxisOrientation, int)
  def releaseMultiAxis(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      index: int,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::releaseMultiAxis(QAbstract3DAxis::AxisOrientation
    orientation, qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#releaseMultiAxis

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    index : int
      Passed on as it is.
    """
    #  void QQuickGraphsItem::releaseMultiAxis(QAbstract3DAxis::
    #      AxisOrientation orientation, qsizetype index)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem16releaseMultiAxisEN15QAbstract3DAxis15'
        'AxisOrientationEx',
        orientation.value, index,
    )

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def connectMultiAxis(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::connectMultiAxis(QAbstract3DAxis
    *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#connectMultiAxis

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsItem::connectMultiAxis(QAbstract3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem16connectMultiAxisEP15QAbstract3DAxis',
        self._addressOf(axis),
    )

  @overload(QAbstract3DSeries, QAbstract3DAxis.AxisOrientation)
  @overload(NoneType, QAbstract3DAxis.AxisOrientation)
  @abstract
  def getSeriesMultiAxis(
      self,
      series: Optional[QAbstract3DSeries],
      orientation: QAbstract3DAxis.AxisOrientation,
  ) -> Optional[QAbstract3DAxis]:
    """
    Qt's 'QAbstract3DAxis
    *QQuickGraphsItem::getSeriesMultiAxis(QAbstract3DSeries *series,
    QAbstract3DAxis::AxisOrientation orientation)', an abstract method: a
    class built on QQuickGraphsItem writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#getSeriesMultiAxis

    Parameters
    ----------

    series : Optional[QAbstract3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    Returns
    -------

    Optional[QAbstract3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  def isGridUpdated(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsItem::isGridUpdated()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#isGridUpdated
    """
    #  bool QQuickGraphsItem::isGridUpdated()
    return self.uglySide.call('ritual_ZN16QQuickGraphsItem13isGridUpdatedEv')

  @overload(QAbstract3DAxis.AxisOrientation)
  def createDefaultAxis(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
  ) -> Optional[QAbstract3DAxis]:
    """
    Calls Qt's 'QAbstract3DAxis
    *QQuickGraphsItem::createDefaultAxis(QAbstract3DAxis::AxisOrientation
    orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#createDefaultAxis

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    Returns
    -------

    Optional[QAbstract3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstract3DAxis *QQuickGraphsItem::createDefaultAxis(QAbstract3DAxis::
    #      AxisOrientation orientation)
    ritual = (
        'ritual_ZN16QQuickGraphsItem17createDefaultAxisEN15QAbstract3DAxis1'
        '5AxisOrientationE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem17createDefaultAxisEN15QAbstract3'
          'DAxis15AxisOrientationE')
    address = self.uglySide.call(ritual, orientation.value)
    return QAbstract3DAxis._cuteAt(address)

  def createDefaultValueAxis(self) -> Optional[QValue3DAxis]:
    """
    Calls Qt's 'QValue3DAxis *QQuickGraphsItem::createDefaultValueAxis()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#createDefaultValueAxis

    Returns
    -------

    Optional[QValue3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QValue3DAxis *QQuickGraphsItem::createDefaultValueAxis()
    address = self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem22createDefaultValueAxisEv',
    )
    from . import QValue3DAxis
    return QValue3DAxis._cuteAt(address)

  def createDefaultCategoryAxis(self) -> Optional[QCategory3DAxis]:
    """
    Calls Qt's 'QCategory3DAxis
    *QQuickGraphsItem::createDefaultCategoryAxis()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#createDefaultCategoryAxis

    Returns
    -------

    Optional[QCategory3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCategory3DAxis *QQuickGraphsItem::createDefaultCategoryAxis()
    address = self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem25createDefaultCategoryAxisEv',
    )
    from . import QCategory3DAxis
    return QCategory3DAxis._cuteAt(address)

  def startRecordingRemovesAndInserts(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::startRecordingRemovesAndInserts()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html
    """
    #  void QQuickGraphsItem::startRecordingRemovesAndInserts()
    ritual = 'ritual_ZN16QQuickGraphsItem31startRecordingRemovesAndInsertsEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsItem31startRecordingRemovesAndInserts'
          'Ev')
    self.uglySide.call(ritual)

  def updateCamera(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateCamera()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsitem.html#updateCamera
    """
    #  void QQuickGraphsItem::updateCamera()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem12updateCameraEv')

  def updateRadialLabelOffset(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateRadialLabelOffset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateRadialLabelOffset
    """
    #  void QQuickGraphsItem::updateRadialLabelOffset()
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem23updateRadialLabelOffsetEv',
    )

  def updateCustomData(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateCustomData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateCustomData
    """
    #  void QQuickGraphsItem::updateCustomData()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem16updateCustomDataEv')

  def updateCustomLabelsRotation(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateCustomLabelsRotation()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateCustomLabelsRotation
    """
    #  void QQuickGraphsItem::updateCustomLabelsRotation()
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem26updateCustomLabelsRotationEv',
    )

  @overload(float)
  def fontScaleFactor(self, pointSize: float) -> float:
    """
    Calls Qt's 'float QQuickGraphsItem::fontScaleFactor(float pointSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#fontScaleFactor

    Parameters
    ----------

    pointSize : float
      Passed on as it is.
    """
    #  float QQuickGraphsItem::fontScaleFactor(float pointSize)
    return self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem15fontScaleFactorEf', pointSize,
    )

  @overload(float)
  def labelAdjustment(self, width: float) -> float:
    """
    Calls Qt's 'float QQuickGraphsItem::labelAdjustment(float width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#labelAdjustment

    Parameters
    ----------

    width : float
      Passed on as it is.
    """
    #  float QQuickGraphsItem::labelAdjustment(float width)
    return self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem15labelAdjustmentEf', width,
    )

  @overload(QAbstract3DAxis, int, int)
  @overload(NoneType, int, int)
  def gridLineCountHelper(
      self,
      axis: Optional[QAbstract3DAxis],
      lineCount: int,
      sublineCount: int,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'void QQuickGraphsItem::gridLineCountHelper(QAbstract3DAxis
    *axis, qsizetype &lineCount, qsizetype &sublineCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#gridLineCountHelper

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    lineCount : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    sublineCount : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[int, int]
      What Qt left in 'lineCount' and 'sublineCount', in that order.
    """
    #  void QQuickGraphsItem::gridLineCountHelper(QAbstract3DAxis *axis,
    #      qsizetype &lineCount, qsizetype &sublineCount)
    lineCount = ctypes.c_longlong(lineCount)
    sublineCount = ctypes.c_longlong(sublineCount)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem19gridLineCountHelperEP15QAbstract3DAxi'
        'sRxS2_',
        self._addressOf(axis), ctypes.addressof(lineCount),
        ctypes.addressof(sublineCount),
    )
    return lineCount.value, sublineCount.value

  @overload(QVector3D)
  def graphPosToAbsolute(self, position: QVector3D) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuickGraphsItem::graphPosToAbsolute(QVector3D
    position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#graphPosToAbsolute

    Parameters
    ----------

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuickGraphsItem::graphPosToAbsolute(QVector3D position)
    address = self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem18graphPosToAbsoluteE9QVector3D',
        self._valueOf(position),
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(QCustom3DVolume, Volume)
  @overload(NoneType, Volume)
  def createVolumeMaterial(
      self,
      volume: Optional[QCustom3DVolume],
      volumeItem: Volume,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::createVolumeMaterial(QCustom3DVolume
    *volume, Volume &volumeItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#createVolumeMaterial

    Parameters
    ----------

    volume : Optional[QCustom3DVolume]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    volumeItem : Volume
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuickGraphsItem::createVolumeMaterial(QCustom3DVolume *volume,
    #      Volume &volumeItem)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem20createVolumeMaterialEP15QCustom3DVolu'
        'meRNS_6VolumeE',
        self._addressOf(volume), self._addressOf(volumeItem),
    )

  @overload(Volume)
  def createSliceFrame(self, volumeItem: Volume) -> Optional[QQuick3DModel]:
    """
    Calls Qt's 'QQuick3DModel *QQuickGraphsItem::createSliceFrame(Volume
    &volumeItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#createSliceFrame

    Parameters
    ----------

    volumeItem : Volume
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QQuick3DModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DModel *QQuickGraphsItem::createSliceFrame(Volume &volumeItem)
    address = self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem16createSliceFrameERNS_6VolumeE',
        self._addressOf(volumeItem),
    )
    from ..QtQuick3D import QQuick3DModel
    return QQuick3DModel._cuteAt(address)

  @overload(QCustom3DVolume, Volume)
  @overload(NoneType, Volume)
  def updateSliceFrameMaterials(
      self,
      volume: Optional[QCustom3DVolume],
      volumeItem: Volume,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsItem::updateSliceFrameMaterials(QCustom3DVolume *volume,
    Volume &volumeItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateSliceFrameMaterials

    Parameters
    ----------

    volume : Optional[QCustom3DVolume]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    volumeItem : Volume
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuickGraphsItem::updateSliceFrameMaterials(QCustom3DVolume
    #      *volume, Volume &volumeItem)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsItem25updateSliceFrameMaterialsEP15QCustom3'
        'DVolumeRNS_6VolumeE',
        self._addressOf(volume), self._addressOf(volumeItem),
    )

  def updateSubViews(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateSubViews()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateSubViews
    """
    #  void QQuickGraphsItem::updateSubViews()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem14updateSubViewsEv')

  def updateCustomVolumes(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsItem::updateCustomVolumes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsitem.html#updateCustomVolumes
    """
    #  void QQuickGraphsItem::updateCustomVolumes()
    self.uglySide.call('ritual_ZN16QQuickGraphsItem19updateCustomVolumesEv')

  @staticmethod
  def customItemList(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QCustom3DItem>
    QQuickGraphsItem::customItemList()': gives a type Python has no way to
    take yet.
    """
    raise NotImplementedError(
        "'QQuickGraphsItem.customItemList' has no cute function yet. Qt's "
        "'QQmlListProperty<QCustom3DItem> "
        "QQuickGraphsItem::customItemList()': gives a type Python has no "
        "way to take yet.")

  @staticmethod
  def setGridLineType(*__, **_) -> Never:
    """
    Qt's 'void QQuickGraphsItem::setGridLineType(const
    QtGraphs3D::GridLineType &gridLineType)': names
    'QtGraphs3D::GridLineType', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQuickGraphsItem.setGridLineType' has no cute function yet. Qt's "
        "'void QQuickGraphsItem::setGridLineType(const "
        "QtGraphs3D::GridLineType &gridLineType)': names "
        "'QtGraphs3D::GridLineType', which has no cute class yet.")


#  Qt's 'QHash<QQuickGraphsItem *, QQuickWindow *>', which
#  'QHash[QQuickGraphsItem, QQuickWindow]' gives. It is completed here, in
#  the file of the class whose rituals it has.
from ..QtQuick import QQuickWindow
QHash.createSpecialization(
    QQuickGraphsItem, QQuickWindow, 'address',
    keyCrossing='address',
    make='ritual_map_make_QHash_QQuickGraphsItem_ptr_QQuickWindow_ptr',
    put='ritual_map_put_QHash_QQuickGraphsItem_ptr_QQuickWindow_ptr',
    size='ritual_map_size_QHash_QQuickGraphsItem_ptr_QQuickWindow_ptr',
    key='ritual_map_key_QHash_QQuickGraphsItem_ptr_QQuickWindow_ptr',
    value='ritual_map_value_QHash_QQuickGraphsItem_ptr_QQuickWindow_ptr',
    has='ritual_map_has_QHash_QQuickGraphsItem_ptr_QQuickWindow_ptr',
    get='ritual_map_get_QHash_QQuickGraphsItem_ptr_QQuickWindow_ptr',
    drop='ritual_map_drop_QHash_QQuickGraphsItem_ptr_QQuickWindow_ptr',
)
