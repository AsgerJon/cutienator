"""
QQuickGraphsSurface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/qquickgraphssurface_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickGraphsSurface to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from ..QtQuick import QQuickItem
from . import QtGraphs3D, QAbstract3DAxis, QAbstract3DSeries
from . import QQuickGraphsItem
from ..QtQuick3D import QQuick3DViewport

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QPoint, QPointF, QRect, QUrl
  from ..QtGui import QImage, QVector3D
  from . import QSurface3DSeries, QSurfaceDataItem, QValue3DAxis
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QImage = WAIT['QImage']
  QPoint = WAIT['QPoint']
  QPointF = WAIT['QPointF']
  QSurface3DSeries = WAIT['QtGraphs:QSurface3DSeries']
  QSurfaceDataItem = WAIT['QtGraphs:QSurfaceDataItem']
  QUrl = WAIT['QUrl']
  QValue3DAxis = WAIT['QtGraphs:QValue3DAxis']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickGraphsSurface(QQuickGraphsItem):
  """
  The cute side of Qt's QQuickGraphsSurface: a plain Python object standing
  in front of one C++ QQuickGraphsSurface.

  It is built on the cute 'QQuickGraphsItem', as Qt's QQuickGraphsSurface is
  built on Qt's QQuickGraphsItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickGraphsSurface that has a ritual and that
  Python can call so far, 111 names in all: 'metaObject', 'tr', 'setAxisX',
  'axisX', 'setAxisY', 'axisY', 'setAxisZ', 'axisZ', 'appendSeriesFunc',
  'countSeriesFunc', 'atSeriesFunc', 'clearSeriesFunc', 'addSeries',
  'removeSeries', 'clearSelection', 'setFlipHorizontalGrid',
  'flipHorizontalGrid', 'isFlatShadingSupported', 'surfaceSeriesList',
  'updateSurfaceTexture', 'invalidSelectionPosition', 'setSelectedPoint',
  'selectedSeries', 'setSelectionMode', 'setDataDimensions',
  'dataDimensions', 'hasChangedSeriesList', 'isSeriesVisibilityDirty',
  'setSeriesVisibilityDirty', 'isDataDirty', 'setDataDirty',
  'isSeriesVisualsDirty', 'setSeriesVisualsDirty', 'isIndexDirty',
  'setIndexDirty', 'changedSeriesList', 'isSelectedPointChanged',
  'setSelectedPointChanged', 'isFlipHorizontalGridChanged',
  'setFlipHorizontalGridChanged', 'isSurfaceTextureChanged',
  'setSurfaceTextureChanged', 'isChangedTexturesEmpty',
  'hasSeriesToChangeTexture',
  'handleAxisAutoAdjustRangeChangedInOrientation',
  'handleAxisRangeChangedBySender', 'handleSeriesVisibilityChangedBySender',
  'handleItemLabelVisibleChangedBySender', 'adjustAxisRanges',
  'handleMultiAxisChanged', 'handleLightingModeChanged',
  'renderSliceToImage', 'componentComplete', 'synchData', 'updateGraph',
  'calculateSceneScalingFactors', 'toggleSliceGraph',
  'updateSingleHighlightColor', 'updateLightStrength',
  'handleThemeTypeChange', 'doPicking', 'doRayPicking', 'getSeriesMultiAxis',
  'createSliceView', 'updateSliceItemLabel', 'updateSelectionMode',
  'createOffscreenSliceView', 'handleAxisXChanged', 'handleAxisYChanged',
  'handleAxisZChanged', 'handleShadingChanged',
  'handleWireframeColorChanged', 'handleFlipHorizontalGridChanged',
  'handleArrayReset', 'handleRowsAdded', 'handleRowsChanged',
  'handleRowsRemoved', 'handleRowsInserted', 'handleItemChanged',
  'handleFlatShadingSupportedChange', 'axisXChanged', 'axisYChanged',
  'axisZChanged', 'selectedSeriesChanged', 'flipHorizontalGridChanged',
  'sliceImageChanged', 'getNormalizedVertex', 'calculateSampleSpace',
  'mapCoordsToWorldSpace', 'mapCoordsToSampleSpace', 'createIndices',
  'createLineIndices', 'createGridlineIndices', 'handleChangedSeries',
  'updateModel', 'updateFill', 'updateLineFill', 'updateMaterial',
  'updateSelectedPoint', 'addModel', 'addFillModel', 'addSliceModel',
  'removeNaNRows', 'handleMeshTypeChanged', 'handlePointerChanged',
  'changePointerMeshTypeForSeries', 'changePointerForSeries',
  'changeSlicePointerMeshTypeForSeries', 'changeSlicePointerForSeries',
  'getMeshFileName', 'intersectWithAABB'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QQuickGraphsSurface that
  Python can read are attributes, 17 in all: 'm_model', 'm_isIndexDirty',
  'm_selectionDirty', 'm_changeTracker', 'm_selectedPoint',
  'm_selectedSeries', 'm_flatShadingSupported', 'm_changedItems',
  'm_changedRows', 'm_flipHorizontalGrid', 'm_changedTextures',
  'm_isSeriesVisibilityDirty', 'm_topGrid', 'm_topGridScale',
  'm_topGridRotation', 'm_dataDimensions', 'm_grabresult'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickGraphsSurface::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickGraphsSurface::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuickGraphsSurface::~QQuickGraphsSurface()': the destructor:
    Python never removes a C++ QQuickGraphsSurface.
  - Qt's 'QQmlListProperty<QSurface3DSeries>
    QQuickGraphsSurface::seriesList()': gives a type Python has no way to
    take yet.
  - Qt's 'QVector3D QQuickGraphsSurface::triangleIntersection(QVector3D
    origin, QVector3D dir, const std::array<QVector3D, 3> &triangle)': names
    'std::array<QVector3D, 3>', which has no cute class yet.

  What has no ritual
  ------------------

  3 of the 121 functions Qt declares: 2 not a gap; 1 takes or gives a type
  that cannot be passed yet.

  What to expect
  --------------

  - The C++ QQuickGraphsSurface is created at the first use, not by
    'QQuickGraphsSurface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickGraphsSurface.
  - Qt tells when it has removed the C++ QQuickGraphsSurface. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickGraphsSurface that has no cute function yet,
    'pickSurfaces', 'triangleIntersection', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuickGraphsSurface, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class DataDimension(CuteFlags):
    """
    The flags enum 'QQuickGraphsSurface::DataDimension' of Qt, with the 4
    names Qt gives in it. Qt names the type of its combinations
    'QQuickGraphsSurface::DataDimensions'.
    """

    BothAscending = 0x0
    XDescending = 0x1
    ZDescending = 0x2
    BothDescending = 0x3

  DataDimensions = DataDimension

  #  The classes Qt writes inside QQuickGraphsSurface, each a class in here
  #  as in C++.

  class ChangeItem(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickGraphsSurface::ChangeItem: a plain Python
    object standing in front of one C++ QQuickGraphsSurface::ChangeItem.

    C++ hands a QQuickGraphsSurface::ChangeItem around as a copy, so every
    C++ QQuickGraphsSurface::ChangeItem behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQuickGraphsSurface::ChangeItem yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickGraphsSurface::ChangeItem that Python can read are attributes, 2 in
    all: 'series', 'point'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickGraphsSurface::ChangeItem::~ChangeItem()': the destructor:
      Python removes its C++ QQuickGraphsSurface::ChangeItem by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QQuickGraphsSurface::ChangeItem is created at the first use,
      not by 'QQuickGraphsSurface::ChangeItem(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickGraphsSurface::ChangeItem back gives a copy
      the ritual made for Python, in a new cute
      QQuickGraphsSurface::ChangeItem.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickGraphsSurface::ChangeItem'

    #  Qt's '~QQuickGraphsSurface::ChangeItem()'. Naming it makes this a
    #  value class: Python owns every C++ QQuickGraphsSurface::ChangeItem
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QQuickGraphsSurface10ChangeItemD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickGraphsSurface::ChangeItem, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    series = Field()
    point = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @series.GET
    def _getSeries(self) -> Optional[QSurface3DSeries]:
      """
      Reads Qt's data member 'QSurface3DSeries *
      QQuickGraphsSurface::ChangeItem::series'.
      """
      #  reads the data member QSurface3DSeries *
      #      QQuickGraphsSurface::ChangeItem::series
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface10ChangeItem6series',
      )
      from . import QSurface3DSeries
      return QSurface3DSeries._cuteAt(address)

    @point.GET
    def _getPoint(self) -> QPoint:
      """
      Reads Qt's data member 'QPoint QQuickGraphsSurface::ChangeItem::point'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QQuickGraphsSurface::ChangeItem. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPoint QQuickGraphsSurface::ChangeItem::point
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface10ChangeItem5point',
      )
      from ..QtCore import QPoint
      return QPoint._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @series.SET
    def _setSeries(self, value: QSurface3DSeries) -> None:
      """
      Writes Qt's data member 'QSurface3DSeries *
      QQuickGraphsSurface::ChangeItem::series'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QSurface3DSeries
      if not isinstance(value, (QSurface3DSeries, NoneType)):
        raise TypeException('series', value, QSurface3DSeries, NoneType)
      #  writes the data member QSurface3DSeries *
      #      QQuickGraphsSurface::ChangeItem::series
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface10ChangeItem6series',
          self._addressOf(value),
      )

    @point.SET
    def _setPoint(self, value: QPoint) -> None:
      """
      Writes Qt's data member 'QPoint
      QQuickGraphsSurface::ChangeItem::point'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QPoint
      if not isinstance(value, QPoint):
        raise TypeException('point', value, QPoint)
      #  writes the data member QPoint QQuickGraphsSurface::ChangeItem::point
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface10ChangeItem5point',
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
      Gives a new QQuickGraphsSurface::ChangeItem made by Qt's copy
      constructor: a C++ QQuickGraphsSurface::ChangeItem of its own, which
      Python owns, holding what this one holds.
      """
      return QQuickGraphsSurface.ChangeItem(self)

    def __deepcopy__(self, memo: dict) -> ChangeItem:
      """As '__copy__': C++ copies a QQuickGraphsSurface::ChangeItem whole."""
      return QQuickGraphsSurface.ChangeItem(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsSurface::ChangeItem::ChangeItem()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphssurface-changeitem.html#ChangeItem
      """
      #  QQuickGraphsSurface::ChangeItem::ChangeItem()
      self._noteCreation(
          QQuickGraphsSurface.ChangeItem, lambda: Rituals.callFrom(
              'QtGraphs', 'ritual_ZN19QQuickGraphsSurface10ChangeItemC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickGraphsSurface.ChangeItem) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsSurface::ChangeItem::ChangeItem(const
      QQuickGraphsSurface::ChangeItem &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphssurface-changeitem.html#ChangeItem

      Parameters
      ----------

      other : QQuickGraphsSurface.ChangeItem
        Passed on as a value: Qt reads the C++
        QQuickGraphsSurface::ChangeItem, which stays Python's own.
      """
      #  QQuickGraphsSurface::ChangeItem::ChangeItem(const
      #      QQuickGraphsSurface::ChangeItem &other)
      self._noteCreation(
          QQuickGraphsSurface.ChangeItem, lambda: Rituals.callFrom(
              'QtGraphs',
              'ritual_ZN19QQuickGraphsSurface10ChangeItemC1ERKS0_',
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

  #  Qt's 'QList<QQuickGraphsSurface::ChangeItem>': the list of
  #  QQuickGraphsSurface::ChangeItem, which 'QList[ChangeItem]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  QQuickGraphsSurface::ChangeItem.
  QList.createSpecialization(
      ChangeItem, 'value',
      make='ritual_list_make_QQuickGraphsSurface__ChangeItem',
      add='ritual_list_add_QQuickGraphsSurface__ChangeItem',
      size='ritual_list_size_QQuickGraphsSurface__ChangeItem',
      at='ritual_list_at_QQuickGraphsSurface__ChangeItem',
      drop='ritual_list_drop_QQuickGraphsSurface__ChangeItem',
  )

  class ChangeRow(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickGraphsSurface::ChangeRow: a plain Python
    object standing in front of one C++ QQuickGraphsSurface::ChangeRow.

    C++ hands a QQuickGraphsSurface::ChangeRow around as a copy, so every C++
    QQuickGraphsSurface::ChangeRow behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQuickGraphsSurface::ChangeRow yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickGraphsSurface::ChangeRow that Python can read are attributes, 2 in
    all: 'series', 'row'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickGraphsSurface::ChangeRow::~ChangeRow()': the destructor:
      Python removes its C++ QQuickGraphsSurface::ChangeRow by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QQuickGraphsSurface::ChangeRow is created at the first use, not
      by 'QQuickGraphsSurface::ChangeRow(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickGraphsSurface::ChangeRow back gives a copy
      the ritual made for Python, in a new cute
      QQuickGraphsSurface::ChangeRow.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickGraphsSurface::ChangeRow'

    #  Qt's '~QQuickGraphsSurface::ChangeRow()'. Naming it makes this a value
    #  class: Python owns every C++ QQuickGraphsSurface::ChangeRow behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QQuickGraphsSurface9ChangeRowD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickGraphsSurface::ChangeRow, each read and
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
    def _getSeries(self) -> Optional[QSurface3DSeries]:
      """
      Reads Qt's data member 'QSurface3DSeries *
      QQuickGraphsSurface::ChangeRow::series'.
      """
      #  reads the data member QSurface3DSeries *
      #      QQuickGraphsSurface::ChangeRow::series
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface9ChangeRow6series',
      )
      from . import QSurface3DSeries
      return QSurface3DSeries._cuteAt(address)

    @row.GET
    def _getRow(self) -> int:
      """
      Reads Qt's data member 'qsizetype QQuickGraphsSurface::ChangeRow::row'.
      """
      #  reads the data member qsizetype QQuickGraphsSurface::ChangeRow::row
      return self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface9ChangeRow3row',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @series.SET
    def _setSeries(self, value: QSurface3DSeries) -> None:
      """
      Writes Qt's data member 'QSurface3DSeries *
      QQuickGraphsSurface::ChangeRow::series'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QSurface3DSeries
      if not isinstance(value, (QSurface3DSeries, NoneType)):
        raise TypeException('series', value, QSurface3DSeries, NoneType)
      #  writes the data member QSurface3DSeries *
      #      QQuickGraphsSurface::ChangeRow::series
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface9ChangeRow6series',
          self._addressOf(value),
      )

    @row.SET
    def _setRow(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      QQuickGraphsSurface::ChangeRow::row'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('row', value, int)
      #  writes the data member qsizetype QQuickGraphsSurface::ChangeRow::row
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface9ChangeRow3row', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ChangeRow:
      """
      Gives a new QQuickGraphsSurface::ChangeRow made by Qt's copy
      constructor: a C++ QQuickGraphsSurface::ChangeRow of its own, which
      Python owns, holding what this one holds.
      """
      return QQuickGraphsSurface.ChangeRow(self)

    def __deepcopy__(self, memo: dict) -> ChangeRow:
      """As '__copy__': C++ copies a QQuickGraphsSurface::ChangeRow whole."""
      return QQuickGraphsSurface.ChangeRow(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsSurface::ChangeRow::ChangeRow()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphssurface-changerow.html#ChangeRow
      """
      #  QQuickGraphsSurface::ChangeRow::ChangeRow()
      self._noteCreation(
          QQuickGraphsSurface.ChangeRow, lambda: Rituals.callFrom(
              'QtGraphs', 'ritual_ZN19QQuickGraphsSurface9ChangeRowC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickGraphsSurface.ChangeRow) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsSurface::ChangeRow::ChangeRow(const
      QQuickGraphsSurface::ChangeRow &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphssurface-changerow.html#ChangeRow

      Parameters
      ----------

      other : QQuickGraphsSurface.ChangeRow
        Passed on as a value: Qt reads the C++
        QQuickGraphsSurface::ChangeRow, which stays Python's own.
      """
      #  QQuickGraphsSurface::ChangeRow::ChangeRow(const
      #      QQuickGraphsSurface::ChangeRow &other)
      self._noteCreation(
          QQuickGraphsSurface.ChangeRow, lambda: Rituals.callFrom(
              'QtGraphs', 'ritual_ZN19QQuickGraphsSurface9ChangeRowC1ERKS0_',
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

  #  Qt's 'QList<QQuickGraphsSurface::ChangeRow>': the list of
  #  QQuickGraphsSurface::ChangeRow, which 'QList[ChangeRow]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  QQuickGraphsSurface::ChangeRow.
  QList.createSpecialization(
      ChangeRow, 'value',
      make='ritual_list_make_QQuickGraphsSurface__ChangeRow',
      add='ritual_list_add_QQuickGraphsSurface__ChangeRow',
      size='ritual_list_size_QQuickGraphsSurface__ChangeRow',
      at='ritual_list_at_QQuickGraphsSurface__ChangeRow',
      drop='ritual_list_drop_QQuickGraphsSurface__ChangeRow',
  )

  class SurfaceModel(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickGraphsSurface::SurfaceModel: a plain Python
    object standing in front of one C++ QQuickGraphsSurface::SurfaceModel.

    C++ hands a QQuickGraphsSurface::SurfaceModel around as a copy, so every
    C++ QQuickGraphsSurface::SurfaceModel behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQuickGraphsSurface::SurfaceModel yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickGraphsSurface::SurfaceModel that Python can read are attributes, 21
    in all: 'model', 'gridModel', 'sliceModel', 'sliceGridModel',
    'fillModel', 'heights', 'indices', 'gridIndices', 'series',
    'gradientTexture', 'texture', 'heightTexture', 'customMaterial',
    'columnCount', 'rowCount', 'picked', 'boundsMin', 'boundsMax',
    'sampleSpace', 'ascendingX', 'ascendingZ'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickGraphsSurface::SurfaceModel::~SurfaceModel()': the
      destructor: Python removes its C++ QQuickGraphsSurface::SurfaceModel by
      it, and has no other use for it.
    - Qt's 'reads the data member QList<SurfaceVertex>
      QQuickGraphsSurface::SurfaceModel::vertices': a list of
      'QQuickGraphsSurface::SurfaceVertex': names
      'QQuickGraphsSurface::SurfaceVertex', which stands beside this class
      inside 'QQuickGraphsSurface' and cannot be named from here.
    - Qt's 'reads the data member SurfaceVertex
      QQuickGraphsSurface::SurfaceModel::selectedVertex': names
      'QQuickGraphsSurface::SurfaceVertex', which stands beside this class
      inside 'QQuickGraphsSurface' and cannot be named from here.

    What to expect
    --------------

    - The C++ QQuickGraphsSurface::SurfaceModel is created at the first use,
      not by 'QQuickGraphsSurface::SurfaceModel(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickGraphsSurface::SurfaceModel back gives a copy
      the ritual made for Python, in a new cute
      QQuickGraphsSurface::SurfaceModel.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickGraphsSurface::SurfaceModel'

    #  Qt's '~QQuickGraphsSurface::SurfaceModel()'. Naming it makes this a
    #  value class: Python owns every C++ QQuickGraphsSurface::SurfaceModel
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QQuickGraphsSurface12SurfaceModelD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickGraphsSurface::SurfaceModel, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    model = Field()
    gridModel = Field()
    sliceModel = Field()
    sliceGridModel = Field()
    fillModel = Field()
    heights = Field()
    indices = Field()
    gridIndices = Field()
    series = Field()
    gradientTexture = Field()
    texture = Field()
    heightTexture = Field()
    customMaterial = Field()
    columnCount = Field()
    rowCount = Field()
    picked = Field()
    boundsMin = Field()
    boundsMax = Field()
    sampleSpace = Field()
    ascendingX = Field()
    ascendingZ = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @model.GET
    def _getModel(self) -> Optional[QQuick3DModel]:
      """
      Reads Qt's data member 'QQuick3DModel *
      QQuickGraphsSurface::SurfaceModel::model'.
      """
      #  reads the data member QQuick3DModel *
      #      QQuickGraphsSurface::SurfaceModel::model
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface12SurfaceModel5model',
      )
      from ..QtQuick3D import QQuick3DModel
      return QQuick3DModel._cuteAt(address)

    @gridModel.GET
    def _getGridModel(self) -> Optional[QQuick3DModel]:
      """
      Reads Qt's data member 'QQuick3DModel *
      QQuickGraphsSurface::SurfaceModel::gridModel'.
      """
      #  reads the data member QQuick3DModel *
      #      QQuickGraphsSurface::SurfaceModel::gridModel
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface12SurfaceModel9gridModel',
      )
      from ..QtQuick3D import QQuick3DModel
      return QQuick3DModel._cuteAt(address)

    @sliceModel.GET
    def _getSliceModel(self) -> Optional[QQuick3DModel]:
      """
      Reads Qt's data member 'QQuick3DModel *
      QQuickGraphsSurface::SurfaceModel::sliceModel'.
      """
      #  reads the data member QQuick3DModel *
      #      QQuickGraphsSurface::SurfaceModel::sliceModel
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface12SurfaceModel10sliceModel',
      )
      from ..QtQuick3D import QQuick3DModel
      return QQuick3DModel._cuteAt(address)

    @sliceGridModel.GET
    def _getSliceGridModel(self) -> Optional[QQuick3DModel]:
      """
      Reads Qt's data member 'QQuick3DModel *
      QQuickGraphsSurface::SurfaceModel::sliceGridModel'.
      """
      #  reads the data member QQuick3DModel *
      #      QQuickGraphsSurface::SurfaceModel::sliceGridModel
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface12SurfaceModel14sliceGridModel',
      )
      from ..QtQuick3D import QQuick3DModel
      return QQuick3DModel._cuteAt(address)

    @fillModel.GET
    def _getFillModel(self) -> Optional[QQuick3DModel]:
      """
      Reads Qt's data member 'QQuick3DModel *
      QQuickGraphsSurface::SurfaceModel::fillModel'.
      """
      #  reads the data member QQuick3DModel *
      #      QQuickGraphsSurface::SurfaceModel::fillModel
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface12SurfaceModel9fillModel',
      )
      from ..QtQuick3D import QQuick3DModel
      return QQuick3DModel._cuteAt(address)

    @heights.GET
    def _getHeights(self) -> QList[QVector4D]:
      """
      Reads Qt's data member 'QList<QVector4D>
      QQuickGraphsSurface::SurfaceModel::heights' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickGraphsSurface::SurfaceModel. It keeps this object alive while it
      is held.
      """
      #  reads the data member QList<QVector4D>
      #      QQuickGraphsSurface::SurfaceModel::heights
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface12SurfaceModel7heights',
      )
      from ..QtGui import QVector4D
      return QList[QVector4D]._cuteInside(address, self)

    @indices.GET
    def _getIndices(self) -> QList['quint32']:
      """
      Reads Qt's data member 'QList<quint32>
      QQuickGraphsSurface::SurfaceModel::indices' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickGraphsSurface::SurfaceModel. It keeps this object alive while it
      is held.
      """
      #  reads the data member QList<quint32>
      #      QQuickGraphsSurface::SurfaceModel::indices
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface12SurfaceModel7indices',
      )
      return QList['quint32']._cuteInside(address, self)

    @gridIndices.GET
    def _getGridIndices(self) -> QList['quint32']:
      """
      Reads Qt's data member 'QList<quint32>
      QQuickGraphsSurface::SurfaceModel::gridIndices' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickGraphsSurface::SurfaceModel. It keeps this object alive while it
      is held.
      """
      #  reads the data member QList<quint32>
      #      QQuickGraphsSurface::SurfaceModel::gridIndices
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface12SurfaceModel11gridIndices',
      )
      return QList['quint32']._cuteInside(address, self)

    @series.GET
    def _getSeries(self) -> Optional[QSurface3DSeries]:
      """
      Reads Qt's data member 'QSurface3DSeries *
      QQuickGraphsSurface::SurfaceModel::series'.
      """
      #  reads the data member QSurface3DSeries *
      #      QQuickGraphsSurface::SurfaceModel::series
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface12SurfaceModel6series',
      )
      from . import QSurface3DSeries
      return QSurface3DSeries._cuteAt(address)

    @gradientTexture.GET
    def _getGradientTexture(self) -> Optional[QQuick3DTexture]:
      """
      Reads Qt's data member 'QQuick3DTexture *
      QQuickGraphsSurface::SurfaceModel::gradientTexture'.
      """
      #  reads the data member QQuick3DTexture *
      #      QQuickGraphsSurface::SurfaceModel::gradientTexture
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface12SurfaceModel15gradientTexture',
      )
      from ..QtQuick3D import QQuick3DTexture
      return QQuick3DTexture._cuteAt(address)

    @texture.GET
    def _getTexture(self) -> Optional[QQuick3DTexture]:
      """
      Reads Qt's data member 'QQuick3DTexture *
      QQuickGraphsSurface::SurfaceModel::texture'.
      """
      #  reads the data member QQuick3DTexture *
      #      QQuickGraphsSurface::SurfaceModel::texture
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface12SurfaceModel7texture',
      )
      from ..QtQuick3D import QQuick3DTexture
      return QQuick3DTexture._cuteAt(address)

    @heightTexture.GET
    def _getHeightTexture(self) -> Optional[QQuick3DTexture]:
      """
      Reads Qt's data member 'QQuick3DTexture *
      QQuickGraphsSurface::SurfaceModel::heightTexture'.
      """
      #  reads the data member QQuick3DTexture *
      #      QQuickGraphsSurface::SurfaceModel::heightTexture
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface12SurfaceModel13heightTexture',
      )
      from ..QtQuick3D import QQuick3DTexture
      return QQuick3DTexture._cuteAt(address)

    @customMaterial.GET
    def _getCustomMaterial(self) -> Optional[QQuick3DCustomMaterial]:
      """
      Reads Qt's data member 'QQuick3DCustomMaterial *
      QQuickGraphsSurface::SurfaceModel::customMaterial'.
      """
      #  reads the data member QQuick3DCustomMaterial *
      #      QQuickGraphsSurface::SurfaceModel::customMaterial
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface12SurfaceModel14customMaterial',
      )
      from ..QtQuick3D import QQuick3DCustomMaterial
      return QQuick3DCustomMaterial._cuteAt(address)

    @columnCount.GET
    def _getColumnCount(self) -> int:
      """
      Reads Qt's data member 'qsizetype
      QQuickGraphsSurface::SurfaceModel::columnCount'.
      """
      #  reads the data member qsizetype
      #      QQuickGraphsSurface::SurfaceModel::columnCount
      return self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface12SurfaceModel11columnCount',
      )

    @rowCount.GET
    def _getRowCount(self) -> int:
      """
      Reads Qt's data member 'qsizetype
      QQuickGraphsSurface::SurfaceModel::rowCount'.
      """
      #  reads the data member qsizetype
      #      QQuickGraphsSurface::SurfaceModel::rowCount
      return self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface12SurfaceModel8rowCount',
      )

    @picked.GET
    def _getPicked(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickGraphsSurface::SurfaceModel::picked'.
      """
      #  reads the data member bool QQuickGraphsSurface::SurfaceModel::picked
      return self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface12SurfaceModel6picked',
      )

    @boundsMin.GET
    def _getBoundsMin(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QQuickGraphsSurface::SurfaceModel::boundsMin' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickGraphsSurface::SurfaceModel. It keeps this object alive while it
      is held.
      """
      #  reads the data member QVector3D
      #      QQuickGraphsSurface::SurfaceModel::boundsMin
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface12SurfaceModel9boundsMin',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @boundsMax.GET
    def _getBoundsMax(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QQuickGraphsSurface::SurfaceModel::boundsMax' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickGraphsSurface::SurfaceModel. It keeps this object alive while it
      is held.
      """
      #  reads the data member QVector3D
      #      QQuickGraphsSurface::SurfaceModel::boundsMax
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface12SurfaceModel9boundsMax',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @sampleSpace.GET
    def _getSampleSpace(self) -> QRect:
      """
      Reads Qt's data member 'QRect
      QQuickGraphsSurface::SurfaceModel::sampleSpace' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickGraphsSurface::SurfaceModel. It keeps this object alive while it
      is held.
      """
      #  reads the data member QRect
      #      QQuickGraphsSurface::SurfaceModel::sampleSpace
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface12SurfaceModel11sampleSpace',
      )
      from ..QtCore import QRect
      return QRect._cuteInside(address, self)

    @ascendingX.GET
    def _getAscendingX(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickGraphsSurface::SurfaceModel::ascendingX'.
      """
      #  reads the data member bool
      #      QQuickGraphsSurface::SurfaceModel::ascendingX
      return self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface12SurfaceModel10ascendingX',
      )

    @ascendingZ.GET
    def _getAscendingZ(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickGraphsSurface::SurfaceModel::ascendingZ'.
      """
      #  reads the data member bool
      #      QQuickGraphsSurface::SurfaceModel::ascendingZ
      return self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface12SurfaceModel10ascendingZ',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @model.SET
    def _setModel(self, value: QQuick3DModel) -> None:
      """
      Writes Qt's data member 'QQuick3DModel *
      QQuickGraphsSurface::SurfaceModel::model'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DModel
      if not isinstance(value, (QQuick3DModel, NoneType)):
        raise TypeException('model', value, QQuick3DModel, NoneType)
      #  writes the data member QQuick3DModel *
      #      QQuickGraphsSurface::SurfaceModel::model
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface12SurfaceModel5model',
          self._addressOf(value),
      )

    @gridModel.SET
    def _setGridModel(self, value: QQuick3DModel) -> None:
      """
      Writes Qt's data member 'QQuick3DModel *
      QQuickGraphsSurface::SurfaceModel::gridModel'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DModel
      if not isinstance(value, (QQuick3DModel, NoneType)):
        raise TypeException('gridModel', value, QQuick3DModel, NoneType)
      #  writes the data member QQuick3DModel *
      #      QQuickGraphsSurface::SurfaceModel::gridModel
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface12SurfaceModel9gridModel',
          self._addressOf(value),
      )

    @sliceModel.SET
    def _setSliceModel(self, value: QQuick3DModel) -> None:
      """
      Writes Qt's data member 'QQuick3DModel *
      QQuickGraphsSurface::SurfaceModel::sliceModel'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DModel
      if not isinstance(value, (QQuick3DModel, NoneType)):
        raise TypeException('sliceModel', value, QQuick3DModel, NoneType)
      #  writes the data member QQuick3DModel *
      #      QQuickGraphsSurface::SurfaceModel::sliceModel
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface12SurfaceModel10sliceModel',
          self._addressOf(value),
      )

    @sliceGridModel.SET
    def _setSliceGridModel(self, value: QQuick3DModel) -> None:
      """
      Writes Qt's data member 'QQuick3DModel *
      QQuickGraphsSurface::SurfaceModel::sliceGridModel'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DModel
      if not isinstance(value, (QQuick3DModel, NoneType)):
        raise TypeException('sliceGridModel', value, QQuick3DModel, NoneType)
      #  writes the data member QQuick3DModel *
      #      QQuickGraphsSurface::SurfaceModel::sliceGridModel
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface12SurfaceModel14sliceGridModel',
          self._addressOf(value),
      )

    @fillModel.SET
    def _setFillModel(self, value: QQuick3DModel) -> None:
      """
      Writes Qt's data member 'QQuick3DModel *
      QQuickGraphsSurface::SurfaceModel::fillModel'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DModel
      if not isinstance(value, (QQuick3DModel, NoneType)):
        raise TypeException('fillModel', value, QQuick3DModel, NoneType)
      #  writes the data member QQuick3DModel *
      #      QQuickGraphsSurface::SurfaceModel::fillModel
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface12SurfaceModel9fillModel',
          self._addressOf(value),
      )

    @heights.SET
    def _setHeights(self, value: QList[QVector4D]) -> None:
      """
      Writes Qt's data member 'QList<QVector4D>
      QQuickGraphsSurface::SurfaceModel::heights'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector4D
      if isinstance(value, (list, tuple)):
        value = QList[QVector4D](value)
      if not isinstance(value, QList[QVector4D]):
        raise TypeException('heights', value, QList[QVector4D])
      #  writes the data member QList<QVector4D>
      #      QQuickGraphsSurface::SurfaceModel::heights
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface12SurfaceModel7heights',
          self._valueOf(value),
      )

    @indices.SET
    def _setIndices(self, value: QList['quint32']) -> None:
      """
      Writes Qt's data member 'QList<quint32>
      QQuickGraphsSurface::SurfaceModel::indices'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList['quint32'](value)
      if not isinstance(value, QList['quint32']):
        raise TypeException('indices', value, QList['quint32'])
      #  writes the data member QList<quint32>
      #      QQuickGraphsSurface::SurfaceModel::indices
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface12SurfaceModel7indices',
          self._valueOf(value),
      )

    @gridIndices.SET
    def _setGridIndices(self, value: QList['quint32']) -> None:
      """
      Writes Qt's data member 'QList<quint32>
      QQuickGraphsSurface::SurfaceModel::gridIndices'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList['quint32'](value)
      if not isinstance(value, QList['quint32']):
        raise TypeException('gridIndices', value, QList['quint32'])
      #  writes the data member QList<quint32>
      #      QQuickGraphsSurface::SurfaceModel::gridIndices
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface12SurfaceModel11gridIndices',
          self._valueOf(value),
      )

    @series.SET
    def _setSeries(self, value: QSurface3DSeries) -> None:
      """
      Writes Qt's data member 'QSurface3DSeries *
      QQuickGraphsSurface::SurfaceModel::series'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QSurface3DSeries
      if not isinstance(value, (QSurface3DSeries, NoneType)):
        raise TypeException('series', value, QSurface3DSeries, NoneType)
      #  writes the data member QSurface3DSeries *
      #      QQuickGraphsSurface::SurfaceModel::series
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface12SurfaceModel6series',
          self._addressOf(value),
      )

    @gradientTexture.SET
    def _setGradientTexture(self, value: QQuick3DTexture) -> None:
      """
      Writes Qt's data member 'QQuick3DTexture *
      QQuickGraphsSurface::SurfaceModel::gradientTexture'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DTexture
      if not isinstance(value, (QQuick3DTexture, NoneType)):
        raise TypeException(
            'gradientTexture', value, QQuick3DTexture, NoneType)
      #  writes the data member QQuick3DTexture *
      #      QQuickGraphsSurface::SurfaceModel::gradientTexture
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface12SurfaceModel15gradientTexture',
          self._addressOf(value),
      )

    @texture.SET
    def _setTexture(self, value: QQuick3DTexture) -> None:
      """
      Writes Qt's data member 'QQuick3DTexture *
      QQuickGraphsSurface::SurfaceModel::texture'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DTexture
      if not isinstance(value, (QQuick3DTexture, NoneType)):
        raise TypeException('texture', value, QQuick3DTexture, NoneType)
      #  writes the data member QQuick3DTexture *
      #      QQuickGraphsSurface::SurfaceModel::texture
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface12SurfaceModel7texture',
          self._addressOf(value),
      )

    @heightTexture.SET
    def _setHeightTexture(self, value: QQuick3DTexture) -> None:
      """
      Writes Qt's data member 'QQuick3DTexture *
      QQuickGraphsSurface::SurfaceModel::heightTexture'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DTexture
      if not isinstance(value, (QQuick3DTexture, NoneType)):
        raise TypeException(
            'heightTexture', value, QQuick3DTexture, NoneType)
      #  writes the data member QQuick3DTexture *
      #      QQuickGraphsSurface::SurfaceModel::heightTexture
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface12SurfaceModel13heightTexture',
          self._addressOf(value),
      )

    @customMaterial.SET
    def _setCustomMaterial(self, value: QQuick3DCustomMaterial) -> None:
      """
      Writes Qt's data member 'QQuick3DCustomMaterial *
      QQuickGraphsSurface::SurfaceModel::customMaterial'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DCustomMaterial
      if not isinstance(value, (QQuick3DCustomMaterial, NoneType)):
        raise TypeException(
            'customMaterial', value, QQuick3DCustomMaterial, NoneType)
      #  writes the data member QQuick3DCustomMaterial *
      #      QQuickGraphsSurface::SurfaceModel::customMaterial
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface12SurfaceModel14customMaterial',
          self._addressOf(value),
      )

    @columnCount.SET
    def _setColumnCount(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      QQuickGraphsSurface::SurfaceModel::columnCount'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('columnCount', value, int)
      #  writes the data member qsizetype
      #      QQuickGraphsSurface::SurfaceModel::columnCount
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface12SurfaceModel11columnCount',
          value,
      )

    @rowCount.SET
    def _setRowCount(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      QQuickGraphsSurface::SurfaceModel::rowCount'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('rowCount', value, int)
      #  writes the data member qsizetype
      #      QQuickGraphsSurface::SurfaceModel::rowCount
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface12SurfaceModel8rowCount', value,
      )

    @picked.SET
    def _setPicked(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickGraphsSurface::SurfaceModel::picked'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('picked', value, bool)
      #  writes the data member bool
      #      QQuickGraphsSurface::SurfaceModel::picked
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface12SurfaceModel6picked', value,
      )

    @boundsMin.SET
    def _setBoundsMin(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QQuickGraphsSurface::SurfaceModel::boundsMin'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('boundsMin', value, QVector3D)
      #  writes the data member QVector3D
      #      QQuickGraphsSurface::SurfaceModel::boundsMin
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface12SurfaceModel9boundsMin',
          self._valueOf(value),
      )

    @boundsMax.SET
    def _setBoundsMax(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QQuickGraphsSurface::SurfaceModel::boundsMax'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('boundsMax', value, QVector3D)
      #  writes the data member QVector3D
      #      QQuickGraphsSurface::SurfaceModel::boundsMax
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface12SurfaceModel9boundsMax',
          self._valueOf(value),
      )

    @sampleSpace.SET
    def _setSampleSpace(self, value: QRect) -> None:
      """
      Writes Qt's data member 'QRect
      QQuickGraphsSurface::SurfaceModel::sampleSpace'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRect
      if not isinstance(value, QRect):
        raise TypeException('sampleSpace', value, QRect)
      #  writes the data member QRect
      #      QQuickGraphsSurface::SurfaceModel::sampleSpace
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface12SurfaceModel11sampleSpace',
          self._valueOf(value),
      )

    @ascendingX.SET
    def _setAscendingX(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickGraphsSurface::SurfaceModel::ascendingX'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('ascendingX', value, bool)
      #  writes the data member bool
      #      QQuickGraphsSurface::SurfaceModel::ascendingX
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface12SurfaceModel10ascendingX',
          value,
      )

    @ascendingZ.SET
    def _setAscendingZ(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickGraphsSurface::SurfaceModel::ascendingZ'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('ascendingZ', value, bool)
      #  writes the data member bool
      #      QQuickGraphsSurface::SurfaceModel::ascendingZ
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface12SurfaceModel10ascendingZ',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SurfaceModel:
      """
      Gives a new QQuickGraphsSurface::SurfaceModel made by Qt's copy
      constructor: a C++ QQuickGraphsSurface::SurfaceModel of its own, which
      Python owns, holding what this one holds.
      """
      return QQuickGraphsSurface.SurfaceModel(self)

    def __deepcopy__(self, memo: dict) -> SurfaceModel:
      """As '__copy__': C++ copies a QQuickGraphsSurface::SurfaceModel whole."""
      return QQuickGraphsSurface.SurfaceModel(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsSurface::SurfaceModel::SurfaceModel()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphssurface-surfacemodel.html
      """
      #  QQuickGraphsSurface::SurfaceModel::SurfaceModel()
      self._noteCreation(
          QQuickGraphsSurface.SurfaceModel, lambda: Rituals.callFrom(
              'QtGraphs', 'ritual_ZN19QQuickGraphsSurface12SurfaceModelC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickGraphsSurface.SurfaceModel) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsSurface::SurfaceModel::SurfaceModel(const
      QQuickGraphsSurface::SurfaceModel &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphssurface-surfacemodel.html

      Parameters
      ----------

      other : QQuickGraphsSurface.SurfaceModel
        Passed on as a value: Qt reads the C++
        QQuickGraphsSurface::SurfaceModel, which stays Python's own.
      """
      #  QQuickGraphsSurface::SurfaceModel::SurfaceModel(const
      #      QQuickGraphsSurface::SurfaceModel &other)
      self._noteCreation(
          QQuickGraphsSurface.SurfaceModel, lambda: Rituals.callFrom(
              'QtGraphs',
              'ritual_ZN19QQuickGraphsSurface12SurfaceModelC1ERKS0_',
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

  #  Qt's 'QList<QQuickGraphsSurface::SurfaceModel *>': the list of
  #  QQuickGraphsSurface::SurfaceModel, which 'QList[SurfaceModel]' gives. It
  #  is made here, so that there is one as soon as there can be a
  #  QQuickGraphsSurface::SurfaceModel.
  QList.createSpecialization(
      SurfaceModel, 'address',
      make='ritual_list_make_QQuickGraphsSurface__SurfaceModel_ptr',
      add='ritual_list_add_QQuickGraphsSurface__SurfaceModel_ptr',
      size='ritual_list_size_QQuickGraphsSurface__SurfaceModel_ptr',
      at='ritual_list_at_QQuickGraphsSurface__SurfaceModel_ptr',
      drop='ritual_list_drop_QQuickGraphsSurface__SurfaceModel_ptr',
  )

  class SurfaceVertex(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickGraphsSurface::SurfaceVertex: a plain Python
    object standing in front of one C++ QQuickGraphsSurface::SurfaceVertex.

    C++ hands a QQuickGraphsSurface::SurfaceVertex around as a copy, so every
    C++ QQuickGraphsSurface::SurfaceVertex behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQuickGraphsSurface::SurfaceVertex yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickGraphsSurface::SurfaceVertex that Python can read are attributes, 3
    in all: 'position', 'uv', 'coord'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickGraphsSurface::SurfaceVertex::~SurfaceVertex()': the
      destructor: Python removes its C++ QQuickGraphsSurface::SurfaceVertex
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQuickGraphsSurface::SurfaceVertex is created at the first use,
      not by 'QQuickGraphsSurface::SurfaceVertex(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickGraphsSurface::SurfaceVertex back gives a
      copy the ritual made for Python, in a new cute
      QQuickGraphsSurface::SurfaceVertex.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickGraphsSurface::SurfaceVertex'

    #  Qt's '~QQuickGraphsSurface::SurfaceVertex()'. Naming it makes this a
    #  value class: Python owns every C++ QQuickGraphsSurface::SurfaceVertex
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QQuickGraphsSurface13SurfaceVertexD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickGraphsSurface::SurfaceVertex, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    position = Field()
    uv = Field()
    coord = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @position.GET
    def _getPosition(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QQuickGraphsSurface::SurfaceVertex::position' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickGraphsSurface::SurfaceVertex. It keeps this object alive while it
      is held.
      """
      #  reads the data member QVector3D
      #      QQuickGraphsSurface::SurfaceVertex::position
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface13SurfaceVertex8position',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @uv.GET
    def _getUv(self) -> QVector2D:
      """
      Reads Qt's data member 'QVector2D
      QQuickGraphsSurface::SurfaceVertex::uv' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QQuickGraphsSurface::SurfaceVertex. It keeps this object alive while it
      is held.
      """
      #  reads the data member QVector2D
      #      QQuickGraphsSurface::SurfaceVertex::uv
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface13SurfaceVertex2uv',
      )
      from ..QtGui import QVector2D
      return QVector2D._cuteInside(address, self)

    @coord.GET
    def _getCoord(self) -> QPoint:
      """
      Reads Qt's data member 'QPoint
      QQuickGraphsSurface::SurfaceVertex::coord' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickGraphsSurface::SurfaceVertex. It keeps this object alive while it
      is held.
      """
      #  reads the data member QPoint
      #      QQuickGraphsSurface::SurfaceVertex::coord
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsSurface13SurfaceVertex5coord',
      )
      from ..QtCore import QPoint
      return QPoint._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @position.SET
    def _setPosition(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QQuickGraphsSurface::SurfaceVertex::position'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('position', value, QVector3D)
      #  writes the data member QVector3D
      #      QQuickGraphsSurface::SurfaceVertex::position
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface13SurfaceVertex8position',
          self._valueOf(value),
      )

    @uv.SET
    def _setUv(self, value: QVector2D) -> None:
      """
      Writes Qt's data member 'QVector2D
      QQuickGraphsSurface::SurfaceVertex::uv'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector2D
      if not isinstance(value, QVector2D):
        raise TypeException('uv', value, QVector2D)
      #  writes the data member QVector2D
      #      QQuickGraphsSurface::SurfaceVertex::uv
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface13SurfaceVertex2uv',
          self._valueOf(value),
      )

    @coord.SET
    def _setCoord(self, value: QPoint) -> None:
      """
      Writes Qt's data member 'QPoint
      QQuickGraphsSurface::SurfaceVertex::coord'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPoint
      if not isinstance(value, QPoint):
        raise TypeException('coord', value, QPoint)
      #  writes the data member QPoint
      #      QQuickGraphsSurface::SurfaceVertex::coord
      self.uglySide.call(
          'ritual_set_19QQuickGraphsSurface13SurfaceVertex5coord',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SurfaceVertex:
      """
      Gives a new QQuickGraphsSurface::SurfaceVertex made by Qt's copy
      constructor: a C++ QQuickGraphsSurface::SurfaceVertex of its own, which
      Python owns, holding what this one holds.
      """
      return QQuickGraphsSurface.SurfaceVertex(self)

    def __deepcopy__(self, memo: dict) -> SurfaceVertex:
      """As '__copy__': C++ copies a QQuickGraphsSurface::SurfaceVertex whole."""
      return QQuickGraphsSurface.SurfaceVertex(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsSurface::SurfaceVertex::SurfaceVertex()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphssurface-surfacevertex.html
      """
      #  QQuickGraphsSurface::SurfaceVertex::SurfaceVertex()
      self._noteCreation(
          QQuickGraphsSurface.SurfaceVertex, lambda: Rituals.callFrom(
              'QtGraphs',
              'ritual_ZN19QQuickGraphsSurface13SurfaceVertexC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickGraphsSurface.SurfaceVertex) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsSurface::SurfaceVertex::SurfaceVertex(const
      QQuickGraphsSurface::SurfaceVertex &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphssurface-surfacevertex.html

      Parameters
      ----------

      other : QQuickGraphsSurface.SurfaceVertex
        Passed on as a value: Qt reads the C++
        QQuickGraphsSurface::SurfaceVertex, which stays Python's own.
      """
      #  QQuickGraphsSurface::SurfaceVertex::SurfaceVertex(const
      #      QQuickGraphsSurface::SurfaceVertex &other)
      self._noteCreation(
          QQuickGraphsSurface.SurfaceVertex, lambda: Rituals.callFrom(
              'QtGraphs',
              'ritual_ZN19QQuickGraphsSurface13SurfaceVertexC1ERKS0_',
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

  #  Qt's 'QList<QQuickGraphsSurface::SurfaceVertex>': the list of
  #  QQuickGraphsSurface::SurfaceVertex, which 'QList[SurfaceVertex]' gives.
  #  It is made here, so that there is one as soon as there can be a
  #  QQuickGraphsSurface::SurfaceVertex.
  QList.createSpecialization(
      SurfaceVertex, 'value',
      make='ritual_list_make_QQuickGraphsSurface__SurfaceVertex',
      add='ritual_list_add_QQuickGraphsSurface__SurfaceVertex',
      size='ritual_list_size_QQuickGraphsSurface__SurfaceVertex',
      at='ritual_list_at_QQuickGraphsSurface__SurfaceVertex',
      drop='ritual_list_drop_QQuickGraphsSurface__SurfaceVertex',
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
    Calls Qt's 'QString QQuickGraphsSurface::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphssurface.html#tr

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
    #  QString QQuickGraphsSurface::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtGraphs', 'ritual_ZN19QQuickGraphsSurface2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(int, QSurface3DSeries)
  @overload(int, NoneType)
  @overload(NoneType, QSurface3DSeries)
  @overload(NoneType, NoneType)
  def appendSeriesFunc(
      list: Optional[int],
      series: Optional[QSurface3DSeries],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsSurface::appendSeriesFunc(QQmlListProperty<QSurface3DSeries>
    *list, QSurface3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#appendSeriesFunc

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QSurface3DSeries>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    series : Optional[QSurface3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::appendSeriesFunc(
    #      QQmlListProperty<QSurface3DSeries> *list, QSurface3DSeries
    #      *series)
    Rituals.callFrom(
        'QtGraphs',
        'ritual_ZN19QQuickGraphsSurface16appendSeriesFuncEP16QQmlListProper'
        'tyI16QSurface3DSeriesEPS1_',
        list, CuteMixin._addressOf(series),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def countSeriesFunc(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQuickGraphsSurface::countSeriesFunc(QQmlListProperty<QSurface3DSeries>
    *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#countSeriesFunc

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QSurface3DSeries>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  qsizetype QQuickGraphsSurface::countSeriesFunc(
    #      QQmlListProperty<QSurface3DSeries> *list)
    return Rituals.callFrom(
        'QtGraphs',
        'ritual_ZN19QQuickGraphsSurface15countSeriesFuncEP16QQmlListPropert'
        'yI16QSurface3DSeriesE',
        list,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def atSeriesFunc(
      list: Optional[int],
      index: int,
  ) -> Optional[QSurface3DSeries]:
    """
    Calls Qt's 'QSurface3DSeries
    *QQuickGraphsSurface::atSeriesFunc(QQmlListProperty<QSurface3DSeries>
    *list, qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#atSeriesFunc

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QSurface3DSeries>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QSurface3DSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSurface3DSeries *QQuickGraphsSurface::atSeriesFunc(
    #      QQmlListProperty<QSurface3DSeries> *list, qsizetype index)
    address = Rituals.callFrom(
        'QtGraphs',
        'ritual_ZN19QQuickGraphsSurface12atSeriesFuncEP16QQmlListPropertyI1'
        '6QSurface3DSeriesEx',
        list, index,
    )
    from . import QSurface3DSeries
    return QSurface3DSeries._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def clearSeriesFunc(list: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsSurface::clearSeriesFunc(QQmlListProperty<QSurface3DSeries>
    *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#clearSeriesFunc

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QSurface3DSeries>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QQuickGraphsSurface::clearSeriesFunc(
    #      QQmlListProperty<QSurface3DSeries> *list)
    Rituals.callFrom(
        'QtGraphs',
        'ritual_ZN19QQuickGraphsSurface15clearSeriesFuncEP16QQmlListPropert'
        'yI16QSurface3DSeriesE',
        list,
    )

  @staticmethod
  def invalidSelectionPosition() -> QPoint:
    """
    Calls Qt's 'QPoint QQuickGraphsSurface::invalidSelectionPosition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#invalidSelectionPosition

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QQuickGraphsSurface::invalidSelectionPosition()
    address = Rituals.callFrom(
        'QtGraphs',
        'ritual_ZN19QQuickGraphsSurface24invalidSelectionPositionEv',
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickGraphsSurface'
  #  The signals Qt declares in QQuickGraphsSurface, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'axisXChanged', 'axisYChanged', 'axisZChanged',
      'selectedSeriesChanged', 'flipHorizontalGridChanged',
      'sliceImageChanged',
  )

  #  A C++ QQuickGraphsSurface Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickGraphsSurface'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickGraphsSurface, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_model = Field()
  m_isIndexDirty = Field()
  m_selectionDirty = Field()
  m_changeTracker = Field()
  m_selectedPoint = Field()
  m_selectedSeries = Field()
  m_flatShadingSupported = Field()
  m_changedItems = Field()
  m_changedRows = Field()
  m_flipHorizontalGrid = Field()
  m_changedTextures = Field()
  m_isSeriesVisibilityDirty = Field()
  m_topGrid = Field()
  m_topGridScale = Field()
  m_topGridRotation = Field()
  m_dataDimensions = Field()
  m_grabresult = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_model.GET
  def _getM_model(self) -> QList[SurfaceModel]:
    """
    Reads Qt's data member 'QList<QQuickGraphsSurface::SurfaceModel *>
    QQuickGraphsSurface::m_model' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickGraphsSurface. It keeps this object alive while it is held.
    """
    #  reads the data member QList<SurfaceModel *>
    #      QQuickGraphsSurface::m_model
    address = self.uglySide.call('ritual_get_19QQuickGraphsSurface7m_model')
    return QList[QQuickGraphsSurface.SurfaceModel]._cuteInside(address, self)

  @m_isIndexDirty.GET
  def _getM_isIndexDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsSurface::m_isIndexDirty'.
    """
    #  reads the data member bool QQuickGraphsSurface::m_isIndexDirty
    return self.uglySide.call(
        'ritual_get_19QQuickGraphsSurface14m_isIndexDirty',
    )

  @m_selectionDirty.GET
  def _getM_selectionDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsSurface::m_selectionDirty'.
    """
    #  reads the data member bool QQuickGraphsSurface::m_selectionDirty
    return self.uglySide.call(
        'ritual_get_19QQuickGraphsSurface16m_selectionDirty',
    )

  @m_changeTracker.GET
  def _getM_changeTracker(self) -> Surface3DChangeBitField:
    """
    Reads Qt's data member 'Surface3DChangeBitField
    QQuickGraphsSurface::m_changeTracker' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickGraphsSurface. It keeps this object alive while it is held.
    """
    #  reads the data member Surface3DChangeBitField
    #      QQuickGraphsSurface::m_changeTracker
    address = self.uglySide.call(
        'ritual_get_19QQuickGraphsSurface15m_changeTracker',
    )
    from . import Surface3DChangeBitField
    return Surface3DChangeBitField._cuteInside(address, self)

  @m_selectedPoint.GET
  def _getM_selectedPoint(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QQuickGraphsSurface::m_selectedPoint' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickGraphsSurface. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPoint QQuickGraphsSurface::m_selectedPoint
    address = self.uglySide.call(
        'ritual_get_19QQuickGraphsSurface15m_selectedPoint',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_selectedSeries.GET
  def _getM_selectedSeries(self) -> Optional[QSurface3DSeries]:
    """
    Reads Qt's data member 'QSurface3DSeries *
    QQuickGraphsSurface::m_selectedSeries'.
    """
    #  reads the data member QSurface3DSeries *
    #      QQuickGraphsSurface::m_selectedSeries
    address = self.uglySide.call(
        'ritual_get_19QQuickGraphsSurface16m_selectedSeries',
    )
    from . import QSurface3DSeries
    return QSurface3DSeries._cuteAt(address)

  @m_flatShadingSupported.GET
  def _getM_flatShadingSupported(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickGraphsSurface::m_flatShadingSupported'.
    """
    #  reads the data member bool QQuickGraphsSurface::m_flatShadingSupported
    return self.uglySide.call(
        'ritual_get_19QQuickGraphsSurface22m_flatShadingSupported',
    )

  @m_changedItems.GET
  def _getM_changedItems(self) -> QList[ChangeItem]:
    """
    Reads Qt's data member 'QList<QQuickGraphsSurface::ChangeItem>
    QQuickGraphsSurface::m_changedItems' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickGraphsSurface. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ChangeItem>
    #      QQuickGraphsSurface::m_changedItems
    address = self.uglySide.call(
        'ritual_get_19QQuickGraphsSurface14m_changedItems',
    )
    return QList[QQuickGraphsSurface.ChangeItem]._cuteInside(address, self)

  @m_changedRows.GET
  def _getM_changedRows(self) -> QList[ChangeRow]:
    """
    Reads Qt's data member 'QList<QQuickGraphsSurface::ChangeRow>
    QQuickGraphsSurface::m_changedRows' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickGraphsSurface. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ChangeRow>
    #      QQuickGraphsSurface::m_changedRows
    address = self.uglySide.call(
        'ritual_get_19QQuickGraphsSurface13m_changedRows',
    )
    return QList[QQuickGraphsSurface.ChangeRow]._cuteInside(address, self)

  @m_flipHorizontalGrid.GET
  def _getM_flipHorizontalGrid(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsSurface::m_flipHorizontalGrid'.
    """
    #  reads the data member bool QQuickGraphsSurface::m_flipHorizontalGrid
    return self.uglySide.call(
        'ritual_get_19QQuickGraphsSurface20m_flipHorizontalGrid',
    )

  @m_changedTextures.GET
  def _getM_changedTextures(self) -> QList[QSurface3DSeries]:
    """
    Reads Qt's data member 'QList<QSurface3DSeries *>
    QQuickGraphsSurface::m_changedTextures' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickGraphsSurface. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSurface3DSeries *>
    #      QQuickGraphsSurface::m_changedTextures
    address = self.uglySide.call(
        'ritual_get_19QQuickGraphsSurface17m_changedTextures',
    )
    from . import QSurface3DSeries
    return QList[QSurface3DSeries]._cuteInside(address, self)

  @m_isSeriesVisibilityDirty.GET
  def _getM_isSeriesVisibilityDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickGraphsSurface::m_isSeriesVisibilityDirty'.
    """
    #  reads the data member bool
    #      QQuickGraphsSurface::m_isSeriesVisibilityDirty
    return self.uglySide.call(
        'ritual_get_19QQuickGraphsSurface25m_isSeriesVisibilityDirty',
    )

  @m_topGrid.GET
  def _getM_topGrid(self) -> Optional[QQuick3DModel]:
    """
    Reads Qt's data member 'QQuick3DModel * QQuickGraphsSurface::m_topGrid'.
    """
    #  reads the data member QQuick3DModel * QQuickGraphsSurface::m_topGrid
    address = self.uglySide.call(
        'ritual_get_19QQuickGraphsSurface9m_topGrid',
    )
    from ..QtQuick3D import QQuick3DModel
    return QQuick3DModel._cuteAt(address)

  @m_topGridScale.GET
  def _getM_topGridScale(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode *
    QQuickGraphsSurface::m_topGridScale'.
    """
    #  reads the data member QQuick3DNode *
    #      QQuickGraphsSurface::m_topGridScale
    address = self.uglySide.call(
        'ritual_get_19QQuickGraphsSurface14m_topGridScale',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @m_topGridRotation.GET
  def _getM_topGridRotation(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode *
    QQuickGraphsSurface::m_topGridRotation'.
    """
    #  reads the data member QQuick3DNode *
    #      QQuickGraphsSurface::m_topGridRotation
    address = self.uglySide.call(
        'ritual_get_19QQuickGraphsSurface17m_topGridRotation',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @m_dataDimensions.GET
  def _getM_dataDimensions(self) -> DataDimensions:
    """
    Reads Qt's data member 'QQuickGraphsSurface::DataDimensions
    QQuickGraphsSurface::m_dataDimensions'.
    """
    #  reads the data member DataDimensions
    #      QQuickGraphsSurface::m_dataDimensions
    return QQuickGraphsSurface.DataDimensions(self.uglySide.call(
        'ritual_get_19QQuickGraphsSurface16m_dataDimensions',
    ))

  @m_grabresult.GET
  def _getM_grabresult(self) -> Optional[QImage]:
    """
    Reads Qt's data member 'QImage * QQuickGraphsSurface::m_grabresult'.
    """
    #  reads the data member QImage * QQuickGraphsSurface::m_grabresult
    address = self.uglySide.call(
        'ritual_get_19QQuickGraphsSurface12m_grabresult',
    )
    from ..QtGui import QImage
    return QImage._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickGraphsSurface::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickGraphsSurface::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK19QQuickGraphsSurface10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def axisX(self) -> Optional[QValue3DAxis]:
    """
    Calls Qt's 'QValue3DAxis *QQuickGraphsSurface::axisX() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphssurface.html#axisX

    Returns
    -------

    Optional[QValue3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QValue3DAxis *QQuickGraphsSurface::axisX() const
    address = self.uglySide.call('ritual_ZNK19QQuickGraphsSurface5axisXEv')
    from . import QValue3DAxis
    return QValue3DAxis._cuteAt(address)

  def axisY(self) -> Optional[QValue3DAxis]:
    """
    Calls Qt's 'QValue3DAxis *QQuickGraphsSurface::axisY() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphssurface.html#axisY

    Returns
    -------

    Optional[QValue3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QValue3DAxis *QQuickGraphsSurface::axisY() const
    address = self.uglySide.call('ritual_ZNK19QQuickGraphsSurface5axisYEv')
    from . import QValue3DAxis
    return QValue3DAxis._cuteAt(address)

  def axisZ(self) -> Optional[QValue3DAxis]:
    """
    Calls Qt's 'QValue3DAxis *QQuickGraphsSurface::axisZ() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphssurface.html#axisZ

    Returns
    -------

    Optional[QValue3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QValue3DAxis *QQuickGraphsSurface::axisZ() const
    address = self.uglySide.call('ritual_ZNK19QQuickGraphsSurface5axisZEv')
    from . import QValue3DAxis
    return QValue3DAxis._cuteAt(address)

  def flipHorizontalGrid(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsSurface::flipHorizontalGrid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#flipHorizontalGrid
    """
    #  bool QQuickGraphsSurface::flipHorizontalGrid() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickGraphsSurface18flipHorizontalGridEv',
    )

  def selectedSeries(self) -> Optional[QSurface3DSeries]:
    """
    Calls Qt's 'QSurface3DSeries *QQuickGraphsSurface::selectedSeries()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#selectedSeries

    Returns
    -------

    Optional[QSurface3DSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSurface3DSeries *QQuickGraphsSurface::selectedSeries() const
    address = self.uglySide.call(
        'ritual_ZNK19QQuickGraphsSurface14selectedSeriesEv',
    )
    from . import QSurface3DSeries
    return QSurface3DSeries._cuteAt(address)

  def hasChangedSeriesList(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsSurface::hasChangedSeriesList() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#hasChangedSeriesList
    """
    #  bool QQuickGraphsSurface::hasChangedSeriesList() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickGraphsSurface20hasChangedSeriesListEv',
    )

  def isSeriesVisibilityDirty(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsSurface::isSeriesVisibilityDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#isSeriesVisibilityDirty
    """
    #  bool QQuickGraphsSurface::isSeriesVisibilityDirty() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickGraphsSurface23isSeriesVisibilityDirtyEv',
    )

  def isDataDirty(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsSurface::isDataDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#isDataDirty
    """
    #  bool QQuickGraphsSurface::isDataDirty() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickGraphsSurface11isDataDirtyEv',
    )

  def isSeriesVisualsDirty(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsSurface::isSeriesVisualsDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#isSeriesVisualsDirty
    """
    #  bool QQuickGraphsSurface::isSeriesVisualsDirty() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickGraphsSurface20isSeriesVisualsDirtyEv',
    )

  def isIndexDirty(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsSurface::isIndexDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#isIndexDirty
    """
    #  bool QQuickGraphsSurface::isIndexDirty() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickGraphsSurface12isIndexDirtyEv',
    )

  def isSelectedPointChanged(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsSurface::isSelectedPointChanged() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#isSelectedPointChanged
    """
    #  bool QQuickGraphsSurface::isSelectedPointChanged() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickGraphsSurface22isSelectedPointChangedEv',
    )

  def isFlipHorizontalGridChanged(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsSurface::isFlipHorizontalGridChanged()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html
    """
    #  bool QQuickGraphsSurface::isFlipHorizontalGridChanged() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickGraphsSurface27isFlipHorizontalGridChangedEv',
    )

  def isSurfaceTextureChanged(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsSurface::isSurfaceTextureChanged() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#isSurfaceTextureChanged
    """
    #  bool QQuickGraphsSurface::isSurfaceTextureChanged() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickGraphsSurface23isSurfaceTextureChangedEv',
    )

  def isChangedTexturesEmpty(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsSurface::isChangedTexturesEmpty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#isChangedTexturesEmpty
    """
    #  bool QQuickGraphsSurface::isChangedTexturesEmpty() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickGraphsSurface22isChangedTexturesEmptyEv',
    )

  @overload(QSurface3DSeries)
  @overload(NoneType)
  def hasSeriesToChangeTexture(
      self,
      series: Optional[QSurface3DSeries],
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickGraphsSurface::hasSeriesToChangeTexture(QSurface3DSeries *series)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#hasSeriesToChangeTexture

    Parameters
    ----------

    series : Optional[QSurface3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickGraphsSurface::hasSeriesToChangeTexture(QSurface3DSeries
    #      *series) const
    return self.uglySide.call(
        'ritual_ZNK19QQuickGraphsSurface24hasSeriesToChangeTextureEP16QSurf'
        'ace3DSeries',
        self._addressOf(series),
    )

  @overload(QAbstract3DSeries.Mesh, QSurface3DSeries)
  @overload(QAbstract3DSeries.Mesh, NoneType)
  def getMeshFileName(
      self,
      mesh: QAbstract3DSeries.Mesh,
      series: Optional[QSurface3DSeries],
  ) -> str:
    """
    Calls Qt's 'QString
    QQuickGraphsSurface::getMeshFileName(QAbstract3DSeries::Mesh mesh,
    QSurface3DSeries *series) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#getMeshFileName

    Parameters
    ----------

    mesh : QAbstract3DSeries.Mesh
      Passed on as its number.

    series : Optional[QSurface3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickGraphsSurface::getMeshFileName(QAbstract3DSeries::Mesh
    #      mesh, QSurface3DSeries *series) const
    return self.uglySide.call(
        'ritual_ZNK19QQuickGraphsSurface15getMeshFileNameEN17QAbstract3DSer'
        'ies4MeshEP16QSurface3DSeries',
        mesh.value, self._addressOf(series),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_model.SET
  def _setM_model(self, value: QList[SurfaceModel]) -> None:
    """
    Writes Qt's data member 'QList<QQuickGraphsSurface::SurfaceModel *>
    QQuickGraphsSurface::m_model'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickGraphsSurface.SurfaceModel](value)
    if not isinstance(value, QList[QQuickGraphsSurface.SurfaceModel]):
      raise TypeException(
          'm_model', value, QList[QQuickGraphsSurface.SurfaceModel])
    #  writes the data member QList<SurfaceModel *>
    #      QQuickGraphsSurface::m_model
    self.uglySide.call(
        'ritual_set_19QQuickGraphsSurface7m_model', self._valueOf(value),
    )

  @m_isIndexDirty.SET
  def _setM_isIndexDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsSurface::m_isIndexDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isIndexDirty', value, bool)
    #  writes the data member bool QQuickGraphsSurface::m_isIndexDirty
    self.uglySide.call(
        'ritual_set_19QQuickGraphsSurface14m_isIndexDirty', value,
    )

  @m_selectionDirty.SET
  def _setM_selectionDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsSurface::m_selectionDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_selectionDirty', value, bool)
    #  writes the data member bool QQuickGraphsSurface::m_selectionDirty
    self.uglySide.call(
        'ritual_set_19QQuickGraphsSurface16m_selectionDirty', value,
    )

  @m_changeTracker.SET
  def _setM_changeTracker(self, value: Surface3DChangeBitField) -> None:
    """
    Writes Qt's data member 'Surface3DChangeBitField
    QQuickGraphsSurface::m_changeTracker'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import Surface3DChangeBitField
    if not isinstance(value, Surface3DChangeBitField):
      raise TypeException('m_changeTracker', value, Surface3DChangeBitField)
    #  writes the data member Surface3DChangeBitField
    #      QQuickGraphsSurface::m_changeTracker
    self.uglySide.call(
        'ritual_set_19QQuickGraphsSurface15m_changeTracker',
        self._valueOf(value),
    )

  @m_selectedPoint.SET
  def _setM_selectedPoint(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QQuickGraphsSurface::m_selectedPoint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_selectedPoint', value, QPoint)
    #  writes the data member QPoint QQuickGraphsSurface::m_selectedPoint
    self.uglySide.call(
        'ritual_set_19QQuickGraphsSurface15m_selectedPoint',
        self._valueOf(value),
    )

  @m_selectedSeries.SET
  def _setM_selectedSeries(self, value: QSurface3DSeries) -> None:
    """
    Writes Qt's data member 'QSurface3DSeries *
    QQuickGraphsSurface::m_selectedSeries'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSurface3DSeries
    if not isinstance(value, (QSurface3DSeries, NoneType)):
      raise TypeException(
          'm_selectedSeries', value, QSurface3DSeries, NoneType)
    #  writes the data member QSurface3DSeries *
    #      QQuickGraphsSurface::m_selectedSeries
    self.uglySide.call(
        'ritual_set_19QQuickGraphsSurface16m_selectedSeries',
        self._addressOf(value),
    )

  @m_flatShadingSupported.SET
  def _setM_flatShadingSupported(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickGraphsSurface::m_flatShadingSupported'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_flatShadingSupported', value, bool)
    #  writes the data member bool
    #      QQuickGraphsSurface::m_flatShadingSupported
    self.uglySide.call(
        'ritual_set_19QQuickGraphsSurface22m_flatShadingSupported', value,
    )

  @m_changedItems.SET
  def _setM_changedItems(self, value: QList[ChangeItem]) -> None:
    """
    Writes Qt's data member 'QList<QQuickGraphsSurface::ChangeItem>
    QQuickGraphsSurface::m_changedItems'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickGraphsSurface.ChangeItem](value)
    if not isinstance(value, QList[QQuickGraphsSurface.ChangeItem]):
      raise TypeException(
          'm_changedItems', value, QList[QQuickGraphsSurface.ChangeItem])
    #  writes the data member QList<ChangeItem>
    #      QQuickGraphsSurface::m_changedItems
    self.uglySide.call(
        'ritual_set_19QQuickGraphsSurface14m_changedItems',
        self._valueOf(value),
    )

  @m_changedRows.SET
  def _setM_changedRows(self, value: QList[ChangeRow]) -> None:
    """
    Writes Qt's data member 'QList<QQuickGraphsSurface::ChangeRow>
    QQuickGraphsSurface::m_changedRows'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickGraphsSurface.ChangeRow](value)
    if not isinstance(value, QList[QQuickGraphsSurface.ChangeRow]):
      raise TypeException(
          'm_changedRows', value, QList[QQuickGraphsSurface.ChangeRow])
    #  writes the data member QList<ChangeRow>
    #      QQuickGraphsSurface::m_changedRows
    self.uglySide.call(
        'ritual_set_19QQuickGraphsSurface13m_changedRows',
        self._valueOf(value),
    )

  @m_flipHorizontalGrid.SET
  def _setM_flipHorizontalGrid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsSurface::m_flipHorizontalGrid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_flipHorizontalGrid', value, bool)
    #  writes the data member bool QQuickGraphsSurface::m_flipHorizontalGrid
    self.uglySide.call(
        'ritual_set_19QQuickGraphsSurface20m_flipHorizontalGrid', value,
    )

  @m_changedTextures.SET
  def _setM_changedTextures(self, value: QList[QSurface3DSeries]) -> None:
    """
    Writes Qt's data member 'QList<QSurface3DSeries *>
    QQuickGraphsSurface::m_changedTextures'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSurface3DSeries
    if isinstance(value, (list, tuple)):
      value = QList[QSurface3DSeries](value)
    if not isinstance(value, QList[QSurface3DSeries]):
      raise TypeException(
          'm_changedTextures', value, QList[QSurface3DSeries])
    #  writes the data member QList<QSurface3DSeries *>
    #      QQuickGraphsSurface::m_changedTextures
    self.uglySide.call(
        'ritual_set_19QQuickGraphsSurface17m_changedTextures',
        self._valueOf(value),
    )

  @m_isSeriesVisibilityDirty.SET
  def _setM_isSeriesVisibilityDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickGraphsSurface::m_isSeriesVisibilityDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isSeriesVisibilityDirty', value, bool)
    #  writes the data member bool
    #      QQuickGraphsSurface::m_isSeriesVisibilityDirty
    self.uglySide.call(
        'ritual_set_19QQuickGraphsSurface25m_isSeriesVisibilityDirty', value,
    )

  @m_topGrid.SET
  def _setM_topGrid(self, value: QQuick3DModel) -> None:
    """
    Writes Qt's data member 'QQuick3DModel * QQuickGraphsSurface::m_topGrid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DModel
    if not isinstance(value, (QQuick3DModel, NoneType)):
      raise TypeException('m_topGrid', value, QQuick3DModel, NoneType)
    #  writes the data member QQuick3DModel * QQuickGraphsSurface::m_topGrid
    self.uglySide.call(
        'ritual_set_19QQuickGraphsSurface9m_topGrid', self._addressOf(value),
    )

  @m_topGridScale.SET
  def _setM_topGridScale(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode *
    QQuickGraphsSurface::m_topGridScale'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DNode
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException('m_topGridScale', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode *
    #      QQuickGraphsSurface::m_topGridScale
    self.uglySide.call(
        'ritual_set_19QQuickGraphsSurface14m_topGridScale',
        self._addressOf(value),
    )

  @m_topGridRotation.SET
  def _setM_topGridRotation(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode *
    QQuickGraphsSurface::m_topGridRotation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DNode
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException('m_topGridRotation', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode *
    #      QQuickGraphsSurface::m_topGridRotation
    self.uglySide.call(
        'ritual_set_19QQuickGraphsSurface17m_topGridRotation',
        self._addressOf(value),
    )

  @m_dataDimensions.SET
  def _setM_dataDimensions(self, value: DataDimensions) -> None:
    """
    Writes Qt's data member 'QQuickGraphsSurface::DataDimensions
    QQuickGraphsSurface::m_dataDimensions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickGraphsSurface.DataDimensions):
      raise TypeException(
          'm_dataDimensions', value, QQuickGraphsSurface.DataDimensions)
    #  writes the data member DataDimensions
    #      QQuickGraphsSurface::m_dataDimensions
    self.uglySide.call(
        'ritual_set_19QQuickGraphsSurface16m_dataDimensions', value.value,
    )

  @m_grabresult.SET
  def _setM_grabresult(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage * QQuickGraphsSurface::m_grabresult'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if not isinstance(value, (QImage, NoneType)):
      raise TypeException('m_grabresult', value, QImage, NoneType)
    #  writes the data member QImage * QQuickGraphsSurface::m_grabresult
    self.uglySide.call(
        'ritual_set_19QQuickGraphsSurface12m_grabresult',
        self._addressOf(value),
    )

  @overload(QValue3DAxis)
  @overload(NoneType)
  def setAxisX(self, axis: Optional[QValue3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::setAxisX(QValue3DAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphssurface.html#setAxisX

    Parameters
    ----------

    axis : Optional[QValue3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::setAxisX(QValue3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface8setAxisXEP12QValue3DAxis',
        self._addressOf(axis),
    )

  @overload(QValue3DAxis)
  @overload(NoneType)
  def setAxisY(self, axis: Optional[QValue3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::setAxisY(QValue3DAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphssurface.html#setAxisY

    Parameters
    ----------

    axis : Optional[QValue3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::setAxisY(QValue3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface8setAxisYEP12QValue3DAxis',
        self._addressOf(axis),
    )

  @overload(QValue3DAxis)
  @overload(NoneType)
  def setAxisZ(self, axis: Optional[QValue3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::setAxisZ(QValue3DAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphssurface.html#setAxisZ

    Parameters
    ----------

    axis : Optional[QValue3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::setAxisZ(QValue3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface8setAxisZEP12QValue3DAxis',
        self._addressOf(axis),
    )

  @overload(bool)
  def setFlipHorizontalGrid(self, flip: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::setFlipHorizontalGrid(bool flip)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#setFlipHorizontalGrid

    Parameters
    ----------

    flip : bool
      Passed on as it is.
    """
    #  void QQuickGraphsSurface::setFlipHorizontalGrid(bool flip)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface21setFlipHorizontalGridEb', flip,
    )

  @overload(QPoint, QSurface3DSeries, bool)
  @overload(QPoint, NoneType, bool)
  def setSelectedPoint(
      self,
      position: QPoint,
      series: Optional[QSurface3DSeries],
      enterSlice: bool,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::setSelectedPoint(QPoint position,
    QSurface3DSeries *series, bool enterSlice)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#setSelectedPoint

    Parameters
    ----------

    position : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    series : Optional[QSurface3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    enterSlice : bool
      Passed on as it is.
    """
    #  void QQuickGraphsSurface::setSelectedPoint(QPoint position,
    #      QSurface3DSeries *series, bool enterSlice)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface16setSelectedPointE6QPointP16QSurfac'
        'e3DSeriesb',
        self._valueOf(position), self._addressOf(series), enterSlice,
    )

  @overload(QtGraphs3D.SelectionFlags)
  def setSelectionMode(self, mode: QtGraphs3D.SelectionFlags) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsSurface::setSelectionMode(QtGraphs3D::SelectionFlags mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#setSelectionMode

    Parameters
    ----------

    mode : QtGraphs3D.SelectionFlags
      Passed on as its number.
    """
    #  void QQuickGraphsSurface::setSelectionMode(QtGraphs3D::SelectionFlags
    #      mode)
    ritual = (
        'ritual_ZN19QQuickGraphsSurface16setSelectionModeE6QFlagsIN10QtGrap'
        'hs3D13SelectionFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsSurface16setSelectionModeE6QFlagsIN10'
          'QtGraphs3D13SelectionFlagEE')
    self.uglySide.call(ritual, mode.value)

  @overload(DataDimensions)
  def setDataDimensions(self, dimension: DataDimensions) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::setDataDimensions(DataDimensions
    dimension)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#setDataDimensions

    Parameters
    ----------

    dimension : DataDimensions
      Passed on as its number.
    """
    #  void QQuickGraphsSurface::setDataDimensions(DataDimensions dimension)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface17setDataDimensionsE6QFlagsINS_13Dat'
        'aDimensionEE',
        dimension.value,
    )

  @overload(bool)
  def setSeriesVisibilityDirty(self, dirty: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::setSeriesVisibilityDirty(bool
    dirty)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#setSeriesVisibilityDirty

    Parameters
    ----------

    dirty : bool
      Passed on as it is.
    """
    #  void QQuickGraphsSurface::setSeriesVisibilityDirty(bool dirty)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface24setSeriesVisibilityDirtyEb', dirty,
    )

  @overload(bool)
  def setDataDirty(self, dirty: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::setDataDirty(bool dirty)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#setDataDirty

    Parameters
    ----------

    dirty : bool
      Passed on as it is.
    """
    #  void QQuickGraphsSurface::setDataDirty(bool dirty)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface12setDataDirtyEb', dirty,
    )

  @overload(bool)
  def setSeriesVisualsDirty(self, dirty: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::setSeriesVisualsDirty(bool dirty)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#setSeriesVisualsDirty

    Parameters
    ----------

    dirty : bool
      Passed on as it is.
    """
    #  void QQuickGraphsSurface::setSeriesVisualsDirty(bool dirty)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface21setSeriesVisualsDirtyEb', dirty,
    )

  @overload(bool)
  def setIndexDirty(self, dirty: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::setIndexDirty(bool dirty)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#setIndexDirty

    Parameters
    ----------

    dirty : bool
      Passed on as it is.
    """
    #  void QQuickGraphsSurface::setIndexDirty(bool dirty)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface13setIndexDirtyEb', dirty,
    )

  @overload(bool)
  def setSelectedPointChanged(self, changed: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::setSelectedPointChanged(bool
    changed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#setSelectedPointChanged

    Parameters
    ----------

    changed : bool
      Passed on as it is.
    """
    #  void QQuickGraphsSurface::setSelectedPointChanged(bool changed)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface23setSelectedPointChangedEb', changed,
    )

  @overload(bool)
  def setFlipHorizontalGridChanged(self, changed: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::setFlipHorizontalGridChanged(bool
    changed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html

    Parameters
    ----------

    changed : bool
      Passed on as it is.
    """
    #  void QQuickGraphsSurface::setFlipHorizontalGridChanged(bool changed)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface28setFlipHorizontalGridChangedEb',
        changed,
    )

  @overload(bool)
  def setSurfaceTextureChanged(self, changed: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::setSurfaceTextureChanged(bool
    changed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#setSurfaceTextureChanged

    Parameters
    ----------

    changed : bool
      Passed on as it is.
    """
    #  void QQuickGraphsSurface::setSurfaceTextureChanged(bool changed)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface24setSurfaceTextureChangedEb',
        changed,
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
  @overload(QQuickItem)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuickItem] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuickGraphsSurface::QQuickGraphsSurface(QQuickItem *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#QQuickGraphsSurface

    Parameters
    ----------

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickGraphsSurface::QQuickGraphsSurface(QQuickItem *parent)
    self._noteCreation(QQuickGraphsSurface, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN19QQuickGraphsSurfaceC1EP10QQuickItem',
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

  @overload(QSurface3DSeries)
  @overload(NoneType)
  def addSeries(self, series: Optional[QSurface3DSeries]) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::addSeries(QSurface3DSeries
    *series)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphssurface.html#addSeries

    Parameters
    ----------

    series : Optional[QSurface3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::addSeries(QSurface3DSeries *series)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface9addSeriesEP16QSurface3DSeries',
        self._addressOf(series),
    )

  @overload(QSurface3DSeries)
  @overload(NoneType)
  def removeSeries(self, series: Optional[QSurface3DSeries]) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::removeSeries(QSurface3DSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#removeSeries

    Parameters
    ----------

    series : Optional[QSurface3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::removeSeries(QSurface3DSeries *series)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface12removeSeriesEP16QSurface3DSeries',
        self._addressOf(series),
    )

  def clearSelection(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::clearSelection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#clearSelection
    """
    #  void QQuickGraphsSurface::clearSelection()
    ritual = 'ritual_ZN19QQuickGraphsSurface14clearSelectionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickGraphsSurface14clearSelectionEv'
    self.uglySide.call(ritual)

  def isFlatShadingSupported(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsSurface::isFlatShadingSupported()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#isFlatShadingSupported
    """
    #  bool QQuickGraphsSurface::isFlatShadingSupported()
    return self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface22isFlatShadingSupportedEv',
    )

  def surfaceSeriesList(self) -> QList[QSurface3DSeries]:
    """
    Calls Qt's 'QList<QSurface3DSeries *>
    QQuickGraphsSurface::surfaceSeriesList()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#surfaceSeriesList

    Returns
    -------

    QList[QSurface3DSeries]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QSurface3DSeries *> QQuickGraphsSurface::surfaceSeriesList()
    address = self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface17surfaceSeriesListEv',
    )
    from . import QSurface3DSeries
    return QList[QSurface3DSeries]._cuteOwning(address)

  @overload(QSurface3DSeries)
  @overload(NoneType)
  def updateSurfaceTexture(self, series: Optional[QSurface3DSeries]) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsSurface::updateSurfaceTexture(QSurface3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#updateSurfaceTexture

    Parameters
    ----------

    series : Optional[QSurface3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::updateSurfaceTexture(QSurface3DSeries
    #      *series)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface20updateSurfaceTextureEP16QSurface3D'
        'Series',
        self._addressOf(series),
    )

  def dataDimensions(self) -> DataDimensions:
    """
    Calls Qt's 'DataDimensions QQuickGraphsSurface::dataDimensions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#dataDimensions

    Returns
    -------

    DataDimensions
      The value standing for the combination Qt gave back.
    """
    #  DataDimensions QQuickGraphsSurface::dataDimensions()
    return QQuickGraphsSurface.DataDimensions(self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface14dataDimensionsEv',
    ))

  def changedSeriesList(self) -> QList[QAbstract3DSeries]:
    """
    Calls Qt's 'QList<QAbstract3DSeries *>
    QQuickGraphsSurface::changedSeriesList()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#changedSeriesList

    Returns
    -------

    QList[QAbstract3DSeries]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QAbstract3DSeries *> QQuickGraphsSurface::changedSeriesList()
    address = self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface17changedSeriesListEv',
    )
    return QList[QAbstract3DSeries]._cuteOwning(address)

  @overload(QAbstract3DAxis.AxisOrientation, bool)
  def handleAxisAutoAdjustRangeChangedInOrientation(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      autoAdjust: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsSurface::handleAxisAutoAdjustRangeChangedInOrientation(
    QAbstract3DAxis::AxisOrientation orientation, bool autoAdjust)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    autoAdjust : bool
      Passed on as it is.
    """
    #  void QQuickGraphsSurface::
    #      handleAxisAutoAdjustRangeChangedInOrientation(QAbstract3DAxis::
    #      AxisOrientation orientation, bool autoAdjust)
    ritual = (
        'ritual_ZN19QQuickGraphsSurface45handleAxisAutoAdjustRangeChangedIn'
        'OrientationEN15QAbstract3DAxis15AxisOrientationEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsSurface45handleAxisAutoAdjustRangeCha'
          'ngedInOrientationEN15QAbstract3DAxis15AxisOrientationEb')
    self.uglySide.call(ritual, orientation.value, autoAdjust)

  @overload(QObject)
  @overload(NoneType)
  def handleAxisRangeChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsSurface::handleAxisRangeChangedBySender(QObject *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::handleAxisRangeChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN19QQuickGraphsSurface30handleAxisRangeChangedBySenderEP7Q'
        'Object')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsSurface30handleAxisRangeChangedBySend'
          'erEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(QObject)
  @overload(NoneType)
  def handleSeriesVisibilityChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsSurface::handleSeriesVisibilityChangedBySender(QObject
    *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      QQuickGraphsSurface::handleSeriesVisibilityChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN19QQuickGraphsSurface37handleSeriesVisibilityChangedBySen'
        'derEP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsSurface37handleSeriesVisibilityChange'
          'dBySenderEP7QObject')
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
    QQuickGraphsSurface::handleItemLabelVisibleChangedBySender(bool visible,
    QObject *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html

    Parameters
    ----------

    visible : bool
      Passed on as it is.

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::handleItemLabelVisibleChangedBySender(bool
    #      visible, QObject *sender)
    ritual = (
        'ritual_ZN19QQuickGraphsSurface37handleItemLabelVisibleChangedBySen'
        'derEbP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsSurface37handleItemLabelVisibleChange'
          'dBySenderEbP7QObject')
    self.uglySide.call(ritual, visible, self._addressOf(sender, 'QObject'))

  def adjustAxisRanges(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::adjustAxisRanges()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#adjustAxisRanges
    """
    #  void QQuickGraphsSurface::adjustAxisRanges()
    ritual = 'ritual_ZN19QQuickGraphsSurface16adjustAxisRangesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickGraphsSurface16adjustAxisRangesEv'
    self.uglySide.call(ritual)

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def handleMultiAxisChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsSurface::handleMultiAxisChanged(QAbstract3DAxis *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#handleMultiAxisChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::handleMultiAxisChanged(QAbstract3DAxis
    #      *axis)
    ritual = (
        'ritual_ZN19QQuickGraphsSurface22handleMultiAxisChangedEP15QAbstrac'
        't3DAxis')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsSurface22handleMultiAxisChangedEP15QA'
          'bstract3DAxis')
    self.uglySide.call(ritual, self._addressOf(axis))

  def handleLightingModeChanged(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::handleLightingModeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#handleLightingModeChanged
    """
    #  void QQuickGraphsSurface::handleLightingModeChanged()
    ritual = 'ritual_ZN19QQuickGraphsSurface25handleLightingModeChangedEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsSurface25handleLightingModeChangedEv')
    self.uglySide.call(ritual)

  @overload(int, int, QtGraphs3D.SliceCaptureType)
  def renderSliceToImage(
      self,
      index: int,
      requestedIndex: int,
      sliceType: QtGraphs3D.SliceCaptureType,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::renderSliceToImage(int index, int
    requestedIndex, QtGraphs3D::SliceCaptureType sliceType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#renderSliceToImage

    Parameters
    ----------

    index : int
      Passed on as it is.

    requestedIndex : int
      Passed on as it is.

    sliceType : QtGraphs3D.SliceCaptureType
      Passed on as its number.
    """
    #  void QQuickGraphsSurface::renderSliceToImage(int index, int
    #      requestedIndex, QtGraphs3D::SliceCaptureType sliceType)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface18renderSliceToImageEiiN10QtGraphs3D'
        '16SliceCaptureTypeE',
        index, requestedIndex, sliceType.value,
    )

  @overload(int, int, QtGraphs3D.SliceCaptureType, QUrl)
  def renderSliceToImage(
      self,
      index: int,
      requestedIndex: int,
      sliceType: QtGraphs3D.SliceCaptureType,
      filePath: QUrl,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::renderSliceToImage(int index, int
    requestedIndex, QtGraphs3D::SliceCaptureType sliceType, const QUrl
    &filePath)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#renderSliceToImage

    Parameters
    ----------

    index : int
      Passed on as it is.

    requestedIndex : int
      Passed on as it is.

    sliceType : QtGraphs3D.SliceCaptureType
      Passed on as its number.

    filePath : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQuickGraphsSurface::renderSliceToImage(int index, int
    #      requestedIndex, QtGraphs3D::SliceCaptureType sliceType, const QUrl
    #      &filePath)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface18renderSliceToImageEiiN10QtGraphs3D'
        '16SliceCaptureTypeERK4QUrl',
        index, requestedIndex, sliceType.value, self._valueOf(filePath),
    )

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#componentComplete
    """
    #  void QQuickGraphsSurface::componentComplete()
    ritual = 'ritual_ZN19QQuickGraphsSurface17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickGraphsSurface17componentCompleteEv'
    self.uglySide.call(ritual)

  def synchData(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::synchData()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphssurface.html#synchData
    """
    #  void QQuickGraphsSurface::synchData()
    ritual = 'ritual_ZN19QQuickGraphsSurface9synchDataEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickGraphsSurface9synchDataEv'
    self.uglySide.call(ritual)

  def updateGraph(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::updateGraph()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#updateGraph
    """
    #  void QQuickGraphsSurface::updateGraph()
    ritual = 'ritual_ZN19QQuickGraphsSurface11updateGraphEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickGraphsSurface11updateGraphEv'
    self.uglySide.call(ritual)

  def calculateSceneScalingFactors(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::calculateSceneScalingFactors()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html
    """
    #  void QQuickGraphsSurface::calculateSceneScalingFactors()
    ritual = 'ritual_ZN19QQuickGraphsSurface28calculateSceneScalingFactorsEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsSurface28calculateSceneScalingFactors'
          'Ev')
    self.uglySide.call(ritual)

  def toggleSliceGraph(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::toggleSliceGraph()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#toggleSliceGraph
    """
    #  void QQuickGraphsSurface::toggleSliceGraph()
    ritual = 'ritual_ZN19QQuickGraphsSurface16toggleSliceGraphEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickGraphsSurface16toggleSliceGraphEv'
    self.uglySide.call(ritual)

  def updateSingleHighlightColor(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::updateSingleHighlightColor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html
    """
    #  void QQuickGraphsSurface::updateSingleHighlightColor()
    ritual = 'ritual_ZN19QQuickGraphsSurface26updateSingleHighlightColorEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsSurface26updateSingleHighlightColorEv')
    self.uglySide.call(ritual)

  def updateLightStrength(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::updateLightStrength()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#updateLightStrength
    """
    #  void QQuickGraphsSurface::updateLightStrength()
    ritual = 'ritual_ZN19QQuickGraphsSurface19updateLightStrengthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickGraphsSurface19updateLightStrengthEv'
    self.uglySide.call(ritual)

  def handleThemeTypeChange(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::handleThemeTypeChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#handleThemeTypeChange
    """
    #  void QQuickGraphsSurface::handleThemeTypeChange()
    ritual = 'ritual_ZN19QQuickGraphsSurface21handleThemeTypeChangeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickGraphsSurface21handleThemeTypeChangeEv'
    self.uglySide.call(ritual)

  @overload(QPointF)
  def doPicking(self, position: QPointF) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsSurface::doPicking(QPointF position)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphssurface.html#doPicking

    Parameters
    ----------

    position : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  bool QQuickGraphsSurface::doPicking(QPointF position)
    ritual = 'ritual_ZN19QQuickGraphsSurface9doPickingE7QPointF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickGraphsSurface9doPickingE7QPointF'
    return self.uglySide.call(ritual, self._valueOf(position, 'QPointF'))

  @overload(QVector3D, QVector3D)
  def doRayPicking(self, origin: QVector3D, direction: QVector3D) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsSurface::doRayPicking(QVector3D origin,
    QVector3D direction)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#doRayPicking

    Parameters
    ----------

    origin : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    direction : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  bool QQuickGraphsSurface::doRayPicking(QVector3D origin, QVector3D
    #      direction)
    ritual = 'ritual_ZN19QQuickGraphsSurface12doRayPickingE9QVector3DS0_'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsSurface12doRayPickingE9QVector3DS0_')
    return self.uglySide.call(
        ritual, self._valueOf(origin), self._valueOf(direction),
    )

  @overload(QAbstract3DSeries, QAbstract3DAxis.AxisOrientation)
  @overload(NoneType, QAbstract3DAxis.AxisOrientation)
  def getSeriesMultiAxis(
      self,
      series: Optional[QAbstract3DSeries],
      orientation: QAbstract3DAxis.AxisOrientation,
  ) -> Optional[QAbstract3DAxis]:
    """
    Calls Qt's 'QAbstract3DAxis
    *QQuickGraphsSurface::getSeriesMultiAxis(QAbstract3DSeries *series,
    QAbstract3DAxis::AxisOrientation orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#getSeriesMultiAxis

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
    #      *QQuickGraphsSurface::getSeriesMultiAxis(QAbstract3DSeries
    #      *series, QAbstract3DAxis::AxisOrientation orientation)
    ritual = (
        'ritual_ZN19QQuickGraphsSurface18getSeriesMultiAxisEP17QAbstract3DS'
        'eriesN15QAbstract3DAxis15AxisOrientationE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsSurface18getSeriesMultiAxisEP17QAbstr'
          'act3DSeriesN15QAbstract3DAxis15AxisOrientationE')
    address = self.uglySide.call(
        ritual, self._addressOf(series), orientation.value,
    )
    return QAbstract3DAxis._cuteAt(address)

  def createSliceView(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::createSliceView()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#createSliceView
    """
    #  void QQuickGraphsSurface::createSliceView()
    ritual = 'ritual_ZN19QQuickGraphsSurface15createSliceViewEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickGraphsSurface15createSliceViewEv'
    self.uglySide.call(ritual)

  @overload(str, QVector3D)
  def updateSliceItemLabel(self, label: str, position: QVector3D) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::updateSliceItemLabel(const QString
    &label, QVector3D position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#updateSliceItemLabel

    Parameters
    ----------

    label : str
      Passed on as it is: a QString is made of it for the call.

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuickGraphsSurface::updateSliceItemLabel(const QString &label,
    #      QVector3D position)
    ritual = (
        'ritual_ZN19QQuickGraphsSurface20updateSliceItemLabelERK7QString9QV'
        'ector3D')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsSurface20updateSliceItemLabelERK7QStr'
          'ing9QVector3D')
    self.uglySide.call(ritual, label, self._valueOf(position))

  @overload(QtGraphs3D.SelectionFlags)
  def updateSelectionMode(self, mode: QtGraphs3D.SelectionFlags) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsSurface::updateSelectionMode(QtGraphs3D::SelectionFlags
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#updateSelectionMode

    Parameters
    ----------

    mode : QtGraphs3D.SelectionFlags
      Passed on as its number.
    """
    #  void QQuickGraphsSurface::updateSelectionMode(QtGraphs3D::
    #      SelectionFlags mode)
    ritual = (
        'ritual_ZN19QQuickGraphsSurface19updateSelectionModeE6QFlagsIN10QtG'
        'raphs3D13SelectionFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsSurface19updateSelectionModeE6QFlagsI'
          'N10QtGraphs3D13SelectionFlagEE')
    self.uglySide.call(ritual, mode.value)

  @overload(int, int, QtGraphs3D.SliceCaptureType)
  def createOffscreenSliceView(
      self,
      index: int,
      requestedIndex: int,
      sliceType: QtGraphs3D.SliceCaptureType,
  ) -> Optional[QQuick3DViewport]:
    """
    Calls Qt's 'QQuick3DViewport
    *QQuickGraphsSurface::createOffscreenSliceView(int index, int
    requestedIndex, QtGraphs3D::SliceCaptureType sliceType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#createOffscreenSliceView

    Parameters
    ----------

    index : int
      Passed on as it is.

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
    #  QQuick3DViewport *QQuickGraphsSurface::createOffscreenSliceView(int
    #      index, int requestedIndex, QtGraphs3D::SliceCaptureType sliceType)
    address = self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface24createOffscreenSliceViewEiiN10QtGr'
        'aphs3D16SliceCaptureTypeE',
        index, requestedIndex, sliceType.value,
    )
    return QQuick3DViewport._cuteAt(address)

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def handleAxisXChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::handleAxisXChanged(QAbstract3DAxis
    *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#handleAxisXChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::handleAxisXChanged(QAbstract3DAxis *axis)
    ritual = (
        'ritual_ZN19QQuickGraphsSurface18handleAxisXChangedEP15QAbstract3DA'
        'xis')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsSurface18handleAxisXChangedEP15QAbstr'
          'act3DAxis')
    self.uglySide.call(ritual, self._addressOf(axis))

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def handleAxisYChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::handleAxisYChanged(QAbstract3DAxis
    *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#handleAxisYChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::handleAxisYChanged(QAbstract3DAxis *axis)
    ritual = (
        'ritual_ZN19QQuickGraphsSurface18handleAxisYChangedEP15QAbstract3DA'
        'xis')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsSurface18handleAxisYChangedEP15QAbstr'
          'act3DAxis')
    self.uglySide.call(ritual, self._addressOf(axis))

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def handleAxisZChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::handleAxisZChanged(QAbstract3DAxis
    *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#handleAxisZChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::handleAxisZChanged(QAbstract3DAxis *axis)
    ritual = (
        'ritual_ZN19QQuickGraphsSurface18handleAxisZChangedEP15QAbstract3DA'
        'xis')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsSurface18handleAxisZChangedEP15QAbstr'
          'act3DAxis')
    self.uglySide.call(ritual, self._addressOf(axis))

  def handleShadingChanged(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::handleShadingChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#handleShadingChanged
    """
    #  void QQuickGraphsSurface::handleShadingChanged()
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface20handleShadingChangedEv',
    )

  def handleWireframeColorChanged(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::handleWireframeColorChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html
    """
    #  void QQuickGraphsSurface::handleWireframeColorChanged()
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface27handleWireframeColorChangedEv',
    )

  @overload(bool)
  def handleFlipHorizontalGridChanged(self, flip: bool) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsSurface::handleFlipHorizontalGridChanged(bool flip)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html

    Parameters
    ----------

    flip : bool
      Passed on as it is.
    """
    #  void QQuickGraphsSurface::handleFlipHorizontalGridChanged(bool flip)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface31handleFlipHorizontalGridChangedEb',
        flip,
    )

  def handleArrayReset(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::handleArrayReset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#handleArrayReset
    """
    #  void QQuickGraphsSurface::handleArrayReset()
    self.uglySide.call('ritual_ZN19QQuickGraphsSurface16handleArrayResetEv')

  @overload(int, int)
  def handleRowsAdded(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::handleRowsAdded(qsizetype
    startIndex, qsizetype count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#handleRowsAdded

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QQuickGraphsSurface::handleRowsAdded(qsizetype startIndex,
    #      qsizetype count)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface15handleRowsAddedExx',
        startIndex, count,
    )

  @overload(int, int)
  def handleRowsChanged(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::handleRowsChanged(qsizetype
    startIndex, qsizetype count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#handleRowsChanged

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QQuickGraphsSurface::handleRowsChanged(qsizetype startIndex,
    #      qsizetype count)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface17handleRowsChangedExx',
        startIndex, count,
    )

  @overload(int, int)
  def handleRowsRemoved(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::handleRowsRemoved(qsizetype
    startIndex, qsizetype count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#handleRowsRemoved

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QQuickGraphsSurface::handleRowsRemoved(qsizetype startIndex,
    #      qsizetype count)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface17handleRowsRemovedExx',
        startIndex, count,
    )

  @overload(int, int)
  def handleRowsInserted(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::handleRowsInserted(qsizetype
    startIndex, qsizetype count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#handleRowsInserted

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QQuickGraphsSurface::handleRowsInserted(qsizetype startIndex,
    #      qsizetype count)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface18handleRowsInsertedExx',
        startIndex, count,
    )

  @overload(int, int)
  def handleItemChanged(self, rowIndex: int, columnIndex: int) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::handleItemChanged(qsizetype
    rowIndex, qsizetype columnIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#handleItemChanged

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    columnIndex : int
      Passed on as it is.
    """
    #  void QQuickGraphsSurface::handleItemChanged(qsizetype rowIndex,
    #      qsizetype columnIndex)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface17handleItemChangedExx',
        rowIndex, columnIndex,
    )

  @overload(bool)
  def handleFlatShadingSupportedChange(self, supported: bool) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsSurface::handleFlatShadingSupportedChange(bool supported)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html

    Parameters
    ----------

    supported : bool
      Passed on as it is.
    """
    #  void QQuickGraphsSurface::handleFlatShadingSupportedChange(bool
    #      supported)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface32handleFlatShadingSupportedChangeEb',
        supported,
    )

  @overload(QValue3DAxis)
  @overload(NoneType)
  def axisXChanged(self, axis: Optional[QValue3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::axisXChanged(QValue3DAxis *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#axisXChanged

    Parameters
    ----------

    axis : Optional[QValue3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::axisXChanged(QValue3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface12axisXChangedEP12QValue3DAxis',
        self._addressOf(axis),
    )

  @overload(QValue3DAxis)
  @overload(NoneType)
  def axisYChanged(self, axis: Optional[QValue3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::axisYChanged(QValue3DAxis *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#axisYChanged

    Parameters
    ----------

    axis : Optional[QValue3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::axisYChanged(QValue3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface12axisYChangedEP12QValue3DAxis',
        self._addressOf(axis),
    )

  @overload(QValue3DAxis)
  @overload(NoneType)
  def axisZChanged(self, axis: Optional[QValue3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::axisZChanged(QValue3DAxis *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#axisZChanged

    Parameters
    ----------

    axis : Optional[QValue3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::axisZChanged(QValue3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface12axisZChangedEP12QValue3DAxis',
        self._addressOf(axis),
    )

  @overload(QSurface3DSeries)
  @overload(NoneType)
  def selectedSeriesChanged(
      self,
      series: Optional[QSurface3DSeries],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsSurface::selectedSeriesChanged(QSurface3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#selectedSeriesChanged

    Parameters
    ----------

    series : Optional[QSurface3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::selectedSeriesChanged(QSurface3DSeries
    #      *series)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface21selectedSeriesChangedEP16QSurface3'
        'DSeries',
        self._addressOf(series),
    )

  @overload(bool)
  def flipHorizontalGridChanged(self, flip: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::flipHorizontalGridChanged(bool
    flip)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#flipHorizontalGridChanged

    Parameters
    ----------

    flip : bool
      Passed on as it is.
    """
    #  void QQuickGraphsSurface::flipHorizontalGridChanged(bool flip)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface25flipHorizontalGridChangedEb', flip,
    )

  @overload(QImage)
  def sliceImageChanged(self, image: QImage) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::sliceImageChanged(const QImage
    &image)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#sliceImageChanged

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  void QQuickGraphsSurface::sliceImageChanged(const QImage &image)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface17sliceImageChangedERK6QImage',
        self._valueOf(image),
    )

  @overload(QSurfaceDataItem, bool, bool)
  @overload(QSurfaceDataItem, bool, bool, QSurface3DSeries)
  @overload(QSurfaceDataItem, bool, bool, NoneType)
  def getNormalizedVertex(
      self,
      data: QSurfaceDataItem,
      polar: bool,
      flipXZ: bool,
      series: Optional[QSurface3DSeries] = None,
  ) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuickGraphsSurface::getNormalizedVertex(const
    QSurfaceDataItem &data, bool polar, bool flipXZ, QSurface3DSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#getNormalizedVertex

    Parameters
    ----------

    data : QSurfaceDataItem
      Passed on as a value: Qt reads the C++ QSurfaceDataItem, which stays
      Python's own.

    polar : bool
      Passed on as it is.

    flipXZ : bool
      Passed on as it is.

    series : Optional[QSurface3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuickGraphsSurface::getNormalizedVertex(const
    #      QSurfaceDataItem &data, bool polar, bool flipXZ, QSurface3DSeries
    #      *series)
    address = self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface19getNormalizedVertexERK16QSurfaceDa'
        'taItembbP16QSurface3DSeries',
        self._valueOf(data), polar, flipXZ, self._addressOf(series),
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(SurfaceModel, QList[QList[QSurfaceDataItem]])
  @overload(NoneType, QList[QList[QSurfaceDataItem]])
  def calculateSampleSpace(
      self,
      model: Optional[SurfaceModel],
      array: QList[QList[QSurfaceDataItem]],
  ) -> QRect:
    """
    Calls Qt's 'QRect QQuickGraphsSurface::calculateSampleSpace(SurfaceModel
    *model, const QSurfaceDataArray &array)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#calculateSampleSpace

    Parameters
    ----------

    model : Optional[SurfaceModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    array : QList[QList[QSurfaceDataItem]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QQuickGraphsSurface::calculateSampleSpace(SurfaceModel *model,
    #      const QSurfaceDataArray &array)
    address = self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface20calculateSampleSpaceEPNS_12Surface'
        'ModelERK5QListIS2_I16QSurfaceDataItemEE',
        self._addressOf(model), self._valueOf(array),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(SurfaceModel, QPointF)
  @overload(NoneType, QPointF)
  def mapCoordsToWorldSpace(
      self,
      model: Optional[SurfaceModel],
      coords: QPointF,
  ) -> QPointF:
    """
    Calls Qt's 'QPointF
    QQuickGraphsSurface::mapCoordsToWorldSpace(SurfaceModel *model, QPointF
    coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#mapCoordsToWorldSpace

    Parameters
    ----------

    model : Optional[SurfaceModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    coords : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QQuickGraphsSurface::mapCoordsToWorldSpace(SurfaceModel
    #      *model, QPointF coords)
    address = self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface21mapCoordsToWorldSpaceEPNS_12Surfac'
        'eModelE7QPointF',
        self._addressOf(model), self._valueOf(coords, 'QPointF'),
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @overload(SurfaceModel, QPointF)
  @overload(NoneType, QPointF)
  def mapCoordsToSampleSpace(
      self,
      model: Optional[SurfaceModel],
      coords: QPointF,
  ) -> QPoint:
    """
    Calls Qt's 'QPoint
    QQuickGraphsSurface::mapCoordsToSampleSpace(SurfaceModel *model, QPointF
    coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#mapCoordsToSampleSpace

    Parameters
    ----------

    model : Optional[SurfaceModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    coords : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QQuickGraphsSurface::mapCoordsToSampleSpace(SurfaceModel
    #      *model, QPointF coords)
    address = self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface22mapCoordsToSampleSpaceEPNS_12Surfa'
        'ceModelE7QPointF',
        self._addressOf(model), self._valueOf(coords, 'QPointF'),
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  @overload(SurfaceModel, int, int)
  @overload(NoneType, int, int)
  def createIndices(
      self,
      model: Optional[SurfaceModel],
      columnCount: int,
      rowCount: int,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::createIndices(SurfaceModel *model,
    qsizetype columnCount, qsizetype rowCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#createIndices

    Parameters
    ----------

    model : Optional[SurfaceModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    columnCount : int
      Passed on as it is.

    rowCount : int
      Passed on as it is.
    """
    #  void QQuickGraphsSurface::createIndices(SurfaceModel *model, qsizetype
    #      columnCount, qsizetype rowCount)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface13createIndicesEPNS_12SurfaceModelEx'
        'x',
        self._addressOf(model), columnCount, rowCount,
    )

  @overload(SurfaceModel, int)
  @overload(NoneType, int)
  def createLineIndices(
      self,
      model: Optional[SurfaceModel],
      pointCount: int,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::createLineIndices(SurfaceModel
    *model, qsizetype pointCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#createLineIndices

    Parameters
    ----------

    model : Optional[SurfaceModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pointCount : int
      Passed on as it is.
    """
    #  void QQuickGraphsSurface::createLineIndices(SurfaceModel *model,
    #      qsizetype pointCount)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface17createLineIndicesEPNS_12SurfaceMod'
        'elEx',
        self._addressOf(model), pointCount,
    )

  @overload(SurfaceModel, int, int, int, int)
  @overload(NoneType, int, int, int, int)
  def createGridlineIndices(
      self,
      model: Optional[SurfaceModel],
      x: int,
      y: int,
      endX: int,
      endY: int,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::createGridlineIndices(SurfaceModel
    *model, qsizetype x, qsizetype y, qsizetype endX, qsizetype endY)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#createGridlineIndices

    Parameters
    ----------

    model : Optional[SurfaceModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    endX : int
      Passed on as it is.

    endY : int
      Passed on as it is.
    """
    #  void QQuickGraphsSurface::createGridlineIndices(SurfaceModel *model,
    #      qsizetype x, qsizetype y, qsizetype endX, qsizetype endY)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface21createGridlineIndicesEPNS_12Surfac'
        'eModelExxxx',
        self._addressOf(model), x, y, endX, endY,
    )

  def handleChangedSeries(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::handleChangedSeries()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#handleChangedSeries
    """
    #  void QQuickGraphsSurface::handleChangedSeries()
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface19handleChangedSeriesEv',
    )

  @overload(SurfaceModel)
  @overload(NoneType)
  def updateModel(self, model: Optional[SurfaceModel]) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::updateModel(SurfaceModel *model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#updateModel

    Parameters
    ----------

    model : Optional[SurfaceModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::updateModel(SurfaceModel *model)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface11updateModelEPNS_12SurfaceModelE',
        self._addressOf(model),
    )

  @overload(SurfaceModel)
  @overload(NoneType)
  def updateFill(self, model: Optional[SurfaceModel]) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::updateFill(SurfaceModel *model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#updateFill

    Parameters
    ----------

    model : Optional[SurfaceModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::updateFill(SurfaceModel *model)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface10updateFillEPNS_12SurfaceModelE',
        self._addressOf(model),
    )

  @overload(SurfaceModel)
  @overload(NoneType)
  def updateLineFill(self, model: Optional[SurfaceModel]) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::updateLineFill(SurfaceModel
    *model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#updateLineFill

    Parameters
    ----------

    model : Optional[SurfaceModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::updateLineFill(SurfaceModel *model)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface14updateLineFillEPNS_12SurfaceModelE',
        self._addressOf(model),
    )

  @overload(SurfaceModel)
  @overload(NoneType)
  def updateMaterial(self, model: Optional[SurfaceModel]) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::updateMaterial(SurfaceModel
    *model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#updateMaterial

    Parameters
    ----------

    model : Optional[SurfaceModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::updateMaterial(SurfaceModel *model)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface14updateMaterialEPNS_12SurfaceModelE',
        self._addressOf(model),
    )

  def updateSelectedPoint(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::updateSelectedPoint()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#updateSelectedPoint
    """
    #  void QQuickGraphsSurface::updateSelectedPoint()
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface19updateSelectedPointEv',
    )

  @overload(QSurface3DSeries)
  @overload(NoneType)
  def addModel(self, series: Optional[QSurface3DSeries]) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::addModel(QSurface3DSeries
    *series)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphssurface.html#addModel

    Parameters
    ----------

    series : Optional[QSurface3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::addModel(QSurface3DSeries *series)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface8addModelEP16QSurface3DSeries',
        self._addressOf(series),
    )

  @overload(SurfaceModel)
  @overload(NoneType)
  def addFillModel(self, model: Optional[SurfaceModel]) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::addFillModel(SurfaceModel *model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#addFillModel

    Parameters
    ----------

    model : Optional[SurfaceModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::addFillModel(SurfaceModel *model)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface12addFillModelEPNS_12SurfaceModelE',
        self._addressOf(model),
    )

  @overload(SurfaceModel)
  @overload(NoneType)
  def addSliceModel(self, model: Optional[SurfaceModel]) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::addSliceModel(SurfaceModel
    *model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#addSliceModel

    Parameters
    ----------

    model : Optional[SurfaceModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::addSliceModel(SurfaceModel *model)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface13addSliceModelEPNS_12SurfaceModelE',
        self._addressOf(model),
    )

  @overload(QList[QList[QSurfaceDataItem]])
  def removeNaNRows(
      self,
      array: QList[QList[QSurfaceDataItem]],
  ) -> QList[QList[QSurfaceDataItem]]:
    """
    Calls Qt's 'QSurfaceDataArray QQuickGraphsSurface::removeNaNRows(const
    QSurfaceDataArray &array)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#removeNaNRows

    Parameters
    ----------

    array : QList[QList[QSurfaceDataItem]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QList[QList[QSurfaceDataItem]]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QSurfaceDataArray QQuickGraphsSurface::removeNaNRows(const
    #      QSurfaceDataArray &array)
    address = self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface13removeNaNRowsERK5QListIS0_I16QSurf'
        'aceDataItemEE',
        self._valueOf(array),
    )
    from . import QSurfaceDataItem
    return QList[QList[QSurfaceDataItem]]._cuteOwning(address)

  @overload(QAbstract3DSeries.Mesh)
  def handleMeshTypeChanged(self, mesh: QAbstract3DSeries.Mesh) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsSurface::handleMeshTypeChanged(QAbstract3DSeries::Mesh
    mesh)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#handleMeshTypeChanged

    Parameters
    ----------

    mesh : QAbstract3DSeries.Mesh
      Passed on as its number.
    """
    #  void
    #      QQuickGraphsSurface::handleMeshTypeChanged(QAbstract3DSeries::Mesh
    #      mesh)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface21handleMeshTypeChangedEN17QAbstract'
        '3DSeries4MeshE',
        mesh.value,
    )

  @overload(str)
  def handlePointerChanged(self, filename: str) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::handlePointerChanged(const QString
    &filename)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#handlePointerChanged

    Parameters
    ----------

    filename : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickGraphsSurface::handlePointerChanged(const QString
    #      &filename)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface20handlePointerChangedERK7QString',
        filename,
    )

  @overload(QAbstract3DSeries.Mesh, QSurface3DSeries)
  @overload(QAbstract3DSeries.Mesh, NoneType)
  def changePointerMeshTypeForSeries(
      self,
      mesh: QAbstract3DSeries.Mesh,
      series: Optional[QSurface3DSeries],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsSurface::changePointerMeshTypeForSeries(QAbstract3DSeries::
    Mesh mesh, QSurface3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html

    Parameters
    ----------

    mesh : QAbstract3DSeries.Mesh
      Passed on as its number.

    series : Optional[QSurface3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::changePointerMeshTypeForSeries(
    #      QAbstract3DSeries::Mesh mesh, QSurface3DSeries *series)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface30changePointerMeshTypeForSeriesEN17'
        'QAbstract3DSeries4MeshEP16QSurface3DSeries',
        mesh.value, self._addressOf(series),
    )

  @overload(str, QSurface3DSeries)
  @overload(str, NoneType)
  def changePointerForSeries(
      self,
      filename: str,
      series: Optional[QSurface3DSeries],
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::changePointerForSeries(const
    QString &filename, QSurface3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#changePointerForSeries

    Parameters
    ----------

    filename : str
      Passed on as it is: a QString is made of it for the call.

    series : Optional[QSurface3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::changePointerForSeries(const QString
    #      &filename, QSurface3DSeries *series)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface22changePointerForSeriesERK7QStringP'
        '16QSurface3DSeries',
        filename, self._addressOf(series),
    )

  @overload(QAbstract3DSeries.Mesh, QSurface3DSeries)
  @overload(QAbstract3DSeries.Mesh, NoneType)
  def changeSlicePointerMeshTypeForSeries(
      self,
      mesh: QAbstract3DSeries.Mesh,
      series: Optional[QSurface3DSeries],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsSurface::changeSlicePointerMeshTypeForSeries(
    QAbstract3DSeries::Mesh mesh, QSurface3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html

    Parameters
    ----------

    mesh : QAbstract3DSeries.Mesh
      Passed on as its number.

    series : Optional[QSurface3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::changeSlicePointerMeshTypeForSeries(
    #      QAbstract3DSeries::Mesh mesh, QSurface3DSeries *series)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface35changeSlicePointerMeshTypeForSerie'
        'sEN17QAbstract3DSeries4MeshEP16QSurface3DSeries',
        mesh.value, self._addressOf(series),
    )

  @overload(str, QSurface3DSeries)
  @overload(str, NoneType)
  def changeSlicePointerForSeries(
      self,
      filename: str,
      series: Optional[QSurface3DSeries],
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsSurface::changeSlicePointerForSeries(const
    QString &filename, QSurface3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html

    Parameters
    ----------

    filename : str
      Passed on as it is: a QString is made of it for the call.

    series : Optional[QSurface3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsSurface::changeSlicePointerForSeries(const QString
    #      &filename, QSurface3DSeries *series)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface27changeSlicePointerForSeriesERK7QSt'
        'ringP16QSurface3DSeries',
        filename, self._addressOf(series),
    )

  @overload(QVector3D, QVector3D, QVector3D, QVector3D)
  def intersectWithAABB(
      self,
      boundMin: QVector3D,
      boundsMax: QVector3D,
      origin: QVector3D,
      dir: QVector3D,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsSurface::intersectWithAABB(QVector3D
    boundMin, QVector3D boundsMax, QVector3D origin, QVector3D dir)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphssurface.html#intersectWithAABB

    Parameters
    ----------

    boundMin : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    boundsMax : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    origin : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    dir : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  bool QQuickGraphsSurface::intersectWithAABB(QVector3D boundMin,
    #      QVector3D boundsMax, QVector3D origin, QVector3D dir)
    return self.uglySide.call(
        'ritual_ZN19QQuickGraphsSurface17intersectWithAABBE9QVector3DS0_S0_'
        'S0_',
        self._valueOf(boundMin), self._valueOf(boundsMax),
        self._valueOf(origin), self._valueOf(dir),
    )

  @staticmethod
  def pickSurfaces(*__, **_) -> Never:
    """
    Qt's 'QVector3D QQuickGraphsSurface::pickSurfaces(QVector3D rayOrigin,
    QVector3D rayDir, SurfaceModel *&pickedModel)': takes or gives a type
    that cannot be passed yet: QQuickGraphsSurface::SurfaceModel *&.
    """
    raise NotImplementedError(
        "'QQuickGraphsSurface.pickSurfaces' has no cute function yet. Qt's "
        "'QVector3D QQuickGraphsSurface::pickSurfaces(QVector3D rayOrigin, "
        "QVector3D rayDir, SurfaceModel *&pickedModel)': takes or gives a "
        "type that cannot be passed yet: QQuickGraphsSurface::SurfaceModel "
        "*&.")

  @staticmethod
  def triangleIntersection(*__, **_) -> Never:
    """
    Qt's 'QVector3D QQuickGraphsSurface::triangleIntersection(QVector3D
    origin, QVector3D dir, const std::array<QVector3D, 3> &triangle)': names
    'std::array<QVector3D, 3>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQuickGraphsSurface.triangleIntersection' has no cute function "
        "yet. Qt's 'QVector3D "
        "QQuickGraphsSurface::triangleIntersection(QVector3D origin, "
        "QVector3D dir, const std::array<QVector3D, 3> &triangle)': names "
        "'std::array<QVector3D, 3>', which has no cute class yet.")
