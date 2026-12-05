"""
QLegendPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/qlegend_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QLegendPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QHash, QList, QObject
from . import QLegend

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QPointF
  from ..QtWidgets import QGraphicsItemGroup
  from . import ChartPresenter, QAbstractSeries, QChart, QLegendMarker
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  ChartPresenter = WAIT['ChartPresenter']
  QAbstractSeries = WAIT['QtCharts:QAbstractSeries']
  QChart = WAIT['QChart']
  QLegendMarker = WAIT['QLegendMarker']
  QPointF = WAIT['QPointF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QLegendPrivate(QObject):
  """
  The cute side of Qt's QLegendPrivate: a plain Python object standing in
  front of one C++ QLegendPrivate.

  It is built on the cute 'QObject', as Qt's QLegendPrivate is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QLegendPrivate that has a ritual and that Python can
  call so far, 20 names in all: 'metaObject', 'tr', 'setOffset', 'offset',
  'roundness', 'items', 'markers', 'maxMarkerWidth', 'relatedObject',
  'handleSeriesAdded', 'handleSeriesRemoved', 'handleSeriesVisibleChanged',
  'handleCountChanged', 'insertMarkerHelper', 'addMarkers',
  'removeMarkerHelper', 'removeMarkers', 'decorateMarker', 'decorateMarkers',
  'updateToolTips'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QLegendPrivate that Python can read are attributes, 21
  in all: 'q_ptr', 'm_presenter', 'm_layout', 'm_resizer', 'm_chart',
  'm_items', 'm_alignment', 'm_brush', 'm_pen', 'm_font', 'm_labelBrush',
  'm_diameter', 'm_attachedToChart', 'm_backgroundVisible',
  'm_reverseMarkers', 'm_showToolTips', 'm_interactive', 'm_markerShape',
  'm_markers', 'm_series', 'm_markerHash'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QLegendPrivate::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QLegendPrivate::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QLegendPrivate::~QLegendPrivate()': the destructor: Python never
    removes a C++ QLegendPrivate.

  What has no ritual
  ------------------

  2 of the 26 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QLegendPrivate is created at the first use, not by
    'QLegendPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QLegendPrivate.
  - Qt tells when it has removed the C++ QLegendPrivate. Every call on the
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
    Calls Qt's 'QString QLegendPrivate::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qlegendprivate.html#tr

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
    #  QString QLegendPrivate::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN14QLegendPrivate2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QLegendMarker)
  @overload(NoneType)
  def relatedObject(l: Optional[QLegendMarker]) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QLegendPrivate::relatedObject(const QLegendMarker
    *l)'.

    Qt's own words: https://doc.qt.io/qt-6/qlegendprivate.html#relatedObject

    Parameters
    ----------

    l : Optional[QLegendMarker]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QLegendPrivate::relatedObject(const QLegendMarker *l)
    address = Rituals.callFrom(
        'QtCharts',
        'ritual_ZN14QLegendPrivate13relatedObjectEPK13QLegendMarker',
        CuteMixin._addressOf(l),
    )
    return QObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLegendPrivate'

  #  A C++ QLegendPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QLegendPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLegendPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  m_presenter = Field()
  m_layout = Field()
  m_resizer = Field()
  m_chart = Field()
  m_items = Field()
  m_alignment = Field()
  m_brush = Field()
  m_pen = Field()
  m_font = Field()
  m_labelBrush = Field()
  m_diameter = Field()
  m_attachedToChart = Field()
  m_backgroundVisible = Field()
  m_reverseMarkers = Field()
  m_showToolTips = Field()
  m_interactive = Field()
  m_markerShape = Field()
  m_markers = Field()
  m_series = Field()
  m_markerHash = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QLegend]:
    """
    Reads Qt's data member 'QLegend * QLegendPrivate::q_ptr'.
    """
    #  reads the data member QLegend * QLegendPrivate::q_ptr
    address = self.uglySide.call('ritual_get_14QLegendPrivate5q_ptr')
    return QLegend._cuteAt(address)

  @m_presenter.GET
  def _getM_presenter(self) -> Optional[ChartPresenter]:
    """
    Reads Qt's data member 'ChartPresenter * QLegendPrivate::m_presenter'.
    """
    #  reads the data member ChartPresenter * QLegendPrivate::m_presenter
    address = self.uglySide.call('ritual_get_14QLegendPrivate11m_presenter')
    from . import ChartPresenter
    return ChartPresenter._cuteAt(address)

  @m_layout.GET
  def _getM_layout(self) -> Optional[LegendLayout]:
    """
    Reads Qt's data member 'LegendLayout * QLegendPrivate::m_layout'.
    """
    #  reads the data member LegendLayout * QLegendPrivate::m_layout
    address = self.uglySide.call('ritual_get_14QLegendPrivate8m_layout')
    from . import LegendLayout
    return LegendLayout._cuteAt(address)

  @m_resizer.GET
  def _getM_resizer(self) -> Optional[LegendMoveResizeHandler]:
    """
    Reads Qt's data member 'LegendMoveResizeHandler *
    QLegendPrivate::m_resizer'.
    """
    #  reads the data member LegendMoveResizeHandler *
    #      QLegendPrivate::m_resizer
    address = self.uglySide.call('ritual_get_14QLegendPrivate9m_resizer')
    from . import LegendMoveResizeHandler
    return LegendMoveResizeHandler._cuteAt(address)

  @m_chart.GET
  def _getM_chart(self) -> Optional[QChart]:
    """
    Reads Qt's data member 'QChart * QLegendPrivate::m_chart'.
    """
    #  reads the data member QChart * QLegendPrivate::m_chart
    address = self.uglySide.call('ritual_get_14QLegendPrivate7m_chart')
    from . import QChart
    return QChart._cuteAt(address)

  @m_items.GET
  def _getM_items(self) -> Optional[QGraphicsItemGroup]:
    """
    Reads Qt's data member 'QGraphicsItemGroup * QLegendPrivate::m_items'.
    """
    #  reads the data member QGraphicsItemGroup * QLegendPrivate::m_items
    address = self.uglySide.call('ritual_get_14QLegendPrivate7m_items')
    from ..QtWidgets import QGraphicsItemGroup
    return QGraphicsItemGroup._cuteAt(address)

  @m_alignment.GET
  def _getM_alignment(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment QLegendPrivate::m_alignment'.
    """
    #  reads the data member Qt::Alignment QLegendPrivate::m_alignment
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_14QLegendPrivate11m_alignment',
    ))

  @m_brush.GET
  def _getM_brush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QLegendPrivate::m_brush' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QLegendPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QBrush QLegendPrivate::m_brush
    address = self.uglySide.call('ritual_get_14QLegendPrivate7m_brush')
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @m_pen.GET
  def _getM_pen(self) -> QPen:
    """
    Reads Qt's data member 'QPen QLegendPrivate::m_pen' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QLegendPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPen QLegendPrivate::m_pen
    address = self.uglySide.call('ritual_get_14QLegendPrivate5m_pen')
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_font.GET
  def _getM_font(self) -> QFont:
    """
    Reads Qt's data member 'QFont QLegendPrivate::m_font' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QLegendPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QFont QLegendPrivate::m_font
    address = self.uglySide.call('ritual_get_14QLegendPrivate6m_font')
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_labelBrush.GET
  def _getM_labelBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QLegendPrivate::m_labelBrush' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QLegendPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QBrush QLegendPrivate::m_labelBrush
    address = self.uglySide.call('ritual_get_14QLegendPrivate12m_labelBrush')
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @m_diameter.GET
  def _getM_diameter(self) -> float:
    """
    Reads Qt's data member 'qreal QLegendPrivate::m_diameter'.
    """
    #  reads the data member qreal QLegendPrivate::m_diameter
    return self.uglySide.call('ritual_get_14QLegendPrivate10m_diameter')

  @m_attachedToChart.GET
  def _getM_attachedToChart(self) -> bool:
    """
    Reads Qt's data member 'bool QLegendPrivate::m_attachedToChart'.
    """
    #  reads the data member bool QLegendPrivate::m_attachedToChart
    return self.uglySide.call(
        'ritual_get_14QLegendPrivate17m_attachedToChart',
    )

  @m_backgroundVisible.GET
  def _getM_backgroundVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QLegendPrivate::m_backgroundVisible'.
    """
    #  reads the data member bool QLegendPrivate::m_backgroundVisible
    return self.uglySide.call(
        'ritual_get_14QLegendPrivate19m_backgroundVisible',
    )

  @m_reverseMarkers.GET
  def _getM_reverseMarkers(self) -> bool:
    """
    Reads Qt's data member 'bool QLegendPrivate::m_reverseMarkers'.
    """
    #  reads the data member bool QLegendPrivate::m_reverseMarkers
    return self.uglySide.call(
        'ritual_get_14QLegendPrivate16m_reverseMarkers',
    )

  @m_showToolTips.GET
  def _getM_showToolTips(self) -> bool:
    """
    Reads Qt's data member 'bool QLegendPrivate::m_showToolTips'.
    """
    #  reads the data member bool QLegendPrivate::m_showToolTips
    return self.uglySide.call('ritual_get_14QLegendPrivate14m_showToolTips')

  @m_interactive.GET
  def _getM_interactive(self) -> bool:
    """
    Reads Qt's data member 'bool QLegendPrivate::m_interactive'.
    """
    #  reads the data member bool QLegendPrivate::m_interactive
    return self.uglySide.call('ritual_get_14QLegendPrivate13m_interactive')

  @m_markerShape.GET
  def _getM_markerShape(self) -> QLegend.MarkerShape:
    """
    Reads Qt's data member 'QLegend::MarkerShape
    QLegendPrivate::m_markerShape'.
    """
    #  reads the data member QLegend::MarkerShape
    #      QLegendPrivate::m_markerShape
    return QLegend.MarkerShape(self.uglySide.call(
        'ritual_get_14QLegendPrivate13m_markerShape',
    ))

  @m_markers.GET
  def _getM_markers(self) -> QList[QLegendMarker]:
    """
    Reads Qt's data member 'QList<QLegendMarker *> QLegendPrivate::m_markers'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QLegendPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QLegendMarker *> QLegendPrivate::m_markers
    address = self.uglySide.call('ritual_get_14QLegendPrivate9m_markers')
    from . import QLegendMarker
    return QList[QLegendMarker]._cuteInside(address, self)

  @m_series.GET
  def _getM_series(self) -> QList[QAbstractSeries]:
    """
    Reads Qt's data member 'QList<QAbstractSeries *>
    QLegendPrivate::m_series' in place: what it gives stands for the member
    itself, and a change made through it changes this QLegendPrivate. It
    keeps this object alive while it is held.
    """
    #  reads the data member QList<QAbstractSeries *>
    #      QLegendPrivate::m_series
    address = self.uglySide.call('ritual_get_14QLegendPrivate8m_series')
    from . import QAbstractSeries
    return QList[QAbstractSeries]._cuteInside(address, self)

  @m_markerHash.GET
  def _getM_markerHash(self) -> QHash[QGraphicsItem, QLegendMarker]:
    """
    Reads Qt's data member 'QHash<QGraphicsItem *, QLegendMarker *>
    QLegendPrivate::m_markerHash' in place: what it gives stands for the
    member itself, and a change made through it changes this QLegendPrivate.
    It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QGraphicsItem *, QLegendMarker *>
    #      QLegendPrivate::m_markerHash
    address = self.uglySide.call('ritual_get_14QLegendPrivate12m_markerHash')
    from . import QLegendMarker
    return QHash[QGraphicsItem, QLegendMarker]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QLegendPrivate::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlegendprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QLegendPrivate::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QLegendPrivate10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def offset(self) -> QPointF:
    """
    Calls Qt's 'QPointF QLegendPrivate::offset() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlegendprivate.html#offset

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QLegendPrivate::offset() const
    address = self.uglySide.call('ritual_ZNK14QLegendPrivate6offsetEv')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def maxMarkerWidth(self) -> float:
    """
    Calls Qt's 'qreal QLegendPrivate::maxMarkerWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlegendprivate.html#maxMarkerWidth
    """
    #  qreal QLegendPrivate::maxMarkerWidth() const
    return self.uglySide.call('ritual_ZNK14QLegendPrivate14maxMarkerWidthEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QLegend) -> None:
    """
    Writes Qt's data member 'QLegend * QLegendPrivate::q_ptr'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QLegend, NoneType)):
      raise TypeException('q_ptr', value, QLegend, NoneType)
    #  writes the data member QLegend * QLegendPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_14QLegendPrivate5q_ptr', self._addressOf(value),
    )

  @m_presenter.SET
  def _setM_presenter(self, value: ChartPresenter) -> None:
    """
    Writes Qt's data member 'ChartPresenter * QLegendPrivate::m_presenter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import ChartPresenter
    if not isinstance(value, (ChartPresenter, NoneType)):
      raise TypeException('m_presenter', value, ChartPresenter, NoneType)
    #  writes the data member ChartPresenter * QLegendPrivate::m_presenter
    self.uglySide.call(
        'ritual_set_14QLegendPrivate11m_presenter', self._addressOf(value),
    )

  @m_layout.SET
  def _setM_layout(self, value: LegendLayout) -> None:
    """
    Writes Qt's data member 'LegendLayout * QLegendPrivate::m_layout'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import LegendLayout
    if not isinstance(value, (LegendLayout, NoneType)):
      raise TypeException('m_layout', value, LegendLayout, NoneType)
    #  writes the data member LegendLayout * QLegendPrivate::m_layout
    self.uglySide.call(
        'ritual_set_14QLegendPrivate8m_layout', self._addressOf(value),
    )

  @m_resizer.SET
  def _setM_resizer(self, value: LegendMoveResizeHandler) -> None:
    """
    Writes Qt's data member 'LegendMoveResizeHandler *
    QLegendPrivate::m_resizer'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import LegendMoveResizeHandler
    if not isinstance(value, (LegendMoveResizeHandler, NoneType)):
      raise TypeException(
          'm_resizer', value, LegendMoveResizeHandler, NoneType)
    #  writes the data member LegendMoveResizeHandler *
    #      QLegendPrivate::m_resizer
    self.uglySide.call(
        'ritual_set_14QLegendPrivate9m_resizer', self._addressOf(value),
    )

  @m_chart.SET
  def _setM_chart(self, value: QChart) -> None:
    """
    Writes Qt's data member 'QChart * QLegendPrivate::m_chart'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QChart
    if not isinstance(value, (QChart, NoneType)):
      raise TypeException('m_chart', value, QChart, NoneType)
    #  writes the data member QChart * QLegendPrivate::m_chart
    self.uglySide.call(
        'ritual_set_14QLegendPrivate7m_chart', self._addressOf(value),
    )

  @m_items.SET
  def _setM_items(self, value: QGraphicsItemGroup) -> None:
    """
    Writes Qt's data member 'QGraphicsItemGroup * QLegendPrivate::m_items'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QGraphicsItemGroup
    if not isinstance(value, (QGraphicsItemGroup, NoneType)):
      raise TypeException('m_items', value, QGraphicsItemGroup, NoneType)
    #  writes the data member QGraphicsItemGroup * QLegendPrivate::m_items
    self.uglySide.call(
        'ritual_set_14QLegendPrivate7m_items', self._addressOf(value),
    )

  @m_alignment.SET
  def _setM_alignment(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment QLegendPrivate::m_alignment'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('m_alignment', value, Qt.Alignment)
    #  writes the data member Qt::Alignment QLegendPrivate::m_alignment
    self.uglySide.call(
        'ritual_set_14QLegendPrivate11m_alignment', value.value,
    )

  @m_brush.SET
  def _setM_brush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QLegendPrivate::m_brush'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('m_brush', value, QBrush)
    #  writes the data member QBrush QLegendPrivate::m_brush
    self.uglySide.call(
        'ritual_set_14QLegendPrivate7m_brush', self._valueOf(value),
    )

  @m_pen.SET
  def _setM_pen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QLegendPrivate::m_pen'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_pen', value, QPen)
    #  writes the data member QPen QLegendPrivate::m_pen
    self.uglySide.call(
        'ritual_set_14QLegendPrivate5m_pen', self._valueOf(value),
    )

  @m_font.SET
  def _setM_font(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QLegendPrivate::m_font'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_font', value, QFont)
    #  writes the data member QFont QLegendPrivate::m_font
    self.uglySide.call(
        'ritual_set_14QLegendPrivate6m_font', self._valueOf(value),
    )

  @m_labelBrush.SET
  def _setM_labelBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QLegendPrivate::m_labelBrush'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('m_labelBrush', value, QBrush)
    #  writes the data member QBrush QLegendPrivate::m_labelBrush
    self.uglySide.call(
        'ritual_set_14QLegendPrivate12m_labelBrush', self._valueOf(value),
    )

  @m_diameter.SET
  def _setM_diameter(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QLegendPrivate::m_diameter'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_diameter', value, int, float)
    #  writes the data member qreal QLegendPrivate::m_diameter
    self.uglySide.call('ritual_set_14QLegendPrivate10m_diameter', value)

  @m_attachedToChart.SET
  def _setM_attachedToChart(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLegendPrivate::m_attachedToChart'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_attachedToChart', value, bool)
    #  writes the data member bool QLegendPrivate::m_attachedToChart
    self.uglySide.call(
        'ritual_set_14QLegendPrivate17m_attachedToChart', value,
    )

  @m_backgroundVisible.SET
  def _setM_backgroundVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLegendPrivate::m_backgroundVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_backgroundVisible', value, bool)
    #  writes the data member bool QLegendPrivate::m_backgroundVisible
    self.uglySide.call(
        'ritual_set_14QLegendPrivate19m_backgroundVisible', value,
    )

  @m_reverseMarkers.SET
  def _setM_reverseMarkers(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLegendPrivate::m_reverseMarkers'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_reverseMarkers', value, bool)
    #  writes the data member bool QLegendPrivate::m_reverseMarkers
    self.uglySide.call(
        'ritual_set_14QLegendPrivate16m_reverseMarkers', value,
    )

  @m_showToolTips.SET
  def _setM_showToolTips(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLegendPrivate::m_showToolTips'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_showToolTips', value, bool)
    #  writes the data member bool QLegendPrivate::m_showToolTips
    self.uglySide.call('ritual_set_14QLegendPrivate14m_showToolTips', value)

  @m_interactive.SET
  def _setM_interactive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLegendPrivate::m_interactive'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_interactive', value, bool)
    #  writes the data member bool QLegendPrivate::m_interactive
    self.uglySide.call('ritual_set_14QLegendPrivate13m_interactive', value)

  @m_markerShape.SET
  def _setM_markerShape(self, value: QLegend.MarkerShape) -> None:
    """
    Writes Qt's data member 'QLegend::MarkerShape
    QLegendPrivate::m_markerShape'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QLegend.MarkerShape):
      raise TypeException('m_markerShape', value, QLegend.MarkerShape)
    #  writes the data member QLegend::MarkerShape
    #      QLegendPrivate::m_markerShape
    self.uglySide.call(
        'ritual_set_14QLegendPrivate13m_markerShape', value.value,
    )

  @m_markers.SET
  def _setM_markers(self, value: QList[QLegendMarker]) -> None:
    """
    Writes Qt's data member 'QList<QLegendMarker *>
    QLegendPrivate::m_markers'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QLegendMarker
    if isinstance(value, (list, tuple)):
      value = QList[QLegendMarker](value)
    if not isinstance(value, QList[QLegendMarker]):
      raise TypeException('m_markers', value, QList[QLegendMarker])
    #  writes the data member QList<QLegendMarker *>
    #      QLegendPrivate::m_markers
    self.uglySide.call(
        'ritual_set_14QLegendPrivate9m_markers', self._valueOf(value),
    )

  @m_series.SET
  def _setM_series(self, value: QList[QAbstractSeries]) -> None:
    """
    Writes Qt's data member 'QList<QAbstractSeries *>
    QLegendPrivate::m_series'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QAbstractSeries
    if isinstance(value, (list, tuple)):
      value = QList[QAbstractSeries](value)
    if not isinstance(value, QList[QAbstractSeries]):
      raise TypeException('m_series', value, QList[QAbstractSeries])
    #  writes the data member QList<QAbstractSeries *>
    #      QLegendPrivate::m_series
    self.uglySide.call(
        'ritual_set_14QLegendPrivate8m_series', self._valueOf(value),
    )

  @m_markerHash.SET
  def _setM_markerHash(
      self,
      value: QHash[QGraphicsItem, QLegendMarker],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QGraphicsItem *, QLegendMarker *>
    QLegendPrivate::m_markerHash'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QLegendMarker
    if isinstance(value, (list, tuple)):
      value = QHash[QGraphicsItem, QLegendMarker](value)
    if not isinstance(value, QHash[QGraphicsItem, QLegendMarker]):
      raise TypeException(
          'm_markerHash', value, QHash[QGraphicsItem, QLegendMarker])
    #  writes the data member QHash<QGraphicsItem *, QLegendMarker *>
    #      QLegendPrivate::m_markerHash
    self.uglySide.call(
        'ritual_set_14QLegendPrivate12m_markerHash', self._valueOf(value),
    )

  @overload(QPointF)
  def setOffset(self, offset: QPointF) -> None:
    """
    Calls Qt's 'void QLegendPrivate::setOffset(const QPointF &offset)'.

    Qt's own words: https://doc.qt.io/qt-6/qlegendprivate.html#setOffset

    Parameters
    ----------

    offset : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QLegendPrivate::setOffset(const QPointF &offset)
    self.uglySide.call(
        'ritual_ZN14QLegendPrivate9setOffsetERK7QPointF',
        self._valueOf(offset, 'QPointF'),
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

  @overload(ChartPresenter, QChart, QLegend)
  @overload(ChartPresenter, QChart, NoneType)
  @overload(ChartPresenter, NoneType, QLegend)
  @overload(ChartPresenter, NoneType, NoneType)
  @overload(NoneType, QChart, QLegend)
  @overload(NoneType, QChart, NoneType)
  @overload(NoneType, NoneType, QLegend)
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      presenter: Optional[ChartPresenter],
      chart: Optional[QChart],
      q: Optional[QLegend],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QLegendPrivate::QLegendPrivate(ChartPresenter *presenter, QChart *chart,
    QLegend *q)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlegendprivate.html#QLegendPrivate

    Parameters
    ----------

    presenter : Optional[ChartPresenter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    chart : Optional[QChart]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    q : Optional[QLegend]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QLegendPrivate::QLegendPrivate(ChartPresenter *presenter, QChart
    #      *chart, QLegend *q)
    self._noteCreation(QLegendPrivate, lambda: Rituals.callFrom(
        'QtCharts',
        'ritual_ZN14QLegendPrivateC1EP14ChartPresenterP6QChartP7QLegend',
        self._addressOf(presenter), self._addressOf(chart),
        self._addressOf(q),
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

  @overload(float)
  def roundness(self, size: float) -> int:
    """
    Calls Qt's 'int QLegendPrivate::roundness(qreal size)'.

    Qt's own words: https://doc.qt.io/qt-6/qlegendprivate.html#roundness

    Parameters
    ----------

    size : float
      Passed on as it is.
    """
    #  int QLegendPrivate::roundness(qreal size)
    return self.uglySide.call('ritual_ZN14QLegendPrivate9roundnessEd', size)

  def items(self) -> Optional[QGraphicsItemGroup]:
    """
    Calls Qt's 'QGraphicsItemGroup *QLegendPrivate::items()'.

    Qt's own words: https://doc.qt.io/qt-6/qlegendprivate.html#items

    Returns
    -------

    Optional[QGraphicsItemGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsItemGroup *QLegendPrivate::items()
    address = self.uglySide.call('ritual_ZN14QLegendPrivate5itemsEv')
    from ..QtWidgets import QGraphicsItemGroup
    return QGraphicsItemGroup._cuteAt(address)

  @overload()
  @overload(QAbstractSeries)
  @overload(NoneType)
  def markers(
      self,
      series: Optional[QAbstractSeries] = None,
  ) -> QList[QLegendMarker]:
    """
    Calls Qt's 'QList<QLegendMarker *>
    QLegendPrivate::markers(QAbstractSeries *series)'.

    Qt's own words: https://doc.qt.io/qt-6/qlegendprivate.html#markers

    Parameters
    ----------

    series : Optional[QAbstractSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    QList[QLegendMarker]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QLegendMarker *> QLegendPrivate::markers(QAbstractSeries
    #      *series)
    address = self.uglySide.call(
        'ritual_ZN14QLegendPrivate7markersEP15QAbstractSeries',
        self._addressOf(series),
    )
    from . import QLegendMarker
    return QList[QLegendMarker]._cuteOwning(address)

  @overload(QAbstractSeries)
  @overload(NoneType)
  def handleSeriesAdded(self, series: Optional[QAbstractSeries]) -> None:
    """
    Calls Qt's 'void QLegendPrivate::handleSeriesAdded(QAbstractSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlegendprivate.html#handleSeriesAdded

    Parameters
    ----------

    series : Optional[QAbstractSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QLegendPrivate::handleSeriesAdded(QAbstractSeries *series)
    self.uglySide.call(
        'ritual_ZN14QLegendPrivate17handleSeriesAddedEP15QAbstractSeries',
        self._addressOf(series),
    )

  @overload(QAbstractSeries)
  @overload(NoneType)
  def handleSeriesRemoved(self, series: Optional[QAbstractSeries]) -> None:
    """
    Calls Qt's 'void QLegendPrivate::handleSeriesRemoved(QAbstractSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlegendprivate.html#handleSeriesRemoved

    Parameters
    ----------

    series : Optional[QAbstractSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QLegendPrivate::handleSeriesRemoved(QAbstractSeries *series)
    self.uglySide.call(
        'ritual_ZN14QLegendPrivate19handleSeriesRemovedEP15QAbstractSeries',
        self._addressOf(series),
    )

  def handleSeriesVisibleChanged(self) -> None:
    """
    Calls Qt's 'void QLegendPrivate::handleSeriesVisibleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlegendprivate.html#handleSeriesVisibleChanged
    """
    #  void QLegendPrivate::handleSeriesVisibleChanged()
    self.uglySide.call(
        'ritual_ZN14QLegendPrivate26handleSeriesVisibleChangedEv',
    )

  def handleCountChanged(self) -> None:
    """
    Calls Qt's 'void QLegendPrivate::handleCountChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlegendprivate.html#handleCountChanged
    """
    #  void QLegendPrivate::handleCountChanged()
    self.uglySide.call('ritual_ZN14QLegendPrivate18handleCountChangedEv')

  @overload(QLegendMarker)
  @overload(NoneType)
  def insertMarkerHelper(self, marker: Optional[QLegendMarker]) -> None:
    """
    Calls Qt's 'void QLegendPrivate::insertMarkerHelper(QLegendMarker
    *marker)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlegendprivate.html#insertMarkerHelper

    Parameters
    ----------

    marker : Optional[QLegendMarker]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QLegendPrivate::insertMarkerHelper(QLegendMarker *marker)
    self.uglySide.call(
        'ritual_ZN14QLegendPrivate18insertMarkerHelperEP13QLegendMarker',
        self._addressOf(marker),
    )

  @overload(QList[QLegendMarker])
  def addMarkers(self, markers: QList[QLegendMarker]) -> None:
    """
    Calls Qt's 'void QLegendPrivate::addMarkers(const QList<QLegendMarker *>
    &markers)'.

    Qt's own words: https://doc.qt.io/qt-6/qlegendprivate.html#addMarkers

    Parameters
    ----------

    markers : QList[QLegendMarker]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QLegendPrivate::addMarkers(const QList<QLegendMarker *> &markers)
    self.uglySide.call(
        'ritual_ZN14QLegendPrivate10addMarkersERK5QListIP13QLegendMarkerE',
        self._valueOf(markers),
    )

  @overload(QLegendMarker)
  @overload(NoneType)
  def removeMarkerHelper(self, marker: Optional[QLegendMarker]) -> None:
    """
    Calls Qt's 'void QLegendPrivate::removeMarkerHelper(QLegendMarker
    *marker)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlegendprivate.html#removeMarkerHelper

    Parameters
    ----------

    marker : Optional[QLegendMarker]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QLegendPrivate::removeMarkerHelper(QLegendMarker *marker)
    self.uglySide.call(
        'ritual_ZN14QLegendPrivate18removeMarkerHelperEP13QLegendMarker',
        self._addressOf(marker),
    )

  @overload(QList[QLegendMarker])
  def removeMarkers(self, markers: QList[QLegendMarker]) -> None:
    """
    Calls Qt's 'void QLegendPrivate::removeMarkers(const QList<QLegendMarker
    *> &markers)'.

    Qt's own words: https://doc.qt.io/qt-6/qlegendprivate.html#removeMarkers

    Parameters
    ----------

    markers : QList[QLegendMarker]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QLegendPrivate::removeMarkers(const QList<QLegendMarker *>
    #      &markers)
    self.uglySide.call(
        'ritual_ZN14QLegendPrivate13removeMarkersERK5QListIP13QLegendMarker'
        'E',
        self._valueOf(markers),
    )

  @overload(QLegendMarker)
  @overload(NoneType)
  def decorateMarker(self, marker: Optional[QLegendMarker]) -> None:
    """
    Calls Qt's 'void QLegendPrivate::decorateMarker(QLegendMarker *marker)'.

    Qt's own words: https://doc.qt.io/qt-6/qlegendprivate.html#decorateMarker

    Parameters
    ----------

    marker : Optional[QLegendMarker]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QLegendPrivate::decorateMarker(QLegendMarker *marker)
    self.uglySide.call(
        'ritual_ZN14QLegendPrivate14decorateMarkerEP13QLegendMarker',
        self._addressOf(marker),
    )

  @overload(QList[QLegendMarker])
  def decorateMarkers(self, markers: QList[QLegendMarker]) -> None:
    """
    Calls Qt's 'void QLegendPrivate::decorateMarkers(const
    QList<QLegendMarker *> &markers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlegendprivate.html#decorateMarkers

    Parameters
    ----------

    markers : QList[QLegendMarker]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QLegendPrivate::decorateMarkers(const QList<QLegendMarker *>
    #      &markers)
    self.uglySide.call(
        'ritual_ZN14QLegendPrivate15decorateMarkersERK5QListIP13QLegendMark'
        'erE',
        self._valueOf(markers),
    )

  def updateToolTips(self) -> None:
    """
    Calls Qt's 'void QLegendPrivate::updateToolTips()'.

    Qt's own words: https://doc.qt.io/qt-6/qlegendprivate.html#updateToolTips
    """
    #  void QLegendPrivate::updateToolTips()
    self.uglySide.call('ritual_ZN14QLegendPrivate14updateToolTipsEv')
