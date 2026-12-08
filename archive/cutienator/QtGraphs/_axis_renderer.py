"""
AxisRenderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/axisrenderer_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means AxisRenderer to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from ..QtGui import QPointingDevice
from ..QtQuick import QQuickItem, QQuickText

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QEventPoint, QVector2D, QWheelEvent
  from . import QAbstractAxis, QAbstractSeries, QGraphsTheme
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractAxis = WAIT['QtGraphs:QAbstractAxis']
  QAbstractSeries = WAIT['QtGraphs:QAbstractSeries']
  QEventPoint = WAIT['QEventPoint']
  QVector2D = WAIT['QVector2D']
  QWheelEvent = WAIT['QWheelEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class AxisRenderer(QQuickItem):
  """
  The cute side of Qt's AxisRenderer: a plain Python object standing in front
  of one C++ AxisRenderer.

  It is built on the cute 'QQuickItem', as Qt's AxisRenderer is built on Qt's
  QQuickItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's AxisRenderer that has a ritual and that Python can
  call so far, 22 names in all: 'metaObject', 'initialize', 'handleWheel',
  'handlePinchScale', 'handlePinchGrab', 'updateAxisTitles', 'hasAxisTitle',
  'isAxisBottomOrRight', 'formatValueLabel', 'createDragHandler',
  'deleteDragHandler', 'onTranslationChanged', 'onGrabChanged',
  'getValueStepsFromRange', 'getValueDecimalsFromRange',
  'setLabelTextProperties', 'windowToAxisCoords', 'calculateZoom', 'zoom',
  'getAxisX', 'getAxisY', 'theme'. None can be made from Python: one comes
  out of a function of another class that gives one back. The data members of
  Qt's AxisRenderer that Python can read are attributes, 19 in all:
  'm_graph', 'm_initialized', 'm_wasVertical', 'm_axes1', 'm_axes2',
  'm_horzAxes', 'm_vertAxes', 'm_axisGrid', 'm_axisGridShadow',
  'm_gridHorizontalLinesVisible', 'm_gridVerticalLinesVisible',
  'm_gridHorizontalSubLinesVisible', 'm_gridVerticalSubLinesVisible',
  'm_y1AxisWidth', 'm_y2AxisWidth', 'm_x1AxisHeight', 'm_x2AxisHeight',
  'm_dragHandler', 'm_dragState'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *AxisRenderer::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int AxisRenderer::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'AxisRenderer::~AxisRenderer()': the destructor: Python never
    removes a C++ AxisRenderer.
  - Qt's 'writes the data member QList<AxisProperties> *
    AxisRenderer::m_horzAxes': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member QList<AxisProperties> *
    AxisRenderer::m_vertAxes': a data member of a type Python has no way to
    hand over yet.

  What has no ritual
  ------------------

  21 of the 46 functions Qt declares: 11 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 4 leans on
  'AxisTicker; 2 not a gap; 2 leans on 'AxisRenderer; 2 leans on 'AxisGrid.

  What to expect
  --------------

  - The C++ AxisRenderer is created at the first use, not by
    'AxisRenderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ AxisRenderer.
  - Qt tells when it has removed the C++ AxisRenderer. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Each name of Qt's AxisRenderer that has no cute function yet, '__init__',
    'handlePolish', 'populateAxisItems', 'updateAxis', 'updateAxisGrid',
    'updateAxisGridShadow', 'updateAxisLabelItems', 'updateAxisMeasurements',
    'updateAxisTickers', 'updateAxisTickersShadow', 'updateBarXAxisLabels',
    'updateBarYAxisLabels', 'updateDateTimeXAxisLabels',
    'updateDateTimeYAxisLabels', 'updateLogValueXAxisLabels',
    'updateLogValueYAxisLabels', 'updateValueXAxisLabels',
    'updateValueYAxisLabels', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside AxisRenderer, each a class in here as in
  #  C++.

  class AxisProperties(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's AxisRenderer::AxisProperties: a plain Python object
    standing in front of one C++ AxisRenderer::AxisProperties.

    C++ hands a AxisRenderer::AxisProperties around as a copy, so every C++
    AxisRenderer::AxisProperties behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's AxisRenderer::AxisProperties yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    AxisRenderer::AxisProperties that Python can read are attributes, 25 in
    all: 'x', 'y', 'axis', 'textItems', 'title', 'ticker', 'line',
    'tickerShadow', 'lineShadow', 'maxValue', 'minValue', 'valueRange',
    'valueRangeZoomless', 'valueStep', 'stepPx', 'displacement', 'minLabel',
    'subGridScale', 'tickCount', 'labelSize', 'size', 'labelsRect',
    'tickersRect', 'isLogarithmic', 'logBase'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'AxisRenderer::AxisProperties::~AxisProperties()': the destructor:
      Python removes its C++ AxisRenderer::AxisProperties by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ AxisRenderer::AxisProperties is created at the first use, not
      by 'AxisRenderer::AxisProperties(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a AxisRenderer::AxisProperties back gives a copy the
      ritual made for Python, in a new cute AxisRenderer::AxisProperties.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'AxisRenderer::AxisProperties'

    #  Qt's '~AxisRenderer::AxisProperties()'. Naming it makes this a value
    #  class: Python owns every C++ AxisRenderer::AxisProperties behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12AxisRenderer14AxisPropertiesD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's AxisRenderer::AxisProperties, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    x = Field()
    y = Field()
    axis = Field()
    textItems = Field()
    title = Field()
    ticker = Field()
    line = Field()
    tickerShadow = Field()
    lineShadow = Field()
    maxValue = Field()
    minValue = Field()
    valueRange = Field()
    valueRangeZoomless = Field()
    valueStep = Field()
    stepPx = Field()
    displacement = Field()
    minLabel = Field()
    subGridScale = Field()
    tickCount = Field()
    labelSize = Field()
    size = Field()
    labelsRect = Field()
    tickersRect = Field()
    isLogarithmic = Field()
    logBase = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.GET
    def _getX(self) -> float:
      """
      Reads Qt's data member 'qreal AxisRenderer::AxisProperties::x'.
      """
      #  reads the data member qreal AxisRenderer::AxisProperties::x
      return self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties1x',
      )

    @y.GET
    def _getY(self) -> float:
      """
      Reads Qt's data member 'qreal AxisRenderer::AxisProperties::y'.
      """
      #  reads the data member qreal AxisRenderer::AxisProperties::y
      return self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties1y',
      )

    @axis.GET
    def _getAxis(self) -> Optional[QAbstractAxis]:
      """
      Reads Qt's data member 'QAbstractAxis *
      AxisRenderer::AxisProperties::axis'.
      """
      #  reads the data member QAbstractAxis *
      #      AxisRenderer::AxisProperties::axis
      address = self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties4axis',
      )
      from . import QAbstractAxis
      return QAbstractAxis._cuteAt(address)

    @textItems.GET
    def _getTextItems(self) -> QList[QQuickItem]:
      """
      Reads Qt's data member 'QList<QQuickItem *>
      AxisRenderer::AxisProperties::textItems' in place: what it gives stands
      for the member itself, and a change made through it changes this
      AxisRenderer::AxisProperties. It keeps this object alive while it is
      held.
      """
      #  reads the data member QList<QQuickItem *>
      #      AxisRenderer::AxisProperties::textItems
      address = self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties9textItems',
      )
      from ..QtQuick import QQuickItem
      return QList[QQuickItem]._cuteInside(address, self)

    @title.GET
    def _getTitle(self) -> Optional[QQuickText]:
      """
      Reads Qt's data member 'QQuickText *
      AxisRenderer::AxisProperties::title'.
      """
      #  reads the data member QQuickText *
      #      AxisRenderer::AxisProperties::title
      address = self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties5title',
      )
      from ..QtQuick import QQuickText
      return QQuickText._cuteAt(address)

    @ticker.GET
    def _getTicker(self) -> Optional[AxisTicker]:
      """
      Reads Qt's data member 'AxisTicker *
      AxisRenderer::AxisProperties::ticker'.
      """
      #  reads the data member AxisTicker *
      #      AxisRenderer::AxisProperties::ticker
      address = self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties6ticker',
      )
      from . import AxisTicker
      return AxisTicker._cuteAt(address)

    @line.GET
    def _getLine(self) -> Optional[AxisLine]:
      """
      Reads Qt's data member 'AxisLine * AxisRenderer::AxisProperties::line'.
      """
      #  reads the data member AxisLine * AxisRenderer::AxisProperties::line
      address = self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties4line',
      )
      from . import AxisLine
      return AxisLine._cuteAt(address)

    @tickerShadow.GET
    def _getTickerShadow(self) -> Optional[AxisTicker]:
      """
      Reads Qt's data member 'AxisTicker *
      AxisRenderer::AxisProperties::tickerShadow'.
      """
      #  reads the data member AxisTicker *
      #      AxisRenderer::AxisProperties::tickerShadow
      address = self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties12tickerShadow',
      )
      from . import AxisTicker
      return AxisTicker._cuteAt(address)

    @lineShadow.GET
    def _getLineShadow(self) -> Optional[AxisLine]:
      """
      Reads Qt's data member 'AxisLine *
      AxisRenderer::AxisProperties::lineShadow'.
      """
      #  reads the data member AxisLine *
      #      AxisRenderer::AxisProperties::lineShadow
      address = self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties10lineShadow',
      )
      from . import AxisLine
      return AxisLine._cuteAt(address)

    @maxValue.GET
    def _getMaxValue(self) -> float:
      """
      Reads Qt's data member 'double AxisRenderer::AxisProperties::maxValue'.
      """
      #  reads the data member double AxisRenderer::AxisProperties::maxValue
      return self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties8maxValue',
      )

    @minValue.GET
    def _getMinValue(self) -> float:
      """
      Reads Qt's data member 'double AxisRenderer::AxisProperties::minValue'.
      """
      #  reads the data member double AxisRenderer::AxisProperties::minValue
      return self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties8minValue',
      )

    @valueRange.GET
    def _getValueRange(self) -> float:
      """
      Reads Qt's data member 'double
      AxisRenderer::AxisProperties::valueRange'.
      """
      #  reads the data member double
      #      AxisRenderer::AxisProperties::valueRange
      return self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties10valueRange',
      )

    @valueRangeZoomless.GET
    def _getValueRangeZoomless(self) -> float:
      """
      Reads Qt's data member 'double
      AxisRenderer::AxisProperties::valueRangeZoomless'.
      """
      #  reads the data member double
      #      AxisRenderer::AxisProperties::valueRangeZoomless
      return self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties18valueRangeZoomless',
      )

    @valueStep.GET
    def _getValueStep(self) -> float:
      """
      Reads Qt's data member 'double
      AxisRenderer::AxisProperties::valueStep'.
      """
      #  reads the data member double AxisRenderer::AxisProperties::valueStep
      return self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties9valueStep',
      )

    @stepPx.GET
    def _getStepPx(self) -> float:
      """
      Reads Qt's data member 'double AxisRenderer::AxisProperties::stepPx'.
      """
      #  reads the data member double AxisRenderer::AxisProperties::stepPx
      return self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties6stepPx',
      )

    @displacement.GET
    def _getDisplacement(self) -> float:
      """
      Reads Qt's data member 'double
      AxisRenderer::AxisProperties::displacement'.
      """
      #  reads the data member double
      #      AxisRenderer::AxisProperties::displacement
      return self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties12displacement',
      )

    @minLabel.GET
    def _getMinLabel(self) -> float:
      """
      Reads Qt's data member 'double AxisRenderer::AxisProperties::minLabel'.
      """
      #  reads the data member double AxisRenderer::AxisProperties::minLabel
      return self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties8minLabel',
      )

    @subGridScale.GET
    def _getSubGridScale(self) -> float:
      """
      Reads Qt's data member 'double
      AxisRenderer::AxisProperties::subGridScale'.
      """
      #  reads the data member double
      #      AxisRenderer::AxisProperties::subGridScale
      return self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties12subGridScale',
      )

    @tickCount.GET
    def _getTickCount(self) -> float:
      """
      Reads Qt's data member 'double
      AxisRenderer::AxisProperties::tickCount'.
      """
      #  reads the data member double AxisRenderer::AxisProperties::tickCount
      return self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties9tickCount',
      )

    @labelSize.GET
    def _getLabelSize(self) -> float:
      """
      Reads Qt's data member 'qreal AxisRenderer::AxisProperties::labelSize'.
      """
      #  reads the data member qreal AxisRenderer::AxisProperties::labelSize
      return self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties9labelSize',
      )

    @size.GET
    def _getSize(self) -> float:
      """
      Reads Qt's data member 'qreal AxisRenderer::AxisProperties::size'.
      """
      #  reads the data member qreal AxisRenderer::AxisProperties::size
      return self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties4size',
      )

    @labelsRect.GET
    def _getLabelsRect(self) -> QRectF:
      """
      Reads Qt's data member 'QRectF
      AxisRenderer::AxisProperties::labelsRect' in place: what it gives
      stands for the member itself, and a change made through it changes this
      AxisRenderer::AxisProperties. It keeps this object alive while it is
      held.
      """
      #  reads the data member QRectF
      #      AxisRenderer::AxisProperties::labelsRect
      address = self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties10labelsRect',
      )
      from ..QtCore import QRectF
      return QRectF._cuteInside(address, self)

    @tickersRect.GET
    def _getTickersRect(self) -> QRectF:
      """
      Reads Qt's data member 'QRectF
      AxisRenderer::AxisProperties::tickersRect' in place: what it gives
      stands for the member itself, and a change made through it changes this
      AxisRenderer::AxisProperties. It keeps this object alive while it is
      held.
      """
      #  reads the data member QRectF
      #      AxisRenderer::AxisProperties::tickersRect
      address = self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties11tickersRect',
      )
      from ..QtCore import QRectF
      return QRectF._cuteInside(address, self)

    @isLogarithmic.GET
    def _getIsLogarithmic(self) -> bool:
      """
      Reads Qt's data member 'bool
      AxisRenderer::AxisProperties::isLogarithmic'.
      """
      #  reads the data member bool
      #      AxisRenderer::AxisProperties::isLogarithmic
      return self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties13isLogarithmic',
      )

    @logBase.GET
    def _getLogBase(self) -> float:
      """
      Reads Qt's data member 'double AxisRenderer::AxisProperties::logBase'.
      """
      #  reads the data member double AxisRenderer::AxisProperties::logBase
      return self.uglySide.call(
          'ritual_get_12AxisRenderer14AxisProperties7logBase',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.SET
    def _setX(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal AxisRenderer::AxisProperties::x'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('x', value, int, float)
      #  writes the data member qreal AxisRenderer::AxisProperties::x
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties1x', value,
      )

    @y.SET
    def _setY(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal AxisRenderer::AxisProperties::y'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('y', value, int, float)
      #  writes the data member qreal AxisRenderer::AxisProperties::y
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties1y', value,
      )

    @axis.SET
    def _setAxis(self, value: QAbstractAxis) -> None:
      """
      Writes Qt's data member 'QAbstractAxis *
      AxisRenderer::AxisProperties::axis'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from . import QAbstractAxis
      if not isinstance(value, (QAbstractAxis, NoneType)):
        raise TypeException('axis', value, QAbstractAxis, NoneType)
      #  writes the data member QAbstractAxis *
      #      AxisRenderer::AxisProperties::axis
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties4axis',
          self._addressOf(value),
      )

    @textItems.SET
    def _setTextItems(self, value: QList[QQuickItem]) -> None:
      """
      Writes Qt's data member 'QList<QQuickItem *>
      AxisRenderer::AxisProperties::textItems'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtQuick import QQuickItem
      if isinstance(value, (list, tuple)):
        value = QList[QQuickItem](value)
      if not isinstance(value, QList[QQuickItem]):
        raise TypeException('textItems', value, QList[QQuickItem])
      #  writes the data member QList<QQuickItem *>
      #      AxisRenderer::AxisProperties::textItems
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties9textItems',
          self._valueOf(value),
      )

    @title.SET
    def _setTitle(self, value: QQuickText) -> None:
      """
      Writes Qt's data member 'QQuickText *
      AxisRenderer::AxisProperties::title'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtQuick import QQuickText
      if not isinstance(value, (QQuickText, NoneType)):
        raise TypeException('title', value, QQuickText, NoneType)
      #  writes the data member QQuickText *
      #      AxisRenderer::AxisProperties::title
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties5title',
          self._addressOf(value),
      )

    @ticker.SET
    def _setTicker(self, value: AxisTicker) -> None:
      """
      Writes Qt's data member 'AxisTicker *
      AxisRenderer::AxisProperties::ticker'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import AxisTicker
      if not isinstance(value, (AxisTicker, NoneType)):
        raise TypeException('ticker', value, AxisTicker, NoneType)
      #  writes the data member AxisTicker *
      #      AxisRenderer::AxisProperties::ticker
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties6ticker',
          self._addressOf(value),
      )

    @line.SET
    def _setLine(self, value: AxisLine) -> None:
      """
      Writes Qt's data member 'AxisLine *
      AxisRenderer::AxisProperties::line'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from . import AxisLine
      if not isinstance(value, (AxisLine, NoneType)):
        raise TypeException('line', value, AxisLine, NoneType)
      #  writes the data member AxisLine * AxisRenderer::AxisProperties::line
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties4line',
          self._addressOf(value),
      )

    @tickerShadow.SET
    def _setTickerShadow(self, value: AxisTicker) -> None:
      """
      Writes Qt's data member 'AxisTicker *
      AxisRenderer::AxisProperties::tickerShadow'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import AxisTicker
      if not isinstance(value, (AxisTicker, NoneType)):
        raise TypeException('tickerShadow', value, AxisTicker, NoneType)
      #  writes the data member AxisTicker *
      #      AxisRenderer::AxisProperties::tickerShadow
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties12tickerShadow',
          self._addressOf(value),
      )

    @lineShadow.SET
    def _setLineShadow(self, value: AxisLine) -> None:
      """
      Writes Qt's data member 'AxisLine *
      AxisRenderer::AxisProperties::lineShadow'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import AxisLine
      if not isinstance(value, (AxisLine, NoneType)):
        raise TypeException('lineShadow', value, AxisLine, NoneType)
      #  writes the data member AxisLine *
      #      AxisRenderer::AxisProperties::lineShadow
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties10lineShadow',
          self._addressOf(value),
      )

    @maxValue.SET
    def _setMaxValue(self, value: float) -> None:
      """
      Writes Qt's data member 'double
      AxisRenderer::AxisProperties::maxValue'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('maxValue', value, int, float)
      #  writes the data member double AxisRenderer::AxisProperties::maxValue
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties8maxValue', value,
      )

    @minValue.SET
    def _setMinValue(self, value: float) -> None:
      """
      Writes Qt's data member 'double
      AxisRenderer::AxisProperties::minValue'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('minValue', value, int, float)
      #  writes the data member double AxisRenderer::AxisProperties::minValue
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties8minValue', value,
      )

    @valueRange.SET
    def _setValueRange(self, value: float) -> None:
      """
      Writes Qt's data member 'double
      AxisRenderer::AxisProperties::valueRange'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('valueRange', value, int, float)
      #  writes the data member double
      #      AxisRenderer::AxisProperties::valueRange
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties10valueRange', value,
      )

    @valueRangeZoomless.SET
    def _setValueRangeZoomless(self, value: float) -> None:
      """
      Writes Qt's data member 'double
      AxisRenderer::AxisProperties::valueRangeZoomless'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('valueRangeZoomless', value, int, float)
      #  writes the data member double
      #      AxisRenderer::AxisProperties::valueRangeZoomless
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties18valueRangeZoomless',
          value,
      )

    @valueStep.SET
    def _setValueStep(self, value: float) -> None:
      """
      Writes Qt's data member 'double
      AxisRenderer::AxisProperties::valueStep'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('valueStep', value, int, float)
      #  writes the data member double
      #      AxisRenderer::AxisProperties::valueStep
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties9valueStep', value,
      )

    @stepPx.SET
    def _setStepPx(self, value: float) -> None:
      """
      Writes Qt's data member 'double AxisRenderer::AxisProperties::stepPx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('stepPx', value, int, float)
      #  writes the data member double AxisRenderer::AxisProperties::stepPx
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties6stepPx', value,
      )

    @displacement.SET
    def _setDisplacement(self, value: float) -> None:
      """
      Writes Qt's data member 'double
      AxisRenderer::AxisProperties::displacement'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('displacement', value, int, float)
      #  writes the data member double
      #      AxisRenderer::AxisProperties::displacement
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties12displacement', value,
      )

    @minLabel.SET
    def _setMinLabel(self, value: float) -> None:
      """
      Writes Qt's data member 'double
      AxisRenderer::AxisProperties::minLabel'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('minLabel', value, int, float)
      #  writes the data member double AxisRenderer::AxisProperties::minLabel
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties8minLabel', value,
      )

    @subGridScale.SET
    def _setSubGridScale(self, value: float) -> None:
      """
      Writes Qt's data member 'double
      AxisRenderer::AxisProperties::subGridScale'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('subGridScale', value, int, float)
      #  writes the data member double
      #      AxisRenderer::AxisProperties::subGridScale
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties12subGridScale', value,
      )

    @tickCount.SET
    def _setTickCount(self, value: float) -> None:
      """
      Writes Qt's data member 'double
      AxisRenderer::AxisProperties::tickCount'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('tickCount', value, int, float)
      #  writes the data member double
      #      AxisRenderer::AxisProperties::tickCount
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties9tickCount', value,
      )

    @labelSize.SET
    def _setLabelSize(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      AxisRenderer::AxisProperties::labelSize'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('labelSize', value, int, float)
      #  writes the data member qreal AxisRenderer::AxisProperties::labelSize
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties9labelSize', value,
      )

    @size.SET
    def _setSize(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal AxisRenderer::AxisProperties::size'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('size', value, int, float)
      #  writes the data member qreal AxisRenderer::AxisProperties::size
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties4size', value,
      )

    @labelsRect.SET
    def _setLabelsRect(self, value: QRectF) -> None:
      """
      Writes Qt's data member 'QRectF
      AxisRenderer::AxisProperties::labelsRect'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QRectF
      if not isinstance(value, QRectF):
        raise TypeException('labelsRect', value, QRectF)
      #  writes the data member QRectF
      #      AxisRenderer::AxisProperties::labelsRect
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties10labelsRect',
          self._valueOf(value),
      )

    @tickersRect.SET
    def _setTickersRect(self, value: QRectF) -> None:
      """
      Writes Qt's data member 'QRectF
      AxisRenderer::AxisProperties::tickersRect'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRectF
      if not isinstance(value, QRectF):
        raise TypeException('tickersRect', value, QRectF)
      #  writes the data member QRectF
      #      AxisRenderer::AxisProperties::tickersRect
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties11tickersRect',
          self._valueOf(value),
      )

    @isLogarithmic.SET
    def _setIsLogarithmic(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      AxisRenderer::AxisProperties::isLogarithmic'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isLogarithmic', value, bool)
      #  writes the data member bool
      #      AxisRenderer::AxisProperties::isLogarithmic
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties13isLogarithmic', value,
      )

    @logBase.SET
    def _setLogBase(self, value: float) -> None:
      """
      Writes Qt's data member 'double AxisRenderer::AxisProperties::logBase'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('logBase', value, int, float)
      #  writes the data member double AxisRenderer::AxisProperties::logBase
      self.uglySide.call(
          'ritual_set_12AxisRenderer14AxisProperties7logBase', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> AxisProperties:
      """
      Gives a new AxisRenderer::AxisProperties made by Qt's copy constructor:
      a C++ AxisRenderer::AxisProperties of its own, which Python owns,
      holding what this one holds.
      """
      return AxisRenderer.AxisProperties(self)

    def __deepcopy__(self, memo: dict) -> AxisProperties:
      """As '__copy__': C++ copies a AxisRenderer::AxisProperties whole."""
      return AxisRenderer.AxisProperties(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'AxisRenderer::AxisProperties::AxisProperties()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/axisrenderer-axisproperties.html#AxisProperties
      """
      #  AxisRenderer::AxisProperties::AxisProperties()
      self._noteCreation(
          AxisRenderer.AxisProperties, lambda: Rituals.callFrom(
              'QtGraphs', 'ritual_ZN12AxisRenderer14AxisPropertiesC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: AxisRenderer.AxisProperties) -> None:
      """
      Notes what was given, for Qt's
      'AxisRenderer::AxisProperties::AxisProperties(const
      AxisRenderer::AxisProperties &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/axisrenderer-axisproperties.html#AxisProperties

      Parameters
      ----------

      other : AxisRenderer.AxisProperties
        Passed on as a value: Qt reads the C++ AxisRenderer::AxisProperties,
        which stays Python's own.
      """
      #  AxisRenderer::AxisProperties::AxisProperties(const
      #      AxisRenderer::AxisProperties &other)
      self._noteCreation(
          AxisRenderer.AxisProperties, lambda: Rituals.callFrom(
              'QtGraphs', 'ritual_ZN12AxisRenderer14AxisPropertiesC1ERKS0_',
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

  #  Qt's 'QList<AxisRenderer::AxisProperties>': the list of
  #  AxisRenderer::AxisProperties, which 'QList[AxisProperties]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  AxisRenderer::AxisProperties.
  QList.createSpecialization(
      AxisProperties, 'value',
      make='ritual_list_make_AxisRenderer__AxisProperties',
      add='ritual_list_add_AxisRenderer__AxisProperties',
      size='ritual_list_size_AxisRenderer__AxisProperties',
      at='ritual_list_at_AxisRenderer__AxisProperties',
      drop='ritual_list_drop_AxisRenderer__AxisProperties',
  )

  class DragState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's AxisRenderer::DragState: a plain Python object
    standing in front of one C++ AxisRenderer::DragState.

    C++ hands a AxisRenderer::DragState around as a copy, so every C++
    AxisRenderer::DragState behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's AxisRenderer::DragState yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    AxisRenderer::DragState that Python can read are attributes, 4 in all:
    'dragging', 'touchPositionAtPress', 'panAtPress', 'delta'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'AxisRenderer::DragState::~DragState()': the destructor: Python
      removes its C++ AxisRenderer::DragState by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ AxisRenderer::DragState is created at the first use, not by
      'AxisRenderer::DragState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a AxisRenderer::DragState back gives a copy the
      ritual made for Python, in a new cute AxisRenderer::DragState.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'AxisRenderer::DragState'

    #  Qt's '~AxisRenderer::DragState()'. Naming it makes this a value class:
    #  Python owns every C++ AxisRenderer::DragState behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12AxisRenderer9DragStateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's AxisRenderer::DragState, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    dragging = Field()
    touchPositionAtPress = Field()
    panAtPress = Field()
    delta = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @dragging.GET
    def _getDragging(self) -> bool:
      """
      Reads Qt's data member 'bool AxisRenderer::DragState::dragging'.
      """
      #  reads the data member bool AxisRenderer::DragState::dragging
      return self.uglySide.call(
          'ritual_get_12AxisRenderer9DragState8dragging',
      )

    @touchPositionAtPress.GET
    def _getTouchPositionAtPress(self) -> QVector2D:
      """
      Reads Qt's data member 'QVector2D
      AxisRenderer::DragState::touchPositionAtPress' in place: what it gives
      stands for the member itself, and a change made through it changes this
      AxisRenderer::DragState. It keeps this object alive while it is held.
      """
      #  reads the data member QVector2D
      #      AxisRenderer::DragState::touchPositionAtPress
      address = self.uglySide.call(
          'ritual_get_12AxisRenderer9DragState20touchPositionAtPress',
      )
      from ..QtGui import QVector2D
      return QVector2D._cuteInside(address, self)

    @panAtPress.GET
    def _getPanAtPress(self) -> QVector2D:
      """
      Reads Qt's data member 'QVector2D AxisRenderer::DragState::panAtPress'
      in place: what it gives stands for the member itself, and a change made
      through it changes this AxisRenderer::DragState. It keeps this object
      alive while it is held.
      """
      #  reads the data member QVector2D AxisRenderer::DragState::panAtPress
      address = self.uglySide.call(
          'ritual_get_12AxisRenderer9DragState10panAtPress',
      )
      from ..QtGui import QVector2D
      return QVector2D._cuteInside(address, self)

    @delta.GET
    def _getDelta(self) -> QVector2D:
      """
      Reads Qt's data member 'QVector2D AxisRenderer::DragState::delta' in
      place: what it gives stands for the member itself, and a change made
      through it changes this AxisRenderer::DragState. It keeps this object
      alive while it is held.
      """
      #  reads the data member QVector2D AxisRenderer::DragState::delta
      address = self.uglySide.call(
          'ritual_get_12AxisRenderer9DragState5delta',
      )
      from ..QtGui import QVector2D
      return QVector2D._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @dragging.SET
    def _setDragging(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool AxisRenderer::DragState::dragging'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('dragging', value, bool)
      #  writes the data member bool AxisRenderer::DragState::dragging
      self.uglySide.call(
          'ritual_set_12AxisRenderer9DragState8dragging', value,
      )

    @touchPositionAtPress.SET
    def _setTouchPositionAtPress(self, value: QVector2D) -> None:
      """
      Writes Qt's data member 'QVector2D
      AxisRenderer::DragState::touchPositionAtPress'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector2D
      if not isinstance(value, QVector2D):
        raise TypeException('touchPositionAtPress', value, QVector2D)
      #  writes the data member QVector2D
      #      AxisRenderer::DragState::touchPositionAtPress
      self.uglySide.call(
          'ritual_set_12AxisRenderer9DragState20touchPositionAtPress',
          self._valueOf(value),
      )

    @panAtPress.SET
    def _setPanAtPress(self, value: QVector2D) -> None:
      """
      Writes Qt's data member 'QVector2D
      AxisRenderer::DragState::panAtPress'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector2D
      if not isinstance(value, QVector2D):
        raise TypeException('panAtPress', value, QVector2D)
      #  writes the data member QVector2D AxisRenderer::DragState::panAtPress
      self.uglySide.call(
          'ritual_set_12AxisRenderer9DragState10panAtPress',
          self._valueOf(value),
      )

    @delta.SET
    def _setDelta(self, value: QVector2D) -> None:
      """
      Writes Qt's data member 'QVector2D AxisRenderer::DragState::delta'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector2D
      if not isinstance(value, QVector2D):
        raise TypeException('delta', value, QVector2D)
      #  writes the data member QVector2D AxisRenderer::DragState::delta
      self.uglySide.call(
          'ritual_set_12AxisRenderer9DragState5delta', self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DragState:
      """
      Gives a new AxisRenderer::DragState made by Qt's copy constructor: a
      C++ AxisRenderer::DragState of its own, which Python owns, holding what
      this one holds.
      """
      return AxisRenderer.DragState(self)

    def __deepcopy__(self, memo: dict) -> DragState:
      """As '__copy__': C++ copies a AxisRenderer::DragState whole."""
      return AxisRenderer.DragState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'AxisRenderer::DragState::DragState()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/axisrenderer-dragstate.html#DragState
      """
      #  AxisRenderer::DragState::DragState()
      self._noteCreation(AxisRenderer.DragState, lambda: Rituals.callFrom(
          'QtGraphs', 'ritual_ZN12AxisRenderer9DragStateC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: AxisRenderer.DragState) -> None:
      """
      Notes what was given, for Qt's
      'AxisRenderer::DragState::DragState(const AxisRenderer::DragState
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/axisrenderer-dragstate.html#DragState

      Parameters
      ----------

      other : AxisRenderer.DragState
        Passed on as a value: Qt reads the C++ AxisRenderer::DragState, which
        stays Python's own.
      """
      #  AxisRenderer::DragState::DragState(const AxisRenderer::DragState
      #      &other)
      self._noteCreation(AxisRenderer.DragState, lambda: Rituals.callFrom(
          'QtGraphs', 'ritual_ZN12AxisRenderer9DragStateC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'AxisRenderer'

  #  A C++ AxisRenderer Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_AxisRenderer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's AxisRenderer, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_graph = Field()
  m_initialized = Field()
  m_wasVertical = Field()
  m_axes1 = Field()
  m_axes2 = Field()
  m_horzAxes = Field()
  m_vertAxes = Field()
  m_axisGrid = Field()
  m_axisGridShadow = Field()
  m_gridHorizontalLinesVisible = Field()
  m_gridVerticalLinesVisible = Field()
  m_gridHorizontalSubLinesVisible = Field()
  m_gridVerticalSubLinesVisible = Field()
  m_y1AxisWidth = Field()
  m_y2AxisWidth = Field()
  m_x1AxisHeight = Field()
  m_x2AxisHeight = Field()
  m_dragHandler = Field()
  m_dragState = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_graph.GET
  def _getM_graph(self) -> Optional[QGraphsView]:
    """
    Reads Qt's data member 'QGraphsView * AxisRenderer::m_graph'.
    """
    #  reads the data member QGraphsView * AxisRenderer::m_graph
    address = self.uglySide.call('ritual_get_12AxisRenderer7m_graph')
    from . import QGraphsView
    return QGraphsView._cuteAt(address)

  @m_initialized.GET
  def _getM_initialized(self) -> bool:
    """
    Reads Qt's data member 'bool AxisRenderer::m_initialized'.
    """
    #  reads the data member bool AxisRenderer::m_initialized
    return self.uglySide.call('ritual_get_12AxisRenderer13m_initialized')

  @m_wasVertical.GET
  def _getM_wasVertical(self) -> bool:
    """
    Reads Qt's data member 'bool AxisRenderer::m_wasVertical'.
    """
    #  reads the data member bool AxisRenderer::m_wasVertical
    return self.uglySide.call('ritual_get_12AxisRenderer13m_wasVertical')

  @m_axes1.GET
  def _getM_axes1(self) -> QList[AxisProperties]:
    """
    Reads Qt's data member 'QList<AxisRenderer::AxisProperties>
    AxisRenderer::m_axes1' in place: what it gives stands for the member
    itself, and a change made through it changes this AxisRenderer. It keeps
    this object alive while it is held.
    """
    #  reads the data member QList<AxisProperties> AxisRenderer::m_axes1
    address = self.uglySide.call('ritual_get_12AxisRenderer7m_axes1')
    return QList[AxisRenderer.AxisProperties]._cuteInside(address, self)

  @m_axes2.GET
  def _getM_axes2(self) -> QList[AxisProperties]:
    """
    Reads Qt's data member 'QList<AxisRenderer::AxisProperties>
    AxisRenderer::m_axes2' in place: what it gives stands for the member
    itself, and a change made through it changes this AxisRenderer. It keeps
    this object alive while it is held.
    """
    #  reads the data member QList<AxisProperties> AxisRenderer::m_axes2
    address = self.uglySide.call('ritual_get_12AxisRenderer7m_axes2')
    return QList[AxisRenderer.AxisProperties]._cuteInside(address, self)

  @m_horzAxes.GET
  def _getM_horzAxes(self) -> Optional[int]:
    """
    Reads Qt's data member 'QList<AxisRenderer::AxisProperties> *
    AxisRenderer::m_horzAxes'.
    """
    #  reads the data member QList<AxisProperties> * AxisRenderer::m_horzAxes
    return self.uglySide.call('ritual_get_12AxisRenderer10m_horzAxes')

  @m_vertAxes.GET
  def _getM_vertAxes(self) -> Optional[int]:
    """
    Reads Qt's data member 'QList<AxisRenderer::AxisProperties> *
    AxisRenderer::m_vertAxes'.
    """
    #  reads the data member QList<AxisProperties> * AxisRenderer::m_vertAxes
    return self.uglySide.call('ritual_get_12AxisRenderer10m_vertAxes')

  @m_axisGrid.GET
  def _getM_axisGrid(self) -> Optional[AxisGrid]:
    """
    Reads Qt's data member 'AxisGrid * AxisRenderer::m_axisGrid'.
    """
    #  reads the data member AxisGrid * AxisRenderer::m_axisGrid
    address = self.uglySide.call('ritual_get_12AxisRenderer10m_axisGrid')
    from . import AxisGrid
    return AxisGrid._cuteAt(address)

  @m_axisGridShadow.GET
  def _getM_axisGridShadow(self) -> Optional[AxisGrid]:
    """
    Reads Qt's data member 'AxisGrid * AxisRenderer::m_axisGridShadow'.
    """
    #  reads the data member AxisGrid * AxisRenderer::m_axisGridShadow
    address = self.uglySide.call(
        'ritual_get_12AxisRenderer16m_axisGridShadow',
    )
    from . import AxisGrid
    return AxisGrid._cuteAt(address)

  @m_gridHorizontalLinesVisible.GET
  def _getM_gridHorizontalLinesVisible(self) -> bool:
    """
    Reads Qt's data member 'bool AxisRenderer::m_gridHorizontalLinesVisible'.
    """
    #  reads the data member bool AxisRenderer::m_gridHorizontalLinesVisible
    return self.uglySide.call(
        'ritual_get_12AxisRenderer28m_gridHorizontalLinesVisible',
    )

  @m_gridVerticalLinesVisible.GET
  def _getM_gridVerticalLinesVisible(self) -> bool:
    """
    Reads Qt's data member 'bool AxisRenderer::m_gridVerticalLinesVisible'.
    """
    #  reads the data member bool AxisRenderer::m_gridVerticalLinesVisible
    return self.uglySide.call(
        'ritual_get_12AxisRenderer26m_gridVerticalLinesVisible',
    )

  @m_gridHorizontalSubLinesVisible.GET
  def _getM_gridHorizontalSubLinesVisible(self) -> bool:
    """
    Reads Qt's data member 'bool
    AxisRenderer::m_gridHorizontalSubLinesVisible'.
    """
    #  reads the data member bool
    #      AxisRenderer::m_gridHorizontalSubLinesVisible
    return self.uglySide.call(
        'ritual_get_12AxisRenderer31m_gridHorizontalSubLinesVisible',
    )

  @m_gridVerticalSubLinesVisible.GET
  def _getM_gridVerticalSubLinesVisible(self) -> bool:
    """
    Reads Qt's data member 'bool
    AxisRenderer::m_gridVerticalSubLinesVisible'.
    """
    #  reads the data member bool AxisRenderer::m_gridVerticalSubLinesVisible
    return self.uglySide.call(
        'ritual_get_12AxisRenderer29m_gridVerticalSubLinesVisible',
    )

  @m_y1AxisWidth.GET
  def _getM_y1AxisWidth(self) -> float:
    """
    Reads Qt's data member 'qreal AxisRenderer::m_y1AxisWidth'.
    """
    #  reads the data member qreal AxisRenderer::m_y1AxisWidth
    return self.uglySide.call('ritual_get_12AxisRenderer13m_y1AxisWidth')

  @m_y2AxisWidth.GET
  def _getM_y2AxisWidth(self) -> float:
    """
    Reads Qt's data member 'qreal AxisRenderer::m_y2AxisWidth'.
    """
    #  reads the data member qreal AxisRenderer::m_y2AxisWidth
    return self.uglySide.call('ritual_get_12AxisRenderer13m_y2AxisWidth')

  @m_x1AxisHeight.GET
  def _getM_x1AxisHeight(self) -> float:
    """
    Reads Qt's data member 'qreal AxisRenderer::m_x1AxisHeight'.
    """
    #  reads the data member qreal AxisRenderer::m_x1AxisHeight
    return self.uglySide.call('ritual_get_12AxisRenderer14m_x1AxisHeight')

  @m_x2AxisHeight.GET
  def _getM_x2AxisHeight(self) -> float:
    """
    Reads Qt's data member 'qreal AxisRenderer::m_x2AxisHeight'.
    """
    #  reads the data member qreal AxisRenderer::m_x2AxisHeight
    return self.uglySide.call('ritual_get_12AxisRenderer14m_x2AxisHeight')

  @m_dragHandler.GET
  def _getM_dragHandler(self) -> Optional[QQuickDragHandler]:
    """
    Reads Qt's data member 'QQuickDragHandler * AxisRenderer::m_dragHandler'.
    """
    #  reads the data member QQuickDragHandler * AxisRenderer::m_dragHandler
    address = self.uglySide.call('ritual_get_12AxisRenderer13m_dragHandler')
    from ..QtQuick import QQuickDragHandler
    return QQuickDragHandler._cuteAt(address)

  @m_dragState.GET
  def _getM_dragState(self) -> DragState:
    """
    Reads Qt's data member 'AxisRenderer::DragState
    AxisRenderer::m_dragState' in place: what it gives stands for the member
    itself, and a change made through it changes this AxisRenderer. It keeps
    this object alive while it is held.
    """
    #  reads the data member DragState AxisRenderer::m_dragState
    address = self.uglySide.call('ritual_get_12AxisRenderer11m_dragState')
    return AxisRenderer.DragState._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *AxisRenderer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/axisrenderer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *AxisRenderer::metaObject() const
    address = self.uglySide.call('ritual_ZNK12AxisRenderer10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(AxisProperties)
  def hasAxisTitle(self, ax: AxisProperties) -> bool:
    """
    Calls Qt's 'bool AxisRenderer::hasAxisTitle(const AxisProperties &ax)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/axisrenderer.html#hasAxisTitle

    Parameters
    ----------

    ax : AxisProperties
      Passed on as a value: Qt reads the C++ AxisRenderer::AxisProperties,
      which stays Python's own.
    """
    #  bool AxisRenderer::hasAxisTitle(const AxisProperties &ax) const
    return self.uglySide.call(
        'ritual_ZNK12AxisRenderer12hasAxisTitleERKNS_14AxisPropertiesE',
        self._valueOf(ax),
    )

  @overload(AxisProperties)
  def isAxisBottomOrRight(self, ax: AxisProperties) -> bool:
    """
    Calls Qt's 'bool AxisRenderer::isAxisBottomOrRight(const AxisProperties
    &ax) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisrenderer.html#isAxisBottomOrRight

    Parameters
    ----------

    ax : AxisProperties
      Passed on as a value: Qt reads the C++ AxisRenderer::AxisProperties,
      which stays Python's own.
    """
    #  bool AxisRenderer::isAxisBottomOrRight(const AxisProperties &ax) const
    return self.uglySide.call(
        'ritual_ZNK12AxisRenderer19isAxisBottomOrRightERKNS_14AxisPropertie'
        'sE',
        self._valueOf(ax),
    )

  @overload(float, int, str, str)
  def formatValueLabel(
      self,
      number: float,
      decimals: int,
      format: str,
      defaultFormat: str,
  ) -> str:
    """
    Calls Qt's 'QString AxisRenderer::formatValueLabel(double number, int
    decimals, const QString &format, char defaultFormat) const'.

    Qt's own words: https://doc.qt.io/qt-6/axisrenderer.html#formatValueLabel

    Parameters
    ----------

    number : float
      Passed on as it is.

    decimals : int
      Passed on as it is.

    format : str
      Passed on as it is: a QString is made of it for the call.

    defaultFormat : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString AxisRenderer::formatValueLabel(double number, int decimals,
    #      const QString &format, char defaultFormat) const
    return self.uglySide.call(
        'ritual_ZNK12AxisRenderer16formatValueLabelEdiRK7QStringc',
        number, decimals, format, defaultFormat.encode('latin-1'),
    )

  @overload(float)
  def getValueStepsFromRange(self, range: float) -> float:
    """
    Calls Qt's 'double AxisRenderer::getValueStepsFromRange(double range)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisrenderer.html#getValueStepsFromRange

    Parameters
    ----------

    range : float
      Passed on as it is.
    """
    #  double AxisRenderer::getValueStepsFromRange(double range) const
    return self.uglySide.call(
        'ritual_ZNK12AxisRenderer22getValueStepsFromRangeEd', range,
    )

  @overload(float)
  def getValueDecimalsFromRange(self, range: float) -> int:
    """
    Calls Qt's 'int AxisRenderer::getValueDecimalsFromRange(double range)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisrenderer.html#getValueDecimalsFromRange

    Parameters
    ----------

    range : float
      Passed on as it is.
    """
    #  int AxisRenderer::getValueDecimalsFromRange(double range) const
    return self.uglySide.call(
        'ritual_ZNK12AxisRenderer25getValueDecimalsFromRangeEd', range,
    )

  @overload(QAbstractSeries)
  @overload(NoneType)
  def getAxisX(self, series: Optional[QAbstractSeries]) -> AxisProperties:
    """
    Calls Qt's 'const AxisProperties &AxisRenderer::getAxisX(QAbstractSeries
    *series) const'.

    Qt's own words: https://doc.qt.io/qt-6/axisrenderer.html#getAxisX

    Parameters
    ----------

    series : Optional[QAbstractSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    AxisProperties
      A new cute AxisRenderer::AxisProperties around the copy Qt gave back.
      Python owns it.
    """
    #  const AxisProperties &AxisRenderer::getAxisX(QAbstractSeries *series)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK12AxisRenderer8getAxisXEP15QAbstractSeries',
        self._addressOf(series),
    )
    return AxisRenderer.AxisProperties._cuteOwning(address)

  @overload(QAbstractSeries)
  @overload(NoneType)
  def getAxisY(self, series: Optional[QAbstractSeries]) -> AxisProperties:
    """
    Calls Qt's 'const AxisProperties &AxisRenderer::getAxisY(QAbstractSeries
    *series) const'.

    Qt's own words: https://doc.qt.io/qt-6/axisrenderer.html#getAxisY

    Parameters
    ----------

    series : Optional[QAbstractSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    AxisProperties
      A new cute AxisRenderer::AxisProperties around the copy Qt gave back.
      Python owns it.
    """
    #  const AxisProperties &AxisRenderer::getAxisY(QAbstractSeries *series)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK12AxisRenderer8getAxisYEP15QAbstractSeries',
        self._addressOf(series),
    )
    return AxisRenderer.AxisProperties._cuteOwning(address)

  def theme(self) -> Optional[QGraphsTheme]:
    """
    Calls Qt's 'QGraphsTheme *AxisRenderer::theme() const'.

    Qt's own words: https://doc.qt.io/qt-6/axisrenderer.html#theme

    Returns
    -------

    Optional[QGraphsTheme]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphsTheme *AxisRenderer::theme() const
    address = self.uglySide.call('ritual_ZNK12AxisRenderer5themeEv')
    from . import QGraphsTheme
    return QGraphsTheme._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_graph.SET
  def _setM_graph(self, value: QGraphsView) -> None:
    """
    Writes Qt's data member 'QGraphsView * AxisRenderer::m_graph'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QGraphsView
    if not isinstance(value, (QGraphsView, NoneType)):
      raise TypeException('m_graph', value, QGraphsView, NoneType)
    #  writes the data member QGraphsView * AxisRenderer::m_graph
    self.uglySide.call(
        'ritual_set_12AxisRenderer7m_graph', self._addressOf(value),
    )

  @m_initialized.SET
  def _setM_initialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool AxisRenderer::m_initialized'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_initialized', value, bool)
    #  writes the data member bool AxisRenderer::m_initialized
    self.uglySide.call('ritual_set_12AxisRenderer13m_initialized', value)

  @m_wasVertical.SET
  def _setM_wasVertical(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool AxisRenderer::m_wasVertical'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_wasVertical', value, bool)
    #  writes the data member bool AxisRenderer::m_wasVertical
    self.uglySide.call('ritual_set_12AxisRenderer13m_wasVertical', value)

  @m_axes1.SET
  def _setM_axes1(self, value: QList[AxisProperties]) -> None:
    """
    Writes Qt's data member 'QList<AxisRenderer::AxisProperties>
    AxisRenderer::m_axes1'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[AxisRenderer.AxisProperties](value)
    if not isinstance(value, QList[AxisRenderer.AxisProperties]):
      raise TypeException(
          'm_axes1', value, QList[AxisRenderer.AxisProperties])
    #  writes the data member QList<AxisProperties> AxisRenderer::m_axes1
    self.uglySide.call(
        'ritual_set_12AxisRenderer7m_axes1', self._valueOf(value),
    )

  @m_axes2.SET
  def _setM_axes2(self, value: QList[AxisProperties]) -> None:
    """
    Writes Qt's data member 'QList<AxisRenderer::AxisProperties>
    AxisRenderer::m_axes2'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[AxisRenderer.AxisProperties](value)
    if not isinstance(value, QList[AxisRenderer.AxisProperties]):
      raise TypeException(
          'm_axes2', value, QList[AxisRenderer.AxisProperties])
    #  writes the data member QList<AxisProperties> AxisRenderer::m_axes2
    self.uglySide.call(
        'ritual_set_12AxisRenderer7m_axes2', self._valueOf(value),
    )

  @m_axisGrid.SET
  def _setM_axisGrid(self, value: AxisGrid) -> None:
    """
    Writes Qt's data member 'AxisGrid * AxisRenderer::m_axisGrid'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import AxisGrid
    if not isinstance(value, (AxisGrid, NoneType)):
      raise TypeException('m_axisGrid', value, AxisGrid, NoneType)
    #  writes the data member AxisGrid * AxisRenderer::m_axisGrid
    self.uglySide.call(
        'ritual_set_12AxisRenderer10m_axisGrid', self._addressOf(value),
    )

  @m_axisGridShadow.SET
  def _setM_axisGridShadow(self, value: AxisGrid) -> None:
    """
    Writes Qt's data member 'AxisGrid * AxisRenderer::m_axisGridShadow'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import AxisGrid
    if not isinstance(value, (AxisGrid, NoneType)):
      raise TypeException('m_axisGridShadow', value, AxisGrid, NoneType)
    #  writes the data member AxisGrid * AxisRenderer::m_axisGridShadow
    self.uglySide.call(
        'ritual_set_12AxisRenderer16m_axisGridShadow',
        self._addressOf(value),
    )

  @m_gridHorizontalLinesVisible.SET
  def _setM_gridHorizontalLinesVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    AxisRenderer::m_gridHorizontalLinesVisible'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_gridHorizontalLinesVisible', value, bool)
    #  writes the data member bool AxisRenderer::m_gridHorizontalLinesVisible
    self.uglySide.call(
        'ritual_set_12AxisRenderer28m_gridHorizontalLinesVisible', value,
    )

  @m_gridVerticalLinesVisible.SET
  def _setM_gridVerticalLinesVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool AxisRenderer::m_gridVerticalLinesVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_gridVerticalLinesVisible', value, bool)
    #  writes the data member bool AxisRenderer::m_gridVerticalLinesVisible
    self.uglySide.call(
        'ritual_set_12AxisRenderer26m_gridVerticalLinesVisible', value,
    )

  @m_gridHorizontalSubLinesVisible.SET
  def _setM_gridHorizontalSubLinesVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    AxisRenderer::m_gridHorizontalSubLinesVisible'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_gridHorizontalSubLinesVisible', value, bool)
    #  writes the data member bool
    #      AxisRenderer::m_gridHorizontalSubLinesVisible
    self.uglySide.call(
        'ritual_set_12AxisRenderer31m_gridHorizontalSubLinesVisible', value,
    )

  @m_gridVerticalSubLinesVisible.SET
  def _setM_gridVerticalSubLinesVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    AxisRenderer::m_gridVerticalSubLinesVisible'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_gridVerticalSubLinesVisible', value, bool)
    #  writes the data member bool
    #      AxisRenderer::m_gridVerticalSubLinesVisible
    self.uglySide.call(
        'ritual_set_12AxisRenderer29m_gridVerticalSubLinesVisible', value,
    )

  @m_y1AxisWidth.SET
  def _setM_y1AxisWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal AxisRenderer::m_y1AxisWidth'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_y1AxisWidth', value, int, float)
    #  writes the data member qreal AxisRenderer::m_y1AxisWidth
    self.uglySide.call('ritual_set_12AxisRenderer13m_y1AxisWidth', value)

  @m_y2AxisWidth.SET
  def _setM_y2AxisWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal AxisRenderer::m_y2AxisWidth'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_y2AxisWidth', value, int, float)
    #  writes the data member qreal AxisRenderer::m_y2AxisWidth
    self.uglySide.call('ritual_set_12AxisRenderer13m_y2AxisWidth', value)

  @m_x1AxisHeight.SET
  def _setM_x1AxisHeight(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal AxisRenderer::m_x1AxisHeight'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_x1AxisHeight', value, int, float)
    #  writes the data member qreal AxisRenderer::m_x1AxisHeight
    self.uglySide.call('ritual_set_12AxisRenderer14m_x1AxisHeight', value)

  @m_x2AxisHeight.SET
  def _setM_x2AxisHeight(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal AxisRenderer::m_x2AxisHeight'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_x2AxisHeight', value, int, float)
    #  writes the data member qreal AxisRenderer::m_x2AxisHeight
    self.uglySide.call('ritual_set_12AxisRenderer14m_x2AxisHeight', value)

  @m_dragHandler.SET
  def _setM_dragHandler(self, value: QQuickDragHandler) -> None:
    """
    Writes Qt's data member 'QQuickDragHandler *
    AxisRenderer::m_dragHandler'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick import QQuickDragHandler
    if not isinstance(value, (QQuickDragHandler, NoneType)):
      raise TypeException(
          'm_dragHandler', value, QQuickDragHandler, NoneType)
    #  writes the data member QQuickDragHandler * AxisRenderer::m_dragHandler
    self.uglySide.call(
        'ritual_set_12AxisRenderer13m_dragHandler', self._addressOf(value),
    )

  @m_dragState.SET
  def _setM_dragState(self, value: DragState) -> None:
    """
    Writes Qt's data member 'AxisRenderer::DragState
    AxisRenderer::m_dragState'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, AxisRenderer.DragState):
      raise TypeException('m_dragState', value, AxisRenderer.DragState)
    #  writes the data member DragState AxisRenderer::m_dragState
    self.uglySide.call(
        'ritual_set_12AxisRenderer11m_dragState', self._valueOf(value),
    )

  @overload(QQuickItem, str, bool)
  @overload(NoneType, str, bool)
  @overload(QQuickItem, str, bool, QQuickText.HAlignment)
  @overload(NoneType, str, bool, QQuickText.HAlignment)
  @overload(
      QQuickItem, str, bool, QQuickText.HAlignment, QQuickText.VAlignment,
  )
  @overload(
      NoneType, str, bool, QQuickText.HAlignment, QQuickText.VAlignment,
  )
  @overload(
      QQuickItem, str, bool, QQuickText.HAlignment, QQuickText.VAlignment,
      Qt.TextElideMode,
  )
  @overload(
      NoneType, str, bool, QQuickText.HAlignment, QQuickText.VAlignment,
      Qt.TextElideMode,
  )
  def setLabelTextProperties(
      self,
      item: Optional[QQuickItem],
      text: str,
      xAxis: bool,
      hAlign: QQuickText.HAlignment = QQuickText.HAlignment.AlignHCenter,
      vAlign: QQuickText.VAlignment = QQuickText.VAlignment.AlignVCenter,
      elide: Qt.TextElideMode = Qt.TextElideMode.ElideNone,
  ) -> None:
    """
    Calls Qt's 'void AxisRenderer::setLabelTextProperties(QQuickItem *item,
    const QString &text, bool xAxis, QQuickText::HAlignment hAlign,
    QQuickText::VAlignment vAlign, Qt::TextElideMode elide)'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisrenderer.html#setLabelTextProperties

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    text : str
      Passed on as it is: a QString is made of it for the call.

    xAxis : bool
      Passed on as it is.

    hAlign : QQuickText.HAlignment
      Passed on as its number. May be left out, as in Qt: it is then
      QQuickText.HAlignment.AlignHCenter.

    vAlign : QQuickText.VAlignment
      Passed on as its number. May be left out, as in Qt: it is then
      QQuickText.VAlignment.AlignVCenter.

    elide : Qt.TextElideMode
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.TextElideMode.ElideNone.
    """
    #  void AxisRenderer::setLabelTextProperties(QQuickItem *item, const
    #      QString &text, bool xAxis, QQuickText::HAlignment hAlign,
    #      QQuickText::VAlignment vAlign, Qt::TextElideMode elide)
    self.uglySide.call(
        'ritual_ZN12AxisRenderer22setLabelTextPropertiesEP10QQuickItemRK7QS'
        'tringbN10QQuickText10HAlignmentENS5_10VAlignmentEN2Qt13TextElideMo'
        'deE',
        self._addressOf(item), text, xAxis, hAlign.value, vAlign.value,
        elide.value,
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
    Qt's 'AxisRenderer::AxisRenderer(QQuickItem *parent)': leans on
    'AxisRenderer::qt_metacall(QMetaObject::Call, int, void**)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'AxisRenderer.__init__' has no cute function yet. Qt's "
        "'AxisRenderer::AxisRenderer(QQuickItem *parent)': leans on "
        "'AxisRenderer::qt_metacall(QMetaObject::Call, int, void**)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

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

  def initialize(self) -> None:
    """
    Calls Qt's 'void AxisRenderer::initialize()'.

    Qt's own words: https://doc.qt.io/qt-6/axisrenderer.html#initialize
    """
    #  void AxisRenderer::initialize()
    self.uglySide.call('ritual_ZN12AxisRenderer10initializeEv')

  @overload(QWheelEvent)
  @overload(NoneType)
  def handleWheel(self, event: Optional[QWheelEvent]) -> bool:
    """
    Calls Qt's 'bool AxisRenderer::handleWheel(QWheelEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/axisrenderer.html#handleWheel

    Parameters
    ----------

    event : Optional[QWheelEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool AxisRenderer::handleWheel(QWheelEvent *event)
    return self.uglySide.call(
        'ritual_ZN12AxisRenderer11handleWheelEP11QWheelEvent',
        self._addressOf(event),
    )

  @overload(float)
  def handlePinchScale(self, delta: float) -> None:
    """
    Calls Qt's 'void AxisRenderer::handlePinchScale(qreal delta)'.

    Qt's own words: https://doc.qt.io/qt-6/axisrenderer.html#handlePinchScale

    Parameters
    ----------

    delta : float
      Passed on as it is.
    """
    #  void AxisRenderer::handlePinchScale(qreal delta)
    self.uglySide.call('ritual_ZN12AxisRenderer16handlePinchScaleEd', delta)

  @overload(QPointingDevice.GrabTransition, QEventPoint)
  def handlePinchGrab(
      self,
      transition: QPointingDevice.GrabTransition,
      point: QEventPoint,
  ) -> None:
    """
    Calls Qt's 'void
    AxisRenderer::handlePinchGrab(QPointingDevice::GrabTransition transition,
    QEventPoint point)'.

    Qt's own words: https://doc.qt.io/qt-6/axisrenderer.html#handlePinchGrab

    Parameters
    ----------

    transition : QPointingDevice.GrabTransition
      Passed on as its number.

    point : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.
    """
    #  void AxisRenderer::handlePinchGrab(QPointingDevice::GrabTransition
    #      transition, QEventPoint point)
    self.uglySide.call(
        'ritual_ZN12AxisRenderer15handlePinchGrabEN15QPointingDevice14GrabT'
        'ransitionE11QEventPoint',
        transition.value, self._valueOf(point),
    )

  def updateAxisTitles(self) -> None:
    """
    Calls Qt's 'void AxisRenderer::updateAxisTitles()'.

    Qt's own words: https://doc.qt.io/qt-6/axisrenderer.html#updateAxisTitles
    """
    #  void AxisRenderer::updateAxisTitles()
    self.uglySide.call('ritual_ZN12AxisRenderer16updateAxisTitlesEv')

  def createDragHandler(self) -> None:
    """
    Calls Qt's 'void AxisRenderer::createDragHandler()'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisrenderer.html#createDragHandler
    """
    #  void AxisRenderer::createDragHandler()
    self.uglySide.call('ritual_ZN12AxisRenderer17createDragHandlerEv')

  def deleteDragHandler(self) -> None:
    """
    Calls Qt's 'void AxisRenderer::deleteDragHandler()'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisrenderer.html#deleteDragHandler
    """
    #  void AxisRenderer::deleteDragHandler()
    self.uglySide.call('ritual_ZN12AxisRenderer17deleteDragHandlerEv')

  @overload(QVector2D)
  def onTranslationChanged(self, delta: QVector2D) -> None:
    """
    Calls Qt's 'void AxisRenderer::onTranslationChanged(QVector2D delta)'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisrenderer.html#onTranslationChanged

    Parameters
    ----------

    delta : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.
    """
    #  void AxisRenderer::onTranslationChanged(QVector2D delta)
    self.uglySide.call(
        'ritual_ZN12AxisRenderer20onTranslationChangedE9QVector2D',
        self._valueOf(delta),
    )

  @overload(QPointingDevice.GrabTransition, QEventPoint)
  def onGrabChanged(
      self,
      transition: QPointingDevice.GrabTransition,
      point: QEventPoint,
  ) -> None:
    """
    Calls Qt's 'void
    AxisRenderer::onGrabChanged(QPointingDevice::GrabTransition transition,
    QEventPoint point)'.

    Qt's own words: https://doc.qt.io/qt-6/axisrenderer.html#onGrabChanged

    Parameters
    ----------

    transition : QPointingDevice.GrabTransition
      Passed on as its number.

    point : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.
    """
    #  void AxisRenderer::onGrabChanged(QPointingDevice::GrabTransition
    #      transition, QEventPoint point)
    self.uglySide.call(
        'ritual_ZN12AxisRenderer13onGrabChangedEN15QPointingDevice14GrabTra'
        'nsitionE11QEventPoint',
        transition.value, self._valueOf(point),
    )

  @overload(QVector2D)
  def windowToAxisCoords(self, coords: QVector2D) -> QVector2D:
    """
    Calls Qt's 'QVector2D AxisRenderer::windowToAxisCoords(QVector2D
    coords)'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisrenderer.html#windowToAxisCoords

    Parameters
    ----------

    coords : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.

    Returns
    -------

    QVector2D
      A new cute QVector2D around the copy Qt gave back. Python owns it.
    """
    #  QVector2D AxisRenderer::windowToAxisCoords(QVector2D coords)
    address = self.uglySide.call(
        'ritual_ZN12AxisRenderer18windowToAxisCoordsE9QVector2D',
        self._valueOf(coords),
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteOwning(address)

  @overload(QAbstractAxis, float)
  @overload(NoneType, float)
  def calculateZoom(
      self,
      axis: Optional[QAbstractAxis],
      delta: float,
  ) -> bool:
    """
    Calls Qt's 'bool AxisRenderer::calculateZoom(QAbstractAxis *axis, qreal
    delta)'.

    Qt's own words: https://doc.qt.io/qt-6/axisrenderer.html#calculateZoom

    Parameters
    ----------

    axis : Optional[QAbstractAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    delta : float
      Passed on as it is.
    """
    #  bool AxisRenderer::calculateZoom(QAbstractAxis *axis, qreal delta)
    return self.uglySide.call(
        'ritual_ZN12AxisRenderer13calculateZoomEP13QAbstractAxisd',
        self._addressOf(axis), delta,
    )

  @overload(float)
  def zoom(self, delta: float) -> bool:
    """
    Calls Qt's 'bool AxisRenderer::zoom(qreal delta)'.

    Qt's own words: https://doc.qt.io/qt-6/axisrenderer.html#zoom

    Parameters
    ----------

    delta : float
      Passed on as it is.
    """
    #  bool AxisRenderer::zoom(qreal delta)
    return self.uglySide.call('ritual_ZN12AxisRenderer4zoomEd', delta)

  @staticmethod
  def handlePolish(*__, **_) -> Never:
    """
    Qt's 'void AxisRenderer::handlePolish()': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: use
    of undeclared identifier 'QGraphs2DAxisRendererHandlePolish'.
    """
    raise NotImplementedError(
        "'AxisRenderer.handlePolish' has no cute function yet. Qt's 'void "
        "AxisRenderer::handlePolish()': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "use of undeclared identifier 'QGraphs2DAxisRendererHandlePolish'.")

  @staticmethod
  def populateAxisItems(*__, **_) -> Never:
    """
    Qt's 'void AxisRenderer::populateAxisItems()': leans on
    'AxisTicker::origoChanged()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'AxisRenderer.populateAxisItems' has no cute function yet. Qt's "
        "'void AxisRenderer::populateAxisItems()': leans on "
        "'AxisTicker::origoChanged()', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def updateAxis(*__, **_) -> Never:
    """
    Qt's 'void AxisRenderer::updateAxis()': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'QGraphs2DAxisRendererUpdateAxis'.
    """
    raise NotImplementedError(
        "'AxisRenderer.updateAxis' has no cute function yet. Qt's 'void "
        "AxisRenderer::updateAxis()': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'QGraphs2DAxisRendererUpdateAxis'.")

  @staticmethod
  def updateAxisGrid(*__, **_) -> Never:
    """
    Qt's 'void AxisRenderer::updateAxisGrid()': leans on
    'AxisGrid::gridColorChanged()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'AxisRenderer.updateAxisGrid' has no cute function yet. Qt's 'void "
        "AxisRenderer::updateAxisGrid()': leans on "
        "'AxisGrid::gridColorChanged()', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def updateAxisGridShadow(*__, **_) -> Never:
    """
    Qt's 'void AxisRenderer::updateAxisGridShadow()': leans on
    'AxisGrid::gridColorChanged()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'AxisRenderer.updateAxisGridShadow' has no cute function yet. Qt's "
        "'void AxisRenderer::updateAxisGridShadow()': leans on "
        "'AxisGrid::gridColorChanged()', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def updateAxisLabelItems(*__, **_) -> Never:
    """
    Qt's 'void AxisRenderer::updateAxisLabelItems(QList<QQuickItem *>
    &textItems, qsizetype neededSize, QQmlComponent *component)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier
    'QGraphs2DAxisRendererUpdateAxisLabelItems'.
    """
    raise NotImplementedError(
        "'AxisRenderer.updateAxisLabelItems' has no cute function yet. Qt's "
        "'void AxisRenderer::updateAxisLabelItems(QList<QQuickItem *> "
        "&textItems, qsizetype neededSize, QQmlComponent *component)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'QGraphs2DAxisRendererUpdateAxisLabelItems'.")

  @staticmethod
  def updateAxisMeasurements(*__, **_) -> Never:
    """
    Qt's 'void AxisRenderer::updateAxisMeasurements()': leans on
    'AxisTicker::origoChanged()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'AxisRenderer.updateAxisMeasurements' has no cute function yet. "
        "Qt's 'void AxisRenderer::updateAxisMeasurements()': leans on "
        "'AxisTicker::origoChanged()', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def updateAxisTickers(*__, **_) -> Never:
    """
    Qt's 'void AxisRenderer::updateAxisTickers()': leans on
    'AxisTicker::baseChanged()', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'AxisRenderer.updateAxisTickers' has no cute function yet. Qt's "
        "'void AxisRenderer::updateAxisTickers()': leans on "
        "'AxisTicker::baseChanged()', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def updateAxisTickersShadow(*__, **_) -> Never:
    """
    Qt's 'void AxisRenderer::updateAxisTickersShadow()': leans on
    'AxisTicker::baseChanged()', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'AxisRenderer.updateAxisTickersShadow' has no cute function yet. "
        "Qt's 'void AxisRenderer::updateAxisTickersShadow()': leans on "
        "'AxisTicker::baseChanged()', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def updateBarXAxisLabels(*__, **_) -> Never:
    """
    Qt's 'void AxisRenderer::updateBarXAxisLabels(AxisProperties &ax, const
    QRectF rect)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'QGraphs2DAxisRendererUpdateBarXAxisLabels'.
    """
    raise NotImplementedError(
        "'AxisRenderer.updateBarXAxisLabels' has no cute function yet. Qt's "
        "'void AxisRenderer::updateBarXAxisLabels(AxisProperties &ax, const "
        "QRectF rect)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'QGraphs2DAxisRendererUpdateBarXAxisLabels'.")

  @staticmethod
  def updateBarYAxisLabels(*__, **_) -> Never:
    """
    Qt's 'void AxisRenderer::updateBarYAxisLabels(AxisProperties &ax, const
    QRectF rect)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'QGraphs2DAxisRendererUpdateBarYAxisLabels'.
    """
    raise NotImplementedError(
        "'AxisRenderer.updateBarYAxisLabels' has no cute function yet. Qt's "
        "'void AxisRenderer::updateBarYAxisLabels(AxisProperties &ax, const "
        "QRectF rect)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'QGraphs2DAxisRendererUpdateBarYAxisLabels'.")

  @staticmethod
  def updateDateTimeXAxisLabels(*__, **_) -> Never:
    """
    Qt's 'void AxisRenderer::updateDateTimeXAxisLabels(AxisProperties &ax,
    const QRectF rect)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: use of undeclared
    identifier 'QGraphs2DAxisRendererUpdateDateTimeXAxisLabels'.
    """
    raise NotImplementedError(
        "'AxisRenderer.updateDateTimeXAxisLabels' has no cute function yet. "
        "Qt's 'void AxisRenderer::updateDateTimeXAxisLabels(AxisProperties "
        "&ax, const QRectF rect)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier "
        "'QGraphs2DAxisRendererUpdateDateTimeXAxisLabels'.")

  @staticmethod
  def updateDateTimeYAxisLabels(*__, **_) -> Never:
    """
    Qt's 'void AxisRenderer::updateDateTimeYAxisLabels(AxisProperties &ax,
    const QRectF rect)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: use of undeclared
    identifier 'QGraphs2DAxisRendererUpdateDateTimeYAxisLabels'.
    """
    raise NotImplementedError(
        "'AxisRenderer.updateDateTimeYAxisLabels' has no cute function yet. "
        "Qt's 'void AxisRenderer::updateDateTimeYAxisLabels(AxisProperties "
        "&ax, const QRectF rect)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier "
        "'QGraphs2DAxisRendererUpdateDateTimeYAxisLabels'.")

  @staticmethod
  def updateLogValueXAxisLabels(*__, **_) -> Never:
    """
    Qt's 'void AxisRenderer::updateLogValueXAxisLabels(AxisProperties &ax,
    const QRectF rect)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: use of undeclared
    identifier 'QGraphs2DAxisRendererUpdateLogValueXAxisLabels'.
    """
    raise NotImplementedError(
        "'AxisRenderer.updateLogValueXAxisLabels' has no cute function yet. "
        "Qt's 'void AxisRenderer::updateLogValueXAxisLabels(AxisProperties "
        "&ax, const QRectF rect)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier "
        "'QGraphs2DAxisRendererUpdateLogValueXAxisLabels'.")

  @staticmethod
  def updateLogValueYAxisLabels(*__, **_) -> Never:
    """
    Qt's 'void AxisRenderer::updateLogValueYAxisLabels(AxisProperties &ax,
    const QRectF rect)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: use of undeclared
    identifier 'QGraphs2DAxisRendererUpdateLogValueYAxisLabels'.
    """
    raise NotImplementedError(
        "'AxisRenderer.updateLogValueYAxisLabels' has no cute function yet. "
        "Qt's 'void AxisRenderer::updateLogValueYAxisLabels(AxisProperties "
        "&ax, const QRectF rect)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier "
        "'QGraphs2DAxisRendererUpdateLogValueYAxisLabels'.")

  @staticmethod
  def updateValueXAxisLabels(*__, **_) -> Never:
    """
    Qt's 'void AxisRenderer::updateValueXAxisLabels(AxisProperties &ax, const
    QRectF rect)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'QGraphs2DAxisRendererUpdateValueXAxisLabels'.
    """
    raise NotImplementedError(
        "'AxisRenderer.updateValueXAxisLabels' has no cute function yet. "
        "Qt's 'void AxisRenderer::updateValueXAxisLabels(AxisProperties "
        "&ax, const QRectF rect)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier "
        "'QGraphs2DAxisRendererUpdateValueXAxisLabels'.")

  @staticmethod
  def updateValueYAxisLabels(*__, **_) -> Never:
    """
    Qt's 'void AxisRenderer::updateValueYAxisLabels(AxisProperties &ax, const
    QRectF rect)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'QGraphs2DAxisRendererUpdateValueYAxisLabels'.
    """
    raise NotImplementedError(
        "'AxisRenderer.updateValueYAxisLabels' has no cute function yet. "
        "Qt's 'void AxisRenderer::updateValueYAxisLabels(AxisProperties "
        "&ax, const QRectF rect)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier "
        "'QGraphs2DAxisRendererUpdateValueYAxisLabels'.")
