"""
Abstract3DRenderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/abstract3drenderer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Abstract3DRenderer to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList, QObject, QStringList
from ..QtGui import QOpenGLFunctions
from . import QAbstract3DAxis, QAbstract3DGraph, QAbstract3DSeries

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QPoint
  from ..QtGui import QVector3D, QVector4D
  from . import AxisRenderCache, CustomRenderItem, LabelItem, Q3DScene
  from . import Q3DTheme, QCustom3DItem, QValue3DAxisFormatter
  from . import SeriesRenderCache
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  CustomRenderItem = WAIT['CustomRenderItem']
  Q3DScene = WAIT['QtDataVisualization:Q3DScene']
  Q3DTheme = WAIT['Q3DTheme']
  QCustom3DItem = WAIT['QtDataVisualization:QCustom3DItem']
  QValue3DAxisFormatter = WAIT['QtDataVisualization:QValue3DAxisFormatter']
  QVector3D = WAIT['QVector3D']
  SeriesRenderCache = WAIT['SeriesRenderCache']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Abstract3DRenderer(QObject, QOpenGLFunctions):
  """
  The cute side of Qt's Abstract3DRenderer: a plain Python object standing in
  front of one C++ Abstract3DRenderer.

  It is built on the cute 'QObject', as Qt's Abstract3DRenderer is built on
  Qt's QObject, and has everything that class has. It is built on the cute
  'QOpenGLFunctions' as well, as Qt's Abstract3DRenderer is built on Qt's
  QOpenGLFunctions too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Abstract3DRenderer that has a ritual and that Python
  can call so far, 76 names in all: 'metaObject', 'updateData',
  'updateSeries', 'updateCustomData', 'updateCustomItems',
  'updateCustomItemPositions', 'createNewCache', 'cleanCache', 'render',
  'updateTheme', 'updateSelectionMode', 'updateOptimizationHint',
  'updateScene', 'updateTextures', 'initSelectionBuffer',
  'updateSelectionState', 'updateDepthBuffer', 'updateShadowQuality',
  'initShaders', 'initGradientShaders', 'initStaticSelectedItemShaders',
  'initBackgroundShaders', 'initCustomItemShaders',
  'initVolumeTextureShaders', 'initLabelShaders',
  'initCursorPositionShaders', 'initCursorPositionBuffer', 'updateAxisType',
  'updateAxisTitle', 'updateAxisLabels', 'updateAxisRange',
  'updateAxisSegmentCount', 'updateAxisSubSegmentCount',
  'updateAxisLabelFormat', 'updateAxisReversed', 'updateAxisFormatter',
  'updateAxisLabelAutoRotation', 'updateAxisTitleVisibility',
  'updateAxisTitleFixed', 'modifiedSeriesList', 'fixMeshFileName',
  'addCustomItem', 'updateCustomItem', 'updateAspectRatio',
  'updateHorizontalAspectRatio', 'updatePolar', 'updateRadialLabelOffset',
  'updateMargin', 'convertPositionToTranslation', 'isClickQueryResolved',
  'clearClickQueryResolved', 'cachedClickQuery', 'clickedSeries',
  'clickedType', 'isGraphPositionQueryResolved',
  'clearGraphPositionQueryResolved', 'queriedGraphPosition',
  'cachedGraphPositionQuery', 'selectionLabelItem', 'setSelectionLabel',
  'selectionLabel', 'indexToSelectionColor', 'needRender',
  'requestShadowQuality', 'contextCleanup', 'initializeOpenGL',
  'reInitShaders', 'handleShadowQualityChange', 'handleResize',
  'axisCacheForOrientation', 'lowerShadowQuality', 'calculateZoomLevel',
  'calculatePolarBackgroundMargin', 'fixCameraTarget',
  'recalculateCustomItemScalingAndPos', 'getVisibleItemBounds'. None can be
  made from Python: one comes out of a function of another class that gives
  one back. The data members of Qt's Abstract3DRenderer that Python can read
  are attributes, 77 in all: 'm_hasNegativeValues', 'm_cachedTheme',
  'm_drawer', 'm_viewport', 'm_cachedShadowQuality', 'm_autoScaleAdjustment',
  'm_cachedSelectionMode', 'm_cachedOptimizationHint', 'm_textureHelper',
  'm_depthTexture', 'm_cachedScene', 'm_selectionDirty', 'm_selectionState',
  'm_inputPosition', 'm_renderCacheList', 'm_customRenderCache',
  'm_customItemDrawOrder', 'm_primarySubViewport', 'm_secondarySubViewport',
  'm_devicePixelRatio', 'm_selectionLabelDirty', 'm_clickResolved',
  'm_graphPositionQueryPending', 'm_graphPositionQueryResolved',
  'm_clickedSeries', 'm_clickedType', 'm_selectedLabelIndex',
  'm_selectedCustomItemIndex', 'm_queriedGraphPosition',
  'm_graphPositionQuery', 'm_selectionLabel', 'm_selectionLabelItem',
  'm_visibleSeriesCount', 'm_customItemShader', 'm_volumeTextureShader',
  'm_volumeTextureLowDefShader', 'm_volumeTextureSliceShader',
  'm_volumeSliceFrameShader', 'm_labelShader', 'm_cursorPositionShader',
  'm_cursorPositionFrameBuffer', 'm_cursorPositionTexture',
  'm_useOrthoProjection', 'm_xFlipped', 'm_yFlipped', 'm_zFlipped',
  'm_yFlippedForGrid', 'm_backgroundObj', 'm_gridLineObj', 'm_labelObj',
  'm_positionMapperObj', 'm_graphAspectRatio',
  'm_graphHorizontalAspectRatio', 'm_polarGraph', 'm_radialLabelOffset',
  'm_polarRadius', 'm_xRightAngleRotation', 'm_yRightAngleRotation',
  'm_zRightAngleRotation', 'm_xRightAngleRotationNeg',
  'm_yRightAngleRotationNeg', 'm_zRightAngleRotationNeg', 'm_xFlipRotation',
  'm_zFlipRotation', 'm_requestedMargin', 'm_vBackgroundMargin',
  'm_hBackgroundMargin', 'm_scaleXWithBackground', 'm_scaleYWithBackground',
  'm_scaleZWithBackground', 'm_oldCameraTarget', 'm_reflectionEnabled',
  'm_reflectivity', 'm_locale', 'm_funcs_2_1', 'm_context', 'm_isOpenGLES';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Abstract3DRenderer::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int Abstract3DRenderer::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'Abstract3DRenderer::~Abstract3DRenderer()': the destructor: Python
    never removes a C++ Abstract3DRenderer.
  - Qt's 'writes the data member QPointer<QOpenGLContext>
    Abstract3DRenderer::m_context': a data member of a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  20 of the 99 functions Qt declares: 7 leans on 'ShaderHelper; 3 Qt's
  library has no name for it, and its code in Qt's source does not compile
  apart from its file; 3 leans on 'MeshLoader; 2 not a gap; 2 leans on
  'Utils; 1 cannot be called and cannot be called through the meta-object and
  cannot be copied; 1 leans on 'Abstract3DRenderer; 1 leans on
  'Q3DCameraPrivate.

  What to expect
  --------------

  - The C++ Abstract3DRenderer is created at the first use, not by
    'Abstract3DRenderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Abstract3DRenderer.
  - Qt tells when it has removed the C++ Abstract3DRenderer. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's Abstract3DRenderer that has no cute function yet,
    '__init__', 'calculatePolarXZ', 'drawAngularGrid', 'drawAxisTitleX',
    'drawAxisTitleY', 'drawAxisTitleZ', 'drawCustomItems', 'drawRadialGrid',
    'drawVolumeSliceFrame', 'fixGradient', 'fixGradientAndGenerateTexture',
    'generateBaseColorTexture', 'loadGridLineMesh', 'loadLabelMesh',
    'loadPositionMapperMesh', 'updateCameraViewport', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside Abstract3DRenderer, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class RenderingState(CuteNum):
    """
    The enum 'Abstract3DRenderer::RenderingState' of Qt, with the 3 names Qt
    gives in it.
    """

    RenderingNormal = Kee[int](0)
    RenderingSelection = Kee[int](1)
    RenderingDepth = Kee[int](2)

  class SelectionState(CuteNum):
    """
    The enum 'Abstract3DRenderer::SelectionState' of Qt, with the 4 names Qt
    gives in it.
    """

    SelectNone = Kee[int](0)
    SelectOnScene = Kee[int](1)
    SelectOnOverview = Kee[int](2)
    SelectOnSlice = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Abstract3DRenderer'
  #  The signals Qt declares in Abstract3DRenderer, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('needRender', 'requestShadowQuality')

  #  Qt's Abstract3DRenderer is built on more than one class. The part of a
  #  C++ Abstract3DRenderer that belongs to a class after the first begins
  #  somewhere inside the object, and the ritual named for that class gives
  #  where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QOpenGLFunctions': 'ritual_cast_Abstract3DRenderer_QOpenGLFunctions',
  }

  #  A C++ Abstract3DRenderer Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Abstract3DRenderer'

  #  The functions Qt calls itself that Abstract3DRenderer is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'updateData': (
          ('_ZN18Abstract3DRenderer10updateDataEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'updateSeries': (
          ('_ZN18Abstract3DRenderer12updateSeriesERK5QListIP17QAbstract3DSe'
           'riesE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'list',
                'QList|QtDataVisualization:QAbstract3DSeries'),
           )),
      ),
      'updateCustomData': (
          ('_ZN18Abstract3DRenderer16updateCustomDataERK5QListIP13QCustom3D'
           'ItemE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'list',
                'QList|QtDataVisualization:QCustom3DItem'),
           )),
      ),
      'updateCustomItems': (
          ('_ZN18Abstract3DRenderer17updateCustomItemsEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'updateCustomItemPositions': (
          ('_ZN18Abstract3DRenderer25updateCustomItemPositionsEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'createNewCache': (
          ('_ZN18Abstract3DRenderer14createNewCacheEP17QAbstract3DSeries',
           ('address', 'address', 'QtDataVisualization:SeriesRenderCache'),
           (
               ('address', 'address',
                'QtDataVisualization:QAbstract3DSeries'),
           )),
      ),
      'cleanCache': (
          ('_ZN18Abstract3DRenderer10cleanCacheEP17SeriesRenderCache',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtDataVisualization:SeriesRenderCache'),
           )),
      ),
      'render': (
          ('_ZN18Abstract3DRenderer6renderEj',
           ('nothing', 'nothing', ''),
           (
               ('unsigned int', 'number', ''),
           )),
      ),
      'updateTheme': (
          ('_ZN18Abstract3DRenderer11updateThemeEP8Q3DTheme',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtDataVisualization:Q3DTheme'),
           )),
      ),
      'updateSelectionMode': (
          ('_ZN18Abstract3DRenderer19updateSelectionModeE6QFlagsIN16QAbstra'
           'ct3DGraph13SelectionFlagEE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'flags',
                'QtDataVisualization:QAbstract3DGraph.SelectionFlag'),
           )),
      ),
      'updateOptimizationHint': (
          ('_ZN18Abstract3DRenderer22updateOptimizationHintE6QFlagsIN16QAbs'
           'tract3DGraph16OptimizationHintEE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'flags',
                'QtDataVisualization:QAbstract3DGraph.OptimizationHint'),
           )),
      ),
      'updateScene': (
          ('_ZN18Abstract3DRenderer11updateSceneEP8Q3DScene',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtDataVisualization:Q3DScene'),
           )),
      ),
      'updateTextures': (
          ('_ZN18Abstract3DRenderer14updateTexturesEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'initSelectionBuffer': (
          ('_ZN18Abstract3DRenderer19initSelectionBufferEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'updateSelectionState': (
          ('_ZN18Abstract3DRenderer20updateSelectionStateENS_14SelectionSta'
           'teE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'QtDataVisualization:Abstract3DRenderer.SelectionState'),
           )),
      ),
      'updateDepthBuffer': (
          ('_ZN18Abstract3DRenderer17updateDepthBufferEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'updateShadowQuality': (
          ('_ZN18Abstract3DRenderer19updateShadowQualityEN16QAbstract3DGrap'
           'h13ShadowQualityE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'QtDataVisualization:QAbstract3DGraph.ShadowQuality'),
           )),
      ),
      'initShaders': (
          ('_ZN18Abstract3DRenderer11initShadersERK7QStringS2_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('address', 'text', ''),
           )),
      ),
      'initGradientShaders': (
          ('_ZN18Abstract3DRenderer19initGradientShadersERK7QStringS2_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('address', 'text', ''),
           )),
      ),
      'initStaticSelectedItemShaders': (
          ('_ZN18Abstract3DRenderer29initStaticSelectedItemShadersERK7QStri'
           'ngS2_S2_S2_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('address', 'text', ''),
               ('address', 'text', ''),
               ('address', 'text', ''),
           )),
      ),
      'initBackgroundShaders': (
          ('_ZN18Abstract3DRenderer21initBackgroundShadersERK7QStringS2_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('address', 'text', ''),
           )),
      ),
      'initCustomItemShaders': (
          ('_ZN18Abstract3DRenderer21initCustomItemShadersERK7QStringS2_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('address', 'text', ''),
           )),
      ),
      'initVolumeTextureShaders': (
          ('_ZN18Abstract3DRenderer24initVolumeTextureShadersERK7QStringS2_'
           'S2_S2_S2_S2_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('address', 'text', ''),
               ('address', 'text', ''),
               ('address', 'text', ''),
               ('address', 'text', ''),
               ('address', 'text', ''),
           )),
      ),
      'initLabelShaders': (
          ('_ZN18Abstract3DRenderer16initLabelShadersERK7QStringS2_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('address', 'text', ''),
           )),
      ),
      'initCursorPositionShaders': (
          ('_ZN18Abstract3DRenderer25initCursorPositionShadersERK7QStringS2'
           '_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('address', 'text', ''),
           )),
      ),
      'initCursorPositionBuffer': (
          ('_ZN18Abstract3DRenderer24initCursorPositionBufferEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'updateAxisType': (
          ('_ZN18Abstract3DRenderer14updateAxisTypeEN15QAbstract3DAxis15Axi'
           'sOrientationENS0_8AxisTypeE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'QtDataVisualization:QAbstract3DAxis.AxisOrientation'),
               ('int', 'enum',
                'QtDataVisualization:QAbstract3DAxis.AxisType'),
           )),
      ),
      'updateAxisTitle': (
          ('_ZN18Abstract3DRenderer15updateAxisTitleEN15QAbstract3DAxis15Ax'
           'isOrientationERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'QtDataVisualization:QAbstract3DAxis.AxisOrientation'),
               ('address', 'text', ''),
           )),
      ),
      'updateAxisLabels': (
          ('_ZN18Abstract3DRenderer16updateAxisLabelsEN15QAbstract3DAxis15A'
           'xisOrientationERK5QListI7QStringE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'QtDataVisualization:QAbstract3DAxis.AxisOrientation'),
               ('address', 'list', 'QList|text'),
           )),
      ),
      'updateAxisRange': (
          ('_ZN18Abstract3DRenderer15updateAxisRangeEN15QAbstract3DAxis15Ax'
           'isOrientationEff',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'QtDataVisualization:QAbstract3DAxis.AxisOrientation'),
               ('float', 'number', ''),
               ('float', 'number', ''),
           )),
      ),
      'updateAxisSegmentCount': (
          ('_ZN18Abstract3DRenderer22updateAxisSegmentCountEN15QAbstract3DA'
           'xis15AxisOrientationEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'QtDataVisualization:QAbstract3DAxis.AxisOrientation'),
               ('int', 'number', ''),
           )),
      ),
      'updateAxisSubSegmentCount': (
          ('_ZN18Abstract3DRenderer25updateAxisSubSegmentCountEN15QAbstract'
           '3DAxis15AxisOrientationEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'QtDataVisualization:QAbstract3DAxis.AxisOrientation'),
               ('int', 'number', ''),
           )),
      ),
      'updateAxisLabelFormat': (
          ('_ZN18Abstract3DRenderer21updateAxisLabelFormatEN15QAbstract3DAx'
           'is15AxisOrientationERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'QtDataVisualization:QAbstract3DAxis.AxisOrientation'),
               ('address', 'text', ''),
           )),
      ),
      'updateAxisReversed': (
          ('_ZN18Abstract3DRenderer18updateAxisReversedEN15QAbstract3DAxis1'
           '5AxisOrientationEb',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'QtDataVisualization:QAbstract3DAxis.AxisOrientation'),
               ('bool', 'number', ''),
           )),
      ),
      'updateAxisFormatter': (
          ('_ZN18Abstract3DRenderer19updateAxisFormatterEN15QAbstract3DAxis'
           '15AxisOrientationEP21QValue3DAxisFormatter',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'QtDataVisualization:QAbstract3DAxis.AxisOrientation'),
               ('address', 'address',
                'QtDataVisualization:QValue3DAxisFormatter'),
           )),
      ),
      'updateAxisLabelAutoRotation': (
          ('_ZN18Abstract3DRenderer27updateAxisLabelAutoRotationEN15QAbstra'
           'ct3DAxis15AxisOrientationEf',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'QtDataVisualization:QAbstract3DAxis.AxisOrientation'),
               ('float', 'number', ''),
           )),
      ),
      'updateAxisTitleVisibility': (
          ('_ZN18Abstract3DRenderer25updateAxisTitleVisibilityEN15QAbstract'
           '3DAxis15AxisOrientationEb',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'QtDataVisualization:QAbstract3DAxis.AxisOrientation'),
               ('bool', 'number', ''),
           )),
      ),
      'updateAxisTitleFixed': (
          ('_ZN18Abstract3DRenderer20updateAxisTitleFixedEN15QAbstract3DAxi'
           's15AxisOrientationEb',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'QtDataVisualization:QAbstract3DAxis.AxisOrientation'),
               ('bool', 'number', ''),
           )),
      ),
      'modifiedSeriesList': (
          ('_ZN18Abstract3DRenderer18modifiedSeriesListERK5QListIP17QAbstra'
           'ct3DSeriesE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'list',
                'QList|QtDataVisualization:QAbstract3DSeries'),
           )),
      ),
      'fixMeshFileName': (
          ('_ZN18Abstract3DRenderer15fixMeshFileNameER7QStringN17QAbstract3'
           'DSeries4MeshE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text reference', ''),
               ('int', 'enum', 'QtDataVisualization:QAbstract3DSeries.Mesh'),
           )),
      ),
      'addCustomItem': (
          ('_ZN18Abstract3DRenderer13addCustomItemEP13QCustom3DItem',
           ('address', 'address', 'QtDataVisualization:CustomRenderItem'),
           (
               ('address', 'address', 'QtDataVisualization:QCustom3DItem'),
           )),
      ),
      'updateCustomItem': (
          ('_ZN18Abstract3DRenderer16updateCustomItemEP16CustomRenderItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtDataVisualization:CustomRenderItem'),
           )),
      ),
      'updateAspectRatio': (
          ('_ZN18Abstract3DRenderer17updateAspectRatioEf',
           ('nothing', 'nothing', ''),
           (
               ('float', 'number', ''),
           )),
      ),
      'updateHorizontalAspectRatio': (
          ('_ZN18Abstract3DRenderer27updateHorizontalAspectRatioEf',
           ('nothing', 'nothing', ''),
           (
               ('float', 'number', ''),
           )),
      ),
      'updatePolar': (
          ('_ZN18Abstract3DRenderer11updatePolarEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'updateRadialLabelOffset': (
          ('_ZN18Abstract3DRenderer23updateRadialLabelOffsetEf',
           ('nothing', 'nothing', ''),
           (
               ('float', 'number', ''),
           )),
      ),
      'updateMargin': (
          ('_ZN18Abstract3DRenderer12updateMarginEf',
           ('nothing', 'nothing', ''),
           (
               ('float', 'number', ''),
           )),
      ),
      'convertPositionToTranslation': (
          ('_ZN18Abstract3DRenderer28convertPositionToTranslationERK9QVecto'
           'r3Db',
           ('address', 'value', 'QtGui:QVector3D'),
           (
               ('address', 'value', 'QtGui:QVector3D'),
               ('bool', 'number', ''),
           )),
      ),
      'contextCleanup': (
          ('_ZN18Abstract3DRenderer14contextCleanupEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'initializeOpenGL': (
          ('_ZN18Abstract3DRenderer16initializeOpenGLEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'handleShadowQualityChange': (
          ('_ZN18Abstract3DRenderer25handleShadowQualityChangeEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'handleResize': (
          ('_ZN18Abstract3DRenderer12handleResizeEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'lowerShadowQuality': (
          ('_ZN18Abstract3DRenderer18lowerShadowQualityEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'fixCameraTarget': (
          ('_ZN18Abstract3DRenderer15fixCameraTargetER9QVector3D',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QVector3D'),
           )),
      ),
      'getVisibleItemBounds': (
          ('_ZN18Abstract3DRenderer20getVisibleItemBoundsER9QVector3DS1_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QVector3D'),
               ('address', 'address', 'QtGui:QVector3D'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Abstract3DRenderer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_hasNegativeValues = Field()
  m_cachedTheme = Field()
  m_drawer = Field()
  m_viewport = Field()
  m_cachedShadowQuality = Field()
  m_autoScaleAdjustment = Field()
  m_cachedSelectionMode = Field()
  m_cachedOptimizationHint = Field()
  m_textureHelper = Field()
  m_depthTexture = Field()
  m_cachedScene = Field()
  m_selectionDirty = Field()
  m_selectionState = Field()
  m_inputPosition = Field()
  m_renderCacheList = Field()
  m_customRenderCache = Field()
  m_customItemDrawOrder = Field()
  m_primarySubViewport = Field()
  m_secondarySubViewport = Field()
  m_devicePixelRatio = Field()
  m_selectionLabelDirty = Field()
  m_clickResolved = Field()
  m_graphPositionQueryPending = Field()
  m_graphPositionQueryResolved = Field()
  m_clickedSeries = Field()
  m_clickedType = Field()
  m_selectedLabelIndex = Field()
  m_selectedCustomItemIndex = Field()
  m_queriedGraphPosition = Field()
  m_graphPositionQuery = Field()
  m_selectionLabel = Field()
  m_selectionLabelItem = Field()
  m_visibleSeriesCount = Field()
  m_customItemShader = Field()
  m_volumeTextureShader = Field()
  m_volumeTextureLowDefShader = Field()
  m_volumeTextureSliceShader = Field()
  m_volumeSliceFrameShader = Field()
  m_labelShader = Field()
  m_cursorPositionShader = Field()
  m_cursorPositionFrameBuffer = Field()
  m_cursorPositionTexture = Field()
  m_useOrthoProjection = Field()
  m_xFlipped = Field()
  m_yFlipped = Field()
  m_zFlipped = Field()
  m_yFlippedForGrid = Field()
  m_backgroundObj = Field()
  m_gridLineObj = Field()
  m_labelObj = Field()
  m_positionMapperObj = Field()
  m_graphAspectRatio = Field()
  m_graphHorizontalAspectRatio = Field()
  m_polarGraph = Field()
  m_radialLabelOffset = Field()
  m_polarRadius = Field()
  m_xRightAngleRotation = Field()
  m_yRightAngleRotation = Field()
  m_zRightAngleRotation = Field()
  m_xRightAngleRotationNeg = Field()
  m_yRightAngleRotationNeg = Field()
  m_zRightAngleRotationNeg = Field()
  m_xFlipRotation = Field()
  m_zFlipRotation = Field()
  m_requestedMargin = Field()
  m_vBackgroundMargin = Field()
  m_hBackgroundMargin = Field()
  m_scaleXWithBackground = Field()
  m_scaleYWithBackground = Field()
  m_scaleZWithBackground = Field()
  m_oldCameraTarget = Field()
  m_reflectionEnabled = Field()
  m_reflectivity = Field()
  m_locale = Field()
  m_funcs_2_1 = Field()
  m_context = Field()
  m_isOpenGLES = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_hasNegativeValues.GET
  def _getM_hasNegativeValues(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DRenderer::m_hasNegativeValues'.
    """
    #  reads the data member bool Abstract3DRenderer::m_hasNegativeValues
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer19m_hasNegativeValues',
    )

  @m_cachedTheme.GET
  def _getM_cachedTheme(self) -> Optional[Q3DTheme]:
    """
    Reads Qt's data member 'Q3DTheme * Abstract3DRenderer::m_cachedTheme'.
    """
    #  reads the data member Q3DTheme * Abstract3DRenderer::m_cachedTheme
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer13m_cachedTheme',
    )
    from . import Q3DTheme
    return Q3DTheme._cuteAt(address)

  @m_drawer.GET
  def _getM_drawer(self) -> Optional[Drawer]:
    """
    Reads Qt's data member 'Drawer * Abstract3DRenderer::m_drawer'.
    """
    #  reads the data member Drawer * Abstract3DRenderer::m_drawer
    address = self.uglySide.call('ritual_get_18Abstract3DRenderer8m_drawer')
    from . import Drawer
    return Drawer._cuteAt(address)

  @m_viewport.GET
  def _getM_viewport(self) -> QRect:
    """
    Reads Qt's data member 'QRect Abstract3DRenderer::m_viewport' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Abstract3DRenderer. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect Abstract3DRenderer::m_viewport
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer10m_viewport',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_cachedShadowQuality.GET
  def _getM_cachedShadowQuality(self) -> QAbstract3DGraph.ShadowQuality:
    """
    Reads Qt's data member 'QAbstract3DGraph::ShadowQuality
    Abstract3DRenderer::m_cachedShadowQuality'.
    """
    #  reads the data member QAbstract3DGraph::ShadowQuality
    #      Abstract3DRenderer::m_cachedShadowQuality
    return QAbstract3DGraph.ShadowQuality(self.uglySide.call(
        'ritual_get_18Abstract3DRenderer21m_cachedShadowQuality',
    ))

  @m_autoScaleAdjustment.GET
  def _getM_autoScaleAdjustment(self) -> float:
    """
    Reads Qt's data member 'GLfloat
    Abstract3DRenderer::m_autoScaleAdjustment'.
    """
    #  reads the data member GLfloat
    #      Abstract3DRenderer::m_autoScaleAdjustment
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer21m_autoScaleAdjustment',
    )

  @m_cachedSelectionMode.GET
  def _getM_cachedSelectionMode(self) -> QAbstract3DGraph.SelectionFlags:
    """
    Reads Qt's data member 'QAbstract3DGraph::SelectionFlags
    Abstract3DRenderer::m_cachedSelectionMode'.
    """
    #  reads the data member QAbstract3DGraph::SelectionFlags
    #      Abstract3DRenderer::m_cachedSelectionMode
    return QAbstract3DGraph.SelectionFlags(self.uglySide.call(
        'ritual_get_18Abstract3DRenderer21m_cachedSelectionMode',
    ))

  @m_cachedOptimizationHint.GET
  def _getM_cachedOptimizationHint(
      self,
  ) -> QAbstract3DGraph.OptimizationHints:
    """
    Reads Qt's data member 'QAbstract3DGraph::OptimizationHints
    Abstract3DRenderer::m_cachedOptimizationHint'.
    """
    #  reads the data member QAbstract3DGraph::OptimizationHints
    #      Abstract3DRenderer::m_cachedOptimizationHint
    return QAbstract3DGraph.OptimizationHints(self.uglySide.call(
        'ritual_get_18Abstract3DRenderer24m_cachedOptimizationHint',
    ))

  @m_textureHelper.GET
  def _getM_textureHelper(self) -> Optional[TextureHelper]:
    """
    Reads Qt's data member 'TextureHelper *
    Abstract3DRenderer::m_textureHelper'.
    """
    #  reads the data member TextureHelper *
    #      Abstract3DRenderer::m_textureHelper
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer15m_textureHelper',
    )
    from . import TextureHelper
    return TextureHelper._cuteAt(address)

  @m_depthTexture.GET
  def _getM_depthTexture(self) -> int:
    """
    Reads Qt's data member 'GLuint Abstract3DRenderer::m_depthTexture'.
    """
    #  reads the data member GLuint Abstract3DRenderer::m_depthTexture
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer14m_depthTexture',
    )

  @m_cachedScene.GET
  def _getM_cachedScene(self) -> Optional[Q3DScene]:
    """
    Reads Qt's data member 'Q3DScene * Abstract3DRenderer::m_cachedScene'.
    """
    #  reads the data member Q3DScene * Abstract3DRenderer::m_cachedScene
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer13m_cachedScene',
    )
    from . import Q3DScene
    return Q3DScene._cuteAt(address)

  @m_selectionDirty.GET
  def _getM_selectionDirty(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DRenderer::m_selectionDirty'.
    """
    #  reads the data member bool Abstract3DRenderer::m_selectionDirty
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer16m_selectionDirty',
    )

  @m_selectionState.GET
  def _getM_selectionState(self) -> SelectionState:
    """
    Reads Qt's data member 'Abstract3DRenderer::SelectionState
    Abstract3DRenderer::m_selectionState'.
    """
    #  reads the data member SelectionState
    #      Abstract3DRenderer::m_selectionState
    return Abstract3DRenderer.SelectionState(self.uglySide.call(
        'ritual_get_18Abstract3DRenderer16m_selectionState',
    ))

  @m_inputPosition.GET
  def _getM_inputPosition(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint Abstract3DRenderer::m_inputPosition' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Abstract3DRenderer. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPoint Abstract3DRenderer::m_inputPosition
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer15m_inputPosition',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_renderCacheList.GET
  def _getM_renderCacheList(
      self,
  ) -> QHash[QAbstract3DSeries, SeriesRenderCache]:
    """
    Reads Qt's data member 'QHash<QAbstract3DSeries *, SeriesRenderCache *>
    Abstract3DRenderer::m_renderCacheList' in place: what it gives stands for
    the member itself, and a change made through it changes this
    Abstract3DRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QAbstract3DSeries *, SeriesRenderCache *>
    #      Abstract3DRenderer::m_renderCacheList
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer17m_renderCacheList',
    )
    from . import SeriesRenderCache
    return QHash[QAbstract3DSeries, SeriesRenderCache]._cuteInside(address, self)

  @m_customRenderCache.GET
  def _getM_customRenderCache(
      self,
  ) -> QHash[QCustom3DItem, CustomRenderItem]:
    """
    Reads Qt's data member 'CustomRenderItemArray
    Abstract3DRenderer::m_customRenderCache' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Abstract3DRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member CustomRenderItemArray
    #      Abstract3DRenderer::m_customRenderCache
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer19m_customRenderCache',
    )
    from . import CustomRenderItem
    return QHash[QCustom3DItem, CustomRenderItem]._cuteInside(address, self)

  @m_customItemDrawOrder.GET
  def _getM_customItemDrawOrder(self) -> QList[QCustom3DItem]:
    """
    Reads Qt's data member 'QList<QCustom3DItem *>
    Abstract3DRenderer::m_customItemDrawOrder' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Abstract3DRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QCustom3DItem *>
    #      Abstract3DRenderer::m_customItemDrawOrder
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer21m_customItemDrawOrder',
    )
    from . import QCustom3DItem
    return QList[QCustom3DItem]._cuteInside(address, self)

  @m_primarySubViewport.GET
  def _getM_primarySubViewport(self) -> QRect:
    """
    Reads Qt's data member 'QRect Abstract3DRenderer::m_primarySubViewport'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Abstract3DRenderer. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRect Abstract3DRenderer::m_primarySubViewport
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer20m_primarySubViewport',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_secondarySubViewport.GET
  def _getM_secondarySubViewport(self) -> QRect:
    """
    Reads Qt's data member 'QRect Abstract3DRenderer::m_secondarySubViewport'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Abstract3DRenderer. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRect Abstract3DRenderer::m_secondarySubViewport
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer22m_secondarySubViewport',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_devicePixelRatio.GET
  def _getM_devicePixelRatio(self) -> float:
    """
    Reads Qt's data member 'float Abstract3DRenderer::m_devicePixelRatio'.
    """
    #  reads the data member float Abstract3DRenderer::m_devicePixelRatio
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer18m_devicePixelRatio',
    )

  @m_selectionLabelDirty.GET
  def _getM_selectionLabelDirty(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DRenderer::m_selectionLabelDirty'.
    """
    #  reads the data member bool Abstract3DRenderer::m_selectionLabelDirty
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer21m_selectionLabelDirty',
    )

  @m_clickResolved.GET
  def _getM_clickResolved(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DRenderer::m_clickResolved'.
    """
    #  reads the data member bool Abstract3DRenderer::m_clickResolved
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer15m_clickResolved',
    )

  @m_graphPositionQueryPending.GET
  def _getM_graphPositionQueryPending(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DRenderer::m_graphPositionQueryPending'.
    """
    #  reads the data member bool
    #      Abstract3DRenderer::m_graphPositionQueryPending
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer27m_graphPositionQueryPending',
    )

  @m_graphPositionQueryResolved.GET
  def _getM_graphPositionQueryResolved(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DRenderer::m_graphPositionQueryResolved'.
    """
    #  reads the data member bool
    #      Abstract3DRenderer::m_graphPositionQueryResolved
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer28m_graphPositionQueryResolved',
    )

  @m_clickedSeries.GET
  def _getM_clickedSeries(self) -> Optional[QAbstract3DSeries]:
    """
    Reads Qt's data member 'QAbstract3DSeries *
    Abstract3DRenderer::m_clickedSeries'.
    """
    #  reads the data member QAbstract3DSeries *
    #      Abstract3DRenderer::m_clickedSeries
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer15m_clickedSeries',
    )
    return QAbstract3DSeries._cuteAt(address)

  @m_clickedType.GET
  def _getM_clickedType(self) -> QAbstract3DGraph.ElementType:
    """
    Reads Qt's data member 'QAbstract3DGraph::ElementType
    Abstract3DRenderer::m_clickedType'.
    """
    #  reads the data member QAbstract3DGraph::ElementType
    #      Abstract3DRenderer::m_clickedType
    return QAbstract3DGraph.ElementType(self.uglySide.call(
        'ritual_get_18Abstract3DRenderer13m_clickedType',
    ))

  @m_selectedLabelIndex.GET
  def _getM_selectedLabelIndex(self) -> int:
    """
    Reads Qt's data member 'int Abstract3DRenderer::m_selectedLabelIndex'.
    """
    #  reads the data member int Abstract3DRenderer::m_selectedLabelIndex
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer20m_selectedLabelIndex',
    )

  @m_selectedCustomItemIndex.GET
  def _getM_selectedCustomItemIndex(self) -> int:
    """
    Reads Qt's data member 'int
    Abstract3DRenderer::m_selectedCustomItemIndex'.
    """
    #  reads the data member int
    #      Abstract3DRenderer::m_selectedCustomItemIndex
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer25m_selectedCustomItemIndex',
    )

  @m_queriedGraphPosition.GET
  def _getM_queriedGraphPosition(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Abstract3DRenderer::m_queriedGraphPosition' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Abstract3DRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      Abstract3DRenderer::m_queriedGraphPosition
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer22m_queriedGraphPosition',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_graphPositionQuery.GET
  def _getM_graphPositionQuery(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint Abstract3DRenderer::m_graphPositionQuery'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Abstract3DRenderer. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPoint Abstract3DRenderer::m_graphPositionQuery
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer20m_graphPositionQuery',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_selectionLabel.GET
  def _getM_selectionLabel(self) -> str:
    """
    Reads Qt's data member 'QString Abstract3DRenderer::m_selectionLabel'.
    """
    #  reads the data member QString Abstract3DRenderer::m_selectionLabel
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer16m_selectionLabel',
    )

  @m_selectionLabelItem.GET
  def _getM_selectionLabelItem(self) -> Optional[LabelItem]:
    """
    Reads Qt's data member 'LabelItem *
    Abstract3DRenderer::m_selectionLabelItem'.
    """
    #  reads the data member LabelItem *
    #      Abstract3DRenderer::m_selectionLabelItem
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer20m_selectionLabelItem',
    )
    from . import LabelItem
    return LabelItem._cuteAt(address)

  @m_visibleSeriesCount.GET
  def _getM_visibleSeriesCount(self) -> int:
    """
    Reads Qt's data member 'int Abstract3DRenderer::m_visibleSeriesCount'.
    """
    #  reads the data member int Abstract3DRenderer::m_visibleSeriesCount
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer20m_visibleSeriesCount',
    )

  @m_customItemShader.GET
  def _getM_customItemShader(self) -> Optional[ShaderHelper]:
    """
    Reads Qt's data member 'ShaderHelper *
    Abstract3DRenderer::m_customItemShader'.
    """
    #  reads the data member ShaderHelper *
    #      Abstract3DRenderer::m_customItemShader
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer18m_customItemShader',
    )
    from . import ShaderHelper
    return ShaderHelper._cuteAt(address)

  @m_volumeTextureShader.GET
  def _getM_volumeTextureShader(self) -> Optional[ShaderHelper]:
    """
    Reads Qt's data member 'ShaderHelper *
    Abstract3DRenderer::m_volumeTextureShader'.
    """
    #  reads the data member ShaderHelper *
    #      Abstract3DRenderer::m_volumeTextureShader
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer21m_volumeTextureShader',
    )
    from . import ShaderHelper
    return ShaderHelper._cuteAt(address)

  @m_volumeTextureLowDefShader.GET
  def _getM_volumeTextureLowDefShader(self) -> Optional[ShaderHelper]:
    """
    Reads Qt's data member 'ShaderHelper *
    Abstract3DRenderer::m_volumeTextureLowDefShader'.
    """
    #  reads the data member ShaderHelper *
    #      Abstract3DRenderer::m_volumeTextureLowDefShader
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer27m_volumeTextureLowDefShader',
    )
    from . import ShaderHelper
    return ShaderHelper._cuteAt(address)

  @m_volumeTextureSliceShader.GET
  def _getM_volumeTextureSliceShader(self) -> Optional[ShaderHelper]:
    """
    Reads Qt's data member 'ShaderHelper *
    Abstract3DRenderer::m_volumeTextureSliceShader'.
    """
    #  reads the data member ShaderHelper *
    #      Abstract3DRenderer::m_volumeTextureSliceShader
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer26m_volumeTextureSliceShader',
    )
    from . import ShaderHelper
    return ShaderHelper._cuteAt(address)

  @m_volumeSliceFrameShader.GET
  def _getM_volumeSliceFrameShader(self) -> Optional[ShaderHelper]:
    """
    Reads Qt's data member 'ShaderHelper *
    Abstract3DRenderer::m_volumeSliceFrameShader'.
    """
    #  reads the data member ShaderHelper *
    #      Abstract3DRenderer::m_volumeSliceFrameShader
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer24m_volumeSliceFrameShader',
    )
    from . import ShaderHelper
    return ShaderHelper._cuteAt(address)

  @m_labelShader.GET
  def _getM_labelShader(self) -> Optional[ShaderHelper]:
    """
    Reads Qt's data member 'ShaderHelper *
    Abstract3DRenderer::m_labelShader'.
    """
    #  reads the data member ShaderHelper * Abstract3DRenderer::m_labelShader
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer13m_labelShader',
    )
    from . import ShaderHelper
    return ShaderHelper._cuteAt(address)

  @m_cursorPositionShader.GET
  def _getM_cursorPositionShader(self) -> Optional[ShaderHelper]:
    """
    Reads Qt's data member 'ShaderHelper *
    Abstract3DRenderer::m_cursorPositionShader'.
    """
    #  reads the data member ShaderHelper *
    #      Abstract3DRenderer::m_cursorPositionShader
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer22m_cursorPositionShader',
    )
    from . import ShaderHelper
    return ShaderHelper._cuteAt(address)

  @m_cursorPositionFrameBuffer.GET
  def _getM_cursorPositionFrameBuffer(self) -> int:
    """
    Reads Qt's data member 'GLuint
    Abstract3DRenderer::m_cursorPositionFrameBuffer'.
    """
    #  reads the data member GLuint
    #      Abstract3DRenderer::m_cursorPositionFrameBuffer
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer27m_cursorPositionFrameBuffer',
    )

  @m_cursorPositionTexture.GET
  def _getM_cursorPositionTexture(self) -> int:
    """
    Reads Qt's data member 'GLuint
    Abstract3DRenderer::m_cursorPositionTexture'.
    """
    #  reads the data member GLuint
    #      Abstract3DRenderer::m_cursorPositionTexture
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer23m_cursorPositionTexture',
    )

  @m_useOrthoProjection.GET
  def _getM_useOrthoProjection(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DRenderer::m_useOrthoProjection'.
    """
    #  reads the data member bool Abstract3DRenderer::m_useOrthoProjection
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer20m_useOrthoProjection',
    )

  @m_xFlipped.GET
  def _getM_xFlipped(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DRenderer::m_xFlipped'.
    """
    #  reads the data member bool Abstract3DRenderer::m_xFlipped
    return self.uglySide.call('ritual_get_18Abstract3DRenderer10m_xFlipped')

  @m_yFlipped.GET
  def _getM_yFlipped(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DRenderer::m_yFlipped'.
    """
    #  reads the data member bool Abstract3DRenderer::m_yFlipped
    return self.uglySide.call('ritual_get_18Abstract3DRenderer10m_yFlipped')

  @m_zFlipped.GET
  def _getM_zFlipped(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DRenderer::m_zFlipped'.
    """
    #  reads the data member bool Abstract3DRenderer::m_zFlipped
    return self.uglySide.call('ritual_get_18Abstract3DRenderer10m_zFlipped')

  @m_yFlippedForGrid.GET
  def _getM_yFlippedForGrid(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DRenderer::m_yFlippedForGrid'.
    """
    #  reads the data member bool Abstract3DRenderer::m_yFlippedForGrid
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer17m_yFlippedForGrid',
    )

  @m_backgroundObj.GET
  def _getM_backgroundObj(self) -> Optional[ObjectHelper]:
    """
    Reads Qt's data member 'ObjectHelper *
    Abstract3DRenderer::m_backgroundObj'.
    """
    #  reads the data member ObjectHelper *
    #      Abstract3DRenderer::m_backgroundObj
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer15m_backgroundObj',
    )
    from . import ObjectHelper
    return ObjectHelper._cuteAt(address)

  @m_gridLineObj.GET
  def _getM_gridLineObj(self) -> Optional[ObjectHelper]:
    """
    Reads Qt's data member 'ObjectHelper *
    Abstract3DRenderer::m_gridLineObj'.
    """
    #  reads the data member ObjectHelper * Abstract3DRenderer::m_gridLineObj
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer13m_gridLineObj',
    )
    from . import ObjectHelper
    return ObjectHelper._cuteAt(address)

  @m_labelObj.GET
  def _getM_labelObj(self) -> Optional[ObjectHelper]:
    """
    Reads Qt's data member 'ObjectHelper * Abstract3DRenderer::m_labelObj'.
    """
    #  reads the data member ObjectHelper * Abstract3DRenderer::m_labelObj
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer10m_labelObj',
    )
    from . import ObjectHelper
    return ObjectHelper._cuteAt(address)

  @m_positionMapperObj.GET
  def _getM_positionMapperObj(self) -> Optional[ObjectHelper]:
    """
    Reads Qt's data member 'ObjectHelper *
    Abstract3DRenderer::m_positionMapperObj'.
    """
    #  reads the data member ObjectHelper *
    #      Abstract3DRenderer::m_positionMapperObj
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer19m_positionMapperObj',
    )
    from . import ObjectHelper
    return ObjectHelper._cuteAt(address)

  @m_graphAspectRatio.GET
  def _getM_graphAspectRatio(self) -> float:
    """
    Reads Qt's data member 'float Abstract3DRenderer::m_graphAspectRatio'.
    """
    #  reads the data member float Abstract3DRenderer::m_graphAspectRatio
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer18m_graphAspectRatio',
    )

  @m_graphHorizontalAspectRatio.GET
  def _getM_graphHorizontalAspectRatio(self) -> float:
    """
    Reads Qt's data member 'float
    Abstract3DRenderer::m_graphHorizontalAspectRatio'.
    """
    #  reads the data member float
    #      Abstract3DRenderer::m_graphHorizontalAspectRatio
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer28m_graphHorizontalAspectRatio',
    )

  @m_polarGraph.GET
  def _getM_polarGraph(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DRenderer::m_polarGraph'.
    """
    #  reads the data member bool Abstract3DRenderer::m_polarGraph
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer12m_polarGraph',
    )

  @m_radialLabelOffset.GET
  def _getM_radialLabelOffset(self) -> float:
    """
    Reads Qt's data member 'float Abstract3DRenderer::m_radialLabelOffset'.
    """
    #  reads the data member float Abstract3DRenderer::m_radialLabelOffset
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer19m_radialLabelOffset',
    )

  @m_polarRadius.GET
  def _getM_polarRadius(self) -> float:
    """
    Reads Qt's data member 'float Abstract3DRenderer::m_polarRadius'.
    """
    #  reads the data member float Abstract3DRenderer::m_polarRadius
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer13m_polarRadius',
    )

  @m_xRightAngleRotation.GET
  def _getM_xRightAngleRotation(self) -> QQuaternion:
    """
    Reads Qt's data member 'QQuaternion
    Abstract3DRenderer::m_xRightAngleRotation' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Abstract3DRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QQuaternion
    #      Abstract3DRenderer::m_xRightAngleRotation
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer21m_xRightAngleRotation',
    )
    from ..QtGui import QQuaternion
    return QQuaternion._cuteInside(address, self)

  @m_yRightAngleRotation.GET
  def _getM_yRightAngleRotation(self) -> QQuaternion:
    """
    Reads Qt's data member 'QQuaternion
    Abstract3DRenderer::m_yRightAngleRotation' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Abstract3DRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QQuaternion
    #      Abstract3DRenderer::m_yRightAngleRotation
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer21m_yRightAngleRotation',
    )
    from ..QtGui import QQuaternion
    return QQuaternion._cuteInside(address, self)

  @m_zRightAngleRotation.GET
  def _getM_zRightAngleRotation(self) -> QQuaternion:
    """
    Reads Qt's data member 'QQuaternion
    Abstract3DRenderer::m_zRightAngleRotation' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Abstract3DRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QQuaternion
    #      Abstract3DRenderer::m_zRightAngleRotation
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer21m_zRightAngleRotation',
    )
    from ..QtGui import QQuaternion
    return QQuaternion._cuteInside(address, self)

  @m_xRightAngleRotationNeg.GET
  def _getM_xRightAngleRotationNeg(self) -> QQuaternion:
    """
    Reads Qt's data member 'QQuaternion
    Abstract3DRenderer::m_xRightAngleRotationNeg' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Abstract3DRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QQuaternion
    #      Abstract3DRenderer::m_xRightAngleRotationNeg
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer24m_xRightAngleRotationNeg',
    )
    from ..QtGui import QQuaternion
    return QQuaternion._cuteInside(address, self)

  @m_yRightAngleRotationNeg.GET
  def _getM_yRightAngleRotationNeg(self) -> QQuaternion:
    """
    Reads Qt's data member 'QQuaternion
    Abstract3DRenderer::m_yRightAngleRotationNeg' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Abstract3DRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QQuaternion
    #      Abstract3DRenderer::m_yRightAngleRotationNeg
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer24m_yRightAngleRotationNeg',
    )
    from ..QtGui import QQuaternion
    return QQuaternion._cuteInside(address, self)

  @m_zRightAngleRotationNeg.GET
  def _getM_zRightAngleRotationNeg(self) -> QQuaternion:
    """
    Reads Qt's data member 'QQuaternion
    Abstract3DRenderer::m_zRightAngleRotationNeg' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Abstract3DRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QQuaternion
    #      Abstract3DRenderer::m_zRightAngleRotationNeg
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer24m_zRightAngleRotationNeg',
    )
    from ..QtGui import QQuaternion
    return QQuaternion._cuteInside(address, self)

  @m_xFlipRotation.GET
  def _getM_xFlipRotation(self) -> QQuaternion:
    """
    Reads Qt's data member 'QQuaternion Abstract3DRenderer::m_xFlipRotation'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Abstract3DRenderer. It keeps this object alive
    while it is held.
    """
    #  reads the data member QQuaternion Abstract3DRenderer::m_xFlipRotation
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer15m_xFlipRotation',
    )
    from ..QtGui import QQuaternion
    return QQuaternion._cuteInside(address, self)

  @m_zFlipRotation.GET
  def _getM_zFlipRotation(self) -> QQuaternion:
    """
    Reads Qt's data member 'QQuaternion Abstract3DRenderer::m_zFlipRotation'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Abstract3DRenderer. It keeps this object alive
    while it is held.
    """
    #  reads the data member QQuaternion Abstract3DRenderer::m_zFlipRotation
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer15m_zFlipRotation',
    )
    from ..QtGui import QQuaternion
    return QQuaternion._cuteInside(address, self)

  @m_requestedMargin.GET
  def _getM_requestedMargin(self) -> float:
    """
    Reads Qt's data member 'float Abstract3DRenderer::m_requestedMargin'.
    """
    #  reads the data member float Abstract3DRenderer::m_requestedMargin
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer17m_requestedMargin',
    )

  @m_vBackgroundMargin.GET
  def _getM_vBackgroundMargin(self) -> float:
    """
    Reads Qt's data member 'float Abstract3DRenderer::m_vBackgroundMargin'.
    """
    #  reads the data member float Abstract3DRenderer::m_vBackgroundMargin
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer19m_vBackgroundMargin',
    )

  @m_hBackgroundMargin.GET
  def _getM_hBackgroundMargin(self) -> float:
    """
    Reads Qt's data member 'float Abstract3DRenderer::m_hBackgroundMargin'.
    """
    #  reads the data member float Abstract3DRenderer::m_hBackgroundMargin
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer19m_hBackgroundMargin',
    )

  @m_scaleXWithBackground.GET
  def _getM_scaleXWithBackground(self) -> float:
    """
    Reads Qt's data member 'float
    Abstract3DRenderer::m_scaleXWithBackground'.
    """
    #  reads the data member float Abstract3DRenderer::m_scaleXWithBackground
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer22m_scaleXWithBackground',
    )

  @m_scaleYWithBackground.GET
  def _getM_scaleYWithBackground(self) -> float:
    """
    Reads Qt's data member 'float
    Abstract3DRenderer::m_scaleYWithBackground'.
    """
    #  reads the data member float Abstract3DRenderer::m_scaleYWithBackground
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer22m_scaleYWithBackground',
    )

  @m_scaleZWithBackground.GET
  def _getM_scaleZWithBackground(self) -> float:
    """
    Reads Qt's data member 'float
    Abstract3DRenderer::m_scaleZWithBackground'.
    """
    #  reads the data member float Abstract3DRenderer::m_scaleZWithBackground
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer22m_scaleZWithBackground',
    )

  @m_oldCameraTarget.GET
  def _getM_oldCameraTarget(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D Abstract3DRenderer::m_oldCameraTarget'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Abstract3DRenderer. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D Abstract3DRenderer::m_oldCameraTarget
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer17m_oldCameraTarget',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_reflectionEnabled.GET
  def _getM_reflectionEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DRenderer::m_reflectionEnabled'.
    """
    #  reads the data member bool Abstract3DRenderer::m_reflectionEnabled
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer19m_reflectionEnabled',
    )

  @m_reflectivity.GET
  def _getM_reflectivity(self) -> float:
    """
    Reads Qt's data member 'qreal Abstract3DRenderer::m_reflectivity'.
    """
    #  reads the data member qreal Abstract3DRenderer::m_reflectivity
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer14m_reflectivity',
    )

  @m_locale.GET
  def _getM_locale(self) -> QLocale:
    """
    Reads Qt's data member 'QLocale Abstract3DRenderer::m_locale' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Abstract3DRenderer. It keeps this object alive while it is
    held.
    """
    #  reads the data member QLocale Abstract3DRenderer::m_locale
    address = self.uglySide.call('ritual_get_18Abstract3DRenderer8m_locale')
    from ..QtCore import QLocale
    return QLocale._cuteInside(address, self)

  @m_funcs_2_1.GET
  def _getM_funcs_2_1(self) -> Optional[QOpenGLFunctions_2_1]:
    """
    Reads Qt's data member 'QOpenGLFunctions_2_1 *
    Abstract3DRenderer::m_funcs_2_1'.
    """
    #  reads the data member QOpenGLFunctions_2_1 *
    #      Abstract3DRenderer::m_funcs_2_1
    address = self.uglySide.call(
        'ritual_get_18Abstract3DRenderer11m_funcs_2_1',
    )
    from ..QtOpenGL import QOpenGLFunctions_2_1
    return QOpenGLFunctions_2_1._cuteAt(address)

  @m_context.GET
  def _getM_context(self) -> Optional[QOpenGLContext]:
    """
    Reads Qt's data member 'QPointer<QOpenGLContext>
    Abstract3DRenderer::m_context'.
    """
    #  reads the data member QPointer<QOpenGLContext>
    #      Abstract3DRenderer::m_context
    address = self.uglySide.call('ritual_get_18Abstract3DRenderer9m_context')
    from ..QtGui import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  @m_isOpenGLES.GET
  def _getM_isOpenGLES(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DRenderer::m_isOpenGLES'.
    """
    #  reads the data member bool Abstract3DRenderer::m_isOpenGLES
    return self.uglySide.call(
        'ritual_get_18Abstract3DRenderer12m_isOpenGLES',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Abstract3DRenderer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/abstract3drenderer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Abstract3DRenderer::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18Abstract3DRenderer10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def isClickQueryResolved(self) -> bool:
    """
    Calls Qt's 'bool Abstract3DRenderer::isClickQueryResolved() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#isClickQueryResolved
    """
    #  bool Abstract3DRenderer::isClickQueryResolved() const
    return self.uglySide.call(
        'ritual_ZNK18Abstract3DRenderer20isClickQueryResolvedEv',
    )

  def cachedClickQuery(self) -> QPoint:
    """
    Calls Qt's 'QPoint Abstract3DRenderer::cachedClickQuery() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#cachedClickQuery

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint Abstract3DRenderer::cachedClickQuery() const
    address = self.uglySide.call(
        'ritual_ZNK18Abstract3DRenderer16cachedClickQueryEv',
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def clickedSeries(self) -> Optional[QAbstract3DSeries]:
    """
    Calls Qt's 'QAbstract3DSeries *Abstract3DRenderer::clickedSeries()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#clickedSeries

    Returns
    -------

    Optional[QAbstract3DSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstract3DSeries *Abstract3DRenderer::clickedSeries() const
    address = self.uglySide.call(
        'ritual_ZNK18Abstract3DRenderer13clickedSeriesEv',
    )
    return QAbstract3DSeries._cuteAt(address)

  def isGraphPositionQueryResolved(self) -> bool:
    """
    Calls Qt's 'bool Abstract3DRenderer::isGraphPositionQueryResolved()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html
    """
    #  bool Abstract3DRenderer::isGraphPositionQueryResolved() const
    return self.uglySide.call(
        'ritual_ZNK18Abstract3DRenderer28isGraphPositionQueryResolvedEv',
    )

  def queriedGraphPosition(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D Abstract3DRenderer::queriedGraphPosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#queriedGraphPosition

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D Abstract3DRenderer::queriedGraphPosition() const
    address = self.uglySide.call(
        'ritual_ZNK18Abstract3DRenderer20queriedGraphPositionEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def cachedGraphPositionQuery(self) -> QPoint:
    """
    Calls Qt's 'QPoint Abstract3DRenderer::cachedGraphPositionQuery() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#cachedGraphPositionQuery

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint Abstract3DRenderer::cachedGraphPositionQuery() const
    address = self.uglySide.call(
        'ritual_ZNK18Abstract3DRenderer24cachedGraphPositionQueryEv',
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_hasNegativeValues.SET
  def _setM_hasNegativeValues(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Abstract3DRenderer::m_hasNegativeValues'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasNegativeValues', value, bool)
    #  writes the data member bool Abstract3DRenderer::m_hasNegativeValues
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer19m_hasNegativeValues', value,
    )

  @m_cachedTheme.SET
  def _setM_cachedTheme(self, value: Q3DTheme) -> None:
    """
    Writes Qt's data member 'Q3DTheme * Abstract3DRenderer::m_cachedTheme'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import Q3DTheme
    if not isinstance(value, (Q3DTheme, NoneType)):
      raise TypeException('m_cachedTheme', value, Q3DTheme, NoneType)
    #  writes the data member Q3DTheme * Abstract3DRenderer::m_cachedTheme
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer13m_cachedTheme',
        self._addressOf(value),
    )

  @m_drawer.SET
  def _setM_drawer(self, value: Drawer) -> None:
    """
    Writes Qt's data member 'Drawer * Abstract3DRenderer::m_drawer'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import Drawer
    if not isinstance(value, (Drawer, NoneType)):
      raise TypeException('m_drawer', value, Drawer, NoneType)
    #  writes the data member Drawer * Abstract3DRenderer::m_drawer
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer8m_drawer', self._addressOf(value),
    )

  @m_viewport.SET
  def _setM_viewport(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect Abstract3DRenderer::m_viewport'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_viewport', value, QRect)
    #  writes the data member QRect Abstract3DRenderer::m_viewport
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer10m_viewport', self._valueOf(value),
    )

  @m_cachedShadowQuality.SET
  def _setM_cachedShadowQuality(
      self,
      value: QAbstract3DGraph.ShadowQuality,
  ) -> None:
    """
    Writes Qt's data member 'QAbstract3DGraph::ShadowQuality
    Abstract3DRenderer::m_cachedShadowQuality'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstract3DGraph.ShadowQuality):
      raise TypeException(
          'm_cachedShadowQuality', value, QAbstract3DGraph.ShadowQuality)
    #  writes the data member QAbstract3DGraph::ShadowQuality
    #      Abstract3DRenderer::m_cachedShadowQuality
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer21m_cachedShadowQuality',
        value.value,
    )

  @m_autoScaleAdjustment.SET
  def _setM_autoScaleAdjustment(self, value: float) -> None:
    """
    Writes Qt's data member 'GLfloat
    Abstract3DRenderer::m_autoScaleAdjustment'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_autoScaleAdjustment', value, int, float)
    #  writes the data member GLfloat
    #      Abstract3DRenderer::m_autoScaleAdjustment
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer21m_autoScaleAdjustment', value,
    )

  @m_cachedSelectionMode.SET
  def _setM_cachedSelectionMode(
      self,
      value: QAbstract3DGraph.SelectionFlags,
  ) -> None:
    """
    Writes Qt's data member 'QAbstract3DGraph::SelectionFlags
    Abstract3DRenderer::m_cachedSelectionMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstract3DGraph.SelectionFlags):
      raise TypeException(
          'm_cachedSelectionMode', value, QAbstract3DGraph.SelectionFlags)
    #  writes the data member QAbstract3DGraph::SelectionFlags
    #      Abstract3DRenderer::m_cachedSelectionMode
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer21m_cachedSelectionMode',
        value.value,
    )

  @m_cachedOptimizationHint.SET
  def _setM_cachedOptimizationHint(
      self,
      value: QAbstract3DGraph.OptimizationHints,
  ) -> None:
    """
    Writes Qt's data member 'QAbstract3DGraph::OptimizationHints
    Abstract3DRenderer::m_cachedOptimizationHint'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstract3DGraph.OptimizationHints):
      raise TypeException(
          'm_cachedOptimizationHint', value, QAbstract3DGraph.OptimizationHints)
    #  writes the data member QAbstract3DGraph::OptimizationHints
    #      Abstract3DRenderer::m_cachedOptimizationHint
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer24m_cachedOptimizationHint',
        value.value,
    )

  @m_textureHelper.SET
  def _setM_textureHelper(self, value: TextureHelper) -> None:
    """
    Writes Qt's data member 'TextureHelper *
    Abstract3DRenderer::m_textureHelper'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import TextureHelper
    if not isinstance(value, (TextureHelper, NoneType)):
      raise TypeException('m_textureHelper', value, TextureHelper, NoneType)
    #  writes the data member TextureHelper *
    #      Abstract3DRenderer::m_textureHelper
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer15m_textureHelper',
        self._addressOf(value),
    )

  @m_depthTexture.SET
  def _setM_depthTexture(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint Abstract3DRenderer::m_depthTexture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_depthTexture', value, int)
    #  writes the data member GLuint Abstract3DRenderer::m_depthTexture
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer14m_depthTexture', value,
    )

  @m_cachedScene.SET
  def _setM_cachedScene(self, value: Q3DScene) -> None:
    """
    Writes Qt's data member 'Q3DScene * Abstract3DRenderer::m_cachedScene'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import Q3DScene
    if not isinstance(value, (Q3DScene, NoneType)):
      raise TypeException('m_cachedScene', value, Q3DScene, NoneType)
    #  writes the data member Q3DScene * Abstract3DRenderer::m_cachedScene
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer13m_cachedScene',
        self._addressOf(value),
    )

  @m_selectionDirty.SET
  def _setM_selectionDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Abstract3DRenderer::m_selectionDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_selectionDirty', value, bool)
    #  writes the data member bool Abstract3DRenderer::m_selectionDirty
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer16m_selectionDirty', value,
    )

  @m_selectionState.SET
  def _setM_selectionState(self, value: SelectionState) -> None:
    """
    Writes Qt's data member 'Abstract3DRenderer::SelectionState
    Abstract3DRenderer::m_selectionState'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Abstract3DRenderer.SelectionState):
      raise TypeException(
          'm_selectionState', value, Abstract3DRenderer.SelectionState)
    #  writes the data member SelectionState
    #      Abstract3DRenderer::m_selectionState
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer16m_selectionState', value.value,
    )

  @m_inputPosition.SET
  def _setM_inputPosition(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint Abstract3DRenderer::m_inputPosition'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_inputPosition', value, QPoint)
    #  writes the data member QPoint Abstract3DRenderer::m_inputPosition
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer15m_inputPosition',
        self._valueOf(value),
    )

  @m_renderCacheList.SET
  def _setM_renderCacheList(
      self,
      value: QHash[QAbstract3DSeries, SeriesRenderCache],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QAbstract3DSeries *, SeriesRenderCache *>
    Abstract3DRenderer::m_renderCacheList'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import SeriesRenderCache
    if isinstance(value, (list, tuple)):
      value = QHash[QAbstract3DSeries, SeriesRenderCache](value)
    if not isinstance(value, QHash[QAbstract3DSeries, SeriesRenderCache]):
      raise TypeException(
          'm_renderCacheList', value, QHash[QAbstract3DSeries, SeriesRenderCache])
    #  writes the data member QHash<QAbstract3DSeries *, SeriesRenderCache *>
    #      Abstract3DRenderer::m_renderCacheList
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer17m_renderCacheList',
        self._valueOf(value),
    )

  @m_customRenderCache.SET
  def _setM_customRenderCache(
      self,
      value: QHash[QCustom3DItem, CustomRenderItem],
  ) -> None:
    """
    Writes Qt's data member 'CustomRenderItemArray
    Abstract3DRenderer::m_customRenderCache'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import CustomRenderItem
    if isinstance(value, (list, tuple)):
      value = QHash[QCustom3DItem, CustomRenderItem](value)
    if not isinstance(value, QHash[QCustom3DItem, CustomRenderItem]):
      raise TypeException(
          'm_customRenderCache', value, QHash[QCustom3DItem, CustomRenderItem])
    #  writes the data member CustomRenderItemArray
    #      Abstract3DRenderer::m_customRenderCache
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer19m_customRenderCache',
        self._valueOf(value),
    )

  @m_customItemDrawOrder.SET
  def _setM_customItemDrawOrder(self, value: QList[QCustom3DItem]) -> None:
    """
    Writes Qt's data member 'QList<QCustom3DItem *>
    Abstract3DRenderer::m_customItemDrawOrder'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QCustom3DItem
    if isinstance(value, (list, tuple)):
      value = QList[QCustom3DItem](value)
    if not isinstance(value, QList[QCustom3DItem]):
      raise TypeException(
          'm_customItemDrawOrder', value, QList[QCustom3DItem])
    #  writes the data member QList<QCustom3DItem *>
    #      Abstract3DRenderer::m_customItemDrawOrder
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer21m_customItemDrawOrder',
        self._valueOf(value),
    )

  @m_primarySubViewport.SET
  def _setM_primarySubViewport(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect Abstract3DRenderer::m_primarySubViewport'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_primarySubViewport', value, QRect)
    #  writes the data member QRect Abstract3DRenderer::m_primarySubViewport
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer20m_primarySubViewport',
        self._valueOf(value),
    )

  @m_secondarySubViewport.SET
  def _setM_secondarySubViewport(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect
    Abstract3DRenderer::m_secondarySubViewport'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_secondarySubViewport', value, QRect)
    #  writes the data member QRect
    #      Abstract3DRenderer::m_secondarySubViewport
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer22m_secondarySubViewport',
        self._valueOf(value),
    )

  @m_devicePixelRatio.SET
  def _setM_devicePixelRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'float Abstract3DRenderer::m_devicePixelRatio'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_devicePixelRatio', value, int, float)
    #  writes the data member float Abstract3DRenderer::m_devicePixelRatio
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer18m_devicePixelRatio', value,
    )

  @m_selectionLabelDirty.SET
  def _setM_selectionLabelDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Abstract3DRenderer::m_selectionLabelDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_selectionLabelDirty', value, bool)
    #  writes the data member bool Abstract3DRenderer::m_selectionLabelDirty
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer21m_selectionLabelDirty', value,
    )

  @m_clickResolved.SET
  def _setM_clickResolved(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Abstract3DRenderer::m_clickResolved'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_clickResolved', value, bool)
    #  writes the data member bool Abstract3DRenderer::m_clickResolved
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer15m_clickResolved', value,
    )

  @m_graphPositionQueryPending.SET
  def _setM_graphPositionQueryPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DRenderer::m_graphPositionQueryPending'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_graphPositionQueryPending', value, bool)
    #  writes the data member bool
    #      Abstract3DRenderer::m_graphPositionQueryPending
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer27m_graphPositionQueryPending',
        value,
    )

  @m_graphPositionQueryResolved.SET
  def _setM_graphPositionQueryResolved(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DRenderer::m_graphPositionQueryResolved'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_graphPositionQueryResolved', value, bool)
    #  writes the data member bool
    #      Abstract3DRenderer::m_graphPositionQueryResolved
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer28m_graphPositionQueryResolved',
        value,
    )

  @m_clickedSeries.SET
  def _setM_clickedSeries(self, value: QAbstract3DSeries) -> None:
    """
    Writes Qt's data member 'QAbstract3DSeries *
    Abstract3DRenderer::m_clickedSeries'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QAbstract3DSeries, NoneType)):
      raise TypeException(
          'm_clickedSeries', value, QAbstract3DSeries, NoneType)
    #  writes the data member QAbstract3DSeries *
    #      Abstract3DRenderer::m_clickedSeries
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer15m_clickedSeries',
        self._addressOf(value),
    )

  @m_clickedType.SET
  def _setM_clickedType(self, value: QAbstract3DGraph.ElementType) -> None:
    """
    Writes Qt's data member 'QAbstract3DGraph::ElementType
    Abstract3DRenderer::m_clickedType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QAbstract3DGraph.ElementType):
      raise TypeException(
          'm_clickedType', value, QAbstract3DGraph.ElementType)
    #  writes the data member QAbstract3DGraph::ElementType
    #      Abstract3DRenderer::m_clickedType
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer13m_clickedType', value.value,
    )

  @m_selectedLabelIndex.SET
  def _setM_selectedLabelIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int Abstract3DRenderer::m_selectedLabelIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_selectedLabelIndex', value, int)
    #  writes the data member int Abstract3DRenderer::m_selectedLabelIndex
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer20m_selectedLabelIndex', value,
    )

  @m_selectedCustomItemIndex.SET
  def _setM_selectedCustomItemIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Abstract3DRenderer::m_selectedCustomItemIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_selectedCustomItemIndex', value, int)
    #  writes the data member int
    #      Abstract3DRenderer::m_selectedCustomItemIndex
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer25m_selectedCustomItemIndex', value,
    )

  @m_queriedGraphPosition.SET
  def _setM_queriedGraphPosition(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Abstract3DRenderer::m_queriedGraphPosition'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_queriedGraphPosition', value, QVector3D)
    #  writes the data member QVector3D
    #      Abstract3DRenderer::m_queriedGraphPosition
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer22m_queriedGraphPosition',
        self._valueOf(value),
    )

  @m_graphPositionQuery.SET
  def _setM_graphPositionQuery(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    Abstract3DRenderer::m_graphPositionQuery'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_graphPositionQuery', value, QPoint)
    #  writes the data member QPoint Abstract3DRenderer::m_graphPositionQuery
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer20m_graphPositionQuery',
        self._valueOf(value),
    )

  @m_selectionLabel.SET
  def _setM_selectionLabel(self, value: str) -> None:
    """
    Writes Qt's data member 'QString Abstract3DRenderer::m_selectionLabel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_selectionLabel', value, str)
    #  writes the data member QString Abstract3DRenderer::m_selectionLabel
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer16m_selectionLabel', value,
    )

  @m_selectionLabelItem.SET
  def _setM_selectionLabelItem(self, value: LabelItem) -> None:
    """
    Writes Qt's data member 'LabelItem *
    Abstract3DRenderer::m_selectionLabelItem'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import LabelItem
    if not isinstance(value, (LabelItem, NoneType)):
      raise TypeException('m_selectionLabelItem', value, LabelItem, NoneType)
    #  writes the data member LabelItem *
    #      Abstract3DRenderer::m_selectionLabelItem
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer20m_selectionLabelItem',
        self._addressOf(value),
    )

  @m_visibleSeriesCount.SET
  def _setM_visibleSeriesCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int Abstract3DRenderer::m_visibleSeriesCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_visibleSeriesCount', value, int)
    #  writes the data member int Abstract3DRenderer::m_visibleSeriesCount
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer20m_visibleSeriesCount', value,
    )

  @m_customItemShader.SET
  def _setM_customItemShader(self, value: ShaderHelper) -> None:
    """
    Writes Qt's data member 'ShaderHelper *
    Abstract3DRenderer::m_customItemShader'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import ShaderHelper
    if not isinstance(value, (ShaderHelper, NoneType)):
      raise TypeException(
          'm_customItemShader', value, ShaderHelper, NoneType)
    #  writes the data member ShaderHelper *
    #      Abstract3DRenderer::m_customItemShader
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer18m_customItemShader',
        self._addressOf(value),
    )

  @m_volumeTextureShader.SET
  def _setM_volumeTextureShader(self, value: ShaderHelper) -> None:
    """
    Writes Qt's data member 'ShaderHelper *
    Abstract3DRenderer::m_volumeTextureShader'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import ShaderHelper
    if not isinstance(value, (ShaderHelper, NoneType)):
      raise TypeException(
          'm_volumeTextureShader', value, ShaderHelper, NoneType)
    #  writes the data member ShaderHelper *
    #      Abstract3DRenderer::m_volumeTextureShader
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer21m_volumeTextureShader',
        self._addressOf(value),
    )

  @m_volumeTextureLowDefShader.SET
  def _setM_volumeTextureLowDefShader(self, value: ShaderHelper) -> None:
    """
    Writes Qt's data member 'ShaderHelper *
    Abstract3DRenderer::m_volumeTextureLowDefShader'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import ShaderHelper
    if not isinstance(value, (ShaderHelper, NoneType)):
      raise TypeException(
          'm_volumeTextureLowDefShader', value, ShaderHelper, NoneType)
    #  writes the data member ShaderHelper *
    #      Abstract3DRenderer::m_volumeTextureLowDefShader
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer27m_volumeTextureLowDefShader',
        self._addressOf(value),
    )

  @m_volumeTextureSliceShader.SET
  def _setM_volumeTextureSliceShader(self, value: ShaderHelper) -> None:
    """
    Writes Qt's data member 'ShaderHelper *
    Abstract3DRenderer::m_volumeTextureSliceShader'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import ShaderHelper
    if not isinstance(value, (ShaderHelper, NoneType)):
      raise TypeException(
          'm_volumeTextureSliceShader', value, ShaderHelper, NoneType)
    #  writes the data member ShaderHelper *
    #      Abstract3DRenderer::m_volumeTextureSliceShader
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer26m_volumeTextureSliceShader',
        self._addressOf(value),
    )

  @m_volumeSliceFrameShader.SET
  def _setM_volumeSliceFrameShader(self, value: ShaderHelper) -> None:
    """
    Writes Qt's data member 'ShaderHelper *
    Abstract3DRenderer::m_volumeSliceFrameShader'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import ShaderHelper
    if not isinstance(value, (ShaderHelper, NoneType)):
      raise TypeException(
          'm_volumeSliceFrameShader', value, ShaderHelper, NoneType)
    #  writes the data member ShaderHelper *
    #      Abstract3DRenderer::m_volumeSliceFrameShader
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer24m_volumeSliceFrameShader',
        self._addressOf(value),
    )

  @m_labelShader.SET
  def _setM_labelShader(self, value: ShaderHelper) -> None:
    """
    Writes Qt's data member 'ShaderHelper *
    Abstract3DRenderer::m_labelShader'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import ShaderHelper
    if not isinstance(value, (ShaderHelper, NoneType)):
      raise TypeException('m_labelShader', value, ShaderHelper, NoneType)
    #  writes the data member ShaderHelper *
    #      Abstract3DRenderer::m_labelShader
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer13m_labelShader',
        self._addressOf(value),
    )

  @m_cursorPositionShader.SET
  def _setM_cursorPositionShader(self, value: ShaderHelper) -> None:
    """
    Writes Qt's data member 'ShaderHelper *
    Abstract3DRenderer::m_cursorPositionShader'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import ShaderHelper
    if not isinstance(value, (ShaderHelper, NoneType)):
      raise TypeException(
          'm_cursorPositionShader', value, ShaderHelper, NoneType)
    #  writes the data member ShaderHelper *
    #      Abstract3DRenderer::m_cursorPositionShader
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer22m_cursorPositionShader',
        self._addressOf(value),
    )

  @m_cursorPositionFrameBuffer.SET
  def _setM_cursorPositionFrameBuffer(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint
    Abstract3DRenderer::m_cursorPositionFrameBuffer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_cursorPositionFrameBuffer', value, int)
    #  writes the data member GLuint
    #      Abstract3DRenderer::m_cursorPositionFrameBuffer
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer27m_cursorPositionFrameBuffer',
        value,
    )

  @m_cursorPositionTexture.SET
  def _setM_cursorPositionTexture(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint
    Abstract3DRenderer::m_cursorPositionTexture'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_cursorPositionTexture', value, int)
    #  writes the data member GLuint
    #      Abstract3DRenderer::m_cursorPositionTexture
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer23m_cursorPositionTexture', value,
    )

  @m_useOrthoProjection.SET
  def _setM_useOrthoProjection(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Abstract3DRenderer::m_useOrthoProjection'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_useOrthoProjection', value, bool)
    #  writes the data member bool Abstract3DRenderer::m_useOrthoProjection
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer20m_useOrthoProjection', value,
    )

  @m_xFlipped.SET
  def _setM_xFlipped(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Abstract3DRenderer::m_xFlipped'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_xFlipped', value, bool)
    #  writes the data member bool Abstract3DRenderer::m_xFlipped
    self.uglySide.call('ritual_set_18Abstract3DRenderer10m_xFlipped', value)

  @m_yFlipped.SET
  def _setM_yFlipped(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Abstract3DRenderer::m_yFlipped'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_yFlipped', value, bool)
    #  writes the data member bool Abstract3DRenderer::m_yFlipped
    self.uglySide.call('ritual_set_18Abstract3DRenderer10m_yFlipped', value)

  @m_zFlipped.SET
  def _setM_zFlipped(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Abstract3DRenderer::m_zFlipped'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_zFlipped', value, bool)
    #  writes the data member bool Abstract3DRenderer::m_zFlipped
    self.uglySide.call('ritual_set_18Abstract3DRenderer10m_zFlipped', value)

  @m_yFlippedForGrid.SET
  def _setM_yFlippedForGrid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Abstract3DRenderer::m_yFlippedForGrid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_yFlippedForGrid', value, bool)
    #  writes the data member bool Abstract3DRenderer::m_yFlippedForGrid
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer17m_yFlippedForGrid', value,
    )

  @m_backgroundObj.SET
  def _setM_backgroundObj(self, value: ObjectHelper) -> None:
    """
    Writes Qt's data member 'ObjectHelper *
    Abstract3DRenderer::m_backgroundObj'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import ObjectHelper
    if not isinstance(value, (ObjectHelper, NoneType)):
      raise TypeException('m_backgroundObj', value, ObjectHelper, NoneType)
    #  writes the data member ObjectHelper *
    #      Abstract3DRenderer::m_backgroundObj
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer15m_backgroundObj',
        self._addressOf(value),
    )

  @m_gridLineObj.SET
  def _setM_gridLineObj(self, value: ObjectHelper) -> None:
    """
    Writes Qt's data member 'ObjectHelper *
    Abstract3DRenderer::m_gridLineObj'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import ObjectHelper
    if not isinstance(value, (ObjectHelper, NoneType)):
      raise TypeException('m_gridLineObj', value, ObjectHelper, NoneType)
    #  writes the data member ObjectHelper *
    #      Abstract3DRenderer::m_gridLineObj
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer13m_gridLineObj',
        self._addressOf(value),
    )

  @m_labelObj.SET
  def _setM_labelObj(self, value: ObjectHelper) -> None:
    """
    Writes Qt's data member 'ObjectHelper * Abstract3DRenderer::m_labelObj'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import ObjectHelper
    if not isinstance(value, (ObjectHelper, NoneType)):
      raise TypeException('m_labelObj', value, ObjectHelper, NoneType)
    #  writes the data member ObjectHelper * Abstract3DRenderer::m_labelObj
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer10m_labelObj',
        self._addressOf(value),
    )

  @m_positionMapperObj.SET
  def _setM_positionMapperObj(self, value: ObjectHelper) -> None:
    """
    Writes Qt's data member 'ObjectHelper *
    Abstract3DRenderer::m_positionMapperObj'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import ObjectHelper
    if not isinstance(value, (ObjectHelper, NoneType)):
      raise TypeException(
          'm_positionMapperObj', value, ObjectHelper, NoneType)
    #  writes the data member ObjectHelper *
    #      Abstract3DRenderer::m_positionMapperObj
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer19m_positionMapperObj',
        self._addressOf(value),
    )

  @m_graphAspectRatio.SET
  def _setM_graphAspectRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'float Abstract3DRenderer::m_graphAspectRatio'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_graphAspectRatio', value, int, float)
    #  writes the data member float Abstract3DRenderer::m_graphAspectRatio
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer18m_graphAspectRatio', value,
    )

  @m_graphHorizontalAspectRatio.SET
  def _setM_graphHorizontalAspectRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Abstract3DRenderer::m_graphHorizontalAspectRatio'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_graphHorizontalAspectRatio', value, int, float)
    #  writes the data member float
    #      Abstract3DRenderer::m_graphHorizontalAspectRatio
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer28m_graphHorizontalAspectRatio',
        value,
    )

  @m_polarGraph.SET
  def _setM_polarGraph(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Abstract3DRenderer::m_polarGraph'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_polarGraph', value, bool)
    #  writes the data member bool Abstract3DRenderer::m_polarGraph
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer12m_polarGraph', value,
    )

  @m_radialLabelOffset.SET
  def _setM_radialLabelOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'float Abstract3DRenderer::m_radialLabelOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_radialLabelOffset', value, int, float)
    #  writes the data member float Abstract3DRenderer::m_radialLabelOffset
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer19m_radialLabelOffset', value,
    )

  @m_polarRadius.SET
  def _setM_polarRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'float Abstract3DRenderer::m_polarRadius'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_polarRadius', value, int, float)
    #  writes the data member float Abstract3DRenderer::m_polarRadius
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer13m_polarRadius', value,
    )

  @m_xRightAngleRotation.SET
  def _setM_xRightAngleRotation(self, value: QQuaternion) -> None:
    """
    Writes Qt's data member 'QQuaternion
    Abstract3DRenderer::m_xRightAngleRotation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QQuaternion
    if not isinstance(value, QQuaternion):
      raise TypeException('m_xRightAngleRotation', value, QQuaternion)
    #  writes the data member QQuaternion
    #      Abstract3DRenderer::m_xRightAngleRotation
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer21m_xRightAngleRotation',
        self._valueOf(value),
    )

  @m_yRightAngleRotation.SET
  def _setM_yRightAngleRotation(self, value: QQuaternion) -> None:
    """
    Writes Qt's data member 'QQuaternion
    Abstract3DRenderer::m_yRightAngleRotation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QQuaternion
    if not isinstance(value, QQuaternion):
      raise TypeException('m_yRightAngleRotation', value, QQuaternion)
    #  writes the data member QQuaternion
    #      Abstract3DRenderer::m_yRightAngleRotation
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer21m_yRightAngleRotation',
        self._valueOf(value),
    )

  @m_zRightAngleRotation.SET
  def _setM_zRightAngleRotation(self, value: QQuaternion) -> None:
    """
    Writes Qt's data member 'QQuaternion
    Abstract3DRenderer::m_zRightAngleRotation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QQuaternion
    if not isinstance(value, QQuaternion):
      raise TypeException('m_zRightAngleRotation', value, QQuaternion)
    #  writes the data member QQuaternion
    #      Abstract3DRenderer::m_zRightAngleRotation
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer21m_zRightAngleRotation',
        self._valueOf(value),
    )

  @m_xRightAngleRotationNeg.SET
  def _setM_xRightAngleRotationNeg(self, value: QQuaternion) -> None:
    """
    Writes Qt's data member 'QQuaternion
    Abstract3DRenderer::m_xRightAngleRotationNeg'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QQuaternion
    if not isinstance(value, QQuaternion):
      raise TypeException('m_xRightAngleRotationNeg', value, QQuaternion)
    #  writes the data member QQuaternion
    #      Abstract3DRenderer::m_xRightAngleRotationNeg
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer24m_xRightAngleRotationNeg',
        self._valueOf(value),
    )

  @m_yRightAngleRotationNeg.SET
  def _setM_yRightAngleRotationNeg(self, value: QQuaternion) -> None:
    """
    Writes Qt's data member 'QQuaternion
    Abstract3DRenderer::m_yRightAngleRotationNeg'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QQuaternion
    if not isinstance(value, QQuaternion):
      raise TypeException('m_yRightAngleRotationNeg', value, QQuaternion)
    #  writes the data member QQuaternion
    #      Abstract3DRenderer::m_yRightAngleRotationNeg
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer24m_yRightAngleRotationNeg',
        self._valueOf(value),
    )

  @m_zRightAngleRotationNeg.SET
  def _setM_zRightAngleRotationNeg(self, value: QQuaternion) -> None:
    """
    Writes Qt's data member 'QQuaternion
    Abstract3DRenderer::m_zRightAngleRotationNeg'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QQuaternion
    if not isinstance(value, QQuaternion):
      raise TypeException('m_zRightAngleRotationNeg', value, QQuaternion)
    #  writes the data member QQuaternion
    #      Abstract3DRenderer::m_zRightAngleRotationNeg
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer24m_zRightAngleRotationNeg',
        self._valueOf(value),
    )

  @m_xFlipRotation.SET
  def _setM_xFlipRotation(self, value: QQuaternion) -> None:
    """
    Writes Qt's data member 'QQuaternion
    Abstract3DRenderer::m_xFlipRotation'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QQuaternion
    if not isinstance(value, QQuaternion):
      raise TypeException('m_xFlipRotation', value, QQuaternion)
    #  writes the data member QQuaternion Abstract3DRenderer::m_xFlipRotation
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer15m_xFlipRotation',
        self._valueOf(value),
    )

  @m_zFlipRotation.SET
  def _setM_zFlipRotation(self, value: QQuaternion) -> None:
    """
    Writes Qt's data member 'QQuaternion
    Abstract3DRenderer::m_zFlipRotation'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QQuaternion
    if not isinstance(value, QQuaternion):
      raise TypeException('m_zFlipRotation', value, QQuaternion)
    #  writes the data member QQuaternion Abstract3DRenderer::m_zFlipRotation
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer15m_zFlipRotation',
        self._valueOf(value),
    )

  @m_requestedMargin.SET
  def _setM_requestedMargin(self, value: float) -> None:
    """
    Writes Qt's data member 'float Abstract3DRenderer::m_requestedMargin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_requestedMargin', value, int, float)
    #  writes the data member float Abstract3DRenderer::m_requestedMargin
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer17m_requestedMargin', value,
    )

  @m_vBackgroundMargin.SET
  def _setM_vBackgroundMargin(self, value: float) -> None:
    """
    Writes Qt's data member 'float Abstract3DRenderer::m_vBackgroundMargin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_vBackgroundMargin', value, int, float)
    #  writes the data member float Abstract3DRenderer::m_vBackgroundMargin
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer19m_vBackgroundMargin', value,
    )

  @m_hBackgroundMargin.SET
  def _setM_hBackgroundMargin(self, value: float) -> None:
    """
    Writes Qt's data member 'float Abstract3DRenderer::m_hBackgroundMargin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_hBackgroundMargin', value, int, float)
    #  writes the data member float Abstract3DRenderer::m_hBackgroundMargin
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer19m_hBackgroundMargin', value,
    )

  @m_scaleXWithBackground.SET
  def _setM_scaleXWithBackground(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Abstract3DRenderer::m_scaleXWithBackground'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_scaleXWithBackground', value, int, float)
    #  writes the data member float
    #      Abstract3DRenderer::m_scaleXWithBackground
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer22m_scaleXWithBackground', value,
    )

  @m_scaleYWithBackground.SET
  def _setM_scaleYWithBackground(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Abstract3DRenderer::m_scaleYWithBackground'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_scaleYWithBackground', value, int, float)
    #  writes the data member float
    #      Abstract3DRenderer::m_scaleYWithBackground
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer22m_scaleYWithBackground', value,
    )

  @m_scaleZWithBackground.SET
  def _setM_scaleZWithBackground(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Abstract3DRenderer::m_scaleZWithBackground'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_scaleZWithBackground', value, int, float)
    #  writes the data member float
    #      Abstract3DRenderer::m_scaleZWithBackground
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer22m_scaleZWithBackground', value,
    )

  @m_oldCameraTarget.SET
  def _setM_oldCameraTarget(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Abstract3DRenderer::m_oldCameraTarget'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_oldCameraTarget', value, QVector3D)
    #  writes the data member QVector3D Abstract3DRenderer::m_oldCameraTarget
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer17m_oldCameraTarget',
        self._valueOf(value),
    )

  @m_reflectionEnabled.SET
  def _setM_reflectionEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Abstract3DRenderer::m_reflectionEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_reflectionEnabled', value, bool)
    #  writes the data member bool Abstract3DRenderer::m_reflectionEnabled
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer19m_reflectionEnabled', value,
    )

  @m_reflectivity.SET
  def _setM_reflectivity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal Abstract3DRenderer::m_reflectivity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_reflectivity', value, int, float)
    #  writes the data member qreal Abstract3DRenderer::m_reflectivity
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer14m_reflectivity', value,
    )

  @m_locale.SET
  def _setM_locale(self, value: QLocale) -> None:
    """
    Writes Qt's data member 'QLocale Abstract3DRenderer::m_locale'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QLocale
    if not isinstance(value, QLocale):
      raise TypeException('m_locale', value, QLocale)
    #  writes the data member QLocale Abstract3DRenderer::m_locale
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer8m_locale', self._valueOf(value),
    )

  @m_funcs_2_1.SET
  def _setM_funcs_2_1(self, value: QOpenGLFunctions_2_1) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_2_1 *
    Abstract3DRenderer::m_funcs_2_1'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtOpenGL import QOpenGLFunctions_2_1
    if not isinstance(value, (QOpenGLFunctions_2_1, NoneType)):
      raise TypeException(
          'm_funcs_2_1', value, QOpenGLFunctions_2_1, NoneType)
    #  writes the data member QOpenGLFunctions_2_1 *
    #      Abstract3DRenderer::m_funcs_2_1
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer11m_funcs_2_1',
        self._addressOf(value),
    )

  @m_isOpenGLES.SET
  def _setM_isOpenGLES(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Abstract3DRenderer::m_isOpenGLES'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isOpenGLES', value, bool)
    #  writes the data member bool Abstract3DRenderer::m_isOpenGLES
    self.uglySide.call(
        'ritual_set_18Abstract3DRenderer12m_isOpenGLES', value,
    )

  @overload(str)
  def setSelectionLabel(self, label: str) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::setSelectionLabel(const QString
    &label)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#setSelectionLabel

    Parameters
    ----------

    label : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Abstract3DRenderer::setSelectionLabel(const QString &label)
    self.uglySide.call(
        'ritual_ZN18Abstract3DRenderer17setSelectionLabelERK7QString', label,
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
    Qt's 'Abstract3DRenderer::Abstract3DRenderer(Abstract3DController
    *controller)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'discardDebugMsgs'.
    """
    raise NotImplementedError(
        "'Abstract3DRenderer.__init__' has no cute function yet. Qt's "
        "'Abstract3DRenderer::Abstract3DRenderer(Abstract3DController "
        "*controller)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'discardDebugMsgs'.")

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

  @abstract
  def updateData(self) -> None:
    """
    Qt's 'void Abstract3DRenderer::updateData()', an abstract method: a class
    built on Abstract3DRenderer writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/abstract3drenderer.html#updateData
    """

  @overload(QList[QAbstract3DSeries])
  def updateSeries(self, seriesList: QList[QAbstract3DSeries]) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::updateSeries(const
    QList<QAbstract3DSeries *> &seriesList)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateSeries

    Parameters
    ----------

    seriesList : QList[QAbstract3DSeries]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Abstract3DRenderer::updateSeries(const QList<QAbstract3DSeries *>
    #      &seriesList)
    ritual = (
        'ritual_ZN18Abstract3DRenderer12updateSeriesERK5QListIP17QAbstract3'
        'DSeriesE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer12updateSeriesERK5QListIP17QAbs'
          'tract3DSeriesE')
    self.uglySide.call(ritual, self._valueOf(seriesList))

  @overload(QList[QCustom3DItem])
  def updateCustomData(self, customItems: QList[QCustom3DItem]) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::updateCustomData(const
    QList<QCustom3DItem *> &customItems)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateCustomData

    Parameters
    ----------

    customItems : QList[QCustom3DItem]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Abstract3DRenderer::updateCustomData(const QList<QCustom3DItem *>
    #      &customItems)
    ritual = (
        'ritual_ZN18Abstract3DRenderer16updateCustomDataERK5QListIP13QCusto'
        'm3DItemE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer16updateCustomDataERK5QListIP13'
          'QCustom3DItemE')
    self.uglySide.call(ritual, self._valueOf(customItems))

  def updateCustomItems(self) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::updateCustomItems()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateCustomItems
    """
    #  void Abstract3DRenderer::updateCustomItems()
    ritual = 'ritual_ZN18Abstract3DRenderer17updateCustomItemsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18Abstract3DRenderer17updateCustomItemsEv'
    self.uglySide.call(ritual)

  def updateCustomItemPositions(self) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::updateCustomItemPositions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateCustomItemPositions
    """
    #  void Abstract3DRenderer::updateCustomItemPositions()
    ritual = 'ritual_ZN18Abstract3DRenderer25updateCustomItemPositionsEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer25updateCustomItemPositionsEv')
    self.uglySide.call(ritual)

  @overload(QAbstract3DSeries)
  @overload(NoneType)
  def createNewCache(
      self,
      series: Optional[QAbstract3DSeries],
  ) -> Optional[SeriesRenderCache]:
    """
    Calls Qt's 'SeriesRenderCache
    *Abstract3DRenderer::createNewCache(QAbstract3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#createNewCache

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
    #  SeriesRenderCache
    #      *Abstract3DRenderer::createNewCache(QAbstract3DSeries *series)
    address = self.uglySide.call(
        'ritual_ZN18Abstract3DRenderer14createNewCacheEP17QAbstract3DSeries',
        self._addressOf(series),
    )
    from . import SeriesRenderCache
    return SeriesRenderCache._cuteAt(address)

  @overload(SeriesRenderCache)
  @overload(NoneType)
  def cleanCache(self, cache: Optional[SeriesRenderCache]) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::cleanCache(SeriesRenderCache
    *cache)'.

    Qt's own words: https://doc.qt.io/qt-6/abstract3drenderer.html#cleanCache

    Parameters
    ----------

    cache : Optional[SeriesRenderCache]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DRenderer::cleanCache(SeriesRenderCache *cache)
    ritual = 'ritual_ZN18Abstract3DRenderer10cleanCacheEP17SeriesRenderCache'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer10cleanCacheEP17SeriesRenderCac'
          'he')
    self.uglySide.call(ritual, self._addressOf(cache))

  @overload(int)
  def render(self, defaultFboHandle: int) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::render(GLuint defaultFboHandle)'.

    Qt's own words: https://doc.qt.io/qt-6/abstract3drenderer.html#render

    Parameters
    ----------

    defaultFboHandle : int
      Passed on as it is.
    """
    #  void Abstract3DRenderer::render(GLuint defaultFboHandle)
    ritual = 'ritual_ZN18Abstract3DRenderer6renderEj'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18Abstract3DRenderer6renderEj'
    self.uglySide.call(ritual, defaultFboHandle)

  @overload(Q3DTheme)
  @overload(NoneType)
  def updateTheme(self, theme: Optional[Q3DTheme]) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::updateTheme(Q3DTheme *theme)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateTheme

    Parameters
    ----------

    theme : Optional[Q3DTheme]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DRenderer::updateTheme(Q3DTheme *theme)
    self.uglySide.call(
        'ritual_ZN18Abstract3DRenderer11updateThemeEP8Q3DTheme',
        self._addressOf(theme),
    )

  @overload(QAbstract3DGraph.SelectionFlags)
  def updateSelectionMode(
      self,
      newMode: QAbstract3DGraph.SelectionFlags,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DRenderer::updateSelectionMode(QAbstract3DGraph::SelectionFlags
    newMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateSelectionMode

    Parameters
    ----------

    newMode : QAbstract3DGraph.SelectionFlags
      Passed on as its number.
    """
    #  void Abstract3DRenderer::updateSelectionMode(QAbstract3DGraph::
    #      SelectionFlags newMode)
    ritual = (
        'ritual_ZN18Abstract3DRenderer19updateSelectionModeE6QFlagsIN16QAbs'
        'tract3DGraph13SelectionFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer19updateSelectionModeE6QFlagsIN'
          '16QAbstract3DGraph13SelectionFlagEE')
    self.uglySide.call(ritual, newMode.value)

  @overload(QAbstract3DGraph.OptimizationHints)
  def updateOptimizationHint(
      self,
      hint: QAbstract3DGraph.OptimizationHints,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DRenderer::updateOptimizationHint(QAbstract3DGraph::
    OptimizationHints hint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateOptimizationHint

    Parameters
    ----------

    hint : QAbstract3DGraph.OptimizationHints
      Passed on as its number.
    """
    #  void Abstract3DRenderer::updateOptimizationHint(QAbstract3DGraph::
    #      OptimizationHints hint)
    ritual = (
        'ritual_ZN18Abstract3DRenderer22updateOptimizationHintE6QFlagsIN16Q'
        'Abstract3DGraph16OptimizationHintEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer22updateOptimizationHintE6QFlag'
          'sIN16QAbstract3DGraph16OptimizationHintEE')
    self.uglySide.call(ritual, hint.value)

  @overload(Q3DScene)
  @overload(NoneType)
  def updateScene(self, scene: Optional[Q3DScene]) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::updateScene(Q3DScene *scene)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateScene

    Parameters
    ----------

    scene : Optional[Q3DScene]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DRenderer::updateScene(Q3DScene *scene)
    self.uglySide.call(
        'ritual_ZN18Abstract3DRenderer11updateSceneEP8Q3DScene',
        self._addressOf(scene),
    )

  def updateTextures(self) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::updateTextures()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateTextures
    """
    #  void Abstract3DRenderer::updateTextures()
    self.uglySide.call('ritual_ZN18Abstract3DRenderer14updateTexturesEv')

  @abstract
  def initSelectionBuffer(self) -> None:
    """
    Qt's 'void Abstract3DRenderer::initSelectionBuffer()', an abstract
    method: a class built on Abstract3DRenderer writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#initSelectionBuffer
    """

  @overload(SelectionState)
  def updateSelectionState(self, state: SelectionState) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::updateSelectionState(SelectionState
    state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateSelectionState

    Parameters
    ----------

    state : SelectionState
      Passed on as its number.
    """
    #  void Abstract3DRenderer::updateSelectionState(SelectionState state)
    ritual = (
        'ritual_ZN18Abstract3DRenderer20updateSelectionStateENS_14Selection'
        'StateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer20updateSelectionStateENS_14Sel'
          'ectionStateE')
    self.uglySide.call(ritual, state.value)

  @abstract
  def updateDepthBuffer(self) -> None:
    """
    Qt's 'void Abstract3DRenderer::updateDepthBuffer()', an abstract method:
    a class built on Abstract3DRenderer writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateDepthBuffer
    """

  @overload(QAbstract3DGraph.ShadowQuality)
  @abstract
  def updateShadowQuality(
      self,
      quality: QAbstract3DGraph.ShadowQuality,
  ) -> None:
    """
    Qt's 'void
    Abstract3DRenderer::updateShadowQuality(QAbstract3DGraph::ShadowQuality
    quality)', an abstract method: a class built on Abstract3DRenderer writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateShadowQuality

    Parameters
    ----------

    quality : QAbstract3DGraph.ShadowQuality
      Passed on as its number.
    """

  @overload(str, str)
  @abstract
  def initShaders(self, vertexShader: str, fragmentShader: str) -> None:
    """
    Qt's 'void Abstract3DRenderer::initShaders(const QString &vertexShader,
    const QString &fragmentShader)', an abstract method: a class built on
    Abstract3DRenderer writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#initShaders

    Parameters
    ----------

    vertexShader : str
      Passed on as it is: a QString is made of it for the call.

    fragmentShader : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(str, str)
  def initGradientShaders(
      self,
      vertexShader: str,
      fragmentShader: str,
  ) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::initGradientShaders(const QString
    &vertexShader, const QString &fragmentShader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#initGradientShaders

    Parameters
    ----------

    vertexShader : str
      Passed on as it is: a QString is made of it for the call.

    fragmentShader : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Abstract3DRenderer::initGradientShaders(const QString
    #      &vertexShader, const QString &fragmentShader)
    ritual = (
        'ritual_ZN18Abstract3DRenderer19initGradientShadersERK7QStringS2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer19initGradientShadersERK7QStrin'
          'gS2_')
    self.uglySide.call(ritual, vertexShader, fragmentShader)

  @overload(str, str, str, str)
  def initStaticSelectedItemShaders(
      self,
      vertexShader: str,
      fragmentShader: str,
      gradientVertexShader: str,
      gradientFragmentShader: str,
  ) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::initStaticSelectedItemShaders(const
    QString &vertexShader, const QString &fragmentShader, const QString
    &gradientVertexShader, const QString &gradientFragmentShader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html

    Parameters
    ----------

    vertexShader : str
      Passed on as it is: a QString is made of it for the call.

    fragmentShader : str
      Passed on as it is: a QString is made of it for the call.

    gradientVertexShader : str
      Passed on as it is: a QString is made of it for the call.

    gradientFragmentShader : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Abstract3DRenderer::initStaticSelectedItemShaders(const QString
    #      &vertexShader, const QString &fragmentShader, const QString
    #      &gradientVertexShader, const QString &gradientFragmentShader)
    ritual = (
        'ritual_ZN18Abstract3DRenderer29initStaticSelectedItemShadersERK7QS'
        'tringS2_S2_S2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer29initStaticSelectedItemShaders'
          'ERK7QStringS2_S2_S2_')
    self.uglySide.call(
        ritual,
        vertexShader, fragmentShader, gradientVertexShader,
        gradientFragmentShader,
    )

  @overload(str, str)
  @abstract
  def initBackgroundShaders(
      self,
      vertexShader: str,
      fragmentShader: str,
  ) -> None:
    """
    Qt's 'void Abstract3DRenderer::initBackgroundShaders(const QString
    &vertexShader, const QString &fragmentShader)', an abstract method: a
    class built on Abstract3DRenderer writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#initBackgroundShaders

    Parameters
    ----------

    vertexShader : str
      Passed on as it is: a QString is made of it for the call.

    fragmentShader : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(str, str)
  def initCustomItemShaders(
      self,
      vertexShader: str,
      fragmentShader: str,
  ) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::initCustomItemShaders(const QString
    &vertexShader, const QString &fragmentShader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#initCustomItemShaders

    Parameters
    ----------

    vertexShader : str
      Passed on as it is: a QString is made of it for the call.

    fragmentShader : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Abstract3DRenderer::initCustomItemShaders(const QString
    #      &vertexShader, const QString &fragmentShader)
    ritual = (
        'ritual_ZN18Abstract3DRenderer21initCustomItemShadersERK7QStringS2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer21initCustomItemShadersERK7QStr'
          'ingS2_')
    self.uglySide.call(ritual, vertexShader, fragmentShader)

  @overload(str, str, str, str, str, str)
  def initVolumeTextureShaders(
      self,
      vertexShader: str,
      fragmentShader: str,
      fragmentLowDefShader: str,
      sliceShader: str,
      sliceFrameVertexShader: str,
      sliceFrameShader: str,
  ) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::initVolumeTextureShaders(const
    QString &vertexShader, const QString &fragmentShader, const QString
    &fragmentLowDefShader, const QString &sliceShader, const QString
    &sliceFrameVertexShader, const QString &sliceFrameShader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#initVolumeTextureShaders

    Parameters
    ----------

    vertexShader : str
      Passed on as it is: a QString is made of it for the call.

    fragmentShader : str
      Passed on as it is: a QString is made of it for the call.

    fragmentLowDefShader : str
      Passed on as it is: a QString is made of it for the call.

    sliceShader : str
      Passed on as it is: a QString is made of it for the call.

    sliceFrameVertexShader : str
      Passed on as it is: a QString is made of it for the call.

    sliceFrameShader : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Abstract3DRenderer::initVolumeTextureShaders(const QString
    #      &vertexShader, const QString &fragmentShader, const QString
    #      &fragmentLowDefShader, const QString &sliceShader, const QString
    #      &sliceFrameVertexShader, const QString &sliceFrameShader)
    ritual = (
        'ritual_ZN18Abstract3DRenderer24initVolumeTextureShadersERK7QString'
        'S2_S2_S2_S2_S2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer24initVolumeTextureShadersERK7Q'
          'StringS2_S2_S2_S2_S2_')
    self.uglySide.call(
        ritual,
        vertexShader, fragmentShader, fragmentLowDefShader, sliceShader,
        sliceFrameVertexShader, sliceFrameShader,
    )

  @overload(str, str)
  def initLabelShaders(self, vertexShader: str, fragmentShader: str) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::initLabelShaders(const QString
    &vertexShader, const QString &fragmentShader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#initLabelShaders

    Parameters
    ----------

    vertexShader : str
      Passed on as it is: a QString is made of it for the call.

    fragmentShader : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Abstract3DRenderer::initLabelShaders(const QString &vertexShader,
    #      const QString &fragmentShader)
    ritual = 'ritual_ZN18Abstract3DRenderer16initLabelShadersERK7QStringS2_'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer16initLabelShadersERK7QStringS2'
          '_')
    self.uglySide.call(ritual, vertexShader, fragmentShader)

  @overload(str, str)
  def initCursorPositionShaders(
      self,
      vertexShader: str,
      fragmentShader: str,
  ) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::initCursorPositionShaders(const
    QString &vertexShader, const QString &fragmentShader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#initCursorPositionShaders

    Parameters
    ----------

    vertexShader : str
      Passed on as it is: a QString is made of it for the call.

    fragmentShader : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Abstract3DRenderer::initCursorPositionShaders(const QString
    #      &vertexShader, const QString &fragmentShader)
    ritual = (
        'ritual_ZN18Abstract3DRenderer25initCursorPositionShadersERK7QStrin'
        'gS2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer25initCursorPositionShadersERK7'
          'QStringS2_')
    self.uglySide.call(ritual, vertexShader, fragmentShader)

  def initCursorPositionBuffer(self) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::initCursorPositionBuffer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#initCursorPositionBuffer
    """
    #  void Abstract3DRenderer::initCursorPositionBuffer()
    ritual = 'ritual_ZN18Abstract3DRenderer24initCursorPositionBufferEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer24initCursorPositionBufferEv')
    self.uglySide.call(ritual)

  @overload(QAbstract3DAxis.AxisOrientation, QAbstract3DAxis.AxisType)
  def updateAxisType(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      type: QAbstract3DAxis.AxisType,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DRenderer::updateAxisType(QAbstract3DAxis::AxisOrientation
    orientation, QAbstract3DAxis::AxisType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateAxisType

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    type : QAbstract3DAxis.AxisType
      Passed on as its number.
    """
    #  void Abstract3DRenderer::updateAxisType(QAbstract3DAxis::
    #      AxisOrientation orientation, QAbstract3DAxis::AxisType type)
    ritual = (
        'ritual_ZN18Abstract3DRenderer14updateAxisTypeEN15QAbstract3DAxis15'
        'AxisOrientationENS0_8AxisTypeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer14updateAxisTypeEN15QAbstract3D'
          'Axis15AxisOrientationENS0_8AxisTypeE')
    self.uglySide.call(ritual, orientation.value, type.value)

  @overload(QAbstract3DAxis.AxisOrientation, str)
  def updateAxisTitle(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      title: str,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DRenderer::updateAxisTitle(QAbstract3DAxis::AxisOrientation
    orientation, const QString &title)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateAxisTitle

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    title : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Abstract3DRenderer::updateAxisTitle(QAbstract3DAxis::
    #      AxisOrientation orientation, const QString &title)
    self.uglySide.call(
        'ritual_ZN18Abstract3DRenderer15updateAxisTitleEN15QAbstract3DAxis1'
        '5AxisOrientationERK7QString',
        orientation.value, title,
    )

  @overload(QAbstract3DAxis.AxisOrientation, QStringList)
  def updateAxisLabels(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      labels: QStringList,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DRenderer::updateAxisLabels(QAbstract3DAxis::AxisOrientation
    orientation, const QStringList &labels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateAxisLabels

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    labels : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Abstract3DRenderer::updateAxisLabels(QAbstract3DAxis::
    #      AxisOrientation orientation, const QStringList &labels)
    self.uglySide.call(
        'ritual_ZN18Abstract3DRenderer16updateAxisLabelsEN15QAbstract3DAxis'
        '15AxisOrientationERK5QListI7QStringE',
        orientation.value, self._valueOf(labels),
    )

  @overload(QAbstract3DAxis.AxisOrientation, float, float)
  def updateAxisRange(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      min: float,
      max: float,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DRenderer::updateAxisRange(QAbstract3DAxis::AxisOrientation
    orientation, float min, float max)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateAxisRange

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    min : float
      Passed on as it is.

    max : float
      Passed on as it is.
    """
    #  void Abstract3DRenderer::updateAxisRange(QAbstract3DAxis::
    #      AxisOrientation orientation, float min, float max)
    ritual = (
        'ritual_ZN18Abstract3DRenderer15updateAxisRangeEN15QAbstract3DAxis1'
        '5AxisOrientationEff')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer15updateAxisRangeEN15QAbstract3'
          'DAxis15AxisOrientationEff')
    self.uglySide.call(ritual, orientation.value, min, max)

  @overload(QAbstract3DAxis.AxisOrientation, int)
  def updateAxisSegmentCount(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      count: int,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DRenderer::updateAxisSegmentCount(QAbstract3DAxis::
    AxisOrientation orientation, int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateAxisSegmentCount

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    count : int
      Passed on as it is.
    """
    #  void Abstract3DRenderer::updateAxisSegmentCount(QAbstract3DAxis::
    #      AxisOrientation orientation, int count)
    ritual = (
        'ritual_ZN18Abstract3DRenderer22updateAxisSegmentCountEN15QAbstract'
        '3DAxis15AxisOrientationEi')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer22updateAxisSegmentCountEN15QAb'
          'stract3DAxis15AxisOrientationEi')
    self.uglySide.call(ritual, orientation.value, count)

  @overload(QAbstract3DAxis.AxisOrientation, int)
  def updateAxisSubSegmentCount(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      count: int,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DRenderer::updateAxisSubSegmentCount(QAbstract3DAxis::
    AxisOrientation orientation, int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateAxisSubSegmentCount

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    count : int
      Passed on as it is.
    """
    #  void Abstract3DRenderer::updateAxisSubSegmentCount(QAbstract3DAxis::
    #      AxisOrientation orientation, int count)
    ritual = (
        'ritual_ZN18Abstract3DRenderer25updateAxisSubSegmentCountEN15QAbstr'
        'act3DAxis15AxisOrientationEi')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer25updateAxisSubSegmentCountEN15'
          'QAbstract3DAxis15AxisOrientationEi')
    self.uglySide.call(ritual, orientation.value, count)

  @overload(QAbstract3DAxis.AxisOrientation, str)
  def updateAxisLabelFormat(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      format: str,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DRenderer::updateAxisLabelFormat(QAbstract3DAxis::
    AxisOrientation orientation, const QString &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateAxisLabelFormat

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    format : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Abstract3DRenderer::updateAxisLabelFormat(QAbstract3DAxis::
    #      AxisOrientation orientation, const QString &format)
    ritual = (
        'ritual_ZN18Abstract3DRenderer21updateAxisLabelFormatEN15QAbstract3'
        'DAxis15AxisOrientationERK7QString')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer21updateAxisLabelFormatEN15QAbs'
          'tract3DAxis15AxisOrientationERK7QString')
    self.uglySide.call(ritual, orientation.value, format)

  @overload(QAbstract3DAxis.AxisOrientation, bool)
  def updateAxisReversed(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      enable: bool,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DRenderer::updateAxisReversed(QAbstract3DAxis::AxisOrientation
    orientation, bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateAxisReversed

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    enable : bool
      Passed on as it is.
    """
    #  void Abstract3DRenderer::updateAxisReversed(QAbstract3DAxis::
    #      AxisOrientation orientation, bool enable)
    ritual = (
        'ritual_ZN18Abstract3DRenderer18updateAxisReversedEN15QAbstract3DAx'
        'is15AxisOrientationEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer18updateAxisReversedEN15QAbstra'
          'ct3DAxis15AxisOrientationEb')
    self.uglySide.call(ritual, orientation.value, enable)

  @overload(QAbstract3DAxis.AxisOrientation, QValue3DAxisFormatter)
  @overload(QAbstract3DAxis.AxisOrientation, NoneType)
  def updateAxisFormatter(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      formatter: Optional[QValue3DAxisFormatter],
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DRenderer::updateAxisFormatter(QAbstract3DAxis::AxisOrientation
    orientation, QValue3DAxisFormatter *formatter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateAxisFormatter

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    formatter : Optional[QValue3DAxisFormatter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DRenderer::updateAxisFormatter(QAbstract3DAxis::
    #      AxisOrientation orientation, QValue3DAxisFormatter *formatter)
    ritual = (
        'ritual_ZN18Abstract3DRenderer19updateAxisFormatterEN15QAbstract3DA'
        'xis15AxisOrientationEP21QValue3DAxisFormatter')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer19updateAxisFormatterEN15QAbstr'
          'act3DAxis15AxisOrientationEP21QValue3DAxisFormatter')
    self.uglySide.call(ritual, orientation.value, self._addressOf(formatter))

  @overload(QAbstract3DAxis.AxisOrientation, float)
  def updateAxisLabelAutoRotation(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      angle: float,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DRenderer::updateAxisLabelAutoRotation(QAbstract3DAxis::
    AxisOrientation orientation, float angle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    angle : float
      Passed on as it is.
    """
    #  void Abstract3DRenderer::updateAxisLabelAutoRotation(QAbstract3DAxis::
    #      AxisOrientation orientation, float angle)
    ritual = (
        'ritual_ZN18Abstract3DRenderer27updateAxisLabelAutoRotationEN15QAbs'
        'tract3DAxis15AxisOrientationEf')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer27updateAxisLabelAutoRotationEN'
          '15QAbstract3DAxis15AxisOrientationEf')
    self.uglySide.call(ritual, orientation.value, angle)

  @overload(QAbstract3DAxis.AxisOrientation, bool)
  def updateAxisTitleVisibility(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      visible: bool,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DRenderer::updateAxisTitleVisibility(QAbstract3DAxis::
    AxisOrientation orientation, bool visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateAxisTitleVisibility

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    visible : bool
      Passed on as it is.
    """
    #  void Abstract3DRenderer::updateAxisTitleVisibility(QAbstract3DAxis::
    #      AxisOrientation orientation, bool visible)
    ritual = (
        'ritual_ZN18Abstract3DRenderer25updateAxisTitleVisibilityEN15QAbstr'
        'act3DAxis15AxisOrientationEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer25updateAxisTitleVisibilityEN15'
          'QAbstract3DAxis15AxisOrientationEb')
    self.uglySide.call(ritual, orientation.value, visible)

  @overload(QAbstract3DAxis.AxisOrientation, bool)
  def updateAxisTitleFixed(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      fixed: bool,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DRenderer::updateAxisTitleFixed(QAbstract3DAxis::AxisOrientation
    orientation, bool fixed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateAxisTitleFixed

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    fixed : bool
      Passed on as it is.
    """
    #  void Abstract3DRenderer::updateAxisTitleFixed(QAbstract3DAxis::
    #      AxisOrientation orientation, bool fixed)
    ritual = (
        'ritual_ZN18Abstract3DRenderer20updateAxisTitleFixedEN15QAbstract3D'
        'Axis15AxisOrientationEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer20updateAxisTitleFixedEN15QAbst'
          'ract3DAxis15AxisOrientationEb')
    self.uglySide.call(ritual, orientation.value, fixed)

  @overload(QList[QAbstract3DSeries])
  def modifiedSeriesList(self, seriesList: QList[QAbstract3DSeries]) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::modifiedSeriesList(const
    QList<QAbstract3DSeries *> &seriesList)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#modifiedSeriesList

    Parameters
    ----------

    seriesList : QList[QAbstract3DSeries]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Abstract3DRenderer::modifiedSeriesList(const
    #      QList<QAbstract3DSeries *> &seriesList)
    ritual = (
        'ritual_ZN18Abstract3DRenderer18modifiedSeriesListERK5QListIP17QAbs'
        'tract3DSeriesE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer18modifiedSeriesListERK5QListIP'
          '17QAbstract3DSeriesE')
    self.uglySide.call(ritual, self._valueOf(seriesList))

  @overload(str, QAbstract3DSeries.Mesh)
  def fixMeshFileName(
      self,
      fileName: str,
      mesh: QAbstract3DSeries.Mesh,
  ) -> str:
    """
    Calls Qt's 'void Abstract3DRenderer::fixMeshFileName(QString &fileName,
    QAbstract3DSeries::Mesh mesh)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#fixMeshFileName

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
    #  void Abstract3DRenderer::fixMeshFileName(QString &fileName,
    #      QAbstract3DSeries::Mesh mesh)
    fileName = Rituals.holdText(fileName)
    ritual = (
        'ritual_ZN18Abstract3DRenderer15fixMeshFileNameER7QStringN17QAbstra'
        'ct3DSeries4MeshE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer15fixMeshFileNameER7QStringN17Q'
          'Abstract3DSeries4MeshE')
    self.uglySide.call(ritual, fileName, mesh.value)
    return Rituals.releaseText(fileName)

  @overload(QCustom3DItem)
  @overload(NoneType)
  def addCustomItem(
      self,
      item: Optional[QCustom3DItem],
  ) -> Optional[CustomRenderItem]:
    """
    Calls Qt's 'CustomRenderItem
    *Abstract3DRenderer::addCustomItem(QCustom3DItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#addCustomItem

    Parameters
    ----------

    item : Optional[QCustom3DItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[CustomRenderItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  CustomRenderItem *Abstract3DRenderer::addCustomItem(QCustom3DItem
    #      *item)
    address = self.uglySide.call(
        'ritual_ZN18Abstract3DRenderer13addCustomItemEP13QCustom3DItem',
        self._addressOf(item),
    )
    from . import CustomRenderItem
    return CustomRenderItem._cuteAt(address)

  @overload(CustomRenderItem)
  @overload(NoneType)
  def updateCustomItem(self, renderItem: Optional[CustomRenderItem]) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::updateCustomItem(CustomRenderItem
    *renderItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateCustomItem

    Parameters
    ----------

    renderItem : Optional[CustomRenderItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DRenderer::updateCustomItem(CustomRenderItem
    #      *renderItem)
    self.uglySide.call(
        'ritual_ZN18Abstract3DRenderer16updateCustomItemEP16CustomRenderIte'
        'm',
        self._addressOf(renderItem),
    )

  @overload(float)
  def updateAspectRatio(self, ratio: float) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::updateAspectRatio(float ratio)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateAspectRatio

    Parameters
    ----------

    ratio : float
      Passed on as it is.
    """
    #  void Abstract3DRenderer::updateAspectRatio(float ratio)
    ritual = 'ritual_ZN18Abstract3DRenderer17updateAspectRatioEf'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18Abstract3DRenderer17updateAspectRatioEf'
    self.uglySide.call(ritual, ratio)

  @overload(float)
  def updateHorizontalAspectRatio(self, ratio: float) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::updateHorizontalAspectRatio(float
    ratio)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html

    Parameters
    ----------

    ratio : float
      Passed on as it is.
    """
    #  void Abstract3DRenderer::updateHorizontalAspectRatio(float ratio)
    ritual = 'ritual_ZN18Abstract3DRenderer27updateHorizontalAspectRatioEf'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18Abstract3DRenderer27updateHorizontalAspectRatioEf')
    self.uglySide.call(ritual, ratio)

  @overload(bool)
  def updatePolar(self, enable: bool) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::updatePolar(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updatePolar

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void Abstract3DRenderer::updatePolar(bool enable)
    ritual = 'ritual_ZN18Abstract3DRenderer11updatePolarEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18Abstract3DRenderer11updatePolarEb'
    self.uglySide.call(ritual, enable)

  @overload(float)
  def updateRadialLabelOffset(self, offset: float) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::updateRadialLabelOffset(float
    offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateRadialLabelOffset

    Parameters
    ----------

    offset : float
      Passed on as it is.
    """
    #  void Abstract3DRenderer::updateRadialLabelOffset(float offset)
    ritual = 'ritual_ZN18Abstract3DRenderer23updateRadialLabelOffsetEf'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18Abstract3DRenderer23updateRadialLabelOffsetEf'
    self.uglySide.call(ritual, offset)

  @overload(float)
  def updateMargin(self, margin: float) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::updateMargin(float margin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#updateMargin

    Parameters
    ----------

    margin : float
      Passed on as it is.
    """
    #  void Abstract3DRenderer::updateMargin(float margin)
    ritual = 'ritual_ZN18Abstract3DRenderer12updateMarginEf'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18Abstract3DRenderer12updateMarginEf'
    self.uglySide.call(ritual, margin)

  @overload(QVector3D, bool)
  @abstract
  def convertPositionToTranslation(
      self,
      position: QVector3D,
      isAbsolute: bool,
  ) -> QVector3D:
    """
    Qt's 'QVector3D Abstract3DRenderer::convertPositionToTranslation(const
    QVector3D &position, bool isAbsolute)', an abstract method: a class built
    on Abstract3DRenderer writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html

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

  def clearClickQueryResolved(self) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::clearClickQueryResolved()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#clearClickQueryResolved
    """
    #  void Abstract3DRenderer::clearClickQueryResolved()
    self.uglySide.call(
        'ritual_ZN18Abstract3DRenderer23clearClickQueryResolvedEv',
    )

  def clickedType(self) -> QAbstract3DGraph.ElementType:
    """
    Calls Qt's 'QAbstract3DGraph::ElementType
    Abstract3DRenderer::clickedType()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#clickedType

    Returns
    -------

    QAbstract3DGraph.ElementType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QAbstract3DGraph.ElementType(number)' gives.
    """
    #  QAbstract3DGraph::ElementType Abstract3DRenderer::clickedType()
    return QAbstract3DGraph.ElementType(self.uglySide.call(
        'ritual_ZN18Abstract3DRenderer11clickedTypeEv',
    ))

  def clearGraphPositionQueryResolved(self) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::clearGraphPositionQueryResolved()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html
    """
    #  void Abstract3DRenderer::clearGraphPositionQueryResolved()
    self.uglySide.call(
        'ritual_ZN18Abstract3DRenderer31clearGraphPositionQueryResolvedEv',
    )

  def selectionLabelItem(self) -> Optional[LabelItem]:
    """
    Calls Qt's 'LabelItem &Abstract3DRenderer::selectionLabelItem()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#selectionLabelItem

    Returns
    -------

    Optional[LabelItem]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  LabelItem &Abstract3DRenderer::selectionLabelItem()
    address = self.uglySide.call(
        'ritual_ZN18Abstract3DRenderer18selectionLabelItemEv',
    )
    from . import LabelItem
    return LabelItem._cuteAt(address)

  def selectionLabel(self) -> str:
    """
    Calls Qt's 'QString &Abstract3DRenderer::selectionLabel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#selectionLabel

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &Abstract3DRenderer::selectionLabel()
    address = self.uglySide.call(
        'ritual_ZN18Abstract3DRenderer14selectionLabelEv',
    )
    return Rituals.takeText(address)

  @overload(int)
  def indexToSelectionColor(self, index: int) -> QVector4D:
    """
    Calls Qt's 'QVector4D Abstract3DRenderer::indexToSelectionColor(GLint
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#indexToSelectionColor

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QVector4D
      A new cute QVector4D around the copy Qt gave back. Python owns it.
    """
    #  QVector4D Abstract3DRenderer::indexToSelectionColor(GLint index)
    address = self.uglySide.call(
        'ritual_ZN18Abstract3DRenderer21indexToSelectionColorEi', index,
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteOwning(address)

  def needRender(self) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::needRender()'.

    Qt's own words: https://doc.qt.io/qt-6/abstract3drenderer.html#needRender
    """
    #  void Abstract3DRenderer::needRender()
    self.uglySide.call('ritual_ZN18Abstract3DRenderer10needRenderEv')

  @overload(QAbstract3DGraph.ShadowQuality)
  def requestShadowQuality(
      self,
      quality: QAbstract3DGraph.ShadowQuality,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DRenderer::requestShadowQuality(QAbstract3DGraph::ShadowQuality
    quality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#requestShadowQuality

    Parameters
    ----------

    quality : QAbstract3DGraph.ShadowQuality
      Passed on as its number.
    """
    #  void Abstract3DRenderer::requestShadowQuality(QAbstract3DGraph::
    #      ShadowQuality quality)
    self.uglySide.call(
        'ritual_ZN18Abstract3DRenderer20requestShadowQualityEN16QAbstract3D'
        'Graph13ShadowQualityE',
        quality.value,
    )

  def contextCleanup(self) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::contextCleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#contextCleanup
    """
    #  void Abstract3DRenderer::contextCleanup()
    ritual = 'ritual_ZN18Abstract3DRenderer14contextCleanupEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18Abstract3DRenderer14contextCleanupEv'
    self.uglySide.call(ritual)

  def initializeOpenGL(self) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::initializeOpenGL()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#initializeOpenGL
    """
    #  void Abstract3DRenderer::initializeOpenGL()
    self.uglySide.call('ritual_ZN18Abstract3DRenderer16initializeOpenGLEv')

  def reInitShaders(self) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::reInitShaders()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#reInitShaders
    """
    #  void Abstract3DRenderer::reInitShaders()
    self.uglySide.call('ritual_ZN18Abstract3DRenderer13reInitShadersEv')

  def handleShadowQualityChange(self) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::handleShadowQualityChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#handleShadowQualityChange
    """
    #  void Abstract3DRenderer::handleShadowQualityChange()
    self.uglySide.call(
        'ritual_ZN18Abstract3DRenderer25handleShadowQualityChangeEv',
    )

  def handleResize(self) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::handleResize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#handleResize
    """
    #  void Abstract3DRenderer::handleResize()
    ritual = 'ritual_ZN18Abstract3DRenderer12handleResizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18Abstract3DRenderer12handleResizeEv'
    self.uglySide.call(ritual)

  @overload(QAbstract3DAxis.AxisOrientation)
  def axisCacheForOrientation(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
  ) -> Optional[AxisRenderCache]:
    """
    Calls Qt's 'AxisRenderCache
    &Abstract3DRenderer::axisCacheForOrientation(QAbstract3DAxis::
    AxisOrientation orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#axisCacheForOrientation

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    Returns
    -------

    Optional[AxisRenderCache]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  AxisRenderCache
    #      &Abstract3DRenderer::axisCacheForOrientation(QAbstract3DAxis::
    #      AxisOrientation orientation)
    address = self.uglySide.call(
        'ritual_ZN18Abstract3DRenderer23axisCacheForOrientationEN15QAbstrac'
        't3DAxis15AxisOrientationE',
        orientation.value,
    )
    from . import AxisRenderCache
    return AxisRenderCache._cuteAt(address)

  def lowerShadowQuality(self) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::lowerShadowQuality()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#lowerShadowQuality
    """
    #  void Abstract3DRenderer::lowerShadowQuality()
    self.uglySide.call('ritual_ZN18Abstract3DRenderer18lowerShadowQualityEv')

  def calculateZoomLevel(self) -> None:
    """
    Calls Qt's 'void Abstract3DRenderer::calculateZoomLevel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#calculateZoomLevel
    """
    #  void Abstract3DRenderer::calculateZoomLevel()
    self.uglySide.call('ritual_ZN18Abstract3DRenderer18calculateZoomLevelEv')

  def calculatePolarBackgroundMargin(self) -> float:
    """
    Calls Qt's 'float Abstract3DRenderer::calculatePolarBackgroundMargin()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html
    """
    #  float Abstract3DRenderer::calculatePolarBackgroundMargin()
    return self.uglySide.call(
        'ritual_ZN18Abstract3DRenderer30calculatePolarBackgroundMarginEv',
    )

  @overload(QVector3D)
  @abstract
  def fixCameraTarget(self, target: QVector3D) -> None:
    """
    Qt's 'void Abstract3DRenderer::fixCameraTarget(QVector3D &target)', an
    abstract method: a class built on Abstract3DRenderer writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#fixCameraTarget

    Parameters
    ----------

    target : QVector3D
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """

  @overload(CustomRenderItem)
  @overload(NoneType)
  def recalculateCustomItemScalingAndPos(
      self,
      item: Optional[CustomRenderItem],
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DRenderer::recalculateCustomItemScalingAndPos(CustomRenderItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html

    Parameters
    ----------

    item : Optional[CustomRenderItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DRenderer::recalculateCustomItemScalingAndPos(
    #      CustomRenderItem *item)
    self.uglySide.call(
        'ritual_ZN18Abstract3DRenderer34recalculateCustomItemScalingAndPosE'
        'P16CustomRenderItem',
        self._addressOf(item),
    )

  @overload(QVector3D, QVector3D)
  @abstract
  def getVisibleItemBounds(
      self,
      minBounds: QVector3D,
      maxBounds: QVector3D,
  ) -> None:
    """
    Qt's 'void Abstract3DRenderer::getVisibleItemBounds(QVector3D &minBounds,
    QVector3D &maxBounds)', an abstract method: a class built on
    Abstract3DRenderer writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3drenderer.html#getVisibleItemBounds

    Parameters
    ----------

    minBounds : QVector3D
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    maxBounds : QVector3D
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """

  @staticmethod
  def calculatePolarXZ(*__, **_) -> Never:
    """
    Qt's 'void Abstract3DRenderer::calculatePolarXZ(const QVector3D &dataPos,
    float &x, float &z) const': Qt's library has no name for it, and its code
    in Qt's source does not compile apart from its file: use of undeclared
    identifier 'doublePi'.
    """
    raise NotImplementedError(
        "'Abstract3DRenderer.calculatePolarXZ' has no cute function yet. "
        "Qt's 'void Abstract3DRenderer::calculatePolarXZ(const QVector3D "
        "&dataPos, float &x, float &z) const': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: use of undeclared identifier 'doublePi'.")

  @staticmethod
  def drawAngularGrid(*__, **_) -> Never:
    """
    Qt's 'void Abstract3DRenderer::drawAngularGrid(ShaderHelper *shader,
    float yFloorLinePos, const QMatrix4x4 &projectionViewMatrix, const
    QMatrix4x4 &depthMatrix)': leans on 'ShaderHelper::setUniformValue(int,
    QMatrix4x4 const&)', which Qt's source does not mark for use from outside
    Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'Abstract3DRenderer.drawAngularGrid' has no cute function yet. "
        "Qt's 'void Abstract3DRenderer::drawAngularGrid(ShaderHelper "
        "*shader, float yFloorLinePos, const QMatrix4x4 "
        "&projectionViewMatrix, const QMatrix4x4 &depthMatrix)': leans on "
        "'ShaderHelper::setUniformValue(int, QMatrix4x4 const&)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def drawAxisTitleX(*__, **_) -> Never:
    """
    Qt's 'void Abstract3DRenderer::drawAxisTitleX(const QVector3D
    &labelRotation, const QVector3D &labelTrans, const QQuaternion
    &totalRotation, AbstractRenderItem &dummyItem, const Q3DCamera
    *activeCamera, float labelsMaxWidth, const QMatrix4x4 &viewMatrix, const
    QMatrix4x4 &projectionMatrix, ShaderHelper *shader, bool radial)': leans
    on 'ShaderHelper::setUniformValue(int, QMatrix4x4 const&)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'Abstract3DRenderer.drawAxisTitleX' has no cute function yet. Qt's "
        "'void Abstract3DRenderer::drawAxisTitleX(const QVector3D "
        "&labelRotation, const QVector3D &labelTrans, const QQuaternion "
        "&totalRotation, AbstractRenderItem &dummyItem, const Q3DCamera "
        "*activeCamera, float labelsMaxWidth, const QMatrix4x4 &viewMatrix, "
        "const QMatrix4x4 &projectionMatrix, ShaderHelper *shader, bool "
        "radial)': leans on 'ShaderHelper::setUniformValue(int, QMatrix4x4 "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def drawAxisTitleY(*__, **_) -> Never:
    """
    Qt's 'void Abstract3DRenderer::drawAxisTitleY(const QVector3D
    &sideLabelRotation, const QVector3D &backLabelRotation, const QVector3D
    &sideLabelTrans, const QVector3D &backLabelTrans, const QQuaternion
    &totalSideRotation, const QQuaternion &totalBackRotation,
    AbstractRenderItem &dummyItem, const Q3DCamera *activeCamera, float
    labelsMaxWidth, const QMatrix4x4 &viewMatrix, const QMatrix4x4
    &projectionMatrix, ShaderHelper *shader)': leans on
    'ShaderHelper::setUniformValue(int, QMatrix4x4 const&)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'Abstract3DRenderer.drawAxisTitleY' has no cute function yet. Qt's "
        "'void Abstract3DRenderer::drawAxisTitleY(const QVector3D "
        "&sideLabelRotation, const QVector3D &backLabelRotation, const "
        "QVector3D &sideLabelTrans, const QVector3D &backLabelTrans, const "
        "QQuaternion &totalSideRotation, const QQuaternion "
        "&totalBackRotation, AbstractRenderItem &dummyItem, const Q3DCamera "
        "*activeCamera, float labelsMaxWidth, const QMatrix4x4 &viewMatrix, "
        "const QMatrix4x4 &projectionMatrix, ShaderHelper *shader)': leans "
        "on 'ShaderHelper::setUniformValue(int, QMatrix4x4 const&)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def drawAxisTitleZ(*__, **_) -> Never:
    """
    Qt's 'void Abstract3DRenderer::drawAxisTitleZ(const QVector3D
    &labelRotation, const QVector3D &labelTrans, const QQuaternion
    &totalRotation, AbstractRenderItem &dummyItem, const Q3DCamera
    *activeCamera, float labelsMaxWidth, const QMatrix4x4 &viewMatrix, const
    QMatrix4x4 &projectionMatrix, ShaderHelper *shader)': leans on
    'ShaderHelper::setUniformValue(int, QMatrix4x4 const&)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'Abstract3DRenderer.drawAxisTitleZ' has no cute function yet. Qt's "
        "'void Abstract3DRenderer::drawAxisTitleZ(const QVector3D "
        "&labelRotation, const QVector3D &labelTrans, const QQuaternion "
        "&totalRotation, AbstractRenderItem &dummyItem, const Q3DCamera "
        "*activeCamera, float labelsMaxWidth, const QMatrix4x4 &viewMatrix, "
        "const QMatrix4x4 &projectionMatrix, ShaderHelper *shader)': leans "
        "on 'ShaderHelper::setUniformValue(int, QMatrix4x4 const&)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def drawCustomItems(*__, **_) -> Never:
    """
    Qt's 'void Abstract3DRenderer::drawCustomItems(RenderingState state,
    ShaderHelper *regularShader, const QMatrix4x4 &viewMatrix, const
    QMatrix4x4 &projectionViewMatrix, const QMatrix4x4
    &depthProjectionViewMatrix, GLuint depthTexture, GLfloat shadowQuality,
    GLfloat reflection)': leans on 'ShaderHelper::setUniformValue(int,
    QMatrix4x4 const&)', which Qt's source does not mark for use from outside
    Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'Abstract3DRenderer.drawCustomItems' has no cute function yet. "
        "Qt's 'void Abstract3DRenderer::drawCustomItems(RenderingState "
        "state, ShaderHelper *regularShader, const QMatrix4x4 &viewMatrix, "
        "const QMatrix4x4 &projectionViewMatrix, const QMatrix4x4 "
        "&depthProjectionViewMatrix, GLuint depthTexture, GLfloat "
        "shadowQuality, GLfloat reflection)': leans on "
        "'ShaderHelper::setUniformValue(int, QMatrix4x4 const&)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def drawRadialGrid(*__, **_) -> Never:
    """
    Qt's 'void Abstract3DRenderer::drawRadialGrid(ShaderHelper *shader, float
    yFloorLinePos, const QMatrix4x4 &projectionViewMatrix, const QMatrix4x4
    &depthMatrix)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'polarGridRoundness'.
    """
    raise NotImplementedError(
        "'Abstract3DRenderer.drawRadialGrid' has no cute function yet. Qt's "
        "'void Abstract3DRenderer::drawRadialGrid(ShaderHelper *shader, "
        "float yFloorLinePos, const QMatrix4x4 &projectionViewMatrix, const "
        "QMatrix4x4 &depthMatrix)': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'polarGridRoundness'.")

  @staticmethod
  def drawVolumeSliceFrame(*__, **_) -> Never:
    """
    Qt's 'void Abstract3DRenderer::drawVolumeSliceFrame(const
    CustomRenderItem *item, Qt::Axis axis, const QMatrix4x4
    &projectionViewMatrix)': leans on 'ShaderHelper::setUniformValue(int,
    QMatrix4x4 const&)', which Qt's source does not mark for use from outside
    Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'Abstract3DRenderer.drawVolumeSliceFrame' has no cute function "
        "yet. Qt's 'void Abstract3DRenderer::drawVolumeSliceFrame(const "
        "CustomRenderItem *item, Qt::Axis axis, const QMatrix4x4 "
        "&projectionViewMatrix)': leans on "
        "'ShaderHelper::setUniformValue(int, QMatrix4x4 const&)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def fixGradient(*__, **_) -> Never:
    """
    Qt's 'void Abstract3DRenderer::fixGradient(QLinearGradient *gradient,
    GLuint *gradientTexture)': cannot be called and cannot be called through
    the meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'Abstract3DRenderer.fixGradient' has no cute function yet. Qt's "
        "'void Abstract3DRenderer::fixGradient(QLinearGradient *gradient, "
        "GLuint *gradientTexture)': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def fixGradientAndGenerateTexture(*__, **_) -> Never:
    """
    Qt's 'void
    Abstract3DRenderer::fixGradientAndGenerateTexture(QLinearGradient
    *gradient, GLuint *gradientTexture)': leans on 'Utils::isOpenGLES()',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'Abstract3DRenderer.fixGradientAndGenerateTexture' has no cute "
        "function yet. Qt's 'void "
        "Abstract3DRenderer::fixGradientAndGenerateTexture(QLinearGradient "
        "*gradient, GLuint *gradientTexture)': leans on "
        "'Utils::isOpenGLES()', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def generateBaseColorTexture(*__, **_) -> Never:
    """
    Qt's 'void Abstract3DRenderer::generateBaseColorTexture(const QColor
    &color, GLuint *texture)': leans on 'Utils::isOpenGLES()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'Abstract3DRenderer.generateBaseColorTexture' has no cute function "
        "yet. Qt's 'void Abstract3DRenderer::generateBaseColorTexture(const "
        "QColor &color, GLuint *texture)': leans on 'Utils::isOpenGLES()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def loadGridLineMesh(*__, **_) -> Never:
    """
    Qt's 'void Abstract3DRenderer::loadGridLineMesh()': leans on
    'MeshLoader::loadOBJ(QString const&, QList<QVector3D>&,
    QList<QVector2D>&, QList<QVector3D>&)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'Abstract3DRenderer.loadGridLineMesh' has no cute function yet. "
        "Qt's 'void Abstract3DRenderer::loadGridLineMesh()': leans on "
        "'MeshLoader::loadOBJ(QString const&, QList<QVector3D>&, "
        "QList<QVector2D>&, QList<QVector3D>&)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def loadLabelMesh(*__, **_) -> Never:
    """
    Qt's 'void Abstract3DRenderer::loadLabelMesh()': leans on
    'MeshLoader::loadOBJ(QString const&, QList<QVector3D>&,
    QList<QVector2D>&, QList<QVector3D>&)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'Abstract3DRenderer.loadLabelMesh' has no cute function yet. Qt's "
        "'void Abstract3DRenderer::loadLabelMesh()': leans on "
        "'MeshLoader::loadOBJ(QString const&, QList<QVector3D>&, "
        "QList<QVector2D>&, QList<QVector3D>&)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def loadPositionMapperMesh(*__, **_) -> Never:
    """
    Qt's 'void Abstract3DRenderer::loadPositionMapperMesh()': leans on
    'MeshLoader::loadOBJ(QString const&, QList<QVector3D>&,
    QList<QVector2D>&, QList<QVector3D>&)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'Abstract3DRenderer.loadPositionMapperMesh' has no cute function "
        "yet. Qt's 'void Abstract3DRenderer::loadPositionMapperMesh()': "
        "leans on 'MeshLoader::loadOBJ(QString const&, QList<QVector3D>&, "
        "QList<QVector2D>&, QList<QVector3D>&)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def updateCameraViewport(*__, **_) -> Never:
    """
    Qt's 'void Abstract3DRenderer::updateCameraViewport()': leans on
    'Q3DCameraPrivate::viewMatrixChanged(QMatrix4x4 const&)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'Abstract3DRenderer.updateCameraViewport' has no cute function "
        "yet. Qt's 'void Abstract3DRenderer::updateCameraViewport()': leans "
        "on 'Q3DCameraPrivate::viewMatrixChanged(QMatrix4x4 const&)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")
