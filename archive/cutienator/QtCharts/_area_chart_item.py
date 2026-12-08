"""
AreaChartItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/areachartitem_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means AreaChartItem to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtWidgets import QGraphicsItem
from . import ChartItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QPointF, QRectF
  from ..QtGui import QPainter, QPainterPath
  from ..QtWidgets import QGraphicsSceneHoverEvent, QGraphicsSceneMouseEvent
  from ..QtWidgets import QStyleOptionGraphicsItem, QWidget
  from . import ChartPresenter, LineChartItem, QAreaSeries, QLineSeries
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  ChartPresenter = WAIT['ChartPresenter']
  LineChartItem = WAIT['LineChartItem']
  QAreaSeries = WAIT['QtCharts:QAreaSeries']
  QGraphicsSceneHoverEvent = WAIT['QGraphicsSceneHoverEvent']
  QGraphicsSceneMouseEvent = WAIT['QGraphicsSceneMouseEvent']
  QLineSeries = WAIT['QtCharts:QLineSeries']
  QPainter = WAIT['QPainter']
  QPointF = WAIT['QPointF']
  QStyleOptionGraphicsItem = WAIT['QStyleOptionGraphicsItem']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class AreaChartItem(ChartItem):
  """
  The cute side of Qt's AreaChartItem: a plain Python object standing in
  front of one C++ AreaChartItem.

  It is built on the cute 'ChartItem', as Qt's AreaChartItem is built on Qt's
  ChartItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's AreaChartItem that has a ritual and that Python can
  call so far, 25 names in all: 'metaObject', 'tr', 'boundingRect', 'paint',
  'shape', 'upperLineItem', 'lowerLineItem', 'updatePath', 'setPresenter',
  'series', 'setUpperSeries', 'setLowerSeries', 'mousePressEvent',
  'hoverEnterEvent', 'hoverLeaveEvent', 'mouseReleaseEvent',
  'mouseDoubleClickEvent', 'clicked', 'hovered', 'pressed', 'released',
  'doubleClicked', 'handleUpdated', 'handleDomainUpdated',
  'fixEdgeSeriesDomain'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's AreaChartItem that Python can read are
  attributes, 16 in all: 'm_series', 'm_upper', 'm_lower', 'm_path',
  'm_rect', 'm_linePen', 'm_pointPen', 'm_brush', 'm_pointsVisible',
  'm_pointLabelsVisible', 'm_pointLabelsFormat', 'm_pointLabelsFont',
  'm_pointLabelsColor', 'm_pointLabelsClipping', 'm_lastMousePos',
  'm_mousePressed'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *AreaChartItem::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int AreaChartItem::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'AreaChartItem::~AreaChartItem()': the destructor: Python never
    removes a C++ AreaChartItem.

  What has no ritual
  ------------------

  2 of the 31 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ AreaChartItem is created at the first use, not by
    'AreaChartItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ AreaChartItem.
  - Qt tells when it has removed the C++ AreaChartItem. Every call on the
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
    Calls Qt's 'QString AreaChartItem::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/areachartitem.html#tr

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
    #  QString AreaChartItem::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN13AreaChartItem2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'AreaChartItem'
  #  The signals Qt declares in AreaChartItem, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = (
      'clicked', 'hovered', 'pressed', 'released', 'doubleClicked',
  )

  #  What C++ makes a AreaChartItem of, unasked, where a AreaChartItem is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a AreaChartItem is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QAreaSeries',)

  #  A C++ AreaChartItem Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_AreaChartItem'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's AreaChartItem, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_series = Field()
  m_upper = Field()
  m_lower = Field()
  m_path = Field()
  m_rect = Field()
  m_linePen = Field()
  m_pointPen = Field()
  m_brush = Field()
  m_pointsVisible = Field()
  m_pointLabelsVisible = Field()
  m_pointLabelsFormat = Field()
  m_pointLabelsFont = Field()
  m_pointLabelsColor = Field()
  m_pointLabelsClipping = Field()
  m_lastMousePos = Field()
  m_mousePressed = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_series.GET
  def _getM_series(self) -> Optional[QAreaSeries]:
    """
    Reads Qt's data member 'QAreaSeries * AreaChartItem::m_series'.
    """
    #  reads the data member QAreaSeries * AreaChartItem::m_series
    address = self.uglySide.call('ritual_get_13AreaChartItem8m_series')
    from . import QAreaSeries
    return QAreaSeries._cuteAt(address)

  @m_upper.GET
  def _getM_upper(self) -> Optional[LineChartItem]:
    """
    Reads Qt's data member 'LineChartItem * AreaChartItem::m_upper'.
    """
    #  reads the data member LineChartItem * AreaChartItem::m_upper
    address = self.uglySide.call('ritual_get_13AreaChartItem7m_upper')
    from . import LineChartItem
    return LineChartItem._cuteAt(address)

  @m_lower.GET
  def _getM_lower(self) -> Optional[LineChartItem]:
    """
    Reads Qt's data member 'LineChartItem * AreaChartItem::m_lower'.
    """
    #  reads the data member LineChartItem * AreaChartItem::m_lower
    address = self.uglySide.call('ritual_get_13AreaChartItem7m_lower')
    from . import LineChartItem
    return LineChartItem._cuteAt(address)

  @m_path.GET
  def _getM_path(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath AreaChartItem::m_path' in place:
    what it gives stands for the member itself, and a change made through it
    changes this AreaChartItem. It keeps this object alive while it is held.
    """
    #  reads the data member QPainterPath AreaChartItem::m_path
    address = self.uglySide.call('ritual_get_13AreaChartItem6m_path')
    from ..QtGui import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @m_rect.GET
  def _getM_rect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF AreaChartItem::m_rect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this AreaChartItem. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF AreaChartItem::m_rect
    address = self.uglySide.call('ritual_get_13AreaChartItem6m_rect')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_linePen.GET
  def _getM_linePen(self) -> QPen:
    """
    Reads Qt's data member 'QPen AreaChartItem::m_linePen' in place: what it
    gives stands for the member itself, and a change made through it changes
    this AreaChartItem. It keeps this object alive while it is held.
    """
    #  reads the data member QPen AreaChartItem::m_linePen
    address = self.uglySide.call('ritual_get_13AreaChartItem9m_linePen')
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_pointPen.GET
  def _getM_pointPen(self) -> QPen:
    """
    Reads Qt's data member 'QPen AreaChartItem::m_pointPen' in place: what it
    gives stands for the member itself, and a change made through it changes
    this AreaChartItem. It keeps this object alive while it is held.
    """
    #  reads the data member QPen AreaChartItem::m_pointPen
    address = self.uglySide.call('ritual_get_13AreaChartItem10m_pointPen')
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_brush.GET
  def _getM_brush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush AreaChartItem::m_brush' in place: what it
    gives stands for the member itself, and a change made through it changes
    this AreaChartItem. It keeps this object alive while it is held.
    """
    #  reads the data member QBrush AreaChartItem::m_brush
    address = self.uglySide.call('ritual_get_13AreaChartItem7m_brush')
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @m_pointsVisible.GET
  def _getM_pointsVisible(self) -> bool:
    """
    Reads Qt's data member 'bool AreaChartItem::m_pointsVisible'.
    """
    #  reads the data member bool AreaChartItem::m_pointsVisible
    return self.uglySide.call('ritual_get_13AreaChartItem15m_pointsVisible')

  @m_pointLabelsVisible.GET
  def _getM_pointLabelsVisible(self) -> bool:
    """
    Reads Qt's data member 'bool AreaChartItem::m_pointLabelsVisible'.
    """
    #  reads the data member bool AreaChartItem::m_pointLabelsVisible
    return self.uglySide.call(
        'ritual_get_13AreaChartItem20m_pointLabelsVisible',
    )

  @m_pointLabelsFormat.GET
  def _getM_pointLabelsFormat(self) -> str:
    """
    Reads Qt's data member 'QString AreaChartItem::m_pointLabelsFormat'.
    """
    #  reads the data member QString AreaChartItem::m_pointLabelsFormat
    return self.uglySide.call(
        'ritual_get_13AreaChartItem19m_pointLabelsFormat',
    )

  @m_pointLabelsFont.GET
  def _getM_pointLabelsFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont AreaChartItem::m_pointLabelsFont' in place:
    what it gives stands for the member itself, and a change made through it
    changes this AreaChartItem. It keeps this object alive while it is held.
    """
    #  reads the data member QFont AreaChartItem::m_pointLabelsFont
    address = self.uglySide.call(
        'ritual_get_13AreaChartItem17m_pointLabelsFont',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_pointLabelsColor.GET
  def _getM_pointLabelsColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor AreaChartItem::m_pointLabelsColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this AreaChartItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QColor AreaChartItem::m_pointLabelsColor
    address = self.uglySide.call(
        'ritual_get_13AreaChartItem18m_pointLabelsColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_pointLabelsClipping.GET
  def _getM_pointLabelsClipping(self) -> bool:
    """
    Reads Qt's data member 'bool AreaChartItem::m_pointLabelsClipping'.
    """
    #  reads the data member bool AreaChartItem::m_pointLabelsClipping
    return self.uglySide.call(
        'ritual_get_13AreaChartItem21m_pointLabelsClipping',
    )

  @m_lastMousePos.GET
  def _getM_lastMousePos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF AreaChartItem::m_lastMousePos' in place:
    what it gives stands for the member itself, and a change made through it
    changes this AreaChartItem. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF AreaChartItem::m_lastMousePos
    address = self.uglySide.call(
        'ritual_get_13AreaChartItem14m_lastMousePos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_mousePressed.GET
  def _getM_mousePressed(self) -> bool:
    """
    Reads Qt's data member 'bool AreaChartItem::m_mousePressed'.
    """
    #  reads the data member bool AreaChartItem::m_mousePressed
    return self.uglySide.call('ritual_get_13AreaChartItem14m_mousePressed')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *AreaChartItem::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/areachartitem.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *AreaChartItem::metaObject() const
    address = self.uglySide.call('ritual_ZNK13AreaChartItem10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def boundingRect(self) -> QRectF:
    """
    Calls Qt's 'QRectF AreaChartItem::boundingRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/areachartitem.html#boundingRect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF AreaChartItem::boundingRect() const
    ritual = 'ritual_ZNK13AreaChartItem12boundingRectEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13AreaChartItem12boundingRectEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def shape(self) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath AreaChartItem::shape() const'.

    Qt's own words: https://doc.qt.io/qt-6/areachartitem.html#shape

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath AreaChartItem::shape() const
    ritual = 'ritual_ZNK13AreaChartItem5shapeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13AreaChartItem5shapeEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QPainterPath
    return QPainterPath._cuteOwning(address)

  def upperLineItem(self) -> Optional[LineChartItem]:
    """
    Calls Qt's 'LineChartItem *AreaChartItem::upperLineItem() const'.

    Qt's own words: https://doc.qt.io/qt-6/areachartitem.html#upperLineItem

    Returns
    -------

    Optional[LineChartItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  LineChartItem *AreaChartItem::upperLineItem() const
    address = self.uglySide.call(
        'ritual_ZNK13AreaChartItem13upperLineItemEv',
    )
    from . import LineChartItem
    return LineChartItem._cuteAt(address)

  def lowerLineItem(self) -> Optional[LineChartItem]:
    """
    Calls Qt's 'LineChartItem *AreaChartItem::lowerLineItem() const'.

    Qt's own words: https://doc.qt.io/qt-6/areachartitem.html#lowerLineItem

    Returns
    -------

    Optional[LineChartItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  LineChartItem *AreaChartItem::lowerLineItem() const
    address = self.uglySide.call(
        'ritual_ZNK13AreaChartItem13lowerLineItemEv',
    )
    from . import LineChartItem
    return LineChartItem._cuteAt(address)

  def series(self) -> Optional[QAreaSeries]:
    """
    Calls Qt's 'QAreaSeries *AreaChartItem::series() const'.

    Qt's own words: https://doc.qt.io/qt-6/areachartitem.html#series

    Returns
    -------

    Optional[QAreaSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAreaSeries *AreaChartItem::series() const
    address = self.uglySide.call('ritual_ZNK13AreaChartItem6seriesEv')
    from . import QAreaSeries
    return QAreaSeries._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_series.SET
  def _setM_series(self, value: QAreaSeries) -> None:
    """
    Writes Qt's data member 'QAreaSeries * AreaChartItem::m_series'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QAreaSeries
    if not isinstance(value, (QAreaSeries, NoneType)):
      raise TypeException('m_series', value, QAreaSeries, NoneType)
    #  writes the data member QAreaSeries * AreaChartItem::m_series
    self.uglySide.call(
        'ritual_set_13AreaChartItem8m_series', self._addressOf(value),
    )

  @m_upper.SET
  def _setM_upper(self, value: LineChartItem) -> None:
    """
    Writes Qt's data member 'LineChartItem * AreaChartItem::m_upper'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import LineChartItem
    if not isinstance(value, (LineChartItem, NoneType)):
      raise TypeException('m_upper', value, LineChartItem, NoneType)
    #  writes the data member LineChartItem * AreaChartItem::m_upper
    self.uglySide.call(
        'ritual_set_13AreaChartItem7m_upper', self._addressOf(value),
    )

  @m_lower.SET
  def _setM_lower(self, value: LineChartItem) -> None:
    """
    Writes Qt's data member 'LineChartItem * AreaChartItem::m_lower'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import LineChartItem
    if not isinstance(value, (LineChartItem, NoneType)):
      raise TypeException('m_lower', value, LineChartItem, NoneType)
    #  writes the data member LineChartItem * AreaChartItem::m_lower
    self.uglySide.call(
        'ritual_set_13AreaChartItem7m_lower', self._addressOf(value),
    )

  @m_path.SET
  def _setM_path(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath AreaChartItem::m_path'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('m_path', value, QPainterPath)
    #  writes the data member QPainterPath AreaChartItem::m_path
    self.uglySide.call(
        'ritual_set_13AreaChartItem6m_path', self._valueOf(value),
    )

  @m_rect.SET
  def _setM_rect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF AreaChartItem::m_rect'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_rect', value, QRectF)
    #  writes the data member QRectF AreaChartItem::m_rect
    self.uglySide.call(
        'ritual_set_13AreaChartItem6m_rect', self._valueOf(value),
    )

  @m_linePen.SET
  def _setM_linePen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen AreaChartItem::m_linePen'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_linePen', value, QPen)
    #  writes the data member QPen AreaChartItem::m_linePen
    self.uglySide.call(
        'ritual_set_13AreaChartItem9m_linePen', self._valueOf(value),
    )

  @m_pointPen.SET
  def _setM_pointPen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen AreaChartItem::m_pointPen'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_pointPen', value, QPen)
    #  writes the data member QPen AreaChartItem::m_pointPen
    self.uglySide.call(
        'ritual_set_13AreaChartItem10m_pointPen', self._valueOf(value),
    )

  @m_brush.SET
  def _setM_brush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush AreaChartItem::m_brush'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('m_brush', value, QBrush)
    #  writes the data member QBrush AreaChartItem::m_brush
    self.uglySide.call(
        'ritual_set_13AreaChartItem7m_brush', self._valueOf(value),
    )

  @m_pointsVisible.SET
  def _setM_pointsVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool AreaChartItem::m_pointsVisible'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pointsVisible', value, bool)
    #  writes the data member bool AreaChartItem::m_pointsVisible
    self.uglySide.call('ritual_set_13AreaChartItem15m_pointsVisible', value)

  @m_pointLabelsVisible.SET
  def _setM_pointLabelsVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool AreaChartItem::m_pointLabelsVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pointLabelsVisible', value, bool)
    #  writes the data member bool AreaChartItem::m_pointLabelsVisible
    self.uglySide.call(
        'ritual_set_13AreaChartItem20m_pointLabelsVisible', value,
    )

  @m_pointLabelsFormat.SET
  def _setM_pointLabelsFormat(self, value: str) -> None:
    """
    Writes Qt's data member 'QString AreaChartItem::m_pointLabelsFormat'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_pointLabelsFormat', value, str)
    #  writes the data member QString AreaChartItem::m_pointLabelsFormat
    self.uglySide.call(
        'ritual_set_13AreaChartItem19m_pointLabelsFormat', value,
    )

  @m_pointLabelsFont.SET
  def _setM_pointLabelsFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont AreaChartItem::m_pointLabelsFont'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_pointLabelsFont', value, QFont)
    #  writes the data member QFont AreaChartItem::m_pointLabelsFont
    self.uglySide.call(
        'ritual_set_13AreaChartItem17m_pointLabelsFont',
        self._valueOf(value),
    )

  @m_pointLabelsColor.SET
  def _setM_pointLabelsColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor AreaChartItem::m_pointLabelsColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_pointLabelsColor', value, QColor)
    #  writes the data member QColor AreaChartItem::m_pointLabelsColor
    self.uglySide.call(
        'ritual_set_13AreaChartItem18m_pointLabelsColor',
        self._valueOf(value),
    )

  @m_pointLabelsClipping.SET
  def _setM_pointLabelsClipping(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool AreaChartItem::m_pointLabelsClipping'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pointLabelsClipping', value, bool)
    #  writes the data member bool AreaChartItem::m_pointLabelsClipping
    self.uglySide.call(
        'ritual_set_13AreaChartItem21m_pointLabelsClipping', value,
    )

  @m_lastMousePos.SET
  def _setM_lastMousePos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF AreaChartItem::m_lastMousePos'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_lastMousePos', value, QPointF)
    #  writes the data member QPointF AreaChartItem::m_lastMousePos
    self.uglySide.call(
        'ritual_set_13AreaChartItem14m_lastMousePos',
        self._valueOf(value, 'QPointF'),
    )

  @m_mousePressed.SET
  def _setM_mousePressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool AreaChartItem::m_mousePressed'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mousePressed', value, bool)
    #  writes the data member bool AreaChartItem::m_mousePressed
    self.uglySide.call('ritual_set_13AreaChartItem14m_mousePressed', value)

  @overload(ChartPresenter)
  @overload(NoneType)
  def setPresenter(self, presenter: Optional[ChartPresenter]) -> None:
    """
    Calls Qt's 'void AreaChartItem::setPresenter(ChartPresenter *presenter)'.

    Qt's own words: https://doc.qt.io/qt-6/areachartitem.html#setPresenter

    Parameters
    ----------

    presenter : Optional[ChartPresenter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void AreaChartItem::setPresenter(ChartPresenter *presenter)
    ritual = 'ritual_ZN13AreaChartItem12setPresenterEP14ChartPresenter'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13AreaChartItem12setPresenterEP14ChartPresenter'
    self.uglySide.call(ritual, self._addressOf(presenter))

  @overload(QLineSeries)
  @overload(NoneType)
  def setUpperSeries(self, series: Optional[QLineSeries]) -> None:
    """
    Calls Qt's 'void AreaChartItem::setUpperSeries(QLineSeries *series)'.

    Qt's own words: https://doc.qt.io/qt-6/areachartitem.html#setUpperSeries

    Parameters
    ----------

    series : Optional[QLineSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void AreaChartItem::setUpperSeries(QLineSeries *series)
    self.uglySide.call(
        'ritual_ZN13AreaChartItem14setUpperSeriesEP11QLineSeries',
        self._addressOf(series),
    )

  @overload(QLineSeries)
  @overload(NoneType)
  def setLowerSeries(self, series: Optional[QLineSeries]) -> None:
    """
    Calls Qt's 'void AreaChartItem::setLowerSeries(QLineSeries *series)'.

    Qt's own words: https://doc.qt.io/qt-6/areachartitem.html#setLowerSeries

    Parameters
    ----------

    series : Optional[QLineSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void AreaChartItem::setLowerSeries(QLineSeries *series)
    self.uglySide.call(
        'ritual_ZN13AreaChartItem14setLowerSeriesEP11QLineSeries',
        self._addressOf(series),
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

  @overload(QAreaSeries)
  @overload(NoneType)
  @overload(QAreaSeries, QGraphicsItem)
  @overload(QAreaSeries, NoneType)
  @overload(NoneType, QGraphicsItem)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      areaSeries: Optional[QAreaSeries],
      item: Optional[QGraphicsItem] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'AreaChartItem::AreaChartItem(QAreaSeries
    *areaSeries, QGraphicsItem *item)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/areachartitem.html#AreaChartItem

    Parameters
    ----------

    areaSeries : Optional[QAreaSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  AreaChartItem::AreaChartItem(QAreaSeries *areaSeries, QGraphicsItem
    #      *item)
    self._noteCreation(AreaChartItem, lambda: Rituals.callFrom(
        'QtCharts',
        'ritual_ZN13AreaChartItemC1EP11QAreaSeriesP13QGraphicsItem',
        self._addressOf(areaSeries), self._addressOf(item, 'QGraphicsItem'),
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
    Calls Qt's 'void AreaChartItem::paint(QPainter *painter, const
    QStyleOptionGraphicsItem *option, QWidget *widget)'.

    Qt's own words: https://doc.qt.io/qt-6/areachartitem.html#paint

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
    #  void AreaChartItem::paint(QPainter *painter, const
    #      QStyleOptionGraphicsItem *option, QWidget *widget)
    ritual = (
        'ritual_ZN13AreaChartItem5paintEP8QPainterPK24QStyleOptionGraphicsI'
        'temP7QWidget')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13AreaChartItem5paintEP8QPainterPK24QStyleOptionGra'
          'phicsItemP7QWidget')
    self.uglySide.call(
        ritual,
        self._addressOf(painter), self._addressOf(option),
        self._addressOf(widget),
    )

  def updatePath(self) -> None:
    """
    Calls Qt's 'void AreaChartItem::updatePath()'.

    Qt's own words: https://doc.qt.io/qt-6/areachartitem.html#updatePath
    """
    #  void AreaChartItem::updatePath()
    self.uglySide.call('ritual_ZN13AreaChartItem10updatePathEv')

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def mousePressEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void AreaChartItem::mousePressEvent(QGraphicsSceneMouseEvent
    *event)'.

    Qt's own words: https://doc.qt.io/qt-6/areachartitem.html#mousePressEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void AreaChartItem::mousePressEvent(QGraphicsSceneMouseEvent *event)
    ritual = (
        'ritual_ZN13AreaChartItem15mousePressEventEP24QGraphicsSceneMouseEv'
        'ent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13AreaChartItem15mousePressEventEP24QGraphicsSceneM'
          'ouseEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneHoverEvent)
  @overload(NoneType)
  def hoverEnterEvent(
      self,
      event: Optional[QGraphicsSceneHoverEvent],
  ) -> None:
    """
    Calls Qt's 'void AreaChartItem::hoverEnterEvent(QGraphicsSceneHoverEvent
    *event)'.

    Qt's own words: https://doc.qt.io/qt-6/areachartitem.html#hoverEnterEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneHoverEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void AreaChartItem::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
    ritual = (
        'ritual_ZN13AreaChartItem15hoverEnterEventEP24QGraphicsSceneHoverEv'
        'ent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13AreaChartItem15hoverEnterEventEP24QGraphicsSceneH'
          'overEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneHoverEvent)
  @overload(NoneType)
  def hoverLeaveEvent(
      self,
      event: Optional[QGraphicsSceneHoverEvent],
  ) -> None:
    """
    Calls Qt's 'void AreaChartItem::hoverLeaveEvent(QGraphicsSceneHoverEvent
    *event)'.

    Qt's own words: https://doc.qt.io/qt-6/areachartitem.html#hoverLeaveEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneHoverEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void AreaChartItem::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
    ritual = (
        'ritual_ZN13AreaChartItem15hoverLeaveEventEP24QGraphicsSceneHoverEv'
        'ent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13AreaChartItem15hoverLeaveEventEP24QGraphicsSceneH'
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
    AreaChartItem::mouseReleaseEvent(QGraphicsSceneMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/areachartitem.html#mouseReleaseEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void AreaChartItem::mouseReleaseEvent(QGraphicsSceneMouseEvent *event)
    ritual = (
        'ritual_ZN13AreaChartItem17mouseReleaseEventEP24QGraphicsSceneMouse'
        'Event')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13AreaChartItem17mouseReleaseEventEP24QGraphicsScen'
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
    AreaChartItem::mouseDoubleClickEvent(QGraphicsSceneMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/areachartitem.html#mouseDoubleClickEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void AreaChartItem::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
    #      *event)
    ritual = (
        'ritual_ZN13AreaChartItem21mouseDoubleClickEventEP24QGraphicsSceneM'
        'ouseEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13AreaChartItem21mouseDoubleClickEventEP24QGraphics'
          'SceneMouseEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QPointF)
  def clicked(self, point: QPointF) -> None:
    """
    Calls Qt's 'void AreaChartItem::clicked(const QPointF &point)'.

    Qt's own words: https://doc.qt.io/qt-6/areachartitem.html#clicked

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void AreaChartItem::clicked(const QPointF &point)
    self.uglySide.call(
        'ritual_ZN13AreaChartItem7clickedERK7QPointF',
        self._valueOf(point, 'QPointF'),
    )

  @overload(QPointF, bool)
  def hovered(self, point: QPointF, state: bool) -> None:
    """
    Calls Qt's 'void AreaChartItem::hovered(const QPointF &point, bool
    state)'.

    Qt's own words: https://doc.qt.io/qt-6/areachartitem.html#hovered

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    state : bool
      Passed on as it is.
    """
    #  void AreaChartItem::hovered(const QPointF &point, bool state)
    self.uglySide.call(
        'ritual_ZN13AreaChartItem7hoveredERK7QPointFb',
        self._valueOf(point, 'QPointF'), state,
    )

  @overload(QPointF)
  def pressed(self, point: QPointF) -> None:
    """
    Calls Qt's 'void AreaChartItem::pressed(const QPointF &point)'.

    Qt's own words: https://doc.qt.io/qt-6/areachartitem.html#pressed

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void AreaChartItem::pressed(const QPointF &point)
    self.uglySide.call(
        'ritual_ZN13AreaChartItem7pressedERK7QPointF',
        self._valueOf(point, 'QPointF'),
    )

  @overload(QPointF)
  def released(self, point: QPointF) -> None:
    """
    Calls Qt's 'void AreaChartItem::released(const QPointF &point)'.

    Qt's own words: https://doc.qt.io/qt-6/areachartitem.html#released

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void AreaChartItem::released(const QPointF &point)
    self.uglySide.call(
        'ritual_ZN13AreaChartItem8releasedERK7QPointF',
        self._valueOf(point, 'QPointF'),
    )

  @overload(QPointF)
  def doubleClicked(self, point: QPointF) -> None:
    """
    Calls Qt's 'void AreaChartItem::doubleClicked(const QPointF &point)'.

    Qt's own words: https://doc.qt.io/qt-6/areachartitem.html#doubleClicked

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void AreaChartItem::doubleClicked(const QPointF &point)
    self.uglySide.call(
        'ritual_ZN13AreaChartItem13doubleClickedERK7QPointF',
        self._valueOf(point, 'QPointF'),
    )

  def handleUpdated(self) -> None:
    """
    Calls Qt's 'void AreaChartItem::handleUpdated()'.

    Qt's own words: https://doc.qt.io/qt-6/areachartitem.html#handleUpdated
    """
    #  void AreaChartItem::handleUpdated()
    self.uglySide.call('ritual_ZN13AreaChartItem13handleUpdatedEv')

  def handleDomainUpdated(self) -> None:
    """
    Calls Qt's 'void AreaChartItem::handleDomainUpdated()'.

    Qt's own words:
    https://doc.qt.io/qt-6/areachartitem.html#handleDomainUpdated
    """
    #  void AreaChartItem::handleDomainUpdated()
    ritual = 'ritual_ZN13AreaChartItem19handleDomainUpdatedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13AreaChartItem19handleDomainUpdatedEv'
    self.uglySide.call(ritual)

  @overload(LineChartItem)
  @overload(NoneType)
  def fixEdgeSeriesDomain(self, edgeSeries: Optional[LineChartItem]) -> None:
    """
    Calls Qt's 'void AreaChartItem::fixEdgeSeriesDomain(LineChartItem
    *edgeSeries)'.

    Qt's own words:
    https://doc.qt.io/qt-6/areachartitem.html#fixEdgeSeriesDomain

    Parameters
    ----------

    edgeSeries : Optional[LineChartItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void AreaChartItem::fixEdgeSeriesDomain(LineChartItem *edgeSeries)
    self.uglySide.call(
        'ritual_ZN13AreaChartItem19fixEdgeSeriesDomainEP13LineChartItem',
        self._addressOf(edgeSeries),
    )
