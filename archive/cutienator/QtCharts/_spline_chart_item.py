"""
SplineChartItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/splinechartitem_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means SplineChartItem to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtWidgets import QGraphicsItem
from . import XYChart

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QPointF, QRectF
  from ..QtGui import QPainter, QPainterPath
  from ..QtWidgets import QGraphicsSceneHoverEvent, QGraphicsSceneMouseEvent
  from ..QtWidgets import QStyleOptionGraphicsItem, QWidget
  from . import ChartAnimation, QSplineSeries, SplineAnimation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGraphicsSceneHoverEvent = WAIT['QGraphicsSceneHoverEvent']
  QGraphicsSceneMouseEvent = WAIT['QGraphicsSceneMouseEvent']
  QPainter = WAIT['QPainter']
  QPointF = WAIT['QPointF']
  QSplineSeries = WAIT['QtCharts:QSplineSeries']
  QStyleOptionGraphicsItem = WAIT['QStyleOptionGraphicsItem']
  QWidget = WAIT['QWidget']
  SplineAnimation = WAIT['SplineAnimation']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class SplineChartItem(XYChart):
  """
  The cute side of Qt's SplineChartItem: a plain Python object standing in
  front of one C++ SplineChartItem.

  It is built on the cute 'XYChart', as Qt's SplineChartItem is built on Qt's
  XYChart, and has everything that class has.

  What exists
  -----------

  Every function of Qt's SplineChartItem that has a ritual and that Python
  can call so far, 20 names in all: 'metaObject', 'tr', 'boundingRect',
  'paint', 'shape', 'setControlGeometryPoints', 'controlGeometryPoints',
  'setAnimation', 'animation', 'handleSeriesUpdated', 'updateGeometry',
  'calculateControlPoints', 'firstControlPoints', 'updateChart',
  'mousePressEvent', 'hoverEnterEvent', 'hoverMoveEvent', 'hoverLeaveEvent',
  'mouseReleaseEvent', 'mouseDoubleClickEvent'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's SplineChartItem that
  Python can read are attributes, 21 in all: 'm_series', 'm_path',
  'm_pathPolarRight', 'm_pathPolarLeft', 'm_fullPath', 'm_rect', 'm_linePen',
  'm_pointPen', 'm_pointsVisible', 'm_controlPoints', 'm_visiblePoints',
  'm_animation', 'm_pointLabelsVisible', 'm_markerSize',
  'm_pointLabelsFormat', 'm_pointLabelsFont', 'm_pointLabelsColor',
  'm_pointLabelsClipping', 'm_lastMousePos', 'm_lastHoveredMatchedPos',
  'm_mousePressed'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *SplineChartItem::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int SplineChartItem::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 25 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ SplineChartItem is created at the first use, not by
    'SplineChartItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ SplineChartItem.
  - Qt tells when it has removed the C++ SplineChartItem. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString SplineChartItem::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/splinechartitem.html#tr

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
    #  QString SplineChartItem::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN15SplineChartItem2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'SplineChartItem'

  #  What C++ makes a SplineChartItem of, unasked, where a SplineChartItem is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a SplineChartItem is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSplineSeries',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's SplineChartItem, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_series = Field()
  m_path = Field()
  m_pathPolarRight = Field()
  m_pathPolarLeft = Field()
  m_fullPath = Field()
  m_rect = Field()
  m_linePen = Field()
  m_pointPen = Field()
  m_pointsVisible = Field()
  m_controlPoints = Field()
  m_visiblePoints = Field()
  m_animation = Field()
  m_pointLabelsVisible = Field()
  m_markerSize = Field()
  m_pointLabelsFormat = Field()
  m_pointLabelsFont = Field()
  m_pointLabelsColor = Field()
  m_pointLabelsClipping = Field()
  m_lastMousePos = Field()
  m_lastHoveredMatchedPos = Field()
  m_mousePressed = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_series.GET
  def _getM_series(self) -> Optional[QSplineSeries]:
    """
    Reads Qt's data member 'QSplineSeries * SplineChartItem::m_series'.
    """
    #  reads the data member QSplineSeries * SplineChartItem::m_series
    address = self.uglySide.call('ritual_get_15SplineChartItem8m_series')
    from . import QSplineSeries
    return QSplineSeries._cuteAt(address)

  @m_path.GET
  def _getM_path(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath SplineChartItem::m_path' in place:
    what it gives stands for the member itself, and a change made through it
    changes this SplineChartItem. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPainterPath SplineChartItem::m_path
    address = self.uglySide.call('ritual_get_15SplineChartItem6m_path')
    from ..QtGui import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @m_pathPolarRight.GET
  def _getM_pathPolarRight(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath SplineChartItem::m_pathPolarRight'
    in place: what it gives stands for the member itself, and a change made
    through it changes this SplineChartItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QPainterPath SplineChartItem::m_pathPolarRight
    address = self.uglySide.call(
        'ritual_get_15SplineChartItem16m_pathPolarRight',
    )
    from ..QtGui import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @m_pathPolarLeft.GET
  def _getM_pathPolarLeft(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath SplineChartItem::m_pathPolarLeft' in
    place: what it gives stands for the member itself, and a change made
    through it changes this SplineChartItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QPainterPath SplineChartItem::m_pathPolarLeft
    address = self.uglySide.call(
        'ritual_get_15SplineChartItem15m_pathPolarLeft',
    )
    from ..QtGui import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @m_fullPath.GET
  def _getM_fullPath(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath SplineChartItem::m_fullPath' in
    place: what it gives stands for the member itself, and a change made
    through it changes this SplineChartItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QPainterPath SplineChartItem::m_fullPath
    address = self.uglySide.call('ritual_get_15SplineChartItem10m_fullPath')
    from ..QtGui import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @m_rect.GET
  def _getM_rect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF SplineChartItem::m_rect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this SplineChartItem. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF SplineChartItem::m_rect
    address = self.uglySide.call('ritual_get_15SplineChartItem6m_rect')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_linePen.GET
  def _getM_linePen(self) -> QPen:
    """
    Reads Qt's data member 'QPen SplineChartItem::m_linePen' in place: what
    it gives stands for the member itself, and a change made through it
    changes this SplineChartItem. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPen SplineChartItem::m_linePen
    address = self.uglySide.call('ritual_get_15SplineChartItem9m_linePen')
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_pointPen.GET
  def _getM_pointPen(self) -> QPen:
    """
    Reads Qt's data member 'QPen SplineChartItem::m_pointPen' in place: what
    it gives stands for the member itself, and a change made through it
    changes this SplineChartItem. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPen SplineChartItem::m_pointPen
    address = self.uglySide.call('ritual_get_15SplineChartItem10m_pointPen')
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_pointsVisible.GET
  def _getM_pointsVisible(self) -> bool:
    """
    Reads Qt's data member 'bool SplineChartItem::m_pointsVisible'.
    """
    #  reads the data member bool SplineChartItem::m_pointsVisible
    return self.uglySide.call(
        'ritual_get_15SplineChartItem15m_pointsVisible',
    )

  @m_controlPoints.GET
  def _getM_controlPoints(self) -> QList[QPointF]:
    """
    Reads Qt's data member 'QList<QPointF> SplineChartItem::m_controlPoints'
    in place: what it gives stands for the member itself, and a change made
    through it changes this SplineChartItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QPointF> SplineChartItem::m_controlPoints
    address = self.uglySide.call(
        'ritual_get_15SplineChartItem15m_controlPoints',
    )
    from ..QtCore import QPointF
    return QList[QPointF]._cuteInside(address, self)

  @m_visiblePoints.GET
  def _getM_visiblePoints(self) -> QList[QPointF]:
    """
    Reads Qt's data member 'QList<QPointF> SplineChartItem::m_visiblePoints'
    in place: what it gives stands for the member itself, and a change made
    through it changes this SplineChartItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QPointF> SplineChartItem::m_visiblePoints
    address = self.uglySide.call(
        'ritual_get_15SplineChartItem15m_visiblePoints',
    )
    from ..QtCore import QPointF
    return QList[QPointF]._cuteInside(address, self)

  @m_animation.GET
  def _getM_animation(self) -> Optional[SplineAnimation]:
    """
    Reads Qt's data member 'SplineAnimation * SplineChartItem::m_animation'.
    """
    #  reads the data member SplineAnimation * SplineChartItem::m_animation
    address = self.uglySide.call('ritual_get_15SplineChartItem11m_animation')
    from . import SplineAnimation
    return SplineAnimation._cuteAt(address)

  @m_pointLabelsVisible.GET
  def _getM_pointLabelsVisible(self) -> bool:
    """
    Reads Qt's data member 'bool SplineChartItem::m_pointLabelsVisible'.
    """
    #  reads the data member bool SplineChartItem::m_pointLabelsVisible
    return self.uglySide.call(
        'ritual_get_15SplineChartItem20m_pointLabelsVisible',
    )

  @m_markerSize.GET
  def _getM_markerSize(self) -> float:
    """
    Reads Qt's data member 'qreal SplineChartItem::m_markerSize'.
    """
    #  reads the data member qreal SplineChartItem::m_markerSize
    return self.uglySide.call('ritual_get_15SplineChartItem12m_markerSize')

  @m_pointLabelsFormat.GET
  def _getM_pointLabelsFormat(self) -> str:
    """
    Reads Qt's data member 'QString SplineChartItem::m_pointLabelsFormat'.
    """
    #  reads the data member QString SplineChartItem::m_pointLabelsFormat
    return self.uglySide.call(
        'ritual_get_15SplineChartItem19m_pointLabelsFormat',
    )

  @m_pointLabelsFont.GET
  def _getM_pointLabelsFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont SplineChartItem::m_pointLabelsFont' in
    place: what it gives stands for the member itself, and a change made
    through it changes this SplineChartItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QFont SplineChartItem::m_pointLabelsFont
    address = self.uglySide.call(
        'ritual_get_15SplineChartItem17m_pointLabelsFont',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_pointLabelsColor.GET
  def _getM_pointLabelsColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor SplineChartItem::m_pointLabelsColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this SplineChartItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QColor SplineChartItem::m_pointLabelsColor
    address = self.uglySide.call(
        'ritual_get_15SplineChartItem18m_pointLabelsColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_pointLabelsClipping.GET
  def _getM_pointLabelsClipping(self) -> bool:
    """
    Reads Qt's data member 'bool SplineChartItem::m_pointLabelsClipping'.
    """
    #  reads the data member bool SplineChartItem::m_pointLabelsClipping
    return self.uglySide.call(
        'ritual_get_15SplineChartItem21m_pointLabelsClipping',
    )

  @m_lastMousePos.GET
  def _getM_lastMousePos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF SplineChartItem::m_lastMousePos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this SplineChartItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QPointF SplineChartItem::m_lastMousePos
    address = self.uglySide.call(
        'ritual_get_15SplineChartItem14m_lastMousePos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_lastHoveredMatchedPos.GET
  def _getM_lastHoveredMatchedPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF SplineChartItem::m_lastHoveredMatchedPos'
    in place: what it gives stands for the member itself, and a change made
    through it changes this SplineChartItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QPointF SplineChartItem::m_lastHoveredMatchedPos
    address = self.uglySide.call(
        'ritual_get_15SplineChartItem23m_lastHoveredMatchedPos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_mousePressed.GET
  def _getM_mousePressed(self) -> bool:
    """
    Reads Qt's data member 'bool SplineChartItem::m_mousePressed'.
    """
    #  reads the data member bool SplineChartItem::m_mousePressed
    return self.uglySide.call('ritual_get_15SplineChartItem14m_mousePressed')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *SplineChartItem::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/splinechartitem.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *SplineChartItem::metaObject() const
    address = self.uglySide.call('ritual_ZNK15SplineChartItem10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def boundingRect(self) -> QRectF:
    """
    Calls Qt's 'QRectF SplineChartItem::boundingRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/splinechartitem.html#boundingRect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF SplineChartItem::boundingRect() const
    ritual = 'ritual_ZNK15SplineChartItem12boundingRectEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15SplineChartItem12boundingRectEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def shape(self) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath SplineChartItem::shape() const'.

    Qt's own words: https://doc.qt.io/qt-6/splinechartitem.html#shape

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath SplineChartItem::shape() const
    ritual = 'ritual_ZNK15SplineChartItem5shapeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15SplineChartItem5shapeEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QPainterPath
    return QPainterPath._cuteOwning(address)

  def controlGeometryPoints(self) -> QList[QPointF]:
    """
    Calls Qt's 'QList<QPointF> SplineChartItem::controlGeometryPoints()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/splinechartitem.html#controlGeometryPoints

    Returns
    -------

    QList[QPointF]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QPointF> SplineChartItem::controlGeometryPoints() const
    address = self.uglySide.call(
        'ritual_ZNK15SplineChartItem21controlGeometryPointsEv',
    )
    from ..QtCore import QPointF
    return QList[QPointF]._cuteOwning(address)

  def animation(self) -> Optional[ChartAnimation]:
    """
    Calls Qt's 'ChartAnimation *SplineChartItem::animation() const'.

    Qt's own words: https://doc.qt.io/qt-6/splinechartitem.html#animation

    Returns
    -------

    Optional[ChartAnimation]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ChartAnimation *SplineChartItem::animation() const
    ritual = 'ritual_ZNK15SplineChartItem9animationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15SplineChartItem9animationEv'
    address = self.uglySide.call(ritual)
    from . import ChartAnimation
    return ChartAnimation._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_series.SET
  def _setM_series(self, value: QSplineSeries) -> None:
    """
    Writes Qt's data member 'QSplineSeries * SplineChartItem::m_series'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSplineSeries
    if not isinstance(value, (QSplineSeries, NoneType)):
      raise TypeException('m_series', value, QSplineSeries, NoneType)
    #  writes the data member QSplineSeries * SplineChartItem::m_series
    self.uglySide.call(
        'ritual_set_15SplineChartItem8m_series', self._addressOf(value),
    )

  @m_path.SET
  def _setM_path(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath SplineChartItem::m_path'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('m_path', value, QPainterPath)
    #  writes the data member QPainterPath SplineChartItem::m_path
    self.uglySide.call(
        'ritual_set_15SplineChartItem6m_path', self._valueOf(value),
    )

  @m_pathPolarRight.SET
  def _setM_pathPolarRight(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath SplineChartItem::m_pathPolarRight'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('m_pathPolarRight', value, QPainterPath)
    #  writes the data member QPainterPath SplineChartItem::m_pathPolarRight
    self.uglySide.call(
        'ritual_set_15SplineChartItem16m_pathPolarRight',
        self._valueOf(value),
    )

  @m_pathPolarLeft.SET
  def _setM_pathPolarLeft(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath SplineChartItem::m_pathPolarLeft'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('m_pathPolarLeft', value, QPainterPath)
    #  writes the data member QPainterPath SplineChartItem::m_pathPolarLeft
    self.uglySide.call(
        'ritual_set_15SplineChartItem15m_pathPolarLeft',
        self._valueOf(value),
    )

  @m_fullPath.SET
  def _setM_fullPath(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath SplineChartItem::m_fullPath'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('m_fullPath', value, QPainterPath)
    #  writes the data member QPainterPath SplineChartItem::m_fullPath
    self.uglySide.call(
        'ritual_set_15SplineChartItem10m_fullPath', self._valueOf(value),
    )

  @m_rect.SET
  def _setM_rect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF SplineChartItem::m_rect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_rect', value, QRectF)
    #  writes the data member QRectF SplineChartItem::m_rect
    self.uglySide.call(
        'ritual_set_15SplineChartItem6m_rect', self._valueOf(value),
    )

  @m_linePen.SET
  def _setM_linePen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen SplineChartItem::m_linePen'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_linePen', value, QPen)
    #  writes the data member QPen SplineChartItem::m_linePen
    self.uglySide.call(
        'ritual_set_15SplineChartItem9m_linePen', self._valueOf(value),
    )

  @m_pointPen.SET
  def _setM_pointPen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen SplineChartItem::m_pointPen'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_pointPen', value, QPen)
    #  writes the data member QPen SplineChartItem::m_pointPen
    self.uglySide.call(
        'ritual_set_15SplineChartItem10m_pointPen', self._valueOf(value),
    )

  @m_pointsVisible.SET
  def _setM_pointsVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool SplineChartItem::m_pointsVisible'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pointsVisible', value, bool)
    #  writes the data member bool SplineChartItem::m_pointsVisible
    self.uglySide.call(
        'ritual_set_15SplineChartItem15m_pointsVisible', value,
    )

  @m_controlPoints.SET
  def _setM_controlPoints(self, value: QList[QPointF]) -> None:
    """
    Writes Qt's data member 'QList<QPointF>
    SplineChartItem::m_controlPoints'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if isinstance(value, (list, tuple)):
      value = QList[QPointF](value)
    if not isinstance(value, QList[QPointF]):
      raise TypeException('m_controlPoints', value, QList[QPointF])
    #  writes the data member QList<QPointF> SplineChartItem::m_controlPoints
    self.uglySide.call(
        'ritual_set_15SplineChartItem15m_controlPoints',
        self._valueOf(value),
    )

  @m_visiblePoints.SET
  def _setM_visiblePoints(self, value: QList[QPointF]) -> None:
    """
    Writes Qt's data member 'QList<QPointF>
    SplineChartItem::m_visiblePoints'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if isinstance(value, (list, tuple)):
      value = QList[QPointF](value)
    if not isinstance(value, QList[QPointF]):
      raise TypeException('m_visiblePoints', value, QList[QPointF])
    #  writes the data member QList<QPointF> SplineChartItem::m_visiblePoints
    self.uglySide.call(
        'ritual_set_15SplineChartItem15m_visiblePoints',
        self._valueOf(value),
    )

  @m_animation.SET
  def _setM_animation(self, value: SplineAnimation) -> None:
    """
    Writes Qt's data member 'SplineAnimation * SplineChartItem::m_animation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import SplineAnimation
    if not isinstance(value, (SplineAnimation, NoneType)):
      raise TypeException('m_animation', value, SplineAnimation, NoneType)
    #  writes the data member SplineAnimation * SplineChartItem::m_animation
    self.uglySide.call(
        'ritual_set_15SplineChartItem11m_animation', self._addressOf(value),
    )

  @m_pointLabelsVisible.SET
  def _setM_pointLabelsVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool SplineChartItem::m_pointLabelsVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pointLabelsVisible', value, bool)
    #  writes the data member bool SplineChartItem::m_pointLabelsVisible
    self.uglySide.call(
        'ritual_set_15SplineChartItem20m_pointLabelsVisible', value,
    )

  @m_markerSize.SET
  def _setM_markerSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal SplineChartItem::m_markerSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_markerSize', value, int, float)
    #  writes the data member qreal SplineChartItem::m_markerSize
    self.uglySide.call('ritual_set_15SplineChartItem12m_markerSize', value)

  @m_pointLabelsFormat.SET
  def _setM_pointLabelsFormat(self, value: str) -> None:
    """
    Writes Qt's data member 'QString SplineChartItem::m_pointLabelsFormat'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_pointLabelsFormat', value, str)
    #  writes the data member QString SplineChartItem::m_pointLabelsFormat
    self.uglySide.call(
        'ritual_set_15SplineChartItem19m_pointLabelsFormat', value,
    )

  @m_pointLabelsFont.SET
  def _setM_pointLabelsFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont SplineChartItem::m_pointLabelsFont'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_pointLabelsFont', value, QFont)
    #  writes the data member QFont SplineChartItem::m_pointLabelsFont
    self.uglySide.call(
        'ritual_set_15SplineChartItem17m_pointLabelsFont',
        self._valueOf(value),
    )

  @m_pointLabelsColor.SET
  def _setM_pointLabelsColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor SplineChartItem::m_pointLabelsColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_pointLabelsColor', value, QColor)
    #  writes the data member QColor SplineChartItem::m_pointLabelsColor
    self.uglySide.call(
        'ritual_set_15SplineChartItem18m_pointLabelsColor',
        self._valueOf(value),
    )

  @m_pointLabelsClipping.SET
  def _setM_pointLabelsClipping(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool SplineChartItem::m_pointLabelsClipping'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pointLabelsClipping', value, bool)
    #  writes the data member bool SplineChartItem::m_pointLabelsClipping
    self.uglySide.call(
        'ritual_set_15SplineChartItem21m_pointLabelsClipping', value,
    )

  @m_lastMousePos.SET
  def _setM_lastMousePos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF SplineChartItem::m_lastMousePos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_lastMousePos', value, QPointF)
    #  writes the data member QPointF SplineChartItem::m_lastMousePos
    self.uglySide.call(
        'ritual_set_15SplineChartItem14m_lastMousePos',
        self._valueOf(value, 'QPointF'),
    )

  @m_lastHoveredMatchedPos.SET
  def _setM_lastHoveredMatchedPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    SplineChartItem::m_lastHoveredMatchedPos'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_lastHoveredMatchedPos', value, QPointF)
    #  writes the data member QPointF
    #      SplineChartItem::m_lastHoveredMatchedPos
    self.uglySide.call(
        'ritual_set_15SplineChartItem23m_lastHoveredMatchedPos',
        self._valueOf(value, 'QPointF'),
    )

  @m_mousePressed.SET
  def _setM_mousePressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool SplineChartItem::m_mousePressed'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mousePressed', value, bool)
    #  writes the data member bool SplineChartItem::m_mousePressed
    self.uglySide.call('ritual_set_15SplineChartItem14m_mousePressed', value)

  @overload(QList[QPointF])
  def setControlGeometryPoints(self, points: QList[QPointF]) -> None:
    """
    Calls Qt's 'void SplineChartItem::setControlGeometryPoints(const
    QList<QPointF> &points)'.

    Qt's own words:
    https://doc.qt.io/qt-6/splinechartitem.html#setControlGeometryPoints

    Parameters
    ----------

    points : QList[QPointF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void SplineChartItem::setControlGeometryPoints(const QList<QPointF>
    #      &points)
    self.uglySide.call(
        'ritual_ZN15SplineChartItem24setControlGeometryPointsERK5QListI7QPo'
        'intFE',
        self._valueOf(points),
    )

  @overload(SplineAnimation)
  @overload(NoneType)
  def setAnimation(self, animation: Optional[SplineAnimation]) -> None:
    """
    Calls Qt's 'void SplineChartItem::setAnimation(SplineAnimation
    *animation)'.

    Qt's own words: https://doc.qt.io/qt-6/splinechartitem.html#setAnimation

    Parameters
    ----------

    animation : Optional[SplineAnimation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void SplineChartItem::setAnimation(SplineAnimation *animation)
    self.uglySide.call(
        'ritual_ZN15SplineChartItem12setAnimationEP15SplineAnimation',
        self._addressOf(animation),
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

  @overload(QSplineSeries)
  @overload(NoneType)
  @overload(QSplineSeries, QGraphicsItem)
  @overload(QSplineSeries, NoneType)
  @overload(NoneType, QGraphicsItem)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      series: Optional[QSplineSeries],
      item: Optional[QGraphicsItem] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'SplineChartItem::SplineChartItem(QSplineSeries *series, QGraphicsItem
    *item)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/splinechartitem.html#SplineChartItem

    Parameters
    ----------

    series : Optional[QSplineSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  SplineChartItem::SplineChartItem(QSplineSeries *series, QGraphicsItem
    #      *item)
    self._noteCreation(SplineChartItem, lambda: Rituals.callFrom(
        'QtCharts',
        'ritual_ZN15SplineChartItemC1EP13QSplineSeriesP13QGraphicsItem',
        self._addressOf(series), self._addressOf(item, 'QGraphicsItem'),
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

  @overload(QPainter, QStyleOptionGraphicsItem, QWidget)
  @overload(QPainter, QStyleOptionGraphicsItem, NoneType)
  @overload(QPainter, NoneType, QWidget)
  @overload(QPainter, NoneType, NoneType)
  @overload(NoneType, QStyleOptionGraphicsItem, QWidget)
  @overload(NoneType, QStyleOptionGraphicsItem, NoneType)
  @overload(NoneType, NoneType, QWidget)
  @overload(NoneType, NoneType, NoneType)
  def paint(
      self,
      painter: Optional[QPainter],
      option: Optional[QStyleOptionGraphicsItem],
      widget: Optional[QWidget],
  ) -> None:
    """
    Calls Qt's 'void SplineChartItem::paint(QPainter *painter, const
    QStyleOptionGraphicsItem *option, QWidget *widget)'.

    Qt's own words: https://doc.qt.io/qt-6/splinechartitem.html#paint

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    option : Optional[QStyleOptionGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void SplineChartItem::paint(QPainter *painter, const
    #      QStyleOptionGraphicsItem *option, QWidget *widget)
    ritual = (
        'ritual_ZN15SplineChartItem5paintEP8QPainterPK24QStyleOptionGraphic'
        'sItemP7QWidget')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15SplineChartItem5paintEP8QPainterPK24QStyleOptionG'
          'raphicsItemP7QWidget')
    self.uglySide.call(
        ritual,
        self._addressOf(painter), self._addressOf(option),
        self._addressOf(widget),
    )

  def handleSeriesUpdated(self) -> None:
    """
    Calls Qt's 'void SplineChartItem::handleSeriesUpdated()'.

    Qt's own words:
    https://doc.qt.io/qt-6/splinechartitem.html#handleSeriesUpdated
    """
    #  void SplineChartItem::handleSeriesUpdated()
    ritual = 'ritual_ZN15SplineChartItem19handleSeriesUpdatedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15SplineChartItem19handleSeriesUpdatedEv'
    self.uglySide.call(ritual)

  def updateGeometry(self) -> None:
    """
    Calls Qt's 'void SplineChartItem::updateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/splinechartitem.html#updateGeometry
    """
    #  void SplineChartItem::updateGeometry()
    ritual = 'ritual_ZN15SplineChartItem14updateGeometryEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15SplineChartItem14updateGeometryEv'
    self.uglySide.call(ritual)

  @overload(QList[QPointF])
  def calculateControlPoints(self, points: QList[QPointF]) -> QList[QPointF]:
    """
    Calls Qt's 'QList<QPointF> SplineChartItem::calculateControlPoints(const
    QList<QPointF> &points)'.

    Qt's own words:
    https://doc.qt.io/qt-6/splinechartitem.html#calculateControlPoints

    Parameters
    ----------

    points : QList[QPointF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QList[QPointF]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QPointF> SplineChartItem::calculateControlPoints(const
    #      QList<QPointF> &points)
    address = self.uglySide.call(
        'ritual_ZN15SplineChartItem22calculateControlPointsERK5QListI7QPoin'
        'tFE',
        self._valueOf(points),
    )
    from ..QtCore import QPointF
    return QList[QPointF]._cuteOwning(address)

  @overload(QList[float])
  def firstControlPoints(self, list: QList[float]) -> QList[float]:
    """
    Calls Qt's 'QList<qreal> SplineChartItem::firstControlPoints(const
    QList<qreal> &list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/splinechartitem.html#firstControlPoints

    Parameters
    ----------

    list : QList[float]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QList[float]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<qreal> SplineChartItem::firstControlPoints(const QList<qreal>
    #      &list)
    address = self.uglySide.call(
        'ritual_ZN15SplineChartItem18firstControlPointsERK5QListIdE',
        self._valueOf(list),
    )
    return QList[float]._cuteOwning(address)

  @overload(QList[QPointF], QList[QPointF], int)
  def updateChart(
      self,
      oldPoints: QList[QPointF],
      newPoints: QList[QPointF],
      index: int,
  ) -> None:
    """
    Calls Qt's 'void SplineChartItem::updateChart(const QList<QPointF>
    &oldPoints, const QList<QPointF> &newPoints, int index)'.

    Qt's own words: https://doc.qt.io/qt-6/splinechartitem.html#updateChart

    Parameters
    ----------

    oldPoints : QList[QPointF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    newPoints : QList[QPointF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    index : int
      Passed on as it is.
    """
    #  void SplineChartItem::updateChart(const QList<QPointF> &oldPoints,
    #      const QList<QPointF> &newPoints, int index)
    ritual = 'ritual_ZN15SplineChartItem11updateChartERK5QListI7QPointFES4_i'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15SplineChartItem11updateChartERK5QListI7QPointFES4'
          '_i')
    self.uglySide.call(
        ritual, self._valueOf(oldPoints), self._valueOf(newPoints), index,
    )

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def mousePressEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void
    SplineChartItem::mousePressEvent(QGraphicsSceneMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/splinechartitem.html#mousePressEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void SplineChartItem::mousePressEvent(QGraphicsSceneMouseEvent *event)
    ritual = (
        'ritual_ZN15SplineChartItem15mousePressEventEP24QGraphicsSceneMouse'
        'Event')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15SplineChartItem15mousePressEventEP24QGraphicsScen'
          'eMouseEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneHoverEvent)
  @overload(NoneType)
  def hoverEnterEvent(
      self,
      event: Optional[QGraphicsSceneHoverEvent],
  ) -> None:
    """
    Calls Qt's 'void
    SplineChartItem::hoverEnterEvent(QGraphicsSceneHoverEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/splinechartitem.html#hoverEnterEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneHoverEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void SplineChartItem::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
    ritual = (
        'ritual_ZN15SplineChartItem15hoverEnterEventEP24QGraphicsSceneHover'
        'Event')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15SplineChartItem15hoverEnterEventEP24QGraphicsScen'
          'eHoverEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneHoverEvent)
  @overload(NoneType)
  def hoverMoveEvent(
      self,
      event: Optional[QGraphicsSceneHoverEvent],
  ) -> None:
    """
    Calls Qt's 'void SplineChartItem::hoverMoveEvent(QGraphicsSceneHoverEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/splinechartitem.html#hoverMoveEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneHoverEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void SplineChartItem::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
    ritual = (
        'ritual_ZN15SplineChartItem14hoverMoveEventEP24QGraphicsSceneHoverE'
        'vent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15SplineChartItem14hoverMoveEventEP24QGraphicsScene'
          'HoverEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneHoverEvent)
  @overload(NoneType)
  def hoverLeaveEvent(
      self,
      event: Optional[QGraphicsSceneHoverEvent],
  ) -> None:
    """
    Calls Qt's 'void
    SplineChartItem::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/splinechartitem.html#hoverLeaveEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneHoverEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void SplineChartItem::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
    ritual = (
        'ritual_ZN15SplineChartItem15hoverLeaveEventEP24QGraphicsSceneHover'
        'Event')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15SplineChartItem15hoverLeaveEventEP24QGraphicsScen'
          'eHoverEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def mouseReleaseEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void
    SplineChartItem::mouseReleaseEvent(QGraphicsSceneMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/splinechartitem.html#mouseReleaseEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void SplineChartItem::mouseReleaseEvent(QGraphicsSceneMouseEvent
    #      *event)
    ritual = (
        'ritual_ZN15SplineChartItem17mouseReleaseEventEP24QGraphicsSceneMou'
        'seEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15SplineChartItem17mouseReleaseEventEP24QGraphicsSc'
          'eneMouseEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def mouseDoubleClickEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void
    SplineChartItem::mouseDoubleClickEvent(QGraphicsSceneMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/splinechartitem.html#mouseDoubleClickEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void SplineChartItem::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
    #      *event)
    ritual = (
        'ritual_ZN15SplineChartItem21mouseDoubleClickEventEP24QGraphicsScen'
        'eMouseEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15SplineChartItem21mouseDoubleClickEventEP24QGraphi'
          'csSceneMouseEvent')
    self.uglySide.call(ritual, self._addressOf(event))
