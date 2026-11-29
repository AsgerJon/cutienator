"""
PointRenderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/pointrenderer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means PointRenderer to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from ..QtQuick import QQuickItem
from ..QtCanvasPainter import QCanvasPainter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QMetaObject, QPointF
  from ..QtGui import QEventPoint, QHoverEvent
  from . import AxisRenderer, QAbstractSeries, QXYSeries
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  AxisRenderer = WAIT['AxisRenderer']
  QAbstractSeries = WAIT['QtGraphs:QAbstractSeries']
  QCanvasPainter = WAIT['QCanvasPainter']
  QEventPoint = WAIT['QEventPoint']
  QHoverEvent = WAIT['QHoverEvent']
  QXYSeries = WAIT['QtGraphs:QXYSeries']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class PointRenderer(QQuickItem):
  """
  The cute side of Qt's PointRenderer: a plain Python object standing in
  front of one C++ PointRenderer.

  It is built on the cute 'QQuickItem', as Qt's PointRenderer is built on
  Qt's QQuickItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's PointRenderer that has a ritual and that Python can
  call so far, 17 names in all: 'metaObject', 'resetShapePathCount',
  'paintSnapshot', 'synchronizeData', 'updateSeries',
  'seriesAboutToBeRemoved', 'handleHoverMove', 'reverseRenderCoordinates',
  'defaultSize', 'calculateRenderCoordinates', 'hidePointDelegates',
  'onSingleTapped', 'onDoubleTapped', 'onPressedChanged',
  'adjustPressedPointIndexForRemoval', 'adjustPressedPointIndexForInsertion',
  'forgetPressedPoint'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  PointRenderer that Python can read are attributes, 13 in all:
  'm_pointPaintSnapshot', 'm_tempMarker', 'm_graph',
  'm_currentShapePathIndex', 'm_previousDelta', 'm_pressedPointIndex',
  'm_maxVertical', 'm_maxHorizontal', 'm_verticalOffset',
  'm_horizontalOffset', 'm_areaWidth', 'm_areaHeight', 'm_tapHandler'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *PointRenderer::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int PointRenderer::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'PointRenderer::~PointRenderer()': the destructor: Python never
    removes a C++ PointRenderer.
  - Qt's 'void PointRenderer::afterUpdate(QList<QAbstractSeries *>
    &cleanupSeries)': names 'QList<QAbstractSeries *>', which has no cute
    class yet.
  - Qt's 'SeriesStyle PointRenderer::getSeriesStyle(PointGroup *group)':
    names 'PointRenderer::PointGroup', which has no cute class yet.
  - Qt's 'void PointRenderer::updatePointDelegate(QXYSeries *series,
    PointGroup *group, qsizetype pointIndex, qreal x, qreal y)': names
    'PointRenderer::PointGroup', which has no cute class yet.
  - Qt's 'void PointRenderer::destroyGroupMarkers(PointGroup *group,
    qsizetype keepCount)': names 'PointRenderer::PointGroup', which has no
    cute class yet.
  - Qt's 'reads the data member PointGroup * PointRenderer::m_pressedGroup':
    gives 'PointRenderer::PointGroup', which has no cute class yet.

  What has no ritual
  ------------------

  10 of the 36 functions Qt declares: 5 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 3 leans on
  'PointRenderer; 2 not a gap.

  What to expect
  --------------

  - The C++ PointRenderer is created at the first use, not by
    'PointRenderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ PointRenderer.
  - Qt tells when it has removed the C++ PointRenderer. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's PointRenderer that has no cute function yet,
    '__init__', 'afterPolish', 'afterUpdate', 'destroyGroupMarkers',
    'getSeriesStyle', 'handlePolish', 'updateLegendData', 'updateLineSeries',
    'updatePointDelegate', 'updateScatterSeries', 'updateSplineSeries', holds
    a function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside PointRenderer, each a class in here as in
  #  C++.

  class PointPaintData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's PointRenderer::PointPaintData: a plain Python
    object standing in front of one C++ PointRenderer::PointPaintData.

    C++ hands a PointRenderer::PointPaintData around as a copy, so every C++
    PointRenderer::PointPaintData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's PointRenderer::PointPaintData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    PointRenderer::PointPaintData that Python can read are attributes, 4 in
    all: 'painterPath', 'strokeColor', 'lineWidth', 'lineCap'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'PointRenderer::PointPaintData::~PointPaintData()': the
      destructor: Python removes its C++ PointRenderer::PointPaintData by it,
      and has no other use for it.

    What to expect
    --------------

    - The C++ PointRenderer::PointPaintData is created at the first use, not
      by 'PointRenderer::PointPaintData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a PointRenderer::PointPaintData back gives a copy the
      ritual made for Python, in a new cute PointRenderer::PointPaintData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'PointRenderer::PointPaintData'

    #  Qt's '~PointRenderer::PointPaintData()'. Naming it makes this a value
    #  class: Python owns every C++ PointRenderer::PointPaintData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13PointRenderer14PointPaintDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's PointRenderer::PointPaintData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    painterPath = Field()
    strokeColor = Field()
    lineWidth = Field()
    lineCap = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @painterPath.GET
    def _getPainterPath(self) -> QPainterPath:
      """
      Reads Qt's data member 'QPainterPath
      PointRenderer::PointPaintData::painterPath' in place: what it gives
      stands for the member itself, and a change made through it changes this
      PointRenderer::PointPaintData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QPainterPath
      #      PointRenderer::PointPaintData::painterPath
      address = self.uglySide.call(
          'ritual_get_13PointRenderer14PointPaintData11painterPath',
      )
      from ..QtGui import QPainterPath
      return QPainterPath._cuteInside(address, self)

    @strokeColor.GET
    def _getStrokeColor(self) -> QColor:
      """
      Reads Qt's data member 'QColor
      PointRenderer::PointPaintData::strokeColor' in place: what it gives
      stands for the member itself, and a change made through it changes this
      PointRenderer::PointPaintData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QColor
      #      PointRenderer::PointPaintData::strokeColor
      address = self.uglySide.call(
          'ritual_get_13PointRenderer14PointPaintData11strokeColor',
      )
      from ..QtGui import QColor
      return QColor._cuteInside(address, self)

    @lineWidth.GET
    def _getLineWidth(self) -> float:
      """
      Reads Qt's data member 'qreal
      PointRenderer::PointPaintData::lineWidth'.
      """
      #  reads the data member qreal PointRenderer::PointPaintData::lineWidth
      return self.uglySide.call(
          'ritual_get_13PointRenderer14PointPaintData9lineWidth',
      )

    @lineCap.GET
    def _getLineCap(self) -> QCanvasPainter.LineCap:
      """
      Reads Qt's data member 'QCanvasPainter::LineCap
      PointRenderer::PointPaintData::lineCap'.
      """
      #  reads the data member QCanvasPainter::LineCap
      #      PointRenderer::PointPaintData::lineCap
      return QCanvasPainter.LineCap(self.uglySide.call(
          'ritual_get_13PointRenderer14PointPaintData7lineCap',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @painterPath.SET
    def _setPainterPath(self, value: QPainterPath) -> None:
      """
      Writes Qt's data member 'QPainterPath
      PointRenderer::PointPaintData::painterPath'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QPainterPath
      if not isinstance(value, QPainterPath):
        raise TypeException('painterPath', value, QPainterPath)
      #  writes the data member QPainterPath
      #      PointRenderer::PointPaintData::painterPath
      self.uglySide.call(
          'ritual_set_13PointRenderer14PointPaintData11painterPath',
          self._valueOf(value),
      )

    @strokeColor.SET
    def _setStrokeColor(self, value: QColor) -> None:
      """
      Writes Qt's data member 'QColor
      PointRenderer::PointPaintData::strokeColor'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QColor
      if not isinstance(value, QColor):
        raise TypeException('strokeColor', value, QColor)
      #  writes the data member QColor
      #      PointRenderer::PointPaintData::strokeColor
      self.uglySide.call(
          'ritual_set_13PointRenderer14PointPaintData11strokeColor',
          self._valueOf(value),
      )

    @lineWidth.SET
    def _setLineWidth(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      PointRenderer::PointPaintData::lineWidth'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('lineWidth', value, int, float)
      #  writes the data member qreal
      #      PointRenderer::PointPaintData::lineWidth
      self.uglySide.call(
          'ritual_set_13PointRenderer14PointPaintData9lineWidth', value,
      )

    @lineCap.SET
    def _setLineCap(self, value: QCanvasPainter.LineCap) -> None:
      """
      Writes Qt's data member 'QCanvasPainter::LineCap
      PointRenderer::PointPaintData::lineCap'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QCanvasPainter.LineCap):
        raise TypeException('lineCap', value, QCanvasPainter.LineCap)
      #  writes the data member QCanvasPainter::LineCap
      #      PointRenderer::PointPaintData::lineCap
      self.uglySide.call(
          'ritual_set_13PointRenderer14PointPaintData7lineCap', value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PointPaintData:
      """
      Gives a new PointRenderer::PointPaintData made by Qt's copy
      constructor: a C++ PointRenderer::PointPaintData of its own, which
      Python owns, holding what this one holds.
      """
      return PointRenderer.PointPaintData(self)

    def __deepcopy__(self, memo: dict) -> PointPaintData:
      """As '__copy__': C++ copies a PointRenderer::PointPaintData whole."""
      return PointRenderer.PointPaintData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'PointRenderer::PointPaintData::PointPaintData()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/pointrenderer-pointpaintdata.html#PointPaintData
      """
      #  PointRenderer::PointPaintData::PointPaintData()
      self._noteCreation(PointRenderer.PointPaintData, lambda: Rituals.call(
          'ritual_ZN13PointRenderer14PointPaintDataC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: PointRenderer.PointPaintData) -> None:
      """
      Notes what was given, for Qt's
      'PointRenderer::PointPaintData::PointPaintData(const
      PointRenderer::PointPaintData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/pointrenderer-pointpaintdata.html#PointPaintData

      Parameters
      ----------

      other : PointRenderer.PointPaintData
        Passed on as a value: Qt reads the C++ PointRenderer::PointPaintData,
        which stays Python's own.
      """
      #  PointRenderer::PointPaintData::PointPaintData(const
      #      PointRenderer::PointPaintData &other)
      self._noteCreation(PointRenderer.PointPaintData, lambda: Rituals.call(
          'ritual_ZN13PointRenderer14PointPaintDataC1ERKS0_',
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

  #  Qt's 'QList<PointRenderer::PointPaintData>': the list of
  #  PointRenderer::PointPaintData, which 'QList[PointPaintData]' gives. It
  #  is made here, so that there is one as soon as there can be a
  #  PointRenderer::PointPaintData.
  QList.createKind(
      PointPaintData, 'value',
      make='ritual_list_make_PointRenderer__PointPaintData',
      add='ritual_list_add_PointRenderer__PointPaintData',
      size='ritual_list_size_PointRenderer__PointPaintData',
      at='ritual_list_at_PointRenderer__PointPaintData',
      drop='ritual_list_drop_PointRenderer__PointPaintData',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QList[PointPaintData], QCanvasPainter)
  @overload(QList[PointPaintData], NoneType)
  def paintSnapshot(
      snapshot: QList[PointPaintData],
      p: Optional[QCanvasPainter],
  ) -> None:
    """
    Calls Qt's 'void PointRenderer::paintSnapshot(const PaintSnapshot
    &snapshot, QCanvasPainter *p)'.

    Qt's own words: https://doc.qt.io/qt-6/pointrenderer.html#paintSnapshot

    Parameters
    ----------

    snapshot : QList[PointPaintData]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    p : Optional[QCanvasPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void PointRenderer::paintSnapshot(const PaintSnapshot &snapshot,
    #      QCanvasPainter *p)
    Rituals.call(
        'ritual_ZN13PointRenderer13paintSnapshotERK5QListINS_14PointPaintDa'
        'taEEP14QCanvasPainter',
        CuteMixin._valueOf(snapshot), CuteMixin._addressOf(p),
    )

  @overload()
  def paintSnapshot(self) -> QList[PointPaintData]:
    """
    Calls Qt's 'QList<PointPaintData> PointRenderer::paintSnapshot() const'.

    Qt's own words: https://doc.qt.io/qt-6/pointrenderer.html#paintSnapshot

    Returns
    -------

    QList[PointPaintData]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<PointPaintData> PointRenderer::paintSnapshot() const
    address = self.uglySide.call(
        'ritual_ZNK13PointRenderer13paintSnapshotEv',
    )
    return QList[PointRenderer.PointPaintData]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'PointRenderer'

  #  A C++ PointRenderer Python makes is of a C++ class of ours, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_PointRenderer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's PointRenderer, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_pointPaintSnapshot = Field()
  m_tempMarker = Field()
  m_graph = Field()
  m_currentShapePathIndex = Field()
  m_previousDelta = Field()
  m_pressedPointIndex = Field()
  m_maxVertical = Field()
  m_maxHorizontal = Field()
  m_verticalOffset = Field()
  m_horizontalOffset = Field()
  m_areaWidth = Field()
  m_areaHeight = Field()
  m_tapHandler = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pointPaintSnapshot.GET
  def _getM_pointPaintSnapshot(self) -> QList[PointPaintData]:
    """
    Reads Qt's data member 'PointRenderer::PaintSnapshot
    PointRenderer::m_pointPaintSnapshot' in place: what it gives stands for
    the member itself, and a change made through it changes this
    PointRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member PaintSnapshot
    #      PointRenderer::m_pointPaintSnapshot
    address = self.uglySide.call(
        'ritual_get_13PointRenderer20m_pointPaintSnapshot',
    )
    return QList[PointRenderer.PointPaintData]._cuteInside(address, self)

  @m_tempMarker.GET
  def _getM_tempMarker(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent * PointRenderer::m_tempMarker'.
    """
    #  reads the data member QQmlComponent * PointRenderer::m_tempMarker
    address = self.uglySide.call('ritual_get_13PointRenderer12m_tempMarker')
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @m_graph.GET
  def _getM_graph(self) -> Optional[QGraphsView]:
    """
    Reads Qt's data member 'QGraphsView * PointRenderer::m_graph'.
    """
    #  reads the data member QGraphsView * PointRenderer::m_graph
    address = self.uglySide.call('ritual_get_13PointRenderer7m_graph')
    from . import QGraphsView
    return QGraphsView._cuteAt(address)

  @m_currentShapePathIndex.GET
  def _getM_currentShapePathIndex(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    PointRenderer::m_currentShapePathIndex'.
    """
    #  reads the data member qsizetype PointRenderer::m_currentShapePathIndex
    return self.uglySide.call(
        'ritual_get_13PointRenderer23m_currentShapePathIndex',
    )

  @m_previousDelta.GET
  def _getM_previousDelta(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint PointRenderer::m_previousDelta' in place:
    what it gives stands for the member itself, and a change made through it
    changes this PointRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QPoint PointRenderer::m_previousDelta
    address = self.uglySide.call(
        'ritual_get_13PointRenderer15m_previousDelta',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_pressedPointIndex.GET
  def _getM_pressedPointIndex(self) -> int:
    """
    Reads Qt's data member 'qsizetype PointRenderer::m_pressedPointIndex'.
    """
    #  reads the data member qsizetype PointRenderer::m_pressedPointIndex
    return self.uglySide.call(
        'ritual_get_13PointRenderer19m_pressedPointIndex',
    )

  @m_maxVertical.GET
  def _getM_maxVertical(self) -> float:
    """
    Reads Qt's data member 'qreal PointRenderer::m_maxVertical'.
    """
    #  reads the data member qreal PointRenderer::m_maxVertical
    return self.uglySide.call('ritual_get_13PointRenderer13m_maxVertical')

  @m_maxHorizontal.GET
  def _getM_maxHorizontal(self) -> float:
    """
    Reads Qt's data member 'qreal PointRenderer::m_maxHorizontal'.
    """
    #  reads the data member qreal PointRenderer::m_maxHorizontal
    return self.uglySide.call('ritual_get_13PointRenderer15m_maxHorizontal')

  @m_verticalOffset.GET
  def _getM_verticalOffset(self) -> float:
    """
    Reads Qt's data member 'qreal PointRenderer::m_verticalOffset'.
    """
    #  reads the data member qreal PointRenderer::m_verticalOffset
    return self.uglySide.call('ritual_get_13PointRenderer16m_verticalOffset')

  @m_horizontalOffset.GET
  def _getM_horizontalOffset(self) -> float:
    """
    Reads Qt's data member 'qreal PointRenderer::m_horizontalOffset'.
    """
    #  reads the data member qreal PointRenderer::m_horizontalOffset
    return self.uglySide.call(
        'ritual_get_13PointRenderer18m_horizontalOffset',
    )

  @m_areaWidth.GET
  def _getM_areaWidth(self) -> float:
    """
    Reads Qt's data member 'qreal PointRenderer::m_areaWidth'.
    """
    #  reads the data member qreal PointRenderer::m_areaWidth
    return self.uglySide.call('ritual_get_13PointRenderer11m_areaWidth')

  @m_areaHeight.GET
  def _getM_areaHeight(self) -> float:
    """
    Reads Qt's data member 'qreal PointRenderer::m_areaHeight'.
    """
    #  reads the data member qreal PointRenderer::m_areaHeight
    return self.uglySide.call('ritual_get_13PointRenderer12m_areaHeight')

  @m_tapHandler.GET
  def _getM_tapHandler(self) -> Optional[QQuickTapHandler]:
    """
    Reads Qt's data member 'QQuickTapHandler * PointRenderer::m_tapHandler'.
    """
    #  reads the data member QQuickTapHandler * PointRenderer::m_tapHandler
    address = self.uglySide.call('ritual_get_13PointRenderer12m_tapHandler')
    from ..QtQuick import QQuickTapHandler
    return QQuickTapHandler._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *PointRenderer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/pointrenderer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *PointRenderer::metaObject() const
    address = self.uglySide.call('ritual_ZNK13PointRenderer10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pointPaintSnapshot.SET
  def _setM_pointPaintSnapshot(self, value: QList[PointPaintData]) -> None:
    """
    Writes Qt's data member 'PointRenderer::PaintSnapshot
    PointRenderer::m_pointPaintSnapshot'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[PointRenderer.PointPaintData](value)
    if not isinstance(value, QList[PointRenderer.PointPaintData]):
      raise TypeException(
          'm_pointPaintSnapshot', value, QList[PointRenderer.PointPaintData])
    #  writes the data member PaintSnapshot
    #      PointRenderer::m_pointPaintSnapshot
    self.uglySide.call(
        'ritual_set_13PointRenderer20m_pointPaintSnapshot',
        self._valueOf(value),
    )

  @m_tempMarker.SET
  def _setM_tempMarker(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent * PointRenderer::m_tempMarker'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlComponent
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException('m_tempMarker', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent * PointRenderer::m_tempMarker
    self.uglySide.call(
        'ritual_set_13PointRenderer12m_tempMarker', self._addressOf(value),
    )

  @m_graph.SET
  def _setM_graph(self, value: QGraphsView) -> None:
    """
    Writes Qt's data member 'QGraphsView * PointRenderer::m_graph'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QGraphsView
    if not isinstance(value, (QGraphsView, NoneType)):
      raise TypeException('m_graph', value, QGraphsView, NoneType)
    #  writes the data member QGraphsView * PointRenderer::m_graph
    self.uglySide.call(
        'ritual_set_13PointRenderer7m_graph', self._addressOf(value),
    )

  @m_currentShapePathIndex.SET
  def _setM_currentShapePathIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    PointRenderer::m_currentShapePathIndex'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currentShapePathIndex', value, int)
    #  writes the data member qsizetype
    #      PointRenderer::m_currentShapePathIndex
    self.uglySide.call(
        'ritual_set_13PointRenderer23m_currentShapePathIndex', value,
    )

  @m_previousDelta.SET
  def _setM_previousDelta(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint PointRenderer::m_previousDelta'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_previousDelta', value, QPoint)
    #  writes the data member QPoint PointRenderer::m_previousDelta
    self.uglySide.call(
        'ritual_set_13PointRenderer15m_previousDelta', self._valueOf(value),
    )

  @m_pressedPointIndex.SET
  def _setM_pressedPointIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype PointRenderer::m_pressedPointIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_pressedPointIndex', value, int)
    #  writes the data member qsizetype PointRenderer::m_pressedPointIndex
    self.uglySide.call(
        'ritual_set_13PointRenderer19m_pressedPointIndex', value,
    )

  @m_maxVertical.SET
  def _setM_maxVertical(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal PointRenderer::m_maxVertical'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxVertical', value, int, float)
    #  writes the data member qreal PointRenderer::m_maxVertical
    self.uglySide.call('ritual_set_13PointRenderer13m_maxVertical', value)

  @m_maxHorizontal.SET
  def _setM_maxHorizontal(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal PointRenderer::m_maxHorizontal'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxHorizontal', value, int, float)
    #  writes the data member qreal PointRenderer::m_maxHorizontal
    self.uglySide.call('ritual_set_13PointRenderer15m_maxHorizontal', value)

  @m_verticalOffset.SET
  def _setM_verticalOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal PointRenderer::m_verticalOffset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_verticalOffset', value, int, float)
    #  writes the data member qreal PointRenderer::m_verticalOffset
    self.uglySide.call('ritual_set_13PointRenderer16m_verticalOffset', value)

  @m_horizontalOffset.SET
  def _setM_horizontalOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal PointRenderer::m_horizontalOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_horizontalOffset', value, int, float)
    #  writes the data member qreal PointRenderer::m_horizontalOffset
    self.uglySide.call(
        'ritual_set_13PointRenderer18m_horizontalOffset', value,
    )

  @m_areaWidth.SET
  def _setM_areaWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal PointRenderer::m_areaWidth'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_areaWidth', value, int, float)
    #  writes the data member qreal PointRenderer::m_areaWidth
    self.uglySide.call('ritual_set_13PointRenderer11m_areaWidth', value)

  @m_areaHeight.SET
  def _setM_areaHeight(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal PointRenderer::m_areaHeight'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_areaHeight', value, int, float)
    #  writes the data member qreal PointRenderer::m_areaHeight
    self.uglySide.call('ritual_set_13PointRenderer12m_areaHeight', value)

  @m_tapHandler.SET
  def _setM_tapHandler(self, value: QQuickTapHandler) -> None:
    """
    Writes Qt's data member 'QQuickTapHandler * PointRenderer::m_tapHandler'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickTapHandler
    if not isinstance(value, (QQuickTapHandler, NoneType)):
      raise TypeException('m_tapHandler', value, QQuickTapHandler, NoneType)
    #  writes the data member QQuickTapHandler * PointRenderer::m_tapHandler
    self.uglySide.call(
        'ritual_set_13PointRenderer12m_tapHandler', self._addressOf(value),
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
    Qt's 'PointRenderer::PointRenderer(QGraphsView *graph, bool
    clipPlotArea)': leans on 'PointRenderer::qt_metacall(QMetaObject::Call,
    int, void**)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'PointRenderer.__init__' has no cute function yet. Qt's "
        "'PointRenderer::PointRenderer(QGraphsView *graph, bool "
        "clipPlotArea)': leans on "
        "'PointRenderer::qt_metacall(QMetaObject::Call, int, void**)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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

  def resetShapePathCount(self) -> None:
    """
    Calls Qt's 'void PointRenderer::resetShapePathCount()'.

    Qt's own words:
    https://doc.qt.io/qt-6/pointrenderer.html#resetShapePathCount
    """
    #  void PointRenderer::resetShapePathCount()
    self.uglySide.call('ritual_ZN13PointRenderer19resetShapePathCountEv')

  def synchronizeData(self) -> None:
    """
    Calls Qt's 'void PointRenderer::synchronizeData()'.

    Qt's own words: https://doc.qt.io/qt-6/pointrenderer.html#synchronizeData
    """
    #  void PointRenderer::synchronizeData()
    self.uglySide.call('ritual_ZN13PointRenderer15synchronizeDataEv')

  @overload(QXYSeries)
  @overload(NoneType)
  def updateSeries(self, series: Optional[QXYSeries]) -> None:
    """
    Calls Qt's 'void PointRenderer::updateSeries(QXYSeries *series)'.

    Qt's own words: https://doc.qt.io/qt-6/pointrenderer.html#updateSeries

    Parameters
    ----------

    series : Optional[QXYSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void PointRenderer::updateSeries(QXYSeries *series)
    self.uglySide.call(
        'ritual_ZN13PointRenderer12updateSeriesEP9QXYSeries',
        self._addressOf(series),
    )

  @overload(QAbstractSeries)
  @overload(NoneType)
  def seriesAboutToBeRemoved(
      self,
      series: Optional[QAbstractSeries],
  ) -> None:
    """
    Calls Qt's 'void PointRenderer::seriesAboutToBeRemoved(QAbstractSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/pointrenderer.html#seriesAboutToBeRemoved

    Parameters
    ----------

    series : Optional[QAbstractSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void PointRenderer::seriesAboutToBeRemoved(QAbstractSeries *series)
    self.uglySide.call(
        'ritual_ZN13PointRenderer22seriesAboutToBeRemovedEP15QAbstractSerie'
        's',
        self._addressOf(series),
    )

  @overload(QHoverEvent)
  @overload(NoneType)
  def handleHoverMove(self, event: Optional[QHoverEvent]) -> bool:
    """
    Calls Qt's 'bool PointRenderer::handleHoverMove(QHoverEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/pointrenderer.html#handleHoverMove

    Parameters
    ----------

    event : Optional[QHoverEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool PointRenderer::handleHoverMove(QHoverEvent *event)
    return self.uglySide.call(
        'ritual_ZN13PointRenderer15handleHoverMoveEP11QHoverEvent',
        self._addressOf(event),
    )

  @overload(QAbstractSeries, float, float)
  @overload(NoneType, float, float)
  def reverseRenderCoordinates(
      self,
      series: Optional[QAbstractSeries],
      x: float,
      y: float,
  ) -> QPointF:
    """
    Calls Qt's 'QPointF
    PointRenderer::reverseRenderCoordinates(QAbstractSeries *series, qreal x,
    qreal y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/pointrenderer.html#reverseRenderCoordinates

    Parameters
    ----------

    series : Optional[QAbstractSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF PointRenderer::reverseRenderCoordinates(QAbstractSeries
    #      *series, qreal x, qreal y)
    address = self.uglySide.call(
        'ritual_ZN13PointRenderer24reverseRenderCoordinatesEP15QAbstractSer'
        'iesdd',
        self._addressOf(series), x, y,
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @overload(AxisRenderer, QAbstractSeries, float, float)
  @overload(AxisRenderer, NoneType, float, float)
  @overload(NoneType, QAbstractSeries, float, float)
  @overload(NoneType, NoneType, float, float)
  def reverseRenderCoordinates(
      self,
      axisRenderer: Optional[AxisRenderer],
      series: Optional[QAbstractSeries],
      renderX: float,
      renderY: float,
  ) -> Tuple[float, float]:
    """
    Calls Qt's 'void PointRenderer::reverseRenderCoordinates(AxisRenderer
    *axisRenderer, QAbstractSeries *series, qreal renderX, qreal renderY,
    qreal *origX, qreal *origY)'.

    Qt's own words:
    https://doc.qt.io/qt-6/pointrenderer.html#reverseRenderCoordinates

    Parameters
    ----------

    axisRenderer : Optional[AxisRenderer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    series : Optional[QAbstractSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    renderX : float
      Passed on as it is.

    renderY : float
      Passed on as it is.

    Returns
    -------

    Tuple[float, float]
      What Qt left in 'origX' and 'origY', in that order.
    """
    #  void PointRenderer::reverseRenderCoordinates(AxisRenderer
    #      *axisRenderer, QAbstractSeries *series, qreal renderX, qreal
    #      renderY, qreal *origX, qreal *origY)
    origX = ctypes.c_double()
    origY = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN13PointRenderer24reverseRenderCoordinatesEP12AxisRenderer'
        'P15QAbstractSeriesddPdS4_',
        self._addressOf(axisRenderer), self._addressOf(series), renderX,
        renderY, ctypes.addressof(origX), ctypes.addressof(origY),
    )
    return origX.value, origY.value

  @overload()
  @overload(QXYSeries)
  @overload(NoneType)
  def defaultSize(self, series: Optional[QXYSeries] = None) -> float:
    """
    Calls Qt's 'qreal PointRenderer::defaultSize(QXYSeries *series)'.

    Qt's own words: https://doc.qt.io/qt-6/pointrenderer.html#defaultSize

    Parameters
    ----------

    series : Optional[QXYSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  qreal PointRenderer::defaultSize(QXYSeries *series)
    return self.uglySide.call(
        'ritual_ZN13PointRenderer11defaultSizeEP9QXYSeries',
        self._addressOf(series),
    )

  @overload(AxisRenderer, QAbstractSeries, float, float)
  @overload(AxisRenderer, NoneType, float, float)
  @overload(NoneType, QAbstractSeries, float, float)
  @overload(NoneType, NoneType, float, float)
  def calculateRenderCoordinates(
      self,
      axisRenderer: Optional[AxisRenderer],
      series: Optional[QAbstractSeries],
      origX: float,
      origY: float,
  ) -> Tuple[float, float]:
    """
    Calls Qt's 'void PointRenderer::calculateRenderCoordinates(AxisRenderer
    *axisRenderer, QAbstractSeries *series, qreal origX, qreal origY, qreal
    *renderX, qreal *renderY)'.

    Qt's own words:
    https://doc.qt.io/qt-6/pointrenderer.html#calculateRenderCoordinates

    Parameters
    ----------

    axisRenderer : Optional[AxisRenderer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    series : Optional[QAbstractSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    origX : float
      Passed on as it is.

    origY : float
      Passed on as it is.

    Returns
    -------

    Tuple[float, float]
      What Qt left in 'renderX' and 'renderY', in that order.
    """
    #  void PointRenderer::calculateRenderCoordinates(AxisRenderer
    #      *axisRenderer, QAbstractSeries *series, qreal origX, qreal origY,
    #      qreal *renderX, qreal *renderY)
    renderX = ctypes.c_double()
    renderY = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN13PointRenderer26calculateRenderCoordinatesEP12AxisRender'
        'erP15QAbstractSeriesddPdS4_',
        self._addressOf(axisRenderer), self._addressOf(series), origX, origY,
        ctypes.addressof(renderX), ctypes.addressof(renderY),
    )
    return renderX.value, renderY.value

  @overload(QXYSeries)
  @overload(NoneType)
  def hidePointDelegates(self, series: Optional[QXYSeries]) -> None:
    """
    Calls Qt's 'void PointRenderer::hidePointDelegates(QXYSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/pointrenderer.html#hidePointDelegates

    Parameters
    ----------

    series : Optional[QXYSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void PointRenderer::hidePointDelegates(QXYSeries *series)
    self.uglySide.call(
        'ritual_ZN13PointRenderer18hidePointDelegatesEP9QXYSeries',
        self._addressOf(series),
    )

  @overload(QEventPoint, Qt.MouseButton)
  def onSingleTapped(
      self,
      eventPoint: QEventPoint,
      button: Qt.MouseButton,
  ) -> None:
    """
    Calls Qt's 'void PointRenderer::onSingleTapped(QEventPoint eventPoint,
    Qt::MouseButton button)'.

    Qt's own words: https://doc.qt.io/qt-6/pointrenderer.html#onSingleTapped

    Parameters
    ----------

    eventPoint : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.

    button : Qt.MouseButton
      Passed on as its number.
    """
    #  void PointRenderer::onSingleTapped(QEventPoint eventPoint,
    #      Qt::MouseButton button)
    self.uglySide.call(
        'ritual_ZN13PointRenderer14onSingleTappedE11QEventPointN2Qt11MouseB'
        'uttonE',
        self._valueOf(eventPoint), button.value,
    )

  @overload(QEventPoint, Qt.MouseButton)
  def onDoubleTapped(
      self,
      eventPoint: QEventPoint,
      button: Qt.MouseButton,
  ) -> None:
    """
    Calls Qt's 'void PointRenderer::onDoubleTapped(QEventPoint eventPoint,
    Qt::MouseButton button)'.

    Qt's own words: https://doc.qt.io/qt-6/pointrenderer.html#onDoubleTapped

    Parameters
    ----------

    eventPoint : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.

    button : Qt.MouseButton
      Passed on as its number.
    """
    #  void PointRenderer::onDoubleTapped(QEventPoint eventPoint,
    #      Qt::MouseButton button)
    self.uglySide.call(
        'ritual_ZN13PointRenderer14onDoubleTappedE11QEventPointN2Qt11MouseB'
        'uttonE',
        self._valueOf(eventPoint), button.value,
    )

  def onPressedChanged(self) -> None:
    """
    Calls Qt's 'void PointRenderer::onPressedChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/pointrenderer.html#onPressedChanged
    """
    #  void PointRenderer::onPressedChanged()
    self.uglySide.call('ritual_ZN13PointRenderer16onPressedChangedEv')

  @overload(QXYSeries, int, int)
  @overload(NoneType, int, int)
  def adjustPressedPointIndexForRemoval(
      self,
      series: Optional[QXYSeries],
      removedIndex: int,
      removedCount: int,
  ) -> None:
    """
    Calls Qt's 'void
    PointRenderer::adjustPressedPointIndexForRemoval(QXYSeries *series,
    qsizetype removedIndex, qsizetype removedCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/pointrenderer.html

    Parameters
    ----------

    series : Optional[QXYSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    removedIndex : int
      Passed on as it is.

    removedCount : int
      Passed on as it is.
    """
    #  void PointRenderer::adjustPressedPointIndexForRemoval(QXYSeries
    #      *series, qsizetype removedIndex, qsizetype removedCount)
    self.uglySide.call(
        'ritual_ZN13PointRenderer33adjustPressedPointIndexForRemovalEP9QXYS'
        'eriesxx',
        self._addressOf(series), removedIndex, removedCount,
    )

  @overload(QXYSeries, int, int)
  @overload(NoneType, int, int)
  def adjustPressedPointIndexForInsertion(
      self,
      series: Optional[QXYSeries],
      insertedIndex: int,
      insertedCount: int,
  ) -> None:
    """
    Calls Qt's 'void
    PointRenderer::adjustPressedPointIndexForInsertion(QXYSeries *series,
    qsizetype insertedIndex, qsizetype insertedCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/pointrenderer.html

    Parameters
    ----------

    series : Optional[QXYSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    insertedIndex : int
      Passed on as it is.

    insertedCount : int
      Passed on as it is.
    """
    #  void PointRenderer::adjustPressedPointIndexForInsertion(QXYSeries
    #      *series, qsizetype insertedIndex, qsizetype insertedCount)
    self.uglySide.call(
        'ritual_ZN13PointRenderer35adjustPressedPointIndexForInsertionEP9QX'
        'YSeriesxx',
        self._addressOf(series), insertedIndex, insertedCount,
    )

  @overload(QXYSeries)
  @overload(NoneType)
  def forgetPressedPoint(self, series: Optional[QXYSeries]) -> None:
    """
    Calls Qt's 'void PointRenderer::forgetPressedPoint(QXYSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/pointrenderer.html#forgetPressedPoint

    Parameters
    ----------

    series : Optional[QXYSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void PointRenderer::forgetPressedPoint(QXYSeries *series)
    self.uglySide.call(
        'ritual_ZN13PointRenderer18forgetPressedPointEP9QXYSeries',
        self._addressOf(series),
    )

  @staticmethod
  def afterPolish(*__, **_) -> Never:
    """
    Qt's 'void PointRenderer::afterPolish(QList<QAbstractSeries *>
    &cleanupSeries)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'QGraphs2DPointRendererAfterPolish'.
    """
    raise NotImplementedError(
        "'PointRenderer.afterPolish' has no cute function yet. Qt's 'void "
        "PointRenderer::afterPolish(QList<QAbstractSeries *> "
        "&cleanupSeries)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'QGraphs2DPointRendererAfterPolish'.")

  @staticmethod
  def afterUpdate(*__, **_) -> Never:
    """
    Qt's 'void PointRenderer::afterUpdate(QList<QAbstractSeries *>
    &cleanupSeries)': names 'QList<QAbstractSeries *>', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'PointRenderer.afterUpdate' has no cute function yet. Qt's 'void "
        "PointRenderer::afterUpdate(QList<QAbstractSeries *> "
        "&cleanupSeries)': names 'QList<QAbstractSeries *>', which has no "
        "cute class yet.")

  @staticmethod
  def destroyGroupMarkers(*__, **_) -> Never:
    """
    Qt's 'void PointRenderer::destroyGroupMarkers(PointGroup *group,
    qsizetype keepCount)': names 'PointRenderer::PointGroup', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'PointRenderer.destroyGroupMarkers' has no cute function yet. Qt's "
        "'void PointRenderer::destroyGroupMarkers(PointGroup *group, "
        "qsizetype keepCount)': names 'PointRenderer::PointGroup', which "
        "has no cute class yet.")

  @staticmethod
  def getSeriesStyle(*__, **_) -> Never:
    """
    Qt's 'SeriesStyle PointRenderer::getSeriesStyle(PointGroup *group)':
    names 'PointRenderer::PointGroup', which has no cute class yet.
    """
    raise NotImplementedError(
        "'PointRenderer.getSeriesStyle' has no cute function yet. Qt's "
        "'SeriesStyle PointRenderer::getSeriesStyle(PointGroup *group)': "
        "names 'PointRenderer::PointGroup', which has no cute class yet.")

  @staticmethod
  def handlePolish(*__, **_) -> Never:
    """
    Qt's 'void PointRenderer::handlePolish(QXYSeries *series)': leans on
    'PointRenderer::updateLegendData(QXYSeries*, QLegendData&)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'PointRenderer.handlePolish' has no cute function yet. Qt's 'void "
        "PointRenderer::handlePolish(QXYSeries *series)': leans on "
        "'PointRenderer::updateLegendData(QXYSeries*, QLegendData&)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def updateLegendData(*__, **_) -> Never:
    """
    Qt's 'void PointRenderer::updateLegendData(QXYSeries *series, QLegendData
    &legendData)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: member access into
    incomplete type 'QXYSeriesPrivate'.
    """
    raise NotImplementedError(
        "'PointRenderer.updateLegendData' has no cute function yet. Qt's "
        "'void PointRenderer::updateLegendData(QXYSeries *series, "
        "QLegendData &legendData)': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: "
        "member access into incomplete type 'QXYSeriesPrivate'.")

  @staticmethod
  def updateLineSeries(*__, **_) -> Never:
    """
    Qt's 'void PointRenderer::updateLineSeries(QLineSeries *line, QLegendData
    &legendData)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'QGraphs2DPointRendererUpdateLineSeries_entry'.
    """
    raise NotImplementedError(
        "'PointRenderer.updateLineSeries' has no cute function yet. Qt's "
        "'void PointRenderer::updateLineSeries(QLineSeries *line, "
        "QLegendData &legendData)': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier "
        "'QGraphs2DPointRendererUpdateLineSeries_entry'.")

  @staticmethod
  def updatePointDelegate(*__, **_) -> Never:
    """
    Qt's 'void PointRenderer::updatePointDelegate(QXYSeries *series,
    PointGroup *group, qsizetype pointIndex, qreal x, qreal y)': names
    'PointRenderer::PointGroup', which has no cute class yet.
    """
    raise NotImplementedError(
        "'PointRenderer.updatePointDelegate' has no cute function yet. Qt's "
        "'void PointRenderer::updatePointDelegate(QXYSeries *series, "
        "PointGroup *group, qsizetype pointIndex, qreal x, qreal y)': names "
        "'PointRenderer::PointGroup', which has no cute class yet.")

  @staticmethod
  def updateScatterSeries(*__, **_) -> Never:
    """
    Qt's 'void PointRenderer::updateScatterSeries(QScatterSeries *scatter,
    QLegendData &legendData)': Qt's library has no name for it, and its code
    in Qt's source does not compile apart from its file: use of undeclared
    identifier 'QGraphs2DPointRendererUpdateScatterSeries_entry'.
    """
    raise NotImplementedError(
        "'PointRenderer.updateScatterSeries' has no cute function yet. Qt's "
        "'void PointRenderer::updateScatterSeries(QScatterSeries *scatter, "
        "QLegendData &legendData)': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier "
        "'QGraphs2DPointRendererUpdateScatterSeries_entry'.")

  @staticmethod
  def updateSplineSeries(*__, **_) -> Never:
    """
    Qt's 'void PointRenderer::updateSplineSeries(QSplineSeries *spline,
    QLegendData &legendData)': Qt's library has no name for it, and its code
    in Qt's source does not compile apart from its file: use of undeclared
    identifier 'QGraphs2DPointRendererUpdateSplineSeries_entry'.
    """
    raise NotImplementedError(
        "'PointRenderer.updateSplineSeries' has no cute function yet. Qt's "
        "'void PointRenderer::updateSplineSeries(QSplineSeries *spline, "
        "QLegendData &legendData)': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier "
        "'QGraphs2DPointRendererUpdateSplineSeries_entry'.")
