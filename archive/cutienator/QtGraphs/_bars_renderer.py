"""
BarsRenderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/barsrenderer_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means BarsRenderer to be private: it declares the class in a header it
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
from ..QtQuick import QQuickItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QColor, QEventPoint, QHoverEvent
  from ..QtQuick import QQuickText
  from . import QAbstractSeries, QBarSeries, QBarSet
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractSeries = WAIT['QtGraphs:QAbstractSeries']
  QBarSeries = WAIT['QtGraphs:QBarSeries']
  QBarSet = WAIT['QtGraphs:QBarSet']
  QEventPoint = WAIT['QEventPoint']
  QHoverEvent = WAIT['QHoverEvent']
  QQuickText = WAIT['QQuickText']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class BarsRenderer(QQuickItem):
  """
  The cute side of Qt's BarsRenderer: a plain Python object standing in front
  of one C++ BarsRenderer.

  It is built on the cute 'QQuickItem', as Qt's BarsRenderer is built on Qt's
  QQuickItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's BarsRenderer that has a ritual and that Python can
  call so far, 14 names in all: 'metaObject', 'synchronizeData',
  'updateSeries', 'seriesAboutToBeRemoved', 'handleHoverMove', 'getSetColor',
  'getSetSelectedColor', 'getSetBorderColor', 'getSetBorderWidth',
  'generateLabelText', 'positionLabelItem', 'onSingleTapped',
  'onDoubleTapped', 'onPressedChanged'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's BarsRenderer that Python can read are attributes, 5 in all:
  'm_graph', 'm_tapHandler', 'm_currentHoverSeries', 'm_colorIndex',
  'm_barMargin'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *BarsRenderer::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int BarsRenderer::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'BarsRenderer::~BarsRenderer()': the destructor: Python never
    removes a C++ BarsRenderer.
  - Qt's 'void BarsRenderer::paintSnapshot(const PaintSnapshot &snapshot,
    QCanvasPainter *p)': names 'BarsRenderer::PaintSnapshot', which has no
    cute class yet.
  - Qt's 'PaintSnapshot BarsRenderer::paintSnapshot() const': gives a type
    Python has no way to take yet.
  - Qt's 'void BarsRenderer::afterUpdate(QList<QAbstractSeries *>
    &cleanupSeries)': names a list of 'QAbstractSeries', whose class has no
    rituals of that list, so its cute class makes no kind of list of it.
  - Qt's 'void BarsRenderer::afterPolish(QList<QAbstractSeries *>
    &cleanupSeries)': names a list of 'QAbstractSeries', whose class has no
    rituals of that list, so its cute class makes no kind of list of it.

  What has no ritual
  ------------------

  9 of the 30 functions Qt declares: 5 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 2 not a gap;
  2 leans on 'BarsRenderer.

  What to expect
  --------------

  - The C++ BarsRenderer is created at the first use, not by
    'BarsRenderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ BarsRenderer.
  - Qt tells when it has removed the C++ BarsRenderer. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Each name of Qt's BarsRenderer that has no cute function yet, '__init__',
    'afterPolish', 'afterUpdate', 'handlePolish', 'paintSnapshot',
    'updateComponents', 'updateHorizontalBars', 'updateValueLabels',
    'updateVerticalBars', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The classes Qt writes inside BarsRenderer, each a class in here as in
  #  C++.

  class BarSelectionRect(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's BarsRenderer::BarSelectionRect: a plain Python
    object standing in front of one C++ BarsRenderer::BarSelectionRect.

    C++ hands a BarsRenderer::BarSelectionRect around as a copy, so every C++
    BarsRenderer::BarSelectionRect behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's BarsRenderer::BarSelectionRect yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    BarsRenderer::BarSelectionRect that Python can read are attributes, 3 in
    all: 'series', 'barSet', 'rects'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'BarsRenderer::BarSelectionRect::~BarSelectionRect()': the
      destructor: Python removes its C++ BarsRenderer::BarSelectionRect by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ BarsRenderer::BarSelectionRect is created at the first use, not
      by 'BarsRenderer::BarSelectionRect(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a BarsRenderer::BarSelectionRect back gives a copy
      the ritual made for Python, in a new cute
      BarsRenderer::BarSelectionRect.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'BarsRenderer::BarSelectionRect'

    #  Qt's '~BarsRenderer::BarSelectionRect()'. Naming it makes this a value
    #  class: Python owns every C++ BarsRenderer::BarSelectionRect behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12BarsRenderer16BarSelectionRectD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's BarsRenderer::BarSelectionRect, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    series = Field()
    barSet = Field()
    rects = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @series.GET
    def _getSeries(self) -> Optional[QBarSeries]:
      """
      Reads Qt's data member 'QBarSeries *
      BarsRenderer::BarSelectionRect::series'.
      """
      #  reads the data member QBarSeries *
      #      BarsRenderer::BarSelectionRect::series
      address = self.uglySide.call(
          'ritual_get_12BarsRenderer16BarSelectionRect6series',
      )
      from . import QBarSeries
      return QBarSeries._cuteAt(address)

    @barSet.GET
    def _getBarSet(self) -> Optional[QBarSet]:
      """
      Reads Qt's data member 'QBarSet *
      BarsRenderer::BarSelectionRect::barSet'.
      """
      #  reads the data member QBarSet *
      #      BarsRenderer::BarSelectionRect::barSet
      address = self.uglySide.call(
          'ritual_get_12BarsRenderer16BarSelectionRect6barSet',
      )
      from . import QBarSet
      return QBarSet._cuteAt(address)

    @rects.GET
    def _getRects(self) -> QList[QRectF]:
      """
      Reads Qt's data member 'QList<QRectF>
      BarsRenderer::BarSelectionRect::rects' in place: what it gives stands
      for the member itself, and a change made through it changes this
      BarsRenderer::BarSelectionRect. It keeps this object alive while it is
      held.
      """
      #  reads the data member QList<QRectF>
      #      BarsRenderer::BarSelectionRect::rects
      address = self.uglySide.call(
          'ritual_get_12BarsRenderer16BarSelectionRect5rects',
      )
      from ..QtCore import QRectF
      return QList[QRectF]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @series.SET
    def _setSeries(self, value: QBarSeries) -> None:
      """
      Writes Qt's data member 'QBarSeries *
      BarsRenderer::BarSelectionRect::series'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QBarSeries
      if not isinstance(value, (QBarSeries, NoneType)):
        raise TypeException('series', value, QBarSeries, NoneType)
      #  writes the data member QBarSeries *
      #      BarsRenderer::BarSelectionRect::series
      self.uglySide.call(
          'ritual_set_12BarsRenderer16BarSelectionRect6series',
          self._addressOf(value),
      )

    @barSet.SET
    def _setBarSet(self, value: QBarSet) -> None:
      """
      Writes Qt's data member 'QBarSet *
      BarsRenderer::BarSelectionRect::barSet'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QBarSet
      if not isinstance(value, (QBarSet, NoneType)):
        raise TypeException('barSet', value, QBarSet, NoneType)
      #  writes the data member QBarSet *
      #      BarsRenderer::BarSelectionRect::barSet
      self.uglySide.call(
          'ritual_set_12BarsRenderer16BarSelectionRect6barSet',
          self._addressOf(value),
      )

    @rects.SET
    def _setRects(self, value: QList[QRectF]) -> None:
      """
      Writes Qt's data member 'QList<QRectF>
      BarsRenderer::BarSelectionRect::rects'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QRectF
      if isinstance(value, (list, tuple)):
        value = QList[QRectF](value)
      if not isinstance(value, QList[QRectF]):
        raise TypeException('rects', value, QList[QRectF])
      #  writes the data member QList<QRectF>
      #      BarsRenderer::BarSelectionRect::rects
      self.uglySide.call(
          'ritual_set_12BarsRenderer16BarSelectionRect5rects',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BarSelectionRect:
      """
      Gives a new BarsRenderer::BarSelectionRect made by Qt's copy
      constructor: a C++ BarsRenderer::BarSelectionRect of its own, which
      Python owns, holding what this one holds.
      """
      return BarsRenderer.BarSelectionRect(self)

    def __deepcopy__(self, memo: dict) -> BarSelectionRect:
      """As '__copy__': C++ copies a BarsRenderer::BarSelectionRect whole."""
      return BarsRenderer.BarSelectionRect(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'BarsRenderer::BarSelectionRect::BarSelectionRect()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/barsrenderer-barselectionrect.html
      """
      #  BarsRenderer::BarSelectionRect::BarSelectionRect()
      self._noteCreation(
          BarsRenderer.BarSelectionRect, lambda: Rituals.callFrom(
              'QtGraphs', 'ritual_ZN12BarsRenderer16BarSelectionRectC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: BarsRenderer.BarSelectionRect) -> None:
      """
      Notes what was given, for Qt's
      'BarsRenderer::BarSelectionRect::BarSelectionRect(const
      BarsRenderer::BarSelectionRect &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/barsrenderer-barselectionrect.html

      Parameters
      ----------

      other : BarsRenderer.BarSelectionRect
        Passed on as a value: Qt reads the C++
        BarsRenderer::BarSelectionRect, which stays Python's own.
      """
      #  BarsRenderer::BarSelectionRect::BarSelectionRect(const
      #      BarsRenderer::BarSelectionRect &other)
      self._noteCreation(
          BarsRenderer.BarSelectionRect, lambda: Rituals.callFrom(
              'QtGraphs',
              'ritual_ZN12BarsRenderer16BarSelectionRectC1ERKS0_',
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

  class BarSeriesData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's BarsRenderer::BarSeriesData: a plain Python object
    standing in front of one C++ BarsRenderer::BarSeriesData.

    C++ hands a BarsRenderer::BarSeriesData around as a copy, so every C++
    BarsRenderer::BarSeriesData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's BarsRenderer::BarSeriesData yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    BarsRenderer::BarSeriesData that Python can read are attributes, 8 in
    all: 'rect', 'color', 'borderColor', 'label', 'labelColor', 'value',
    'borderWidth', 'isSelected'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'BarsRenderer::BarSeriesData::~BarSeriesData()': the destructor:
      Python removes its C++ BarsRenderer::BarSeriesData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ BarsRenderer::BarSeriesData is created at the first use, not by
      'BarsRenderer::BarSeriesData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a BarsRenderer::BarSeriesData back gives a copy the
      ritual made for Python, in a new cute BarsRenderer::BarSeriesData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'BarsRenderer::BarSeriesData'

    #  Qt's '~BarsRenderer::BarSeriesData()'. Naming it makes this a value
    #  class: Python owns every C++ BarsRenderer::BarSeriesData behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12BarsRenderer13BarSeriesDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's BarsRenderer::BarSeriesData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    rect = Field()
    color = Field()
    borderColor = Field()
    label = Field()
    labelColor = Field()
    value = Field()
    borderWidth = Field()
    isSelected = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @rect.GET
    def _getRect(self) -> QRectF:
      """
      Reads Qt's data member 'QRectF BarsRenderer::BarSeriesData::rect' in
      place: what it gives stands for the member itself, and a change made
      through it changes this BarsRenderer::BarSeriesData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QRectF BarsRenderer::BarSeriesData::rect
      address = self.uglySide.call(
          'ritual_get_12BarsRenderer13BarSeriesData4rect',
      )
      from ..QtCore import QRectF
      return QRectF._cuteInside(address, self)

    @color.GET
    def _getColor(self) -> QColor:
      """
      Reads Qt's data member 'QColor BarsRenderer::BarSeriesData::color' in
      place: what it gives stands for the member itself, and a change made
      through it changes this BarsRenderer::BarSeriesData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QColor BarsRenderer::BarSeriesData::color
      address = self.uglySide.call(
          'ritual_get_12BarsRenderer13BarSeriesData5color',
      )
      from ..QtGui import QColor
      return QColor._cuteInside(address, self)

    @borderColor.GET
    def _getBorderColor(self) -> QColor:
      """
      Reads Qt's data member 'QColor
      BarsRenderer::BarSeriesData::borderColor' in place: what it gives
      stands for the member itself, and a change made through it changes this
      BarsRenderer::BarSeriesData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QColor
      #      BarsRenderer::BarSeriesData::borderColor
      address = self.uglySide.call(
          'ritual_get_12BarsRenderer13BarSeriesData11borderColor',
      )
      from ..QtGui import QColor
      return QColor._cuteInside(address, self)

    @label.GET
    def _getLabel(self) -> str:
      """
      Reads Qt's data member 'QString BarsRenderer::BarSeriesData::label'.
      """
      #  reads the data member QString BarsRenderer::BarSeriesData::label
      return self.uglySide.call(
          'ritual_get_12BarsRenderer13BarSeriesData5label',
      )

    @labelColor.GET
    def _getLabelColor(self) -> QColor:
      """
      Reads Qt's data member 'QColor BarsRenderer::BarSeriesData::labelColor'
      in place: what it gives stands for the member itself, and a change made
      through it changes this BarsRenderer::BarSeriesData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QColor BarsRenderer::BarSeriesData::labelColor
      address = self.uglySide.call(
          'ritual_get_12BarsRenderer13BarSeriesData10labelColor',
      )
      from ..QtGui import QColor
      return QColor._cuteInside(address, self)

    @value.GET
    def _getValue(self) -> float:
      """
      Reads Qt's data member 'float BarsRenderer::BarSeriesData::value'.
      """
      #  reads the data member float BarsRenderer::BarSeriesData::value
      return self.uglySide.call(
          'ritual_get_12BarsRenderer13BarSeriesData5value',
      )

    @borderWidth.GET
    def _getBorderWidth(self) -> float:
      """
      Reads Qt's data member 'float
      BarsRenderer::BarSeriesData::borderWidth'.
      """
      #  reads the data member float BarsRenderer::BarSeriesData::borderWidth
      return self.uglySide.call(
          'ritual_get_12BarsRenderer13BarSeriesData11borderWidth',
      )

    @isSelected.GET
    def _getIsSelected(self) -> bool:
      """
      Reads Qt's data member 'bool BarsRenderer::BarSeriesData::isSelected'.
      """
      #  reads the data member bool BarsRenderer::BarSeriesData::isSelected
      return self.uglySide.call(
          'ritual_get_12BarsRenderer13BarSeriesData10isSelected',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @rect.SET
    def _setRect(self, value: QRectF) -> None:
      """
      Writes Qt's data member 'QRectF BarsRenderer::BarSeriesData::rect'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRectF
      if not isinstance(value, QRectF):
        raise TypeException('rect', value, QRectF)
      #  writes the data member QRectF BarsRenderer::BarSeriesData::rect
      self.uglySide.call(
          'ritual_set_12BarsRenderer13BarSeriesData4rect',
          self._valueOf(value),
      )

    @color.SET
    def _setColor(self, value: QColor) -> None:
      """
      Writes Qt's data member 'QColor BarsRenderer::BarSeriesData::color'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QColor
      if not isinstance(value, QColor):
        raise TypeException('color', value, QColor)
      #  writes the data member QColor BarsRenderer::BarSeriesData::color
      self.uglySide.call(
          'ritual_set_12BarsRenderer13BarSeriesData5color',
          self._valueOf(value),
      )

    @borderColor.SET
    def _setBorderColor(self, value: QColor) -> None:
      """
      Writes Qt's data member 'QColor
      BarsRenderer::BarSeriesData::borderColor'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QColor
      if not isinstance(value, QColor):
        raise TypeException('borderColor', value, QColor)
      #  writes the data member QColor
      #      BarsRenderer::BarSeriesData::borderColor
      self.uglySide.call(
          'ritual_set_12BarsRenderer13BarSeriesData11borderColor',
          self._valueOf(value),
      )

    @label.SET
    def _setLabel(self, value: str) -> None:
      """
      Writes Qt's data member 'QString BarsRenderer::BarSeriesData::label'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('label', value, str)
      #  writes the data member QString BarsRenderer::BarSeriesData::label
      self.uglySide.call(
          'ritual_set_12BarsRenderer13BarSeriesData5label', value,
      )

    @labelColor.SET
    def _setLabelColor(self, value: QColor) -> None:
      """
      Writes Qt's data member 'QColor
      BarsRenderer::BarSeriesData::labelColor'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QColor
      if not isinstance(value, QColor):
        raise TypeException('labelColor', value, QColor)
      #  writes the data member QColor
      #      BarsRenderer::BarSeriesData::labelColor
      self.uglySide.call(
          'ritual_set_12BarsRenderer13BarSeriesData10labelColor',
          self._valueOf(value),
      )

    @value.SET
    def _setValue(self, value: float) -> None:
      """
      Writes Qt's data member 'float BarsRenderer::BarSeriesData::value'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('value', value, int, float)
      #  writes the data member float BarsRenderer::BarSeriesData::value
      self.uglySide.call(
          'ritual_set_12BarsRenderer13BarSeriesData5value', value,
      )

    @borderWidth.SET
    def _setBorderWidth(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      BarsRenderer::BarSeriesData::borderWidth'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('borderWidth', value, int, float)
      #  writes the data member float
      #      BarsRenderer::BarSeriesData::borderWidth
      self.uglySide.call(
          'ritual_set_12BarsRenderer13BarSeriesData11borderWidth', value,
      )

    @isSelected.SET
    def _setIsSelected(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool BarsRenderer::BarSeriesData::isSelected'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isSelected', value, bool)
      #  writes the data member bool BarsRenderer::BarSeriesData::isSelected
      self.uglySide.call(
          'ritual_set_12BarsRenderer13BarSeriesData10isSelected', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BarSeriesData:
      """
      Gives a new BarsRenderer::BarSeriesData made by Qt's copy constructor:
      a C++ BarsRenderer::BarSeriesData of its own, which Python owns,
      holding what this one holds.
      """
      return BarsRenderer.BarSeriesData(self)

    def __deepcopy__(self, memo: dict) -> BarSeriesData:
      """As '__copy__': C++ copies a BarsRenderer::BarSeriesData whole."""
      return BarsRenderer.BarSeriesData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'BarsRenderer::BarSeriesData::BarSeriesData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/barsrenderer-barseriesdata.html#BarSeriesData
      """
      #  BarsRenderer::BarSeriesData::BarSeriesData()
      self._noteCreation(
          BarsRenderer.BarSeriesData, lambda: Rituals.callFrom(
              'QtGraphs', 'ritual_ZN12BarsRenderer13BarSeriesDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: BarsRenderer.BarSeriesData) -> None:
      """
      Notes what was given, for Qt's
      'BarsRenderer::BarSeriesData::BarSeriesData(const
      BarsRenderer::BarSeriesData &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/barsrenderer-barseriesdata.html#BarSeriesData

      Parameters
      ----------

      other : BarsRenderer.BarSeriesData
        Passed on as a value: Qt reads the C++ BarsRenderer::BarSeriesData,
        which stays Python's own.
      """
      #  BarsRenderer::BarSeriesData::BarSeriesData(const
      #      BarsRenderer::BarSeriesData &other)
      self._noteCreation(
          BarsRenderer.BarSeriesData, lambda: Rituals.callFrom(
              'QtGraphs', 'ritual_ZN12BarsRenderer13BarSeriesDataC1ERKS0_',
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
  __qt_class__ = 'BarsRenderer'

  #  A C++ BarsRenderer Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_BarsRenderer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's BarsRenderer, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_graph = Field()
  m_tapHandler = Field()
  m_currentHoverSeries = Field()
  m_colorIndex = Field()
  m_barMargin = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_graph.GET
  def _getM_graph(self) -> Optional[QGraphsView]:
    """
    Reads Qt's data member 'QGraphsView * BarsRenderer::m_graph'.
    """
    #  reads the data member QGraphsView * BarsRenderer::m_graph
    address = self.uglySide.call('ritual_get_12BarsRenderer7m_graph')
    from . import QGraphsView
    return QGraphsView._cuteAt(address)

  @m_tapHandler.GET
  def _getM_tapHandler(self) -> Optional[QQuickTapHandler]:
    """
    Reads Qt's data member 'QQuickTapHandler * BarsRenderer::m_tapHandler'.
    """
    #  reads the data member QQuickTapHandler * BarsRenderer::m_tapHandler
    address = self.uglySide.call('ritual_get_12BarsRenderer12m_tapHandler')
    from ..QtQuick import QQuickTapHandler
    return QQuickTapHandler._cuteAt(address)

  @m_currentHoverSeries.GET
  def _getM_currentHoverSeries(self) -> Optional[QBarSeries]:
    """
    Reads Qt's data member 'QBarSeries * BarsRenderer::m_currentHoverSeries'.
    """
    #  reads the data member QBarSeries * BarsRenderer::m_currentHoverSeries
    address = self.uglySide.call(
        'ritual_get_12BarsRenderer20m_currentHoverSeries',
    )
    from . import QBarSeries
    return QBarSeries._cuteAt(address)

  @m_colorIndex.GET
  def _getM_colorIndex(self) -> int:
    """
    Reads Qt's data member 'qsizetype BarsRenderer::m_colorIndex'.
    """
    #  reads the data member qsizetype BarsRenderer::m_colorIndex
    return self.uglySide.call('ritual_get_12BarsRenderer12m_colorIndex')

  @m_barMargin.GET
  def _getM_barMargin(self) -> float:
    """
    Reads Qt's data member 'float BarsRenderer::m_barMargin'.
    """
    #  reads the data member float BarsRenderer::m_barMargin
    return self.uglySide.call('ritual_get_12BarsRenderer11m_barMargin')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *BarsRenderer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/barsrenderer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *BarsRenderer::metaObject() const
    address = self.uglySide.call('ritual_ZNK12BarsRenderer10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_graph.SET
  def _setM_graph(self, value: QGraphsView) -> None:
    """
    Writes Qt's data member 'QGraphsView * BarsRenderer::m_graph'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QGraphsView
    if not isinstance(value, (QGraphsView, NoneType)):
      raise TypeException('m_graph', value, QGraphsView, NoneType)
    #  writes the data member QGraphsView * BarsRenderer::m_graph
    self.uglySide.call(
        'ritual_set_12BarsRenderer7m_graph', self._addressOf(value),
    )

  @m_tapHandler.SET
  def _setM_tapHandler(self, value: QQuickTapHandler) -> None:
    """
    Writes Qt's data member 'QQuickTapHandler * BarsRenderer::m_tapHandler'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickTapHandler
    if not isinstance(value, (QQuickTapHandler, NoneType)):
      raise TypeException('m_tapHandler', value, QQuickTapHandler, NoneType)
    #  writes the data member QQuickTapHandler * BarsRenderer::m_tapHandler
    self.uglySide.call(
        'ritual_set_12BarsRenderer12m_tapHandler', self._addressOf(value),
    )

  @m_currentHoverSeries.SET
  def _setM_currentHoverSeries(self, value: QBarSeries) -> None:
    """
    Writes Qt's data member 'QBarSeries *
    BarsRenderer::m_currentHoverSeries'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QBarSeries
    if not isinstance(value, (QBarSeries, NoneType)):
      raise TypeException(
          'm_currentHoverSeries', value, QBarSeries, NoneType)
    #  writes the data member QBarSeries * BarsRenderer::m_currentHoverSeries
    self.uglySide.call(
        'ritual_set_12BarsRenderer20m_currentHoverSeries',
        self._addressOf(value),
    )

  @m_colorIndex.SET
  def _setM_colorIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype BarsRenderer::m_colorIndex'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_colorIndex', value, int)
    #  writes the data member qsizetype BarsRenderer::m_colorIndex
    self.uglySide.call('ritual_set_12BarsRenderer12m_colorIndex', value)

  @m_barMargin.SET
  def _setM_barMargin(self, value: float) -> None:
    """
    Writes Qt's data member 'float BarsRenderer::m_barMargin'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_barMargin', value, int, float)
    #  writes the data member float BarsRenderer::m_barMargin
    self.uglySide.call('ritual_set_12BarsRenderer11m_barMargin', value)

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
    Qt's 'BarsRenderer::BarsRenderer(QGraphsView *graph, bool clipPlotArea)':
    leans on 'BarsRenderer::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'BarsRenderer.__init__' has no cute function yet. Qt's "
        "'BarsRenderer::BarsRenderer(QGraphsView *graph, bool "
        "clipPlotArea)': leans on "
        "'BarsRenderer::qt_metacall(QMetaObject::Call, int, void**)', which "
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

  def synchronizeData(self) -> None:
    """
    Calls Qt's 'void BarsRenderer::synchronizeData()'.

    Qt's own words: https://doc.qt.io/qt-6/barsrenderer.html#synchronizeData
    """
    #  void BarsRenderer::synchronizeData()
    self.uglySide.call('ritual_ZN12BarsRenderer15synchronizeDataEv')

  @overload(QBarSeries)
  @overload(NoneType)
  def updateSeries(self, series: Optional[QBarSeries]) -> None:
    """
    Calls Qt's 'void BarsRenderer::updateSeries(QBarSeries *series)'.

    Qt's own words: https://doc.qt.io/qt-6/barsrenderer.html#updateSeries

    Parameters
    ----------

    series : Optional[QBarSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void BarsRenderer::updateSeries(QBarSeries *series)
    self.uglySide.call(
        'ritual_ZN12BarsRenderer12updateSeriesEP10QBarSeries',
        self._addressOf(series),
    )

  @overload(QAbstractSeries)
  @overload(NoneType)
  def seriesAboutToBeRemoved(
      self,
      series: Optional[QAbstractSeries],
  ) -> None:
    """
    Calls Qt's 'void BarsRenderer::seriesAboutToBeRemoved(QAbstractSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/barsrenderer.html#seriesAboutToBeRemoved

    Parameters
    ----------

    series : Optional[QAbstractSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void BarsRenderer::seriesAboutToBeRemoved(QAbstractSeries *series)
    self.uglySide.call(
        'ritual_ZN12BarsRenderer22seriesAboutToBeRemovedEP15QAbstractSeries',
        self._addressOf(series),
    )

  @overload(QHoverEvent)
  @overload(NoneType)
  def handleHoverMove(self, event: Optional[QHoverEvent]) -> bool:
    """
    Calls Qt's 'bool BarsRenderer::handleHoverMove(QHoverEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/barsrenderer.html#handleHoverMove

    Parameters
    ----------

    event : Optional[QHoverEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool BarsRenderer::handleHoverMove(QHoverEvent *event)
    return self.uglySide.call(
        'ritual_ZN12BarsRenderer15handleHoverMoveEP11QHoverEvent',
        self._addressOf(event),
    )

  @overload(QBarSeries, QBarSet, int)
  @overload(QBarSeries, NoneType, int)
  @overload(NoneType, QBarSet, int)
  @overload(NoneType, NoneType, int)
  def getSetColor(
      self,
      series: Optional[QBarSeries],
      set: Optional[QBarSet],
      barSerieIndex: int,
  ) -> QColor:
    """
    Calls Qt's 'QColor BarsRenderer::getSetColor(QBarSeries *series, QBarSet
    *set, qsizetype barSerieIndex)'.

    Qt's own words: https://doc.qt.io/qt-6/barsrenderer.html#getSetColor

    Parameters
    ----------

    series : Optional[QBarSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    set : Optional[QBarSet]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    barSerieIndex : int
      Passed on as it is.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor BarsRenderer::getSetColor(QBarSeries *series, QBarSet *set,
    #      qsizetype barSerieIndex)
    address = self.uglySide.call(
        'ritual_ZN12BarsRenderer11getSetColorEP10QBarSeriesP7QBarSetx',
        self._addressOf(series), self._addressOf(set), barSerieIndex,
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  @overload(QBarSeries, QBarSet)
  @overload(QBarSeries, NoneType)
  @overload(NoneType, QBarSet)
  @overload(NoneType, NoneType)
  def getSetSelectedColor(
      self,
      series: Optional[QBarSeries],
      set: Optional[QBarSet],
  ) -> QColor:
    """
    Calls Qt's 'QColor BarsRenderer::getSetSelectedColor(QBarSeries *series,
    QBarSet *set)'.

    Qt's own words:
    https://doc.qt.io/qt-6/barsrenderer.html#getSetSelectedColor

    Parameters
    ----------

    series : Optional[QBarSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    set : Optional[QBarSet]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor BarsRenderer::getSetSelectedColor(QBarSeries *series, QBarSet
    #      *set)
    address = self.uglySide.call(
        'ritual_ZN12BarsRenderer19getSetSelectedColorEP10QBarSeriesP7QBarSe'
        't',
        self._addressOf(series), self._addressOf(set),
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  @overload(QBarSeries, QBarSet, int)
  @overload(QBarSeries, NoneType, int)
  @overload(NoneType, QBarSet, int)
  @overload(NoneType, NoneType, int)
  def getSetBorderColor(
      self,
      series: Optional[QBarSeries],
      set: Optional[QBarSet],
      barSerieIndex: int,
  ) -> QColor:
    """
    Calls Qt's 'QColor BarsRenderer::getSetBorderColor(QBarSeries *series,
    QBarSet *set, qsizetype barSerieIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/barsrenderer.html#getSetBorderColor

    Parameters
    ----------

    series : Optional[QBarSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    set : Optional[QBarSet]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    barSerieIndex : int
      Passed on as it is.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor BarsRenderer::getSetBorderColor(QBarSeries *series, QBarSet
    #      *set, qsizetype barSerieIndex)
    address = self.uglySide.call(
        'ritual_ZN12BarsRenderer17getSetBorderColorEP10QBarSeriesP7QBarSetx',
        self._addressOf(series), self._addressOf(set), barSerieIndex,
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  @overload(QBarSeries, QBarSet)
  @overload(QBarSeries, NoneType)
  @overload(NoneType, QBarSet)
  @overload(NoneType, NoneType)
  def getSetBorderWidth(
      self,
      series: Optional[QBarSeries],
      set: Optional[QBarSet],
  ) -> float:
    """
    Calls Qt's 'qreal BarsRenderer::getSetBorderWidth(QBarSeries *series,
    QBarSet *set)'.

    Qt's own words:
    https://doc.qt.io/qt-6/barsrenderer.html#getSetBorderWidth

    Parameters
    ----------

    series : Optional[QBarSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    set : Optional[QBarSet]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qreal BarsRenderer::getSetBorderWidth(QBarSeries *series, QBarSet
    #      *set)
    return self.uglySide.call(
        'ritual_ZN12BarsRenderer17getSetBorderWidthEP10QBarSeriesP7QBarSet',
        self._addressOf(series), self._addressOf(set),
    )

  @overload(QBarSeries, float)
  @overload(NoneType, float)
  def generateLabelText(
      self,
      series: Optional[QBarSeries],
      value: float,
  ) -> str:
    """
    Calls Qt's 'QString BarsRenderer::generateLabelText(QBarSeries *series,
    qreal value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/barsrenderer.html#generateLabelText

    Parameters
    ----------

    series : Optional[QBarSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    value : float
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString BarsRenderer::generateLabelText(QBarSeries *series, qreal
    #      value)
    return self.uglySide.call(
        'ritual_ZN12BarsRenderer17generateLabelTextEP10QBarSeriesd',
        self._addressOf(series), value,
    )

  @overload(QBarSeries, QQuickText, BarSeriesData)
  @overload(QBarSeries, NoneType, BarSeriesData)
  @overload(NoneType, QQuickText, BarSeriesData)
  @overload(NoneType, NoneType, BarSeriesData)
  def positionLabelItem(
      self,
      series: Optional[QBarSeries],
      textItem: Optional[QQuickText],
      d: BarSeriesData,
  ) -> None:
    """
    Calls Qt's 'void BarsRenderer::positionLabelItem(QBarSeries *series,
    QQuickText *textItem, const BarSeriesData &d)'.

    Qt's own words:
    https://doc.qt.io/qt-6/barsrenderer.html#positionLabelItem

    Parameters
    ----------

    series : Optional[QBarSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    textItem : Optional[QQuickText]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    d : BarSeriesData
      Passed on as a value: Qt reads the C++ BarsRenderer::BarSeriesData,
      which stays Python's own.
    """
    #  void BarsRenderer::positionLabelItem(QBarSeries *series, QQuickText
    #      *textItem, const BarSeriesData &d)
    self.uglySide.call(
        'ritual_ZN12BarsRenderer17positionLabelItemEP10QBarSeriesP10QQuickT'
        'extRKNS_13BarSeriesDataE',
        self._addressOf(series), self._addressOf(textItem), self._valueOf(d),
    )

  @overload(QEventPoint, Qt.MouseButton)
  def onSingleTapped(
      self,
      eventPoint: QEventPoint,
      button: Qt.MouseButton,
  ) -> None:
    """
    Calls Qt's 'void BarsRenderer::onSingleTapped(QEventPoint eventPoint,
    Qt::MouseButton button)'.

    Qt's own words: https://doc.qt.io/qt-6/barsrenderer.html#onSingleTapped

    Parameters
    ----------

    eventPoint : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.

    button : Qt.MouseButton
      Passed on as its number.
    """
    #  void BarsRenderer::onSingleTapped(QEventPoint eventPoint,
    #      Qt::MouseButton button)
    self.uglySide.call(
        'ritual_ZN12BarsRenderer14onSingleTappedE11QEventPointN2Qt11MouseBu'
        'ttonE',
        self._valueOf(eventPoint), button.value,
    )

  @overload(QEventPoint, Qt.MouseButton)
  def onDoubleTapped(
      self,
      eventPoint: QEventPoint,
      button: Qt.MouseButton,
  ) -> None:
    """
    Calls Qt's 'void BarsRenderer::onDoubleTapped(QEventPoint eventPoint,
    Qt::MouseButton button)'.

    Qt's own words: https://doc.qt.io/qt-6/barsrenderer.html#onDoubleTapped

    Parameters
    ----------

    eventPoint : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.

    button : Qt.MouseButton
      Passed on as its number.
    """
    #  void BarsRenderer::onDoubleTapped(QEventPoint eventPoint,
    #      Qt::MouseButton button)
    self.uglySide.call(
        'ritual_ZN12BarsRenderer14onDoubleTappedE11QEventPointN2Qt11MouseBu'
        'ttonE',
        self._valueOf(eventPoint), button.value,
    )

  def onPressedChanged(self) -> None:
    """
    Calls Qt's 'void BarsRenderer::onPressedChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/barsrenderer.html#onPressedChanged
    """
    #  void BarsRenderer::onPressedChanged()
    self.uglySide.call('ritual_ZN12BarsRenderer16onPressedChangedEv')

  @staticmethod
  def afterPolish(*__, **_) -> Never:
    """
    Qt's 'void BarsRenderer::afterPolish(QList<QAbstractSeries *>
    &cleanupSeries)': names a list of 'QAbstractSeries', whose class has no
    rituals of that list, so its cute class makes no kind of list of it.
    """
    raise NotImplementedError(
        "'BarsRenderer.afterPolish' has no cute function yet. Qt's 'void "
        "BarsRenderer::afterPolish(QList<QAbstractSeries *> "
        "&cleanupSeries)': names a list of 'QAbstractSeries', whose class "
        "has no rituals of that list, so its cute class makes no kind of "
        "list of it.")

  @staticmethod
  def afterUpdate(*__, **_) -> Never:
    """
    Qt's 'void BarsRenderer::afterUpdate(QList<QAbstractSeries *>
    &cleanupSeries)': names a list of 'QAbstractSeries', whose class has no
    rituals of that list, so its cute class makes no kind of list of it.
    """
    raise NotImplementedError(
        "'BarsRenderer.afterUpdate' has no cute function yet. Qt's 'void "
        "BarsRenderer::afterUpdate(QList<QAbstractSeries *> "
        "&cleanupSeries)': names a list of 'QAbstractSeries', whose class "
        "has no rituals of that list, so its cute class makes no kind of "
        "list of it.")

  @staticmethod
  def handlePolish(*__, **_) -> Never:
    """
    Qt's 'void BarsRenderer::handlePolish(QBarSeries *series, int
    barSeriesIndex, int barSeriesCount)': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: member
    access into incomplete type 'QBarSeriesPrivate'.
    """
    raise NotImplementedError(
        "'BarsRenderer.handlePolish' has no cute function yet. Qt's 'void "
        "BarsRenderer::handlePolish(QBarSeries *series, int barSeriesIndex, "
        "int barSeriesCount)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: member "
        "access into incomplete type 'QBarSeriesPrivate'.")

  @staticmethod
  def paintSnapshot(*__, **_) -> Never:
    """
    - Qt's 'void BarsRenderer::paintSnapshot(const PaintSnapshot &snapshot,
      QCanvasPainter *p)': names 'BarsRenderer::PaintSnapshot', which has no
      cute class yet.
    - Qt's 'PaintSnapshot BarsRenderer::paintSnapshot() const': gives a type
      Python has no way to take yet.
    """
    raise NotImplementedError(
        "'BarsRenderer.paintSnapshot' has no cute function yet. Qt's 'void "
        "BarsRenderer::paintSnapshot(const PaintSnapshot &snapshot, "
        "QCanvasPainter *p)': names 'BarsRenderer::PaintSnapshot', which "
        "has no cute class yet. Qt's 'PaintSnapshot "
        "BarsRenderer::paintSnapshot() const': gives a type Python has no "
        "way to take yet.")

  @staticmethod
  def updateComponents(*__, **_) -> Never:
    """
    Qt's 'void BarsRenderer::updateComponents(QBarSeries *series)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier
    'QGraphs2DBarsRendererUpdateComponents_entry'.
    """
    raise NotImplementedError(
        "'BarsRenderer.updateComponents' has no cute function yet. Qt's "
        "'void BarsRenderer::updateComponents(QBarSeries *series)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'QGraphs2DBarsRendererUpdateComponents_entry'.")

  @staticmethod
  def updateHorizontalBars(*__, **_) -> Never:
    """
    Qt's 'void BarsRenderer::updateHorizontalBars(QBarSeries *series,
    qsizetype setCount, qsizetype valuesPerSet, int barSeriesIndex, int
    barSeriesCount)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'QGraphs2DBarsRendererUpdateupdateHorizontalBars_entry'.
    """
    raise NotImplementedError(
        "'BarsRenderer.updateHorizontalBars' has no cute function yet. Qt's "
        "'void BarsRenderer::updateHorizontalBars(QBarSeries *series, "
        "qsizetype setCount, qsizetype valuesPerSet, int barSeriesIndex, "
        "int barSeriesCount)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier "
        "'QGraphs2DBarsRendererUpdateupdateHorizontalBars_entry'.")

  @staticmethod
  def updateValueLabels(*__, **_) -> Never:
    """
    Qt's 'void BarsRenderer::updateValueLabels(QBarSeries *series)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier
    'QGraphs2DBarsRendererUpdateValueLabels_entry'.
    """
    raise NotImplementedError(
        "'BarsRenderer.updateValueLabels' has no cute function yet. Qt's "
        "'void BarsRenderer::updateValueLabels(QBarSeries *series)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'QGraphs2DBarsRendererUpdateValueLabels_entry'.")

  @staticmethod
  def updateVerticalBars(*__, **_) -> Never:
    """
    Qt's 'void BarsRenderer::updateVerticalBars(QBarSeries *series, qsizetype
    setCount, qsizetype valuesPerSet, int barSeriesIndex, int
    barSeriesCount)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'QGraphs2DBarsRendererUpdateVerticalBars_entry'.
    """
    raise NotImplementedError(
        "'BarsRenderer.updateVerticalBars' has no cute function yet. Qt's "
        "'void BarsRenderer::updateVerticalBars(QBarSeries *series, "
        "qsizetype setCount, qsizetype valuesPerSet, int barSeriesIndex, "
        "int barSeriesCount)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier "
        "'QGraphs2DBarsRendererUpdateVerticalBars_entry'.")
