"""
QQuickGraphsScatter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/qquickgraphsscatter_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickGraphsScatter to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QObject
from ..QtQuick import QQuickItem
from . import QtGraphs3D, QAbstract3DAxis, QQuickGraphsItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QMetaObject, QPointF
  from ..QtGui import QColor, QVector3D
  from . import QAbstract3DSeries, QScatter3DSeries, QValue3DAxis
  from ..QtQuick3D import QQuick3DModel, QQuick3DNode, QQuick3DTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstract3DSeries = WAIT['QtGraphs:QAbstract3DSeries']
  QColor = WAIT['QColor']
  QPointF = WAIT['QPointF']
  QQuick3DModel = WAIT['QQuick3DModel']
  QQuick3DTexture = WAIT['QQuick3DTexture']
  QScatter3DSeries = WAIT['QtGraphs:QScatter3DSeries']
  QValue3DAxis = WAIT['QtGraphs:QValue3DAxis']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickGraphsScatter(QQuickGraphsItem):
  """
  The cute side of Qt's QQuickGraphsScatter: a plain Python object standing
  in front of one C++ QQuickGraphsScatter.

  It is built on the cute 'QQuickGraphsItem', as Qt's QQuickGraphsScatter is
  built on Qt's QQuickGraphsItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickGraphsScatter that has a ritual and that
  Python can call so far, 98 names in all: 'metaObject', 'tr', 'setAxisX',
  'axisX', 'setAxisY', 'axisY', 'setAxisZ', 'axisZ', 'appendSeriesFunc',
  'countSeriesFunc', 'atSeriesFunc', 'clearSeriesFunc', 'clearSelection',
  'addSeries', 'removeSeries', 'scatterSeriesList', 'selectedSeries',
  'setSelectedItem', 'invalidSelectionIndex', 'setSelectionMode',
  'hasSelectedItemChanged', 'setSelectedItemChanged', 'hasItemChanged',
  'setItemChanged', 'handleAxisAutoAdjustRangeChangedInOrientation',
  'handleAxisRangeChangedBySender', 'adjustAxisRanges',
  'handleMultiAxisChanged', 'hasChangedSeriesList', 'isSeriesVisualsDirty',
  'setSeriesVisualsDirty', 'isDataDirty', 'handleLightingModeChanged',
  'handleAxisXChanged', 'handleAxisYChanged', 'handleAxisZChanged',
  'handleSeriesMeshChanged', 'handleMeshSmoothChanged', 'handleArrayReset',
  'handleItemsAdded', 'handleItemsChanged', 'handleItemsRemoved',
  'handleItemsInserted', 'axisXChanged', 'axisYChanged', 'axisZChanged',
  'selectedSeriesChanged', 'calculateSceneScalingFactors',
  'componentComplete', 'doPicking', 'doRayPicking', 'updateShadowQuality',
  'updateLightStrength', 'startRecordingRemovesAndInserts',
  'getSeriesMultiAxis', 'connectSeries', 'disconnectSeries', 'getItemIndex',
  'selectedItemPosition', 'updateMaterialReference',
  'updateInstancedMaterialProperties', 'updateItemMaterial',
  'updateMaterialProperties', 'createTexture', 'createSeriesRoot',
  'createDataItem', 'removeDataItems', 'fixMeshFileName', 'getMeshFileName',
  'deleteDataItem', 'recreateDataItems', 'addPointsToScatterModel',
  'sizeDifference', 'handleSeriesChanged', 'selectedItemInSeries',
  'isDotPositionInAxisRange', 'calculatePointScaleSize',
  'updatePointScaleSize', 'calculatePolarXZ', 'updateSpline',
  'createSplineModel', 'handleSplineChanged',
  'generatePointsForScatterModel', 'updateScatterGraphItemPositions',
  'updateScatterGraphItemVisuals', 'selected', 'setSelected',
  'clearSelectionModel', 'clearAllSelectionInstanced',
  'handleItemLabelVisibleChangedBySender', 'optimizationChanged',
  'updateGraph', 'synchData', 'handleOptimizationHintChange',
  'handleSeriesVisibilityChangedBySender', 'selectedItemInRange',
  'findGraphModel', 'cameraRotationChanged'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QQuickGraphsScatter that
  Python can read are attributes, 21 in all: 'm_changeTracker',
  'm_changedItems', 'm_insertRemoveRecords', 'm_recordInsertsAndRemoves',
  'm_maxItemSize', 'm_defaultMinSize', 'm_defaultMaxSize', 'm_itemScaler',
  'm_pointScale', 'm_indicatorScaleAdjustment', 'm_rangeGradientYHelper',
  'm_polarGraph', 'm_selectedGradientPos', 'm_selectedItem',
  'm_selectedItemSeries', 'm_selected', 'm_previousSelected',
  'm_scatterGraphs', 'm_optimizationChanged', 'm_dotSizedScale',
  'm_selectedSeriesColor'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickGraphsScatter::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickGraphsScatter::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuickGraphsScatter::~QQuickGraphsScatter()': the destructor:
    Python never removes a C++ QQuickGraphsScatter.
  - Qt's 'QQmlListProperty<QScatter3DSeries>
    QQuickGraphsScatter::seriesList()': gives a type Python has no way to
    take yet.

  What has no ritual
  ------------------

  4 of the 110 functions Qt declares: 4 not a gap.

  What to expect
  --------------

  - The C++ QQuickGraphsScatter is created at the first use, not by
    'QQuickGraphsScatter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickGraphsScatter.
  - Qt tells when it has removed the C++ QQuickGraphsScatter. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The classes Qt writes inside QQuickGraphsScatter, each a class in here
  #  as in C++.

  class ChangeItem(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickGraphsScatter::ChangeItem: a plain Python
    object standing in front of one C++ QQuickGraphsScatter::ChangeItem.

    C++ hands a QQuickGraphsScatter::ChangeItem around as a copy, so every
    C++ QQuickGraphsScatter::ChangeItem behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQuickGraphsScatter::ChangeItem yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickGraphsScatter::ChangeItem that Python can read are attributes, 2 in
    all: 'series', 'index'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickGraphsScatter::ChangeItem::~ChangeItem()': the destructor:
      Python removes its C++ QQuickGraphsScatter::ChangeItem by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QQuickGraphsScatter::ChangeItem is created at the first use,
      not by 'QQuickGraphsScatter::ChangeItem(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickGraphsScatter::ChangeItem back gives a copy
      the ritual made for Python, in a new cute
      QQuickGraphsScatter::ChangeItem.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickGraphsScatter::ChangeItem'

    #  Qt's '~QQuickGraphsScatter::ChangeItem()'. Naming it makes this a
    #  value class: Python owns every C++ QQuickGraphsScatter::ChangeItem
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QQuickGraphsScatter10ChangeItemD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickGraphsScatter::ChangeItem, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    series = Field()
    index = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @series.GET
    def _getSeries(self) -> Optional[QScatter3DSeries]:
      """
      Reads Qt's data member 'QScatter3DSeries *
      QQuickGraphsScatter::ChangeItem::series'.
      """
      #  reads the data member QScatter3DSeries *
      #      QQuickGraphsScatter::ChangeItem::series
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsScatter10ChangeItem6series',
      )
      from . import QScatter3DSeries
      return QScatter3DSeries._cuteAt(address)

    @index.GET
    def _getIndex(self) -> int:
      """
      Reads Qt's data member 'qsizetype
      QQuickGraphsScatter::ChangeItem::index'.
      """
      #  reads the data member qsizetype
      #      QQuickGraphsScatter::ChangeItem::index
      return self.uglySide.call(
          'ritual_get_19QQuickGraphsScatter10ChangeItem5index',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @series.SET
    def _setSeries(self, value: QScatter3DSeries) -> None:
      """
      Writes Qt's data member 'QScatter3DSeries *
      QQuickGraphsScatter::ChangeItem::series'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QScatter3DSeries
      if not isinstance(value, (QScatter3DSeries, NoneType)):
        raise TypeException('series', value, QScatter3DSeries, NoneType)
      #  writes the data member QScatter3DSeries *
      #      QQuickGraphsScatter::ChangeItem::series
      self.uglySide.call(
          'ritual_set_19QQuickGraphsScatter10ChangeItem6series',
          self._addressOf(value),
      )

    @index.SET
    def _setIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      QQuickGraphsScatter::ChangeItem::index'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('index', value, int)
      #  writes the data member qsizetype
      #      QQuickGraphsScatter::ChangeItem::index
      self.uglySide.call(
          'ritual_set_19QQuickGraphsScatter10ChangeItem5index', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ChangeItem:
      """
      Gives a new QQuickGraphsScatter::ChangeItem made by Qt's copy
      constructor: a C++ QQuickGraphsScatter::ChangeItem of its own, which
      Python owns, holding what this one holds.
      """
      return QQuickGraphsScatter.ChangeItem(self)

    def __deepcopy__(self, memo: dict) -> ChangeItem:
      """As '__copy__': C++ copies a QQuickGraphsScatter::ChangeItem whole."""
      return QQuickGraphsScatter.ChangeItem(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsScatter::ChangeItem::ChangeItem()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphsscatter-changeitem.html#ChangeItem
      """
      #  QQuickGraphsScatter::ChangeItem::ChangeItem()
      self._noteCreation(
          QQuickGraphsScatter.ChangeItem, lambda: Rituals.callFrom(
              'QtGraphs', 'ritual_ZN19QQuickGraphsScatter10ChangeItemC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickGraphsScatter.ChangeItem) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsScatter::ChangeItem::ChangeItem(const
      QQuickGraphsScatter::ChangeItem &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphsscatter-changeitem.html#ChangeItem

      Parameters
      ----------

      other : QQuickGraphsScatter.ChangeItem
        Passed on as a value: Qt reads the C++
        QQuickGraphsScatter::ChangeItem, which stays Python's own.
      """
      #  QQuickGraphsScatter::ChangeItem::ChangeItem(const
      #      QQuickGraphsScatter::ChangeItem &other)
      self._noteCreation(
          QQuickGraphsScatter.ChangeItem, lambda: Rituals.callFrom(
              'QtGraphs',
              'ritual_ZN19QQuickGraphsScatter10ChangeItemC1ERKS0_',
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

  #  Qt's 'QList<QQuickGraphsScatter::ChangeItem>': the list of
  #  QQuickGraphsScatter::ChangeItem, which 'QList[ChangeItem]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  QQuickGraphsScatter::ChangeItem.
  QList.createSpecialization(
      ChangeItem, 'value',
      make='ritual_list_make_QQuickGraphsScatter__ChangeItem',
      add='ritual_list_add_QQuickGraphsScatter__ChangeItem',
      size='ritual_list_size_QQuickGraphsScatter__ChangeItem',
      at='ritual_list_at_QQuickGraphsScatter__ChangeItem',
      drop='ritual_list_drop_QQuickGraphsScatter__ChangeItem',
  )

  class InsertRemoveRecord(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickGraphsScatter::InsertRemoveRecord: a plain
    Python object standing in front of one C++
    QQuickGraphsScatter::InsertRemoveRecord.

    C++ hands a QQuickGraphsScatter::InsertRemoveRecord around as a copy, so
    every C++ QQuickGraphsScatter::InsertRemoveRecord behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuickGraphsScatter::InsertRemoveRecord yet. It can
    be made from Python, in 3 ways; see '__init__'. The data members of Qt's
    QQuickGraphsScatter::InsertRemoveRecord that Python can read are
    attributes, 4 in all: 'm_isInsert', 'm_startIndex', 'm_count',
    'm_series'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickGraphsScatter::InsertRemoveRecord::~InsertRemoveRecord()':
      the destructor: Python removes its C++
      QQuickGraphsScatter::InsertRemoveRecord by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QQuickGraphsScatter::InsertRemoveRecord is created at the first
      use, not by 'QQuickGraphsScatter::InsertRemoveRecord(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickGraphsScatter::InsertRemoveRecord back gives
      a copy the ritual made for Python, in a new cute
      QQuickGraphsScatter::InsertRemoveRecord.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QAbstract3DSeries = WAIT['QtGraphs:QAbstract3DSeries']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickGraphsScatter::InsertRemoveRecord'

    #  Qt's '~QQuickGraphsScatter::InsertRemoveRecord()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQuickGraphsScatter::InsertRemoveRecord behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN19QQuickGraphsScatter18InsertRemoveRecordD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickGraphsScatter::InsertRemoveRecord, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    m_isInsert = Field()
    m_startIndex = Field()
    m_count = Field()
    m_series = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_isInsert.GET
    def _getM_isInsert(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickGraphsScatter::InsertRemoveRecord::m_isInsert'.
      """
      #  reads the data member bool
      #      QQuickGraphsScatter::InsertRemoveRecord::m_isInsert
      return self.uglySide.call(
          'ritual_get_19QQuickGraphsScatter18InsertRemoveRecord10m_isInsert',
      )

    @m_startIndex.GET
    def _getM_startIndex(self) -> int:
      """
      Reads Qt's data member 'qsizetype
      QQuickGraphsScatter::InsertRemoveRecord::m_startIndex'.
      """
      #  reads the data member qsizetype
      #      QQuickGraphsScatter::InsertRemoveRecord::m_startIndex
      return self.uglySide.call(
          'ritual_get_19QQuickGraphsScatter18InsertRemoveRecord12m_startInd'
          'ex',
      )

    @m_count.GET
    def _getM_count(self) -> int:
      """
      Reads Qt's data member 'qsizetype
      QQuickGraphsScatter::InsertRemoveRecord::m_count'.
      """
      #  reads the data member qsizetype
      #      QQuickGraphsScatter::InsertRemoveRecord::m_count
      return self.uglySide.call(
          'ritual_get_19QQuickGraphsScatter18InsertRemoveRecord7m_count',
      )

    @m_series.GET
    def _getM_series(self) -> Optional[QAbstract3DSeries]:
      """
      Reads Qt's data member 'QAbstract3DSeries *
      QQuickGraphsScatter::InsertRemoveRecord::m_series'.
      """
      #  reads the data member QAbstract3DSeries *
      #      QQuickGraphsScatter::InsertRemoveRecord::m_series
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsScatter18InsertRemoveRecord8m_series',
      )
      from . import QAbstract3DSeries
      return QAbstract3DSeries._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_isInsert.SET
    def _setM_isInsert(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickGraphsScatter::InsertRemoveRecord::m_isInsert'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('m_isInsert', value, bool)
      #  writes the data member bool
      #      QQuickGraphsScatter::InsertRemoveRecord::m_isInsert
      self.uglySide.call(
          'ritual_set_19QQuickGraphsScatter18InsertRemoveRecord10m_isInsert',
          value,
      )

    @m_startIndex.SET
    def _setM_startIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      QQuickGraphsScatter::InsertRemoveRecord::m_startIndex'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('m_startIndex', value, int)
      #  writes the data member qsizetype
      #      QQuickGraphsScatter::InsertRemoveRecord::m_startIndex
      self.uglySide.call(
          'ritual_set_19QQuickGraphsScatter18InsertRemoveRecord12m_startInd'
          'ex',
          value,
      )

    @m_count.SET
    def _setM_count(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      QQuickGraphsScatter::InsertRemoveRecord::m_count'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('m_count', value, int)
      #  writes the data member qsizetype
      #      QQuickGraphsScatter::InsertRemoveRecord::m_count
      self.uglySide.call(
          'ritual_set_19QQuickGraphsScatter18InsertRemoveRecord7m_count',
          value,
      )

    @m_series.SET
    def _setM_series(self, value: QAbstract3DSeries) -> None:
      """
      Writes Qt's data member 'QAbstract3DSeries *
      QQuickGraphsScatter::InsertRemoveRecord::m_series'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QAbstract3DSeries
      if not isinstance(value, (QAbstract3DSeries, NoneType)):
        raise TypeException('m_series', value, QAbstract3DSeries, NoneType)
      #  writes the data member QAbstract3DSeries *
      #      QQuickGraphsScatter::InsertRemoveRecord::m_series
      self.uglySide.call(
          'ritual_set_19QQuickGraphsScatter18InsertRemoveRecord8m_series',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> InsertRemoveRecord:
      """
      Gives a new QQuickGraphsScatter::InsertRemoveRecord made by Qt's copy
      constructor: a C++ QQuickGraphsScatter::InsertRemoveRecord of its own,
      which Python owns, holding what this one holds.
      """
      return QQuickGraphsScatter.InsertRemoveRecord(self)

    def __deepcopy__(self, memo: dict) -> InsertRemoveRecord:
      """As '__copy__': C++ copies a QQuickGraphsScatter::InsertRemoveRecord whole."""
      return QQuickGraphsScatter.InsertRemoveRecord(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsScatter::InsertRemoveRecord::InsertRemoveRecord()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphsscatter-insertremoverecord.html
      """
      #  QQuickGraphsScatter::InsertRemoveRecord::InsertRemoveRecord()
      self._noteCreation(
          QQuickGraphsScatter.InsertRemoveRecord, lambda: Rituals.callFrom(
              'QtGraphs',
              'ritual_ZN19QQuickGraphsScatter18InsertRemoveRecordC1Ev',
          ))

    @overload(bool, int, int, QAbstract3DSeries)
    @overload(bool, int, int, NoneType)
    def __init__(
        self,
        isInsert: bool,
        startIndex: int,
        count: int,
        series: Optional[QAbstract3DSeries],
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsScatter::InsertRemoveRecord::InsertRemoveRecord(bool
      isInsert, qsizetype startIndex, qsizetype count, QAbstract3DSeries
      *series)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphsscatter-insertremoverecord.html

      Parameters
      ----------

      isInsert : bool
        Passed on as it is.

      startIndex : int
        Passed on as it is.

      count : int
        Passed on as it is.

      series : Optional[QAbstract3DSeries]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QQuickGraphsScatter::InsertRemoveRecord::InsertRemoveRecord(bool
      #      isInsert, qsizetype startIndex, qsizetype count,
      #      QAbstract3DSeries *series)
      self._noteCreation(
          QQuickGraphsScatter.InsertRemoveRecord, lambda: Rituals.callFrom(
              'QtGraphs',
              'ritual_ZN19QQuickGraphsScatter18InsertRemoveRecordC1EbxxP17Q'
              'Abstract3DSeries',
              isInsert, startIndex, count, self._addressOf(series),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuickGraphsScatter.InsertRemoveRecord,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsScatter::InsertRemoveRecord::InsertRemoveRecord(const
      QQuickGraphsScatter::InsertRemoveRecord &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphsscatter-insertremoverecord.html

      Parameters
      ----------

      other : QQuickGraphsScatter.InsertRemoveRecord
        Passed on as a value: Qt reads the C++
        QQuickGraphsScatter::InsertRemoveRecord, which stays Python's own.
      """
      #  QQuickGraphsScatter::InsertRemoveRecord::InsertRemoveRecord(const
      #      QQuickGraphsScatter::InsertRemoveRecord &other)
      self._noteCreation(
          QQuickGraphsScatter.InsertRemoveRecord, lambda: Rituals.callFrom(
              'QtGraphs',
              'ritual_ZN19QQuickGraphsScatter18InsertRemoveRecordC1ERKS0_',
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

  #  Qt's 'QList<QQuickGraphsScatter::InsertRemoveRecord>': the list of
  #  QQuickGraphsScatter::InsertRemoveRecord, which
  #  'QList[InsertRemoveRecord]' gives. It is made here, so that there is one
  #  as soon as there can be a QQuickGraphsScatter::InsertRemoveRecord.
  QList.createSpecialization(
      InsertRemoveRecord, 'value',
      make='ritual_list_make_QQuickGraphsScatter__InsertRemoveRecord',
      add='ritual_list_add_QQuickGraphsScatter__InsertRemoveRecord',
      size='ritual_list_size_QQuickGraphsScatter__InsertRemoveRecord',
      at='ritual_list_at_QQuickGraphsScatter__InsertRemoveRecord',
      drop='ritual_list_drop_QQuickGraphsScatter__InsertRemoveRecord',
  )

  class ScatterModel(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickGraphsScatter::ScatterModel: a plain Python
    object standing in front of one C++ QQuickGraphsScatter::ScatterModel.

    C++ hands a QQuickGraphsScatter::ScatterModel around as a copy, so every
    C++ QQuickGraphsScatter::ScatterModel behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQuickGraphsScatter::ScatterModel yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickGraphsScatter::ScatterModel that Python can read are attributes, 10
    in all: 'dataItems', 'seriesTexture', 'highlightTexture', 'series',
    'baseRef', 'selectionRef', 'instancing', 'instancingRootItem',
    'selectionIndicator', 'splineModel'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickGraphsScatter::ScatterModel::~ScatterModel()': the
      destructor: Python removes its C++ QQuickGraphsScatter::ScatterModel by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQuickGraphsScatter::ScatterModel is created at the first use,
      not by 'QQuickGraphsScatter::ScatterModel(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickGraphsScatter::ScatterModel back gives a copy
      the ritual made for Python, in a new cute
      QQuickGraphsScatter::ScatterModel.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickGraphsScatter::ScatterModel'

    #  Qt's '~QQuickGraphsScatter::ScatterModel()'. Naming it makes this a
    #  value class: Python owns every C++ QQuickGraphsScatter::ScatterModel
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QQuickGraphsScatter12ScatterModelD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickGraphsScatter::ScatterModel, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    dataItems = Field()
    seriesTexture = Field()
    highlightTexture = Field()
    series = Field()
    baseRef = Field()
    selectionRef = Field()
    instancing = Field()
    instancingRootItem = Field()
    selectionIndicator = Field()
    splineModel = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @dataItems.GET
    def _getDataItems(self) -> QList[QQuick3DModel]:
      """
      Reads Qt's data member 'QList<QQuick3DModel *>
      QQuickGraphsScatter::ScatterModel::dataItems' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickGraphsScatter::ScatterModel. It keeps this object alive while it
      is held.
      """
      #  reads the data member QList<QQuick3DModel *>
      #      QQuickGraphsScatter::ScatterModel::dataItems
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsScatter12ScatterModel9dataItems',
      )
      from ..QtQuick3D import QQuick3DModel
      return QList[QQuick3DModel]._cuteInside(address, self)

    @seriesTexture.GET
    def _getSeriesTexture(self) -> Optional[QQuick3DTexture]:
      """
      Reads Qt's data member 'QQuick3DTexture *
      QQuickGraphsScatter::ScatterModel::seriesTexture'.
      """
      #  reads the data member QQuick3DTexture *
      #      QQuickGraphsScatter::ScatterModel::seriesTexture
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsScatter12ScatterModel13seriesTexture',
      )
      from ..QtQuick3D import QQuick3DTexture
      return QQuick3DTexture._cuteAt(address)

    @highlightTexture.GET
    def _getHighlightTexture(self) -> Optional[QQuick3DTexture]:
      """
      Reads Qt's data member 'QQuick3DTexture *
      QQuickGraphsScatter::ScatterModel::highlightTexture'.
      """
      #  reads the data member QQuick3DTexture *
      #      QQuickGraphsScatter::ScatterModel::highlightTexture
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsScatter12ScatterModel16highlightTexture',
      )
      from ..QtQuick3D import QQuick3DTexture
      return QQuick3DTexture._cuteAt(address)

    @series.GET
    def _getSeries(self) -> Optional[QScatter3DSeries]:
      """
      Reads Qt's data member 'QScatter3DSeries *
      QQuickGraphsScatter::ScatterModel::series'.
      """
      #  reads the data member QScatter3DSeries *
      #      QQuickGraphsScatter::ScatterModel::series
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsScatter12ScatterModel6series',
      )
      from . import QScatter3DSeries
      return QScatter3DSeries._cuteAt(address)

    @baseRef.GET
    def _getBaseRef(self) -> Optional[QQuick3DModel]:
      """
      Reads Qt's data member 'QQuick3DModel *
      QQuickGraphsScatter::ScatterModel::baseRef'.
      """
      #  reads the data member QQuick3DModel *
      #      QQuickGraphsScatter::ScatterModel::baseRef
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsScatter12ScatterModel7baseRef',
      )
      from ..QtQuick3D import QQuick3DModel
      return QQuick3DModel._cuteAt(address)

    @selectionRef.GET
    def _getSelectionRef(self) -> Optional[QQuick3DModel]:
      """
      Reads Qt's data member 'QQuick3DModel *
      QQuickGraphsScatter::ScatterModel::selectionRef'.
      """
      #  reads the data member QQuick3DModel *
      #      QQuickGraphsScatter::ScatterModel::selectionRef
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsScatter12ScatterModel12selectionRef',
      )
      from ..QtQuick3D import QQuick3DModel
      return QQuick3DModel._cuteAt(address)

    @instancing.GET
    def _getInstancing(self) -> Optional[ScatterInstancing]:
      """
      Reads Qt's data member 'ScatterInstancing *
      QQuickGraphsScatter::ScatterModel::instancing'.
      """
      #  reads the data member ScatterInstancing *
      #      QQuickGraphsScatter::ScatterModel::instancing
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsScatter12ScatterModel10instancing',
      )
      from . import ScatterInstancing
      return ScatterInstancing._cuteAt(address)

    @instancingRootItem.GET
    def _getInstancingRootItem(self) -> Optional[QQuick3DModel]:
      """
      Reads Qt's data member 'QQuick3DModel *
      QQuickGraphsScatter::ScatterModel::instancingRootItem'.
      """
      #  reads the data member QQuick3DModel *
      #      QQuickGraphsScatter::ScatterModel::instancingRootItem
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsScatter12ScatterModel18instancingRootIt'
          'em',
      )
      from ..QtQuick3D import QQuick3DModel
      return QQuick3DModel._cuteAt(address)

    @selectionIndicator.GET
    def _getSelectionIndicator(self) -> Optional[QQuick3DModel]:
      """
      Reads Qt's data member 'QQuick3DModel *
      QQuickGraphsScatter::ScatterModel::selectionIndicator'.
      """
      #  reads the data member QQuick3DModel *
      #      QQuickGraphsScatter::ScatterModel::selectionIndicator
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsScatter12ScatterModel18selectionIndicat'
          'or',
      )
      from ..QtQuick3D import QQuick3DModel
      return QQuick3DModel._cuteAt(address)

    @splineModel.GET
    def _getSplineModel(self) -> Optional[QQuick3DModel]:
      """
      Reads Qt's data member 'QQuick3DModel *
      QQuickGraphsScatter::ScatterModel::splineModel'.
      """
      #  reads the data member QQuick3DModel *
      #      QQuickGraphsScatter::ScatterModel::splineModel
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsScatter12ScatterModel11splineModel',
      )
      from ..QtQuick3D import QQuick3DModel
      return QQuick3DModel._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @dataItems.SET
    def _setDataItems(self, value: QList[QQuick3DModel]) -> None:
      """
      Writes Qt's data member 'QList<QQuick3DModel *>
      QQuickGraphsScatter::ScatterModel::dataItems'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DModel
      if isinstance(value, (list, tuple)):
        value = QList[QQuick3DModel](value)
      if not isinstance(value, QList[QQuick3DModel]):
        raise TypeException('dataItems', value, QList[QQuick3DModel])
      #  writes the data member QList<QQuick3DModel *>
      #      QQuickGraphsScatter::ScatterModel::dataItems
      self.uglySide.call(
          'ritual_set_19QQuickGraphsScatter12ScatterModel9dataItems',
          self._valueOf(value),
      )

    @seriesTexture.SET
    def _setSeriesTexture(self, value: QQuick3DTexture) -> None:
      """
      Writes Qt's data member 'QQuick3DTexture *
      QQuickGraphsScatter::ScatterModel::seriesTexture'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DTexture
      if not isinstance(value, (QQuick3DTexture, NoneType)):
        raise TypeException(
            'seriesTexture', value, QQuick3DTexture, NoneType)
      #  writes the data member QQuick3DTexture *
      #      QQuickGraphsScatter::ScatterModel::seriesTexture
      self.uglySide.call(
          'ritual_set_19QQuickGraphsScatter12ScatterModel13seriesTexture',
          self._addressOf(value),
      )

    @highlightTexture.SET
    def _setHighlightTexture(self, value: QQuick3DTexture) -> None:
      """
      Writes Qt's data member 'QQuick3DTexture *
      QQuickGraphsScatter::ScatterModel::highlightTexture'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DTexture
      if not isinstance(value, (QQuick3DTexture, NoneType)):
        raise TypeException(
            'highlightTexture', value, QQuick3DTexture, NoneType)
      #  writes the data member QQuick3DTexture *
      #      QQuickGraphsScatter::ScatterModel::highlightTexture
      self.uglySide.call(
          'ritual_set_19QQuickGraphsScatter12ScatterModel16highlightTexture',
          self._addressOf(value),
      )

    @series.SET
    def _setSeries(self, value: QScatter3DSeries) -> None:
      """
      Writes Qt's data member 'QScatter3DSeries *
      QQuickGraphsScatter::ScatterModel::series'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QScatter3DSeries
      if not isinstance(value, (QScatter3DSeries, NoneType)):
        raise TypeException('series', value, QScatter3DSeries, NoneType)
      #  writes the data member QScatter3DSeries *
      #      QQuickGraphsScatter::ScatterModel::series
      self.uglySide.call(
          'ritual_set_19QQuickGraphsScatter12ScatterModel6series',
          self._addressOf(value),
      )

    @baseRef.SET
    def _setBaseRef(self, value: QQuick3DModel) -> None:
      """
      Writes Qt's data member 'QQuick3DModel *
      QQuickGraphsScatter::ScatterModel::baseRef'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DModel
      if not isinstance(value, (QQuick3DModel, NoneType)):
        raise TypeException('baseRef', value, QQuick3DModel, NoneType)
      #  writes the data member QQuick3DModel *
      #      QQuickGraphsScatter::ScatterModel::baseRef
      self.uglySide.call(
          'ritual_set_19QQuickGraphsScatter12ScatterModel7baseRef',
          self._addressOf(value),
      )

    @selectionRef.SET
    def _setSelectionRef(self, value: QQuick3DModel) -> None:
      """
      Writes Qt's data member 'QQuick3DModel *
      QQuickGraphsScatter::ScatterModel::selectionRef'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DModel
      if not isinstance(value, (QQuick3DModel, NoneType)):
        raise TypeException('selectionRef', value, QQuick3DModel, NoneType)
      #  writes the data member QQuick3DModel *
      #      QQuickGraphsScatter::ScatterModel::selectionRef
      self.uglySide.call(
          'ritual_set_19QQuickGraphsScatter12ScatterModel12selectionRef',
          self._addressOf(value),
      )

    @instancing.SET
    def _setInstancing(self, value: ScatterInstancing) -> None:
      """
      Writes Qt's data member 'ScatterInstancing *
      QQuickGraphsScatter::ScatterModel::instancing'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import ScatterInstancing
      if not isinstance(value, (ScatterInstancing, NoneType)):
        raise TypeException('instancing', value, ScatterInstancing, NoneType)
      #  writes the data member ScatterInstancing *
      #      QQuickGraphsScatter::ScatterModel::instancing
      self.uglySide.call(
          'ritual_set_19QQuickGraphsScatter12ScatterModel10instancing',
          self._addressOf(value),
      )

    @instancingRootItem.SET
    def _setInstancingRootItem(self, value: QQuick3DModel) -> None:
      """
      Writes Qt's data member 'QQuick3DModel *
      QQuickGraphsScatter::ScatterModel::instancingRootItem'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DModel
      if not isinstance(value, (QQuick3DModel, NoneType)):
        raise TypeException(
            'instancingRootItem', value, QQuick3DModel, NoneType)
      #  writes the data member QQuick3DModel *
      #      QQuickGraphsScatter::ScatterModel::instancingRootItem
      self.uglySide.call(
          'ritual_set_19QQuickGraphsScatter12ScatterModel18instancingRootIt'
          'em',
          self._addressOf(value),
      )

    @selectionIndicator.SET
    def _setSelectionIndicator(self, value: QQuick3DModel) -> None:
      """
      Writes Qt's data member 'QQuick3DModel *
      QQuickGraphsScatter::ScatterModel::selectionIndicator'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DModel
      if not isinstance(value, (QQuick3DModel, NoneType)):
        raise TypeException(
            'selectionIndicator', value, QQuick3DModel, NoneType)
      #  writes the data member QQuick3DModel *
      #      QQuickGraphsScatter::ScatterModel::selectionIndicator
      self.uglySide.call(
          'ritual_set_19QQuickGraphsScatter12ScatterModel18selectionIndicat'
          'or',
          self._addressOf(value),
      )

    @splineModel.SET
    def _setSplineModel(self, value: QQuick3DModel) -> None:
      """
      Writes Qt's data member 'QQuick3DModel *
      QQuickGraphsScatter::ScatterModel::splineModel'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtQuick3D import QQuick3DModel
      if not isinstance(value, (QQuick3DModel, NoneType)):
        raise TypeException('splineModel', value, QQuick3DModel, NoneType)
      #  writes the data member QQuick3DModel *
      #      QQuickGraphsScatter::ScatterModel::splineModel
      self.uglySide.call(
          'ritual_set_19QQuickGraphsScatter12ScatterModel11splineModel',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ScatterModel:
      """
      Gives a new QQuickGraphsScatter::ScatterModel made by Qt's copy
      constructor: a C++ QQuickGraphsScatter::ScatterModel of its own, which
      Python owns, holding what this one holds.
      """
      return QQuickGraphsScatter.ScatterModel(self)

    def __deepcopy__(self, memo: dict) -> ScatterModel:
      """As '__copy__': C++ copies a QQuickGraphsScatter::ScatterModel whole."""
      return QQuickGraphsScatter.ScatterModel(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsScatter::ScatterModel::ScatterModel()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphsscatter-scattermodel.html
      """
      #  QQuickGraphsScatter::ScatterModel::ScatterModel()
      self._noteCreation(
          QQuickGraphsScatter.ScatterModel, lambda: Rituals.callFrom(
              'QtGraphs', 'ritual_ZN19QQuickGraphsScatter12ScatterModelC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickGraphsScatter.ScatterModel) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsScatter::ScatterModel::ScatterModel(const
      QQuickGraphsScatter::ScatterModel &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphsscatter-scattermodel.html

      Parameters
      ----------

      other : QQuickGraphsScatter.ScatterModel
        Passed on as a value: Qt reads the C++
        QQuickGraphsScatter::ScatterModel, which stays Python's own.
      """
      #  QQuickGraphsScatter::ScatterModel::ScatterModel(const
      #      QQuickGraphsScatter::ScatterModel &other)
      self._noteCreation(
          QQuickGraphsScatter.ScatterModel, lambda: Rituals.callFrom(
              'QtGraphs',
              'ritual_ZN19QQuickGraphsScatter12ScatterModelC1ERKS0_',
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

  #  Qt's 'QList<QQuickGraphsScatter::ScatterModel *>': the list of
  #  QQuickGraphsScatter::ScatterModel, which 'QList[ScatterModel]' gives. It
  #  is made here, so that there is one as soon as there can be a
  #  QQuickGraphsScatter::ScatterModel.
  QList.createSpecialization(
      ScatterModel, 'address',
      make='ritual_list_make_QQuickGraphsScatter__ScatterModel_ptr',
      add='ritual_list_add_QQuickGraphsScatter__ScatterModel_ptr',
      size='ritual_list_size_QQuickGraphsScatter__ScatterModel_ptr',
      at='ritual_list_at_QQuickGraphsScatter__ScatterModel_ptr',
      drop='ritual_list_drop_QQuickGraphsScatter__ScatterModel_ptr',
  )

  class SplineVertex(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickGraphsScatter::SplineVertex: a plain Python
    object standing in front of one C++ QQuickGraphsScatter::SplineVertex.

    C++ hands a QQuickGraphsScatter::SplineVertex around as a copy, so every
    C++ QQuickGraphsScatter::SplineVertex behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQuickGraphsScatter::SplineVertex yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickGraphsScatter::SplineVertex that Python can read are attributes, 2
    in all: 'position', 'uv'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickGraphsScatter::SplineVertex::~SplineVertex()': the
      destructor: Python removes its C++ QQuickGraphsScatter::SplineVertex by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQuickGraphsScatter::SplineVertex is created at the first use,
      not by 'QQuickGraphsScatter::SplineVertex(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickGraphsScatter::SplineVertex back gives a copy
      the ritual made for Python, in a new cute
      QQuickGraphsScatter::SplineVertex.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickGraphsScatter::SplineVertex'

    #  Qt's '~QQuickGraphsScatter::SplineVertex()'. Naming it makes this a
    #  value class: Python owns every C++ QQuickGraphsScatter::SplineVertex
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QQuickGraphsScatter12SplineVertexD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickGraphsScatter::SplineVertex, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    position = Field()
    uv = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @position.GET
    def _getPosition(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QQuickGraphsScatter::SplineVertex::position' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickGraphsScatter::SplineVertex. It keeps this object alive while it
      is held.
      """
      #  reads the data member QVector3D
      #      QQuickGraphsScatter::SplineVertex::position
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsScatter12SplineVertex8position',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @uv.GET
    def _getUv(self) -> QVector2D:
      """
      Reads Qt's data member 'QVector2D
      QQuickGraphsScatter::SplineVertex::uv' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QQuickGraphsScatter::SplineVertex. It keeps this object alive while it
      is held.
      """
      #  reads the data member QVector2D
      #      QQuickGraphsScatter::SplineVertex::uv
      address = self.uglySide.call(
          'ritual_get_19QQuickGraphsScatter12SplineVertex2uv',
      )
      from ..QtGui import QVector2D
      return QVector2D._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @position.SET
    def _setPosition(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QQuickGraphsScatter::SplineVertex::position'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('position', value, QVector3D)
      #  writes the data member QVector3D
      #      QQuickGraphsScatter::SplineVertex::position
      self.uglySide.call(
          'ritual_set_19QQuickGraphsScatter12SplineVertex8position',
          self._valueOf(value),
      )

    @uv.SET
    def _setUv(self, value: QVector2D) -> None:
      """
      Writes Qt's data member 'QVector2D
      QQuickGraphsScatter::SplineVertex::uv'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector2D
      if not isinstance(value, QVector2D):
        raise TypeException('uv', value, QVector2D)
      #  writes the data member QVector2D
      #      QQuickGraphsScatter::SplineVertex::uv
      self.uglySide.call(
          'ritual_set_19QQuickGraphsScatter12SplineVertex2uv',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SplineVertex:
      """
      Gives a new QQuickGraphsScatter::SplineVertex made by Qt's copy
      constructor: a C++ QQuickGraphsScatter::SplineVertex of its own, which
      Python owns, holding what this one holds.
      """
      return QQuickGraphsScatter.SplineVertex(self)

    def __deepcopy__(self, memo: dict) -> SplineVertex:
      """As '__copy__': C++ copies a QQuickGraphsScatter::SplineVertex whole."""
      return QQuickGraphsScatter.SplineVertex(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsScatter::SplineVertex::SplineVertex()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphsscatter-splinevertex.html
      """
      #  QQuickGraphsScatter::SplineVertex::SplineVertex()
      self._noteCreation(
          QQuickGraphsScatter.SplineVertex, lambda: Rituals.callFrom(
              'QtGraphs', 'ritual_ZN19QQuickGraphsScatter12SplineVertexC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickGraphsScatter.SplineVertex) -> None:
      """
      Notes what was given, for Qt's
      'QQuickGraphsScatter::SplineVertex::SplineVertex(const
      QQuickGraphsScatter::SplineVertex &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickgraphsscatter-splinevertex.html

      Parameters
      ----------

      other : QQuickGraphsScatter.SplineVertex
        Passed on as a value: Qt reads the C++
        QQuickGraphsScatter::SplineVertex, which stays Python's own.
      """
      #  QQuickGraphsScatter::SplineVertex::SplineVertex(const
      #      QQuickGraphsScatter::SplineVertex &other)
      self._noteCreation(
          QQuickGraphsScatter.SplineVertex, lambda: Rituals.callFrom(
              'QtGraphs',
              'ritual_ZN19QQuickGraphsScatter12SplineVertexC1ERKS0_',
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
    Calls Qt's 'QString QQuickGraphsScatter::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsscatter.html#tr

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
    #  QString QQuickGraphsScatter::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtGraphs', 'ritual_ZN19QQuickGraphsScatter2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(int, QScatter3DSeries)
  @overload(int, NoneType)
  @overload(NoneType, QScatter3DSeries)
  @overload(NoneType, NoneType)
  def appendSeriesFunc(
      list: Optional[int],
      series: Optional[QScatter3DSeries],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsScatter::appendSeriesFunc(QQmlListProperty<QScatter3DSeries>
    *list, QScatter3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#appendSeriesFunc

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QScatter3DSeries>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    series : Optional[QScatter3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::appendSeriesFunc(
    #      QQmlListProperty<QScatter3DSeries> *list, QScatter3DSeries
    #      *series)
    Rituals.callFrom(
        'QtGraphs',
        'ritual_ZN19QQuickGraphsScatter16appendSeriesFuncEP16QQmlListProper'
        'tyI16QScatter3DSeriesEPS1_',
        list, CuteMixin._addressOf(series),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def countSeriesFunc(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQuickGraphsScatter::countSeriesFunc(QQmlListProperty<QScatter3DSeries>
    *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#countSeriesFunc

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QScatter3DSeries>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  qsizetype QQuickGraphsScatter::countSeriesFunc(
    #      QQmlListProperty<QScatter3DSeries> *list)
    return Rituals.callFrom(
        'QtGraphs',
        'ritual_ZN19QQuickGraphsScatter15countSeriesFuncEP16QQmlListPropert'
        'yI16QScatter3DSeriesE',
        list,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def atSeriesFunc(
      list: Optional[int],
      index: int,
  ) -> Optional[QScatter3DSeries]:
    """
    Calls Qt's 'QScatter3DSeries
    *QQuickGraphsScatter::atSeriesFunc(QQmlListProperty<QScatter3DSeries>
    *list, qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#atSeriesFunc

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QScatter3DSeries>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QScatter3DSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScatter3DSeries *QQuickGraphsScatter::atSeriesFunc(
    #      QQmlListProperty<QScatter3DSeries> *list, qsizetype index)
    address = Rituals.callFrom(
        'QtGraphs',
        'ritual_ZN19QQuickGraphsScatter12atSeriesFuncEP16QQmlListPropertyI1'
        '6QScatter3DSeriesEx',
        list, index,
    )
    from . import QScatter3DSeries
    return QScatter3DSeries._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def clearSeriesFunc(list: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsScatter::clearSeriesFunc(QQmlListProperty<QScatter3DSeries>
    *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#clearSeriesFunc

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QScatter3DSeries>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QQuickGraphsScatter::clearSeriesFunc(
    #      QQmlListProperty<QScatter3DSeries> *list)
    Rituals.callFrom(
        'QtGraphs',
        'ritual_ZN19QQuickGraphsScatter15clearSeriesFuncEP16QQmlListPropert'
        'yI16QScatter3DSeriesE',
        list,
    )

  @staticmethod
  def invalidSelectionIndex() -> int:
    """
    Calls Qt's 'qsizetype QQuickGraphsScatter::invalidSelectionIndex()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#invalidSelectionIndex
    """
    #  qsizetype QQuickGraphsScatter::invalidSelectionIndex()
    return Rituals.callFrom(
        'QtGraphs',
        'ritual_ZN19QQuickGraphsScatter21invalidSelectionIndexEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickGraphsScatter'
  #  The signals Qt declares in QQuickGraphsScatter, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'axisXChanged', 'axisYChanged', 'axisZChanged',
      'selectedSeriesChanged',
  )

  #  A C++ QQuickGraphsScatter Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickGraphsScatter'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickGraphsScatter, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_changeTracker = Field()
  m_changedItems = Field()
  m_insertRemoveRecords = Field()
  m_recordInsertsAndRemoves = Field()
  m_maxItemSize = Field()
  m_defaultMinSize = Field()
  m_defaultMaxSize = Field()
  m_itemScaler = Field()
  m_pointScale = Field()
  m_indicatorScaleAdjustment = Field()
  m_rangeGradientYHelper = Field()
  m_polarGraph = Field()
  m_selectedGradientPos = Field()
  m_selectedItem = Field()
  m_selectedItemSeries = Field()
  m_selected = Field()
  m_previousSelected = Field()
  m_scatterGraphs = Field()
  m_optimizationChanged = Field()
  m_dotSizedScale = Field()
  m_selectedSeriesColor = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_changeTracker.GET
  def _getM_changeTracker(self) -> Scatter3DChangeBitField:
    """
    Reads Qt's data member 'Scatter3DChangeBitField
    QQuickGraphsScatter::m_changeTracker' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickGraphsScatter. It keeps this object alive while it is held.
    """
    #  reads the data member Scatter3DChangeBitField
    #      QQuickGraphsScatter::m_changeTracker
    address = self.uglySide.call(
        'ritual_get_19QQuickGraphsScatter15m_changeTracker',
    )
    from . import Scatter3DChangeBitField
    return Scatter3DChangeBitField._cuteInside(address, self)

  @m_changedItems.GET
  def _getM_changedItems(self) -> QList[ChangeItem]:
    """
    Reads Qt's data member 'QList<QQuickGraphsScatter::ChangeItem>
    QQuickGraphsScatter::m_changedItems' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickGraphsScatter. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ChangeItem>
    #      QQuickGraphsScatter::m_changedItems
    address = self.uglySide.call(
        'ritual_get_19QQuickGraphsScatter14m_changedItems',
    )
    return QList[QQuickGraphsScatter.ChangeItem]._cuteInside(address, self)

  @m_insertRemoveRecords.GET
  def _getM_insertRemoveRecords(self) -> QList[InsertRemoveRecord]:
    """
    Reads Qt's data member 'QList<QQuickGraphsScatter::InsertRemoveRecord>
    QQuickGraphsScatter::m_insertRemoveRecords' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickGraphsScatter. It keeps this object alive while it is held.
    """
    #  reads the data member QList<InsertRemoveRecord>
    #      QQuickGraphsScatter::m_insertRemoveRecords
    address = self.uglySide.call(
        'ritual_get_19QQuickGraphsScatter21m_insertRemoveRecords',
    )
    return QList[QQuickGraphsScatter.InsertRemoveRecord]._cuteInside(address, self)

  @m_recordInsertsAndRemoves.GET
  def _getM_recordInsertsAndRemoves(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickGraphsScatter::m_recordInsertsAndRemoves'.
    """
    #  reads the data member bool
    #      QQuickGraphsScatter::m_recordInsertsAndRemoves
    return self.uglySide.call(
        'ritual_get_19QQuickGraphsScatter25m_recordInsertsAndRemoves',
    )

  @m_maxItemSize.GET
  def _getM_maxItemSize(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsScatter::m_maxItemSize'.
    """
    #  reads the data member float QQuickGraphsScatter::m_maxItemSize
    return self.uglySide.call(
        'ritual_get_19QQuickGraphsScatter13m_maxItemSize',
    )

  @m_defaultMinSize.GET
  def _getM_defaultMinSize(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsScatter::m_defaultMinSize'.
    """
    #  reads the data member const float
    #      QQuickGraphsScatter::m_defaultMinSize
    return self.uglySide.call(
        'ritual_get_19QQuickGraphsScatter16m_defaultMinSize',
    )

  @m_defaultMaxSize.GET
  def _getM_defaultMaxSize(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsScatter::m_defaultMaxSize'.
    """
    #  reads the data member const float
    #      QQuickGraphsScatter::m_defaultMaxSize
    return self.uglySide.call(
        'ritual_get_19QQuickGraphsScatter16m_defaultMaxSize',
    )

  @m_itemScaler.GET
  def _getM_itemScaler(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsScatter::m_itemScaler'.
    """
    #  reads the data member const float QQuickGraphsScatter::m_itemScaler
    return self.uglySide.call(
        'ritual_get_19QQuickGraphsScatter12m_itemScaler',
    )

  @m_pointScale.GET
  def _getM_pointScale(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsScatter::m_pointScale'.
    """
    #  reads the data member float QQuickGraphsScatter::m_pointScale
    return self.uglySide.call(
        'ritual_get_19QQuickGraphsScatter12m_pointScale',
    )

  @m_indicatorScaleAdjustment.GET
  def _getM_indicatorScaleAdjustment(self) -> float:
    """
    Reads Qt's data member 'float
    QQuickGraphsScatter::m_indicatorScaleAdjustment'.
    """
    #  reads the data member const float
    #      QQuickGraphsScatter::m_indicatorScaleAdjustment
    return self.uglySide.call(
        'ritual_get_19QQuickGraphsScatter26m_indicatorScaleAdjustment',
    )

  @m_rangeGradientYHelper.GET
  def _getM_rangeGradientYHelper(self) -> float:
    """
    Reads Qt's data member 'float
    QQuickGraphsScatter::m_rangeGradientYHelper'.
    """
    #  reads the data member const float
    #      QQuickGraphsScatter::m_rangeGradientYHelper
    return self.uglySide.call(
        'ritual_get_19QQuickGraphsScatter22m_rangeGradientYHelper',
    )

  @m_polarGraph.GET
  def _getM_polarGraph(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsScatter::m_polarGraph'.
    """
    #  reads the data member bool QQuickGraphsScatter::m_polarGraph
    return self.uglySide.call(
        'ritual_get_19QQuickGraphsScatter12m_polarGraph',
    )

  @m_selectedGradientPos.GET
  def _getM_selectedGradientPos(self) -> float:
    """
    Reads Qt's data member 'float
    QQuickGraphsScatter::m_selectedGradientPos'.
    """
    #  reads the data member float QQuickGraphsScatter::m_selectedGradientPos
    return self.uglySide.call(
        'ritual_get_19QQuickGraphsScatter21m_selectedGradientPos',
    )

  @m_selectedItem.GET
  def _getM_selectedItem(self) -> int:
    """
    Reads Qt's data member 'qsizetype QQuickGraphsScatter::m_selectedItem'.
    """
    #  reads the data member qsizetype QQuickGraphsScatter::m_selectedItem
    return self.uglySide.call(
        'ritual_get_19QQuickGraphsScatter14m_selectedItem',
    )

  @m_selectedItemSeries.GET
  def _getM_selectedItemSeries(self) -> Optional[QScatter3DSeries]:
    """
    Reads Qt's data member 'QScatter3DSeries *
    QQuickGraphsScatter::m_selectedItemSeries'.
    """
    #  reads the data member QScatter3DSeries *
    #      QQuickGraphsScatter::m_selectedItemSeries
    address = self.uglySide.call(
        'ritual_get_19QQuickGraphsScatter20m_selectedItemSeries',
    )
    from . import QScatter3DSeries
    return QScatter3DSeries._cuteAt(address)

  @m_selected.GET
  def _getM_selected(self) -> Optional[QQuick3DModel]:
    """
    Reads Qt's data member 'QQuick3DModel * QQuickGraphsScatter::m_selected'.
    """
    #  reads the data member QQuick3DModel * QQuickGraphsScatter::m_selected
    address = self.uglySide.call(
        'ritual_get_19QQuickGraphsScatter10m_selected',
    )
    from ..QtQuick3D import QQuick3DModel
    return QQuick3DModel._cuteAt(address)

  @m_previousSelected.GET
  def _getM_previousSelected(self) -> Optional[QQuick3DModel]:
    """
    Reads Qt's data member 'QQuick3DModel *
    QQuickGraphsScatter::m_previousSelected'.
    """
    #  reads the data member QQuick3DModel *
    #      QQuickGraphsScatter::m_previousSelected
    address = self.uglySide.call(
        'ritual_get_19QQuickGraphsScatter18m_previousSelected',
    )
    from ..QtQuick3D import QQuick3DModel
    return QQuick3DModel._cuteAt(address)

  @m_scatterGraphs.GET
  def _getM_scatterGraphs(self) -> QList[ScatterModel]:
    """
    Reads Qt's data member 'QList<QQuickGraphsScatter::ScatterModel *>
    QQuickGraphsScatter::m_scatterGraphs' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickGraphsScatter. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ScatterModel *>
    #      QQuickGraphsScatter::m_scatterGraphs
    address = self.uglySide.call(
        'ritual_get_19QQuickGraphsScatter15m_scatterGraphs',
    )
    return QList[QQuickGraphsScatter.ScatterModel]._cuteInside(address, self)

  @m_optimizationChanged.GET
  def _getM_optimizationChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGraphsScatter::m_optimizationChanged'.
    """
    #  reads the data member bool QQuickGraphsScatter::m_optimizationChanged
    return self.uglySide.call(
        'ritual_get_19QQuickGraphsScatter21m_optimizationChanged',
    )

  @m_dotSizedScale.GET
  def _getM_dotSizedScale(self) -> float:
    """
    Reads Qt's data member 'float QQuickGraphsScatter::m_dotSizedScale'.
    """
    #  reads the data member float QQuickGraphsScatter::m_dotSizedScale
    return self.uglySide.call(
        'ritual_get_19QQuickGraphsScatter15m_dotSizedScale',
    )

  @m_selectedSeriesColor.GET
  def _getM_selectedSeriesColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QQuickGraphsScatter::m_selectedSeriesColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickGraphsScatter. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      QQuickGraphsScatter::m_selectedSeriesColor
    address = self.uglySide.call(
        'ritual_get_19QQuickGraphsScatter21m_selectedSeriesColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickGraphsScatter::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickGraphsScatter::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK19QQuickGraphsScatter10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def axisX(self) -> Optional[QValue3DAxis]:
    """
    Calls Qt's 'QValue3DAxis *QQuickGraphsScatter::axisX() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsscatter.html#axisX

    Returns
    -------

    Optional[QValue3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QValue3DAxis *QQuickGraphsScatter::axisX() const
    address = self.uglySide.call('ritual_ZNK19QQuickGraphsScatter5axisXEv')
    from . import QValue3DAxis
    return QValue3DAxis._cuteAt(address)

  def axisY(self) -> Optional[QValue3DAxis]:
    """
    Calls Qt's 'QValue3DAxis *QQuickGraphsScatter::axisY() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsscatter.html#axisY

    Returns
    -------

    Optional[QValue3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QValue3DAxis *QQuickGraphsScatter::axisY() const
    address = self.uglySide.call('ritual_ZNK19QQuickGraphsScatter5axisYEv')
    from . import QValue3DAxis
    return QValue3DAxis._cuteAt(address)

  def axisZ(self) -> Optional[QValue3DAxis]:
    """
    Calls Qt's 'QValue3DAxis *QQuickGraphsScatter::axisZ() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsscatter.html#axisZ

    Returns
    -------

    Optional[QValue3DAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QValue3DAxis *QQuickGraphsScatter::axisZ() const
    address = self.uglySide.call('ritual_ZNK19QQuickGraphsScatter5axisZEv')
    from . import QValue3DAxis
    return QValue3DAxis._cuteAt(address)

  def selectedSeries(self) -> Optional[QScatter3DSeries]:
    """
    Calls Qt's 'QScatter3DSeries *QQuickGraphsScatter::selectedSeries()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#selectedSeries

    Returns
    -------

    Optional[QScatter3DSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScatter3DSeries *QQuickGraphsScatter::selectedSeries() const
    address = self.uglySide.call(
        'ritual_ZNK19QQuickGraphsScatter14selectedSeriesEv',
    )
    from . import QScatter3DSeries
    return QScatter3DSeries._cuteAt(address)

  def hasSelectedItemChanged(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsScatter::hasSelectedItemChanged() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#hasSelectedItemChanged
    """
    #  bool QQuickGraphsScatter::hasSelectedItemChanged() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickGraphsScatter22hasSelectedItemChangedEv',
    )

  def hasItemChanged(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsScatter::hasItemChanged() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#hasItemChanged
    """
    #  bool QQuickGraphsScatter::hasItemChanged() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickGraphsScatter14hasItemChangedEv',
    )

  def hasChangedSeriesList(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsScatter::hasChangedSeriesList() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#hasChangedSeriesList
    """
    #  bool QQuickGraphsScatter::hasChangedSeriesList() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickGraphsScatter20hasChangedSeriesListEv',
    )

  def isSeriesVisualsDirty(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsScatter::isSeriesVisualsDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#isSeriesVisualsDirty
    """
    #  bool QQuickGraphsScatter::isSeriesVisualsDirty() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickGraphsScatter20isSeriesVisualsDirtyEv',
    )

  def isDataDirty(self) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsScatter::isDataDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#isDataDirty
    """
    #  bool QQuickGraphsScatter::isDataDirty() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickGraphsScatter11isDataDirtyEv',
    )

  def selected(self) -> Optional[QQuick3DModel]:
    """
    Calls Qt's 'QQuick3DModel *QQuickGraphsScatter::selected() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsscatter.html#selected

    Returns
    -------

    Optional[QQuick3DModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DModel *QQuickGraphsScatter::selected() const
    address = self.uglySide.call(
        'ritual_ZNK19QQuickGraphsScatter8selectedEv',
    )
    from ..QtQuick3D import QQuick3DModel
    return QQuick3DModel._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_changeTracker.SET
  def _setM_changeTracker(self, value: Scatter3DChangeBitField) -> None:
    """
    Writes Qt's data member 'Scatter3DChangeBitField
    QQuickGraphsScatter::m_changeTracker'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import Scatter3DChangeBitField
    if not isinstance(value, Scatter3DChangeBitField):
      raise TypeException('m_changeTracker', value, Scatter3DChangeBitField)
    #  writes the data member Scatter3DChangeBitField
    #      QQuickGraphsScatter::m_changeTracker
    self.uglySide.call(
        'ritual_set_19QQuickGraphsScatter15m_changeTracker',
        self._valueOf(value),
    )

  @m_changedItems.SET
  def _setM_changedItems(self, value: QList[ChangeItem]) -> None:
    """
    Writes Qt's data member 'QList<QQuickGraphsScatter::ChangeItem>
    QQuickGraphsScatter::m_changedItems'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickGraphsScatter.ChangeItem](value)
    if not isinstance(value, QList[QQuickGraphsScatter.ChangeItem]):
      raise TypeException(
          'm_changedItems', value, QList[QQuickGraphsScatter.ChangeItem])
    #  writes the data member QList<ChangeItem>
    #      QQuickGraphsScatter::m_changedItems
    self.uglySide.call(
        'ritual_set_19QQuickGraphsScatter14m_changedItems',
        self._valueOf(value),
    )

  @m_insertRemoveRecords.SET
  def _setM_insertRemoveRecords(
      self,
      value: QList[InsertRemoveRecord],
  ) -> None:
    """
    Writes Qt's data member 'QList<QQuickGraphsScatter::InsertRemoveRecord>
    QQuickGraphsScatter::m_insertRemoveRecords'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickGraphsScatter.InsertRemoveRecord](value)
    if not isinstance(value, QList[QQuickGraphsScatter.InsertRemoveRecord]):
      raise TypeException(
          'm_insertRemoveRecords', value, QList[QQuickGraphsScatter.InsertRemoveRecord])
    #  writes the data member QList<InsertRemoveRecord>
    #      QQuickGraphsScatter::m_insertRemoveRecords
    self.uglySide.call(
        'ritual_set_19QQuickGraphsScatter21m_insertRemoveRecords',
        self._valueOf(value),
    )

  @m_recordInsertsAndRemoves.SET
  def _setM_recordInsertsAndRemoves(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickGraphsScatter::m_recordInsertsAndRemoves'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_recordInsertsAndRemoves', value, bool)
    #  writes the data member bool
    #      QQuickGraphsScatter::m_recordInsertsAndRemoves
    self.uglySide.call(
        'ritual_set_19QQuickGraphsScatter25m_recordInsertsAndRemoves', value,
    )

  @m_maxItemSize.SET
  def _setM_maxItemSize(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsScatter::m_maxItemSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxItemSize', value, int, float)
    #  writes the data member float QQuickGraphsScatter::m_maxItemSize
    self.uglySide.call(
        'ritual_set_19QQuickGraphsScatter13m_maxItemSize', value,
    )

  @m_pointScale.SET
  def _setM_pointScale(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsScatter::m_pointScale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_pointScale', value, int, float)
    #  writes the data member float QQuickGraphsScatter::m_pointScale
    self.uglySide.call(
        'ritual_set_19QQuickGraphsScatter12m_pointScale', value,
    )

  @m_polarGraph.SET
  def _setM_polarGraph(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGraphsScatter::m_polarGraph'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_polarGraph', value, bool)
    #  writes the data member bool QQuickGraphsScatter::m_polarGraph
    self.uglySide.call(
        'ritual_set_19QQuickGraphsScatter12m_polarGraph', value,
    )

  @m_selectedGradientPos.SET
  def _setM_selectedGradientPos(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QQuickGraphsScatter::m_selectedGradientPos'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_selectedGradientPos', value, int, float)
    #  writes the data member float
    #      QQuickGraphsScatter::m_selectedGradientPos
    self.uglySide.call(
        'ritual_set_19QQuickGraphsScatter21m_selectedGradientPos', value,
    )

  @m_selectedItem.SET
  def _setM_selectedItem(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QQuickGraphsScatter::m_selectedItem'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_selectedItem', value, int)
    #  writes the data member qsizetype QQuickGraphsScatter::m_selectedItem
    self.uglySide.call(
        'ritual_set_19QQuickGraphsScatter14m_selectedItem', value,
    )

  @m_selectedItemSeries.SET
  def _setM_selectedItemSeries(self, value: QScatter3DSeries) -> None:
    """
    Writes Qt's data member 'QScatter3DSeries *
    QQuickGraphsScatter::m_selectedItemSeries'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QScatter3DSeries
    if not isinstance(value, (QScatter3DSeries, NoneType)):
      raise TypeException(
          'm_selectedItemSeries', value, QScatter3DSeries, NoneType)
    #  writes the data member QScatter3DSeries *
    #      QQuickGraphsScatter::m_selectedItemSeries
    self.uglySide.call(
        'ritual_set_19QQuickGraphsScatter20m_selectedItemSeries',
        self._addressOf(value),
    )

  @m_selected.SET
  def _setM_selected(self, value: QQuick3DModel) -> None:
    """
    Writes Qt's data member 'QQuick3DModel *
    QQuickGraphsScatter::m_selected'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DModel
    if not isinstance(value, (QQuick3DModel, NoneType)):
      raise TypeException('m_selected', value, QQuick3DModel, NoneType)
    #  writes the data member QQuick3DModel * QQuickGraphsScatter::m_selected
    self.uglySide.call(
        'ritual_set_19QQuickGraphsScatter10m_selected',
        self._addressOf(value),
    )

  @m_previousSelected.SET
  def _setM_previousSelected(self, value: QQuick3DModel) -> None:
    """
    Writes Qt's data member 'QQuick3DModel *
    QQuickGraphsScatter::m_previousSelected'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DModel
    if not isinstance(value, (QQuick3DModel, NoneType)):
      raise TypeException(
          'm_previousSelected', value, QQuick3DModel, NoneType)
    #  writes the data member QQuick3DModel *
    #      QQuickGraphsScatter::m_previousSelected
    self.uglySide.call(
        'ritual_set_19QQuickGraphsScatter18m_previousSelected',
        self._addressOf(value),
    )

  @m_scatterGraphs.SET
  def _setM_scatterGraphs(self, value: QList[ScatterModel]) -> None:
    """
    Writes Qt's data member 'QList<QQuickGraphsScatter::ScatterModel *>
    QQuickGraphsScatter::m_scatterGraphs'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickGraphsScatter.ScatterModel](value)
    if not isinstance(value, QList[QQuickGraphsScatter.ScatterModel]):
      raise TypeException(
          'm_scatterGraphs', value, QList[QQuickGraphsScatter.ScatterModel])
    #  writes the data member QList<ScatterModel *>
    #      QQuickGraphsScatter::m_scatterGraphs
    self.uglySide.call(
        'ritual_set_19QQuickGraphsScatter15m_scatterGraphs',
        self._valueOf(value),
    )

  @m_optimizationChanged.SET
  def _setM_optimizationChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickGraphsScatter::m_optimizationChanged'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_optimizationChanged', value, bool)
    #  writes the data member bool QQuickGraphsScatter::m_optimizationChanged
    self.uglySide.call(
        'ritual_set_19QQuickGraphsScatter21m_optimizationChanged', value,
    )

  @m_dotSizedScale.SET
  def _setM_dotSizedScale(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickGraphsScatter::m_dotSizedScale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_dotSizedScale', value, int, float)
    #  writes the data member float QQuickGraphsScatter::m_dotSizedScale
    self.uglySide.call(
        'ritual_set_19QQuickGraphsScatter15m_dotSizedScale', value,
    )

  @m_selectedSeriesColor.SET
  def _setM_selectedSeriesColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QQuickGraphsScatter::m_selectedSeriesColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_selectedSeriesColor', value, QColor)
    #  writes the data member QColor
    #      QQuickGraphsScatter::m_selectedSeriesColor
    self.uglySide.call(
        'ritual_set_19QQuickGraphsScatter21m_selectedSeriesColor',
        self._valueOf(value),
    )

  @overload(QValue3DAxis)
  @overload(NoneType)
  def setAxisX(self, axis: Optional[QValue3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::setAxisX(QValue3DAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsscatter.html#setAxisX

    Parameters
    ----------

    axis : Optional[QValue3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::setAxisX(QValue3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter8setAxisXEP12QValue3DAxis',
        self._addressOf(axis),
    )

  @overload(QValue3DAxis)
  @overload(NoneType)
  def setAxisY(self, axis: Optional[QValue3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::setAxisY(QValue3DAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsscatter.html#setAxisY

    Parameters
    ----------

    axis : Optional[QValue3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::setAxisY(QValue3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter8setAxisYEP12QValue3DAxis',
        self._addressOf(axis),
    )

  @overload(QValue3DAxis)
  @overload(NoneType)
  def setAxisZ(self, axis: Optional[QValue3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::setAxisZ(QValue3DAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsscatter.html#setAxisZ

    Parameters
    ----------

    axis : Optional[QValue3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::setAxisZ(QValue3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter8setAxisZEP12QValue3DAxis',
        self._addressOf(axis),
    )

  @overload(int, QScatter3DSeries)
  @overload(int, NoneType)
  def setSelectedItem(
      self,
      index: int,
      series: Optional[QScatter3DSeries],
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::setSelectedItem(qsizetype index,
    QScatter3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#setSelectedItem

    Parameters
    ----------

    index : int
      Passed on as it is.

    series : Optional[QScatter3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::setSelectedItem(qsizetype index,
    #      QScatter3DSeries *series)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter15setSelectedItemExP16QScatter3DSeri'
        'es',
        index, self._addressOf(series),
    )

  @overload(QtGraphs3D.SelectionFlags)
  def setSelectionMode(self, mode: QtGraphs3D.SelectionFlags) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsScatter::setSelectionMode(QtGraphs3D::SelectionFlags mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#setSelectionMode

    Parameters
    ----------

    mode : QtGraphs3D.SelectionFlags
      Passed on as its number.
    """
    #  void QQuickGraphsScatter::setSelectionMode(QtGraphs3D::SelectionFlags
    #      mode)
    ritual = (
        'ritual_ZN19QQuickGraphsScatter16setSelectionModeE6QFlagsIN10QtGrap'
        'hs3D13SelectionFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsScatter16setSelectionModeE6QFlagsIN10'
          'QtGraphs3D13SelectionFlagEE')
    self.uglySide.call(ritual, mode.value)

  @overload(bool)
  def setSelectedItemChanged(self, changed: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::setSelectedItemChanged(bool
    changed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#setSelectedItemChanged

    Parameters
    ----------

    changed : bool
      Passed on as it is.
    """
    #  void QQuickGraphsScatter::setSelectedItemChanged(bool changed)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter22setSelectedItemChangedEb', changed,
    )

  @overload(bool)
  def setItemChanged(self, changed: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::setItemChanged(bool changed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#setItemChanged

    Parameters
    ----------

    changed : bool
      Passed on as it is.
    """
    #  void QQuickGraphsScatter::setItemChanged(bool changed)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter14setItemChangedEb', changed,
    )

  def setSeriesVisualsDirty(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::setSeriesVisualsDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#setSeriesVisualsDirty
    """
    #  void QQuickGraphsScatter::setSeriesVisualsDirty()
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter21setSeriesVisualsDirtyEv',
    )

  @overload(QQuick3DModel)
  @overload(NoneType)
  def setSelected(self, newSelected: Optional[QQuick3DModel]) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::setSelected(QQuick3DModel
    *newSelected)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#setSelected

    Parameters
    ----------

    newSelected : Optional[QQuick3DModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::setSelected(QQuick3DModel *newSelected)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter11setSelectedEP13QQuick3DModel',
        self._addressOf(newSelected),
    )

  @overload(QQuick3DModel, int)
  @overload(NoneType, int)
  def setSelected(self, root: Optional[QQuick3DModel], index: int) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::setSelected(QQuick3DModel *root,
    qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#setSelected

    Parameters
    ----------

    root : Optional[QQuick3DModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    index : int
      Passed on as it is.
    """
    #  void QQuickGraphsScatter::setSelected(QQuick3DModel *root, qsizetype
    #      index)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter11setSelectedEP13QQuick3DModelx',
        self._addressOf(root), index,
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
    'QQuickGraphsScatter::QQuickGraphsScatter(QQuickItem *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#QQuickGraphsScatter

    Parameters
    ----------

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickGraphsScatter::QQuickGraphsScatter(QQuickItem *parent)
    self._noteCreation(QQuickGraphsScatter, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN19QQuickGraphsScatterC1EP10QQuickItem',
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

  def clearSelection(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::clearSelection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#clearSelection
    """
    #  void QQuickGraphsScatter::clearSelection()
    ritual = 'ritual_ZN19QQuickGraphsScatter14clearSelectionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickGraphsScatter14clearSelectionEv'
    self.uglySide.call(ritual)

  @overload(QScatter3DSeries)
  @overload(NoneType)
  def addSeries(self, series: Optional[QScatter3DSeries]) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::addSeries(QScatter3DSeries
    *series)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsscatter.html#addSeries

    Parameters
    ----------

    series : Optional[QScatter3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::addSeries(QScatter3DSeries *series)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter9addSeriesEP16QScatter3DSeries',
        self._addressOf(series),
    )

  @overload(QScatter3DSeries)
  @overload(NoneType)
  def removeSeries(self, series: Optional[QScatter3DSeries]) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::removeSeries(QScatter3DSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#removeSeries

    Parameters
    ----------

    series : Optional[QScatter3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::removeSeries(QScatter3DSeries *series)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter12removeSeriesEP16QScatter3DSeries',
        self._addressOf(series),
    )

  def scatterSeriesList(self) -> QList[QScatter3DSeries]:
    """
    Calls Qt's 'QList<QScatter3DSeries *>
    QQuickGraphsScatter::scatterSeriesList()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#scatterSeriesList

    Returns
    -------

    QList[QScatter3DSeries]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QScatter3DSeries *> QQuickGraphsScatter::scatterSeriesList()
    address = self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter17scatterSeriesListEv',
    )
    from . import QScatter3DSeries
    return QList[QScatter3DSeries]._cuteOwning(address)

  @overload(QAbstract3DAxis.AxisOrientation, bool)
  def handleAxisAutoAdjustRangeChangedInOrientation(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      autoAdjust: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsScatter::handleAxisAutoAdjustRangeChangedInOrientation(
    QAbstract3DAxis::AxisOrientation orientation, bool autoAdjust)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    autoAdjust : bool
      Passed on as it is.
    """
    #  void QQuickGraphsScatter::
    #      handleAxisAutoAdjustRangeChangedInOrientation(QAbstract3DAxis::
    #      AxisOrientation orientation, bool autoAdjust)
    ritual = (
        'ritual_ZN19QQuickGraphsScatter45handleAxisAutoAdjustRangeChangedIn'
        'OrientationEN15QAbstract3DAxis15AxisOrientationEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsScatter45handleAxisAutoAdjustRangeCha'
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
    QQuickGraphsScatter::handleAxisRangeChangedBySender(QObject *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::handleAxisRangeChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN19QQuickGraphsScatter30handleAxisRangeChangedBySenderEP7Q'
        'Object')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsScatter30handleAxisRangeChangedBySend'
          'erEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  def adjustAxisRanges(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::adjustAxisRanges()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#adjustAxisRanges
    """
    #  void QQuickGraphsScatter::adjustAxisRanges()
    ritual = 'ritual_ZN19QQuickGraphsScatter16adjustAxisRangesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickGraphsScatter16adjustAxisRangesEv'
    self.uglySide.call(ritual)

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def handleMultiAxisChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsScatter::handleMultiAxisChanged(QAbstract3DAxis *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#handleMultiAxisChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::handleMultiAxisChanged(QAbstract3DAxis
    #      *axis)
    ritual = (
        'ritual_ZN19QQuickGraphsScatter22handleMultiAxisChangedEP15QAbstrac'
        't3DAxis')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsScatter22handleMultiAxisChangedEP15QA'
          'bstract3DAxis')
    self.uglySide.call(ritual, self._addressOf(axis))

  def handleLightingModeChanged(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::handleLightingModeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#handleLightingModeChanged
    """
    #  void QQuickGraphsScatter::handleLightingModeChanged()
    ritual = 'ritual_ZN19QQuickGraphsScatter25handleLightingModeChangedEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsScatter25handleLightingModeChangedEv')
    self.uglySide.call(ritual)

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def handleAxisXChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::handleAxisXChanged(QAbstract3DAxis
    *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#handleAxisXChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::handleAxisXChanged(QAbstract3DAxis *axis)
    ritual = (
        'ritual_ZN19QQuickGraphsScatter18handleAxisXChangedEP15QAbstract3DA'
        'xis')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsScatter18handleAxisXChangedEP15QAbstr'
          'act3DAxis')
    self.uglySide.call(ritual, self._addressOf(axis))

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def handleAxisYChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::handleAxisYChanged(QAbstract3DAxis
    *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#handleAxisYChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::handleAxisYChanged(QAbstract3DAxis *axis)
    ritual = (
        'ritual_ZN19QQuickGraphsScatter18handleAxisYChangedEP15QAbstract3DA'
        'xis')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsScatter18handleAxisYChangedEP15QAbstr'
          'act3DAxis')
    self.uglySide.call(ritual, self._addressOf(axis))

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def handleAxisZChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::handleAxisZChanged(QAbstract3DAxis
    *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#handleAxisZChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::handleAxisZChanged(QAbstract3DAxis *axis)
    ritual = (
        'ritual_ZN19QQuickGraphsScatter18handleAxisZChangedEP15QAbstract3DA'
        'xis')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsScatter18handleAxisZChangedEP15QAbstr'
          'act3DAxis')
    self.uglySide.call(ritual, self._addressOf(axis))

  def handleSeriesMeshChanged(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::handleSeriesMeshChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#handleSeriesMeshChanged
    """
    #  void QQuickGraphsScatter::handleSeriesMeshChanged()
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter23handleSeriesMeshChangedEv',
    )

  @overload(bool)
  def handleMeshSmoothChanged(self, enable: bool) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::handleMeshSmoothChanged(bool
    enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#handleMeshSmoothChanged

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QQuickGraphsScatter::handleMeshSmoothChanged(bool enable)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter23handleMeshSmoothChangedEb', enable,
    )

  def handleArrayReset(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::handleArrayReset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#handleArrayReset
    """
    #  void QQuickGraphsScatter::handleArrayReset()
    self.uglySide.call('ritual_ZN19QQuickGraphsScatter16handleArrayResetEv')

  @overload(int, int)
  def handleItemsAdded(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::handleItemsAdded(qsizetype
    startIndex, qsizetype count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#handleItemsAdded

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QQuickGraphsScatter::handleItemsAdded(qsizetype startIndex,
    #      qsizetype count)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter16handleItemsAddedExx',
        startIndex, count,
    )

  @overload(int, int)
  def handleItemsChanged(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::handleItemsChanged(qsizetype
    startIndex, qsizetype count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#handleItemsChanged

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QQuickGraphsScatter::handleItemsChanged(qsizetype startIndex,
    #      qsizetype count)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter18handleItemsChangedExx',
        startIndex, count,
    )

  @overload(int, int)
  def handleItemsRemoved(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::handleItemsRemoved(qsizetype
    startIndex, qsizetype count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#handleItemsRemoved

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QQuickGraphsScatter::handleItemsRemoved(qsizetype startIndex,
    #      qsizetype count)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter18handleItemsRemovedExx',
        startIndex, count,
    )

  @overload(int, int)
  def handleItemsInserted(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::handleItemsInserted(qsizetype
    startIndex, qsizetype count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#handleItemsInserted

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QQuickGraphsScatter::handleItemsInserted(qsizetype startIndex,
    #      qsizetype count)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter19handleItemsInsertedExx',
        startIndex, count,
    )

  @overload(QValue3DAxis)
  @overload(NoneType)
  def axisXChanged(self, axis: Optional[QValue3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::axisXChanged(QValue3DAxis *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#axisXChanged

    Parameters
    ----------

    axis : Optional[QValue3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::axisXChanged(QValue3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter12axisXChangedEP12QValue3DAxis',
        self._addressOf(axis),
    )

  @overload(QValue3DAxis)
  @overload(NoneType)
  def axisYChanged(self, axis: Optional[QValue3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::axisYChanged(QValue3DAxis *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#axisYChanged

    Parameters
    ----------

    axis : Optional[QValue3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::axisYChanged(QValue3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter12axisYChangedEP12QValue3DAxis',
        self._addressOf(axis),
    )

  @overload(QValue3DAxis)
  @overload(NoneType)
  def axisZChanged(self, axis: Optional[QValue3DAxis]) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::axisZChanged(QValue3DAxis *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#axisZChanged

    Parameters
    ----------

    axis : Optional[QValue3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::axisZChanged(QValue3DAxis *axis)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter12axisZChangedEP12QValue3DAxis',
        self._addressOf(axis),
    )

  @overload(QScatter3DSeries)
  @overload(NoneType)
  def selectedSeriesChanged(
      self,
      series: Optional[QScatter3DSeries],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsScatter::selectedSeriesChanged(QScatter3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#selectedSeriesChanged

    Parameters
    ----------

    series : Optional[QScatter3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::selectedSeriesChanged(QScatter3DSeries
    #      *series)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter21selectedSeriesChangedEP16QScatter3'
        'DSeries',
        self._addressOf(series),
    )

  def calculateSceneScalingFactors(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::calculateSceneScalingFactors()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html
    """
    #  void QQuickGraphsScatter::calculateSceneScalingFactors()
    ritual = 'ritual_ZN19QQuickGraphsScatter28calculateSceneScalingFactorsEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsScatter28calculateSceneScalingFactors'
          'Ev')
    self.uglySide.call(ritual)

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#componentComplete
    """
    #  void QQuickGraphsScatter::componentComplete()
    ritual = 'ritual_ZN19QQuickGraphsScatter17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickGraphsScatter17componentCompleteEv'
    self.uglySide.call(ritual)

  @overload(QPointF)
  def doPicking(self, position: QPointF) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsScatter::doPicking(QPointF position)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsscatter.html#doPicking

    Parameters
    ----------

    position : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  bool QQuickGraphsScatter::doPicking(QPointF position)
    ritual = 'ritual_ZN19QQuickGraphsScatter9doPickingE7QPointF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickGraphsScatter9doPickingE7QPointF'
    return self.uglySide.call(ritual, self._valueOf(position, 'QPointF'))

  @overload(QVector3D, QVector3D)
  def doRayPicking(self, origin: QVector3D, direction: QVector3D) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsScatter::doRayPicking(QVector3D origin,
    QVector3D direction)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#doRayPicking

    Parameters
    ----------

    origin : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    direction : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  bool QQuickGraphsScatter::doRayPicking(QVector3D origin, QVector3D
    #      direction)
    ritual = 'ritual_ZN19QQuickGraphsScatter12doRayPickingE9QVector3DS0_'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsScatter12doRayPickingE9QVector3DS0_')
    return self.uglySide.call(
        ritual, self._valueOf(origin), self._valueOf(direction),
    )

  @overload(QtGraphs3D.ShadowQuality)
  def updateShadowQuality(self, quality: QtGraphs3D.ShadowQuality) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsScatter::updateShadowQuality(QtGraphs3D::ShadowQuality
    quality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#updateShadowQuality

    Parameters
    ----------

    quality : QtGraphs3D.ShadowQuality
      Passed on as its number.
    """
    #  void
    #      QQuickGraphsScatter::updateShadowQuality(QtGraphs3D::ShadowQuality
    #      quality)
    ritual = (
        'ritual_ZN19QQuickGraphsScatter19updateShadowQualityEN10QtGraphs3D1'
        '3ShadowQualityE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsScatter19updateShadowQualityEN10QtGra'
          'phs3D13ShadowQualityE')
    self.uglySide.call(ritual, quality.value)

  def updateLightStrength(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::updateLightStrength()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#updateLightStrength
    """
    #  void QQuickGraphsScatter::updateLightStrength()
    ritual = 'ritual_ZN19QQuickGraphsScatter19updateLightStrengthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickGraphsScatter19updateLightStrengthEv'
    self.uglySide.call(ritual)

  def startRecordingRemovesAndInserts(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::startRecordingRemovesAndInserts()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html
    """
    #  void QQuickGraphsScatter::startRecordingRemovesAndInserts()
    ritual = (
        'ritual_ZN19QQuickGraphsScatter31startRecordingRemovesAndInsertsEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsScatter31startRecordingRemovesAndInse'
          'rtsEv')
    self.uglySide.call(ritual)

  @overload(QAbstract3DSeries, QAbstract3DAxis.AxisOrientation)
  @overload(NoneType, QAbstract3DAxis.AxisOrientation)
  def getSeriesMultiAxis(
      self,
      series: Optional[QAbstract3DSeries],
      orientation: QAbstract3DAxis.AxisOrientation,
  ) -> Optional[QAbstract3DAxis]:
    """
    Calls Qt's 'QAbstract3DAxis
    *QQuickGraphsScatter::getSeriesMultiAxis(QAbstract3DSeries *series,
    QAbstract3DAxis::AxisOrientation orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#getSeriesMultiAxis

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
    #      *QQuickGraphsScatter::getSeriesMultiAxis(QAbstract3DSeries
    #      *series, QAbstract3DAxis::AxisOrientation orientation)
    ritual = (
        'ritual_ZN19QQuickGraphsScatter18getSeriesMultiAxisEP17QAbstract3DS'
        'eriesN15QAbstract3DAxis15AxisOrientationE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsScatter18getSeriesMultiAxisEP17QAbstr'
          'act3DSeriesN15QAbstract3DAxis15AxisOrientationE')
    address = self.uglySide.call(
        ritual, self._addressOf(series), orientation.value,
    )
    return QAbstract3DAxis._cuteAt(address)

  @overload(QScatter3DSeries)
  @overload(NoneType)
  def connectSeries(self, series: Optional[QScatter3DSeries]) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::connectSeries(QScatter3DSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#connectSeries

    Parameters
    ----------

    series : Optional[QScatter3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::connectSeries(QScatter3DSeries *series)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter13connectSeriesEP16QScatter3DSeries',
        self._addressOf(series),
    )

  @overload(QScatter3DSeries)
  @overload(NoneType)
  def disconnectSeries(self, series: Optional[QScatter3DSeries]) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::disconnectSeries(QScatter3DSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#disconnectSeries

    Parameters
    ----------

    series : Optional[QScatter3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::disconnectSeries(QScatter3DSeries *series)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter16disconnectSeriesEP16QScatter3DSeri'
        'es',
        self._addressOf(series),
    )

  @overload(QQuick3DModel)
  @overload(NoneType)
  def getItemIndex(self, item: Optional[QQuick3DModel]) -> int:
    """
    Calls Qt's 'qsizetype QQuickGraphsScatter::getItemIndex(QQuick3DModel
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#getItemIndex

    Parameters
    ----------

    item : Optional[QQuick3DModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qsizetype QQuickGraphsScatter::getItemIndex(QQuick3DModel *item)
    return self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter12getItemIndexEP13QQuick3DModel',
        self._addressOf(item),
    )

  def selectedItemPosition(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuickGraphsScatter::selectedItemPosition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#selectedItemPosition

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuickGraphsScatter::selectedItemPosition()
    address = self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter20selectedItemPositionEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(ScatterModel)
  @overload(NoneType)
  def updateMaterialReference(self, model: Optional[ScatterModel]) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsScatter::updateMaterialReference(ScatterModel *model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#updateMaterialReference

    Parameters
    ----------

    model : Optional[ScatterModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::updateMaterialReference(ScatterModel *model)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter23updateMaterialReferenceEPNS_12Scat'
        'terModelE',
        self._addressOf(model),
    )

  @overload(ScatterModel)
  @overload(NoneType)
  @overload(ScatterModel, bool)
  @overload(NoneType, bool)
  @overload(ScatterModel, bool, QQuick3DTexture)
  @overload(ScatterModel, bool, NoneType)
  @overload(NoneType, bool, QQuick3DTexture)
  @overload(NoneType, bool, NoneType)
  @overload(ScatterModel, bool, QQuick3DTexture, QQuick3DTexture)
  @overload(ScatterModel, bool, QQuick3DTexture, NoneType)
  @overload(ScatterModel, bool, NoneType, QQuick3DTexture)
  @overload(ScatterModel, bool, NoneType, NoneType)
  @overload(NoneType, bool, QQuick3DTexture, QQuick3DTexture)
  @overload(NoneType, bool, QQuick3DTexture, NoneType)
  @overload(NoneType, bool, NoneType, QQuick3DTexture)
  @overload(NoneType, bool, NoneType, NoneType)
  @overload(ScatterModel, bool, QQuick3DTexture, QQuick3DTexture, bool)
  @overload(ScatterModel, bool, QQuick3DTexture, NoneType, bool)
  @overload(ScatterModel, bool, NoneType, QQuick3DTexture, bool)
  @overload(ScatterModel, bool, NoneType, NoneType, bool)
  @overload(NoneType, bool, QQuick3DTexture, QQuick3DTexture, bool)
  @overload(NoneType, bool, QQuick3DTexture, NoneType, bool)
  @overload(NoneType, bool, NoneType, QQuick3DTexture, bool)
  @overload(NoneType, bool, NoneType, NoneType, bool)
  def updateInstancedMaterialProperties(
      self,
      graphModel: Optional[ScatterModel],
      isHighlight: bool = False,
      seriesTexture: Optional[QQuick3DTexture] = None,
      highlightTexture: Optional[QQuick3DTexture] = None,
      transparency: bool = False,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsScatter::updateInstancedMaterialProperties(ScatterModel
    *graphModel, const bool isHighlight, QQuick3DTexture *seriesTexture,
    QQuick3DTexture *highlightTexture, const bool transparency)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html

    Parameters
    ----------

    graphModel : Optional[ScatterModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    isHighlight : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    seriesTexture : Optional[QQuick3DTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    highlightTexture : Optional[QQuick3DTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    transparency : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickGraphsScatter::updateInstancedMaterialProperties(
    #      ScatterModel *graphModel, const bool isHighlight, QQuick3DTexture
    #      *seriesTexture, QQuick3DTexture *highlightTexture, const bool
    #      transparency)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter33updateInstancedMaterialPropertiesE'
        'PNS_12ScatterModelEbP15QQuick3DTextureS3_b',
        self._addressOf(graphModel), isHighlight,
        self._addressOf(seriesTexture), self._addressOf(highlightTexture),
        transparency,
    )

  @overload(QQuick3DModel, bool, bool, bool, str)
  @overload(NoneType, bool, bool, bool, str)
  def updateItemMaterial(
      self,
      item: Optional[QQuick3DModel],
      useGradient: bool,
      rangeGradient: bool,
      usePoint: bool,
      materialName: str,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::updateItemMaterial(QQuick3DModel
    *item, bool useGradient, bool rangeGradient, bool usePoint, const QString
    &materialName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#updateItemMaterial

    Parameters
    ----------

    item : Optional[QQuick3DModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    useGradient : bool
      Passed on as it is.

    rangeGradient : bool
      Passed on as it is.

    usePoint : bool
      Passed on as it is.

    materialName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickGraphsScatter::updateItemMaterial(QQuick3DModel *item, bool
    #      useGradient, bool rangeGradient, bool usePoint, const QString
    #      &materialName)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter18updateItemMaterialEP13QQuick3DMode'
        'lbbbRK7QString',
        self._addressOf(item), useGradient, rangeGradient, usePoint,
        materialName,
    )

  @overload(QQuick3DModel, QQuick3DTexture)
  @overload(QQuick3DModel, NoneType)
  @overload(NoneType, QQuick3DTexture)
  @overload(NoneType, NoneType)
  @overload(QQuick3DModel, QQuick3DTexture, QColor)
  @overload(QQuick3DModel, NoneType, QColor)
  @overload(NoneType, QQuick3DTexture, QColor)
  @overload(NoneType, NoneType, QColor)
  @overload(QQuick3DModel, QQuick3DTexture, QColor, bool)
  @overload(QQuick3DModel, NoneType, QColor, bool)
  @overload(NoneType, QQuick3DTexture, QColor, bool)
  @overload(NoneType, NoneType, QColor, bool)
  @overload(QQuick3DModel, QQuick3DTexture, QColor, bool, bool)
  @overload(QQuick3DModel, NoneType, QColor, bool, bool)
  @overload(NoneType, QQuick3DTexture, QColor, bool, bool)
  @overload(NoneType, NoneType, QColor, bool, bool)
  def updateMaterialProperties(
      self,
      item: Optional[QQuick3DModel],
      texture: Optional[QQuick3DTexture],
      color: Optional[QColor] = None,
      transparency: bool = False,
      shaded: bool = True,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsScatter::updateMaterialProperties(QQuick3DModel *item,
    QQuick3DTexture *texture, QColor color, const bool transparency, const
    bool shaded)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#updateMaterialProperties

    Parameters
    ----------

    item : Optional[QQuick3DModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    texture : Optional[QQuick3DTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    color : Optional[QColor]
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own. May be left out, as in Qt: a new 'QColor(Qt.GlobalColor.white)' is
      then passed on.

    transparency : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    shaded : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QQuickGraphsScatter::updateMaterialProperties(QQuick3DModel
    #      *item, QQuick3DTexture *texture, QColor color, const bool
    #      transparency, const bool shaded)
    if color is None:
      from ..QtGui import QColor
      color = QColor(Qt.GlobalColor.white)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter24updateMaterialPropertiesEP13QQuick'
        '3DModelP15QQuick3DTexture6QColorbb',
        self._addressOf(item), self._addressOf(texture),
        self._valueOf(color), transparency, shaded,
    )

  def createTexture(self) -> Optional[QQuick3DTexture]:
    """
    Calls Qt's 'QQuick3DTexture *QQuickGraphsScatter::createTexture()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#createTexture

    Returns
    -------

    Optional[QQuick3DTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DTexture *QQuickGraphsScatter::createTexture()
    address = self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter13createTextureEv',
    )
    from ..QtQuick3D import QQuick3DTexture
    return QQuick3DTexture._cuteAt(address)

  def createSeriesRoot(self) -> Optional[QQuick3DNode]:
    """
    Calls Qt's 'QQuick3DNode *QQuickGraphsScatter::createSeriesRoot()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#createSeriesRoot

    Returns
    -------

    Optional[QQuick3DNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DNode *QQuickGraphsScatter::createSeriesRoot()
    address = self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter16createSeriesRootEv',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @overload(QAbstract3DSeries)
  @overload(NoneType)
  def createDataItem(
      self,
      series: Optional[QAbstract3DSeries],
  ) -> Optional[QQuick3DModel]:
    """
    Calls Qt's 'QQuick3DModel
    *QQuickGraphsScatter::createDataItem(QAbstract3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#createDataItem

    Parameters
    ----------

    series : Optional[QAbstract3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuick3DModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DModel *QQuickGraphsScatter::createDataItem(QAbstract3DSeries
    #      *series)
    address = self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter14createDataItemEP17QAbstract3DSerie'
        's',
        self._addressOf(series),
    )
    from ..QtQuick3D import QQuick3DModel
    return QQuick3DModel._cuteAt(address)

  @overload(ScatterModel, QtGraphs3D.OptimizationHint)
  @overload(NoneType, QtGraphs3D.OptimizationHint)
  def removeDataItems(
      self,
      graphModel: Optional[ScatterModel],
      optimizationHint: QtGraphs3D.OptimizationHint,
  ) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::removeDataItems(ScatterModel
    *graphModel, QtGraphs3D::OptimizationHint optimizationHint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#removeDataItems

    Parameters
    ----------

    graphModel : Optional[ScatterModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    optimizationHint : QtGraphs3D.OptimizationHint
      Passed on as its number.
    """
    #  void QQuickGraphsScatter::removeDataItems(ScatterModel *graphModel,
    #      QtGraphs3D::OptimizationHint optimizationHint)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter15removeDataItemsEPNS_12ScatterModel'
        'EN10QtGraphs3D16OptimizationHintE',
        self._addressOf(graphModel), optimizationHint.value,
    )

  @overload(QList[QQuick3DModel], int)
  def removeDataItems(
      self,
      items: QList[QQuick3DModel],
      count: int,
  ) -> QList[QQuick3DModel]:
    """
    Calls Qt's 'void QQuickGraphsScatter::removeDataItems(QList<QQuick3DModel
    *> &items, qsizetype count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#removeDataItems

    Parameters
    ----------

    items : QList[QQuick3DModel]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    count : int
      Passed on as it is.

    Returns
    -------

    QList[QQuick3DModel]
      What Qt left in 'items', in that order.
    """
    #  void QQuickGraphsScatter::removeDataItems(QList<QQuick3DModel *>
    #      &items, qsizetype count)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter15removeDataItemsER5QListIP13QQuick3'
        'DModelEx',
        self._valueOf(items), count,
    )
    return items

  @overload(str, QAbstract3DSeries)
  @overload(str, NoneType)
  def fixMeshFileName(
      self,
      fileName: str,
      series: Optional[QAbstract3DSeries],
  ) -> str:
    """
    Calls Qt's 'void QQuickGraphsScatter::fixMeshFileName(QString &fileName,
    QAbstract3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#fixMeshFileName

    Parameters
    ----------

    fileName : str
      Qt reads the text and may change it: the text as Qt left it is given
      back after the result.

    series : Optional[QAbstract3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      What Qt left in 'fileName', in that order.
    """
    #  void QQuickGraphsScatter::fixMeshFileName(QString &fileName,
    #      QAbstract3DSeries *series)
    fileName = Rituals.holdText(fileName)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter15fixMeshFileNameER7QStringP17QAbstr'
        'act3DSeries',
        fileName, self._addressOf(series),
    )
    return Rituals.releaseText(fileName)

  @overload(QAbstract3DSeries)
  @overload(NoneType)
  def getMeshFileName(self, series: Optional[QAbstract3DSeries]) -> str:
    """
    Calls Qt's 'QString
    QQuickGraphsScatter::getMeshFileName(QAbstract3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#getMeshFileName

    Parameters
    ----------

    series : Optional[QAbstract3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickGraphsScatter::getMeshFileName(QAbstract3DSeries
    #      *series)
    return self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter15getMeshFileNameEP17QAbstract3DSeri'
        'es',
        self._addressOf(series),
    )

  @overload(QQuick3DModel)
  @overload(NoneType)
  def deleteDataItem(self, item: Optional[QQuick3DModel]) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::deleteDataItem(QQuick3DModel
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#deleteDataItem

    Parameters
    ----------

    item : Optional[QQuick3DModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::deleteDataItem(QQuick3DModel *item)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter14deleteDataItemEP13QQuick3DModel',
        self._addressOf(item),
    )

  @overload()
  def recreateDataItems(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::recreateDataItems()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#recreateDataItems
    """
    #  void QQuickGraphsScatter::recreateDataItems()
    self.uglySide.call('ritual_ZN19QQuickGraphsScatter17recreateDataItemsEv')

  @overload(QList[ScatterModel])
  def recreateDataItems(self, graphs: QList[ScatterModel]) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::recreateDataItems(const
    QList<ScatterModel *> &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#recreateDataItems

    Parameters
    ----------

    graphs : QList[ScatterModel]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuickGraphsScatter::recreateDataItems(const QList<ScatterModel
    #      *> &a0)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter17recreateDataItemsERK5QListIPNS_12S'
        'catterModelEE',
        self._valueOf(graphs),
    )

  @overload(ScatterModel, int)
  @overload(NoneType, int)
  def addPointsToScatterModel(
      self,
      graphModel: Optional[ScatterModel],
      count: int,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsScatter::addPointsToScatterModel(ScatterModel *graphModel,
    qsizetype count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#addPointsToScatterModel

    Parameters
    ----------

    graphModel : Optional[ScatterModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    count : int
      Passed on as it is.
    """
    #  void QQuickGraphsScatter::addPointsToScatterModel(ScatterModel
    #      *graphModel, qsizetype count)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter23addPointsToScatterModelEPNS_12Scat'
        'terModelEx',
        self._addressOf(graphModel), count,
    )

  @overload(int, int)
  def sizeDifference(self, size1: int, size2: int) -> int:
    """
    Calls Qt's 'qsizetype QQuickGraphsScatter::sizeDifference(qsizetype
    size1, qsizetype size2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#sizeDifference

    Parameters
    ----------

    size1 : int
      Passed on as it is.

    size2 : int
      Passed on as it is.
    """
    #  qsizetype QQuickGraphsScatter::sizeDifference(qsizetype size1,
    #      qsizetype size2)
    return self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter14sizeDifferenceExx', size1, size2,
    )

  @overload(QList[QAbstract3DSeries])
  def handleSeriesChanged(
      self,
      changedSeries: QList[QAbstract3DSeries],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsScatter::handleSeriesChanged(QList<QAbstract3DSeries *>
    changedSeries)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#handleSeriesChanged

    Parameters
    ----------

    changedSeries : QList[QAbstract3DSeries]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuickGraphsScatter::handleSeriesChanged(QList<QAbstract3DSeries
    #      *> changedSeries)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter19handleSeriesChangedE5QListIP17QAbs'
        'tract3DSeriesE',
        self._valueOf(changedSeries),
    )

  @overload(QScatter3DSeries)
  @overload(NoneType)
  def selectedItemInSeries(self, series: Optional[QScatter3DSeries]) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsScatter::selectedItemInSeries(const
    QScatter3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#selectedItemInSeries

    Parameters
    ----------

    series : Optional[QScatter3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickGraphsScatter::selectedItemInSeries(const QScatter3DSeries
    #      *series)
    return self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter20selectedItemInSeriesEPK16QScatter3'
        'DSeries',
        self._addressOf(series),
    )

  @overload(QVector3D, QScatter3DSeries)
  @overload(QVector3D, NoneType)
  def isDotPositionInAxisRange(
      self,
      dotPos: QVector3D,
      series: Optional[QScatter3DSeries],
  ) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsScatter::isDotPositionInAxisRange(QVector3D
    dotPos, QScatter3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#isDotPositionInAxisRange

    Parameters
    ----------

    dotPos : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    series : Optional[QScatter3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickGraphsScatter::isDotPositionInAxisRange(QVector3D dotPos,
    #      QScatter3DSeries *series)
    return self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter24isDotPositionInAxisRangeE9QVector3'
        'DP16QScatter3DSeries',
        self._valueOf(dotPos), self._addressOf(series),
    )

  def calculatePointScaleSize(self) -> float:
    """
    Calls Qt's 'float QQuickGraphsScatter::calculatePointScaleSize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#calculatePointScaleSize
    """
    #  float QQuickGraphsScatter::calculatePointScaleSize()
    return self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter23calculatePointScaleSizeEv',
    )

  def updatePointScaleSize(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::updatePointScaleSize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#updatePointScaleSize
    """
    #  void QQuickGraphsScatter::updatePointScaleSize()
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter20updatePointScaleSizeEv',
    )

  @overload(float, float, float, float)
  def calculatePolarXZ(
      self,
      posX: float,
      posZ: float,
      x: float,
      z: float,
  ) -> Tuple[float, float]:
    """
    Calls Qt's 'void QQuickGraphsScatter::calculatePolarXZ(const float posX,
    const float posZ, float &x, float &z) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#calculatePolarXZ

    Parameters
    ----------

    posX : float
      Passed on as it is.

    posZ : float
      Passed on as it is.

    x : float
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    z : float
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[float, float]
      What Qt left in 'x' and 'z', in that order.
    """
    #  void QQuickGraphsScatter::calculatePolarXZ(const float posX, const
    #      float posZ, float &x, float &z) const
    x = ctypes.c_float(x)
    z = ctypes.c_float(z)
    self.uglySide.call(
        'ritual_ZNK19QQuickGraphsScatter16calculatePolarXZEffRfS0_',
        posX, posZ, ctypes.addressof(x), ctypes.addressof(z),
    )
    return x.value, z.value

  @overload(ScatterModel)
  @overload(NoneType)
  def updateSpline(self, model: Optional[ScatterModel]) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::updateSpline(ScatterModel *model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#updateSpline

    Parameters
    ----------

    model : Optional[ScatterModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::updateSpline(ScatterModel *model)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter12updateSplineEPNS_12ScatterModelE',
        self._addressOf(model),
    )

  @overload(ScatterModel)
  @overload(NoneType)
  def createSplineModel(self, model: Optional[ScatterModel]) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::createSplineModel(ScatterModel
    *model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#createSplineModel

    Parameters
    ----------

    model : Optional[ScatterModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::createSplineModel(ScatterModel *model)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter17createSplineModelEPNS_12ScatterMod'
        'elE',
        self._addressOf(model),
    )

  def handleSplineChanged(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::handleSplineChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#handleSplineChanged
    """
    #  void QQuickGraphsScatter::handleSplineChanged()
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter19handleSplineChangedEv',
    )

  @overload(ScatterModel)
  @overload(NoneType)
  def generatePointsForScatterModel(
      self,
      series: Optional[ScatterModel],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsScatter::generatePointsForScatterModel(ScatterModel
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html

    Parameters
    ----------

    series : Optional[ScatterModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::generatePointsForScatterModel(ScatterModel
    #      *series)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter29generatePointsForScatterModelEPNS_'
        '12ScatterModelE',
        self._addressOf(series),
    )

  @overload(ScatterModel)
  @overload(NoneType)
  def updateScatterGraphItemPositions(
      self,
      graphModel: Optional[ScatterModel],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsScatter::updateScatterGraphItemPositions(ScatterModel
    *graphModel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html

    Parameters
    ----------

    graphModel : Optional[ScatterModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::updateScatterGraphItemPositions(ScatterModel
    #      *graphModel)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter31updateScatterGraphItemPositionsEPN'
        'S_12ScatterModelE',
        self._addressOf(graphModel),
    )

  @overload(ScatterModel)
  @overload(NoneType)
  def updateScatterGraphItemVisuals(
      self,
      graphModel: Optional[ScatterModel],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsScatter::updateScatterGraphItemVisuals(ScatterModel
    *graphModel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html

    Parameters
    ----------

    graphModel : Optional[ScatterModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::updateScatterGraphItemVisuals(ScatterModel
    #      *graphModel)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter29updateScatterGraphItemVisualsEPNS_'
        '12ScatterModelE',
        self._addressOf(graphModel),
    )

  def clearSelectionModel(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::clearSelectionModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#clearSelectionModel
    """
    #  void QQuickGraphsScatter::clearSelectionModel()
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter19clearSelectionModelEv',
    )

  def clearAllSelectionInstanced(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::clearAllSelectionInstanced()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html
    """
    #  void QQuickGraphsScatter::clearAllSelectionInstanced()
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter26clearAllSelectionInstancedEv',
    )

  @overload(bool, QObject)
  @overload(bool, NoneType)
  def handleItemLabelVisibleChangedBySender(
      self,
      visible: bool,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsScatter::handleItemLabelVisibleChangedBySender(bool visible,
    QObject *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html

    Parameters
    ----------

    visible : bool
      Passed on as it is.

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickGraphsScatter::handleItemLabelVisibleChangedBySender(bool
    #      visible, QObject *sender)
    ritual = (
        'ritual_ZN19QQuickGraphsScatter37handleItemLabelVisibleChangedBySen'
        'derEbP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsScatter37handleItemLabelVisibleChange'
          'dBySenderEbP7QObject')
    self.uglySide.call(ritual, visible, self._addressOf(sender, 'QObject'))

  @overload(QtGraphs3D.OptimizationHint)
  def optimizationChanged(
      self,
      toOptimization: QtGraphs3D.OptimizationHint,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsScatter::optimizationChanged(QtGraphs3D::OptimizationHint
    toOptimization)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#optimizationChanged

    Parameters
    ----------

    toOptimization : QtGraphs3D.OptimizationHint
      Passed on as its number.
    """
    #  void QQuickGraphsScatter::optimizationChanged(QtGraphs3D::
    #      OptimizationHint toOptimization)
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter19optimizationChangedEN10QtGraphs3D1'
        '6OptimizationHintE',
        toOptimization.value,
    )

  def updateGraph(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::updateGraph()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#updateGraph
    """
    #  void QQuickGraphsScatter::updateGraph()
    ritual = 'ritual_ZN19QQuickGraphsScatter11updateGraphEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickGraphsScatter11updateGraphEv'
    self.uglySide.call(ritual)

  def synchData(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::synchData()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgraphsscatter.html#synchData
    """
    #  void QQuickGraphsScatter::synchData()
    ritual = 'ritual_ZN19QQuickGraphsScatter9synchDataEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickGraphsScatter9synchDataEv'
    self.uglySide.call(ritual)

  @overload(QtGraphs3D.OptimizationHint)
  def handleOptimizationHintChange(
      self,
      hint: QtGraphs3D.OptimizationHint,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsScatter::handleOptimizationHintChange(QtGraphs3D::
    OptimizationHint hint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html

    Parameters
    ----------

    hint : QtGraphs3D.OptimizationHint
      Passed on as its number.
    """
    #  void QQuickGraphsScatter::handleOptimizationHintChange(QtGraphs3D::
    #      OptimizationHint hint)
    ritual = (
        'ritual_ZN19QQuickGraphsScatter28handleOptimizationHintChangeEN10Qt'
        'Graphs3D16OptimizationHintE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsScatter28handleOptimizationHintChange'
          'EN10QtGraphs3D16OptimizationHintE')
    self.uglySide.call(ritual, hint.value)

  @overload(QObject)
  @overload(NoneType)
  def handleSeriesVisibilityChangedBySender(
      self,
      sender: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickGraphsScatter::handleSeriesVisibilityChangedBySender(QObject
    *sender)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      QQuickGraphsScatter::handleSeriesVisibilityChangedBySender(QObject
    #      *sender)
    ritual = (
        'ritual_ZN19QQuickGraphsScatter37handleSeriesVisibilityChangedBySen'
        'derEP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickGraphsScatter37handleSeriesVisibilityChange'
          'dBySenderEP7QObject')
    self.uglySide.call(ritual, self._addressOf(sender, 'QObject'))

  @overload(ScatterModel)
  @overload(NoneType)
  def selectedItemInRange(self, graphModel: Optional[ScatterModel]) -> bool:
    """
    Calls Qt's 'bool QQuickGraphsScatter::selectedItemInRange(const
    ScatterModel *graphModel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#selectedItemInRange

    Parameters
    ----------

    graphModel : Optional[ScatterModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickGraphsScatter::selectedItemInRange(const ScatterModel
    #      *graphModel)
    return self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter19selectedItemInRangeEPKNS_12Scatter'
        'ModelE',
        self._addressOf(graphModel),
    )

  @overload(QScatter3DSeries)
  @overload(NoneType)
  def findGraphModel(
      self,
      series: Optional[QScatter3DSeries],
  ) -> Optional[ScatterModel]:
    """
    Calls Qt's 'ScatterModel
    *QQuickGraphsScatter::findGraphModel(QScatter3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#findGraphModel

    Parameters
    ----------

    series : Optional[QScatter3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[ScatterModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ScatterModel *QQuickGraphsScatter::findGraphModel(QScatter3DSeries
    #      *series)
    address = self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter14findGraphModelEP16QScatter3DSeries',
        self._addressOf(series),
    )
    return QQuickGraphsScatter.ScatterModel._cuteAt(address)

  def cameraRotationChanged(self) -> None:
    """
    Calls Qt's 'void QQuickGraphsScatter::cameraRotationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgraphsscatter.html#cameraRotationChanged
    """
    #  void QQuickGraphsScatter::cameraRotationChanged()
    self.uglySide.call(
        'ritual_ZN19QQuickGraphsScatter21cameraRotationChangedEv',
    )
