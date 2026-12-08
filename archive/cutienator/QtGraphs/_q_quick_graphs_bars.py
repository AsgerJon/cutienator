"""
QQuickGraphsBars binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/qquickgraphsbars_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickGraphsBars to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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
from ..QtQuick import QQuickItem
from . import QtGraphs3D, QAbstract3DAxis, QAbstract3DSeries
from . import QQuickGraphsItem
from ..QtQuick3D import QQuick3DViewport

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QPoint, QPointF, QSizeF, QUrl
  from ..QtGui import QColor, QImage, QVector3D
  from . import BarInstancing, QBar3DSeries, QBarDataItem, QCategory3DAxis
  from . import QValue3DAxis
  from ..QtQuick3D import QQuick3DModel, QQuick3DNode, QQuick3DRepeater
  from ..QtQuick3D import QQuick3DTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  BarInstancing = WAIT['BarInstancing']
  QBar3DSeries = WAIT['QtGraphs:QBar3DSeries']
  QBarDataItem = WAIT['QtGraphs:QBarDataItem']
  QCategory3DAxis = WAIT['QtGraphs:QCategory3DAxis']
  QColor = WAIT['QColor']
  QImage = WAIT['QImage']
  QPoint = WAIT['QPoint']
  QPointF = WAIT['QPointF']
  QQuick3DModel = WAIT['QQuick3DModel']
  QQuick3DNode = WAIT['QQuick3DNode']
  QQuick3DRepeater = WAIT['QQuick3DRepeater']
  QQuick3DTexture = WAIT['QQuick3DTexture']
  QSizeF = WAIT['QSizeF']
  QUrl = WAIT['QUrl']
  QValue3DAxis = WAIT['QtGraphs:QValue3DAxis']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickGraphsBars(QQuickGraphsItem):
  """
  The cute side of Qt's QQuickGraphsBars: a plain Python object standing in
  front of one C++ QQuickGraphsBars.

  It is built on the cute 'QQuickGraphsItem', as Qt's QQuickGraphsBars is
  built on Qt's QQuickGraphsItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickGraphsBars that has a ritual and that Python
  can call so far, 127 names in all: 'metaObject', 'tr', 'rowAxis',
  'setRowAxis', 'valueAxis', 'setValueAxis', 'columnAxis', 'setColumnAxis',
  'setMultiSeriesUniform', 'isMultiSeriesUniform', 'setBarThickness',
  'barThickness', 'setBarSpacing', 'barSpacing', 'setBarSpacingRelative',
  'isBarSpacingRelative', 'setBarSeriesMargin', 'barSeriesMargin',
  'setMultiSeriesScaling', 'multiSeriesScaling', 'setBarSpecs',
  'setFloorLevel', 'floorLevel', 'appendSeriesFunc', 'countSeriesFunc',
  'atSeriesFunc', 'clearSeriesFunc', 'addSeries', 'removeSeries',
  'insertSeries', 'clearSelection', 'setPrimarySeries', 'primarySeries',
  'selectedSeries', 'invalidSelectionPosition', 'setSelectionMode',
  'handleAxisAutoAdjustRangeChangedInOrientation',
  'handleSeriesVisibilityChangedBySender',
  'handleItemLabelVisibleChangedBySender', 'handleAxisRangeChangedBySender',
  'adjustAxisRanges', 'handleLightingModeChanged', 'handleMultiAxisChanged',
  'setSelectedBar', 'barSeriesList', 'isSeriesVisualsDirty',
  'setSeriesVisualsDirty', 'isDataDirty', 'setDataDirty',
  'renderSliceToImage', 'componentComplete', 'synchData', 'updateFloor',
  'updateParameters', 'updateFloorLevel', 'updateGraph', 'updateAxisRange',
  'updateAxisReversed', 'updateLightStrength',
  'calculateSceneScalingFactors', 'calculateCategoryLabelPosition',
  'calculateCategoryGridLinePosition', 'createSliceView', 'toggleSliceGraph',
  'handleLabelCountChanged', 'updateSelectionMode', 'doPicking',
  'doRayPicking', 'createDefaultAxis', 'updateSliceItemLabel',
  'getSeriesMultiAxis', 'createOffscreenSliceView', 'handleAxisXChanged',
  'handleAxisYChanged', 'handleAxisZChanged', 'handleSeriesMeshChanged',
  'handleMeshSmoothChanged', 'handleCameraRotationChanged',
  'handleArrayReset', 'handleRowsAdded', 'handleRowsChanged',
  'handleRowsRemoved', 'handleRowsInserted', 'handleItemChanged',
  'handleDataRowLabelsChanged', 'handleDataColumnLabelsChanged',
  'handleRowColorsChanged', 'handleValueColoringChanged', 'rowAxisChanged',
  'valueAxisChanged', 'columnAxisChanged', 'multiSeriesUniformChanged',
  'barThicknessChanged', 'barSpacingChanged', 'barSpacingRelativeChanged',
  'barSeriesMarginChanged', 'meshFileNameChanged', 'primarySeriesChanged',
  'selectedSeriesChanged', 'floorLevelChanged', 'sliceImageChanged',
  'calculateHeightAdjustment', 'calculateSeriesStartPosition',
  'connectSeries', 'disconnectSeries', 'generateBars', 'createDataItem',
  'getMeshFileName', 'fixMeshFileName', 'updateBarVisuality',
  'updateBarPositions', 'updateBarHeightParameters', 'updateBarVisuals',
  'updateItemMaterial', 'updateMaterialProperties', 'removeBarModels',
  'deleteBarModels', 'deleteBarItemHolders', 'createTexture',
  'updateSelectedBar', 'isSelected', 'resetClickedStatus',
  'removeSlicedBarModels', 'createBarItemHolders', 'updateBarSpecs',
  'updateBarSeriesMargin', 'adjustSelectionPosition'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's QQuickGraphsBars
  that Python can read are attributes, 58 in all: 'm_changeTracker',
  'm_changedItems', 'm_changedRows', 'm_primarySeries',
  'm_isMultiSeriesUniform', 'm_isBarSpecRelative', 'm_barThicknessRatio',
  'm_barSpacing', 'm_floorLevel', 'm_barSeriesMargin', 'm_cachedRowCount',
  'm_cachedColumnCount', 'm_minRow', 'm_maxRow', 'm_minCol', 'm_maxCol',
  'm_newRows', 'm_newCols', 'm_maxSceneSize', 'm_rowWidth', 'm_columnDepth',
  'm_maxDimension', 'm_scaleFactor', 'm_xScaleFactor', 'm_zScaleFactor',
  'm_cachedBarSeriesMargin', 'm_cachedBarThickness', 'm_cachedBarSpacing',
  'm_xScale', 'm_yScale', 'm_zScale', 'm_vBackgroundMargin',
  'm_hBackgroundMargin', 'm_hasNegativeValues', 'm_noZeroInRange',
  'm_actualFloorLevel', 'm_heightNormalizer', 'm_backgroundAdjustment',
  'm_floorBackground', 'm_floorBackgroundScale', 'm_floorBackgroundRotation',
  'm_selectedBarSeries', 'm_selectedBar', 'm_selectedBarPos', 'm_meshType',
  'm_smooth', 'm_keepSeriesUniform', 'm_hasHighlightTexture',
  'm_seriesScaleX', 'm_seriesScaleZ', 'm_seriesStep', 'm_seriesStart',
  'm_zeroPosition', 'm_visibleSeriesCount', 'm_highlightTexture',
  'm_multiHighlightTexture', 'm_selectionDirty', 'm_grabresult'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickGraphsBars::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQuickGraphsBars::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuickGraphsBars::~QQuickGraphsBars()': the destructor: Python
    never removes a C++ QQuickGraphsBars.
  - Qt's 'QQmlListProperty<QBar3DSeries> QQuickGraphsBars::seriesList()':
    gives a type Python has no way to take yet.

  What has no ritual
  ------------------

  2 of the 135 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickGraphsBars is created at the first use, not by
    'QQuickGraphsBars(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickGraphsBars.
  - Qt tells when it has removed the C++ QQuickGraphsBars. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuickGraphsBars, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class SelectionType(CuteNum):
    """
    The enum 'QQuickGraphsBars::SelectionType' of Qt, with the 4 names Qt
    gives in it.
    """

    SelectionNone = Kee[int](0)
    SelectionItem = Kee[int](1)
    SelectionRow = Kee[int](2)
    SelectionColumn = Kee[int](3)

  #  The classes Qt writes inside QQuickGraphsBars, each a class in here as
  #  in C++.

  class BarModel(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickGraphsBars::BarModel: a plain Python object
    standing in front of one C++ QQuickGraphsBars::BarModel.

    C++ hands a QQuickGraphsBars::BarModel around as a copy, so every C++
    QQuickGraphsBars::BarModel behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQuickGraphsBars::BarModel yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickGraphsBars::BarModel that Python can read are attributes, 11 in
    all: 'model', 'barItem', 'coord', 'visualIndex', 'heightValue',
    'texture', 'instancing', 'selectionInstancing', 'selectedModel',
    'multiSelectionInstancing', 'multiSelectedModel'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickGraphsBars::BarModel::~BarModel()': the destructor: Python
      removes its C++ QQuickGraphsBars::BarModel by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QQuickGraphsBars::BarModel is created at the first use, not by
      'QQuickGraphsBars::BarModel(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickGraphsBars::BarModel back gives a copy the
      ritual made for Python, in a new cute QQuickGraphsBars::BarModel.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickGraphsBars::BarModel'

    #  Qt's '~QQuickGraphsBars::BarModel()'. Naming it makes this a value
    #  class: Python owns every C++ QQuickGraphsBars::BarModel behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QQuickGraphsBars8BarModelD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickGraphsBars::BarModel, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    model = Field()
    barItem = Field()
    coord = Field()
    visualIndex = Field()
    heightValue = Field()
    texture = Field()
    instancing = Field()
    selectionInstancing = Field()
    selectedModel = Field()
    multiSelectionInstancing = Field()
    multiSelectedModel = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @model.GET
    def _getModel(self) -> Optional[QQuick3DModel]:
      """
      Reads Qt's data member 'QQuick3DModel *
      QQuickGraphsBars::BarModel::model'.
      """
      #  reads the data member QQuick3DModel *
      #      QQuickGraphsBars::BarModel::model
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsBars8BarModel5model',
      )
      from ..QtQuick3D import QQuick3DModel
      return QQuick3DModel._cuteAt(address)

    @barItem.GET
    def _getBarItem(self) -> Optional[QBarDataItem]:
      """
      Reads Qt's data member 'QBarDataItem *
      QQuickGraphsBars::BarModel::barItem'.
      """
      #  reads the data member QBarDataItem *
      #      QQuickGraphsBars::BarModel::barItem
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsBars8BarModel7barItem',
      )
      from . import QBarDataItem
      return QBarDataItem._cuteAt(address)

    @coord.GET
    def _getCoord(self) -> QPoint:
      """
      Reads Qt's data member 'QPoint QQuickGraphsBars::BarModel::coord' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QQuickGraphsBars::BarModel. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPoint QQuickGraphsBars::BarModel::coord
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsBars8BarModel5coord',
      )
      from ..QtCore import QPoint
      return QPoint._cuteInside(address, self)

    @visualIndex.GET
    def _getVisualIndex(self) -> int:
      """
      Reads Qt's data member 'int QQuickGraphsBars::BarModel::visualIndex'.
      """
      #  reads the data member int QQuickGraphsBars::BarModel::visualIndex
      return self.uglySide.call(
          'ritual_get_16QQuickGraphsBars8BarModel11visualIndex',
      )

    @heightValue.GET
    def _getHeightValue(self) -> float:
      """
      Reads Qt's data member 'float QQuickGraphsBars::BarModel::heightValue'.
      """
      #  reads the data member float QQuickGraphsBars::BarModel::heightValue
      return self.uglySide.call(
          'ritual_get_16QQuickGraphsBars8BarModel11heightValue',
      )

    @texture.GET
    def _getTexture(self) -> Optional[QQuick3DTexture]:
      """
      Reads Qt's data member 'QQuick3DTexture *
      QQuickGraphsBars::BarModel::texture'.
      """
      #  reads the data member QQuick3DTexture *
      #      QQuickGraphsBars::BarModel::texture
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsBars8BarModel7texture',
      )
      from ..QtQuick3D import QQuick3DTexture
      return QQuick3DTexture._cuteAt(address)

    @instancing.GET
    def _getInstancing(self) -> Optional[BarInstancing]:
      """
      Reads Qt's data member 'BarInstancing *
      QQuickGraphsBars::BarModel::instancing'.
      """
      #  reads the data member BarInstancing *
      #      QQuickGraphsBars::BarModel::instancing
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsBars8BarModel10instancing',
      )
      from . import BarInstancing
      return BarInstancing._cuteAt(address)

    @selectionInstancing.GET
    def _getSelectionInstancing(self) -> Optional[BarInstancing]:
      """
      Reads Qt's data member 'BarInstancing *
      QQuickGraphsBars::BarModel::selectionInstancing'.
      """
      #  reads the data member BarInstancing *
      #      QQuickGraphsBars::BarModel::selectionInstancing
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsBars8BarModel19selectionInstancing',
      )
      from . import BarInstancing
      return BarInstancing._cuteAt(address)

    @selectedModel.GET
    def _getSelectedModel(self) -> Optional[QQuick3DModel]:
      """
      Reads Qt's data member 'QQuick3DModel *
      QQuickGraphsBars::BarModel::selectedModel'.
      """
      #  reads the data member QQuick3DModel *
      #      QQuickGraphsBars::BarModel::selectedModel
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsBars8BarModel13selectedModel',
      )
      from ..QtQuick3D import QQuick3DModel
      return QQuick3DModel._cuteAt(address)

    @multiSelectionInstancing.GET
    def _getMultiSelectionInstancing(self) -> Optional[BarInstancing]:
      """
      Reads Qt's data member 'BarInstancing *
      QQuickGraphsBars::BarModel::multiSelectionInstancing'.
      """
      #  reads the data member BarInstancing *
      #      QQuickGraphsBars::BarModel::multiSelectionInstancing
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsBars8BarModel24multiSelectionInstancing',
      )
      from . import BarInstancing
      return BarInstancing._cuteAt(address)

    @multiSelectedModel.GET
    def _getMultiSelectedModel(self) -> Optional[QQuick3DModel]:
      """
      Reads Qt's data member 'QQuick3DModel *
      QQuickGraphsBars::BarModel::multiSelectedModel'.
      """
      #  reads the data member QQuick3DModel *
      #      QQuickGraphsBars::BarModel::multiSelectedModel
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsBars8BarModel18multiSelectedModel',
      )
      from ..QtQuick3D import QQuick3DModel
      return QQuick3DModel._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @model.SET
    def _setModel(self, value: QQuick3DModel) -> None:
      """
      Writes Qt's data member 'QQuick3DModel *
      QQuickGraphsBars::BarModel::model'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DModel
      if not isinstance(value, (QQuick3DModel, NoneType)):
        raise TypeException('model', value, QQuick3DModel, NoneType)
      #  writes the data member QQuick3DModel *
      #      QQuickGraphsBars::BarModel::model
      self.uglySide.call(
          'ritual_set_16QQuickGraphsBars8BarModel5model',
          self._addressOf(value),
      )

    @barItem.SET
    def _setBarItem(self, value: QBarDataItem) -> None:
      """
      Writes Qt's data member 'QBarDataItem *
      QQuickGraphsBars::BarModel::barItem'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QBarDataItem
      if not isinstance(value, (QBarDataItem, NoneType)):
        raise TypeException('barItem', value, QBarDataItem, NoneType)
      #  writes the data member QBarDataItem *
      #      QQuickGraphsBars::BarModel::barItem
      self.uglySide.call(
          'ritual_set_16QQuickGraphsBars8BarModel7barItem',
          self._addressOf(value),
      )

    @coord.SET
    def _setCoord(self, value: QPoint) -> None:
      """
      Writes Qt's data member 'QPoint QQuickGraphsBars::BarModel::coord'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPoint
      if not isinstance(value, QPoint):
        raise TypeException('coord', value, QPoint)
      #  writes the data member QPoint QQuickGraphsBars::BarModel::coord
      self.uglySide.call(
          'ritual_set_16QQuickGraphsBars8BarModel5coord',
          self._valueOf(value),
      )

    @visualIndex.SET
    def _setVisualIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int QQuickGraphsBars::BarModel::visualIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('visualIndex', value, int)
      #  writes the data member int QQuickGraphsBars::BarModel::visualIndex
      self.uglySide.call(
          'ritual_set_16QQuickGraphsBars8BarModel11visualIndex', value,
      )

    @heightValue.SET
    def _setHeightValue(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QQuickGraphsBars::BarModel::heightValue'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('heightValue', value, int, float)
      #  writes the data member float QQuickGraphsBars::BarModel::heightValue
      self.uglySide.call(
          'ritual_set_16QQuickGraphsBars8BarModel11heightValue', value,
      )

    @texture.SET
    def _setTexture(self, value: QQuick3DTexture) -> None:
      """
      Writes Qt's data member 'QQuick3DTexture *
      QQuickGraphsBars::BarModel::texture'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DTexture
      if not isinstance(value, (QQuick3DTexture, NoneType)):
        raise TypeException('texture', value, QQuick3DTexture, NoneType)
      #  writes the data member QQuick3DTexture *
      #      QQuickGraphsBars::BarModel::texture
      self.uglySide.call(
          'ritual_set_16QQuickGraphsBars8BarModel7texture',
          self._addressOf(value),
      )

    @instancing.SET
    def _setInstancing(self, value: BarInstancing) -> None:
      """
      Writes Qt's data member 'BarInstancing *
      QQuickGraphsBars::BarModel::instancing'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import BarInstancing
      if not isinstance(value, (BarInstancing, NoneType)):
        raise TypeException('instancing', value, BarInstancing, NoneType)
      #  writes the data member BarInstancing *
      #      QQuickGraphsBars::BarModel::instancing
      self.uglySide.call(
          'ritual_set_16QQuickGraphsBars8BarModel10instancing',
          self._addressOf(value),
      )

    @selectionInstancing.SET
    def _setSelectionInstancing(self, value: BarInstancing) -> None:
      """
      Writes Qt's data member 'BarInstancing *
      QQuickGraphsBars::BarModel::selectionInstancing'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import BarInstancing
      if not isinstance(value, (BarInstancing, NoneType)):
        raise TypeException(
            'selectionInstancing', value, BarInstancing, NoneType)
      #  writes the data member BarInstancing *
      #      QQuickGraphsBars::BarModel::selectionInstancing
      self.uglySide.call(
          'ritual_set_16QQuickGraphsBars8BarModel19selectionInstancing',
          self._addressOf(value),
      )

    @selectedModel.SET
    def _setSelectedModel(self, value: QQuick3DModel) -> None:
      """
      Writes Qt's data member 'QQuick3DModel *
      QQuickGraphsBars::BarModel::selectedModel'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DModel
      if not isinstance(value, (QQuick3DModel, NoneType)):
        raise TypeException('selectedModel', value, QQuick3DModel, NoneType)
      #  writes the data member QQuick3DModel *
      #      QQuickGraphsBars::BarModel::selectedModel
      self.uglySide.call(
          'ritual_set_16QQuickGraphsBars8BarModel13selectedModel',
          self._addressOf(value),
      )

    @multiSelectionInstancing.SET
    def _setMultiSelectionInstancing(self, value: BarInstancing) -> None:
      """
      Writes Qt's data member 'BarInstancing *
      QQuickGraphsBars::BarModel::multiSelectionInstancing'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from . import BarInstancing
      if not isinstance(value, (BarInstancing, NoneType)):
        raise TypeException(
            'multiSelectionInstancing', value, BarInstancing, NoneType)
      #  writes the data member BarInstancing *
      #      QQuickGraphsBars::BarModel::multiSelectionInstancing
      self.uglySide.call(
          'ritual_set_16QQuickGraphsBars8BarModel24multiSelectionInstancing',
          self._addressOf(value),
      )

    @multiSelectedModel.SET
    def _setMultiSelectedModel(self, value: QQuick3DModel) -> None:
      """
      Writes Qt's data member 'QQuick3DModel *
      QQuickGraphsBars::BarModel::multiSelectedModel'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DModel
      if not isinstance(value, (QQuick3DModel, NoneType)):
        raise TypeException(
            'multiSelectedModel', value, QQuick3DModel, NoneType)
      #  writes the data member QQuick3DModel *
      #      QQuickGraphsBars::BarModel::multiSelectedModel
      self.uglySide.call(
          'ritual_set_16QQuickGraphsBars8BarModel18multiSelectedModel',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BarModel:
      """
      Gives a new QQuickGraphsBars::BarModel made by Qt's copy constructor: a
      C++ QQuickGraphsBars::BarModel of its own, which Python owns, holding
      what this one holds.
      """
      return QQuickGraphsBars.BarModel(self)

    def __deepcopy__(self, memo: dict) -> BarModel:
      """As '__copy__': C++ copies a QQuickGraphsBars::BarModel whole."""
      return QQuickGraphsBars.BarModel(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsBars::BarModel::BarModel()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphsbars-barmodel.html#BarModel
      """
      #  QQuickGraphsBars::BarModel::BarModel()
      self._noteCreation(QQuickGraphsBars.BarModel, lambda: Rituals.callFrom(
          'QtGraphs', 'ritual_ZN16QQuickGraphsBars8BarModelC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QQuickGraphsBars.BarModel) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsBars::BarModel::BarModel(const QQuickGraphsBars::BarModel
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphsbars-barmodel.html#BarModel

      Parameters
      ----------

      other : QQuickGraphsBars.BarModel
        Passed on as a value: Qt reads the C++ QQuickGraphsBars::BarModel,
        which stays Python's own.
      """
      #  QQuickGraphsBars::BarModel::BarModel(const
      #      QQuickGraphsBars::BarModel &other)
      self._noteCreation(QQuickGraphsBars.BarModel, lambda: Rituals.callFrom(
          'QtGraphs', 'ritual_ZN16QQuickGraphsBars8BarModelC1ERKS0_',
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

  #  Qt's 'QList<QQuickGraphsBars::BarModel *>': the list of
  #  QQuickGraphsBars::BarModel, which 'QList[BarModel]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  QQuickGraphsBars::BarModel.
  QList.createSpecialization(
      BarModel, 'address',
      make='ritual_list_make_QQuickGraphsBars__BarModel_ptr',
      add='ritual_list_add_QQuickGraphsBars__BarModel_ptr',
      size='ritual_list_size_QQuickGraphsBars__BarModel_ptr',
      at='ritual_list_at_QQuickGraphsBars__BarModel_ptr',
      drop='ritual_list_drop_QQuickGraphsBars__BarModel_ptr',
  )

  class ChangeItem(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickGraphsBars::ChangeItem: a plain Python object
    standing in front of one C++ QQuickGraphsBars::ChangeItem.

    C++ hands a QQuickGraphsBars::ChangeItem around as a copy, so every C++
    QQuickGraphsBars::ChangeItem behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQuickGraphsBars::ChangeItem yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickGraphsBars::ChangeItem that Python can read are attributes, 2 in
    all: 'series', 'point'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickGraphsBars::ChangeItem::~ChangeItem()': the destructor:
      Python removes its C++ QQuickGraphsBars::ChangeItem by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QQuickGraphsBars::ChangeItem is created at the first use, not
      by 'QQuickGraphsBars::ChangeItem(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickGraphsBars::ChangeItem back gives a copy the
      ritual made for Python, in a new cute QQuickGraphsBars::ChangeItem.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickGraphsBars::ChangeItem'

    #  Qt's '~QQuickGraphsBars::ChangeItem()'. Naming it makes this a value
    #  class: Python owns every C++ QQuickGraphsBars::ChangeItem behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QQuickGraphsBars10ChangeItemD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickGraphsBars::ChangeItem, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    series = Field()
    point = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @series.GET
    def _getSeries(self) -> Optional[QBar3DSeries]:
      """
      Reads Qt's data member 'QBar3DSeries *
      QQuickGraphsBars::ChangeItem::series'.
      """
      #  reads the data member QBar3DSeries *
      #      QQuickGraphsBars::ChangeItem::series
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsBars10ChangeItem6series',
      )
      from . import QBar3DSeries
      return QBar3DSeries._cuteAt(address)

    @point.GET
    def _getPoint(self) -> QPoint:
      """
      Reads Qt's data member 'QPoint QQuickGraphsBars::ChangeItem::point' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QQuickGraphsBars::ChangeItem. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPoint QQuickGraphsBars::ChangeItem::point
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsBars10ChangeItem5point',
      )
      from ..QtCore import QPoint
      return QPoint._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @series.SET
    def _setSeries(self, value: QBar3DSeries) -> None:
      """
      Writes Qt's data member 'QBar3DSeries *
      QQuickGraphsBars::ChangeItem::series'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QBar3DSeries
      if not isinstance(value, (QBar3DSeries, NoneType)):
        raise TypeException('series', value, QBar3DSeries, NoneType)
      #  writes the data member QBar3DSeries *
      #      QQuickGraphsBars::ChangeItem::series
      self.uglySide.call(
          'ritual_set_16QQuickGraphsBars10ChangeItem6series',
          self._addressOf(value),
      )

    @point.SET
    def _setPoint(self, value: QPoint) -> None:
      """
      Writes Qt's data member 'QPoint QQuickGraphsBars::ChangeItem::point'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPoint
      if not isinstance(value, QPoint):
        raise TypeException('point', value, QPoint)
      #  writes the data member QPoint QQuickGraphsBars::ChangeItem::point
      self.uglySide.call(
          'ritual_set_16QQuickGraphsBars10ChangeItem5point',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ChangeItem:
      """
      Gives a new QQuickGraphsBars::ChangeItem made by Qt's copy constructor:
      a C++ QQuickGraphsBars::ChangeItem of its own, which Python owns,
      holding what this one holds.
      """
      return QQuickGraphsBars.ChangeItem(self)

    def __deepcopy__(self, memo: dict) -> ChangeItem:
      """As '__copy__': C++ copies a QQuickGraphsBars::ChangeItem whole."""
      return QQuickGraphsBars.ChangeItem(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsBars::ChangeItem::ChangeItem()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphsbars-changeitem.html#ChangeItem
      """
      #  QQuickGraphsBars::ChangeItem::ChangeItem()
      self._noteCreation(
          QQuickGraphsBars.ChangeItem, lambda: Rituals.callFrom(
              'QtGraphs', 'ritual_ZN16QQuickGraphsBars10ChangeItemC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickGraphsBars.ChangeItem) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsBars::ChangeItem::ChangeItem(const
      QQuickGraphsBars::ChangeItem &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphsbars-changeitem.html#ChangeItem

      Parameters
      ----------

      other : QQuickGraphsBars.ChangeItem
        Passed on as a value: Qt reads the C++ QQuickGraphsBars::ChangeItem,
        which stays Python's own.
      """
      #  QQuickGraphsBars::ChangeItem::ChangeItem(const
      #      QQuickGraphsBars::ChangeItem &other)
      self._noteCreation(
          QQuickGraphsBars.ChangeItem, lambda: Rituals.callFrom(
              'QtGraphs', 'ritual_ZN16QQuickGraphsBars10ChangeItemC1ERKS0_',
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

  #  Qt's 'QList<QQuickGraphsBars::ChangeItem>': the list of
  #  QQuickGraphsBars::ChangeItem, which 'QList[ChangeItem]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  QQuickGraphsBars::ChangeItem.
  QList.createSpecialization(
      ChangeItem, 'value',
      make='ritual_list_make_QQuickGraphsBars__ChangeItem',
      add='ritual_list_add_QQuickGraphsBars__ChangeItem',
      size='ritual_list_size_QQuickGraphsBars__ChangeItem',
      at='ritual_list_at_QQuickGraphsBars__ChangeItem',
      drop='ritual_list_drop_QQuickGraphsBars__ChangeItem',
  )

  class ChangeRow(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickGraphsBars::ChangeRow: a plain Python object
    standing in front of one C++ QQuickGraphsBars::ChangeRow.

    C++ hands a QQuickGraphsBars::ChangeRow around as a copy, so every C++
    QQuickGraphsBars::ChangeRow behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQuickGraphsBars::ChangeRow yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickGraphsBars::ChangeRow that Python can read are attributes, 2 in
    all: 'series', 'row'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickGraphsBars::ChangeRow::~ChangeRow()': the destructor:
      Python removes its C++ QQuickGraphsBars::ChangeRow by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QQuickGraphsBars::ChangeRow is created at the first use, not by
      'QQuickGraphsBars::ChangeRow(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickGraphsBars::ChangeRow back gives a copy the
      ritual made for Python, in a new cute QQuickGraphsBars::ChangeRow.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickGraphsBars::ChangeRow'

    #  Qt's '~QQuickGraphsBars::ChangeRow()'. Naming it makes this a value
    #  class: Python owns every C++ QQuickGraphsBars::ChangeRow behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QQuickGraphsBars9ChangeRowD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickGraphsBars::ChangeRow, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    series = Field()
    row = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @series.GET
    def _getSeries(self) -> Optional[QBar3DSeries]:
      """
      Reads Qt's data member 'QBar3DSeries *
      QQuickGraphsBars::ChangeRow::series'.
      """
      #  reads the data member QBar3DSeries *
      #      QQuickGraphsBars::ChangeRow::series
      address = self.uglySide.call(
          'ritual_get_16QQuickGraphsBars9ChangeRow6series',
      )
      from . import QBar3DSeries
      return QBar3DSeries._cuteAt(address)

    @row.GET
    def _getRow(self) -> int:
      """
      Reads Qt's data member 'qsizetype QQuickGraphsBars::ChangeRow::row'.
      """
      #  reads the data member qsizetype QQuickGraphsBars::ChangeRow::row
      return self.uglySide.call(
          'ritual_get_16QQuickGraphsBars9ChangeRow3row',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @series.SET
    def _setSeries(self, value: QBar3DSeries) -> None:
      """
      Writes Qt's data member 'QBar3DSeries *
      QQuickGraphsBars::ChangeRow::series'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QBar3DSeries
      if not isinstance(value, (QBar3DSeries, NoneType)):
        raise TypeException('series', value, QBar3DSeries, NoneType)
      #  writes the data member QBar3DSeries *
      #      QQuickGraphsBars::ChangeRow::series
      self.uglySide.call(
          'ritual_set_16QQuickGraphsBars9ChangeRow6series',
          self._addressOf(value),
      )

    @row.SET
    def _setRow(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype QQuickGraphsBars::ChangeRow::row'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('row', value, int)
      #  writes the data member qsizetype QQuickGraphsBars::ChangeRow::row
      self.uglySide.call(
          'ritual_set_16QQuickGraphsBars9ChangeRow3row', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ChangeRow:
      """
      Gives a new QQuickGraphsBars::ChangeRow made by Qt's copy constructor:
      a C++ QQuickGraphsBars::ChangeRow of its own, which Python owns,
      holding what this one holds.
      """
      return QQuickGraphsBars.ChangeRow(self)

    def __deepcopy__(self, memo: dict) -> ChangeRow:
      """As '__copy__': C++ copies a QQuickGraphsBars::ChangeRow whole."""
      return QQuickGraphsBars.ChangeRow(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsBars::ChangeRow::ChangeRow()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphsbars-changerow.html#ChangeRow
      """
      #  QQuickGraphsBars::ChangeRow::ChangeRow()
      self._noteCreation(
          QQuickGraphsBars.ChangeRow, lambda: Rituals.callFrom(
              'QtGraphs', 'ritual_ZN16QQuickGraphsBars9ChangeRowC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickGraphsBars.ChangeRow) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsBars::ChangeRow::ChangeRow(const
      QQuickGraphsBars::ChangeRow &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphsbars-changerow.html#ChangeRow

      Parameters
      ----------

      other : QQuickGraphsBars.ChangeRow
        Passed on as a value: Qt reads the C++ QQuickGraphsBars::ChangeRow,
        which stays Python's own.
      """
      #  QQuickGraphsBars::ChangeRow::ChangeRow(const
      #      QQuickGraphsBars::ChangeRow &other)
      self._noteCreation(
          QQuickGraphsBars.ChangeRow, lambda: Rituals.callFrom(
              'QtGraphs', 'ritual_ZN16QQuickGraphsBars9ChangeRowC1ERKS0_',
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

  #  Qt's 'QList<QQuickGraphsBars::ChangeRow>': the list of
  #  QQuickGraphsBars::ChangeRow, which 'QList[ChangeRow]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  QQuickGraphsBars::ChangeRow.
  QList.createSpecialization(
      ChangeRow, 'value',
      make='ritual_list_make_QQuickGraphsBars__ChangeRow',
      add='ritual_list_add_QQuickGraphsBars__ChangeRow',
      size='ritual_list_size_QQuickGraphsBars__ChangeRow',
      at='ritual_list_at_QQuickGraphsBars__ChangeRow',
      drop='ritual_list_drop_QQuickGraphsBars__ChangeRow',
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
    Calls Qt's 'QString QQuickGraphsBars::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#tr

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
    #  QString QQuickGraphsBars::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtGraphs', 'ritual_ZN16QQuickGraphsBars2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(int, QBar3DSeries)
  @overload(int, NoneType)
  @overload(NoneType, QBar3DSeries)
  @overload(NoneType, NoneType)
  def appendSeriesFunc(
      list: Optional[int],
      series: Optional[QBar3DSeries],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsBars::appendSeriesFunc(QQmlListProperty<QBar3DSeries> *list,
    QBar3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#appendSeriesFunc

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QBar3DSeries>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    series : Optional[QBar3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::appendSeriesFunc(QQmlListProperty<QBar3DSeries>
    #      *list, QBar3DSeries *series)
    Rituals.callFrom(
        'QtGraphs',
        'ritual_ZN16QQuickGraphsBars16appendSeriesFuncEP16QQmlListPropertyI'
        '12QBar3DSeriesEPS1_',
        list, CuteMixin._addressOf(series),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def countSeriesFunc(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQuickGraphsBars::countSeriesFunc(QQmlListProperty<QBar3DSeries> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#countSeriesFunc

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QBar3DSeries>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  qsizetype
    #      QQuickGraphsBars::countSeriesFunc(QQmlListProperty<QBar3DSeries>
    #      *list)
    return Rituals.callFrom(
        'QtGraphs',
        'ritual_ZN16QQuickGraphsBars15countSeriesFuncEP16QQmlListPropertyI1'
        '2QBar3DSeriesE',
        list,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def atSeriesFunc(
      list: Optional[int],
      index: int,
  ) -> Optional[QBar3DSeries]:
    """
    Calls Qt's 'QBar3DSeries
    *QQuickGraphsBars::atSeriesFunc(QQmlListProperty<QBar3DSeries> *list,
    qsizetype index)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#atSeriesFunc

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QBar3DSeries>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QBar3DSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBar3DSeries
    #      *QQuickGraphsBars::atSeriesFunc(QQmlListProperty<QBar3DSeries>
    #      *list, qsizetype index)
    address = Rituals.callFrom(
        'QtGraphs',
        'ritual_ZN16QQuickGraphsBars12atSeriesFuncEP16QQmlListPropertyI12QB'
        'ar3DSeriesEx',
        list, index,
    )
    from . import QBar3DSeries
    return QBar3DSeries._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def clearSeriesFunc(list: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsBars::clearSeriesFunc(QQmlListProperty<QBar3DSeries> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#clearSeriesFunc

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QBar3DSeries>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQuickGraphsBars::clearSeriesFunc(QQmlListProperty<QBar3DSeries>
    #      *list)
    Rituals.callFrom(
        'QtGraphs',
        'ritual_ZN16QQuickGraphsBars15clearSeriesFuncEP16QQmlListPropertyI1'
        '2QBar3DSeriesE',
        list,
    )

  @staticmethod
  def invalidSelectionPosition() -> QPoint:
    """
    Calls Qt's 'QPoint QQuickGraphsBars::invalidSelectionPosition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#invalidSelectionPosition

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QQuickGraphsBars::invalidSelectionPosition()
    address = Rituals.callFrom(
        'QtGraphs',
        'ritual_ZN16QQuickGraphsBars24invalidSelectionPositionEv',
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickGraphsBars'
  #  The signals Qt declares in QQuickGraphsBars, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'rowAxisChanged', 'valueAxisChanged', 'columnAxisChanged',
      'multiSeriesUniformChanged', 'barThicknessChanged',
      'barSpacingChanged', 'barSpacingRelativeChanged',
      'barSeriesMarginChanged', 'meshFileNameChanged',
      'primarySeriesChanged', 'selectedSeriesChanged', 'floorLevelChanged',
      'sliceImageChanged',
  )

  #  A C++ QQuickGraphsBars Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickGraphsBars'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickGraphsBars, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_changeTracker = Field()
  m_changedItems = Field()
  m_changedRows = Field()
  m_primarySeries = Field()
  m_isMultiSeriesUniform = Field()
  m_isBarSpecRelative = Field()
  m_barThicknessRatio = Field()
  m_barSpacing = Field()
  m_floorLevel = Field()
  m_barSeriesMargin = Field()
  m_cachedRowCount = Field()
  m_cachedColumnCount = Field()
  m_minRow = Field()
  m_maxRow = Field()
  m_minCol = Field()
  m_maxCol = Field()
  m_newRows = Field()
  m_newCols = Field()
  m_maxSceneSize = Field()
  m_rowWidth = Field()
  m_columnDepth = Field()
  m_maxDimension = Field()
  m_scaleFactor = Field()
  m_xScaleFactor = Field()
  m_zScaleFactor = Field()
  m_cachedBarSeriesMargin = Field()
  m_cachedBarThickness = Field()
  m_cachedBarSpacing = Field()
  m_xScale = Field()
  m_yScale = Field()
  m_zScale = Field()
  m_vBackgroundMargin = Field()
  m_hBackgroundMargin = Field()
  m_hasNegativeValues = Field()
  m_noZeroInRange = Field()
  m_actualFloorLevel = Field()
  m_heightNormalizer = Field()
  m_backgroundAdjustment = Field()
  m_floorBackground = Field()
  m_floorBackgroundScale = Field()
  m_floorBackgroundRotation = Field()
  m_selectedBarSeries = Field()
  m_selectedBar = Field()
  m_selectedBarPos = Field()
  m_meshType = Field()
  m_smooth = Field()
  m_keepSeriesUniform = Field()
  m_hasHighlightTexture = Field()
  m_seriesScaleX = Field()
  m_seriesScaleZ = Field()
  m_seriesStep = Field()
  m_seriesStart = Field()
  m_zeroPosition = Field()
  m_visibleSeriesCount = Field()
  m_highlightTexture = Field()
  m_multiHighlightTexture = Field()
  m_selectionDirty = Field()
  m_grabresult = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_changeTracker.GET
  def _getM_changeTracker(self) -> Bars3DChangeBitField:
    """
    Reads Qt's data member 'Bars3DChangeBitField
    QQuickGraphsBars::m_changeTracker' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickGraphsBars. It keeps this object alive while it is held.
    """
    #  reads the data member Bars3DChangeBitField
    #      QQuickGraphsBars::m_changeTracker
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsBars15m_changeTracker',
    )
    from . import Bars3DChangeBitField
    return Bars3DChangeBitField._cuteInside(address, self)

  @m_changedItems.GET
  def _getM_changedItems(self) -> QList[ChangeItem]:
    """
    Reads Qt's data member 'QList<QQuickGraphsBars::ChangeItem>
    QQuickGraphsBars::m_changedItems' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickGraphsBars. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ChangeItem>
    #      QQuickGraphsBars::m_changedItems
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsBars14m_changedItems',
    )
    return QList[QQuickGraphsBars.ChangeItem]._cuteInside(address, self)

  @m_changedRows.GET
  def _getM_changedRows(self) -> QList[ChangeRow]:
    """
    Reads Qt's data member 'QList<QQuickGraphsBars::ChangeRow>
    QQuickGraphsBars::m_changedRows' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickGraphsBars. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ChangeRow> QQuickGraphsBars::m_changedRows
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsBars13m_changedRows',
    )
    return QList[QQuickGraphsBars.ChangeRow]._cuteInside(address, self)

  @m_primarySeries.GET
  def _getM_primarySeries(self) -> Optional[QBar3DSeries]:
    """
    Reads Qt's data member 'QBar3DSeries *
    QQuickGraphsBars::m_primarySeries'.
    """
    #  reads the data member QBar3DSeries * QQuickGraphsBars::m_primarySeries
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsBars15m_primarySeries',
    )
    from . import QBar3DSeries
    return QBar3DSeries._cuteAt(address)

  @m_isMultiSeriesUniform.GET
  def _getM_isMultiSeriesUniform(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsBars::m_isMultiSeriesUniform'.
    """
    #  reads the data member bool QQuickGraphsBars::m_isMultiSeriesUniform
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsBars22m_isMultiSeriesUniform',
    )

  @m_isBarSpecRelative.GET
  def _getM_isBarSpecRelative(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsBars::m_isBarSpecRelative'.
    """
    #  reads the data member bool QQuickGraphsBars::m_isBarSpecRelative
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsBars19m_isBarSpecRelative',
    )

  @m_barThicknessRatio.GET
  def _getM_barThicknessRatio(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsBars::m_barThicknessRatio'.
    """
    #  reads the data member float QQuickGraphsBars::m_barThicknessRatio
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsBars19m_barThicknessRatio',
    )

  @m_barSpacing.GET
  def _getM_barSpacing(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF QQuickGraphsBars::m_barSpacing' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickGraphsBars. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSizeF QQuickGraphsBars::m_barSpacing
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsBars12m_barSpacing',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @m_floorLevel.GET
  def _getM_floorLevel(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsBars::m_floorLevel'.
    """
    #  reads the data member float QQuickGraphsBars::m_floorLevel
    return self.uglySide.call('ritual_get_16QQuickGraphsBars12m_floorLevel')

  @m_barSeriesMargin.GET
  def _getM_barSeriesMargin(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF QQuickGraphsBars::m_barSeriesMargin' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickGraphsBars. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSizeF QQuickGraphsBars::m_barSeriesMargin
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsBars17m_barSeriesMargin',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @m_cachedRowCount.GET
  def _getM_cachedRowCount(self) -> int:
    """
    Reads Qt's data member 'qsizetype QQuickGraphsBars::m_cachedRowCount'.
    """
    #  reads the data member qsizetype QQuickGraphsBars::m_cachedRowCount
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsBars16m_cachedRowCount',
    )

  @m_cachedColumnCount.GET
  def _getM_cachedColumnCount(self) -> int:
    """
    Reads Qt's data member 'qsizetype QQuickGraphsBars::m_cachedColumnCount'.
    """
    #  reads the data member qsizetype QQuickGraphsBars::m_cachedColumnCount
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsBars19m_cachedColumnCount',
    )

  @m_minRow.GET
  def _getM_minRow(self) -> int:
    """
    Reads Qt's data member 'qsizetype QQuickGraphsBars::m_minRow'.
    """
    #  reads the data member qsizetype QQuickGraphsBars::m_minRow
    return self.uglySide.call('ritual_get_16QQuickGraphsBars8m_minRow')

  @m_maxRow.GET
  def _getM_maxRow(self) -> int:
    """
    Reads Qt's data member 'qsizetype QQuickGraphsBars::m_maxRow'.
    """
    #  reads the data member qsizetype QQuickGraphsBars::m_maxRow
    return self.uglySide.call('ritual_get_16QQuickGraphsBars8m_maxRow')

  @m_minCol.GET
  def _getM_minCol(self) -> int:
    """
    Reads Qt's data member 'qsizetype QQuickGraphsBars::m_minCol'.
    """
    #  reads the data member qsizetype QQuickGraphsBars::m_minCol
    return self.uglySide.call('ritual_get_16QQuickGraphsBars8m_minCol')

  @m_maxCol.GET
  def _getM_maxCol(self) -> int:
    """
    Reads Qt's data member 'qsizetype QQuickGraphsBars::m_maxCol'.
    """
    #  reads the data member qsizetype QQuickGraphsBars::m_maxCol
    return self.uglySide.call('ritual_get_16QQuickGraphsBars8m_maxCol')

  @m_newRows.GET
  def _getM_newRows(self) -> int:
    """
    Reads Qt's data member 'qsizetype QQuickGraphsBars::m_newRows'.
    """
    #  reads the data member qsizetype QQuickGraphsBars::m_newRows
    return self.uglySide.call('ritual_get_16QQuickGraphsBars9m_newRows')

  @m_newCols.GET
  def _getM_newCols(self) -> int:
    """
    Reads Qt's data member 'qsizetype QQuickGraphsBars::m_newCols'.
    """
    #  reads the data member qsizetype QQuickGraphsBars::m_newCols
    return self.uglySide.call('ritual_get_16QQuickGraphsBars9m_newCols')

  @m_maxSceneSize.GET
  def _getM_maxSceneSize(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsBars::m_maxSceneSize'.
    """
    #  reads the data member float QQuickGraphsBars::m_maxSceneSize
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsBars14m_maxSceneSize',
    )

  @m_rowWidth.GET
  def _getM_rowWidth(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsBars::m_rowWidth'.
    """
    #  reads the data member float QQuickGraphsBars::m_rowWidth
    return self.uglySide.call('ritual_get_16QQuickGraphsBars10m_rowWidth')

  @m_columnDepth.GET
  def _getM_columnDepth(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsBars::m_columnDepth'.
    """
    #  reads the data member float QQuickGraphsBars::m_columnDepth
    return self.uglySide.call('ritual_get_16QQuickGraphsBars13m_columnDepth')

  @m_maxDimension.GET
  def _getM_maxDimension(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsBars::m_maxDimension'.
    """
    #  reads the data member float QQuickGraphsBars::m_maxDimension
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsBars14m_maxDimension',
    )

  @m_scaleFactor.GET
  def _getM_scaleFactor(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsBars::m_scaleFactor'.
    """
    #  reads the data member float QQuickGraphsBars::m_scaleFactor
    return self.uglySide.call('ritual_get_16QQuickGraphsBars13m_scaleFactor')

  @m_xScaleFactor.GET
  def _getM_xScaleFactor(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsBars::m_xScaleFactor'.
    """
    #  reads the data member float QQuickGraphsBars::m_xScaleFactor
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsBars14m_xScaleFactor',
    )

  @m_zScaleFactor.GET
  def _getM_zScaleFactor(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsBars::m_zScaleFactor'.
    """
    #  reads the data member float QQuickGraphsBars::m_zScaleFactor
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsBars14m_zScaleFactor',
    )

  @m_cachedBarSeriesMargin.GET
  def _getM_cachedBarSeriesMargin(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF QQuickGraphsBars::m_cachedBarSeriesMargin'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickGraphsBars. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSizeF QQuickGraphsBars::m_cachedBarSeriesMargin
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsBars23m_cachedBarSeriesMargin',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @m_cachedBarThickness.GET
  def _getM_cachedBarThickness(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF QQuickGraphsBars::m_cachedBarThickness' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickGraphsBars. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSizeF QQuickGraphsBars::m_cachedBarThickness
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsBars20m_cachedBarThickness',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @m_cachedBarSpacing.GET
  def _getM_cachedBarSpacing(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF QQuickGraphsBars::m_cachedBarSpacing' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickGraphsBars. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSizeF QQuickGraphsBars::m_cachedBarSpacing
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsBars18m_cachedBarSpacing',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @m_xScale.GET
  def _getM_xScale(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsBars::m_xScale'.
    """
    #  reads the data member float QQuickGraphsBars::m_xScale
    return self.uglySide.call('ritual_get_16QQuickGraphsBars8m_xScale')

  @m_yScale.GET
  def _getM_yScale(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsBars::m_yScale'.
    """
    #  reads the data member float QQuickGraphsBars::m_yScale
    return self.uglySide.call('ritual_get_16QQuickGraphsBars8m_yScale')

  @m_zScale.GET
  def _getM_zScale(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsBars::m_zScale'.
    """
    #  reads the data member float QQuickGraphsBars::m_zScale
    return self.uglySide.call('ritual_get_16QQuickGraphsBars8m_zScale')

  @m_vBackgroundMargin.GET
  def _getM_vBackgroundMargin(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsBars::m_vBackgroundMargin'.
    """
    #  reads the data member float QQuickGraphsBars::m_vBackgroundMargin
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsBars19m_vBackgroundMargin',
    )

  @m_hBackgroundMargin.GET
  def _getM_hBackgroundMargin(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsBars::m_hBackgroundMargin'.
    """
    #  reads the data member float QQuickGraphsBars::m_hBackgroundMargin
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsBars19m_hBackgroundMargin',
    )

  @m_hasNegativeValues.GET
  def _getM_hasNegativeValues(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsBars::m_hasNegativeValues'.
    """
    #  reads the data member bool QQuickGraphsBars::m_hasNegativeValues
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsBars19m_hasNegativeValues',
    )

  @m_noZeroInRange.GET
  def _getM_noZeroInRange(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsBars::m_noZeroInRange'.
    """
    #  reads the data member bool QQuickGraphsBars::m_noZeroInRange
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsBars15m_noZeroInRange',
    )

  @m_actualFloorLevel.GET
  def _getM_actualFloorLevel(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsBars::m_actualFloorLevel'.
    """
    #  reads the data member float QQuickGraphsBars::m_actualFloorLevel
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsBars18m_actualFloorLevel',
    )

  @m_heightNormalizer.GET
  def _getM_heightNormalizer(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsBars::m_heightNormalizer'.
    """
    #  reads the data member float QQuickGraphsBars::m_heightNormalizer
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsBars18m_heightNormalizer',
    )

  @m_backgroundAdjustment.GET
  def _getM_backgroundAdjustment(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsBars::m_backgroundAdjustment'.
    """
    #  reads the data member float QQuickGraphsBars::m_backgroundAdjustment
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsBars22m_backgroundAdjustment',
    )

  @m_floorBackground.GET
  def _getM_floorBackground(self) -> Optional[QQuick3DModel]:
    """
    Reads Qt's data member 'QQuick3DModel *
    QQuickGraphsBars::m_floorBackground'.
    """
    #  reads the data member QQuick3DModel *
    #      QQuickGraphsBars::m_floorBackground
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsBars17m_floorBackground',
    )
    from ..QtQuick3D import QQuick3DModel
    return QQuick3DModel._cuteAt(address)

  @m_floorBackgroundScale.GET
  def _getM_floorBackgroundScale(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode *
    QQuickGraphsBars::m_floorBackgroundScale'.
    """
    #  reads the data member QQuick3DNode *
    #      QQuickGraphsBars::m_floorBackgroundScale
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsBars22m_floorBackgroundScale',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @m_floorBackgroundRotation.GET
  def _getM_floorBackgroundRotation(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode *
    QQuickGraphsBars::m_floorBackgroundRotation'.
    """
    #  reads the data member QQuick3DNode *
    #      QQuickGraphsBars::m_floorBackgroundRotation
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsBars25m_floorBackgroundRotation',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @m_selectedBarSeries.GET
  def _getM_selectedBarSeries(self) -> Optional[QBar3DSeries]:
    """
    Reads Qt's data member 'QBar3DSeries *
    QQuickGraphsBars::m_selectedBarSeries'.
    """
    #  reads the data member QBar3DSeries *
    #      QQuickGraphsBars::m_selectedBarSeries
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsBars19m_selectedBarSeries',
    )
    from . import QBar3DSeries
    return QBar3DSeries._cuteAt(address)

  @m_selectedBar.GET
  def _getM_selectedBar(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QQuickGraphsBars::m_selectedBar' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickGraphsBars. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPoint QQuickGraphsBars::m_selectedBar
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsBars13m_selectedBar',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_selectedBarPos.GET
  def _getM_selectedBarPos(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuickGraphsBars::m_selectedBarPos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickGraphsBars. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QQuickGraphsBars::m_selectedBarPos
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsBars16m_selectedBarPos',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_meshType.GET
  def _getM_meshType(self) -> QAbstract3DSeries.Mesh:
    """
    Reads Qt's data member 'QAbstract3DSeries::Mesh
    QQuickGraphsBars::m_meshType'.
    """
    #  reads the data member QAbstract3DSeries::Mesh
    #      QQuickGraphsBars::m_meshType
    return QAbstract3DSeries.Mesh(self.uglySide.call(
        'ritual_get_16QQuickGraphsBars10m_meshType',
    ))

  @m_smooth.GET
  def _getM_smooth(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsBars::m_smooth'.
    """
    #  reads the data member bool QQuickGraphsBars::m_smooth
    return self.uglySide.call('ritual_get_16QQuickGraphsBars8m_smooth')

  @m_keepSeriesUniform.GET
  def _getM_keepSeriesUniform(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsBars::m_keepSeriesUniform'.
    """
    #  reads the data member bool QQuickGraphsBars::m_keepSeriesUniform
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsBars19m_keepSeriesUniform',
    )

  @m_hasHighlightTexture.GET
  def _getM_hasHighlightTexture(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsBars::m_hasHighlightTexture'.
    """
    #  reads the data member bool QQuickGraphsBars::m_hasHighlightTexture
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsBars21m_hasHighlightTexture',
    )

  @m_seriesScaleX.GET
  def _getM_seriesScaleX(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsBars::m_seriesScaleX'.
    """
    #  reads the data member float QQuickGraphsBars::m_seriesScaleX
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsBars14m_seriesScaleX',
    )

  @m_seriesScaleZ.GET
  def _getM_seriesScaleZ(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsBars::m_seriesScaleZ'.
    """
    #  reads the data member float QQuickGraphsBars::m_seriesScaleZ
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsBars14m_seriesScaleZ',
    )

  @m_seriesStep.GET
  def _getM_seriesStep(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsBars::m_seriesStep'.
    """
    #  reads the data member float QQuickGraphsBars::m_seriesStep
    return self.uglySide.call('ritual_get_16QQuickGraphsBars12m_seriesStep')

  @m_seriesStart.GET
  def _getM_seriesStart(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsBars::m_seriesStart'.
    """
    #  reads the data member float QQuickGraphsBars::m_seriesStart
    return self.uglySide.call('ritual_get_16QQuickGraphsBars13m_seriesStart')

  @m_zeroPosition.GET
  def _getM_zeroPosition(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsBars::m_zeroPosition'.
    """
    #  reads the data member float QQuickGraphsBars::m_zeroPosition
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsBars14m_zeroPosition',
    )

  @m_visibleSeriesCount.GET
  def _getM_visibleSeriesCount(self) -> int:
    """
    Reads Qt's data member 'int QQuickGraphsBars::m_visibleSeriesCount'.
    """
    #  reads the data member int QQuickGraphsBars::m_visibleSeriesCount
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsBars20m_visibleSeriesCount',
    )

  @m_highlightTexture.GET
  def _getM_highlightTexture(self) -> Optional[QQuick3DTexture]:
    """
    Reads Qt's data member 'QQuick3DTexture *
    QQuickGraphsBars::m_highlightTexture'.
    """
    #  reads the data member QQuick3DTexture *
    #      QQuickGraphsBars::m_highlightTexture
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsBars18m_highlightTexture',
    )
    from ..QtQuick3D import QQuick3DTexture
    return QQuick3DTexture._cuteAt(address)

  @m_multiHighlightTexture.GET
  def _getM_multiHighlightTexture(self) -> Optional[QQuick3DTexture]:
    """
    Reads Qt's data member 'QQuick3DTexture *
    QQuickGraphsBars::m_multiHighlightTexture'.
    """
    #  reads the data member QQuick3DTexture *
    #      QQuickGraphsBars::m_multiHighlightTexture
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsBars23m_multiHighlightTexture',
    )
    from ..QtQuick3D import QQuick3DTexture
    return QQuick3DTexture._cuteAt(address)

  @m_selectionDirty.GET
  def _getM_selectionDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsBars::m_selectionDirty'.
    """
    #  reads the data member bool QQuickGraphsBars::m_selectionDirty
    return self.uglySide.call(
        'ritual_get_16QQuickGraphsBars16m_selectionDirty',
    )

  @m_grabresult.GET
  def _getM_grabresult(self) -> Optional[QImage]:
    """
    Reads Qt's data member 'QImage * QQuickGraphsBars::m_grabresult'.
    """
    #  reads the data member QImage * QQuickGraphsBars::m_grabresult
    address = self.uglySide.call(
        'ritual_get_16QQuickGraphsBars12m_grabresult',
    )
    from ..QtGui import QImage
    return QImage._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickGraphsBars::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickGraphsBars::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickGraphsBars10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def rowAxis(self) -> Optional[QCategory3DAxis]:
    """
    Calls Qt's 'QCategory3DAxis *QQuickGraphsBars::rowAxis() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#rowAxis

    Returns
    -------

    Optional[QCategory3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCategory3DAxis *QQuickGraphsBars::rowAxis() const
    address = self.uglySide.call('ritual_ZNK16QQuickGraphsBars7rowAxisEv')
    from . import QCategory3DAxis
    return QCategory3DAxis._cuteAt(address)

  def valueAxis(self) -> Optional[QValue3DAxis]:
    """
    Calls Qt's 'QValue3DAxis *QQuickGraphsBars::valueAxis() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#valueAxis

    Returns
    -------

    Optional[QValue3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QValue3DAxis *QQuickGraphsBars::valueAxis() const
    address = self.uglySide.call('ritual_ZNK16QQuickGraphsBars9valueAxisEv')
    from . import QValue3DAxis
    return QValue3DAxis._cuteAt(address)

  def columnAxis(self) -> Optional[QCategory3DAxis]:
    """
    Calls Qt's 'QCategory3DAxis *QQuickGraphsBars::columnAxis() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#columnAxis

    Returns
    -------

    Optional[QCategory3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCategory3DAxis *QQuickGraphsBars::columnAxis() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickGraphsBars10columnAxisEv',
    )
    from . import QCategory3DAxis
    return QCategory3DAxis._cuteAt(address)

  def isMultiSeriesUniform(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsBars::isMultiSeriesUniform() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#isMultiSeriesUniform
    """
    #  bool QQuickGraphsBars::isMultiSeriesUniform() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsBars20isMultiSeriesUniformEv',
    )

  def barThickness(self) -> float:
    """
    Calls Qt's 'float QQuickGraphsBars::barThickness() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#barThickness
    """
    #  float QQuickGraphsBars::barThickness() const
    return self.uglySide.call('ritual_ZNK16QQuickGraphsBars12barThicknessEv')

  def barSpacing(self) -> QSizeF:
    """
    Calls Qt's 'QSizeF QQuickGraphsBars::barSpacing() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#barSpacing

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QQuickGraphsBars::barSpacing() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickGraphsBars10barSpacingEv',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  def isBarSpacingRelative(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsBars::isBarSpacingRelative() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#isBarSpacingRelative
    """
    #  bool QQuickGraphsBars::isBarSpacingRelative() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsBars20isBarSpacingRelativeEv',
    )

  def barSeriesMargin(self) -> QSizeF:
    """
    Calls Qt's 'QSizeF QQuickGraphsBars::barSeriesMargin() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#barSeriesMargin

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QQuickGraphsBars::barSeriesMargin() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickGraphsBars15barSeriesMarginEv',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  def multiSeriesScaling(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsBars::multiSeriesScaling() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#multiSeriesScaling
    """
    #  bool QQuickGraphsBars::multiSeriesScaling() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsBars18multiSeriesScalingEv',
    )

  def floorLevel(self) -> float:
    """
    Calls Qt's 'float QQuickGraphsBars::floorLevel() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#floorLevel
    """
    #  float QQuickGraphsBars::floorLevel() const
    return self.uglySide.call('ritual_ZNK16QQuickGraphsBars10floorLevelEv')

  def primarySeries(self) -> Optional[QBar3DSeries]:
    """
    Calls Qt's 'QBar3DSeries *QQuickGraphsBars::primarySeries() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#primarySeries

    Returns
    -------

    Optional[QBar3DSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBar3DSeries *QQuickGraphsBars::primarySeries() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickGraphsBars13primarySeriesEv',
    )
    from . import QBar3DSeries
    return QBar3DSeries._cuteAt(address)

  def selectedSeries(self) -> Optional[QBar3DSeries]:
    """
    Calls Qt's 'QBar3DSeries *QQuickGraphsBars::selectedSeries() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#selectedSeries

    Returns
    -------

    Optional[QBar3DSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBar3DSeries *QQuickGraphsBars::selectedSeries() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickGraphsBars14selectedSeriesEv',
    )
    from . import QBar3DSeries
    return QBar3DSeries._cuteAt(address)

  def isSeriesVisualsDirty(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsBars::isSeriesVisualsDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#isSeriesVisualsDirty
    """
    #  bool QQuickGraphsBars::isSeriesVisualsDirty() const
    return self.uglySide.call(
        'ritual_ZNK16QQuickGraphsBars20isSeriesVisualsDirtyEv',
    )

  def isDataDirty(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsBars::isDataDirty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#isDataDirty
    """
    #  bool QQuickGraphsBars::isDataDirty() const
    return self.uglySide.call('ritual_ZNK16QQuickGraphsBars11isDataDirtyEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_changeTracker.SET
  def _setM_changeTracker(self, value: Bars3DChangeBitField) -> None:
    """
    Writes Qt's data member 'Bars3DChangeBitField
    QQuickGraphsBars::m_changeTracker'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import Bars3DChangeBitField
    if not isinstance(value, Bars3DChangeBitField):
      raise TypeException('m_changeTracker', value, Bars3DChangeBitField)
    #  writes the data member Bars3DChangeBitField
    #      QQuickGraphsBars::m_changeTracker
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars15m_changeTracker',
        self._valueOf(value),
    )

  @m_changedItems.SET
  def _setM_changedItems(self, value: QList[ChangeItem]) -> None:
    """
    Writes Qt's data member 'QList<QQuickGraphsBars::ChangeItem>
    QQuickGraphsBars::m_changedItems'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickGraphsBars.ChangeItem](value)
    if not isinstance(value, QList[QQuickGraphsBars.ChangeItem]):
      raise TypeException(
          'm_changedItems', value, QList[QQuickGraphsBars.ChangeItem])
    #  writes the data member QList<ChangeItem>
    #      QQuickGraphsBars::m_changedItems
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars14m_changedItems',
        self._valueOf(value),
    )

  @m_changedRows.SET
  def _setM_changedRows(self, value: QList[ChangeRow]) -> None:
    """
    Writes Qt's data member 'QList<QQuickGraphsBars::ChangeRow>
    QQuickGraphsBars::m_changedRows'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickGraphsBars.ChangeRow](value)
    if not isinstance(value, QList[QQuickGraphsBars.ChangeRow]):
      raise TypeException(
          'm_changedRows', value, QList[QQuickGraphsBars.ChangeRow])
    #  writes the data member QList<ChangeRow>
    #      QQuickGraphsBars::m_changedRows
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars13m_changedRows', self._valueOf(value),
    )

  @m_primarySeries.SET
  def _setM_primarySeries(self, value: QBar3DSeries) -> None:
    """
    Writes Qt's data member 'QBar3DSeries *
    QQuickGraphsBars::m_primarySeries'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QBar3DSeries
    if not isinstance(value, (QBar3DSeries, NoneType)):
      raise TypeException('m_primarySeries', value, QBar3DSeries, NoneType)
    #  writes the data member QBar3DSeries *
    #      QQuickGraphsBars::m_primarySeries
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars15m_primarySeries',
        self._addressOf(value),
    )

  @m_isMultiSeriesUniform.SET
  def _setM_isMultiSeriesUniform(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsBars::m_isMultiSeriesUniform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isMultiSeriesUniform', value, bool)
    #  writes the data member bool QQuickGraphsBars::m_isMultiSeriesUniform
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars22m_isMultiSeriesUniform', value,
    )

  @m_isBarSpecRelative.SET
  def _setM_isBarSpecRelative(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsBars::m_isBarSpecRelative'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isBarSpecRelative', value, bool)
    #  writes the data member bool QQuickGraphsBars::m_isBarSpecRelative
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars19m_isBarSpecRelative', value,
    )

  @m_barThicknessRatio.SET
  def _setM_barThicknessRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsBars::m_barThicknessRatio'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_barThicknessRatio', value, int, float)
    #  writes the data member float QQuickGraphsBars::m_barThicknessRatio
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars19m_barThicknessRatio', value,
    )

  @m_barSpacing.SET
  def _setM_barSpacing(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF QQuickGraphsBars::m_barSpacing'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('m_barSpacing', value, QSizeF)
    #  writes the data member QSizeF QQuickGraphsBars::m_barSpacing
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars12m_barSpacing', self._valueOf(value),
    )

  @m_floorLevel.SET
  def _setM_floorLevel(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsBars::m_floorLevel'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_floorLevel', value, int, float)
    #  writes the data member float QQuickGraphsBars::m_floorLevel
    self.uglySide.call('ritual_set_16QQuickGraphsBars12m_floorLevel', value)

  @m_barSeriesMargin.SET
  def _setM_barSeriesMargin(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF QQuickGraphsBars::m_barSeriesMargin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('m_barSeriesMargin', value, QSizeF)
    #  writes the data member QSizeF QQuickGraphsBars::m_barSeriesMargin
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars17m_barSeriesMargin',
        self._valueOf(value),
    )

  @m_cachedRowCount.SET
  def _setM_cachedRowCount(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QQuickGraphsBars::m_cachedRowCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_cachedRowCount', value, int)
    #  writes the data member qsizetype QQuickGraphsBars::m_cachedRowCount
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars16m_cachedRowCount', value,
    )

  @m_cachedColumnCount.SET
  def _setM_cachedColumnCount(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QQuickGraphsBars::m_cachedColumnCount'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_cachedColumnCount', value, int)
    #  writes the data member qsizetype QQuickGraphsBars::m_cachedColumnCount
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars19m_cachedColumnCount', value,
    )

  @m_minRow.SET
  def _setM_minRow(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QQuickGraphsBars::m_minRow'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_minRow', value, int)
    #  writes the data member qsizetype QQuickGraphsBars::m_minRow
    self.uglySide.call('ritual_set_16QQuickGraphsBars8m_minRow', value)

  @m_maxRow.SET
  def _setM_maxRow(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QQuickGraphsBars::m_maxRow'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxRow', value, int)
    #  writes the data member qsizetype QQuickGraphsBars::m_maxRow
    self.uglySide.call('ritual_set_16QQuickGraphsBars8m_maxRow', value)

  @m_minCol.SET
  def _setM_minCol(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QQuickGraphsBars::m_minCol'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_minCol', value, int)
    #  writes the data member qsizetype QQuickGraphsBars::m_minCol
    self.uglySide.call('ritual_set_16QQuickGraphsBars8m_minCol', value)

  @m_maxCol.SET
  def _setM_maxCol(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QQuickGraphsBars::m_maxCol'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxCol', value, int)
    #  writes the data member qsizetype QQuickGraphsBars::m_maxCol
    self.uglySide.call('ritual_set_16QQuickGraphsBars8m_maxCol', value)

  @m_newRows.SET
  def _setM_newRows(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QQuickGraphsBars::m_newRows'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_newRows', value, int)
    #  writes the data member qsizetype QQuickGraphsBars::m_newRows
    self.uglySide.call('ritual_set_16QQuickGraphsBars9m_newRows', value)

  @m_newCols.SET
  def _setM_newCols(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QQuickGraphsBars::m_newCols'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_newCols', value, int)
    #  writes the data member qsizetype QQuickGraphsBars::m_newCols
    self.uglySide.call('ritual_set_16QQuickGraphsBars9m_newCols', value)

  @m_maxSceneSize.SET
  def _setM_maxSceneSize(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsBars::m_maxSceneSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxSceneSize', value, int, float)
    #  writes the data member float QQuickGraphsBars::m_maxSceneSize
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars14m_maxSceneSize', value,
    )

  @m_rowWidth.SET
  def _setM_rowWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsBars::m_rowWidth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_rowWidth', value, int, float)
    #  writes the data member float QQuickGraphsBars::m_rowWidth
    self.uglySide.call('ritual_set_16QQuickGraphsBars10m_rowWidth', value)

  @m_columnDepth.SET
  def _setM_columnDepth(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsBars::m_columnDepth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_columnDepth', value, int, float)
    #  writes the data member float QQuickGraphsBars::m_columnDepth
    self.uglySide.call('ritual_set_16QQuickGraphsBars13m_columnDepth', value)

  @m_maxDimension.SET
  def _setM_maxDimension(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsBars::m_maxDimension'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxDimension', value, int, float)
    #  writes the data member float QQuickGraphsBars::m_maxDimension
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars14m_maxDimension', value,
    )

  @m_scaleFactor.SET
  def _setM_scaleFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsBars::m_scaleFactor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_scaleFactor', value, int, float)
    #  writes the data member float QQuickGraphsBars::m_scaleFactor
    self.uglySide.call('ritual_set_16QQuickGraphsBars13m_scaleFactor', value)

  @m_xScaleFactor.SET
  def _setM_xScaleFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsBars::m_xScaleFactor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_xScaleFactor', value, int, float)
    #  writes the data member float QQuickGraphsBars::m_xScaleFactor
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars14m_xScaleFactor', value,
    )

  @m_zScaleFactor.SET
  def _setM_zScaleFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsBars::m_zScaleFactor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_zScaleFactor', value, int, float)
    #  writes the data member float QQuickGraphsBars::m_zScaleFactor
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars14m_zScaleFactor', value,
    )

  @m_cachedBarSeriesMargin.SET
  def _setM_cachedBarSeriesMargin(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF
    QQuickGraphsBars::m_cachedBarSeriesMargin'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('m_cachedBarSeriesMargin', value, QSizeF)
    #  writes the data member QSizeF
    #      QQuickGraphsBars::m_cachedBarSeriesMargin
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars23m_cachedBarSeriesMargin',
        self._valueOf(value),
    )

  @m_cachedBarThickness.SET
  def _setM_cachedBarThickness(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF QQuickGraphsBars::m_cachedBarThickness'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('m_cachedBarThickness', value, QSizeF)
    #  writes the data member QSizeF QQuickGraphsBars::m_cachedBarThickness
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars20m_cachedBarThickness',
        self._valueOf(value),
    )

  @m_cachedBarSpacing.SET
  def _setM_cachedBarSpacing(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF QQuickGraphsBars::m_cachedBarSpacing'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('m_cachedBarSpacing', value, QSizeF)
    #  writes the data member QSizeF QQuickGraphsBars::m_cachedBarSpacing
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars18m_cachedBarSpacing',
        self._valueOf(value),
    )

  @m_xScale.SET
  def _setM_xScale(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsBars::m_xScale'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_xScale', value, int, float)
    #  writes the data member float QQuickGraphsBars::m_xScale
    self.uglySide.call('ritual_set_16QQuickGraphsBars8m_xScale', value)

  @m_yScale.SET
  def _setM_yScale(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsBars::m_yScale'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_yScale', value, int, float)
    #  writes the data member float QQuickGraphsBars::m_yScale
    self.uglySide.call('ritual_set_16QQuickGraphsBars8m_yScale', value)

  @m_zScale.SET
  def _setM_zScale(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsBars::m_zScale'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_zScale', value, int, float)
    #  writes the data member float QQuickGraphsBars::m_zScale
    self.uglySide.call('ritual_set_16QQuickGraphsBars8m_zScale', value)

  @m_vBackgroundMargin.SET
  def _setM_vBackgroundMargin(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsBars::m_vBackgroundMargin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_vBackgroundMargin', value, int, float)
    #  writes the data member float QQuickGraphsBars::m_vBackgroundMargin
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars19m_vBackgroundMargin', value,
    )

  @m_hBackgroundMargin.SET
  def _setM_hBackgroundMargin(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsBars::m_hBackgroundMargin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_hBackgroundMargin', value, int, float)
    #  writes the data member float QQuickGraphsBars::m_hBackgroundMargin
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars19m_hBackgroundMargin', value,
    )

  @m_hasNegativeValues.SET
  def _setM_hasNegativeValues(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsBars::m_hasNegativeValues'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasNegativeValues', value, bool)
    #  writes the data member bool QQuickGraphsBars::m_hasNegativeValues
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars19m_hasNegativeValues', value,
    )

  @m_noZeroInRange.SET
  def _setM_noZeroInRange(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsBars::m_noZeroInRange'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_noZeroInRange', value, bool)
    #  writes the data member bool QQuickGraphsBars::m_noZeroInRange
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars15m_noZeroInRange', value,
    )

  @m_actualFloorLevel.SET
  def _setM_actualFloorLevel(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsBars::m_actualFloorLevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_actualFloorLevel', value, int, float)
    #  writes the data member float QQuickGraphsBars::m_actualFloorLevel
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars18m_actualFloorLevel', value,
    )

  @m_heightNormalizer.SET
  def _setM_heightNormalizer(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsBars::m_heightNormalizer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_heightNormalizer', value, int, float)
    #  writes the data member float QQuickGraphsBars::m_heightNormalizer
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars18m_heightNormalizer', value,
    )

  @m_backgroundAdjustment.SET
  def _setM_backgroundAdjustment(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsBars::m_backgroundAdjustment'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_backgroundAdjustment', value, int, float)
    #  writes the data member float QQuickGraphsBars::m_backgroundAdjustment
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars22m_backgroundAdjustment', value,
    )

  @m_floorBackground.SET
  def _setM_floorBackground(self, value: QQuick3DModel) -> None:
    """
    Writes Qt's data member 'QQuick3DModel *
    QQuickGraphsBars::m_floorBackground'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DModel
    if not isinstance(value, (QQuick3DModel, NoneType)):
      raise TypeException(
          'm_floorBackground', value, QQuick3DModel, NoneType)
    #  writes the data member QQuick3DModel *
    #      QQuickGraphsBars::m_floorBackground
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars17m_floorBackground',
        self._addressOf(value),
    )

  @m_floorBackgroundScale.SET
  def _setM_floorBackgroundScale(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode *
    QQuickGraphsBars::m_floorBackgroundScale'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DNode
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException(
          'm_floorBackgroundScale', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode *
    #      QQuickGraphsBars::m_floorBackgroundScale
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars22m_floorBackgroundScale',
        self._addressOf(value),
    )

  @m_floorBackgroundRotation.SET
  def _setM_floorBackgroundRotation(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode *
    QQuickGraphsBars::m_floorBackgroundRotation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DNode
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException(
          'm_floorBackgroundRotation', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode *
    #      QQuickGraphsBars::m_floorBackgroundRotation
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars25m_floorBackgroundRotation',
        self._addressOf(value),
    )

  @m_selectedBarSeries.SET
  def _setM_selectedBarSeries(self, value: QBar3DSeries) -> None:
    """
    Writes Qt's data member 'QBar3DSeries *
    QQuickGraphsBars::m_selectedBarSeries'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QBar3DSeries
    if not isinstance(value, (QBar3DSeries, NoneType)):
      raise TypeException(
          'm_selectedBarSeries', value, QBar3DSeries, NoneType)
    #  writes the data member QBar3DSeries *
    #      QQuickGraphsBars::m_selectedBarSeries
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars19m_selectedBarSeries',
        self._addressOf(value),
    )

  @m_selectedBar.SET
  def _setM_selectedBar(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QQuickGraphsBars::m_selectedBar'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_selectedBar', value, QPoint)
    #  writes the data member QPoint QQuickGraphsBars::m_selectedBar
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars13m_selectedBar', self._valueOf(value),
    )

  @m_selectedBarPos.SET
  def _setM_selectedBarPos(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuickGraphsBars::m_selectedBarPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_selectedBarPos', value, QVector3D)
    #  writes the data member QVector3D QQuickGraphsBars::m_selectedBarPos
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars16m_selectedBarPos',
        self._valueOf(value),
    )

  @m_meshType.SET
  def _setM_meshType(self, value: QAbstract3DSeries.Mesh) -> None:
    """
    Writes Qt's data member 'QAbstract3DSeries::Mesh
    QQuickGraphsBars::m_meshType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QAbstract3DSeries.Mesh):
      raise TypeException('m_meshType', value, QAbstract3DSeries.Mesh)
    #  writes the data member QAbstract3DSeries::Mesh
    #      QQuickGraphsBars::m_meshType
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars10m_meshType', value.value,
    )

  @m_smooth.SET
  def _setM_smooth(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsBars::m_smooth'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_smooth', value, bool)
    #  writes the data member bool QQuickGraphsBars::m_smooth
    self.uglySide.call('ritual_set_16QQuickGraphsBars8m_smooth', value)

  @m_keepSeriesUniform.SET
  def _setM_keepSeriesUniform(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsBars::m_keepSeriesUniform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_keepSeriesUniform', value, bool)
    #  writes the data member bool QQuickGraphsBars::m_keepSeriesUniform
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars19m_keepSeriesUniform', value,
    )

  @m_hasHighlightTexture.SET
  def _setM_hasHighlightTexture(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsBars::m_hasHighlightTexture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasHighlightTexture', value, bool)
    #  writes the data member bool QQuickGraphsBars::m_hasHighlightTexture
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars21m_hasHighlightTexture', value,
    )

  @m_seriesScaleX.SET
  def _setM_seriesScaleX(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsBars::m_seriesScaleX'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_seriesScaleX', value, int, float)
    #  writes the data member float QQuickGraphsBars::m_seriesScaleX
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars14m_seriesScaleX', value,
    )

  @m_seriesScaleZ.SET
  def _setM_seriesScaleZ(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsBars::m_seriesScaleZ'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_seriesScaleZ', value, int, float)
    #  writes the data member float QQuickGraphsBars::m_seriesScaleZ
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars14m_seriesScaleZ', value,
    )

  @m_seriesStep.SET
  def _setM_seriesStep(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsBars::m_seriesStep'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_seriesStep', value, int, float)
    #  writes the data member float QQuickGraphsBars::m_seriesStep
    self.uglySide.call('ritual_set_16QQuickGraphsBars12m_seriesStep', value)

  @m_seriesStart.SET
  def _setM_seriesStart(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsBars::m_seriesStart'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_seriesStart', value, int, float)
    #  writes the data member float QQuickGraphsBars::m_seriesStart
    self.uglySide.call('ritual_set_16QQuickGraphsBars13m_seriesStart', value)

  @m_zeroPosition.SET
  def _setM_zeroPosition(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsBars::m_zeroPosition'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_zeroPosition', value, int, float)
    #  writes the data member float QQuickGraphsBars::m_zeroPosition
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars14m_zeroPosition', value,
    )

  @m_visibleSeriesCount.SET
  def _setM_visibleSeriesCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickGraphsBars::m_visibleSeriesCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_visibleSeriesCount', value, int)
    #  writes the data member int QQuickGraphsBars::m_visibleSeriesCount
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars20m_visibleSeriesCount', value,
    )

  @m_highlightTexture.SET
  def _setM_highlightTexture(self, value: QQuick3DTexture) -> None:
    """
    Writes Qt's data member 'QQuick3DTexture *
    QQuickGraphsBars::m_highlightTexture'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DTexture
    if not isinstance(value, (QQuick3DTexture, NoneType)):
      raise TypeException(
          'm_highlightTexture', value, QQuick3DTexture, NoneType)
    #  writes the data member QQuick3DTexture *
    #      QQuickGraphsBars::m_highlightTexture
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars18m_highlightTexture',
        self._addressOf(value),
    )

  @m_multiHighlightTexture.SET
  def _setM_multiHighlightTexture(self, value: QQuick3DTexture) -> None:
    """
    Writes Qt's data member 'QQuick3DTexture *
    QQuickGraphsBars::m_multiHighlightTexture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DTexture
    if not isinstance(value, (QQuick3DTexture, NoneType)):
      raise TypeException(
          'm_multiHighlightTexture', value, QQuick3DTexture, NoneType)
    #  writes the data member QQuick3DTexture *
    #      QQuickGraphsBars::m_multiHighlightTexture
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars23m_multiHighlightTexture',
        self._addressOf(value),
    )

  @m_selectionDirty.SET
  def _setM_selectionDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsBars::m_selectionDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_selectionDirty', value, bool)
    #  writes the data member bool QQuickGraphsBars::m_selectionDirty
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars16m_selectionDirty', value,
    )

  @m_grabresult.SET
  def _setM_grabresult(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage * QQuickGraphsBars::m_grabresult'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if not isinstance(value, (QImage, NoneType)):
      raise TypeException('m_grabresult', value, QImage, NoneType)
    #  writes the data member QImage * QQuickGraphsBars::m_grabresult
    self.uglySide.call(
        'ritual_set_16QQuickGraphsBars12m_grabresult',
        self._addressOf(value),
    )

  @overload(QCategory3DAxis)
  @overload(NoneType)
  def setRowAxis(self, axis: Optional[QCategory3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::setRowAxis(QCategory3DAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#setRowAxis

    Parameters
    ----------

    axis : Optional[QCategory3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::setRowAxis(QCategory3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars10setRowAxisEP15QCategory3DAxis',
        self._addressOf(axis),
    )

  @overload(QValue3DAxis)
  @overload(NoneType)
  def setValueAxis(self, axis: Optional[QValue3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::setValueAxis(QValue3DAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#setValueAxis

    Parameters
    ----------

    axis : Optional[QValue3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::setValueAxis(QValue3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars12setValueAxisEP12QValue3DAxis',
        self._addressOf(axis),
    )

  @overload(QCategory3DAxis)
  @overload(NoneType)
  def setColumnAxis(self, axis: Optional[QCategory3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::setColumnAxis(QCategory3DAxis *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#setColumnAxis

    Parameters
    ----------

    axis : Optional[QCategory3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::setColumnAxis(QCategory3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars13setColumnAxisEP15QCategory3DAxis',
        self._addressOf(axis),
    )

  @overload(bool)
  def setMultiSeriesUniform(self, uniform: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::setMultiSeriesUniform(bool uniform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#setMultiSeriesUniform

    Parameters
    ----------

    uniform : bool
      Passed on as it is.
    """
    #  void QQuickGraphsBars::setMultiSeriesUniform(bool uniform)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars21setMultiSeriesUniformEb', uniform,
    )

  @overload(float)
  def setBarThickness(self, thicknessRatio: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::setBarThickness(float
    thicknessRatio)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#setBarThickness

    Parameters
    ----------

    thicknessRatio : float
      Passed on as it is.
    """
    #  void QQuickGraphsBars::setBarThickness(float thicknessRatio)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars15setBarThicknessEf', thicknessRatio,
    )

  @overload(QSizeF)
  def setBarSpacing(self, spacing: QSizeF) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::setBarSpacing(QSizeF spacing)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#setBarSpacing

    Parameters
    ----------

    spacing : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  void QQuickGraphsBars::setBarSpacing(QSizeF spacing)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars13setBarSpacingE6QSizeF',
        self._valueOf(spacing),
    )

  @overload(bool)
  def setBarSpacingRelative(self, relative: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::setBarSpacingRelative(bool relative)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#setBarSpacingRelative

    Parameters
    ----------

    relative : bool
      Passed on as it is.
    """
    #  void QQuickGraphsBars::setBarSpacingRelative(bool relative)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars21setBarSpacingRelativeEb', relative,
    )

  @overload(QSizeF)
  def setBarSeriesMargin(self, margin: QSizeF) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::setBarSeriesMargin(QSizeF margin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#setBarSeriesMargin

    Parameters
    ----------

    margin : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  void QQuickGraphsBars::setBarSeriesMargin(QSizeF margin)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars18setBarSeriesMarginE6QSizeF',
        self._valueOf(margin),
    )

  @overload(bool)
  def setMultiSeriesScaling(self, uniform: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::setMultiSeriesScaling(bool uniform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#setMultiSeriesScaling

    Parameters
    ----------

    uniform : bool
      Passed on as it is.
    """
    #  void QQuickGraphsBars::setMultiSeriesScaling(bool uniform)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars21setMultiSeriesScalingEb', uniform,
    )

  @overload()
  @overload(float)
  @overload(float, QSizeF)
  @overload(float, QSizeF, bool)
  def setBarSpecs(
      self,
      thicknessRatio: float = 1.0,
      spacing: Optional[QSizeF] = None,
      relative: bool = True,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::setBarSpecs(float thicknessRatio,
    QSizeF spacing, bool relative)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#setBarSpecs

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
    #  void QQuickGraphsBars::setBarSpecs(float thicknessRatio, QSizeF
    #      spacing, bool relative)
    if spacing is None:
      from ..QtCore import QSizeF
      spacing = QSizeF(1.0, 1.0)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars11setBarSpecsEf6QSizeFb',
        thicknessRatio, self._valueOf(spacing), relative,
    )

  @overload(float)
  def setFloorLevel(self, level: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::setFloorLevel(float level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#setFloorLevel

    Parameters
    ----------

    level : float
      Passed on as it is.
    """
    #  void QQuickGraphsBars::setFloorLevel(float level)
    self.uglySide.call('ritual_ZN16QQuickGraphsBars13setFloorLevelEf', level)

  @overload(QBar3DSeries)
  @overload(NoneType)
  def setPrimarySeries(self, series: Optional[QBar3DSeries]) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::setPrimarySeries(QBar3DSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#setPrimarySeries

    Parameters
    ----------

    series : Optional[QBar3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::setPrimarySeries(QBar3DSeries *series)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars16setPrimarySeriesEP12QBar3DSeries',
        self._addressOf(series),
    )

  @overload(QtGraphs3D.SelectionFlags)
  def setSelectionMode(self, mode: QtGraphs3D.SelectionFlags) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsBars::setSelectionMode(QtGraphs3D::SelectionFlags mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#setSelectionMode

    Parameters
    ----------

    mode : QtGraphs3D.SelectionFlags
      Passed on as its number.
    """
    #  void QQuickGraphsBars::setSelectionMode(QtGraphs3D::SelectionFlags
    #      mode)
    ritual = (
        'ritual_ZN16QQuickGraphsBars16setSelectionModeE6QFlagsIN10QtGraphs3'
        'D13SelectionFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsBars16setSelectionModeE6QFlagsIN10QtG'
          'raphs3D13SelectionFlagEE')
    self.uglySide.call(ritual, mode.value)

  @overload(QPoint, QBar3DSeries, bool)
  @overload(QPoint, NoneType, bool)
  def setSelectedBar(
      self,
      coord: QPoint,
      series: Optional[QBar3DSeries],
      enterSlice: bool,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::setSelectedBar(QPoint coord,
    QBar3DSeries *series, bool enterSlice)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#setSelectedBar

    Parameters
    ----------

    coord : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    series : Optional[QBar3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    enterSlice : bool
      Passed on as it is.
    """
    #  void QQuickGraphsBars::setSelectedBar(QPoint coord, QBar3DSeries
    #      *series, bool enterSlice)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars14setSelectedBarE6QPointP12QBar3DSeries'
        'b',
        self._valueOf(coord), self._addressOf(series), enterSlice,
    )

  @overload(bool)
  def setSeriesVisualsDirty(self, dirty: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::setSeriesVisualsDirty(bool dirty)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#setSeriesVisualsDirty

    Parameters
    ----------

    dirty : bool
      Passed on as it is.
    """
    #  void QQuickGraphsBars::setSeriesVisualsDirty(bool dirty)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars21setSeriesVisualsDirtyEb', dirty,
    )

  @overload(bool)
  def setDataDirty(self, dirty: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::setDataDirty(bool dirty)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#setDataDirty

    Parameters
    ----------

    dirty : bool
      Passed on as it is.
    """
    #  void QQuickGraphsBars::setDataDirty(bool dirty)
    self.uglySide.call('ritual_ZN16QQuickGraphsBars12setDataDirtyEb', dirty)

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
    'QQuickGraphsBars::QQuickGraphsBars(QQuickItem *parent)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#QQuickGraphsBars

    Parameters
    ----------

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickGraphsBars::QQuickGraphsBars(QQuickItem *parent)
    self._noteCreation(QQuickGraphsBars, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN16QQuickGraphsBarsC1EP10QQuickItem',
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

  @overload(QBar3DSeries)
  @overload(NoneType)
  def addSeries(self, series: Optional[QBar3DSeries]) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::addSeries(QBar3DSeries *series)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#addSeries

    Parameters
    ----------

    series : Optional[QBar3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::addSeries(QBar3DSeries *series)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars9addSeriesEP12QBar3DSeries',
        self._addressOf(series),
    )

  @overload(QBar3DSeries)
  @overload(NoneType)
  def removeSeries(self, series: Optional[QBar3DSeries]) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::removeSeries(QBar3DSeries *series)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#removeSeries

    Parameters
    ----------

    series : Optional[QBar3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::removeSeries(QBar3DSeries *series)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars12removeSeriesEP12QBar3DSeries',
        self._addressOf(series),
    )

  @overload(int, QBar3DSeries)
  @overload(int, NoneType)
  def insertSeries(self, index: int, series: Optional[QBar3DSeries]) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::insertSeries(qsizetype index,
    QBar3DSeries *series)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#insertSeries

    Parameters
    ----------

    index : int
      Passed on as it is.

    series : Optional[QBar3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::insertSeries(qsizetype index, QBar3DSeries
    #      *series)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars12insertSeriesExP12QBar3DSeries',
        index, self._addressOf(series),
    )

  def clearSelection(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::clearSelection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#clearSelection
    """
    #  void QQuickGraphsBars::clearSelection()
    ritual = 'ritual_ZN16QQuickGraphsBars14clearSelectionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsBars14clearSelectionEv'
    self.uglySide.call(ritual)

  @overload(QAbstract3DAxis.AxisOrientation, bool)
  def handleAxisAutoAdjustRangeChangedInOrientation(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      autoAdjust: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsBars::handleAxisAutoAdjustRangeChangedInOrientation(
    QAbstract3DAxis::AxisOrientation orientation, bool autoAdjust)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    autoAdjust : bool
      Passed on as it is.
    """
    #  void QQuickGraphsBars::handleAxisAutoAdjustRangeChangedInOrientation(
    #      QAbstract3DAxis::AxisOrientation orientation, bool autoAdjust)
    ritual = (
        'ritual_ZN16QQuickGraphsBars45handleAxisAutoAdjustRangeChangedInOri'
        'entationEN15QAbstract3DAxis15AxisOrientationEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsBars45handleAxisAutoAdjustRangeChange'
          'dInOrientationEN15QAbstract3DAxis15AxisOrientationEb')
    self.uglySide.call(ritual, orientation.value, autoAdjust)

  @overload(QObject)
  @overload(NoneType)
  def handleSeriesVisibilityChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsBars::handleSeriesVisibilityChangedBySender(QObject
    *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::handleSeriesVisibilityChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN16QQuickGraphsBars37handleSeriesVisibilityChangedBySender'
        'EP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsBars37handleSeriesVisibilityChangedBy'
          'SenderEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(bool, QObject)
  @overload(bool, NoneType)
  def handleItemLabelVisibleChangedBySender(
      self,
      visible: bool,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsBars::handleItemLabelVisibleChangedBySender(bool visible,
    QObject *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html

    Parameters
    ----------

    visible : bool
      Passed on as it is.

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::handleItemLabelVisibleChangedBySender(bool
    #      visible, QObject *sender)
    ritual = (
        'ritual_ZN16QQuickGraphsBars37handleItemLabelVisibleChangedBySender'
        'EbP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsBars37handleItemLabelVisibleChangedBy'
          'SenderEbP7QObject')
    self.uglySide.call(ritual, visible, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleAxisRangeChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::handleAxisRangeChangedBySender(QObject
    *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::handleAxisRangeChangedBySender(QObject *sender)
    ritual = (
        'ritual_ZN16QQuickGraphsBars30handleAxisRangeChangedBySenderEP7QObj'
        'ect')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsBars30handleAxisRangeChangedBySenderE'
          'P7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  def adjustAxisRanges(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::adjustAxisRanges()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#adjustAxisRanges
    """
    #  void QQuickGraphsBars::adjustAxisRanges()
    ritual = 'ritual_ZN16QQuickGraphsBars16adjustAxisRangesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsBars16adjustAxisRangesEv'
    self.uglySide.call(ritual)

  def handleLightingModeChanged(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::handleLightingModeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#handleLightingModeChanged
    """
    #  void QQuickGraphsBars::handleLightingModeChanged()
    ritual = 'ritual_ZN16QQuickGraphsBars25handleLightingModeChangedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsBars25handleLightingModeChangedEv'
    self.uglySide.call(ritual)

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def handleMultiAxisChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::handleMultiAxisChanged(QAbstract3DAxis
    *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#handleMultiAxisChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::handleMultiAxisChanged(QAbstract3DAxis *axis)
    ritual = (
        'ritual_ZN16QQuickGraphsBars22handleMultiAxisChangedEP15QAbstract3D'
        'Axis')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsBars22handleMultiAxisChangedEP15QAbst'
          'ract3DAxis')
    self.uglySide.call(ritual, self._addressOf(axis))

  def barSeriesList(self) -> QList[QBar3DSeries]:
    """
    Calls Qt's 'QList<QBar3DSeries *> QQuickGraphsBars::barSeriesList()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#barSeriesList

    Returns
    -------

    QList[QBar3DSeries]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QBar3DSeries *> QQuickGraphsBars::barSeriesList()
    address = self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars13barSeriesListEv',
    )
    from . import QBar3DSeries
    return QList[QBar3DSeries]._cuteOwning(address)

  @overload(int, QtGraphs3D.SliceCaptureType)
  def renderSliceToImage(
      self,
      requestedIndex: int,
      sliceType: QtGraphs3D.SliceCaptureType,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::renderSliceToImage(int requestedIndex,
    QtGraphs3D::SliceCaptureType sliceType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#renderSliceToImage

    Parameters
    ----------

    requestedIndex : int
      Passed on as it is.

    sliceType : QtGraphs3D.SliceCaptureType
      Passed on as its number.
    """
    #  void QQuickGraphsBars::renderSliceToImage(int requestedIndex,
    #      QtGraphs3D::SliceCaptureType sliceType)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars18renderSliceToImageEiN10QtGraphs3D16Sl'
        'iceCaptureTypeE',
        requestedIndex, sliceType.value,
    )

  @overload(int, QtGraphs3D.SliceCaptureType, QUrl)
  def renderSliceToImage(
      self,
      requestedIndex: int,
      sliceType: QtGraphs3D.SliceCaptureType,
      filePath: QUrl,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::renderSliceToImage(int requestedIndex,
    QtGraphs3D::SliceCaptureType sliceType, const QUrl &filePath)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#renderSliceToImage

    Parameters
    ----------

    requestedIndex : int
      Passed on as it is.

    sliceType : QtGraphs3D.SliceCaptureType
      Passed on as its number.

    filePath : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQuickGraphsBars::renderSliceToImage(int requestedIndex,
    #      QtGraphs3D::SliceCaptureType sliceType, const QUrl &filePath)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars18renderSliceToImageEiN10QtGraphs3D16Sl'
        'iceCaptureTypeERK4QUrl',
        requestedIndex, sliceType.value, self._valueOf(filePath),
    )

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#componentComplete
    """
    #  void QQuickGraphsBars::componentComplete()
    ritual = 'ritual_ZN16QQuickGraphsBars17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsBars17componentCompleteEv'
    self.uglySide.call(ritual)

  def synchData(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::synchData()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#synchData
    """
    #  void QQuickGraphsBars::synchData()
    ritual = 'ritual_ZN16QQuickGraphsBars9synchDataEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsBars9synchDataEv'
    self.uglySide.call(ritual)

  def updateFloor(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::updateFloor()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#updateFloor
    """
    #  void QQuickGraphsBars::updateFloor()
    self.uglySide.call('ritual_ZN16QQuickGraphsBars11updateFloorEv')

  def updateParameters(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::updateParameters()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#updateParameters
    """
    #  void QQuickGraphsBars::updateParameters()
    self.uglySide.call('ritual_ZN16QQuickGraphsBars16updateParametersEv')

  @overload(float)
  def updateFloorLevel(self, level: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::updateFloorLevel(float level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#updateFloorLevel

    Parameters
    ----------

    level : float
      Passed on as it is.
    """
    #  void QQuickGraphsBars::updateFloorLevel(float level)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars16updateFloorLevelEf', level,
    )

  def updateGraph(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::updateGraph()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#updateGraph
    """
    #  void QQuickGraphsBars::updateGraph()
    ritual = 'ritual_ZN16QQuickGraphsBars11updateGraphEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsBars11updateGraphEv'
    self.uglySide.call(ritual)

  @overload(float, float)
  def updateAxisRange(self, min: float, max: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::updateAxisRange(float min, float
    max)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#updateAxisRange

    Parameters
    ----------

    min : float
      Passed on as it is.

    max : float
      Passed on as it is.
    """
    #  void QQuickGraphsBars::updateAxisRange(float min, float max)
    ritual = 'ritual_ZN16QQuickGraphsBars15updateAxisRangeEff'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsBars15updateAxisRangeEff'
    self.uglySide.call(ritual, min, max)

  @overload(bool)
  def updateAxisReversed(self, enable: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::updateAxisReversed(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#updateAxisReversed

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QQuickGraphsBars::updateAxisReversed(bool enable)
    ritual = 'ritual_ZN16QQuickGraphsBars18updateAxisReversedEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsBars18updateAxisReversedEb'
    self.uglySide.call(ritual, enable)

  def updateLightStrength(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::updateLightStrength()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#updateLightStrength
    """
    #  void QQuickGraphsBars::updateLightStrength()
    ritual = 'ritual_ZN16QQuickGraphsBars19updateLightStrengthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsBars19updateLightStrengthEv'
    self.uglySide.call(ritual)

  def calculateSceneScalingFactors(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::calculateSceneScalingFactors()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#calculateSceneScalingFactors
    """
    #  void QQuickGraphsBars::calculateSceneScalingFactors()
    ritual = 'ritual_ZN16QQuickGraphsBars28calculateSceneScalingFactorsEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsBars28calculateSceneScalingFactorsEv')
    self.uglySide.call(ritual)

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
    QQuickGraphsBars::calculateCategoryLabelPosition(QAbstract3DAxis *axis,
    QVector3D labelPosition, int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html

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
    #      QQuickGraphsBars::calculateCategoryLabelPosition(QAbstract3DAxis
    #      *axis, QVector3D labelPosition, int index)
    ritual = (
        'ritual_ZN16QQuickGraphsBars30calculateCategoryLabelPositionEP15QAb'
        'stract3DAxis9QVector3Di')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsBars30calculateCategoryLabelPositionE'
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
    QQuickGraphsBars::calculateCategoryGridLinePosition(QAbstract3DAxis
    *axis, int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    index : int
      Passed on as it is.
    """
    #  float QQuickGraphsBars::calculateCategoryGridLinePosition(
    #      QAbstract3DAxis *axis, int index)
    ritual = (
        'ritual_ZN16QQuickGraphsBars33calculateCategoryGridLinePositionEP15'
        'QAbstract3DAxisi')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsBars33calculateCategoryGridLinePositi'
          'onEP15QAbstract3DAxisi')
    return self.uglySide.call(ritual, self._addressOf(axis), index)

  def createSliceView(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::createSliceView()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#createSliceView
    """
    #  void QQuickGraphsBars::createSliceView()
    ritual = 'ritual_ZN16QQuickGraphsBars15createSliceViewEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsBars15createSliceViewEv'
    self.uglySide.call(ritual)

  def toggleSliceGraph(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::toggleSliceGraph()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#toggleSliceGraph
    """
    #  void QQuickGraphsBars::toggleSliceGraph()
    ritual = 'ritual_ZN16QQuickGraphsBars16toggleSliceGraphEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsBars16toggleSliceGraphEv'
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
    QQuickGraphsBars::handleLabelCountChanged(QQuick3DRepeater *repeater,
    QColor axisLabelColor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#handleLabelCountChanged

    Parameters
    ----------

    repeater : Optional[QQuick3DRepeater]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    axisLabelColor : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickGraphsBars::handleLabelCountChanged(QQuick3DRepeater
    #      *repeater, QColor axisLabelColor)
    ritual = (
        'ritual_ZN16QQuickGraphsBars23handleLabelCountChangedEP16QQuick3DRe'
        'peater6QColor')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsBars23handleLabelCountChangedEP16QQui'
          'ck3DRepeater6QColor')
    self.uglySide.call(
        ritual, self._addressOf(repeater), self._valueOf(axisLabelColor),
    )

  @overload(QtGraphs3D.SelectionFlags)
  def updateSelectionMode(self, mode: QtGraphs3D.SelectionFlags) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsBars::updateSelectionMode(QtGraphs3D::SelectionFlags mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#updateSelectionMode

    Parameters
    ----------

    mode : QtGraphs3D.SelectionFlags
      Passed on as its number.
    """
    #  void QQuickGraphsBars::updateSelectionMode(QtGraphs3D::SelectionFlags
    #      mode)
    ritual = (
        'ritual_ZN16QQuickGraphsBars19updateSelectionModeE6QFlagsIN10QtGrap'
        'hs3D13SelectionFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsBars19updateSelectionModeE6QFlagsIN10'
          'QtGraphs3D13SelectionFlagEE')
    self.uglySide.call(ritual, mode.value)

  @overload(QPointF)
  def doPicking(self, position: QPointF) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsBars::doPicking(QPointF position)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#doPicking

    Parameters
    ----------

    position : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  bool QQuickGraphsBars::doPicking(QPointF position)
    ritual = 'ritual_ZN16QQuickGraphsBars9doPickingE7QPointF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsBars9doPickingE7QPointF'
    return self.uglySide.call(ritual, self._valueOf(position, 'QPointF'))

  @overload(QVector3D, QVector3D)
  def doRayPicking(self, origin: QVector3D, direction: QVector3D) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsBars::doRayPicking(QVector3D origin,
    QVector3D direction)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#doRayPicking

    Parameters
    ----------

    origin : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    direction : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  bool QQuickGraphsBars::doRayPicking(QVector3D origin, QVector3D
    #      direction)
    ritual = 'ritual_ZN16QQuickGraphsBars12doRayPickingE9QVector3DS0_'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickGraphsBars12doRayPickingE9QVector3DS0_'
    return self.uglySide.call(
        ritual, self._valueOf(origin), self._valueOf(direction),
    )

  @overload(QAbstract3DAxis.AxisOrientation)
  def createDefaultAxis(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
  ) -> Optional[QAbstract3DAxis]:
    """
    Calls Qt's 'QAbstract3DAxis
    *QQuickGraphsBars::createDefaultAxis(QAbstract3DAxis::AxisOrientation
    orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#createDefaultAxis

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
    #  QAbstract3DAxis *QQuickGraphsBars::createDefaultAxis(QAbstract3DAxis::
    #      AxisOrientation orientation)
    ritual = (
        'ritual_ZN16QQuickGraphsBars17createDefaultAxisEN15QAbstract3DAxis1'
        '5AxisOrientationE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsBars17createDefaultAxisEN15QAbstract3'
          'DAxis15AxisOrientationE')
    address = self.uglySide.call(ritual, orientation.value)
    return QAbstract3DAxis._cuteAt(address)

  @overload(str, QVector3D)
  def updateSliceItemLabel(self, label: str, position: QVector3D) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::updateSliceItemLabel(const QString
    &label, QVector3D position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#updateSliceItemLabel

    Parameters
    ----------

    label : str
      Passed on as it is: a QString is made of it for the call.

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuickGraphsBars::updateSliceItemLabel(const QString &label,
    #      QVector3D position)
    ritual = (
        'ritual_ZN16QQuickGraphsBars20updateSliceItemLabelERK7QString9QVect'
        'or3D')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsBars20updateSliceItemLabelERK7QString'
          '9QVector3D')
    self.uglySide.call(ritual, label, self._valueOf(position))

  @overload(QAbstract3DSeries, QAbstract3DAxis.AxisOrientation)
  @overload(NoneType, QAbstract3DAxis.AxisOrientation)
  def getSeriesMultiAxis(
      self,
      series: Optional[QAbstract3DSeries],
      orientation: QAbstract3DAxis.AxisOrientation,
  ) -> Optional[QAbstract3DAxis]:
    """
    Calls Qt's 'QAbstract3DAxis
    *QQuickGraphsBars::getSeriesMultiAxis(QAbstract3DSeries *series,
    QAbstract3DAxis::AxisOrientation orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#getSeriesMultiAxis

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
    #  QAbstract3DAxis
    #      *QQuickGraphsBars::getSeriesMultiAxis(QAbstract3DSeries *series,
    #      QAbstract3DAxis::AxisOrientation orientation)
    ritual = (
        'ritual_ZN16QQuickGraphsBars18getSeriesMultiAxisEP17QAbstract3DSeri'
        'esN15QAbstract3DAxis15AxisOrientationE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsBars18getSeriesMultiAxisEP17QAbstract'
          '3DSeriesN15QAbstract3DAxis15AxisOrientationE')
    address = self.uglySide.call(
        ritual, self._addressOf(series), orientation.value,
    )
    return QAbstract3DAxis._cuteAt(address)

  @overload(int, QtGraphs3D.SliceCaptureType)
  def createOffscreenSliceView(
      self,
      requestedIndex: int,
      sliceType: QtGraphs3D.SliceCaptureType,
  ) -> Optional[QQuick3DViewport]:
    """
    Calls Qt's 'QQuick3DViewport
    *QQuickGraphsBars::createOffscreenSliceView(int requestedIndex,
    QtGraphs3D::SliceCaptureType sliceType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#createOffscreenSliceView

    Parameters
    ----------

    requestedIndex : int
      Passed on as it is.

    sliceType : QtGraphs3D.SliceCaptureType
      Passed on as its number.

    Returns
    -------

    Optional[QQuick3DViewport]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DViewport *QQuickGraphsBars::createOffscreenSliceView(int
    #      requestedIndex, QtGraphs3D::SliceCaptureType sliceType)
    address = self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars24createOffscreenSliceViewEiN10QtGraphs'
        '3D16SliceCaptureTypeE',
        requestedIndex, sliceType.value,
    )
    return QQuick3DViewport._cuteAt(address)

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def handleAxisXChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::handleAxisXChanged(QAbstract3DAxis
    *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#handleAxisXChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::handleAxisXChanged(QAbstract3DAxis *axis)
    ritual = (
        'ritual_ZN16QQuickGraphsBars18handleAxisXChangedEP15QAbstract3DAxis')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsBars18handleAxisXChangedEP15QAbstract'
          '3DAxis')
    self.uglySide.call(ritual, self._addressOf(axis))

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def handleAxisYChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::handleAxisYChanged(QAbstract3DAxis
    *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#handleAxisYChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::handleAxisYChanged(QAbstract3DAxis *axis)
    ritual = (
        'ritual_ZN16QQuickGraphsBars18handleAxisYChangedEP15QAbstract3DAxis')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsBars18handleAxisYChangedEP15QAbstract'
          '3DAxis')
    self.uglySide.call(ritual, self._addressOf(axis))

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def handleAxisZChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::handleAxisZChanged(QAbstract3DAxis
    *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#handleAxisZChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::handleAxisZChanged(QAbstract3DAxis *axis)
    ritual = (
        'ritual_ZN16QQuickGraphsBars18handleAxisZChangedEP15QAbstract3DAxis')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickGraphsBars18handleAxisZChangedEP15QAbstract'
          '3DAxis')
    self.uglySide.call(ritual, self._addressOf(axis))

  @overload(QAbstract3DSeries.Mesh)
  def handleSeriesMeshChanged(self, mesh: QAbstract3DSeries.Mesh) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsBars::handleSeriesMeshChanged(QAbstract3DSeries::Mesh mesh)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#handleSeriesMeshChanged

    Parameters
    ----------

    mesh : QAbstract3DSeries.Mesh
      Passed on as its number.
    """
    #  void QQuickGraphsBars::handleSeriesMeshChanged(QAbstract3DSeries::Mesh
    #      mesh)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars23handleSeriesMeshChangedEN17QAbstract3'
        'DSeries4MeshE',
        mesh.value,
    )

  @overload(bool)
  def handleMeshSmoothChanged(self, enable: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::handleMeshSmoothChanged(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#handleMeshSmoothChanged

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QQuickGraphsBars::handleMeshSmoothChanged(bool enable)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars23handleMeshSmoothChangedEb', enable,
    )

  def handleCameraRotationChanged(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::handleCameraRotationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#handleCameraRotationChanged
    """
    #  void QQuickGraphsBars::handleCameraRotationChanged()
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars27handleCameraRotationChangedEv',
    )

  def handleArrayReset(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::handleArrayReset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#handleArrayReset
    """
    #  void QQuickGraphsBars::handleArrayReset()
    self.uglySide.call('ritual_ZN16QQuickGraphsBars16handleArrayResetEv')

  @overload(int, int)
  def handleRowsAdded(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::handleRowsAdded(qsizetype startIndex,
    qsizetype count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#handleRowsAdded

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QQuickGraphsBars::handleRowsAdded(qsizetype startIndex, qsizetype
    #      count)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars15handleRowsAddedExx', startIndex, count,
    )

  @overload(int, int)
  def handleRowsChanged(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::handleRowsChanged(qsizetype
    startIndex, qsizetype count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#handleRowsChanged

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QQuickGraphsBars::handleRowsChanged(qsizetype startIndex,
    #      qsizetype count)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars17handleRowsChangedExx',
        startIndex, count,
    )

  @overload(int, int)
  def handleRowsRemoved(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::handleRowsRemoved(qsizetype
    startIndex, qsizetype count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#handleRowsRemoved

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QQuickGraphsBars::handleRowsRemoved(qsizetype startIndex,
    #      qsizetype count)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars17handleRowsRemovedExx',
        startIndex, count,
    )

  @overload(int, int)
  def handleRowsInserted(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::handleRowsInserted(qsizetype
    startIndex, qsizetype count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#handleRowsInserted

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QQuickGraphsBars::handleRowsInserted(qsizetype startIndex,
    #      qsizetype count)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars18handleRowsInsertedExx',
        startIndex, count,
    )

  @overload(int, int)
  def handleItemChanged(self, rowIndex: int, columnIndex: int) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::handleItemChanged(qsizetype rowIndex,
    qsizetype columnIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#handleItemChanged

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    columnIndex : int
      Passed on as it is.
    """
    #  void QQuickGraphsBars::handleItemChanged(qsizetype rowIndex, qsizetype
    #      columnIndex)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars17handleItemChangedExx',
        rowIndex, columnIndex,
    )

  def handleDataRowLabelsChanged(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::handleDataRowLabelsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#handleDataRowLabelsChanged
    """
    #  void QQuickGraphsBars::handleDataRowLabelsChanged()
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars26handleDataRowLabelsChangedEv',
    )

  def handleDataColumnLabelsChanged(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::handleDataColumnLabelsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html
    """
    #  void QQuickGraphsBars::handleDataColumnLabelsChanged()
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars29handleDataColumnLabelsChangedEv',
    )

  def handleRowColorsChanged(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::handleRowColorsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#handleRowColorsChanged
    """
    #  void QQuickGraphsBars::handleRowColorsChanged()
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars22handleRowColorsChangedEv',
    )

  def handleValueColoringChanged(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::handleValueColoringChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#handleValueColoringChanged
    """
    #  void QQuickGraphsBars::handleValueColoringChanged()
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars26handleValueColoringChangedEv',
    )

  @overload(QCategory3DAxis)
  @overload(NoneType)
  def rowAxisChanged(self, axis: Optional[QCategory3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::rowAxisChanged(QCategory3DAxis
    *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#rowAxisChanged

    Parameters
    ----------

    axis : Optional[QCategory3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::rowAxisChanged(QCategory3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars14rowAxisChangedEP15QCategory3DAxis',
        self._addressOf(axis),
    )

  @overload(QValue3DAxis)
  @overload(NoneType)
  def valueAxisChanged(self, axis: Optional[QValue3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::valueAxisChanged(QValue3DAxis *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#valueAxisChanged

    Parameters
    ----------

    axis : Optional[QValue3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::valueAxisChanged(QValue3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars16valueAxisChangedEP12QValue3DAxis',
        self._addressOf(axis),
    )

  @overload(QCategory3DAxis)
  @overload(NoneType)
  def columnAxisChanged(self, axis: Optional[QCategory3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::columnAxisChanged(QCategory3DAxis
    *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#columnAxisChanged

    Parameters
    ----------

    axis : Optional[QCategory3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::columnAxisChanged(QCategory3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars17columnAxisChangedEP15QCategory3DAxis',
        self._addressOf(axis),
    )

  @overload(bool)
  def multiSeriesUniformChanged(self, uniform: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::multiSeriesUniformChanged(bool
    uniform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#multiSeriesUniformChanged

    Parameters
    ----------

    uniform : bool
      Passed on as it is.
    """
    #  void QQuickGraphsBars::multiSeriesUniformChanged(bool uniform)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars25multiSeriesUniformChangedEb', uniform,
    )

  @overload(float)
  def barThicknessChanged(self, thicknessRatio: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::barThicknessChanged(float
    thicknessRatio)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#barThicknessChanged

    Parameters
    ----------

    thicknessRatio : float
      Passed on as it is.
    """
    #  void QQuickGraphsBars::barThicknessChanged(float thicknessRatio)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars19barThicknessChangedEf', thicknessRatio,
    )

  @overload(QSizeF)
  def barSpacingChanged(self, spacing: QSizeF) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::barSpacingChanged(QSizeF spacing)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#barSpacingChanged

    Parameters
    ----------

    spacing : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  void QQuickGraphsBars::barSpacingChanged(QSizeF spacing)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars17barSpacingChangedE6QSizeF',
        self._valueOf(spacing),
    )

  @overload(bool)
  def barSpacingRelativeChanged(self, relative: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::barSpacingRelativeChanged(bool
    relative)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#barSpacingRelativeChanged

    Parameters
    ----------

    relative : bool
      Passed on as it is.
    """
    #  void QQuickGraphsBars::barSpacingRelativeChanged(bool relative)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars25barSpacingRelativeChangedEb', relative,
    )

  @overload(QSizeF)
  def barSeriesMarginChanged(self, margin: QSizeF) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::barSeriesMarginChanged(QSizeF
    margin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#barSeriesMarginChanged

    Parameters
    ----------

    margin : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  void QQuickGraphsBars::barSeriesMarginChanged(QSizeF margin)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars22barSeriesMarginChangedE6QSizeF',
        self._valueOf(margin),
    )

  @overload(str)
  def meshFileNameChanged(self, filename: str) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::meshFileNameChanged(const QString
    &filename)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#meshFileNameChanged

    Parameters
    ----------

    filename : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickGraphsBars::meshFileNameChanged(const QString &filename)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars19meshFileNameChangedERK7QString',
        filename,
    )

  @overload(QBar3DSeries)
  @overload(NoneType)
  def primarySeriesChanged(self, series: Optional[QBar3DSeries]) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::primarySeriesChanged(QBar3DSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#primarySeriesChanged

    Parameters
    ----------

    series : Optional[QBar3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::primarySeriesChanged(QBar3DSeries *series)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars20primarySeriesChangedEP12QBar3DSeries',
        self._addressOf(series),
    )

  @overload(QBar3DSeries)
  @overload(NoneType)
  def selectedSeriesChanged(self, series: Optional[QBar3DSeries]) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::selectedSeriesChanged(QBar3DSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#selectedSeriesChanged

    Parameters
    ----------

    series : Optional[QBar3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::selectedSeriesChanged(QBar3DSeries *series)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars21selectedSeriesChangedEP12QBar3DSeries',
        self._addressOf(series),
    )

  @overload(float)
  def floorLevelChanged(self, level: float) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::floorLevelChanged(float level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#floorLevelChanged

    Parameters
    ----------

    level : float
      Passed on as it is.
    """
    #  void QQuickGraphsBars::floorLevelChanged(float level)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars17floorLevelChangedEf', level,
    )

  @overload(QImage)
  def sliceImageChanged(self, image: QImage) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::sliceImageChanged(const QImage
    &image)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#sliceImageChanged

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  void QQuickGraphsBars::sliceImageChanged(const QImage &image)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars17sliceImageChangedERK6QImage',
        self._valueOf(image),
    )

  def calculateHeightAdjustment(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::calculateHeightAdjustment()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#calculateHeightAdjustment
    """
    #  void QQuickGraphsBars::calculateHeightAdjustment()
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars25calculateHeightAdjustmentEv',
    )

  def calculateSeriesStartPosition(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::calculateSeriesStartPosition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#calculateSeriesStartPosition
    """
    #  void QQuickGraphsBars::calculateSeriesStartPosition()
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars28calculateSeriesStartPositionEv',
    )

  @overload(QBar3DSeries)
  @overload(NoneType)
  def connectSeries(self, series: Optional[QBar3DSeries]) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::connectSeries(QBar3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#connectSeries

    Parameters
    ----------

    series : Optional[QBar3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::connectSeries(QBar3DSeries *series)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars13connectSeriesEP12QBar3DSeries',
        self._addressOf(series),
    )

  @overload(QBar3DSeries)
  @overload(NoneType)
  def disconnectSeries(self, series: Optional[QBar3DSeries]) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::disconnectSeries(QBar3DSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#disconnectSeries

    Parameters
    ----------

    series : Optional[QBar3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::disconnectSeries(QBar3DSeries *series)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars16disconnectSeriesEP12QBar3DSeries',
        self._addressOf(series),
    )

  @overload(QList[QBar3DSeries])
  def generateBars(
      self,
      barSeriesList: QList[QBar3DSeries],
  ) -> QList[QBar3DSeries]:
    """
    Calls Qt's 'void QQuickGraphsBars::generateBars(QList<QBar3DSeries *>
    &barSeriesList)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#generateBars

    Parameters
    ----------

    barSeriesList : QList[QBar3DSeries]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    QList[QBar3DSeries]
      What Qt left in 'barSeriesList', in that order.
    """
    #  void QQuickGraphsBars::generateBars(QList<QBar3DSeries *>
    #      &barSeriesList)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars12generateBarsER5QListIP12QBar3DSeriesE',
        self._valueOf(barSeriesList),
    )
    return barSeriesList

  @overload(QQuick3DNode, QAbstract3DSeries)
  @overload(QQuick3DNode, NoneType)
  @overload(NoneType, QAbstract3DSeries)
  @overload(NoneType, NoneType)
  def createDataItem(
      self,
      scene: Optional[QQuick3DNode],
      series: Optional[QAbstract3DSeries],
  ) -> Optional[QQuick3DModel]:
    """
    Calls Qt's 'QQuick3DModel *QQuickGraphsBars::createDataItem(QQuick3DNode
    *scene, QAbstract3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#createDataItem

    Parameters
    ----------

    scene : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    series : Optional[QAbstract3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuick3DModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DModel *QQuickGraphsBars::createDataItem(QQuick3DNode *scene,
    #      QAbstract3DSeries *series)
    address = self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars14createDataItemEP12QQuick3DNodeP17QAbs'
        'tract3DSeries',
        self._addressOf(scene), self._addressOf(series),
    )
    from ..QtQuick3D import QQuick3DModel
    return QQuick3DModel._cuteAt(address)

  def getMeshFileName(self) -> str:
    """
    Calls Qt's 'QString QQuickGraphsBars::getMeshFileName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#getMeshFileName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickGraphsBars::getMeshFileName()
    return self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars15getMeshFileNameEv',
    )

  @overload(str, QAbstract3DSeries.Mesh)
  def fixMeshFileName(
      self,
      fileName: str,
      meshType: QAbstract3DSeries.Mesh,
  ) -> str:
    """
    Calls Qt's 'void QQuickGraphsBars::fixMeshFileName(QString &fileName,
    QAbstract3DSeries::Mesh meshType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#fixMeshFileName

    Parameters
    ----------

    fileName : str
      Qt reads the text and may change it: the text as Qt left it is given
      back after the result.

    meshType : QAbstract3DSeries.Mesh
      Passed on as its number.

    Returns
    -------

    str
      What Qt left in 'fileName', in that order.
    """
    #  void QQuickGraphsBars::fixMeshFileName(QString &fileName,
    #      QAbstract3DSeries::Mesh meshType)
    fileName = Rituals.holdText(fileName)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars15fixMeshFileNameER7QStringN17QAbstract'
        '3DSeries4MeshE',
        fileName, meshType.value,
    )
    return Rituals.releaseText(fileName)

  @overload(QBar3DSeries, int)
  @overload(NoneType, int)
  def updateBarVisuality(
      self,
      series: Optional[QBar3DSeries],
      visualIndex: int,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::updateBarVisuality(QBar3DSeries
    *series, int visualIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#updateBarVisuality

    Parameters
    ----------

    series : Optional[QBar3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    visualIndex : int
      Passed on as it is.
    """
    #  void QQuickGraphsBars::updateBarVisuality(QBar3DSeries *series, int
    #      visualIndex)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars18updateBarVisualityEP12QBar3DSeriesi',
        self._addressOf(series), visualIndex,
    )

  @overload(QBar3DSeries)
  @overload(NoneType)
  def updateBarPositions(self, series: Optional[QBar3DSeries]) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::updateBarPositions(QBar3DSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#updateBarPositions

    Parameters
    ----------

    series : Optional[QBar3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::updateBarPositions(QBar3DSeries *series)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars18updateBarPositionsEP12QBar3DSeries',
        self._addressOf(series),
    )

  @overload(QBarDataItem)
  @overload(NoneType)
  @overload(QBarDataItem, QValue3DAxis)
  @overload(QBarDataItem, NoneType)
  @overload(NoneType, QValue3DAxis)
  @overload(NoneType, NoneType)
  def updateBarHeightParameters(
      self,
      item: Optional[QBarDataItem],
      axis: Optional[QValue3DAxis] = None,
  ) -> float:
    """
    Calls Qt's 'float QQuickGraphsBars::updateBarHeightParameters(const
    QBarDataItem *item, QValue3DAxis *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#updateBarHeightParameters

    Parameters
    ----------

    item : Optional[QBarDataItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    axis : Optional[QValue3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  float QQuickGraphsBars::updateBarHeightParameters(const QBarDataItem
    #      *item, QValue3DAxis *axis)
    return self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars25updateBarHeightParametersEPK12QBarDat'
        'aItemP12QValue3DAxis',
        self._addressOf(item), self._addressOf(axis),
    )

  @overload(QBar3DSeries)
  @overload(NoneType)
  def updateBarVisuals(self, series: Optional[QBar3DSeries]) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::updateBarVisuals(QBar3DSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#updateBarVisuals

    Parameters
    ----------

    series : Optional[QBar3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::updateBarVisuals(QBar3DSeries *series)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars16updateBarVisualsEP12QBar3DSeries',
        self._addressOf(series),
    )

  @overload(QQuick3DModel, bool, bool, str)
  @overload(NoneType, bool, bool, str)
  def updateItemMaterial(
      self,
      item: Optional[QQuick3DModel],
      useGradient: bool,
      rangeGradient: bool,
      materialName: str,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::updateItemMaterial(QQuick3DModel
    *item, bool useGradient, bool rangeGradient, const QString
    &materialName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#updateItemMaterial

    Parameters
    ----------

    item : Optional[QQuick3DModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    useGradient : bool
      Passed on as it is.

    rangeGradient : bool
      Passed on as it is.

    materialName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickGraphsBars::updateItemMaterial(QQuick3DModel *item, bool
    #      useGradient, bool rangeGradient, const QString &materialName)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars18updateItemMaterialEP13QQuick3DModelbb'
        'RK7QString',
        self._addressOf(item), useGradient, rangeGradient, materialName,
    )

  @overload(QQuick3DModel, bool, bool, QQuick3DTexture, QColor)
  @overload(QQuick3DModel, bool, bool, NoneType, QColor)
  @overload(NoneType, bool, bool, QQuick3DTexture, QColor)
  @overload(NoneType, bool, bool, NoneType, QColor)
  @overload(QQuick3DModel, bool, bool, QQuick3DTexture, QColor, bool)
  @overload(QQuick3DModel, bool, bool, NoneType, QColor, bool)
  @overload(NoneType, bool, bool, QQuick3DTexture, QColor, bool)
  @overload(NoneType, bool, bool, NoneType, QColor, bool)
  def updateMaterialProperties(
      self,
      item: Optional[QQuick3DModel],
      isHighlight: bool,
      isMultiHighlight: bool,
      texture: Optional[QQuick3DTexture],
      color: QColor,
      transparency: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::updateMaterialProperties(QQuick3DModel
    *item, const bool isHighlight, const bool isMultiHighlight,
    QQuick3DTexture *texture, QColor color, const bool transparency)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#updateMaterialProperties

    Parameters
    ----------

    item : Optional[QQuick3DModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    isHighlight : bool
      Passed on as it is.

    isMultiHighlight : bool
      Passed on as it is.

    texture : Optional[QQuick3DTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    transparency : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickGraphsBars::updateMaterialProperties(QQuick3DModel *item,
    #      const bool isHighlight, const bool isMultiHighlight,
    #      QQuick3DTexture *texture, QColor color, const bool transparency)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars24updateMaterialPropertiesEP13QQuick3DM'
        'odelbbP15QQuick3DTexture6QColorb',
        self._addressOf(item), isHighlight, isMultiHighlight,
        self._addressOf(texture), self._valueOf(color), transparency,
    )

  def removeBarModels(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::removeBarModels()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#removeBarModels
    """
    #  void QQuickGraphsBars::removeBarModels()
    self.uglySide.call('ritual_ZN16QQuickGraphsBars15removeBarModelsEv')

  @overload(QQuick3DModel)
  @overload(NoneType)
  def deleteBarModels(self, model: Optional[QQuick3DModel]) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::deleteBarModels(QQuick3DModel
    *model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#deleteBarModels

    Parameters
    ----------

    model : Optional[QQuick3DModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::deleteBarModels(QQuick3DModel *model)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars15deleteBarModelsEP13QQuick3DModel',
        self._addressOf(model),
    )

  @overload(BarInstancing)
  @overload(NoneType)
  def deleteBarItemHolders(
      self,
      instancing: Optional[BarInstancing],
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::deleteBarItemHolders(BarInstancing
    *instancing)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#deleteBarItemHolders

    Parameters
    ----------

    instancing : Optional[BarInstancing]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::deleteBarItemHolders(BarInstancing *instancing)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars20deleteBarItemHoldersEP13BarInstancing',
        self._addressOf(instancing),
    )

  def createTexture(self) -> Optional[QQuick3DTexture]:
    """
    Calls Qt's 'QQuick3DTexture *QQuickGraphsBars::createTexture()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#createTexture

    Returns
    -------

    Optional[QQuick3DTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DTexture *QQuickGraphsBars::createTexture()
    address = self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars13createTextureEv',
    )
    from ..QtQuick3D import QQuick3DTexture
    return QQuick3DTexture._cuteAt(address)

  def updateSelectedBar(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::updateSelectedBar()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#updateSelectedBar
    """
    #  void QQuickGraphsBars::updateSelectedBar()
    self.uglySide.call('ritual_ZN16QQuickGraphsBars17updateSelectedBarEv')

  @overload(int, int, QBar3DSeries)
  @overload(int, int, NoneType)
  def isSelected(
      self,
      row: int,
      bar: int,
      series: Optional[QBar3DSeries],
  ) -> SelectionType:
    """
    Calls Qt's 'SelectionType QQuickGraphsBars::isSelected(int row, int bar,
    QBar3DSeries *series)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsbars.html#isSelected

    Parameters
    ----------

    row : int
      Passed on as it is.

    bar : int
      Passed on as it is.

    series : Optional[QBar3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    SelectionType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'SelectionType(number)'
      gives.
    """
    #  SelectionType QQuickGraphsBars::isSelected(int row, int bar,
    #      QBar3DSeries *series)
    return QQuickGraphsBars.SelectionType(self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars10isSelectedEiiP12QBar3DSeries',
        row, bar, self._addressOf(series),
    ))

  def resetClickedStatus(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::resetClickedStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#resetClickedStatus
    """
    #  void QQuickGraphsBars::resetClickedStatus()
    self.uglySide.call('ritual_ZN16QQuickGraphsBars18resetClickedStatusEv')

  def removeSlicedBarModels(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::removeSlicedBarModels()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#removeSlicedBarModels
    """
    #  void QQuickGraphsBars::removeSlicedBarModels()
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars21removeSlicedBarModelsEv',
    )

  @overload(QBar3DSeries, QList[BarModel], bool)
  @overload(NoneType, QList[BarModel], bool)
  def createBarItemHolders(
      self,
      series: Optional[QBar3DSeries],
      barList: QList[BarModel],
      slice: bool,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::createBarItemHolders(QBar3DSeries
    *series, QList<BarModel *> barList, bool slice)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#createBarItemHolders

    Parameters
    ----------

    series : Optional[QBar3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    barList : QList[BarModel]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    slice : bool
      Passed on as it is.
    """
    #  void QQuickGraphsBars::createBarItemHolders(QBar3DSeries *series,
    #      QList<BarModel *> barList, bool slice)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars20createBarItemHoldersEP12QBar3DSeries5'
        'QListIPNS_8BarModelEEb',
        self._addressOf(series), self._valueOf(barList), slice,
    )

  @overload(float, QSizeF, bool)
  def updateBarSpecs(
      self,
      thicknessRatio: float,
      spacing: QSizeF,
      relative: bool,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::updateBarSpecs(float thicknessRatio,
    QSizeF spacing, bool relative)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#updateBarSpecs

    Parameters
    ----------

    thicknessRatio : float
      Passed on as it is.

    spacing : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.

    relative : bool
      Passed on as it is.
    """
    #  void QQuickGraphsBars::updateBarSpecs(float thicknessRatio, QSizeF
    #      spacing, bool relative)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars14updateBarSpecsEf6QSizeFb',
        thicknessRatio, self._valueOf(spacing), relative,
    )

  @overload(QSizeF)
  def updateBarSeriesMargin(self, margin: QSizeF) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::updateBarSeriesMargin(QSizeF margin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#updateBarSeriesMargin

    Parameters
    ----------

    margin : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  void QQuickGraphsBars::updateBarSeriesMargin(QSizeF margin)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars21updateBarSeriesMarginE6QSizeF',
        self._valueOf(margin),
    )

  @overload(QPoint, QBar3DSeries)
  @overload(QPoint, NoneType)
  def adjustSelectionPosition(
      self,
      pos: QPoint,
      series: Optional[QBar3DSeries],
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsBars::adjustSelectionPosition(QPoint &pos,
    const QBar3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsbars.html#adjustSelectionPosition

    Parameters
    ----------

    pos : QPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    series : Optional[QBar3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsBars::adjustSelectionPosition(QPoint &pos, const
    #      QBar3DSeries *series)
    self.uglySide.call(
        'ritual_ZN16QQuickGraphsBars23adjustSelectionPositionER6QPointPK12Q'
        'Bar3DSeries',
        self._addressOf(pos), self._addressOf(series),
    )
