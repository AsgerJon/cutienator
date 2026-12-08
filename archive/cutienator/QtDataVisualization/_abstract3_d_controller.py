"""
Abstract3DController binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/abstract3dcontroller_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Abstract3DController to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import Q3DTheme, QAbstract3DAxis, QAbstract3DGraph
from . import QAbstract3DInputHandler

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QLocale, QMetaObject, QPoint, QRect
  from ..QtGui import QColor, QLinearGradient, QMouseEvent, QTouchEvent
  from ..QtGui import QVector3D, QWheelEvent
  from ..QtOpenGL import QOpenGLFramebufferObject
  from . import Abstract3DRenderer, Q3DScene, QAbstract3DSeries
  from . import QCategory3DAxis, QCustom3DItem, QValue3DAxis
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  Abstract3DRenderer = WAIT['Abstract3DRenderer']
  Q3DScene = WAIT['QtDataVisualization:Q3DScene']
  QAbstract3DSeries = WAIT['QtDataVisualization:QAbstract3DSeries']
  QColor = WAIT['QColor']
  QCustom3DItem = WAIT['QtDataVisualization:QCustom3DItem']
  QLinearGradient = WAIT['QLinearGradient']
  QLocale = WAIT['QLocale']
  QMouseEvent = WAIT['QMouseEvent']
  QOpenGLFramebufferObject = WAIT['QOpenGLFramebufferObject']
  QPoint = WAIT['QPoint']
  QRect = WAIT['QRect']
  QTouchEvent = WAIT['QTouchEvent']
  QVector3D = WAIT['QVector3D']
  QWheelEvent = WAIT['QWheelEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Abstract3DController(QObject):
  """
  The cute side of Qt's Abstract3DController: a plain Python object standing
  in front of one C++ Abstract3DController.

  It is built on the cute 'QObject', as Qt's Abstract3DController is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Abstract3DController that has a ritual and that
  Python can call so far, 156 names in all: 'metaObject', 'tr',
  'isInitialized', 'synchDataToRenderer', 'render', 'initializeOpenGL',
  'setRenderer', 'addSeries', 'insertSeries', 'removeSeries', 'hasSeries',
  'seriesList', 'setAxisX', 'axisX', 'setAxisY', 'axisY', 'setAxisZ',
  'axisZ', 'addAxis', 'releaseAxis', 'axes', 'addInputHandler',
  'releaseInputHandler', 'setActiveInputHandler', 'activeInputHandler',
  'inputHandlers', 'addTheme', 'releaseTheme', 'setActiveTheme',
  'activeTheme', 'themes', 'setSelectionMode', 'selectionMode',
  'setShadowQuality', 'doSetShadowQuality', 'shadowQuality',
  'shadowsSupported', 'setOptimizationHints', 'optimizationHints',
  'isSlicingActive', 'setSlicingActive', 'scene', 'markDataDirty',
  'markSeriesVisualsDirty', 'requestRender', 'addCustomItem',
  'deleteCustomItems', 'deleteCustomItem', 'releaseCustomItem',
  'customItems', 'selectedLabelIndex', 'selectedAxis',
  'selectedCustomItemIndex', 'selectedCustomItem', 'setOrthoProjection',
  'isOrthoProjection', 'setMeasureFps', 'measureFps', 'currentFps',
  'selectedElement', 'setAspectRatio', 'aspectRatio',
  'setHorizontalAspectRatio', 'horizontalAspectRatio', 'setReflection',
  'reflection', 'setReflectivity', 'reflectivity', 'setPolar', 'isPolar',
  'setRadialLabelOffset', 'radialLabelOffset', 'setLocale', 'locale',
  'queriedGraphPosition', 'setMargin', 'margin', 'emitNeedRender',
  'clearSelection', 'mouseDoubleClickEvent', 'touchEvent', 'mousePressEvent',
  'mouseReleaseEvent', 'mouseMoveEvent', 'wheelEvent',
  'handleAxisTitleChangedBySender', 'handleAxisLabelsChangedBySender',
  'handleAxisRangeChangedBySender', 'handleAxisSegmentCountChangedBySender',
  'handleAxisSubSegmentCountChangedBySender',
  'handleAxisAutoAdjustRangeChangedInOrientation',
  'handleAxisLabelFormatChangedBySender',
  'handleAxisReversedChangedBySender', 'handleAxisFormatterDirtyBySender',
  'handleAxisLabelAutoRotationChangedBySender',
  'handleAxisTitleVisibilityChangedBySender',
  'handleAxisTitleFixedChangedBySender',
  'handleSeriesVisibilityChangedBySender', 'handlePendingClick',
  'handlePendingGraphPositionQuery', 'adjustAxisRanges',
  'markSeriesItemLabelsDirty', 'isOpenGLES', 'destroyRenderer',
  'handleAxisTitleChanged', 'handleAxisLabelsChanged',
  'handleAxisRangeChanged', 'handleAxisSegmentCountChanged',
  'handleAxisSubSegmentCountChanged', 'handleAxisAutoAdjustRangeChanged',
  'handleAxisLabelFormatChanged', 'handleAxisReversedChanged',
  'handleAxisFormatterDirty', 'handleAxisLabelAutoRotationChanged',
  'handleAxisTitleVisibilityChanged', 'handleAxisTitleFixedChanged',
  'handleInputViewChanged', 'handleInputPositionChanged',
  'handleSeriesVisibilityChanged', 'handleThemeColorStyleChanged',
  'handleThemeBaseColorsChanged', 'handleThemeBaseGradientsChanged',
  'handleThemeSingleHighlightColorChanged',
  'handleThemeSingleHighlightGradientChanged',
  'handleThemeMultiHighlightColorChanged',
  'handleThemeMultiHighlightGradientChanged', 'handleThemeTypeChanged',
  'handleRequestShadowQuality', 'updateCustomItem', 'shadowQualityChanged',
  'activeInputHandlerChanged', 'activeThemeChanged', 'selectionModeChanged',
  'needRender', 'axisXChanged', 'axisYChanged', 'axisZChanged',
  'elementSelected', 'measureFpsChanged', 'currentFpsChanged',
  'orthoProjectionChanged', 'aspectRatioChanged',
  'horizontalAspectRatioChanged', 'optimizationHintsChanged', 'polarChanged',
  'radialLabelOffsetChanged', 'reflectionChanged', 'reflectivityChanged',
  'localeChanged', 'queriedGraphPositionChanged', 'marginChanged',
  'createDefaultAxis', 'createDefaultValueAxis', 'createDefaultCategoryAxis',
  'startRecordingRemovesAndInserts', 'setAxisHelper'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Abstract3DController that Python can read are attributes, 39 in all:
  'm_changeTracker', 'm_themeManager', 'm_selectionMode', 'm_shadowQuality',
  'm_useOrthoProjection', 'm_aspectRatio', 'm_horizontalAspectRatio',
  'm_optimizationHints', 'm_reflectionEnabled', 'm_reflectivity', 'm_locale',
  'm_queriedGraphPosition', 'm_scene', 'm_inputHandlers',
  'm_activeInputHandler', 'm_axisX', 'm_axisY', 'm_axisZ', 'm_axes',
  'm_renderer', 'm_isDataDirty', 'm_isCustomDataDirty',
  'm_isCustomItemDirty', 'm_isSeriesVisualsDirty', 'm_renderPending',
  'm_isPolar', 'm_radialLabelOffset', 'm_seriesList', 'm_measureFps',
  'm_frameTimer', 'm_numFrames', 'm_currentFps', 'm_changedSeriesList',
  'm_customItems', 'm_clickedType', 'm_selectedLabelIndex',
  'm_selectedCustomItemIndex', 'm_margin', 'm_qml'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Abstract3DController::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int Abstract3DController::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'Abstract3DController::~Abstract3DController()': the destructor:
    Python never removes a C++ Abstract3DController.

  What has no ritual
  ------------------

  2 of the 163 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ Abstract3DController is created at the first use, not by
    'Abstract3DController(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Abstract3DController.
  - Qt tells when it has removed the C++ Abstract3DController. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside Abstract3DController, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class SelectionType(CuteNum):
    """
    The enum 'Abstract3DController::SelectionType' of Qt, with the 4 names Qt
    gives in it.
    """

    SelectionNone = Kee[int](0)
    SelectionItem = Kee[int](1)
    SelectionRow = Kee[int](2)
    SelectionColumn = Kee[int](3)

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
    Calls Qt's 'QString Abstract3DController::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/abstract3dcontroller.html#tr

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
    #  QString Abstract3DController::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN20Abstract3DController2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Abstract3DController'
  #  The signals Qt declares in Abstract3DController, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'shadowQualityChanged', 'activeInputHandlerChanged',
      'activeThemeChanged', 'selectionModeChanged', 'needRender',
      'axisXChanged', 'axisYChanged', 'axisZChanged', 'elementSelected',
      'measureFpsChanged', 'currentFpsChanged', 'orthoProjectionChanged',
      'aspectRatioChanged', 'horizontalAspectRatioChanged',
      'optimizationHintsChanged', 'polarChanged', 'radialLabelOffsetChanged',
      'reflectionChanged', 'reflectivityChanged', 'localeChanged',
      'queriedGraphPositionChanged', 'marginChanged',
  )

  #  A C++ Abstract3DController Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Abstract3DController'

  #  The functions Qt calls itself that Abstract3DController is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'synchDataToRenderer': (
          ('_ZN20Abstract3DController19synchDataToRendererEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'render': (
          ('_ZN20Abstract3DController6renderEj',
           ('nothing', 'nothing', ''),
           (
               ('unsigned int', 'number', ''),
           )),
      ),
      'initializeOpenGL': (
          ('_ZN20Abstract3DController16initializeOpenGLEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'addSeries': (
          ('_ZN20Abstract3DController9addSeriesEP17QAbstract3DSeries',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtDataVisualization:QAbstract3DSeries'),
           )),
      ),
      'insertSeries': (
          ('_ZN20Abstract3DController12insertSeriesEiP17QAbstract3DSeries',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('address', 'address',
                'QtDataVisualization:QAbstract3DSeries'),
           )),
      ),
      'removeSeries': (
          ('_ZN20Abstract3DController12removeSeriesEP17QAbstract3DSeries',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtDataVisualization:QAbstract3DSeries'),
           )),
      ),
      'hasSeries': (
          ('_ZN20Abstract3DController9hasSeriesEP17QAbstract3DSeries',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtDataVisualization:QAbstract3DSeries'),
           )),
      ),
      'setAxisX': (
          ('_ZN20Abstract3DController8setAxisXEP15QAbstract3DAxis',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtDataVisualization:QAbstract3DAxis'),
           )),
      ),
      'axisX': (
          ('_ZNK20Abstract3DController5axisXEv',
           ('address', 'address', 'QtDataVisualization:QAbstract3DAxis'),
           ()),
      ),
      'setAxisY': (
          ('_ZN20Abstract3DController8setAxisYEP15QAbstract3DAxis',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtDataVisualization:QAbstract3DAxis'),
           )),
      ),
      'axisY': (
          ('_ZNK20Abstract3DController5axisYEv',
           ('address', 'address', 'QtDataVisualization:QAbstract3DAxis'),
           ()),
      ),
      'setAxisZ': (
          ('_ZN20Abstract3DController8setAxisZEP15QAbstract3DAxis',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtDataVisualization:QAbstract3DAxis'),
           )),
      ),
      'axisZ': (
          ('_ZNK20Abstract3DController5axisZEv',
           ('address', 'address', 'QtDataVisualization:QAbstract3DAxis'),
           ()),
      ),
      'addAxis': (
          ('_ZN20Abstract3DController7addAxisEP15QAbstract3DAxis',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtDataVisualization:QAbstract3DAxis'),
           )),
      ),
      'releaseAxis': (
          ('_ZN20Abstract3DController11releaseAxisEP15QAbstract3DAxis',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtDataVisualization:QAbstract3DAxis'),
           )),
      ),
      'axes': (
          ('_ZNK20Abstract3DController4axesEv',
           ('address', 'list', 'QList|QtDataVisualization:QAbstract3DAxis'),
           ()),
      ),
      'addInputHandler': (
          ('_ZN20Abstract3DController15addInputHandlerEP23QAbstract3DInputH'
           'andler',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtDataVisualization:QAbstract3DInputHandler'),
           )),
      ),
      'releaseInputHandler': (
          ('_ZN20Abstract3DController19releaseInputHandlerEP23QAbstract3DIn'
           'putHandler',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtDataVisualization:QAbstract3DInputHandler'),
           )),
      ),
      'setActiveInputHandler': (
          ('_ZN20Abstract3DController21setActiveInputHandlerEP23QAbstract3D'
           'InputHandler',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtDataVisualization:QAbstract3DInputHandler'),
           )),
      ),
      'activeInputHandler': (
          ('_ZN20Abstract3DController18activeInputHandlerEv',
           ('address', 'address',
            'QtDataVisualization:QAbstract3DInputHandler'),
           ()),
      ),
      'inputHandlers': (
          ('_ZNK20Abstract3DController13inputHandlersEv',
           ('address', 'list',
            'QList|QtDataVisualization:QAbstract3DInputHandler'),
           ()),
      ),
      'addTheme': (
          ('_ZN20Abstract3DController8addThemeEP8Q3DTheme',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtDataVisualization:Q3DTheme'),
           )),
      ),
      'releaseTheme': (
          ('_ZN20Abstract3DController12releaseThemeEP8Q3DTheme',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtDataVisualization:Q3DTheme'),
           )),
      ),
      'setActiveTheme': (
          ('_ZN20Abstract3DController14setActiveThemeEP8Q3DThemeb',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtDataVisualization:Q3DTheme'),
               ('bool', 'number', ''),
           )),
      ),
      'activeTheme': (
          ('_ZNK20Abstract3DController11activeThemeEv',
           ('address', 'address', 'QtDataVisualization:Q3DTheme'),
           ()),
      ),
      'themes': (
          ('_ZNK20Abstract3DController6themesEv',
           ('address', 'list', 'QList|QtDataVisualization:Q3DTheme'),
           ()),
      ),
      'setSelectionMode': (
          ('_ZN20Abstract3DController16setSelectionModeE6QFlagsIN16QAbstrac'
           't3DGraph13SelectionFlagEE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'flags',
                'QtDataVisualization:QAbstract3DGraph.SelectionFlag'),
           )),
      ),
      'selectionMode': (
          ('_ZNK20Abstract3DController13selectionModeEv',
           ('int', 'flags',
            'QtDataVisualization:QAbstract3DGraph.SelectionFlag'),
           ()),
      ),
      'setShadowQuality': (
          ('_ZN20Abstract3DController16setShadowQualityEN16QAbstract3DGraph'
           '13ShadowQualityE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'QtDataVisualization:QAbstract3DGraph.ShadowQuality'),
           )),
      ),
      'doSetShadowQuality': (
          ('_ZN20Abstract3DController18doSetShadowQualityEN16QAbstract3DGra'
           'ph13ShadowQualityE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'QtDataVisualization:QAbstract3DGraph.ShadowQuality'),
           )),
      ),
      'shadowQuality': (
          ('_ZNK20Abstract3DController13shadowQualityEv',
           ('int', 'enum',
            'QtDataVisualization:QAbstract3DGraph.ShadowQuality'),
           ()),
      ),
      'shadowsSupported': (
          ('_ZNK20Abstract3DController16shadowsSupportedEv',
           ('bool', 'number', ''),
           ()),
      ),
      'clearSelection': (
          ('_ZN20Abstract3DController14clearSelectionEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'mouseDoubleClickEvent': (
          ('_ZN20Abstract3DController21mouseDoubleClickEventEP11QMouseEvent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QMouseEvent'),
           )),
      ),
      'touchEvent': (
          ('_ZN20Abstract3DController10touchEventEP11QTouchEvent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QTouchEvent'),
           )),
      ),
      'mousePressEvent': (
          ('_ZN20Abstract3DController15mousePressEventEP11QMouseEventRK6QPo'
           'int',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QMouseEvent'),
               ('address', 'value', 'QtCore:QPoint'),
           )),
      ),
      'mouseReleaseEvent': (
          ('_ZN20Abstract3DController17mouseReleaseEventEP11QMouseEventRK6Q'
           'Point',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QMouseEvent'),
               ('address', 'value', 'QtCore:QPoint'),
           )),
      ),
      'mouseMoveEvent': (
          ('_ZN20Abstract3DController14mouseMoveEventEP11QMouseEventRK6QPoi'
           'nt',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QMouseEvent'),
               ('address', 'value', 'QtCore:QPoint'),
           )),
      ),
      'wheelEvent': (
          ('_ZN20Abstract3DController10wheelEventEP11QWheelEvent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QWheelEvent'),
           )),
      ),
      'handleAxisTitleChangedBySender': (
          ('_ZN20Abstract3DController30handleAxisTitleChangedBySenderEP7QOb'
           'ject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisLabelsChangedBySender': (
          ('_ZN20Abstract3DController31handleAxisLabelsChangedBySenderEP7QO'
           'bject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisRangeChangedBySender': (
          ('_ZN20Abstract3DController30handleAxisRangeChangedBySenderEP7QOb'
           'ject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisSegmentCountChangedBySender': (
          ('_ZN20Abstract3DController37handleAxisSegmentCountChangedBySende'
           'rEP7QObject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisSubSegmentCountChangedBySender': (
          ('_ZN20Abstract3DController40handleAxisSubSegmentCountChangedBySe'
           'nderEP7QObject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisAutoAdjustRangeChangedInOrientation': (
          ('_ZN20Abstract3DController45handleAxisAutoAdjustRangeChangedInOr'
           'ientationEN15QAbstract3DAxis15AxisOrientationEb',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'QtDataVisualization:QAbstract3DAxis.AxisOrientation'),
               ('bool', 'number', ''),
           )),
      ),
      'handleAxisLabelFormatChangedBySender': (
          ('_ZN20Abstract3DController36handleAxisLabelFormatChangedBySender'
           'EP7QObject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisReversedChangedBySender': (
          ('_ZN20Abstract3DController33handleAxisReversedChangedBySenderEP7'
           'QObject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisFormatterDirtyBySender': (
          ('_ZN20Abstract3DController32handleAxisFormatterDirtyBySenderEP7Q'
           'Object',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisLabelAutoRotationChangedBySender': (
          ('_ZN20Abstract3DController42handleAxisLabelAutoRotationChangedBy'
           'SenderEP7QObject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisTitleVisibilityChangedBySender': (
          ('_ZN20Abstract3DController40handleAxisTitleVisibilityChangedBySe'
           'nderEP7QObject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleAxisTitleFixedChangedBySender': (
          ('_ZN20Abstract3DController35handleAxisTitleFixedChangedBySenderE'
           'P7QObject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handleSeriesVisibilityChangedBySender': (
          ('_ZN20Abstract3DController37handleSeriesVisibilityChangedBySende'
           'rEP7QObject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'handlePendingClick': (
          ('_ZN20Abstract3DController18handlePendingClickEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'handlePendingGraphPositionQuery': (
          ('_ZN20Abstract3DController31handlePendingGraphPositionQueryEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'adjustAxisRanges': (
          ('_ZN20Abstract3DController16adjustAxisRangesEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'createDefaultAxis': (
          ('_ZN20Abstract3DController17createDefaultAxisEN15QAbstract3DAxis'
           '15AxisOrientationE',
           ('address', 'address', 'QtDataVisualization:QAbstract3DAxis'),
           (
               ('int', 'enum',
                'QtDataVisualization:QAbstract3DAxis.AxisOrientation'),
           )),
      ),
      'startRecordingRemovesAndInserts': (
          ('_ZN20Abstract3DController31startRecordingRemovesAndInsertsEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Abstract3DController, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_changeTracker = Field()
  m_themeManager = Field()
  m_selectionMode = Field()
  m_shadowQuality = Field()
  m_useOrthoProjection = Field()
  m_aspectRatio = Field()
  m_horizontalAspectRatio = Field()
  m_optimizationHints = Field()
  m_reflectionEnabled = Field()
  m_reflectivity = Field()
  m_locale = Field()
  m_queriedGraphPosition = Field()
  m_scene = Field()
  m_inputHandlers = Field()
  m_activeInputHandler = Field()
  m_axisX = Field()
  m_axisY = Field()
  m_axisZ = Field()
  m_axes = Field()
  m_renderer = Field()
  m_isDataDirty = Field()
  m_isCustomDataDirty = Field()
  m_isCustomItemDirty = Field()
  m_isSeriesVisualsDirty = Field()
  m_renderPending = Field()
  m_isPolar = Field()
  m_radialLabelOffset = Field()
  m_seriesList = Field()
  m_measureFps = Field()
  m_frameTimer = Field()
  m_numFrames = Field()
  m_currentFps = Field()
  m_changedSeriesList = Field()
  m_customItems = Field()
  m_clickedType = Field()
  m_selectedLabelIndex = Field()
  m_selectedCustomItemIndex = Field()
  m_margin = Field()
  m_qml = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_changeTracker.GET
  def _getM_changeTracker(self) -> Abstract3DChangeBitField:
    """
    Reads Qt's data member 'Abstract3DChangeBitField
    Abstract3DController::m_changeTracker' in place: what it gives stands for
    the member itself, and a change made through it changes this
    Abstract3DController. It keeps this object alive while it is held.
    """
    #  reads the data member Abstract3DChangeBitField
    #      Abstract3DController::m_changeTracker
    address = self.uglySide.call(
        'ritual_get_20Abstract3DController15m_changeTracker',
    )
    from . import Abstract3DChangeBitField
    return Abstract3DChangeBitField._cuteInside(address, self)

  @m_themeManager.GET
  def _getM_themeManager(self) -> Optional[ThemeManager]:
    """
    Reads Qt's data member 'ThemeManager *
    Abstract3DController::m_themeManager'.
    """
    #  reads the data member ThemeManager *
    #      Abstract3DController::m_themeManager
    address = self.uglySide.call(
        'ritual_get_20Abstract3DController14m_themeManager',
    )
    from . import ThemeManager
    return ThemeManager._cuteAt(address)

  @m_selectionMode.GET
  def _getM_selectionMode(self) -> QAbstract3DGraph.SelectionFlags:
    """
    Reads Qt's data member 'QAbstract3DGraph::SelectionFlags
    Abstract3DController::m_selectionMode'.
    """
    #  reads the data member QAbstract3DGraph::SelectionFlags
    #      Abstract3DController::m_selectionMode
    return QAbstract3DGraph.SelectionFlags(self.uglySide.call(
        'ritual_get_20Abstract3DController15m_selectionMode',
    ))

  @m_shadowQuality.GET
  def _getM_shadowQuality(self) -> QAbstract3DGraph.ShadowQuality:
    """
    Reads Qt's data member 'QAbstract3DGraph::ShadowQuality
    Abstract3DController::m_shadowQuality'.
    """
    #  reads the data member QAbstract3DGraph::ShadowQuality
    #      Abstract3DController::m_shadowQuality
    return QAbstract3DGraph.ShadowQuality(self.uglySide.call(
        'ritual_get_20Abstract3DController15m_shadowQuality',
    ))

  @m_useOrthoProjection.GET
  def _getM_useOrthoProjection(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DController::m_useOrthoProjection'.
    """
    #  reads the data member bool Abstract3DController::m_useOrthoProjection
    return self.uglySide.call(
        'ritual_get_20Abstract3DController20m_useOrthoProjection',
    )

  @m_aspectRatio.GET
  def _getM_aspectRatio(self) -> float:
    """
    Reads Qt's data member 'qreal Abstract3DController::m_aspectRatio'.
    """
    #  reads the data member qreal Abstract3DController::m_aspectRatio
    return self.uglySide.call(
        'ritual_get_20Abstract3DController13m_aspectRatio',
    )

  @m_horizontalAspectRatio.GET
  def _getM_horizontalAspectRatio(self) -> float:
    """
    Reads Qt's data member 'qreal
    Abstract3DController::m_horizontalAspectRatio'.
    """
    #  reads the data member qreal
    #      Abstract3DController::m_horizontalAspectRatio
    return self.uglySide.call(
        'ritual_get_20Abstract3DController23m_horizontalAspectRatio',
    )

  @m_optimizationHints.GET
  def _getM_optimizationHints(self) -> QAbstract3DGraph.OptimizationHints:
    """
    Reads Qt's data member 'QAbstract3DGraph::OptimizationHints
    Abstract3DController::m_optimizationHints'.
    """
    #  reads the data member QAbstract3DGraph::OptimizationHints
    #      Abstract3DController::m_optimizationHints
    return QAbstract3DGraph.OptimizationHints(self.uglySide.call(
        'ritual_get_20Abstract3DController19m_optimizationHints',
    ))

  @m_reflectionEnabled.GET
  def _getM_reflectionEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DController::m_reflectionEnabled'.
    """
    #  reads the data member bool Abstract3DController::m_reflectionEnabled
    return self.uglySide.call(
        'ritual_get_20Abstract3DController19m_reflectionEnabled',
    )

  @m_reflectivity.GET
  def _getM_reflectivity(self) -> float:
    """
    Reads Qt's data member 'qreal Abstract3DController::m_reflectivity'.
    """
    #  reads the data member qreal Abstract3DController::m_reflectivity
    return self.uglySide.call(
        'ritual_get_20Abstract3DController14m_reflectivity',
    )

  @m_locale.GET
  def _getM_locale(self) -> QLocale:
    """
    Reads Qt's data member 'QLocale Abstract3DController::m_locale' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Abstract3DController. It keeps this object alive while it is
    held.
    """
    #  reads the data member QLocale Abstract3DController::m_locale
    address = self.uglySide.call(
        'ritual_get_20Abstract3DController8m_locale',
    )
    from ..QtCore import QLocale
    return QLocale._cuteInside(address, self)

  @m_queriedGraphPosition.GET
  def _getM_queriedGraphPosition(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Abstract3DController::m_queriedGraphPosition' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Abstract3DController. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      Abstract3DController::m_queriedGraphPosition
    address = self.uglySide.call(
        'ritual_get_20Abstract3DController22m_queriedGraphPosition',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_scene.GET
  def _getM_scene(self) -> Optional[Q3DScene]:
    """
    Reads Qt's data member 'Q3DScene * Abstract3DController::m_scene'.
    """
    #  reads the data member Q3DScene * Abstract3DController::m_scene
    address = self.uglySide.call('ritual_get_20Abstract3DController7m_scene')
    from . import Q3DScene
    return Q3DScene._cuteAt(address)

  @m_inputHandlers.GET
  def _getM_inputHandlers(self) -> QList[QAbstract3DInputHandler]:
    """
    Reads Qt's data member 'QList<QAbstract3DInputHandler *>
    Abstract3DController::m_inputHandlers' in place: what it gives stands for
    the member itself, and a change made through it changes this
    Abstract3DController. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAbstract3DInputHandler *>
    #      Abstract3DController::m_inputHandlers
    address = self.uglySide.call(
        'ritual_get_20Abstract3DController15m_inputHandlers',
    )
    return QList[QAbstract3DInputHandler]._cuteInside(address, self)

  @m_activeInputHandler.GET
  def _getM_activeInputHandler(self) -> Optional[QAbstract3DInputHandler]:
    """
    Reads Qt's data member 'QAbstract3DInputHandler *
    Abstract3DController::m_activeInputHandler'.
    """
    #  reads the data member QAbstract3DInputHandler *
    #      Abstract3DController::m_activeInputHandler
    address = self.uglySide.call(
        'ritual_get_20Abstract3DController20m_activeInputHandler',
    )
    return QAbstract3DInputHandler._cuteAt(address)

  @m_axisX.GET
  def _getM_axisX(self) -> Optional[QAbstract3DAxis]:
    """
    Reads Qt's data member 'QAbstract3DAxis * Abstract3DController::m_axisX'.
    """
    #  reads the data member QAbstract3DAxis * Abstract3DController::m_axisX
    address = self.uglySide.call('ritual_get_20Abstract3DController7m_axisX')
    return QAbstract3DAxis._cuteAt(address)

  @m_axisY.GET
  def _getM_axisY(self) -> Optional[QAbstract3DAxis]:
    """
    Reads Qt's data member 'QAbstract3DAxis * Abstract3DController::m_axisY'.
    """
    #  reads the data member QAbstract3DAxis * Abstract3DController::m_axisY
    address = self.uglySide.call('ritual_get_20Abstract3DController7m_axisY')
    return QAbstract3DAxis._cuteAt(address)

  @m_axisZ.GET
  def _getM_axisZ(self) -> Optional[QAbstract3DAxis]:
    """
    Reads Qt's data member 'QAbstract3DAxis * Abstract3DController::m_axisZ'.
    """
    #  reads the data member QAbstract3DAxis * Abstract3DController::m_axisZ
    address = self.uglySide.call('ritual_get_20Abstract3DController7m_axisZ')
    return QAbstract3DAxis._cuteAt(address)

  @m_axes.GET
  def _getM_axes(self) -> QList[QAbstract3DAxis]:
    """
    Reads Qt's data member 'QList<QAbstract3DAxis *>
    Abstract3DController::m_axes' in place: what it gives stands for the
    member itself, and a change made through it changes this
    Abstract3DController. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAbstract3DAxis *>
    #      Abstract3DController::m_axes
    address = self.uglySide.call('ritual_get_20Abstract3DController6m_axes')
    return QList[QAbstract3DAxis]._cuteInside(address, self)

  @m_renderer.GET
  def _getM_renderer(self) -> Optional[Abstract3DRenderer]:
    """
    Reads Qt's data member 'Abstract3DRenderer *
    Abstract3DController::m_renderer'.
    """
    #  reads the data member Abstract3DRenderer *
    #      Abstract3DController::m_renderer
    address = self.uglySide.call(
        'ritual_get_20Abstract3DController10m_renderer',
    )
    from . import Abstract3DRenderer
    return Abstract3DRenderer._cuteAt(address)

  @m_isDataDirty.GET
  def _getM_isDataDirty(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DController::m_isDataDirty'.
    """
    #  reads the data member bool Abstract3DController::m_isDataDirty
    return self.uglySide.call(
        'ritual_get_20Abstract3DController13m_isDataDirty',
    )

  @m_isCustomDataDirty.GET
  def _getM_isCustomDataDirty(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DController::m_isCustomDataDirty'.
    """
    #  reads the data member bool Abstract3DController::m_isCustomDataDirty
    return self.uglySide.call(
        'ritual_get_20Abstract3DController19m_isCustomDataDirty',
    )

  @m_isCustomItemDirty.GET
  def _getM_isCustomItemDirty(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DController::m_isCustomItemDirty'.
    """
    #  reads the data member bool Abstract3DController::m_isCustomItemDirty
    return self.uglySide.call(
        'ritual_get_20Abstract3DController19m_isCustomItemDirty',
    )

  @m_isSeriesVisualsDirty.GET
  def _getM_isSeriesVisualsDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DController::m_isSeriesVisualsDirty'.
    """
    #  reads the data member bool
    #      Abstract3DController::m_isSeriesVisualsDirty
    return self.uglySide.call(
        'ritual_get_20Abstract3DController22m_isSeriesVisualsDirty',
    )

  @m_renderPending.GET
  def _getM_renderPending(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DController::m_renderPending'.
    """
    #  reads the data member bool Abstract3DController::m_renderPending
    return self.uglySide.call(
        'ritual_get_20Abstract3DController15m_renderPending',
    )

  @m_isPolar.GET
  def _getM_isPolar(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DController::m_isPolar'.
    """
    #  reads the data member bool Abstract3DController::m_isPolar
    return self.uglySide.call('ritual_get_20Abstract3DController9m_isPolar')

  @m_radialLabelOffset.GET
  def _getM_radialLabelOffset(self) -> float:
    """
    Reads Qt's data member 'float Abstract3DController::m_radialLabelOffset'.
    """
    #  reads the data member float Abstract3DController::m_radialLabelOffset
    return self.uglySide.call(
        'ritual_get_20Abstract3DController19m_radialLabelOffset',
    )

  @m_seriesList.GET
  def _getM_seriesList(self) -> QList[QAbstract3DSeries]:
    """
    Reads Qt's data member 'QList<QAbstract3DSeries *>
    Abstract3DController::m_seriesList' in place: what it gives stands for
    the member itself, and a change made through it changes this
    Abstract3DController. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAbstract3DSeries *>
    #      Abstract3DController::m_seriesList
    address = self.uglySide.call(
        'ritual_get_20Abstract3DController12m_seriesList',
    )
    from . import QAbstract3DSeries
    return QList[QAbstract3DSeries]._cuteInside(address, self)

  @m_measureFps.GET
  def _getM_measureFps(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DController::m_measureFps'.
    """
    #  reads the data member bool Abstract3DController::m_measureFps
    return self.uglySide.call(
        'ritual_get_20Abstract3DController12m_measureFps',
    )

  @m_frameTimer.GET
  def _getM_frameTimer(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer Abstract3DController::m_frameTimer'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Abstract3DController. It keeps this object alive
    while it is held.
    """
    #  reads the data member QElapsedTimer Abstract3DController::m_frameTimer
    address = self.uglySide.call(
        'ritual_get_20Abstract3DController12m_frameTimer',
    )
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @m_numFrames.GET
  def _getM_numFrames(self) -> int:
    """
    Reads Qt's data member 'int Abstract3DController::m_numFrames'.
    """
    #  reads the data member int Abstract3DController::m_numFrames
    return self.uglySide.call(
        'ritual_get_20Abstract3DController11m_numFrames',
    )

  @m_currentFps.GET
  def _getM_currentFps(self) -> float:
    """
    Reads Qt's data member 'qreal Abstract3DController::m_currentFps'.
    """
    #  reads the data member qreal Abstract3DController::m_currentFps
    return self.uglySide.call(
        'ritual_get_20Abstract3DController12m_currentFps',
    )

  @m_changedSeriesList.GET
  def _getM_changedSeriesList(self) -> QList[QAbstract3DSeries]:
    """
    Reads Qt's data member 'QList<QAbstract3DSeries *>
    Abstract3DController::m_changedSeriesList' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Abstract3DController. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAbstract3DSeries *>
    #      Abstract3DController::m_changedSeriesList
    address = self.uglySide.call(
        'ritual_get_20Abstract3DController19m_changedSeriesList',
    )
    from . import QAbstract3DSeries
    return QList[QAbstract3DSeries]._cuteInside(address, self)

  @m_customItems.GET
  def _getM_customItems(self) -> QList[QCustom3DItem]:
    """
    Reads Qt's data member 'QList<QCustom3DItem *>
    Abstract3DController::m_customItems' in place: what it gives stands for
    the member itself, and a change made through it changes this
    Abstract3DController. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QCustom3DItem *>
    #      Abstract3DController::m_customItems
    address = self.uglySide.call(
        'ritual_get_20Abstract3DController13m_customItems',
    )
    from . import QCustom3DItem
    return QList[QCustom3DItem]._cuteInside(address, self)

  @m_clickedType.GET
  def _getM_clickedType(self) -> QAbstract3DGraph.ElementType:
    """
    Reads Qt's data member 'QAbstract3DGraph::ElementType
    Abstract3DController::m_clickedType'.
    """
    #  reads the data member QAbstract3DGraph::ElementType
    #      Abstract3DController::m_clickedType
    return QAbstract3DGraph.ElementType(self.uglySide.call(
        'ritual_get_20Abstract3DController13m_clickedType',
    ))

  @m_selectedLabelIndex.GET
  def _getM_selectedLabelIndex(self) -> int:
    """
    Reads Qt's data member 'int Abstract3DController::m_selectedLabelIndex'.
    """
    #  reads the data member int Abstract3DController::m_selectedLabelIndex
    return self.uglySide.call(
        'ritual_get_20Abstract3DController20m_selectedLabelIndex',
    )

  @m_selectedCustomItemIndex.GET
  def _getM_selectedCustomItemIndex(self) -> int:
    """
    Reads Qt's data member 'int
    Abstract3DController::m_selectedCustomItemIndex'.
    """
    #  reads the data member int
    #      Abstract3DController::m_selectedCustomItemIndex
    return self.uglySide.call(
        'ritual_get_20Abstract3DController25m_selectedCustomItemIndex',
    )

  @m_margin.GET
  def _getM_margin(self) -> float:
    """
    Reads Qt's data member 'qreal Abstract3DController::m_margin'.
    """
    #  reads the data member qreal Abstract3DController::m_margin
    return self.uglySide.call('ritual_get_20Abstract3DController8m_margin')

  @m_qml.GET
  def _getM_qml(self) -> Optional[AbstractDeclarativeInterface]:
    """
    Reads Qt's data member 'AbstractDeclarativeInterface *
    Abstract3DController::m_qml'.
    """
    #  reads the data member AbstractDeclarativeInterface *
    #      Abstract3DController::m_qml
    address = self.uglySide.call('ritual_get_20Abstract3DController5m_qml')
    from . import AbstractDeclarativeInterface
    return AbstractDeclarativeInterface._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Abstract3DController::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Abstract3DController::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20Abstract3DController10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def axisX(self) -> Optional[QAbstract3DAxis]:
    """
    Calls Qt's 'QAbstract3DAxis *Abstract3DController::axisX() const'.

    Qt's own words: https://doc.qt.io/qt-6/abstract3dcontroller.html#axisX

    Returns
    -------

    Optional[QAbstract3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstract3DAxis *Abstract3DController::axisX() const
    ritual = 'ritual_ZNK20Abstract3DController5axisXEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20Abstract3DController5axisXEv'
    address = self.uglySide.call(ritual)
    return QAbstract3DAxis._cuteAt(address)

  def axisY(self) -> Optional[QAbstract3DAxis]:
    """
    Calls Qt's 'QAbstract3DAxis *Abstract3DController::axisY() const'.

    Qt's own words: https://doc.qt.io/qt-6/abstract3dcontroller.html#axisY

    Returns
    -------

    Optional[QAbstract3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstract3DAxis *Abstract3DController::axisY() const
    ritual = 'ritual_ZNK20Abstract3DController5axisYEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20Abstract3DController5axisYEv'
    address = self.uglySide.call(ritual)
    return QAbstract3DAxis._cuteAt(address)

  def axisZ(self) -> Optional[QAbstract3DAxis]:
    """
    Calls Qt's 'QAbstract3DAxis *Abstract3DController::axisZ() const'.

    Qt's own words: https://doc.qt.io/qt-6/abstract3dcontroller.html#axisZ

    Returns
    -------

    Optional[QAbstract3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstract3DAxis *Abstract3DController::axisZ() const
    ritual = 'ritual_ZNK20Abstract3DController5axisZEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20Abstract3DController5axisZEv'
    address = self.uglySide.call(ritual)
    return QAbstract3DAxis._cuteAt(address)

  def axes(self) -> QList[QAbstract3DAxis]:
    """
    Calls Qt's 'QList<QAbstract3DAxis *> Abstract3DController::axes() const'.

    Qt's own words: https://doc.qt.io/qt-6/abstract3dcontroller.html#axes

    Returns
    -------

    QList[QAbstract3DAxis]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QAbstract3DAxis *> Abstract3DController::axes() const
    ritual = 'ritual_ZNK20Abstract3DController4axesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20Abstract3DController4axesEv'
    address = self.uglySide.call(ritual)
    return QList[QAbstract3DAxis]._cuteOwning(address)

  def inputHandlers(self) -> QList[QAbstract3DInputHandler]:
    """
    Calls Qt's 'QList<QAbstract3DInputHandler *>
    Abstract3DController::inputHandlers() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#inputHandlers

    Returns
    -------

    QList[QAbstract3DInputHandler]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QAbstract3DInputHandler *> Abstract3DController::inputHandlers()
    #      const
    ritual = 'ritual_ZNK20Abstract3DController13inputHandlersEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20Abstract3DController13inputHandlersEv'
    address = self.uglySide.call(ritual)
    return QList[QAbstract3DInputHandler]._cuteOwning(address)

  def activeTheme(self) -> Optional[Q3DTheme]:
    """
    Calls Qt's 'Q3DTheme *Abstract3DController::activeTheme() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#activeTheme

    Returns
    -------

    Optional[Q3DTheme]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Q3DTheme *Abstract3DController::activeTheme() const
    ritual = 'ritual_ZNK20Abstract3DController11activeThemeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20Abstract3DController11activeThemeEv'
    address = self.uglySide.call(ritual)
    return Q3DTheme._cuteAt(address)

  def themes(self) -> QList[Q3DTheme]:
    """
    Calls Qt's 'QList<Q3DTheme *> Abstract3DController::themes() const'.

    Qt's own words: https://doc.qt.io/qt-6/abstract3dcontroller.html#themes

    Returns
    -------

    QList[Q3DTheme]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Q3DTheme *> Abstract3DController::themes() const
    ritual = 'ritual_ZNK20Abstract3DController6themesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20Abstract3DController6themesEv'
    address = self.uglySide.call(ritual)
    return QList[Q3DTheme]._cuteOwning(address)

  def selectionMode(self) -> QAbstract3DGraph.SelectionFlags:
    """
    Calls Qt's 'QAbstract3DGraph::SelectionFlags
    Abstract3DController::selectionMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#selectionMode

    Returns
    -------

    QAbstract3DGraph.SelectionFlags
      The value standing for the combination Qt gave back.
    """
    #  QAbstract3DGraph::SelectionFlags Abstract3DController::selectionMode()
    #      const
    ritual = 'ritual_ZNK20Abstract3DController13selectionModeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20Abstract3DController13selectionModeEv'
    return QAbstract3DGraph.SelectionFlags(self.uglySide.call(ritual))

  def shadowQuality(self) -> QAbstract3DGraph.ShadowQuality:
    """
    Calls Qt's 'QAbstract3DGraph::ShadowQuality
    Abstract3DController::shadowQuality() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#shadowQuality

    Returns
    -------

    QAbstract3DGraph.ShadowQuality
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QAbstract3DGraph.ShadowQuality(number)' gives.
    """
    #  QAbstract3DGraph::ShadowQuality Abstract3DController::shadowQuality()
    #      const
    ritual = 'ritual_ZNK20Abstract3DController13shadowQualityEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20Abstract3DController13shadowQualityEv'
    return QAbstract3DGraph.ShadowQuality(self.uglySide.call(ritual))

  def shadowsSupported(self) -> bool:
    """
    Calls Qt's 'bool Abstract3DController::shadowsSupported() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#shadowsSupported
    """
    #  bool Abstract3DController::shadowsSupported() const
    ritual = 'ritual_ZNK20Abstract3DController16shadowsSupportedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20Abstract3DController16shadowsSupportedEv'
    return self.uglySide.call(ritual)

  def optimizationHints(self) -> QAbstract3DGraph.OptimizationHints:
    """
    Calls Qt's 'QAbstract3DGraph::OptimizationHints
    Abstract3DController::optimizationHints() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#optimizationHints

    Returns
    -------

    QAbstract3DGraph.OptimizationHints
      The value standing for the combination Qt gave back.
    """
    #  QAbstract3DGraph::OptimizationHints
    #      Abstract3DController::optimizationHints() const
    return QAbstract3DGraph.OptimizationHints(self.uglySide.call(
        'ritual_ZNK20Abstract3DController17optimizationHintsEv',
    ))

  def isSlicingActive(self) -> bool:
    """
    Calls Qt's 'bool Abstract3DController::isSlicingActive() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#isSlicingActive
    """
    #  bool Abstract3DController::isSlicingActive() const
    return self.uglySide.call(
        'ritual_ZNK20Abstract3DController15isSlicingActiveEv',
    )

  def customItems(self) -> QList[QCustom3DItem]:
    """
    Calls Qt's 'QList<QCustom3DItem *> Abstract3DController::customItems()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#customItems

    Returns
    -------

    QList[QCustom3DItem]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QCustom3DItem *> Abstract3DController::customItems() const
    address = self.uglySide.call(
        'ritual_ZNK20Abstract3DController11customItemsEv',
    )
    from . import QCustom3DItem
    return QList[QCustom3DItem]._cuteOwning(address)

  def selectedLabelIndex(self) -> int:
    """
    Calls Qt's 'int Abstract3DController::selectedLabelIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#selectedLabelIndex
    """
    #  int Abstract3DController::selectedLabelIndex() const
    return self.uglySide.call(
        'ritual_ZNK20Abstract3DController18selectedLabelIndexEv',
    )

  def selectedAxis(self) -> Optional[QAbstract3DAxis]:
    """
    Calls Qt's 'QAbstract3DAxis *Abstract3DController::selectedAxis() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#selectedAxis

    Returns
    -------

    Optional[QAbstract3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstract3DAxis *Abstract3DController::selectedAxis() const
    address = self.uglySide.call(
        'ritual_ZNK20Abstract3DController12selectedAxisEv',
    )
    return QAbstract3DAxis._cuteAt(address)

  def selectedCustomItemIndex(self) -> int:
    """
    Calls Qt's 'int Abstract3DController::selectedCustomItemIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#selectedCustomItemIndex
    """
    #  int Abstract3DController::selectedCustomItemIndex() const
    return self.uglySide.call(
        'ritual_ZNK20Abstract3DController23selectedCustomItemIndexEv',
    )

  def selectedCustomItem(self) -> Optional[QCustom3DItem]:
    """
    Calls Qt's 'QCustom3DItem *Abstract3DController::selectedCustomItem()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#selectedCustomItem

    Returns
    -------

    Optional[QCustom3DItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCustom3DItem *Abstract3DController::selectedCustomItem() const
    address = self.uglySide.call(
        'ritual_ZNK20Abstract3DController18selectedCustomItemEv',
    )
    from . import QCustom3DItem
    return QCustom3DItem._cuteAt(address)

  def isOrthoProjection(self) -> bool:
    """
    Calls Qt's 'bool Abstract3DController::isOrthoProjection() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#isOrthoProjection
    """
    #  bool Abstract3DController::isOrthoProjection() const
    return self.uglySide.call(
        'ritual_ZNK20Abstract3DController17isOrthoProjectionEv',
    )

  def measureFps(self) -> bool:
    """
    Calls Qt's 'bool Abstract3DController::measureFps() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#measureFps
    """
    #  bool Abstract3DController::measureFps() const
    return self.uglySide.call(
        'ritual_ZNK20Abstract3DController10measureFpsEv',
    )

  def currentFps(self) -> float:
    """
    Calls Qt's 'qreal Abstract3DController::currentFps() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#currentFps
    """
    #  qreal Abstract3DController::currentFps() const
    return self.uglySide.call(
        'ritual_ZNK20Abstract3DController10currentFpsEv',
    )

  def selectedElement(self) -> QAbstract3DGraph.ElementType:
    """
    Calls Qt's 'QAbstract3DGraph::ElementType
    Abstract3DController::selectedElement() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#selectedElement

    Returns
    -------

    QAbstract3DGraph.ElementType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QAbstract3DGraph.ElementType(number)' gives.
    """
    #  QAbstract3DGraph::ElementType Abstract3DController::selectedElement()
    #      const
    return QAbstract3DGraph.ElementType(self.uglySide.call(
        'ritual_ZNK20Abstract3DController15selectedElementEv',
    ))

  def horizontalAspectRatio(self) -> float:
    """
    Calls Qt's 'qreal Abstract3DController::horizontalAspectRatio() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#horizontalAspectRatio
    """
    #  qreal Abstract3DController::horizontalAspectRatio() const
    return self.uglySide.call(
        'ritual_ZNK20Abstract3DController21horizontalAspectRatioEv',
    )

  def reflection(self) -> bool:
    """
    Calls Qt's 'bool Abstract3DController::reflection() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#reflection
    """
    #  bool Abstract3DController::reflection() const
    return self.uglySide.call(
        'ritual_ZNK20Abstract3DController10reflectionEv',
    )

  def reflectivity(self) -> float:
    """
    Calls Qt's 'qreal Abstract3DController::reflectivity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#reflectivity
    """
    #  qreal Abstract3DController::reflectivity() const
    return self.uglySide.call(
        'ritual_ZNK20Abstract3DController12reflectivityEv',
    )

  def isPolar(self) -> bool:
    """
    Calls Qt's 'bool Abstract3DController::isPolar() const'.

    Qt's own words: https://doc.qt.io/qt-6/abstract3dcontroller.html#isPolar
    """
    #  bool Abstract3DController::isPolar() const
    return self.uglySide.call('ritual_ZNK20Abstract3DController7isPolarEv')

  def radialLabelOffset(self) -> float:
    """
    Calls Qt's 'float Abstract3DController::radialLabelOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#radialLabelOffset
    """
    #  float Abstract3DController::radialLabelOffset() const
    return self.uglySide.call(
        'ritual_ZNK20Abstract3DController17radialLabelOffsetEv',
    )

  def locale(self) -> QLocale:
    """
    Calls Qt's 'QLocale Abstract3DController::locale() const'.

    Qt's own words: https://doc.qt.io/qt-6/abstract3dcontroller.html#locale

    Returns
    -------

    QLocale
      A new cute QLocale around the copy Qt gave back. Python owns it.
    """
    #  QLocale Abstract3DController::locale() const
    address = self.uglySide.call('ritual_ZNK20Abstract3DController6localeEv')
    from ..QtCore import QLocale
    return QLocale._cuteOwning(address)

  def queriedGraphPosition(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D Abstract3DController::queriedGraphPosition()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#queriedGraphPosition

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D Abstract3DController::queriedGraphPosition() const
    address = self.uglySide.call(
        'ritual_ZNK20Abstract3DController20queriedGraphPositionEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def margin(self) -> float:
    """
    Calls Qt's 'qreal Abstract3DController::margin() const'.

    Qt's own words: https://doc.qt.io/qt-6/abstract3dcontroller.html#margin
    """
    #  qreal Abstract3DController::margin() const
    return self.uglySide.call('ritual_ZNK20Abstract3DController6marginEv')

  def isOpenGLES(self) -> bool:
    """
    Calls Qt's 'bool Abstract3DController::isOpenGLES() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#isOpenGLES
    """
    #  bool Abstract3DController::isOpenGLES() const
    return self.uglySide.call(
        'ritual_ZNK20Abstract3DController10isOpenGLESEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_changeTracker.SET
  def _setM_changeTracker(self, value: Abstract3DChangeBitField) -> None:
    """
    Writes Qt's data member 'Abstract3DChangeBitField
    Abstract3DController::m_changeTracker'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import Abstract3DChangeBitField
    if not isinstance(value, Abstract3DChangeBitField):
      raise TypeException('m_changeTracker', value, Abstract3DChangeBitField)
    #  writes the data member Abstract3DChangeBitField
    #      Abstract3DController::m_changeTracker
    self.uglySide.call(
        'ritual_set_20Abstract3DController15m_changeTracker',
        self._valueOf(value),
    )

  @m_themeManager.SET
  def _setM_themeManager(self, value: ThemeManager) -> None:
    """
    Writes Qt's data member 'ThemeManager *
    Abstract3DController::m_themeManager'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import ThemeManager
    if not isinstance(value, (ThemeManager, NoneType)):
      raise TypeException('m_themeManager', value, ThemeManager, NoneType)
    #  writes the data member ThemeManager *
    #      Abstract3DController::m_themeManager
    self.uglySide.call(
        'ritual_set_20Abstract3DController14m_themeManager',
        self._addressOf(value),
    )

  @m_selectionMode.SET
  def _setM_selectionMode(
      self,
      value: QAbstract3DGraph.SelectionFlags,
  ) -> None:
    """
    Writes Qt's data member 'QAbstract3DGraph::SelectionFlags
    Abstract3DController::m_selectionMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstract3DGraph.SelectionFlags):
      raise TypeException(
          'm_selectionMode', value, QAbstract3DGraph.SelectionFlags)
    #  writes the data member QAbstract3DGraph::SelectionFlags
    #      Abstract3DController::m_selectionMode
    self.uglySide.call(
        'ritual_set_20Abstract3DController15m_selectionMode', value.value,
    )

  @m_shadowQuality.SET
  def _setM_shadowQuality(
      self,
      value: QAbstract3DGraph.ShadowQuality,
  ) -> None:
    """
    Writes Qt's data member 'QAbstract3DGraph::ShadowQuality
    Abstract3DController::m_shadowQuality'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstract3DGraph.ShadowQuality):
      raise TypeException(
          'm_shadowQuality', value, QAbstract3DGraph.ShadowQuality)
    #  writes the data member QAbstract3DGraph::ShadowQuality
    #      Abstract3DController::m_shadowQuality
    self.uglySide.call(
        'ritual_set_20Abstract3DController15m_shadowQuality', value.value,
    )

  @m_useOrthoProjection.SET
  def _setM_useOrthoProjection(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DController::m_useOrthoProjection'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_useOrthoProjection', value, bool)
    #  writes the data member bool Abstract3DController::m_useOrthoProjection
    self.uglySide.call(
        'ritual_set_20Abstract3DController20m_useOrthoProjection', value,
    )

  @m_aspectRatio.SET
  def _setM_aspectRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal Abstract3DController::m_aspectRatio'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_aspectRatio', value, int, float)
    #  writes the data member qreal Abstract3DController::m_aspectRatio
    self.uglySide.call(
        'ritual_set_20Abstract3DController13m_aspectRatio', value,
    )

  @m_horizontalAspectRatio.SET
  def _setM_horizontalAspectRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    Abstract3DController::m_horizontalAspectRatio'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_horizontalAspectRatio', value, int, float)
    #  writes the data member qreal
    #      Abstract3DController::m_horizontalAspectRatio
    self.uglySide.call(
        'ritual_set_20Abstract3DController23m_horizontalAspectRatio', value,
    )

  @m_optimizationHints.SET
  def _setM_optimizationHints(
      self,
      value: QAbstract3DGraph.OptimizationHints,
  ) -> None:
    """
    Writes Qt's data member 'QAbstract3DGraph::OptimizationHints
    Abstract3DController::m_optimizationHints'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstract3DGraph.OptimizationHints):
      raise TypeException(
          'm_optimizationHints', value, QAbstract3DGraph.OptimizationHints)
    #  writes the data member QAbstract3DGraph::OptimizationHints
    #      Abstract3DController::m_optimizationHints
    self.uglySide.call(
        'ritual_set_20Abstract3DController19m_optimizationHints',
        value.value,
    )

  @m_reflectionEnabled.SET
  def _setM_reflectionEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Abstract3DController::m_reflectionEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_reflectionEnabled', value, bool)
    #  writes the data member bool Abstract3DController::m_reflectionEnabled
    self.uglySide.call(
        'ritual_set_20Abstract3DController19m_reflectionEnabled', value,
    )

  @m_reflectivity.SET
  def _setM_reflectivity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal Abstract3DController::m_reflectivity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_reflectivity', value, int, float)
    #  writes the data member qreal Abstract3DController::m_reflectivity
    self.uglySide.call(
        'ritual_set_20Abstract3DController14m_reflectivity', value,
    )

  @m_locale.SET
  def _setM_locale(self, value: QLocale) -> None:
    """
    Writes Qt's data member 'QLocale Abstract3DController::m_locale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QLocale
    if not isinstance(value, QLocale):
      raise TypeException('m_locale', value, QLocale)
    #  writes the data member QLocale Abstract3DController::m_locale
    self.uglySide.call(
        'ritual_set_20Abstract3DController8m_locale', self._valueOf(value),
    )

  @m_queriedGraphPosition.SET
  def _setM_queriedGraphPosition(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Abstract3DController::m_queriedGraphPosition'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_queriedGraphPosition', value, QVector3D)
    #  writes the data member QVector3D
    #      Abstract3DController::m_queriedGraphPosition
    self.uglySide.call(
        'ritual_set_20Abstract3DController22m_queriedGraphPosition',
        self._valueOf(value),
    )

  @m_scene.SET
  def _setM_scene(self, value: Q3DScene) -> None:
    """
    Writes Qt's data member 'Q3DScene * Abstract3DController::m_scene'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import Q3DScene
    if not isinstance(value, (Q3DScene, NoneType)):
      raise TypeException('m_scene', value, Q3DScene, NoneType)
    #  writes the data member Q3DScene * Abstract3DController::m_scene
    self.uglySide.call(
        'ritual_set_20Abstract3DController7m_scene', self._addressOf(value),
    )

  @m_inputHandlers.SET
  def _setM_inputHandlers(
      self,
      value: QList[QAbstract3DInputHandler],
  ) -> None:
    """
    Writes Qt's data member 'QList<QAbstract3DInputHandler *>
    Abstract3DController::m_inputHandlers'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QAbstract3DInputHandler](value)
    if not isinstance(value, QList[QAbstract3DInputHandler]):
      raise TypeException(
          'm_inputHandlers', value, QList[QAbstract3DInputHandler])
    #  writes the data member QList<QAbstract3DInputHandler *>
    #      Abstract3DController::m_inputHandlers
    self.uglySide.call(
        'ritual_set_20Abstract3DController15m_inputHandlers',
        self._valueOf(value),
    )

  @m_activeInputHandler.SET
  def _setM_activeInputHandler(self, value: QAbstract3DInputHandler) -> None:
    """
    Writes Qt's data member 'QAbstract3DInputHandler *
    Abstract3DController::m_activeInputHandler'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QAbstract3DInputHandler, NoneType)):
      raise TypeException(
          'm_activeInputHandler', value, QAbstract3DInputHandler, NoneType)
    #  writes the data member QAbstract3DInputHandler *
    #      Abstract3DController::m_activeInputHandler
    self.uglySide.call(
        'ritual_set_20Abstract3DController20m_activeInputHandler',
        self._addressOf(value),
    )

  @m_axisX.SET
  def _setM_axisX(self, value: QAbstract3DAxis) -> None:
    """
    Writes Qt's data member 'QAbstract3DAxis *
    Abstract3DController::m_axisX'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QAbstract3DAxis, NoneType)):
      raise TypeException('m_axisX', value, QAbstract3DAxis, NoneType)
    #  writes the data member QAbstract3DAxis * Abstract3DController::m_axisX
    self.uglySide.call(
        'ritual_set_20Abstract3DController7m_axisX', self._addressOf(value),
    )

  @m_axisY.SET
  def _setM_axisY(self, value: QAbstract3DAxis) -> None:
    """
    Writes Qt's data member 'QAbstract3DAxis *
    Abstract3DController::m_axisY'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QAbstract3DAxis, NoneType)):
      raise TypeException('m_axisY', value, QAbstract3DAxis, NoneType)
    #  writes the data member QAbstract3DAxis * Abstract3DController::m_axisY
    self.uglySide.call(
        'ritual_set_20Abstract3DController7m_axisY', self._addressOf(value),
    )

  @m_axisZ.SET
  def _setM_axisZ(self, value: QAbstract3DAxis) -> None:
    """
    Writes Qt's data member 'QAbstract3DAxis *
    Abstract3DController::m_axisZ'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QAbstract3DAxis, NoneType)):
      raise TypeException('m_axisZ', value, QAbstract3DAxis, NoneType)
    #  writes the data member QAbstract3DAxis * Abstract3DController::m_axisZ
    self.uglySide.call(
        'ritual_set_20Abstract3DController7m_axisZ', self._addressOf(value),
    )

  @m_axes.SET
  def _setM_axes(self, value: QList[QAbstract3DAxis]) -> None:
    """
    Writes Qt's data member 'QList<QAbstract3DAxis *>
    Abstract3DController::m_axes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QAbstract3DAxis](value)
    if not isinstance(value, QList[QAbstract3DAxis]):
      raise TypeException('m_axes', value, QList[QAbstract3DAxis])
    #  writes the data member QList<QAbstract3DAxis *>
    #      Abstract3DController::m_axes
    self.uglySide.call(
        'ritual_set_20Abstract3DController6m_axes', self._valueOf(value),
    )

  @m_renderer.SET
  def _setM_renderer(self, value: Abstract3DRenderer) -> None:
    """
    Writes Qt's data member 'Abstract3DRenderer *
    Abstract3DController::m_renderer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import Abstract3DRenderer
    if not isinstance(value, (Abstract3DRenderer, NoneType)):
      raise TypeException('m_renderer', value, Abstract3DRenderer, NoneType)
    #  writes the data member Abstract3DRenderer *
    #      Abstract3DController::m_renderer
    self.uglySide.call(
        'ritual_set_20Abstract3DController10m_renderer',
        self._addressOf(value),
    )

  @m_isDataDirty.SET
  def _setM_isDataDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Abstract3DController::m_isDataDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isDataDirty', value, bool)
    #  writes the data member bool Abstract3DController::m_isDataDirty
    self.uglySide.call(
        'ritual_set_20Abstract3DController13m_isDataDirty', value,
    )

  @m_isCustomDataDirty.SET
  def _setM_isCustomDataDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Abstract3DController::m_isCustomDataDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isCustomDataDirty', value, bool)
    #  writes the data member bool Abstract3DController::m_isCustomDataDirty
    self.uglySide.call(
        'ritual_set_20Abstract3DController19m_isCustomDataDirty', value,
    )

  @m_isCustomItemDirty.SET
  def _setM_isCustomItemDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Abstract3DController::m_isCustomItemDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isCustomItemDirty', value, bool)
    #  writes the data member bool Abstract3DController::m_isCustomItemDirty
    self.uglySide.call(
        'ritual_set_20Abstract3DController19m_isCustomItemDirty', value,
    )

  @m_isSeriesVisualsDirty.SET
  def _setM_isSeriesVisualsDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DController::m_isSeriesVisualsDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isSeriesVisualsDirty', value, bool)
    #  writes the data member bool
    #      Abstract3DController::m_isSeriesVisualsDirty
    self.uglySide.call(
        'ritual_set_20Abstract3DController22m_isSeriesVisualsDirty', value,
    )

  @m_renderPending.SET
  def _setM_renderPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Abstract3DController::m_renderPending'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_renderPending', value, bool)
    #  writes the data member bool Abstract3DController::m_renderPending
    self.uglySide.call(
        'ritual_set_20Abstract3DController15m_renderPending', value,
    )

  @m_isPolar.SET
  def _setM_isPolar(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Abstract3DController::m_isPolar'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isPolar', value, bool)
    #  writes the data member bool Abstract3DController::m_isPolar
    self.uglySide.call('ritual_set_20Abstract3DController9m_isPolar', value)

  @m_radialLabelOffset.SET
  def _setM_radialLabelOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Abstract3DController::m_radialLabelOffset'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_radialLabelOffset', value, int, float)
    #  writes the data member float Abstract3DController::m_radialLabelOffset
    self.uglySide.call(
        'ritual_set_20Abstract3DController19m_radialLabelOffset', value,
    )

  @m_seriesList.SET
  def _setM_seriesList(self, value: QList[QAbstract3DSeries]) -> None:
    """
    Writes Qt's data member 'QList<QAbstract3DSeries *>
    Abstract3DController::m_seriesList'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QAbstract3DSeries
    if isinstance(value, (list, tuple)):
      value = QList[QAbstract3DSeries](value)
    if not isinstance(value, QList[QAbstract3DSeries]):
      raise TypeException('m_seriesList', value, QList[QAbstract3DSeries])
    #  writes the data member QList<QAbstract3DSeries *>
    #      Abstract3DController::m_seriesList
    self.uglySide.call(
        'ritual_set_20Abstract3DController12m_seriesList',
        self._valueOf(value),
    )

  @m_measureFps.SET
  def _setM_measureFps(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Abstract3DController::m_measureFps'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_measureFps', value, bool)
    #  writes the data member bool Abstract3DController::m_measureFps
    self.uglySide.call(
        'ritual_set_20Abstract3DController12m_measureFps', value,
    )

  @m_frameTimer.SET
  def _setM_frameTimer(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer
    Abstract3DController::m_frameTimer'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('m_frameTimer', value, QElapsedTimer)
    #  writes the data member QElapsedTimer
    #      Abstract3DController::m_frameTimer
    self.uglySide.call(
        'ritual_set_20Abstract3DController12m_frameTimer',
        self._valueOf(value),
    )

  @m_numFrames.SET
  def _setM_numFrames(self, value: int) -> None:
    """
    Writes Qt's data member 'int Abstract3DController::m_numFrames'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_numFrames', value, int)
    #  writes the data member int Abstract3DController::m_numFrames
    self.uglySide.call(
        'ritual_set_20Abstract3DController11m_numFrames', value,
    )

  @m_currentFps.SET
  def _setM_currentFps(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal Abstract3DController::m_currentFps'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_currentFps', value, int, float)
    #  writes the data member qreal Abstract3DController::m_currentFps
    self.uglySide.call(
        'ritual_set_20Abstract3DController12m_currentFps', value,
    )

  @m_changedSeriesList.SET
  def _setM_changedSeriesList(self, value: QList[QAbstract3DSeries]) -> None:
    """
    Writes Qt's data member 'QList<QAbstract3DSeries *>
    Abstract3DController::m_changedSeriesList'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QAbstract3DSeries
    if isinstance(value, (list, tuple)):
      value = QList[QAbstract3DSeries](value)
    if not isinstance(value, QList[QAbstract3DSeries]):
      raise TypeException(
          'm_changedSeriesList', value, QList[QAbstract3DSeries])
    #  writes the data member QList<QAbstract3DSeries *>
    #      Abstract3DController::m_changedSeriesList
    self.uglySide.call(
        'ritual_set_20Abstract3DController19m_changedSeriesList',
        self._valueOf(value),
    )

  @m_customItems.SET
  def _setM_customItems(self, value: QList[QCustom3DItem]) -> None:
    """
    Writes Qt's data member 'QList<QCustom3DItem *>
    Abstract3DController::m_customItems'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QCustom3DItem
    if isinstance(value, (list, tuple)):
      value = QList[QCustom3DItem](value)
    if not isinstance(value, QList[QCustom3DItem]):
      raise TypeException('m_customItems', value, QList[QCustom3DItem])
    #  writes the data member QList<QCustom3DItem *>
    #      Abstract3DController::m_customItems
    self.uglySide.call(
        'ritual_set_20Abstract3DController13m_customItems',
        self._valueOf(value),
    )

  @m_clickedType.SET
  def _setM_clickedType(self, value: QAbstract3DGraph.ElementType) -> None:
    """
    Writes Qt's data member 'QAbstract3DGraph::ElementType
    Abstract3DController::m_clickedType'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstract3DGraph.ElementType):
      raise TypeException(
          'm_clickedType', value, QAbstract3DGraph.ElementType)
    #  writes the data member QAbstract3DGraph::ElementType
    #      Abstract3DController::m_clickedType
    self.uglySide.call(
        'ritual_set_20Abstract3DController13m_clickedType', value.value,
    )

  @m_selectedLabelIndex.SET
  def _setM_selectedLabelIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int Abstract3DController::m_selectedLabelIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_selectedLabelIndex', value, int)
    #  writes the data member int Abstract3DController::m_selectedLabelIndex
    self.uglySide.call(
        'ritual_set_20Abstract3DController20m_selectedLabelIndex', value,
    )

  @m_selectedCustomItemIndex.SET
  def _setM_selectedCustomItemIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Abstract3DController::m_selectedCustomItemIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_selectedCustomItemIndex', value, int)
    #  writes the data member int
    #      Abstract3DController::m_selectedCustomItemIndex
    self.uglySide.call(
        'ritual_set_20Abstract3DController25m_selectedCustomItemIndex',
        value,
    )

  @m_margin.SET
  def _setM_margin(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal Abstract3DController::m_margin'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_margin', value, int, float)
    #  writes the data member qreal Abstract3DController::m_margin
    self.uglySide.call('ritual_set_20Abstract3DController8m_margin', value)

  @m_qml.SET
  def _setM_qml(self, value: AbstractDeclarativeInterface) -> None:
    """
    Writes Qt's data member 'AbstractDeclarativeInterface *
    Abstract3DController::m_qml'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import AbstractDeclarativeInterface
    if not isinstance(value, (AbstractDeclarativeInterface, NoneType)):
      raise TypeException(
          'm_qml', value, AbstractDeclarativeInterface, NoneType)
    #  writes the data member AbstractDeclarativeInterface *
    #      Abstract3DController::m_qml
    self.uglySide.call(
        'ritual_set_20Abstract3DController5m_qml', self._addressOf(value),
    )

  @overload(Abstract3DRenderer)
  @overload(NoneType)
  def setRenderer(self, renderer: Optional[Abstract3DRenderer]) -> None:
    """
    Calls Qt's 'void Abstract3DController::setRenderer(Abstract3DRenderer
    *renderer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#setRenderer

    Parameters
    ----------

    renderer : Optional[Abstract3DRenderer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::setRenderer(Abstract3DRenderer *renderer)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController11setRendererEP18Abstract3DRenderer',
        self._addressOf(renderer),
    )

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def setAxisX(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void Abstract3DController::setAxisX(QAbstract3DAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/abstract3dcontroller.html#setAxisX

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::setAxisX(QAbstract3DAxis *axis)
    ritual = 'ritual_ZN20Abstract3DController8setAxisXEP15QAbstract3DAxis'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController8setAxisXEP15QAbstract3DAxis')
    self.uglySide.call(ritual, self._addressOf(axis))

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def setAxisY(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void Abstract3DController::setAxisY(QAbstract3DAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/abstract3dcontroller.html#setAxisY

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::setAxisY(QAbstract3DAxis *axis)
    ritual = 'ritual_ZN20Abstract3DController8setAxisYEP15QAbstract3DAxis'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController8setAxisYEP15QAbstract3DAxis')
    self.uglySide.call(ritual, self._addressOf(axis))

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def setAxisZ(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void Abstract3DController::setAxisZ(QAbstract3DAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/abstract3dcontroller.html#setAxisZ

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::setAxisZ(QAbstract3DAxis *axis)
    ritual = 'ritual_ZN20Abstract3DController8setAxisZEP15QAbstract3DAxis'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController8setAxisZEP15QAbstract3DAxis')
    self.uglySide.call(ritual, self._addressOf(axis))

  @overload(QAbstract3DInputHandler)
  @overload(NoneType)
  def setActiveInputHandler(
      self,
      inputHandler: Optional[QAbstract3DInputHandler],
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::setActiveInputHandler(QAbstract3DInputHandler
    *inputHandler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#setActiveInputHandler

    Parameters
    ----------

    inputHandler : Optional[QAbstract3DInputHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::setActiveInputHandler(
    #      QAbstract3DInputHandler *inputHandler)
    ritual = (
        'ritual_ZN20Abstract3DController21setActiveInputHandlerEP23QAbstrac'
        't3DInputHandler')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController21setActiveInputHandlerEP23QA'
          'bstract3DInputHandler')
    self.uglySide.call(ritual, self._addressOf(inputHandler))

  @overload(Q3DTheme)
  @overload(NoneType)
  @overload(Q3DTheme, bool)
  @overload(NoneType, bool)
  def setActiveTheme(
      self,
      theme: Optional[Q3DTheme],
      force: bool = True,
  ) -> None:
    """
    Calls Qt's 'void Abstract3DController::setActiveTheme(Q3DTheme *theme,
    bool force)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#setActiveTheme

    Parameters
    ----------

    theme : Optional[Q3DTheme]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    force : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void Abstract3DController::setActiveTheme(Q3DTheme *theme, bool force)
    ritual = 'ritual_ZN20Abstract3DController14setActiveThemeEP8Q3DThemeb'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController14setActiveThemeEP8Q3DThemeb')
    self.uglySide.call(ritual, self._addressOf(theme), force)

  @overload(QAbstract3DGraph.SelectionFlags)
  def setSelectionMode(self, mode: QAbstract3DGraph.SelectionFlags) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::setSelectionMode(QAbstract3DGraph::SelectionFlags
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#setSelectionMode

    Parameters
    ----------

    mode : QAbstract3DGraph.SelectionFlags
      Passed on as its number.
    """
    #  void Abstract3DController::setSelectionMode(QAbstract3DGraph::
    #      SelectionFlags mode)
    ritual = (
        'ritual_ZN20Abstract3DController16setSelectionModeE6QFlagsIN16QAbst'
        'ract3DGraph13SelectionFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController16setSelectionModeE6QFlagsIN1'
          '6QAbstract3DGraph13SelectionFlagEE')
    self.uglySide.call(ritual, mode.value)

  @overload(QAbstract3DGraph.ShadowQuality)
  def setShadowQuality(
      self,
      quality: QAbstract3DGraph.ShadowQuality,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::setShadowQuality(QAbstract3DGraph::ShadowQuality
    quality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#setShadowQuality

    Parameters
    ----------

    quality : QAbstract3DGraph.ShadowQuality
      Passed on as its number.
    """
    #  void Abstract3DController::setShadowQuality(QAbstract3DGraph::
    #      ShadowQuality quality)
    ritual = (
        'ritual_ZN20Abstract3DController16setShadowQualityEN16QAbstract3DGr'
        'aph13ShadowQualityE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController16setShadowQualityEN16QAbstra'
          'ct3DGraph13ShadowQualityE')
    self.uglySide.call(ritual, quality.value)

  @overload(QAbstract3DGraph.OptimizationHints)
  def setOptimizationHints(
      self,
      hints: QAbstract3DGraph.OptimizationHints,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::setOptimizationHints(QAbstract3DGraph::
    OptimizationHints hints)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#setOptimizationHints

    Parameters
    ----------

    hints : QAbstract3DGraph.OptimizationHints
      Passed on as its number.
    """
    #  void Abstract3DController::setOptimizationHints(QAbstract3DGraph::
    #      OptimizationHints hints)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController20setOptimizationHintsE6QFlagsIN16Q'
        'Abstract3DGraph16OptimizationHintEE',
        hints.value,
    )

  @overload(bool)
  def setSlicingActive(self, isSlicing: bool) -> None:
    """
    Calls Qt's 'void Abstract3DController::setSlicingActive(bool isSlicing)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#setSlicingActive

    Parameters
    ----------

    isSlicing : bool
      Passed on as it is.
    """
    #  void Abstract3DController::setSlicingActive(bool isSlicing)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController16setSlicingActiveEb', isSlicing,
    )

  @overload(bool)
  def setOrthoProjection(self, enable: bool) -> None:
    """
    Calls Qt's 'void Abstract3DController::setOrthoProjection(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#setOrthoProjection

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void Abstract3DController::setOrthoProjection(bool enable)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController18setOrthoProjectionEb', enable,
    )

  @overload(bool)
  def setMeasureFps(self, enable: bool) -> None:
    """
    Calls Qt's 'void Abstract3DController::setMeasureFps(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#setMeasureFps

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void Abstract3DController::setMeasureFps(bool enable)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController13setMeasureFpsEb', enable,
    )

  @overload(float)
  def setAspectRatio(self, ratio: float) -> None:
    """
    Calls Qt's 'void Abstract3DController::setAspectRatio(qreal ratio)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#setAspectRatio

    Parameters
    ----------

    ratio : float
      Passed on as it is.
    """
    #  void Abstract3DController::setAspectRatio(qreal ratio)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController14setAspectRatioEd', ratio,
    )

  @overload(float)
  def setHorizontalAspectRatio(self, ratio: float) -> None:
    """
    Calls Qt's 'void Abstract3DController::setHorizontalAspectRatio(qreal
    ratio)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#setHorizontalAspectRatio

    Parameters
    ----------

    ratio : float
      Passed on as it is.
    """
    #  void Abstract3DController::setHorizontalAspectRatio(qreal ratio)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController24setHorizontalAspectRatioEd', ratio,
    )

  @overload(bool)
  def setReflection(self, enable: bool) -> None:
    """
    Calls Qt's 'void Abstract3DController::setReflection(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#setReflection

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void Abstract3DController::setReflection(bool enable)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController13setReflectionEb', enable,
    )

  @overload(float)
  def setReflectivity(self, reflectivity: float) -> None:
    """
    Calls Qt's 'void Abstract3DController::setReflectivity(qreal
    reflectivity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#setReflectivity

    Parameters
    ----------

    reflectivity : float
      Passed on as it is.
    """
    #  void Abstract3DController::setReflectivity(qreal reflectivity)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController15setReflectivityEd', reflectivity,
    )

  @overload(bool)
  def setPolar(self, enable: bool) -> None:
    """
    Calls Qt's 'void Abstract3DController::setPolar(bool enable)'.

    Qt's own words: https://doc.qt.io/qt-6/abstract3dcontroller.html#setPolar

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void Abstract3DController::setPolar(bool enable)
    self.uglySide.call('ritual_ZN20Abstract3DController8setPolarEb', enable)

  @overload(float)
  def setRadialLabelOffset(self, offset: float) -> None:
    """
    Calls Qt's 'void Abstract3DController::setRadialLabelOffset(float
    offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#setRadialLabelOffset

    Parameters
    ----------

    offset : float
      Passed on as it is.
    """
    #  void Abstract3DController::setRadialLabelOffset(float offset)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController20setRadialLabelOffsetEf', offset,
    )

  @overload(QLocale)
  def setLocale(self, locale: QLocale) -> None:
    """
    Calls Qt's 'void Abstract3DController::setLocale(const QLocale &locale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#setLocale

    Parameters
    ----------

    locale : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.
    """
    #  void Abstract3DController::setLocale(const QLocale &locale)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController9setLocaleERK7QLocale',
        self._valueOf(locale),
    )

  @overload(float)
  def setMargin(self, margin: float) -> None:
    """
    Calls Qt's 'void Abstract3DController::setMargin(qreal margin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#setMargin

    Parameters
    ----------

    margin : float
      Passed on as it is.
    """
    #  void Abstract3DController::setMargin(qreal margin)
    self.uglySide.call('ritual_ZN20Abstract3DController9setMarginEd', margin)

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
    Abstract3DController::setAxisHelper(QAbstract3DAxis::AxisOrientation
    orientation, QAbstract3DAxis *axis, QAbstract3DAxis **axisPtr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#setAxisHelper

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
    #  void Abstract3DController::setAxisHelper(QAbstract3DAxis::
    #      AxisOrientation orientation, QAbstract3DAxis *axis,
    #      QAbstract3DAxis **axisPtr)
    axisPtr = self._memoryOf(axisPtr, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController13setAxisHelperEN15QAbstract3DAxis1'
        '5AxisOrientationEPS0_PS2_',
        orientation.value, self._addressOf(axis), axisPtr[0],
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

  @overload(QRect, Q3DScene)
  @overload(QRect, NoneType)
  @overload(QRect, Q3DScene, QObject)
  @overload(QRect, Q3DScene, NoneType)
  @overload(QRect, NoneType, QObject)
  @overload(QRect, NoneType, NoneType)
  def __init__(
      self,
      initialViewport: QRect,
      scene: Optional[Q3DScene],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Abstract3DController::Abstract3DController(QRect initialViewport,
    Q3DScene *scene, QObject *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#Abstract3DController

    Parameters
    ----------

    initialViewport : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    scene : Optional[Q3DScene]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Abstract3DController::Abstract3DController(QRect initialViewport,
    #      Q3DScene *scene, QObject *parent)
    self._noteCreation(Abstract3DController, lambda: Rituals.callFrom(
        'QtDataVisualization',
        'ritual_ZN20Abstract3DControllerC1E5QRectP8Q3DSceneP7QObject',
        self._valueOf(initialViewport), self._addressOf(scene),
        self._addressOf(parent, 'QObject'),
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

  def isInitialized(self) -> bool:
    """
    Calls Qt's 'bool Abstract3DController::isInitialized()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#isInitialized
    """
    #  bool Abstract3DController::isInitialized()
    return self.uglySide.call(
        'ritual_ZN20Abstract3DController13isInitializedEv',
    )

  def synchDataToRenderer(self) -> None:
    """
    Calls Qt's 'void Abstract3DController::synchDataToRenderer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#synchDataToRenderer
    """
    #  void Abstract3DController::synchDataToRenderer()
    ritual = 'ritual_ZN20Abstract3DController19synchDataToRendererEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20Abstract3DController19synchDataToRendererEv'
    self.uglySide.call(ritual)

  @overload()
  @overload(int)
  def render(self, defaultFboHandle: int = 0) -> None:
    """
    Calls Qt's 'void Abstract3DController::render(const GLuint
    defaultFboHandle)'.

    Qt's own words: https://doc.qt.io/qt-6/abstract3dcontroller.html#render

    Parameters
    ----------

    defaultFboHandle : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void Abstract3DController::render(const GLuint defaultFboHandle)
    ritual = 'ritual_ZN20Abstract3DController6renderEj'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20Abstract3DController6renderEj'
    self.uglySide.call(ritual, defaultFboHandle)

  @abstract
  def initializeOpenGL(self) -> None:
    """
    Qt's 'void Abstract3DController::initializeOpenGL()', an abstract method:
    a class built on Abstract3DController writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#initializeOpenGL
    """

  @overload(QAbstract3DSeries)
  @overload(NoneType)
  def addSeries(self, series: Optional[QAbstract3DSeries]) -> None:
    """
    Calls Qt's 'void Abstract3DController::addSeries(QAbstract3DSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#addSeries

    Parameters
    ----------

    series : Optional[QAbstract3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::addSeries(QAbstract3DSeries *series)
    ritual = 'ritual_ZN20Abstract3DController9addSeriesEP17QAbstract3DSeries'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController9addSeriesEP17QAbstract3DSeri'
          'es')
    self.uglySide.call(ritual, self._addressOf(series))

  @overload(int, QAbstract3DSeries)
  @overload(int, NoneType)
  def insertSeries(
      self,
      index: int,
      series: Optional[QAbstract3DSeries],
  ) -> None:
    """
    Calls Qt's 'void Abstract3DController::insertSeries(int index,
    QAbstract3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#insertSeries

    Parameters
    ----------

    index : int
      Passed on as it is.

    series : Optional[QAbstract3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::insertSeries(int index, QAbstract3DSeries
    #      *series)
    ritual = (
        'ritual_ZN20Abstract3DController12insertSeriesEiP17QAbstract3DSerie'
        's')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController12insertSeriesEiP17QAbstract3'
          'DSeries')
    self.uglySide.call(ritual, index, self._addressOf(series))

  @overload(QAbstract3DSeries)
  @overload(NoneType)
  def removeSeries(self, series: Optional[QAbstract3DSeries]) -> None:
    """
    Calls Qt's 'void Abstract3DController::removeSeries(QAbstract3DSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#removeSeries

    Parameters
    ----------

    series : Optional[QAbstract3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::removeSeries(QAbstract3DSeries *series)
    ritual = (
        'ritual_ZN20Abstract3DController12removeSeriesEP17QAbstract3DSeries')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController12removeSeriesEP17QAbstract3D'
          'Series')
    self.uglySide.call(ritual, self._addressOf(series))

  @overload(QAbstract3DSeries)
  @overload(NoneType)
  def hasSeries(self, series: Optional[QAbstract3DSeries]) -> bool:
    """
    Calls Qt's 'bool Abstract3DController::hasSeries(QAbstract3DSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#hasSeries

    Parameters
    ----------

    series : Optional[QAbstract3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool Abstract3DController::hasSeries(QAbstract3DSeries *series)
    ritual = 'ritual_ZN20Abstract3DController9hasSeriesEP17QAbstract3DSeries'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController9hasSeriesEP17QAbstract3DSeri'
          'es')
    return self.uglySide.call(ritual, self._addressOf(series))

  def seriesList(self) -> QList[QAbstract3DSeries]:
    """
    Calls Qt's 'QList<QAbstract3DSeries *>
    Abstract3DController::seriesList()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#seriesList

    Returns
    -------

    QList[QAbstract3DSeries]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QAbstract3DSeries *> Abstract3DController::seriesList()
    address = self.uglySide.call(
        'ritual_ZN20Abstract3DController10seriesListEv',
    )
    from . import QAbstract3DSeries
    return QList[QAbstract3DSeries]._cuteOwning(address)

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def addAxis(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void Abstract3DController::addAxis(QAbstract3DAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/abstract3dcontroller.html#addAxis

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::addAxis(QAbstract3DAxis *axis)
    ritual = 'ritual_ZN20Abstract3DController7addAxisEP15QAbstract3DAxis'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController7addAxisEP15QAbstract3DAxis')
    self.uglySide.call(ritual, self._addressOf(axis))

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def releaseAxis(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void Abstract3DController::releaseAxis(QAbstract3DAxis
    *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#releaseAxis

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::releaseAxis(QAbstract3DAxis *axis)
    ritual = (
        'ritual_ZN20Abstract3DController11releaseAxisEP15QAbstract3DAxis')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController11releaseAxisEP15QAbstract3DA'
          'xis')
    self.uglySide.call(ritual, self._addressOf(axis))

  @overload(QAbstract3DInputHandler)
  @overload(NoneType)
  def addInputHandler(
      self,
      inputHandler: Optional[QAbstract3DInputHandler],
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::addInputHandler(QAbstract3DInputHandler
    *inputHandler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#addInputHandler

    Parameters
    ----------

    inputHandler : Optional[QAbstract3DInputHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::addInputHandler(QAbstract3DInputHandler
    #      *inputHandler)
    ritual = (
        'ritual_ZN20Abstract3DController15addInputHandlerEP23QAbstract3DInp'
        'utHandler')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController15addInputHandlerEP23QAbstrac'
          't3DInputHandler')
    self.uglySide.call(ritual, self._addressOf(inputHandler))

  @overload(QAbstract3DInputHandler)
  @overload(NoneType)
  def releaseInputHandler(
      self,
      inputHandler: Optional[QAbstract3DInputHandler],
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::releaseInputHandler(QAbstract3DInputHandler
    *inputHandler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#releaseInputHandler

    Parameters
    ----------

    inputHandler : Optional[QAbstract3DInputHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::releaseInputHandler(QAbstract3DInputHandler
    #      *inputHandler)
    ritual = (
        'ritual_ZN20Abstract3DController19releaseInputHandlerEP23QAbstract3'
        'DInputHandler')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController19releaseInputHandlerEP23QAbs'
          'tract3DInputHandler')
    self.uglySide.call(ritual, self._addressOf(inputHandler))

  def activeInputHandler(self) -> Optional[QAbstract3DInputHandler]:
    """
    Calls Qt's 'QAbstract3DInputHandler
    *Abstract3DController::activeInputHandler()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#activeInputHandler

    Returns
    -------

    Optional[QAbstract3DInputHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstract3DInputHandler *Abstract3DController::activeInputHandler()
    ritual = 'ritual_ZN20Abstract3DController18activeInputHandlerEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20Abstract3DController18activeInputHandlerEv'
    address = self.uglySide.call(ritual)
    return QAbstract3DInputHandler._cuteAt(address)

  @overload(Q3DTheme)
  @overload(NoneType)
  def addTheme(self, theme: Optional[Q3DTheme]) -> None:
    """
    Calls Qt's 'void Abstract3DController::addTheme(Q3DTheme *theme)'.

    Qt's own words: https://doc.qt.io/qt-6/abstract3dcontroller.html#addTheme

    Parameters
    ----------

    theme : Optional[Q3DTheme]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::addTheme(Q3DTheme *theme)
    ritual = 'ritual_ZN20Abstract3DController8addThemeEP8Q3DTheme'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20Abstract3DController8addThemeEP8Q3DTheme'
    self.uglySide.call(ritual, self._addressOf(theme))

  @overload(Q3DTheme)
  @overload(NoneType)
  def releaseTheme(self, theme: Optional[Q3DTheme]) -> None:
    """
    Calls Qt's 'void Abstract3DController::releaseTheme(Q3DTheme *theme)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#releaseTheme

    Parameters
    ----------

    theme : Optional[Q3DTheme]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::releaseTheme(Q3DTheme *theme)
    ritual = 'ritual_ZN20Abstract3DController12releaseThemeEP8Q3DTheme'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20Abstract3DController12releaseThemeEP8Q3DTheme'
    self.uglySide.call(ritual, self._addressOf(theme))

  @overload(QAbstract3DGraph.ShadowQuality)
  def doSetShadowQuality(
      self,
      quality: QAbstract3DGraph.ShadowQuality,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::doSetShadowQuality(QAbstract3DGraph::ShadowQuality
    quality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#doSetShadowQuality

    Parameters
    ----------

    quality : QAbstract3DGraph.ShadowQuality
      Passed on as its number.
    """
    #  void Abstract3DController::doSetShadowQuality(QAbstract3DGraph::
    #      ShadowQuality quality)
    ritual = (
        'ritual_ZN20Abstract3DController18doSetShadowQualityEN16QAbstract3D'
        'Graph13ShadowQualityE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController18doSetShadowQualityEN16QAbst'
          'ract3DGraph13ShadowQualityE')
    self.uglySide.call(ritual, quality.value)

  def scene(self) -> Optional[Q3DScene]:
    """
    Calls Qt's 'Q3DScene *Abstract3DController::scene()'.

    Qt's own words: https://doc.qt.io/qt-6/abstract3dcontroller.html#scene

    Returns
    -------

    Optional[Q3DScene]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Q3DScene *Abstract3DController::scene()
    address = self.uglySide.call('ritual_ZN20Abstract3DController5sceneEv')
    from . import Q3DScene
    return Q3DScene._cuteAt(address)

  def markDataDirty(self) -> None:
    """
    Calls Qt's 'void Abstract3DController::markDataDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#markDataDirty
    """
    #  void Abstract3DController::markDataDirty()
    self.uglySide.call('ritual_ZN20Abstract3DController13markDataDirtyEv')

  def markSeriesVisualsDirty(self) -> None:
    """
    Calls Qt's 'void Abstract3DController::markSeriesVisualsDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#markSeriesVisualsDirty
    """
    #  void Abstract3DController::markSeriesVisualsDirty()
    self.uglySide.call(
        'ritual_ZN20Abstract3DController22markSeriesVisualsDirtyEv',
    )

  @overload(QOpenGLFramebufferObject)
  @overload(NoneType)
  def requestRender(self, fbo: Optional[QOpenGLFramebufferObject]) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::requestRender(QOpenGLFramebufferObject *fbo)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#requestRender

    Parameters
    ----------

    fbo : Optional[QOpenGLFramebufferObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::requestRender(QOpenGLFramebufferObject
    #      *fbo)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController13requestRenderEP24QOpenGLFramebuff'
        'erObject',
        self._addressOf(fbo),
    )

  @overload(QCustom3DItem)
  @overload(NoneType)
  def addCustomItem(self, item: Optional[QCustom3DItem]) -> int:
    """
    Calls Qt's 'int Abstract3DController::addCustomItem(QCustom3DItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#addCustomItem

    Parameters
    ----------

    item : Optional[QCustom3DItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int Abstract3DController::addCustomItem(QCustom3DItem *item)
    return self.uglySide.call(
        'ritual_ZN20Abstract3DController13addCustomItemEP13QCustom3DItem',
        self._addressOf(item),
    )

  def deleteCustomItems(self) -> None:
    """
    Calls Qt's 'void Abstract3DController::deleteCustomItems()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#deleteCustomItems
    """
    #  void Abstract3DController::deleteCustomItems()
    self.uglySide.call(
        'ritual_ZN20Abstract3DController17deleteCustomItemsEv',
    )

  @overload(QCustom3DItem)
  @overload(NoneType)
  def deleteCustomItem(self, item: Optional[QCustom3DItem]) -> None:
    """
    Calls Qt's 'void Abstract3DController::deleteCustomItem(QCustom3DItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#deleteCustomItem

    Parameters
    ----------

    item : Optional[QCustom3DItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::deleteCustomItem(QCustom3DItem *item)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController16deleteCustomItemEP13QCustom3DItem',
        self._addressOf(item),
    )

  @overload(QVector3D)
  def deleteCustomItem(self, position: QVector3D) -> None:
    """
    Calls Qt's 'void Abstract3DController::deleteCustomItem(const QVector3D
    &position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#deleteCustomItem

    Parameters
    ----------

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void Abstract3DController::deleteCustomItem(const QVector3D &position)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController16deleteCustomItemERK9QVector3D',
        self._valueOf(position),
    )

  @overload(QCustom3DItem)
  @overload(NoneType)
  def releaseCustomItem(self, item: Optional[QCustom3DItem]) -> None:
    """
    Calls Qt's 'void Abstract3DController::releaseCustomItem(QCustom3DItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#releaseCustomItem

    Parameters
    ----------

    item : Optional[QCustom3DItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::releaseCustomItem(QCustom3DItem *item)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController17releaseCustomItemEP13QCustom3DIte'
        'm',
        self._addressOf(item),
    )

  def aspectRatio(self) -> float:
    """
    Calls Qt's 'qreal Abstract3DController::aspectRatio()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#aspectRatio
    """
    #  qreal Abstract3DController::aspectRatio()
    return self.uglySide.call(
        'ritual_ZN20Abstract3DController11aspectRatioEv',
    )

  def emitNeedRender(self) -> None:
    """
    Calls Qt's 'void Abstract3DController::emitNeedRender()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#emitNeedRender
    """
    #  void Abstract3DController::emitNeedRender()
    self.uglySide.call('ritual_ZN20Abstract3DController14emitNeedRenderEv')

  @abstract
  def clearSelection(self) -> None:
    """
    Qt's 'void Abstract3DController::clearSelection()', an abstract method: a
    class built on Abstract3DController writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#clearSelection
    """

  @overload(QMouseEvent)
  @overload(NoneType)
  def mouseDoubleClickEvent(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void Abstract3DController::mouseDoubleClickEvent(QMouseEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#mouseDoubleClickEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::mouseDoubleClickEvent(QMouseEvent *event)
    ritual = (
        'ritual_ZN20Abstract3DController21mouseDoubleClickEventEP11QMouseEv'
        'ent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController21mouseDoubleClickEventEP11QM'
          'ouseEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QTouchEvent)
  @overload(NoneType)
  def touchEvent(self, event: Optional[QTouchEvent]) -> None:
    """
    Calls Qt's 'void Abstract3DController::touchEvent(QTouchEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#touchEvent

    Parameters
    ----------

    event : Optional[QTouchEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::touchEvent(QTouchEvent *event)
    ritual = 'ritual_ZN20Abstract3DController10touchEventEP11QTouchEvent'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController10touchEventEP11QTouchEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QMouseEvent, QPoint)
  @overload(NoneType, QPoint)
  def mousePressEvent(
      self,
      event: Optional[QMouseEvent],
      mousePos: QPoint,
  ) -> None:
    """
    Calls Qt's 'void Abstract3DController::mousePressEvent(QMouseEvent
    *event, const QPoint &mousePos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#mousePressEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mousePos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void Abstract3DController::mousePressEvent(QMouseEvent *event, const
    #      QPoint &mousePos)
    ritual = (
        'ritual_ZN20Abstract3DController15mousePressEventEP11QMouseEventRK6'
        'QPoint')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController15mousePressEventEP11QMouseEv'
          'entRK6QPoint')
    self.uglySide.call(
        ritual, self._addressOf(event), self._valueOf(mousePos),
    )

  @overload(QMouseEvent, QPoint)
  @overload(NoneType, QPoint)
  def mouseReleaseEvent(
      self,
      event: Optional[QMouseEvent],
      mousePos: QPoint,
  ) -> None:
    """
    Calls Qt's 'void Abstract3DController::mouseReleaseEvent(QMouseEvent
    *event, const QPoint &mousePos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#mouseReleaseEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mousePos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void Abstract3DController::mouseReleaseEvent(QMouseEvent *event, const
    #      QPoint &mousePos)
    ritual = (
        'ritual_ZN20Abstract3DController17mouseReleaseEventEP11QMouseEventR'
        'K6QPoint')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController17mouseReleaseEventEP11QMouse'
          'EventRK6QPoint')
    self.uglySide.call(
        ritual, self._addressOf(event), self._valueOf(mousePos),
    )

  @overload(QMouseEvent, QPoint)
  @overload(NoneType, QPoint)
  def mouseMoveEvent(
      self,
      event: Optional[QMouseEvent],
      mousePos: QPoint,
  ) -> None:
    """
    Calls Qt's 'void Abstract3DController::mouseMoveEvent(QMouseEvent *event,
    const QPoint &mousePos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#mouseMoveEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mousePos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void Abstract3DController::mouseMoveEvent(QMouseEvent *event, const
    #      QPoint &mousePos)
    ritual = (
        'ritual_ZN20Abstract3DController14mouseMoveEventEP11QMouseEventRK6Q'
        'Point')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController14mouseMoveEventEP11QMouseEve'
          'ntRK6QPoint')
    self.uglySide.call(
        ritual, self._addressOf(event), self._valueOf(mousePos),
    )

  @overload(QWheelEvent)
  @overload(NoneType)
  def wheelEvent(self, event: Optional[QWheelEvent]) -> None:
    """
    Calls Qt's 'void Abstract3DController::wheelEvent(QWheelEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#wheelEvent

    Parameters
    ----------

    event : Optional[QWheelEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::wheelEvent(QWheelEvent *event)
    ritual = 'ritual_ZN20Abstract3DController10wheelEventEP11QWheelEvent'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController10wheelEventEP11QWheelEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisTitleChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleAxisTitleChangedBySender(QObject *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::handleAxisTitleChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN20Abstract3DController30handleAxisTitleChangedBySenderEP7'
        'QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController30handleAxisTitleChangedBySen'
          'derEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisLabelsChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleAxisLabelsChangedBySender(QObject *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::handleAxisLabelsChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN20Abstract3DController31handleAxisLabelsChangedBySenderEP'
        '7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController31handleAxisLabelsChangedBySe'
          'nderEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisRangeChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleAxisRangeChangedBySender(QObject *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::handleAxisRangeChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN20Abstract3DController30handleAxisRangeChangedBySenderEP7'
        'QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController30handleAxisRangeChangedBySen'
          'derEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisSegmentCountChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleAxisSegmentCountChangedBySender(QObject
    *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::handleAxisSegmentCountChangedBySender(
    #      QObject *sender)
    ritual = (
        'ritual_ZN20Abstract3DController37handleAxisSegmentCountChangedBySe'
        'nderEP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController37handleAxisSegmentCountChang'
          'edBySenderEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisSubSegmentCountChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleAxisSubSegmentCountChangedBySender(QObject
    *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::handleAxisSubSegmentCountChangedBySender(
    #      QObject *sender)
    ritual = (
        'ritual_ZN20Abstract3DController40handleAxisSubSegmentCountChangedB'
        'ySenderEP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController40handleAxisSubSegmentCountCh'
          'angedBySenderEP7QObject')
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
    Abstract3DController::handleAxisAutoAdjustRangeChangedInOrientation(
    QAbstract3DAxis::AxisOrientation orientation, bool autoAdjust)', an
    abstract method: a class built on Abstract3DController writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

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
    Abstract3DController::handleAxisLabelFormatChangedBySender(QObject
    *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      Abstract3DController::handleAxisLabelFormatChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN20Abstract3DController36handleAxisLabelFormatChangedBySen'
        'derEP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController36handleAxisLabelFormatChange'
          'dBySenderEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisReversedChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleAxisReversedChangedBySender(QObject
    *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::handleAxisReversedChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN20Abstract3DController33handleAxisReversedChangedBySender'
        'EP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController33handleAxisReversedChangedBy'
          'SenderEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisFormatterDirtyBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleAxisFormatterDirtyBySender(QObject *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::handleAxisFormatterDirtyBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN20Abstract3DController32handleAxisFormatterDirtyBySenderE'
        'P7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController32handleAxisFormatterDirtyByS'
          'enderEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisLabelAutoRotationChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleAxisLabelAutoRotationChangedBySender(QObject
    *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::handleAxisLabelAutoRotationChangedBySender(
    #      QObject *sender)
    ritual = (
        'ritual_ZN20Abstract3DController42handleAxisLabelAutoRotationChange'
        'dBySenderEP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController42handleAxisLabelAutoRotation'
          'ChangedBySenderEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisTitleVisibilityChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleAxisTitleVisibilityChangedBySender(QObject
    *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::handleAxisTitleVisibilityChangedBySender(
    #      QObject *sender)
    ritual = (
        'ritual_ZN20Abstract3DController40handleAxisTitleVisibilityChangedB'
        'ySenderEP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController40handleAxisTitleVisibilityCh'
          'angedBySenderEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisTitleFixedChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleAxisTitleFixedChangedBySender(QObject
    *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::handleAxisTitleFixedChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN20Abstract3DController35handleAxisTitleFixedChangedBySend'
        'erEP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController35handleAxisTitleFixedChanged'
          'BySenderEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleSeriesVisibilityChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleSeriesVisibilityChangedBySender(QObject
    *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::handleSeriesVisibilityChangedBySender(
    #      QObject *sender)
    ritual = (
        'ritual_ZN20Abstract3DController37handleSeriesVisibilityChangedBySe'
        'nderEP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController37handleSeriesVisibilityChang'
          'edBySenderEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  def handlePendingClick(self) -> None:
    """
    Calls Qt's 'void Abstract3DController::handlePendingClick()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#handlePendingClick
    """
    #  void Abstract3DController::handlePendingClick()
    ritual = 'ritual_ZN20Abstract3DController18handlePendingClickEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20Abstract3DController18handlePendingClickEv'
    self.uglySide.call(ritual)

  def handlePendingGraphPositionQuery(self) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handlePendingGraphPositionQuery()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html
    """
    #  void Abstract3DController::handlePendingGraphPositionQuery()
    ritual = (
        'ritual_ZN20Abstract3DController31handlePendingGraphPositionQueryEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController31handlePendingGraphPositionQ'
          'ueryEv')
    self.uglySide.call(ritual)

  @abstract
  def adjustAxisRanges(self) -> None:
    """
    Qt's 'void Abstract3DController::adjustAxisRanges()', an abstract method:
    a class built on Abstract3DController writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#adjustAxisRanges
    """

  def markSeriesItemLabelsDirty(self) -> None:
    """
    Calls Qt's 'void Abstract3DController::markSeriesItemLabelsDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html
    """
    #  void Abstract3DController::markSeriesItemLabelsDirty()
    self.uglySide.call(
        'ritual_ZN20Abstract3DController25markSeriesItemLabelsDirtyEv',
    )

  def destroyRenderer(self) -> None:
    """
    Calls Qt's 'void Abstract3DController::destroyRenderer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#destroyRenderer
    """
    #  void Abstract3DController::destroyRenderer()
    self.uglySide.call('ritual_ZN20Abstract3DController15destroyRendererEv')

  @overload(str)
  def handleAxisTitleChanged(self, title: str) -> None:
    """
    Calls Qt's 'void Abstract3DController::handleAxisTitleChanged(const
    QString &title)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#handleAxisTitleChanged

    Parameters
    ----------

    title : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Abstract3DController::handleAxisTitleChanged(const QString
    #      &title)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController22handleAxisTitleChangedERK7QString',
        title,
    )

  def handleAxisLabelsChanged(self) -> None:
    """
    Calls Qt's 'void Abstract3DController::handleAxisLabelsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#handleAxisLabelsChanged
    """
    #  void Abstract3DController::handleAxisLabelsChanged()
    self.uglySide.call(
        'ritual_ZN20Abstract3DController23handleAxisLabelsChangedEv',
    )

  @overload(float, float)
  def handleAxisRangeChanged(self, min: float, max: float) -> None:
    """
    Calls Qt's 'void Abstract3DController::handleAxisRangeChanged(float min,
    float max)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#handleAxisRangeChanged

    Parameters
    ----------

    min : float
      Passed on as it is.

    max : float
      Passed on as it is.
    """
    #  void Abstract3DController::handleAxisRangeChanged(float min, float
    #      max)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController22handleAxisRangeChangedEff',
        min, max,
    )

  @overload(int)
  def handleAxisSegmentCountChanged(self, count: int) -> None:
    """
    Calls Qt's 'void Abstract3DController::handleAxisSegmentCountChanged(int
    count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void Abstract3DController::handleAxisSegmentCountChanged(int count)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController29handleAxisSegmentCountChangedEi',
        count,
    )

  @overload(int)
  def handleAxisSubSegmentCountChanged(self, count: int) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleAxisSubSegmentCountChanged(int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void Abstract3DController::handleAxisSubSegmentCountChanged(int count)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController32handleAxisSubSegmentCountChangedE'
        'i',
        count,
    )

  @overload(bool)
  def handleAxisAutoAdjustRangeChanged(self, autoAdjust: bool) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleAxisAutoAdjustRangeChanged(bool autoAdjust)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    autoAdjust : bool
      Passed on as it is.
    """
    #  void Abstract3DController::handleAxisAutoAdjustRangeChanged(bool
    #      autoAdjust)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController32handleAxisAutoAdjustRangeChangedE'
        'b',
        autoAdjust,
    )

  @overload(str)
  def handleAxisLabelFormatChanged(self, format: str) -> None:
    """
    Calls Qt's 'void Abstract3DController::handleAxisLabelFormatChanged(const
    QString &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    format : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Abstract3DController::handleAxisLabelFormatChanged(const QString
    #      &format)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController28handleAxisLabelFormatChangedERK7Q'
        'String',
        format,
    )

  @overload(bool)
  def handleAxisReversedChanged(self, enable: bool) -> None:
    """
    Calls Qt's 'void Abstract3DController::handleAxisReversedChanged(bool
    enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void Abstract3DController::handleAxisReversedChanged(bool enable)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController25handleAxisReversedChangedEb',
        enable,
    )

  def handleAxisFormatterDirty(self) -> None:
    """
    Calls Qt's 'void Abstract3DController::handleAxisFormatterDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#handleAxisFormatterDirty
    """
    #  void Abstract3DController::handleAxisFormatterDirty()
    self.uglySide.call(
        'ritual_ZN20Abstract3DController24handleAxisFormatterDirtyEv',
    )

  @overload(float)
  def handleAxisLabelAutoRotationChanged(self, angle: float) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleAxisLabelAutoRotationChanged(float angle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    angle : float
      Passed on as it is.
    """
    #  void Abstract3DController::handleAxisLabelAutoRotationChanged(float
    #      angle)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController34handleAxisLabelAutoRotationChange'
        'dEf',
        angle,
    )

  @overload(bool)
  def handleAxisTitleVisibilityChanged(self, visible: bool) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleAxisTitleVisibilityChanged(bool visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void Abstract3DController::handleAxisTitleVisibilityChanged(bool
    #      visible)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController32handleAxisTitleVisibilityChangedE'
        'b',
        visible,
    )

  @overload(bool)
  def handleAxisTitleFixedChanged(self, fixed: bool) -> None:
    """
    Calls Qt's 'void Abstract3DController::handleAxisTitleFixedChanged(bool
    fixed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    fixed : bool
      Passed on as it is.
    """
    #  void Abstract3DController::handleAxisTitleFixedChanged(bool fixed)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController27handleAxisTitleFixedChangedEb',
        fixed,
    )

  @overload(QAbstract3DInputHandler.InputView)
  def handleInputViewChanged(
      self,
      view: QAbstract3DInputHandler.InputView,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleInputViewChanged(QAbstract3DInputHandler::
    InputView view)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#handleInputViewChanged

    Parameters
    ----------

    view : QAbstract3DInputHandler.InputView
      Passed on as its number.
    """
    #  void Abstract3DController::handleInputViewChanged(
    #      QAbstract3DInputHandler::InputView view)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController22handleInputViewChangedEN23QAbstra'
        'ct3DInputHandler9InputViewE',
        view.value,
    )

  @overload(QPoint)
  def handleInputPositionChanged(self, position: QPoint) -> None:
    """
    Calls Qt's 'void Abstract3DController::handleInputPositionChanged(const
    QPoint &position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    position : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void Abstract3DController::handleInputPositionChanged(const QPoint
    #      &position)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController26handleInputPositionChangedERK6QPo'
        'int',
        self._valueOf(position),
    )

  @overload(bool)
  def handleSeriesVisibilityChanged(self, visible: bool) -> None:
    """
    Calls Qt's 'void Abstract3DController::handleSeriesVisibilityChanged(bool
    visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void Abstract3DController::handleSeriesVisibilityChanged(bool visible)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController29handleSeriesVisibilityChangedEb',
        visible,
    )

  @overload(Q3DTheme.ColorStyle)
  def handleThemeColorStyleChanged(self, style: Q3DTheme.ColorStyle) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleThemeColorStyleChanged(Q3DTheme::ColorStyle
    style)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    style : Q3DTheme.ColorStyle
      Passed on as its number.
    """
    #  void Abstract3DController::handleThemeColorStyleChanged(Q3DTheme::
    #      ColorStyle style)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController28handleThemeColorStyleChangedEN8Q3'
        'DTheme10ColorStyleE',
        style.value,
    )

  @overload(QList[QColor])
  def handleThemeBaseColorsChanged(self, color: QList[QColor]) -> None:
    """
    Calls Qt's 'void Abstract3DController::handleThemeBaseColorsChanged(const
    QList<QColor> &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    color : QList[QColor]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Abstract3DController::handleThemeBaseColorsChanged(const
    #      QList<QColor> &color)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController28handleThemeBaseColorsChangedERK5Q'
        'ListI6QColorE',
        self._valueOf(color),
    )

  @overload(QList[QLinearGradient])
  def handleThemeBaseGradientsChanged(
      self,
      gradient: QList[QLinearGradient],
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleThemeBaseGradientsChanged(const
    QList<QLinearGradient> &gradient)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    gradient : QList[QLinearGradient]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Abstract3DController::handleThemeBaseGradientsChanged(const
    #      QList<QLinearGradient> &gradient)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController31handleThemeBaseGradientsChangedER'
        'K5QListI15QLinearGradientE',
        self._valueOf(gradient),
    )

  @overload(QColor)
  def handleThemeSingleHighlightColorChanged(self, color: QColor) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleThemeSingleHighlightColorChanged(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void
    #      Abstract3DController::handleThemeSingleHighlightColorChanged(const
    #      QColor &color)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController38handleThemeSingleHighlightColorCh'
        'angedERK6QColor',
        self._valueOf(color),
    )

  @overload(QLinearGradient)
  def handleThemeSingleHighlightGradientChanged(
      self,
      gradient: QLinearGradient,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleThemeSingleHighlightGradientChanged(const
    QLinearGradient &gradient)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    gradient : QLinearGradient
      Passed on as a value: Qt reads the C++ QLinearGradient, which stays
      Python's own.
    """
    #  void Abstract3DController::handleThemeSingleHighlightGradientChanged(
    #      const QLinearGradient &gradient)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController41handleThemeSingleHighlightGradien'
        'tChangedERK15QLinearGradient',
        self._valueOf(gradient),
    )

  @overload(QColor)
  def handleThemeMultiHighlightColorChanged(self, color: QColor) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleThemeMultiHighlightColorChanged(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void Abstract3DController::handleThemeMultiHighlightColorChanged(const
    #      QColor &color)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController37handleThemeMultiHighlightColorCha'
        'ngedERK6QColor',
        self._valueOf(color),
    )

  @overload(QLinearGradient)
  def handleThemeMultiHighlightGradientChanged(
      self,
      gradient: QLinearGradient,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleThemeMultiHighlightGradientChanged(const
    QLinearGradient &gradient)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    gradient : QLinearGradient
      Passed on as a value: Qt reads the C++ QLinearGradient, which stays
      Python's own.
    """
    #  void Abstract3DController::handleThemeMultiHighlightGradientChanged(
    #      const QLinearGradient &gradient)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController40handleThemeMultiHighlightGradient'
        'ChangedERK15QLinearGradient',
        self._valueOf(gradient),
    )

  @overload(Q3DTheme.Theme)
  def handleThemeTypeChanged(self, theme: Q3DTheme.Theme) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleThemeTypeChanged(Q3DTheme::Theme theme)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#handleThemeTypeChanged

    Parameters
    ----------

    theme : Q3DTheme.Theme
      Passed on as its number.
    """
    #  void Abstract3DController::handleThemeTypeChanged(Q3DTheme::Theme
    #      theme)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController22handleThemeTypeChangedEN8Q3DTheme'
        '5ThemeE',
        theme.value,
    )

  @overload(QAbstract3DGraph.ShadowQuality)
  def handleRequestShadowQuality(
      self,
      quality: QAbstract3DGraph.ShadowQuality,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::handleRequestShadowQuality(QAbstract3DGraph::
    ShadowQuality quality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    quality : QAbstract3DGraph.ShadowQuality
      Passed on as its number.
    """
    #  void Abstract3DController::handleRequestShadowQuality(
    #      QAbstract3DGraph::ShadowQuality quality)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController26handleRequestShadowQualityEN16QAb'
        'stract3DGraph13ShadowQualityE',
        quality.value,
    )

  def updateCustomItem(self) -> None:
    """
    Calls Qt's 'void Abstract3DController::updateCustomItem()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#updateCustomItem
    """
    #  void Abstract3DController::updateCustomItem()
    self.uglySide.call('ritual_ZN20Abstract3DController16updateCustomItemEv')

  @overload(QAbstract3DGraph.ShadowQuality)
  def shadowQualityChanged(
      self,
      quality: QAbstract3DGraph.ShadowQuality,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::shadowQualityChanged(QAbstract3DGraph::
    ShadowQuality quality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#shadowQualityChanged

    Parameters
    ----------

    quality : QAbstract3DGraph.ShadowQuality
      Passed on as its number.
    """
    #  void Abstract3DController::shadowQualityChanged(QAbstract3DGraph::
    #      ShadowQuality quality)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController20shadowQualityChangedEN16QAbstract'
        '3DGraph13ShadowQualityE',
        quality.value,
    )

  @overload(QAbstract3DInputHandler)
  @overload(NoneType)
  def activeInputHandlerChanged(
      self,
      inputHandler: Optional[QAbstract3DInputHandler],
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::activeInputHandlerChanged(QAbstract3DInputHandler
    *inputHandler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    inputHandler : Optional[QAbstract3DInputHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::activeInputHandlerChanged(
    #      QAbstract3DInputHandler *inputHandler)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController25activeInputHandlerChangedEP23QAbs'
        'tract3DInputHandler',
        self._addressOf(inputHandler),
    )

  @overload(Q3DTheme)
  @overload(NoneType)
  def activeThemeChanged(self, activeTheme: Optional[Q3DTheme]) -> None:
    """
    Calls Qt's 'void Abstract3DController::activeThemeChanged(Q3DTheme
    *activeTheme)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#activeThemeChanged

    Parameters
    ----------

    activeTheme : Optional[Q3DTheme]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::activeThemeChanged(Q3DTheme *activeTheme)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController18activeThemeChangedEP8Q3DTheme',
        self._addressOf(activeTheme),
    )

  @overload(QAbstract3DGraph.SelectionFlags)
  def selectionModeChanged(
      self,
      mode: QAbstract3DGraph.SelectionFlags,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::selectionModeChanged(QAbstract3DGraph::
    SelectionFlags mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#selectionModeChanged

    Parameters
    ----------

    mode : QAbstract3DGraph.SelectionFlags
      Passed on as its number.
    """
    #  void Abstract3DController::selectionModeChanged(QAbstract3DGraph::
    #      SelectionFlags mode)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController20selectionModeChangedE6QFlagsIN16Q'
        'Abstract3DGraph13SelectionFlagEE',
        mode.value,
    )

  def needRender(self) -> None:
    """
    Calls Qt's 'void Abstract3DController::needRender()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#needRender
    """
    #  void Abstract3DController::needRender()
    self.uglySide.call('ritual_ZN20Abstract3DController10needRenderEv')

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def axisXChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void Abstract3DController::axisXChanged(QAbstract3DAxis
    *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#axisXChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::axisXChanged(QAbstract3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController12axisXChangedEP15QAbstract3DAxis',
        self._addressOf(axis),
    )

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def axisYChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void Abstract3DController::axisYChanged(QAbstract3DAxis
    *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#axisYChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::axisYChanged(QAbstract3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController12axisYChangedEP15QAbstract3DAxis',
        self._addressOf(axis),
    )

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def axisZChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void Abstract3DController::axisZChanged(QAbstract3DAxis
    *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#axisZChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Abstract3DController::axisZChanged(QAbstract3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController12axisZChangedEP15QAbstract3DAxis',
        self._addressOf(axis),
    )

  @overload(QAbstract3DGraph.ElementType)
  def elementSelected(self, type: QAbstract3DGraph.ElementType) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::elementSelected(QAbstract3DGraph::ElementType
    type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#elementSelected

    Parameters
    ----------

    type : QAbstract3DGraph.ElementType
      Passed on as its number.
    """
    #  void Abstract3DController::elementSelected(QAbstract3DGraph::
    #      ElementType type)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController15elementSelectedEN16QAbstract3DGra'
        'ph11ElementTypeE',
        type.value,
    )

  @overload(bool)
  def measureFpsChanged(self, enabled: bool) -> None:
    """
    Calls Qt's 'void Abstract3DController::measureFpsChanged(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#measureFpsChanged

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void Abstract3DController::measureFpsChanged(bool enabled)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController17measureFpsChangedEb', enabled,
    )

  @overload(float)
  def currentFpsChanged(self, fps: float) -> None:
    """
    Calls Qt's 'void Abstract3DController::currentFpsChanged(qreal fps)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#currentFpsChanged

    Parameters
    ----------

    fps : float
      Passed on as it is.
    """
    #  void Abstract3DController::currentFpsChanged(qreal fps)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController17currentFpsChangedEd', fps,
    )

  @overload(bool)
  def orthoProjectionChanged(self, enabled: bool) -> None:
    """
    Calls Qt's 'void Abstract3DController::orthoProjectionChanged(bool
    enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#orthoProjectionChanged

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void Abstract3DController::orthoProjectionChanged(bool enabled)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController22orthoProjectionChangedEb', enabled,
    )

  @overload(float)
  def aspectRatioChanged(self, ratio: float) -> None:
    """
    Calls Qt's 'void Abstract3DController::aspectRatioChanged(qreal ratio)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#aspectRatioChanged

    Parameters
    ----------

    ratio : float
      Passed on as it is.
    """
    #  void Abstract3DController::aspectRatioChanged(qreal ratio)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController18aspectRatioChangedEd', ratio,
    )

  @overload(float)
  def horizontalAspectRatioChanged(self, ratio: float) -> None:
    """
    Calls Qt's 'void Abstract3DController::horizontalAspectRatioChanged(qreal
    ratio)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    ratio : float
      Passed on as it is.
    """
    #  void Abstract3DController::horizontalAspectRatioChanged(qreal ratio)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController28horizontalAspectRatioChangedEd',
        ratio,
    )

  @overload(QAbstract3DGraph.OptimizationHints)
  def optimizationHintsChanged(
      self,
      hints: QAbstract3DGraph.OptimizationHints,
  ) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::optimizationHintsChanged(QAbstract3DGraph::
    OptimizationHints hints)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#optimizationHintsChanged

    Parameters
    ----------

    hints : QAbstract3DGraph.OptimizationHints
      Passed on as its number.
    """
    #  void Abstract3DController::optimizationHintsChanged(QAbstract3DGraph::
    #      OptimizationHints hints)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController24optimizationHintsChangedE6QFlagsI'
        'N16QAbstract3DGraph16OptimizationHintEE',
        hints.value,
    )

  @overload(bool)
  def polarChanged(self, enabled: bool) -> None:
    """
    Calls Qt's 'void Abstract3DController::polarChanged(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#polarChanged

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void Abstract3DController::polarChanged(bool enabled)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController12polarChangedEb', enabled,
    )

  @overload(float)
  def radialLabelOffsetChanged(self, offset: float) -> None:
    """
    Calls Qt's 'void Abstract3DController::radialLabelOffsetChanged(float
    offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#radialLabelOffsetChanged

    Parameters
    ----------

    offset : float
      Passed on as it is.
    """
    #  void Abstract3DController::radialLabelOffsetChanged(float offset)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController24radialLabelOffsetChangedEf',
        offset,
    )

  @overload(bool)
  def reflectionChanged(self, enabled: bool) -> None:
    """
    Calls Qt's 'void Abstract3DController::reflectionChanged(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#reflectionChanged

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void Abstract3DController::reflectionChanged(bool enabled)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController17reflectionChangedEb', enabled,
    )

  @overload(float)
  def reflectivityChanged(self, reflectivity: float) -> None:
    """
    Calls Qt's 'void Abstract3DController::reflectivityChanged(qreal
    reflectivity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#reflectivityChanged

    Parameters
    ----------

    reflectivity : float
      Passed on as it is.
    """
    #  void Abstract3DController::reflectivityChanged(qreal reflectivity)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController19reflectivityChangedEd',
        reflectivity,
    )

  @overload(QLocale)
  def localeChanged(self, locale: QLocale) -> None:
    """
    Calls Qt's 'void Abstract3DController::localeChanged(const QLocale
    &locale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#localeChanged

    Parameters
    ----------

    locale : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.
    """
    #  void Abstract3DController::localeChanged(const QLocale &locale)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController13localeChangedERK7QLocale',
        self._valueOf(locale),
    )

  @overload(QVector3D)
  def queriedGraphPositionChanged(self, data: QVector3D) -> None:
    """
    Calls Qt's 'void Abstract3DController::queriedGraphPositionChanged(const
    QVector3D &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Parameters
    ----------

    data : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void Abstract3DController::queriedGraphPositionChanged(const QVector3D
    #      &data)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController27queriedGraphPositionChangedERK9QV'
        'ector3D',
        self._valueOf(data),
    )

  @overload(float)
  def marginChanged(self, margin: float) -> None:
    """
    Calls Qt's 'void Abstract3DController::marginChanged(qreal margin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#marginChanged

    Parameters
    ----------

    margin : float
      Passed on as it is.
    """
    #  void Abstract3DController::marginChanged(qreal margin)
    self.uglySide.call(
        'ritual_ZN20Abstract3DController13marginChangedEd', margin,
    )

  @overload(QAbstract3DAxis.AxisOrientation)
  def createDefaultAxis(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
  ) -> Optional[QAbstract3DAxis]:
    """
    Calls Qt's 'QAbstract3DAxis
    *Abstract3DController::createDefaultAxis(QAbstract3DAxis::AxisOrientation
    orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#createDefaultAxis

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
    #  QAbstract3DAxis
    #      *Abstract3DController::createDefaultAxis(QAbstract3DAxis::
    #      AxisOrientation orientation)
    ritual = (
        'ritual_ZN20Abstract3DController17createDefaultAxisEN15QAbstract3DA'
        'xis15AxisOrientationE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController17createDefaultAxisEN15QAbstr'
          'act3DAxis15AxisOrientationE')
    address = self.uglySide.call(ritual, orientation.value)
    return QAbstract3DAxis._cuteAt(address)

  def createDefaultValueAxis(self) -> Optional[QValue3DAxis]:
    """
    Calls Qt's 'QValue3DAxis
    *Abstract3DController::createDefaultValueAxis()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html#createDefaultValueAxis

    Returns
    -------

    Optional[QValue3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QValue3DAxis *Abstract3DController::createDefaultValueAxis()
    address = self.uglySide.call(
        'ritual_ZN20Abstract3DController22createDefaultValueAxisEv',
    )
    from . import QValue3DAxis
    return QValue3DAxis._cuteAt(address)

  def createDefaultCategoryAxis(self) -> Optional[QCategory3DAxis]:
    """
    Calls Qt's 'QCategory3DAxis
    *Abstract3DController::createDefaultCategoryAxis()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html

    Returns
    -------

    Optional[QCategory3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCategory3DAxis *Abstract3DController::createDefaultCategoryAxis()
    address = self.uglySide.call(
        'ritual_ZN20Abstract3DController25createDefaultCategoryAxisEv',
    )
    from . import QCategory3DAxis
    return QCategory3DAxis._cuteAt(address)

  def startRecordingRemovesAndInserts(self) -> None:
    """
    Calls Qt's 'void
    Abstract3DController::startRecordingRemovesAndInserts()'.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dcontroller.html
    """
    #  void Abstract3DController::startRecordingRemovesAndInserts()
    ritual = (
        'ritual_ZN20Abstract3DController31startRecordingRemovesAndInsertsEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20Abstract3DController31startRecordingRemovesAndIns'
          'ertsEv')
    self.uglySide.call(ritual)
