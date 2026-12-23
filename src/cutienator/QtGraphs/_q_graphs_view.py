"""
QGraphsView binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QGraphsView in
#  'QtGraphs/private/qgraphsview_p.h', a header ClassGenerator writes no
#  class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject, Qt
from ..QtQuick import QQuickItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from ..QtCore import QPointF, QRectF
  from ..QtGui import QColor
  from ..QtQml import QQmlComponent, QQmlListProperty
  from . import QAbstractAxis, QAbstractSeries, QCustomSeries, QGraphsTheme
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QAbstractAxis = WAIT['QtGraphs:QAbstractAxis']
  QAbstractSeries = WAIT['QtGraphs:QAbstractSeries']
  QColor = WAIT['QColor']
  QCustomSeries = WAIT['QCustomSeries']
  QGraphsTheme = WAIT['QGraphsTheme']
  QPointF = WAIT['QPointF']
  QQmlComponent = WAIT['QQmlComponent']

#  The class of None, for a signature that takes None in the place of an
#  object.
NoneType = type(None)


class QGraphsView(QQuickItem):
  """
  The cute side of Qt's QGraphsView: the graph itself, what QML calls a
  'GraphsView'. It draws its series, the lines, the bars or the points, along
  its two axes and in the colors of its theme.

    graph = window.findChild(QObject, 'graph')
    line = QLineSeries()
    for x, y in ((0, 1), (1, 3), (2, 2)):
      line.append(x, y)
    graph.addSeries(line)

  It is built on the cute 'QQuickItem', as Qt's QGraphsView is built on Qt's
  QQuickItem, and has everything that class has.

  An eldritch class: a program cannot make one by its name. Qt hands them
  out, by its public 'QAbstractSeries.graph()', and QML makes them:

    engine = QQmlApplicationEngine()
    engine.loadData(b'''
      import QtQuick
      import QtGraphs
      Window {
        visible: true; width: 400; height: 300
        GraphsView {
          objectName: 'graph'
          anchors.fill: parent
          axisX: ValueAxis { max: 2 }
          axisY: ValueAxis { max: 4 }
        }
      }
    ''')
    window = engine.rootObjects()[0]

  Qt's own words on what QML has of it:
  https://doc.qt.io/qt-6/qml-qtgraphs-graphsview.html

  What exists
  -----------

  Of the functions Qt's QGraphsView offers: those for its series,
  'addSeries', 'insertSeries', 'removeSeries', 'hasSeries', 'getSeriesList'
  and 'seriesList'; those that turn a place into a value and back,
  'getDataPointCoordinates', 'mapX' and 'mapY'; the getter and the setter of
  each of its 25 properties a program sets, and 'plotArea'; its 29 signals;
  and the enumerating classes 'ZoomStyle' and 'PanStyle'.

  What is left out, and why
  -------------------------

  - 'addAxis' and 'removeAxis': Qt's own steps inside of 'setAxisX' and
    'setAxisY', of the graph and of a series.
  - 'graphSeriesCount' and 'setGraphSeriesCount', 'updatePlotArea' and
    'updateAxisAreas', 'customRenderer', and the functions whose names begin
    with 'create' and 'remove...Painter': they are for what draws the
    series, a part of Qt a program never meets.
  - The four static functions 'appendSeriesFunc', 'countSeriesFunc',
    'atSeriesFunc' and 'clearSeriesFunc': what 'seriesList()' runs.

  What to expect
  --------------

  - A change is drawn with the next frame.
  - A graph draws a line, bars or points along both axes; a QPieSeries needs
    none. Where 'zoomStyle', 'panStyle' or 'zoomAreaEnabled' lets the mouse
    change what is shown, a graph with one axis alone ends the program as
    the mouse is used, in QML too: Qt reads both without looking.
  - A series, an axis, a theme or a component that is removed while the
    graph has it is taken out of the graph as it goes.
  - A QPieSeries loses its slices as it leaves its graph, or as the graph
    goes: Qt removes them. See 'removeSeries'.
  - Qt removes a graph together with the item it is in. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  #  The enumerating classes Qt writes inside QGraphsView. 'NULL' is what Qt
  #  names 'None', which Python has for itself.

  class ZoomStyle(CuteNum, scoped=True):
    """
    The enum 'QGraphsView::ZoomStyle' of Qt, with the 2 names Qt gives in it.
    C++ keeps these names inside the enum, so the class that holds the enum
    does not have them. 'NULL': no zooming; 'Center': toward the middle.
    """

    NULL = Kee[int](0)
    Center = Kee[int](1)

  class PanStyle(CuteNum, scoped=True):
    """
    The enum 'QGraphsView::PanStyle' of Qt, with the 2 names Qt gives in it.
    C++ keeps these names inside the enum, so the class that holds the enum
    does not have them. 'NULL': a drag moves nothing; 'Drag': it does.
    """

    NULL = Kee[int](0)
    Drag = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphsView'
  #  The signals Qt declares in QGraphsView, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = (
      'themeChanged', 'marginTopChanged', 'marginBottomChanged',
      'marginLeftChanged', 'marginRightChanged', 'clipPlotAreaChanged',
      'plotAreaChanged', 'hoverEnter', 'hoverExit', 'hover',
      'axisXSmoothingChanged', 'axisYSmoothingChanged',
      'gridSmoothingChanged', 'shadowVisibleChanged', 'shadowColorChanged',
      'shadowBarWidthChanged', 'shadowXOffsetChanged',
      'shadowYOffsetChanged', 'shadowSmoothingChanged', 'axisXChanged',
      'axisYChanged', 'orientationChanged', 'zoomStyleChanged',
      'panStyleChanged', 'zoomAreaEnabledChanged', 'zoomAreaDelegateChanged',
      'zoomSensitivityChanged', 'useCanvasPainterChanged',
      'dynamicLabelMarginsChanged',
  )

  #  A program may use a QGraphsView and may not make one by its name: QML
  #  makes them, and Qt reads what QML gives it without looking. So calling
  #  the class raises 'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getSeriesList(self) -> QList[QObject]:
    """
    Calls Qt's 'QList<QObject *> QGraphsView::getSeriesList() const': the
    series of the graph. Where one has another 'zValue()' than the others,
    the list is in the order they are drawn in, from the next drawing on.

    Returns
    -------

    QList[QObject]
      A new cute list around the copy Qt gave back, which Python
      owns: changing it changes nothing in the graph. Each series
      is of its own class, as QLineSeries.
    """
    #  QList<QObject *> QGraphsView::getSeriesList() const
    address = self.uglySide.call('ritual_cute_graphs_view_get_series_list')
    return QList[QObject]._cuteOwning(address)

  def seriesList(self) -> QQmlListProperty:
    """
    Calls Qt's 'QQmlListProperty<QObject> QGraphsView::seriesList()': the
    same series, as the list QML has. A program adds and removes a series by
    'addSeries' and 'removeSeries': what is put in by 'append' of this list
    stays in memory until Qt removes it, also once the graph is gone.

    Returns
    -------

    QQmlListProperty
      A new cute QQmlListProperty of QObject around the copy Qt gave
      back, which Python owns. It holds this graph. Its 'append'
      takes a QAbstractSeries alone, and raises 'TypeException' for
      anything else. Qt offers no 'replace' here.
    """
    #  QQmlListProperty<QObject> QGraphsView::seriesList()
    from ..QtQml import QQmlListProperty
    address = self.uglySide.call('ritual_cute_graphs_view_series_list')
    return QQmlListProperty._cuteListOf(
        address, self, QObject, 'QtGraphs',
        'ritual_cute_graphs_view_drop_series_list', self._guardSeries)

  @overload(QObject)
  def hasSeries(self, series: QObject) -> bool:
    """
    Calls Qt's 'bool QGraphsView::hasSeries(QObject *series)': whether the
    series is in this graph.

    Parameters
    ----------

    series : QObject
      Passed on as the address of its C++ object, which Qt compares
      and does not keep.
    """
    #  bool QGraphsView::hasSeries(QObject *series)
    return self.uglySide.call(
        'ritual_cute_graphs_view_has_series', self._lentAddressOf(series))

  @overload(QAbstractSeries, float, float)
  def getDataPointCoordinates(
      self,
      series: QAbstractSeries,
      x: float,
      y: float,
  ) -> QPointF:
    """
    Calls Qt's 'QPointF QGraphsView::getDataPointCoordinates(QAbstractSeries
    *series, qreal x, qreal y)': the values at a place of the 'plotArea()',
    which 'QLineSeries.dataPointCoordinatesAt' asks here. It is what
    'position' of the signal 'hover' is turned into 'value' by.

    Parameters
    ----------

    series : QAbstractSeries
      The series whose axes are asked. Passed on as the address of
      its C++ object, which Qt does not keep.

    x : float
      How far from the left side of the 'plotArea()'.

    y : float
      How far from its upper side.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns
      it. Both numbers are 0 where the graph never had a line, a
      spline or a scatter series.

    Raises
    ------

    RuntimeError
      The graph never had an axis: Qt asks the axes without looking
      whether there is one, which ended the program.
    """
    self._refuseNoAxes()
    #  QPointF QGraphsView::getDataPointCoordinates(QAbstractSeries *series,
    #      qreal x, qreal y)
    from ..QtCore import QPointF
    address = self.uglySide.call(
        'ritual_cute_graphs_view_get_data_point_coordinates',
        self._lentAddressOf(series), x, y,
    )
    return QPointF._cuteOwning(address)

  @overload(QCustomSeries, float)
  def mapX(self, series: QCustomSeries, x: float) -> float:
    """
    Calls Qt's 'qreal QGraphsView::mapX(QCustomSeries *series, qreal x)':
    where a value is drawn, counted from the left side of the 'plotArea()',
    as the graph was drawn last. 'QCustomSeries.mapX' asks here.

    Parameters
    ----------

    series : QCustomSeries
      The series whose axes are asked, one of this graph. Passed on as
      the address of its C++ object, which Qt does not keep.

    x : float
      The x value.

    Raises
    ------

    ValueError
      The series is not in this graph.

    RuntimeError
      The graph never had an axis. Qt looks at neither, which ended the
      program.
    """
    self._refuseForeign(series)
    self._refuseNoAxes()
    #  qreal QGraphsView::mapX(QCustomSeries *series, qreal x)
    return self.uglySide.call(
        'ritual_cute_graphs_view_map_x', self._lentAddressOf(series), x)

  @overload(QCustomSeries, float)
  def mapY(self, series: QCustomSeries, y: float) -> float:
    """
    Calls Qt's 'qreal QGraphsView::mapY(QCustomSeries *series, qreal y)':
    where a value is drawn, counted from the upper side of the 'plotArea()',
    as the graph was drawn last. 'QCustomSeries.mapY' asks here.

    Parameters
    ----------

    series : QCustomSeries
      The series whose axes are asked, one of this graph. Passed on as
      the address of its C++ object, which Qt does not keep.

    y : float
      The y value.

    Raises
    ------

    ValueError
      The series is not in this graph.

    RuntimeError
      The graph never had an axis. Qt looks at neither, which ended the
      program.
    """
    self._refuseForeign(series)
    self._refuseNoAxes()
    #  qreal QGraphsView::mapY(QCustomSeries *series, qreal y)
    return self.uglySide.call(
        'ritual_cute_graphs_view_map_y', self._lentAddressOf(series), y)

  def theme(self) -> Optional[QGraphsTheme]:
    """
    Calls Qt's 'QGraphsTheme *QGraphsView::theme() const': the colors and the
    fonts the graph is drawn with.

    Returns
    -------

    Optional[QGraphsTheme]
      The cute object standing for what Qt gave back: the theme that was
      set, or the one every graph has of its own. That one goes with the
      graph: its 'deleteLater' raises 'RuntimeError'. None while QML is
      still making the graph.
    """
    from . import QGraphsTheme
    #  QGraphsTheme *QGraphsView::theme() const
    address = self.uglySide.call('ritual_cute_graphs_view_theme')
    theme = QGraphsTheme._cuteAt(address)
    own = self.uglySide.call('ritual_cute_graphs_view_own_theme')
    if theme is not None and address == own:
      #  Qt goes back to it whenever another theme is taken out.
      theme.__removed_with__ = 'its QGraphsView'
    return theme

  def axisX(self) -> Optional[QAbstractAxis]:
    """
    Calls Qt's 'QAbstractAxis *QGraphsView::axisX() const': the axis the x
    values of the series are read by, where a series has none of its own.

    Returns
    -------

    Optional[QAbstractAxis]
      The cute object standing for what Qt gave back, of its own class,
      as QValueAxis. None where none is set.
    """
    from . import QAbstractAxis
    #  QAbstractAxis *QGraphsView::axisX() const
    address = self.uglySide.call('ritual_cute_graphs_view_axis_x')
    return QAbstractAxis._cuteAt(address)

  def axisY(self) -> Optional[QAbstractAxis]:
    """
    Calls Qt's 'QAbstractAxis *QGraphsView::axisY() const': the axis the y
    values of the series are read by, where a series has none of its own.

    Returns
    -------

    Optional[QAbstractAxis]
      The cute object standing for what Qt gave back, of its own class,
      as QValueAxis. None where none is set.
    """
    from . import QAbstractAxis
    #  QAbstractAxis *QGraphsView::axisY() const
    address = self.uglySide.call('ritual_cute_graphs_view_axis_y')
    return QAbstractAxis._cuteAt(address)

  def plotArea(self) -> QRectF:
    """
    Calls Qt's 'QRectF QGraphsView::plotArea() const': the part of the graph
    the series are drawn in, which is what the margins and the axes leave.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    from ..QtCore import QRectF
    #  QRectF QGraphsView::plotArea() const
    address = self.uglySide.call('ritual_cute_graphs_view_plot_area')
    return QRectF._cuteOwning(address)

  def marginTop(self) -> float:
    """
    Calls Qt's 'qreal QGraphsView::marginTop() const': the room left free
    above what is drawn, 20 at first.
    """
    #  qreal QGraphsView::marginTop() const
    return self.uglySide.call('ritual_cute_graphs_view_margin_top')

  def marginBottom(self) -> float:
    """
    Calls Qt's 'qreal QGraphsView::marginBottom() const': the room left free
    below what is drawn, 20 at first.
    """
    #  qreal QGraphsView::marginBottom() const
    return self.uglySide.call('ritual_cute_graphs_view_margin_bottom')

  def marginLeft(self) -> float:
    """
    Calls Qt's 'qreal QGraphsView::marginLeft() const': the room left free on
    the left of what is drawn, 20 at first.
    """
    #  qreal QGraphsView::marginLeft() const
    return self.uglySide.call('ritual_cute_graphs_view_margin_left')

  def marginRight(self) -> float:
    """
    Calls Qt's 'qreal QGraphsView::marginRight() const': the room left free
    on the right of what is drawn, 20 at first.
    """
    #  qreal QGraphsView::marginRight() const
    return self.uglySide.call('ritual_cute_graphs_view_margin_right')

  def clipPlotArea(self) -> bool:
    """
    Calls Qt's 'bool QGraphsView::clipPlotArea() const': whether what reaches
    out of the 'plotArea' is cut off there, as it is at first.
    """
    #  bool QGraphsView::clipPlotArea() const
    return self.uglySide.call('ritual_cute_graphs_view_clip_plot_area')

  def axisXSmoothing(self) -> float:
    """
    Calls Qt's 'qreal QGraphsView::axisXSmoothing() const': how smooth the
    line of the axis along the x values is drawn, 1 at first.
    """
    #  qreal QGraphsView::axisXSmoothing() const
    return self.uglySide.call('ritual_cute_graphs_view_axis_x_smoothing')

  def axisYSmoothing(self) -> float:
    """
    Calls Qt's 'qreal QGraphsView::axisYSmoothing() const': how smooth the
    line of the axis along the y values is drawn, 1 at first.
    """
    #  qreal QGraphsView::axisYSmoothing() const
    return self.uglySide.call('ritual_cute_graphs_view_axis_y_smoothing')

  def gridSmoothing(self) -> float:
    """
    Calls Qt's 'qreal QGraphsView::gridSmoothing() const': how smooth the
    lines of the grid are drawn, 1 at first.
    """
    #  qreal QGraphsView::gridSmoothing() const
    return self.uglySide.call('ritual_cute_graphs_view_grid_smoothing')

  def isShadowVisible(self) -> bool:
    """
    Calls Qt's 'bool QGraphsView::isShadowVisible() const': whether the lines
    of the grid have a shadow, as they have none at first.
    """
    #  bool QGraphsView::isShadowVisible() const
    return self.uglySide.call('ritual_cute_graphs_view_shadow_visible')

  def shadowBarWidth(self) -> float:
    """
    Calls Qt's 'qreal QGraphsView::shadowBarWidth() const': how wide the
    shadow of the grid is, 2 at first.
    """
    #  qreal QGraphsView::shadowBarWidth() const
    return self.uglySide.call('ritual_cute_graphs_view_shadow_bar_width')

  def shadowXOffset(self) -> float:
    """
    Calls Qt's 'qreal QGraphsView::shadowXOffset() const': how far to the
    right the shadow of the grid is, 0 at first.
    """
    #  qreal QGraphsView::shadowXOffset() const
    return self.uglySide.call('ritual_cute_graphs_view_shadow_x_offset')

  def shadowYOffset(self) -> float:
    """
    Calls Qt's 'qreal QGraphsView::shadowYOffset() const': how far down the
    shadow of the grid is, 0 at first.
    """
    #  qreal QGraphsView::shadowYOffset() const
    return self.uglySide.call('ritual_cute_graphs_view_shadow_y_offset')

  def shadowSmoothing(self) -> float:
    """
    Calls Qt's 'qreal QGraphsView::shadowSmoothing() const': how smooth the
    shadow of the grid is drawn, 4 at first.
    """
    #  qreal QGraphsView::shadowSmoothing() const
    return self.uglySide.call('ritual_cute_graphs_view_shadow_smoothing')

  def zoomAreaEnabled(self) -> bool:
    """
    Calls Qt's 'bool QGraphsView::zoomAreaEnabled() const': whether a drag of
    the mouse draws a box, and its end has the axes show what is inside of
    that box, as it does not at first.
    """
    #  bool QGraphsView::zoomAreaEnabled() const
    return self.uglySide.call('ritual_cute_graphs_view_zoom_area_enabled')

  def zoomSensitivity(self) -> float:
    """
    Calls Qt's 'qreal QGraphsView::zoomSensitivity() const': how much one
    step of the wheel changes the zoom, 0.05 at first.
    """
    #  qreal QGraphsView::zoomSensitivity() const
    return self.uglySide.call('ritual_cute_graphs_view_zoom_sensitivity')

  def useCanvasPainter(self) -> bool:
    """
    Calls Qt's 'bool QGraphsView::useCanvasPainter() const': whether the
    series are drawn by Qt's canvas painter. Where Qt was built without it,
    as on Arch Linux, this is False and setting it does nothing.
    """
    #  bool QGraphsView::useCanvasPainter() const
    return self.uglySide.call('ritual_cute_graphs_view_use_canvas_painter')

  def dynamicLabelMargins(self) -> bool:
    """
    Calls Qt's 'bool QGraphsView::dynamicLabelMargins() const': whether a
    label wider than its room gets more room, as it does not at first.
    """
    #  bool QGraphsView::dynamicLabelMargins() const
    return self.uglySide.call(
        'ritual_cute_graphs_view_dynamic_label_margins')

  def shadowColor(self) -> QColor:
    """
    Calls Qt's 'QColor QGraphsView::shadowColor() const': the color of the
    shadow of the grid, black at first.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    from ..QtGui import QColor
    #  QColor QGraphsView::shadowColor() const
    address = self.uglySide.call('ritual_cute_graphs_view_shadow_color')
    return QColor._cuteOwning(address)

  def orientation(self) -> Qt.Orientation:
    """
    Calls Qt's 'Qt::Orientation QGraphsView::orientation() const': whether
    the bars stand, as they do at first, or lie.

    Returns
    -------

    Qt.Orientation
      The member standing for the number Qt gave back.
    """
    #  Qt::Orientation QGraphsView::orientation() const
    number = self.uglySide.call('ritual_cute_graphs_view_orientation')
    return Qt.Orientation(number)

  def zoomStyle(self) -> QGraphsView.ZoomStyle:
    """
    Calls Qt's 'QGraphsView::ZoomStyle QGraphsView::zoomStyle() const':
    whether the wheel of the mouse zooms, as it does not at first.

    Returns
    -------

    QGraphsView.ZoomStyle
      The member standing for the number Qt gave back.
    """
    #  QGraphsView::ZoomStyle QGraphsView::zoomStyle() const
    number = self.uglySide.call('ritual_cute_graphs_view_zoom_style')
    return QGraphsView.ZoomStyle(number)

  def panStyle(self) -> QGraphsView.PanStyle:
    """
    Calls Qt's 'QGraphsView::PanStyle QGraphsView::panStyle() const': whether
    a drag moves what is shown, as it does not at first.

    Returns
    -------

    QGraphsView.PanStyle
      The member standing for the number Qt gave back.
    """
    #  QGraphsView::PanStyle QGraphsView::panStyle() const
    number = self.uglySide.call('ritual_cute_graphs_view_pan_style')
    return QGraphsView.PanStyle(number)

  def zoomAreaDelegate(self) -> Optional[QQmlComponent]:
    """
    Calls Qt's 'QQmlComponent *QGraphsView::zoomAreaDelegate() const': what
    the box of 'setZoomAreaEnabled' is made by.

    Returns
    -------

    Optional[QQmlComponent]
      The cute object standing for what Qt gave back. None where none is
      set: the box is one of Qt's own then.
    """
    from ..QtQml import QQmlComponent
    #  QQmlComponent *QGraphsView::zoomAreaDelegate() const
    address = self.uglySide.call(
        'ritual_cute_graphs_view_zoom_area_delegate')
    return QQmlComponent._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QAbstractSeries)
  def addSeries(self, series: QAbstractSeries) -> None:
    """
    Calls Qt's 'void QGraphsView::addSeries(QObject *series)': has the graph
    draw a series. One that is in this graph already gets to the end of
    'getSeriesList()', and one of another graph is taken out of that one
    first: Qt leaves it there, and that graph would go on reading it once it
    is gone.

    Parameters
    ----------

    series : QAbstractSeries
      Passed on as the address of its C++ object. The graph does not
      become its parent. One that Python made and nothing else holds
      is kept until it is removed from the graph or the graph is
      gone.

    Raises
    ------

    ValueError
      The series is a QPieSeries in another graph, which would lose
      its slices on the way; see 'removeSeries'.
    """
    self._takeOver(series)
    #  void QGraphsView::addSeries(QObject *series)
    self.uglySide.call(
        'ritual_ZN11QGraphsView9addSeriesEP7QObject',
        self._addressOf(series))

  @overload(int, QAbstractSeries)
  def insertSeries(self, index: int, series: QAbstractSeries) -> None:
    """
    Calls Qt's 'void QGraphsView::insertSeries(qsizetype index, QObject
    *series)': as 'addSeries', at a place of 'getSeriesList()'.

    Parameters
    ----------

    index : int
      From 0 to the number of series in the graph, which is the end.

    series : QAbstractSeries
      As in 'addSeries'.

    Raises
    ------

    IndexError
      There is no such place. Qt does not look, which ended the
      program.

    ValueError
      As in 'addSeries'.
    """
    count = len(QGraphsView.getSeriesList(self))
    if not 0 <= index <= count:
      infoSpec = """A series is inserted at a place from 0 to %d, the
      number of series in the graph, and not at %d."""
      info = infoSpec % (count, index)
      raise IndexError(' '.join(info.split()))
    self._takeOver(series)
    #  void QGraphsView::insertSeries(qsizetype index, QObject *series)
    self.uglySide.call(
        'ritual_ZN11QGraphsView12insertSeriesExP7QObject',
        index, self._addressOf(series),
    )

  @overload(QAbstractSeries)
  def removeSeries(self, series: QAbstractSeries) -> None:
    """
    Calls Qt's 'void QGraphsView::removeSeries(QObject *series)': takes a
    series out of the graph, which draws it no more. The series stays as it
    is, and may be added again. One that Python made goes as the program lets
    go of it.

    A QPieSeries alone is empty from there on: Qt removes the slices of a pie
    that leaves its graph, and left the pie with them, so that the next use
    of it ended the program. It may be filled again. 'setVisible(False)'
    hides a pie and keeps its slices.

    A function connected to 'clicked' of a QAreaSeries does not take that
    same series out: Qt goes on with it after the click, which ends the
    program, as it does in QML. 'deleteLater()' of the series may be called
    there.

    Parameters
    ----------

    series : QAbstractSeries
      Passed on as the address of its C++ object.

    Raises
    ------

    ValueError
      The series is in another graph, which alone can take it out: Qt
      would have it forget that graph, and that graph would go on
      reading it once it is gone.
    """
    if QAbstractSeries.graph(series) is not None:
      self._refuseForeign(series)
    #  void QGraphsView::removeSeries(QObject *series)
    self.uglySide.call(
        'ritual_ZN11QGraphsView12removeSeriesEP7QObject',
        self._addressOf(series))

  @overload(int)
  def removeSeries(self, index: int) -> None:
    """
    Does what Qt's 'void QGraphsView::removeSeries(qsizetype index)' does, by
    the function above: takes the series at a place of 'getSeriesList()' out
    of the graph. Where there is none at the place nothing happens, as in Qt.

    Parameters
    ----------

    index : int
      The place, 0 for the first one.
    """
    #  void QGraphsView::removeSeries(qsizetype index)
    listed = QGraphsView.getSeriesList(self)
    if 0 <= index < len(listed):
      QGraphsView.removeSeries(self, listed[index])

  @overload(QGraphsTheme)
  @overload(NoneType)
  def setTheme(self, value: Optional[QGraphsTheme]) -> None:
    """
    Calls Qt's 'void QGraphsView::setTheme(QGraphsTheme *value)': has the
    graph drawn with the colors and the fonts of a theme. The signal
    'themeChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : Optional[QGraphsTheme]
      Passed on as the address of its C++ object. One that Python made and
      nothing else holds is kept until another is set or the graph is gone.
      None has the graph use the theme of its own again, and so does a theme
      that is removed while it is set.
    """
    #  void QGraphsView::setTheme(QGraphsTheme *value)
    self.uglySide.call(
        'ritual_ZN11QGraphsView8setThemeEP12QGraphsTheme',
        self._addressOf(value),
    )

  @overload(QAbstractAxis)
  @overload(NoneType)
  def setAxisX(self, value: Optional[QAbstractAxis]) -> None:
    """
    Calls Qt's 'void QGraphsView::setAxisX(QAbstractAxis *value)': sets the
    axis the x values of the series are read by. One that is neither at the
    bottom nor at the top gets to the bottom. The signal 'axisXChanged' is
    sent where it is another one than before.

    Parameters
    ----------

    value : Optional[QAbstractAxis]
      Passed on as the address of its C++ object. One that Python made and
      nothing else holds is kept until another is set or the graph is gone.
      An axis is in one graph alone: Qt warns where it is in two. None is
      passed on as no object, and the graph has none then, as it has where
      the axis is removed while it is set.
    """
    #  void QGraphsView::setAxisX(QAbstractAxis *value)
    self.uglySide.call(
        'ritual_ZN11QGraphsView8setAxisXEP13QAbstractAxis',
        self._addressOf(value),
    )

  @overload(QAbstractAxis)
  @overload(NoneType)
  def setAxisY(self, value: Optional[QAbstractAxis]) -> None:
    """
    Calls Qt's 'void QGraphsView::setAxisY(QAbstractAxis *value)': sets the
    axis the y values of the series are read by. One that is neither at the
    left nor at the right gets to the left. The signal 'axisYChanged' is sent
    where it is another one than before.

    Parameters
    ----------

    value : Optional[QAbstractAxis]
      Passed on as the address of its C++ object. One that Python made and
      nothing else holds is kept until another is set or the graph is gone.
      An axis is in one graph alone: Qt warns where it is in two. None is
      passed on as no object, and the graph has none then, as it has where
      the axis is removed while it is set.
    """
    #  void QGraphsView::setAxisY(QAbstractAxis *value)
    self.uglySide.call(
        'ritual_ZN11QGraphsView8setAxisYEP13QAbstractAxis',
        self._addressOf(value),
    )

  @overload(float)
  def setMarginTop(self, value: float) -> None:
    """
    Calls Qt's 'void QGraphsView::setMarginTop(qreal value)'. The signal
    'marginTopChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : float
      The room left free above what is drawn, 20 at first.
    """
    #  void QGraphsView::setMarginTop(qreal value)
    self.uglySide.call(
        'ritual_cute_graphs_view_set_margin_top', value)

  @overload(float)
  def setMarginBottom(self, value: float) -> None:
    """
    Calls Qt's 'void QGraphsView::setMarginBottom(qreal value)'. The signal
    'marginBottomChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : float
      The room left free below what is drawn, 20 at first.
    """
    #  void QGraphsView::setMarginBottom(qreal value)
    self.uglySide.call(
        'ritual_cute_graphs_view_set_margin_bottom', value)

  @overload(float)
  def setMarginLeft(self, value: float) -> None:
    """
    Calls Qt's 'void QGraphsView::setMarginLeft(qreal value)'. The signal
    'marginLeftChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : float
      The room left free on the left of what is drawn, 20 at first.
    """
    #  void QGraphsView::setMarginLeft(qreal value)
    self.uglySide.call(
        'ritual_cute_graphs_view_set_margin_left', value)

  @overload(float)
  def setMarginRight(self, value: float) -> None:
    """
    Calls Qt's 'void QGraphsView::setMarginRight(qreal value)'. The signal
    'marginRightChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : float
      The room left free on the right of what is drawn, 20 at first.
    """
    #  void QGraphsView::setMarginRight(qreal value)
    self.uglySide.call(
        'ritual_cute_graphs_view_set_margin_right', value)

  @overload(bool)
  def setClipPlotArea(self, value: bool) -> None:
    """
    Calls Qt's 'void QGraphsView::setClipPlotArea(bool value)'. The signal
    'clipPlotAreaChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : bool
      Whether what reaches out of the 'plotArea' is cut off there, as it is
      at first.
    """
    #  void QGraphsView::setClipPlotArea(bool value)
    self.uglySide.call(
        'ritual_cute_graphs_view_set_clip_plot_area', value)

  @overload(float)
  def setAxisXSmoothing(self, value: float) -> None:
    """
    Calls Qt's 'void QGraphsView::setAxisXSmoothing(qreal value)'. The signal
    'axisXSmoothingChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : float
      How smooth the line of the axis along the x values is drawn, 1 at
      first.
    """
    #  void QGraphsView::setAxisXSmoothing(qreal value)
    self.uglySide.call(
        'ritual_cute_graphs_view_set_axis_x_smoothing', value)

  @overload(float)
  def setAxisYSmoothing(self, value: float) -> None:
    """
    Calls Qt's 'void QGraphsView::setAxisYSmoothing(qreal value)'. The signal
    'axisYSmoothingChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : float
      How smooth the line of the axis along the y values is drawn, 1 at
      first.
    """
    #  void QGraphsView::setAxisYSmoothing(qreal value)
    self.uglySide.call(
        'ritual_cute_graphs_view_set_axis_y_smoothing', value)

  @overload(float)
  def setGridSmoothing(self, value: float) -> None:
    """
    Calls Qt's 'void QGraphsView::setGridSmoothing(qreal value)'. The signal
    'gridSmoothingChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : float
      How smooth the lines of the grid are drawn, 1 at first.
    """
    #  void QGraphsView::setGridSmoothing(qreal value)
    self.uglySide.call(
        'ritual_cute_graphs_view_set_grid_smoothing', value)

  @overload(bool)
  def setShadowVisible(self, value: bool) -> None:
    """
    Calls Qt's 'void QGraphsView::setShadowVisible(bool value)'. The signal
    'shadowVisibleChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : bool
      Whether the lines of the grid have a shadow, as they have none at
      first.
    """
    #  void QGraphsView::setShadowVisible(bool value)
    self.uglySide.call(
        'ritual_cute_graphs_view_set_shadow_visible', value)

  @overload(float)
  def setShadowBarWidth(self, value: float) -> None:
    """
    Calls Qt's 'void QGraphsView::setShadowBarWidth(qreal value)'. The signal
    'shadowBarWidthChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : float
      How wide the shadow of the grid is, 2 at first.
    """
    #  void QGraphsView::setShadowBarWidth(qreal value)
    self.uglySide.call(
        'ritual_cute_graphs_view_set_shadow_bar_width', value)

  @overload(float)
  def setShadowXOffset(self, value: float) -> None:
    """
    Calls Qt's 'void QGraphsView::setShadowXOffset(qreal value)'. The signal
    'shadowXOffsetChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : float
      How far to the right the shadow of the grid is, 0 at first.
    """
    #  void QGraphsView::setShadowXOffset(qreal value)
    self.uglySide.call(
        'ritual_cute_graphs_view_set_shadow_x_offset', value)

  @overload(float)
  def setShadowYOffset(self, value: float) -> None:
    """
    Calls Qt's 'void QGraphsView::setShadowYOffset(qreal value)'. The signal
    'shadowYOffsetChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : float
      How far down the shadow of the grid is, 0 at first.
    """
    #  void QGraphsView::setShadowYOffset(qreal value)
    self.uglySide.call(
        'ritual_cute_graphs_view_set_shadow_y_offset', value)

  @overload(float)
  def setShadowSmoothing(self, value: float) -> None:
    """
    Calls Qt's 'void QGraphsView::setShadowSmoothing(qreal value)'. The
    signal 'shadowSmoothingChanged' is sent where it is another one than
    before.

    Parameters
    ----------

    value : float
      How smooth the shadow of the grid is drawn, 4 at first.
    """
    #  void QGraphsView::setShadowSmoothing(qreal value)
    self.uglySide.call(
        'ritual_cute_graphs_view_set_shadow_smoothing', value)

  @overload(bool)
  def setZoomAreaEnabled(self, value: bool) -> None:
    """
    Calls Qt's 'void QGraphsView::setZoomAreaEnabled(bool value)'. The signal
    'zoomAreaEnabledChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : bool
      Whether a drag of the mouse draws a box, and its end has the axes show
      what is inside of that box, as it does not at first.
    """
    #  void QGraphsView::setZoomAreaEnabled(bool value)
    self.uglySide.call(
        'ritual_cute_graphs_view_set_zoom_area_enabled', value)

  @overload(float)
  def setZoomSensitivity(self, value: float) -> None:
    """
    Calls Qt's 'void QGraphsView::setZoomSensitivity(qreal value)'. The
    signal 'zoomSensitivityChanged' is sent where it is another one than
    before.

    Parameters
    ----------

    value : float
      How much one step of the wheel changes the zoom, 0.05 at first.
    """
    #  void QGraphsView::setZoomSensitivity(qreal value)
    self.uglySide.call(
        'ritual_cute_graphs_view_set_zoom_sensitivity', value)

  @overload(bool)
  def setUseCanvasPainter(self, value: bool) -> None:
    """
    Calls Qt's 'void QGraphsView::setUseCanvasPainter(bool value)'. The
    signal 'useCanvasPainterChanged' is sent where it is another one than
    before.

    Parameters
    ----------

    value : bool
      Whether the series are drawn by Qt's canvas painter. Where Qt was built
      without it, as on Arch Linux, this is False and setting it does
      nothing.
    """
    #  void QGraphsView::setUseCanvasPainter(bool value)
    self.uglySide.call(
        'ritual_cute_graphs_view_set_use_canvas_painter', value)

  @overload(bool)
  def setDynamicLabelMargins(self, value: bool) -> None:
    """
    Calls Qt's 'void QGraphsView::setDynamicLabelMargins(bool value)'. The
    signal 'dynamicLabelMarginsChanged' is sent where it is another one than
    before.

    Parameters
    ----------

    value : bool
      Whether a label wider than its room gets more room, as it does not at
      first.
    """
    #  void QGraphsView::setDynamicLabelMargins(bool value)
    self.uglySide.call(
        'ritual_cute_graphs_view_set_dynamic_label_margins', value)

  @overload(QColor)
  def setShadowColor(self, value: QColor) -> None:
    """
    Calls Qt's 'void QGraphsView::setShadowColor(QColor value)'. The signal
    'shadowColorChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QGraphsView::setShadowColor(QColor value)
    self.uglySide.call(
        'ritual_cute_graphs_view_set_shadow_color', self._valueOf(value))

  @overload(Qt.Orientation)
  def setOrientation(self, value: Qt.Orientation) -> None:
    """
    Calls Qt's 'void QGraphsView::setOrientation(Qt::Orientation value)': has
    the bars of a QBarSeries stand, or lie with the two axes changing places.
    The signal 'orientationChanged' is sent where it is another one than
    before.

    Parameters
    ----------

    value : Qt.Orientation
      Passed on as its number.
    """
    #  void QGraphsView::setOrientation(Qt::Orientation value)
    self.uglySide.call(
        'ritual_cute_graphs_view_set_orientation', value.value)

  @overload(ZoomStyle)
  def setZoomStyle(self, value: QGraphsView.ZoomStyle) -> None:
    """
    Calls Qt's 'void QGraphsView::setZoomStyle(QGraphsView::ZoomStyle
    value)': has the wheel of the mouse, and two fingers, zoom or not. The
    signal 'zoomStyleChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : QGraphsView.ZoomStyle
      Passed on as its number.
    """
    #  void QGraphsView::setZoomStyle(QGraphsView::ZoomStyle value)
    self.uglySide.call(
        'ritual_cute_graphs_view_set_zoom_style', value.value)

  @overload(PanStyle)
  def setPanStyle(self, value: QGraphsView.PanStyle) -> None:
    """
    Calls Qt's 'void QGraphsView::setPanStyle(QGraphsView::PanStyle value)':
    has a drag of the mouse move what is shown or not. The signal
    'panStyleChanged' is sent where it is another one than before.

    Parameters
    ----------

    value : QGraphsView.PanStyle
      Passed on as its number.
    """
    #  void QGraphsView::setPanStyle(QGraphsView::PanStyle value)
    self.uglySide.call(
        'ritual_cute_graphs_view_set_pan_style', value.value)

  @overload(QQmlComponent)
  @overload(NoneType)
  def setZoomAreaDelegate(self, value: Optional[QQmlComponent]) -> None:
    """
    Calls Qt's 'void QGraphsView::setZoomAreaDelegate(QQmlComponent *value)':
    has the box of 'setZoomAreaEnabled' made by a component of QML. The
    signal 'zoomAreaDelegateChanged' is sent where it is another one than
    before.

    Parameters
    ----------

    value : Optional[QQmlComponent]
      Passed on as the address of its C++ object. The graph makes the box of
      it at once, and one more is made and removed before, to see what it
      makes. None is passed on as no object: the box stays the one made last.

    Raises
    ------

    ValueError
      The component makes no QQuickItem: it is not 'Ready', misses a
      property it requires, or makes another object. Qt does not look,
      which ended the program.
    """
    if value is not None and not Rituals.callFrom(
        'QtGraphs', 'ritual_cute_graphs_view_makes_item',
        self._lentAddressOf(value)):
      infoSpec = """The box of a QGraphsView is made by a component that is
      'Ready' and makes a QQuickItem, and this one does not: %s"""
      told = value.errorString().strip()
      info = infoSpec % (told or 'it tells no error')
      raise ValueError(' '.join(info.split()))
    #  void QGraphsView::setZoomAreaDelegate(QQmlComponent *value)
    self.uglySide.call(
        'ritual_ZN11QGraphsView19setZoomAreaDelegateEP13QQmlComponent',
        self._addressOf(value),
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _takeOver(self, series: QAbstractSeries) -> None:
    """
    Has a series about to be put into this graph finished, see
    'QSplineSeries._finishSeries', and takes it out of the graph it is in. Qt
    leaves it in both and tells it of the last alone, so that as the series
    goes the first goes on reading it.
    """
    series._finishSeries()
    from . import QPieSeries
    other = QAbstractSeries.graph(series)
    if other is None or other is self:
      return
    if series._askVirtual('type') == QPieSeries.SeriesType.Pie:
      infoSpec = """The QPieSeries is in another graph, and Qt removes the
      slices of a pie that leaves its graph: 'removeSeries' of that graph
      takes it out, and it is filled again."""
      raise ValueError(' '.join(infoSpec.split()))
    other.removeSeries(series)

  def _refuseForeign(self, series: QAbstractSeries) -> None:
    """Raises 'ValueError' for a series that is not in this graph."""
    if QAbstractSeries.graph(series) is not self:
      infoSpec = """The %s is not in this graph: a graph is asked about its
      own series. 'series.graph()' gives the one it is in."""
      info = infoSpec % type(series).__name__
      raise ValueError(' '.join(info.split()))

  def _refuseNoAxes(self) -> None:
    """
    Raises 'RuntimeError' where the graph never had an axis: what Qt asks for
    the values of a place is made with the first one, and Qt does not look
    whether it is there.
    """
    if not self.uglySide.call('ritual_cute_graphs_view_has_axes'):
      infoSpec = """The graph has no axis, so no place in it stands for a
      value: 'setAxisX' and 'setAxisY' give it both."""
      raise RuntimeError(' '.join(infoSpec.split()))

  def _guardSeries(self, name: str, value: Any) -> None:
    """
    What is done before Qt's 'append' or 'clear' changes the list
    'seriesList' gives; see 'QQmlListProperty._cuteListOf'.

    Raises
    ------

    TypeException
      'name' is 'append' and 'value' is no QAbstractSeries: Qt does
      nothing then, without a word.
    """
    if name == 'append':
      from . import QAbstractSeries
      if not isinstance(value, QAbstractSeries):
        raise TypeException('value', value, QAbstractSeries)
      #  Puts it in, and Qt leaves it where it is then.
      QGraphsView.addSeries(self, value)
    elif name == 'clear':
      #  One by one, so that Python lets go of each.
      for series in QGraphsView.getSeriesList(self):
        QGraphsView.removeSeries(self, series)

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

  def themeChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::themeChanged()': the signal sent as another
    theme is set.
    """
    #  void QGraphsView::themeChanged()
    self.uglySide.call('ritual_cute_graphs_view_theme_changed')

  def marginTopChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::marginTopChanged()': the signal sent as
    'setMarginTop' sets another value.
    """
    #  void QGraphsView::marginTopChanged()
    self.uglySide.call('ritual_cute_graphs_view_margin_top_changed')

  def marginBottomChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::marginBottomChanged()': the signal sent as
    'setMarginBottom' sets another value.
    """
    #  void QGraphsView::marginBottomChanged()
    self.uglySide.call(
        'ritual_cute_graphs_view_margin_bottom_changed')

  def marginLeftChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::marginLeftChanged()': the signal sent as
    'setMarginLeft' sets another value.
    """
    #  void QGraphsView::marginLeftChanged()
    self.uglySide.call('ritual_cute_graphs_view_margin_left_changed')

  def marginRightChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::marginRightChanged()': the signal sent as
    'setMarginRight' sets another value.
    """
    #  void QGraphsView::marginRightChanged()
    self.uglySide.call('ritual_cute_graphs_view_margin_right_changed')

  def clipPlotAreaChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::clipPlotAreaChanged()': the signal sent as
    'setClipPlotArea' sets another value.
    """
    #  void QGraphsView::clipPlotAreaChanged()
    self.uglySide.call(
        'ritual_cute_graphs_view_clip_plot_area_changed')

  def plotAreaChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::plotAreaChanged()': the signal sent as the
    'plotArea' is another one.
    """
    #  void QGraphsView::plotAreaChanged()
    self.uglySide.call('ritual_cute_graphs_view_plot_area_changed')

  @overload(str, QPointF, QPointF)
  def hoverEnter(
      self,
      seriesName: str,
      position: QPointF,
      value: QPointF,
  ) -> None:
    """
    Calls Qt's 'void QGraphsView::hoverEnter(const QString &seriesName,
    QPointF position, QPointF value)': the signal sent as the pointer gets
    onto a series that 'isHoverable()'.

    Parameters
    ----------

    seriesName : str
      The 'name()' of the series. Passed on as it is: a QString is made
      of it for the call.

    position : QPointF
      Where the pointer is, in the 'plotArea()'. Passed on as a value:
      Qt reads the C++ QPointF, which stays Python's own.

    value : QPointF
      The x and the y value there. Passed on as a value: Qt reads the
      C++ QPointF, which stays Python's own.
    """
    #  void QGraphsView::hoverEnter(const QString &seriesName, QPointF
    #      position, QPointF value)
    self.uglySide.call(
        'ritual_cute_graphs_view_hover_enter', seriesName,
        self._valueOf(position), self._valueOf(value),
    )

  @overload(str, QPointF)
  def hoverExit(
      self,
      seriesName: str,
      position: QPointF,
  ) -> None:
    """
    Calls Qt's 'void QGraphsView::hoverExit(const QString &seriesName,
    QPointF position)': the signal sent as the pointer leaves the last series
    it was over that 'isHoverable()'.

    Parameters
    ----------

    seriesName : str
      The 'name()' of the series. Passed on as it is: a QString is made
      of it for the call.

    position : QPointF
      Where the pointer is, in the 'plotArea()'. Passed on as a value:
      Qt reads the C++ QPointF, which stays Python's own.
    """
    #  void QGraphsView::hoverExit(const QString &seriesName, QPointF
    #      position)
    self.uglySide.call(
        'ritual_cute_graphs_view_hover_exit', seriesName,
        self._valueOf(position),
    )

  @overload(str, QPointF, QPointF)
  def hover(
      self,
      seriesName: str,
      position: QPointF,
      value: QPointF,
  ) -> None:
    """
    Calls Qt's 'void QGraphsView::hover(const QString &seriesName, QPointF
    position, QPointF value)': the signal sent as the pointer moves over a
    series that 'isHoverable()'.

    Parameters
    ----------

    seriesName : str
      The 'name()' of the series. Passed on as it is: a QString is made
      of it for the call.

    position : QPointF
      Where the pointer is, in the 'plotArea()'. Passed on as a value:
      Qt reads the C++ QPointF, which stays Python's own.

    value : QPointF
      The x and the y value there. Passed on as a value: Qt reads the
      C++ QPointF, which stays Python's own.
    """
    #  void QGraphsView::hover(const QString &seriesName, QPointF position,
    #      QPointF value)
    self.uglySide.call(
        'ritual_cute_graphs_view_hover', seriesName,
        self._valueOf(position), self._valueOf(value),
    )

  def axisXSmoothingChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::axisXSmoothingChanged()': the signal sent
    as 'setAxisXSmoothing' sets another value.
    """
    #  void QGraphsView::axisXSmoothingChanged()
    self.uglySide.call(
        'ritual_cute_graphs_view_axis_x_smoothing_changed')

  def axisYSmoothingChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::axisYSmoothingChanged()': the signal sent
    as 'setAxisYSmoothing' sets another value.
    """
    #  void QGraphsView::axisYSmoothingChanged()
    self.uglySide.call(
        'ritual_cute_graphs_view_axis_y_smoothing_changed')

  def gridSmoothingChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::gridSmoothingChanged()': the signal sent as
    'setGridSmoothing' sets another value.
    """
    #  void QGraphsView::gridSmoothingChanged()
    self.uglySide.call(
        'ritual_cute_graphs_view_grid_smoothing_changed')

  def shadowVisibleChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::shadowVisibleChanged()': the signal sent as
    'setShadowVisible' sets another value.
    """
    #  void QGraphsView::shadowVisibleChanged()
    self.uglySide.call(
        'ritual_cute_graphs_view_shadow_visible_changed')

  def shadowColorChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::shadowColorChanged()': the signal sent as
    the shadow of the grid gets another color.
    """
    #  void QGraphsView::shadowColorChanged()
    self.uglySide.call('ritual_cute_graphs_view_shadow_color_changed')

  def shadowBarWidthChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::shadowBarWidthChanged()': the signal sent
    as 'setShadowBarWidth' sets another value.
    """
    #  void QGraphsView::shadowBarWidthChanged()
    self.uglySide.call(
        'ritual_cute_graphs_view_shadow_bar_width_changed')

  def shadowXOffsetChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::shadowXOffsetChanged()': the signal sent as
    'setShadowXOffset' sets another value.
    """
    #  void QGraphsView::shadowXOffsetChanged()
    self.uglySide.call(
        'ritual_cute_graphs_view_shadow_x_offset_changed')

  def shadowYOffsetChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::shadowYOffsetChanged()': the signal sent as
    'setShadowYOffset' sets another value.
    """
    #  void QGraphsView::shadowYOffsetChanged()
    self.uglySide.call(
        'ritual_cute_graphs_view_shadow_y_offset_changed')

  def shadowSmoothingChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::shadowSmoothingChanged()': the signal sent
    as 'setShadowSmoothing' sets another value.
    """
    #  void QGraphsView::shadowSmoothingChanged()
    self.uglySide.call(
        'ritual_cute_graphs_view_shadow_smoothing_changed')

  def axisXChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::axisXChanged()': the signal sent as another
    axis is set for the x values.
    """
    #  void QGraphsView::axisXChanged()
    self.uglySide.call('ritual_cute_graphs_view_axis_x_changed')

  def axisYChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::axisYChanged()': the signal sent as another
    axis is set for the y values.
    """
    #  void QGraphsView::axisYChanged()
    self.uglySide.call('ritual_cute_graphs_view_axis_y_changed')

  def orientationChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::orientationChanged()': the signal sent as
    another orientation is set.
    """
    #  void QGraphsView::orientationChanged()
    self.uglySide.call('ritual_cute_graphs_view_orientation_changed')

  def zoomStyleChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::zoomStyleChanged()': the signal sent as
    another zoom style is set.
    """
    #  void QGraphsView::zoomStyleChanged()
    self.uglySide.call('ritual_cute_graphs_view_zoom_style_changed')

  def panStyleChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::panStyleChanged()': the signal sent as
    another pan style is set.
    """
    #  void QGraphsView::panStyleChanged()
    self.uglySide.call('ritual_cute_graphs_view_pan_style_changed')

  def zoomAreaEnabledChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::zoomAreaEnabledChanged()': the signal sent
    as 'setZoomAreaEnabled' sets another value.
    """
    #  void QGraphsView::zoomAreaEnabledChanged()
    self.uglySide.call(
        'ritual_cute_graphs_view_zoom_area_enabled_changed')

  def zoomAreaDelegateChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::zoomAreaDelegateChanged()': the signal sent
    as another component is set for the box.
    """
    #  void QGraphsView::zoomAreaDelegateChanged()
    self.uglySide.call(
        'ritual_cute_graphs_view_zoom_area_delegate_changed')

  def zoomSensitivityChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::zoomSensitivityChanged()': the signal sent
    as 'setZoomSensitivity' sets another value.
    """
    #  void QGraphsView::zoomSensitivityChanged()
    self.uglySide.call(
        'ritual_cute_graphs_view_zoom_sensitivity_changed')

  def useCanvasPainterChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::useCanvasPainterChanged()': the signal sent
    as 'setUseCanvasPainter' sets another value.
    """
    #  void QGraphsView::useCanvasPainterChanged()
    self.uglySide.call(
        'ritual_cute_graphs_view_use_canvas_painter_changed')

  def dynamicLabelMarginsChanged(self) -> None:
    """
    Calls Qt's 'void QGraphsView::dynamicLabelMarginsChanged()': the signal
    sent as 'setDynamicLabelMargins' sets another value.
    """
    #  void QGraphsView::dynamicLabelMarginsChanged()
    self.uglySide.call(
        'ritual_cute_graphs_view_dynamic_label_margins_changed')
