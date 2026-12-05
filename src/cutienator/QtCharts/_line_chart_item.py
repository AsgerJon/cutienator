"""
LineChartItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/linechartitem_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means LineChartItem to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtWidgets import QGraphicsItem
from . import QChart, XYChart

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QRectF
  from ..QtGui import QPainter, QPainterPath
  from ..QtWidgets import QGraphicsSceneHoverEvent, QGraphicsSceneMouseEvent
  from ..QtWidgets import QStyleOptionGraphicsItem, QWidget
  from . import QLineSeries
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGraphicsSceneHoverEvent = WAIT['QGraphicsSceneHoverEvent']
  QGraphicsSceneMouseEvent = WAIT['QGraphicsSceneMouseEvent']
  QLineSeries = WAIT['QtCharts:QLineSeries']
  QPainter = WAIT['QPainter']
  QStyleOptionGraphicsItem = WAIT['QStyleOptionGraphicsItem']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class LineChartItem(XYChart):
  """
  The cute side of Qt's LineChartItem: a plain Python object standing in
  front of one C++ LineChartItem.

  It is built on the cute 'XYChart', as Qt's LineChartItem is built on Qt's
  XYChart, and has everything that class has.

  What exists
  -----------

  Every function of Qt's LineChartItem that has a ritual and that Python can
  call so far, 16 names in all: 'metaObject', 'tr', 'boundingRect', 'paint',
  'shape', 'path', 'handleSeriesUpdated', 'updateGeometry',
  'mousePressEvent', 'hoverEnterEvent', 'hoverMoveEvent', 'hoverLeaveEvent',
  'mouseReleaseEvent', 'mouseDoubleClickEvent', 'suppressPoints',
  'forceChartType'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's LineChartItem that Python can read are attributes, 20
  in all: 'm_series', 'm_linePath', 'm_linePathPolarRight',
  'm_linePathPolarLeft', 'm_fullPath', 'm_shapePath', 'm_linePoints',
  'm_rect', 'm_linePen', 'm_pointsVisible', 'm_chartType',
  'm_pointLabelsVisible', 'm_markerSize', 'm_pointLabelsFormat',
  'm_pointLabelsFont', 'm_pointLabelsColor', 'm_pointLabelsClipping',
  'm_lastMousePos', 'm_lastHoveredMatchedPos', 'm_mousePressed'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *LineChartItem::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int LineChartItem::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'LineChartItem::~LineChartItem()': the destructor: Python never
    removes a C++ LineChartItem.

  What has no ritual
  ------------------

  2 of the 22 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ LineChartItem is created at the first use, not by
    'LineChartItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ LineChartItem.
  - Qt tells when it has removed the C++ LineChartItem. Every call on the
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
    Calls Qt's 'QString LineChartItem::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/linechartitem.html#tr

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
    #  QString LineChartItem::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN13LineChartItem2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'LineChartItem'

  #  A C++ LineChartItem Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_LineChartItem'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's LineChartItem, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_series = Field()
  m_linePath = Field()
  m_linePathPolarRight = Field()
  m_linePathPolarLeft = Field()
  m_fullPath = Field()
  m_shapePath = Field()
  m_linePoints = Field()
  m_rect = Field()
  m_linePen = Field()
  m_pointsVisible = Field()
  m_chartType = Field()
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
  def _getM_series(self) -> Optional[QLineSeries]:
    """
    Reads Qt's data member 'QLineSeries * LineChartItem::m_series'.
    """
    #  reads the data member QLineSeries * LineChartItem::m_series
    address = self.uglySide.call('ritual_get_13LineChartItem8m_series')
    from . import QLineSeries
    return QLineSeries._cuteAt(address)

  @m_linePath.GET
  def _getM_linePath(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath LineChartItem::m_linePath' in place:
    what it gives stands for the member itself, and a change made through it
    changes this LineChartItem. It keeps this object alive while it is held.
    """
    #  reads the data member QPainterPath LineChartItem::m_linePath
    address = self.uglySide.call('ritual_get_13LineChartItem10m_linePath')
    from ..QtGui import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @m_linePathPolarRight.GET
  def _getM_linePathPolarRight(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath LineChartItem::m_linePathPolarRight'
    in place: what it gives stands for the member itself, and a change made
    through it changes this LineChartItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QPainterPath LineChartItem::m_linePathPolarRight
    address = self.uglySide.call(
        'ritual_get_13LineChartItem20m_linePathPolarRight',
    )
    from ..QtGui import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @m_linePathPolarLeft.GET
  def _getM_linePathPolarLeft(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath LineChartItem::m_linePathPolarLeft'
    in place: what it gives stands for the member itself, and a change made
    through it changes this LineChartItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QPainterPath LineChartItem::m_linePathPolarLeft
    address = self.uglySide.call(
        'ritual_get_13LineChartItem19m_linePathPolarLeft',
    )
    from ..QtGui import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @m_fullPath.GET
  def _getM_fullPath(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath LineChartItem::m_fullPath' in place:
    what it gives stands for the member itself, and a change made through it
    changes this LineChartItem. It keeps this object alive while it is held.
    """
    #  reads the data member QPainterPath LineChartItem::m_fullPath
    address = self.uglySide.call('ritual_get_13LineChartItem10m_fullPath')
    from ..QtGui import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @m_shapePath.GET
  def _getM_shapePath(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath LineChartItem::m_shapePath' in
    place: what it gives stands for the member itself, and a change made
    through it changes this LineChartItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QPainterPath LineChartItem::m_shapePath
    address = self.uglySide.call('ritual_get_13LineChartItem11m_shapePath')
    from ..QtGui import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @m_linePoints.GET
  def _getM_linePoints(self) -> QList[QPointF]:
    """
    Reads Qt's data member 'QList<QPointF> LineChartItem::m_linePoints' in
    place: what it gives stands for the member itself, and a change made
    through it changes this LineChartItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QPointF> LineChartItem::m_linePoints
    address = self.uglySide.call('ritual_get_13LineChartItem12m_linePoints')
    from ..QtCore import QPointF
    return QList[QPointF]._cuteInside(address, self)

  @m_rect.GET
  def _getM_rect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF LineChartItem::m_rect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this LineChartItem. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF LineChartItem::m_rect
    address = self.uglySide.call('ritual_get_13LineChartItem6m_rect')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_linePen.GET
  def _getM_linePen(self) -> QPen:
    """
    Reads Qt's data member 'QPen LineChartItem::m_linePen' in place: what it
    gives stands for the member itself, and a change made through it changes
    this LineChartItem. It keeps this object alive while it is held.
    """
    #  reads the data member QPen LineChartItem::m_linePen
    address = self.uglySide.call('ritual_get_13LineChartItem9m_linePen')
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_pointsVisible.GET
  def _getM_pointsVisible(self) -> bool:
    """
    Reads Qt's data member 'bool LineChartItem::m_pointsVisible'.
    """
    #  reads the data member bool LineChartItem::m_pointsVisible
    return self.uglySide.call('ritual_get_13LineChartItem15m_pointsVisible')

  @m_chartType.GET
  def _getM_chartType(self) -> QChart.ChartType:
    """
    Reads Qt's data member 'QChart::ChartType LineChartItem::m_chartType'.
    """
    #  reads the data member QChart::ChartType LineChartItem::m_chartType
    return QChart.ChartType(self.uglySide.call(
        'ritual_get_13LineChartItem11m_chartType',
    ))

  @m_pointLabelsVisible.GET
  def _getM_pointLabelsVisible(self) -> bool:
    """
    Reads Qt's data member 'bool LineChartItem::m_pointLabelsVisible'.
    """
    #  reads the data member bool LineChartItem::m_pointLabelsVisible
    return self.uglySide.call(
        'ritual_get_13LineChartItem20m_pointLabelsVisible',
    )

  @m_markerSize.GET
  def _getM_markerSize(self) -> float:
    """
    Reads Qt's data member 'qreal LineChartItem::m_markerSize'.
    """
    #  reads the data member qreal LineChartItem::m_markerSize
    return self.uglySide.call('ritual_get_13LineChartItem12m_markerSize')

  @m_pointLabelsFormat.GET
  def _getM_pointLabelsFormat(self) -> str:
    """
    Reads Qt's data member 'QString LineChartItem::m_pointLabelsFormat'.
    """
    #  reads the data member QString LineChartItem::m_pointLabelsFormat
    return self.uglySide.call(
        'ritual_get_13LineChartItem19m_pointLabelsFormat',
    )

  @m_pointLabelsFont.GET
  def _getM_pointLabelsFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont LineChartItem::m_pointLabelsFont' in place:
    what it gives stands for the member itself, and a change made through it
    changes this LineChartItem. It keeps this object alive while it is held.
    """
    #  reads the data member QFont LineChartItem::m_pointLabelsFont
    address = self.uglySide.call(
        'ritual_get_13LineChartItem17m_pointLabelsFont',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_pointLabelsColor.GET
  def _getM_pointLabelsColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor LineChartItem::m_pointLabelsColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this LineChartItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QColor LineChartItem::m_pointLabelsColor
    address = self.uglySide.call(
        'ritual_get_13LineChartItem18m_pointLabelsColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_pointLabelsClipping.GET
  def _getM_pointLabelsClipping(self) -> bool:
    """
    Reads Qt's data member 'bool LineChartItem::m_pointLabelsClipping'.
    """
    #  reads the data member bool LineChartItem::m_pointLabelsClipping
    return self.uglySide.call(
        'ritual_get_13LineChartItem21m_pointLabelsClipping',
    )

  @m_lastMousePos.GET
  def _getM_lastMousePos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF LineChartItem::m_lastMousePos' in place:
    what it gives stands for the member itself, and a change made through it
    changes this LineChartItem. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF LineChartItem::m_lastMousePos
    address = self.uglySide.call(
        'ritual_get_13LineChartItem14m_lastMousePos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_lastHoveredMatchedPos.GET
  def _getM_lastHoveredMatchedPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF LineChartItem::m_lastHoveredMatchedPos'
    in place: what it gives stands for the member itself, and a change made
    through it changes this LineChartItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QPointF LineChartItem::m_lastHoveredMatchedPos
    address = self.uglySide.call(
        'ritual_get_13LineChartItem23m_lastHoveredMatchedPos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_mousePressed.GET
  def _getM_mousePressed(self) -> bool:
    """
    Reads Qt's data member 'bool LineChartItem::m_mousePressed'.
    """
    #  reads the data member bool LineChartItem::m_mousePressed
    return self.uglySide.call('ritual_get_13LineChartItem14m_mousePressed')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *LineChartItem::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/linechartitem.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *LineChartItem::metaObject() const
    address = self.uglySide.call('ritual_ZNK13LineChartItem10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def boundingRect(self) -> QRectF:
    """
    Calls Qt's 'QRectF LineChartItem::boundingRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/linechartitem.html#boundingRect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF LineChartItem::boundingRect() const
    ritual = 'ritual_ZNK13LineChartItem12boundingRectEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13LineChartItem12boundingRectEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def shape(self) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath LineChartItem::shape() const'.

    Qt's own words: https://doc.qt.io/qt-6/linechartitem.html#shape

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath LineChartItem::shape() const
    ritual = 'ritual_ZNK13LineChartItem5shapeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13LineChartItem5shapeEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QPainterPath
    return QPainterPath._cuteOwning(address)

  def path(self) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath LineChartItem::path() const'.

    Qt's own words: https://doc.qt.io/qt-6/linechartitem.html#path

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath LineChartItem::path() const
    address = self.uglySide.call('ritual_ZNK13LineChartItem4pathEv')
    from ..QtGui import QPainterPath
    return QPainterPath._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_series.SET
  def _setM_series(self, value: QLineSeries) -> None:
    """
    Writes Qt's data member 'QLineSeries * LineChartItem::m_series'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QLineSeries
    if not isinstance(value, (QLineSeries, NoneType)):
      raise TypeException('m_series', value, QLineSeries, NoneType)
    #  writes the data member QLineSeries * LineChartItem::m_series
    self.uglySide.call(
        'ritual_set_13LineChartItem8m_series', self._addressOf(value),
    )

  @m_linePath.SET
  def _setM_linePath(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath LineChartItem::m_linePath'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('m_linePath', value, QPainterPath)
    #  writes the data member QPainterPath LineChartItem::m_linePath
    self.uglySide.call(
        'ritual_set_13LineChartItem10m_linePath', self._valueOf(value),
    )

  @m_linePathPolarRight.SET
  def _setM_linePathPolarRight(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath
    LineChartItem::m_linePathPolarRight'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('m_linePathPolarRight', value, QPainterPath)
    #  writes the data member QPainterPath
    #      LineChartItem::m_linePathPolarRight
    self.uglySide.call(
        'ritual_set_13LineChartItem20m_linePathPolarRight',
        self._valueOf(value),
    )

  @m_linePathPolarLeft.SET
  def _setM_linePathPolarLeft(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath
    LineChartItem::m_linePathPolarLeft'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('m_linePathPolarLeft', value, QPainterPath)
    #  writes the data member QPainterPath LineChartItem::m_linePathPolarLeft
    self.uglySide.call(
        'ritual_set_13LineChartItem19m_linePathPolarLeft',
        self._valueOf(value),
    )

  @m_fullPath.SET
  def _setM_fullPath(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath LineChartItem::m_fullPath'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('m_fullPath', value, QPainterPath)
    #  writes the data member QPainterPath LineChartItem::m_fullPath
    self.uglySide.call(
        'ritual_set_13LineChartItem10m_fullPath', self._valueOf(value),
    )

  @m_shapePath.SET
  def _setM_shapePath(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath LineChartItem::m_shapePath'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('m_shapePath', value, QPainterPath)
    #  writes the data member QPainterPath LineChartItem::m_shapePath
    self.uglySide.call(
        'ritual_set_13LineChartItem11m_shapePath', self._valueOf(value),
    )

  @m_linePoints.SET
  def _setM_linePoints(self, value: QList[QPointF]) -> None:
    """
    Writes Qt's data member 'QList<QPointF> LineChartItem::m_linePoints'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if isinstance(value, (list, tuple)):
      value = QList[QPointF](value)
    if not isinstance(value, QList[QPointF]):
      raise TypeException('m_linePoints', value, QList[QPointF])
    #  writes the data member QList<QPointF> LineChartItem::m_linePoints
    self.uglySide.call(
        'ritual_set_13LineChartItem12m_linePoints', self._valueOf(value),
    )

  @m_rect.SET
  def _setM_rect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF LineChartItem::m_rect'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_rect', value, QRectF)
    #  writes the data member QRectF LineChartItem::m_rect
    self.uglySide.call(
        'ritual_set_13LineChartItem6m_rect', self._valueOf(value),
    )

  @m_linePen.SET
  def _setM_linePen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen LineChartItem::m_linePen'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_linePen', value, QPen)
    #  writes the data member QPen LineChartItem::m_linePen
    self.uglySide.call(
        'ritual_set_13LineChartItem9m_linePen', self._valueOf(value),
    )

  @m_pointsVisible.SET
  def _setM_pointsVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool LineChartItem::m_pointsVisible'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pointsVisible', value, bool)
    #  writes the data member bool LineChartItem::m_pointsVisible
    self.uglySide.call('ritual_set_13LineChartItem15m_pointsVisible', value)

  @m_chartType.SET
  def _setM_chartType(self, value: QChart.ChartType) -> None:
    """
    Writes Qt's data member 'QChart::ChartType LineChartItem::m_chartType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QChart.ChartType):
      raise TypeException('m_chartType', value, QChart.ChartType)
    #  writes the data member QChart::ChartType LineChartItem::m_chartType
    self.uglySide.call(
        'ritual_set_13LineChartItem11m_chartType', value.value,
    )

  @m_pointLabelsVisible.SET
  def _setM_pointLabelsVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool LineChartItem::m_pointLabelsVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pointLabelsVisible', value, bool)
    #  writes the data member bool LineChartItem::m_pointLabelsVisible
    self.uglySide.call(
        'ritual_set_13LineChartItem20m_pointLabelsVisible', value,
    )

  @m_markerSize.SET
  def _setM_markerSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal LineChartItem::m_markerSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_markerSize', value, int, float)
    #  writes the data member qreal LineChartItem::m_markerSize
    self.uglySide.call('ritual_set_13LineChartItem12m_markerSize', value)

  @m_pointLabelsFormat.SET
  def _setM_pointLabelsFormat(self, value: str) -> None:
    """
    Writes Qt's data member 'QString LineChartItem::m_pointLabelsFormat'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_pointLabelsFormat', value, str)
    #  writes the data member QString LineChartItem::m_pointLabelsFormat
    self.uglySide.call(
        'ritual_set_13LineChartItem19m_pointLabelsFormat', value,
    )

  @m_pointLabelsFont.SET
  def _setM_pointLabelsFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont LineChartItem::m_pointLabelsFont'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_pointLabelsFont', value, QFont)
    #  writes the data member QFont LineChartItem::m_pointLabelsFont
    self.uglySide.call(
        'ritual_set_13LineChartItem17m_pointLabelsFont',
        self._valueOf(value),
    )

  @m_pointLabelsColor.SET
  def _setM_pointLabelsColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor LineChartItem::m_pointLabelsColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_pointLabelsColor', value, QColor)
    #  writes the data member QColor LineChartItem::m_pointLabelsColor
    self.uglySide.call(
        'ritual_set_13LineChartItem18m_pointLabelsColor',
        self._valueOf(value),
    )

  @m_pointLabelsClipping.SET
  def _setM_pointLabelsClipping(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool LineChartItem::m_pointLabelsClipping'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pointLabelsClipping', value, bool)
    #  writes the data member bool LineChartItem::m_pointLabelsClipping
    self.uglySide.call(
        'ritual_set_13LineChartItem21m_pointLabelsClipping', value,
    )

  @m_lastMousePos.SET
  def _setM_lastMousePos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF LineChartItem::m_lastMousePos'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_lastMousePos', value, QPointF)
    #  writes the data member QPointF LineChartItem::m_lastMousePos
    self.uglySide.call(
        'ritual_set_13LineChartItem14m_lastMousePos',
        self._valueOf(value, 'QPointF'),
    )

  @m_lastHoveredMatchedPos.SET
  def _setM_lastHoveredMatchedPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF LineChartItem::m_lastHoveredMatchedPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_lastHoveredMatchedPos', value, QPointF)
    #  writes the data member QPointF LineChartItem::m_lastHoveredMatchedPos
    self.uglySide.call(
        'ritual_set_13LineChartItem23m_lastHoveredMatchedPos',
        self._valueOf(value, 'QPointF'),
    )

  @m_mousePressed.SET
  def _setM_mousePressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool LineChartItem::m_mousePressed'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mousePressed', value, bool)
    #  writes the data member bool LineChartItem::m_mousePressed
    self.uglySide.call('ritual_set_13LineChartItem14m_mousePressed', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QLineSeries)
  @overload(NoneType)
  @overload(QLineSeries, QGraphicsItem)
  @overload(QLineSeries, NoneType)
  @overload(NoneType, QGraphicsItem)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      series: Optional[QLineSeries],
      item: Optional[QGraphicsItem] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'LineChartItem::LineChartItem(QLineSeries
    *series, QGraphicsItem *item)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/linechartitem.html#LineChartItem

    Parameters
    ----------

    series : Optional[QLineSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  LineChartItem::LineChartItem(QLineSeries *series, QGraphicsItem *item)
    self._noteCreation(LineChartItem, lambda: Rituals.callFrom(
        'QtCharts',
        'ritual_ZN13LineChartItemC1EP11QLineSeriesP13QGraphicsItem',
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
    Calls Qt's 'void LineChartItem::paint(QPainter *painter, const
    QStyleOptionGraphicsItem *option, QWidget *widget)'.

    Qt's own words: https://doc.qt.io/qt-6/linechartitem.html#paint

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
    #  void LineChartItem::paint(QPainter *painter, const
    #      QStyleOptionGraphicsItem *option, QWidget *widget)
    ritual = (
        'ritual_ZN13LineChartItem5paintEP8QPainterPK24QStyleOptionGraphicsI'
        'temP7QWidget')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13LineChartItem5paintEP8QPainterPK24QStyleOptionGra'
          'phicsItemP7QWidget')
    self.uglySide.call(
        ritual,
        self._addressOf(painter), self._addressOf(option),
        self._addressOf(widget),
    )

  def handleSeriesUpdated(self) -> None:
    """
    Calls Qt's 'void LineChartItem::handleSeriesUpdated()'.

    Qt's own words:
    https://doc.qt.io/qt-6/linechartitem.html#handleSeriesUpdated
    """
    #  void LineChartItem::handleSeriesUpdated()
    ritual = 'ritual_ZN13LineChartItem19handleSeriesUpdatedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13LineChartItem19handleSeriesUpdatedEv'
    self.uglySide.call(ritual)

  def updateGeometry(self) -> None:
    """
    Calls Qt's 'void LineChartItem::updateGeometry()'.

    Qt's own words: https://doc.qt.io/qt-6/linechartitem.html#updateGeometry
    """
    #  void LineChartItem::updateGeometry()
    ritual = 'ritual_ZN13LineChartItem14updateGeometryEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13LineChartItem14updateGeometryEv'
    self.uglySide.call(ritual)

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def mousePressEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void LineChartItem::mousePressEvent(QGraphicsSceneMouseEvent
    *event)'.

    Qt's own words: https://doc.qt.io/qt-6/linechartitem.html#mousePressEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void LineChartItem::mousePressEvent(QGraphicsSceneMouseEvent *event)
    ritual = (
        'ritual_ZN13LineChartItem15mousePressEventEP24QGraphicsSceneMouseEv'
        'ent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13LineChartItem15mousePressEventEP24QGraphicsSceneM'
          'ouseEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneHoverEvent)
  @overload(NoneType)
  def hoverEnterEvent(
      self,
      event: Optional[QGraphicsSceneHoverEvent],
  ) -> None:
    """
    Calls Qt's 'void LineChartItem::hoverEnterEvent(QGraphicsSceneHoverEvent
    *event)'.

    Qt's own words: https://doc.qt.io/qt-6/linechartitem.html#hoverEnterEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneHoverEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void LineChartItem::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
    ritual = (
        'ritual_ZN13LineChartItem15hoverEnterEventEP24QGraphicsSceneHoverEv'
        'ent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13LineChartItem15hoverEnterEventEP24QGraphicsSceneH'
          'overEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneHoverEvent)
  @overload(NoneType)
  def hoverMoveEvent(
      self,
      event: Optional[QGraphicsSceneHoverEvent],
  ) -> None:
    """
    Calls Qt's 'void LineChartItem::hoverMoveEvent(QGraphicsSceneHoverEvent
    *event)'.

    Qt's own words: https://doc.qt.io/qt-6/linechartitem.html#hoverMoveEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneHoverEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void LineChartItem::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
    ritual = (
        'ritual_ZN13LineChartItem14hoverMoveEventEP24QGraphicsSceneHoverEve'
        'nt')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13LineChartItem14hoverMoveEventEP24QGraphicsSceneHo'
          'verEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneHoverEvent)
  @overload(NoneType)
  def hoverLeaveEvent(
      self,
      event: Optional[QGraphicsSceneHoverEvent],
  ) -> None:
    """
    Calls Qt's 'void LineChartItem::hoverLeaveEvent(QGraphicsSceneHoverEvent
    *event)'.

    Qt's own words: https://doc.qt.io/qt-6/linechartitem.html#hoverLeaveEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneHoverEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void LineChartItem::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
    ritual = (
        'ritual_ZN13LineChartItem15hoverLeaveEventEP24QGraphicsSceneHoverEv'
        'ent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13LineChartItem15hoverLeaveEventEP24QGraphicsSceneH'
          'overEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def mouseReleaseEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void
    LineChartItem::mouseReleaseEvent(QGraphicsSceneMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/linechartitem.html#mouseReleaseEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void LineChartItem::mouseReleaseEvent(QGraphicsSceneMouseEvent *event)
    ritual = (
        'ritual_ZN13LineChartItem17mouseReleaseEventEP24QGraphicsSceneMouse'
        'Event')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13LineChartItem17mouseReleaseEventEP24QGraphicsScen'
          'eMouseEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def mouseDoubleClickEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void
    LineChartItem::mouseDoubleClickEvent(QGraphicsSceneMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/linechartitem.html#mouseDoubleClickEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void LineChartItem::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
    #      *event)
    ritual = (
        'ritual_ZN13LineChartItem21mouseDoubleClickEventEP24QGraphicsSceneM'
        'ouseEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13LineChartItem21mouseDoubleClickEventEP24QGraphics'
          'SceneMouseEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  def suppressPoints(self) -> None:
    """
    Calls Qt's 'void LineChartItem::suppressPoints()'.

    Qt's own words: https://doc.qt.io/qt-6/linechartitem.html#suppressPoints
    """
    #  void LineChartItem::suppressPoints()
    self.uglySide.call('ritual_ZN13LineChartItem14suppressPointsEv')

  @overload(QChart.ChartType)
  def forceChartType(self, chartType: QChart.ChartType) -> None:
    """
    Calls Qt's 'void LineChartItem::forceChartType(QChart::ChartType
    chartType)'.

    Qt's own words: https://doc.qt.io/qt-6/linechartitem.html#forceChartType

    Parameters
    ----------

    chartType : QChart.ChartType
      Passed on as its number.
    """
    #  void LineChartItem::forceChartType(QChart::ChartType chartType)
    self.uglySide.call(
        'ritual_ZN13LineChartItem14forceChartTypeEN6QChart9ChartTypeE',
        chartType.value,
    )
