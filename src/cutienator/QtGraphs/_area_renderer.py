"""
AreaRenderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/arearenderer_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means AreaRenderer to be private: it declares the class in a header it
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
from ..QtCore import QList
from ..QtQuick import QQuickItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QMetaObject
  from . import QAbstractSeries, QAreaSeries
  from ..QtCanvasPainter import QCanvasPainter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractSeries = WAIT['QtGraphs:QAbstractSeries']
  QAreaSeries = WAIT['QtGraphs:QAreaSeries']
  QCanvasPainter = WAIT['QCanvasPainter']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class AreaRenderer(QQuickItem):
  """
  The cute side of Qt's AreaRenderer: a plain Python object standing in front
  of one C++ AreaRenderer.

  It is built on the cute 'QQuickItem', as Qt's AreaRenderer is built on Qt's
  QQuickItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's AreaRenderer that has a ritual and that Python can
  call so far, 8 names in all: 'metaObject', 'resetShapePathCount',
  'paintSnapshot', 'synchronizeData', 'updateSeries',
  'seriesAboutToBeRemoved', 'calculateRenderCoordinates',
  'calculateAxisCoordinates'. None can be made from Python: one comes out of
  a function of another class that gives one back. The data members of Qt's
  AreaRenderer that Python can read are attributes, 10 in all: 'm_graph',
  'm_currentShapePathIndex', 'm_areaPaintSnapshot', 'm_maxVertical',
  'm_maxHorizontal', 'm_verticalOffset', 'm_horizontalOffset', 'm_areaWidth',
  'm_areaHeight', 'm_tapHandler'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *AreaRenderer::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int AreaRenderer::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'AreaRenderer::~AreaRenderer()': the destructor: Python never
    removes a C++ AreaRenderer.
  - Qt's 'void AreaRenderer::afterUpdate(QList<QAbstractSeries *>
    &cleanupSeries)': names 'QList<QAbstractSeries *>', which has no cute
    class yet.
  - Qt's 'SeriesStyle AreaRenderer::getSeriesStyle(PointGroup *group)': names
    'AreaRenderer::PointGroup', which has no cute class yet.

  What has no ritual
  ------------------

  11 of the 25 functions Qt declares: 6 leans on 'AreaRenderer; 3 Qt's
  library has no name for it, and its code in Qt's source does not compile
  apart from its file; 2 not a gap.

  What to expect
  --------------

  - The C++ AreaRenderer is created at the first use, not by
    'AreaRenderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ AreaRenderer.
  - Qt tells when it has removed the C++ AreaRenderer. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Each name of Qt's AreaRenderer that has no cute function yet, '__init__',
    'afterPolish', 'afterUpdate', 'getSeriesStyle', 'handleHoverMove',
    'handlePolish', 'onDoubleTapped', 'onPressedChanged', 'onSingleTapped',
    'pointInArea', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The classes Qt writes inside AreaRenderer, each a class in here as in
  #  C++.

  class AreaPaintData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's AreaRenderer::AreaPaintData: a plain Python object
    standing in front of one C++ AreaRenderer::AreaPaintData.

    C++ hands a AreaRenderer::AreaPaintData around as a copy, so every C++
    AreaRenderer::AreaPaintData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's AreaRenderer::AreaPaintData yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    AreaRenderer::AreaPaintData that Python can read are attributes, 5 in
    all: 'gradient', 'painterPath', 'resolvedBorderWidth',
    'resolvedBorderColor', 'resolvedColor'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'AreaRenderer::AreaPaintData::~AreaPaintData()': the destructor:
      Python removes its C++ AreaRenderer::AreaPaintData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ AreaRenderer::AreaPaintData is created at the first use, not by
      'AreaRenderer::AreaPaintData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a AreaRenderer::AreaPaintData back gives a copy the
      ritual made for Python, in a new cute AreaRenderer::AreaPaintData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'AreaRenderer::AreaPaintData'

    #  Qt's '~AreaRenderer::AreaPaintData()'. Naming it makes this a value
    #  class: Python owns every C++ AreaRenderer::AreaPaintData behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12AreaRenderer13AreaPaintDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's AreaRenderer::AreaPaintData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    gradient = Field()
    painterPath = Field()
    resolvedBorderWidth = Field()
    resolvedBorderColor = Field()
    resolvedColor = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @gradient.GET
    def _getGradient(self) -> QGradient:
      """
      Reads Qt's data member 'QGradient
      AreaRenderer::AreaPaintData::gradient' in place: what it gives stands
      for the member itself, and a change made through it changes this
      AreaRenderer::AreaPaintData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QGradient
      #      AreaRenderer::AreaPaintData::gradient
      address = self.uglySide.call(
          'ritual_get_12AreaRenderer13AreaPaintData8gradient',
      )
      from ..QtGui import QGradient
      return QGradient._cuteInside(address, self)

    @painterPath.GET
    def _getPainterPath(self) -> QPainterPath:
      """
      Reads Qt's data member 'QPainterPath
      AreaRenderer::AreaPaintData::painterPath' in place: what it gives
      stands for the member itself, and a change made through it changes this
      AreaRenderer::AreaPaintData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QPainterPath
      #      AreaRenderer::AreaPaintData::painterPath
      address = self.uglySide.call(
          'ritual_get_12AreaRenderer13AreaPaintData11painterPath',
      )
      from ..QtGui import QPainterPath
      return QPainterPath._cuteInside(address, self)

    @resolvedBorderWidth.GET
    def _getResolvedBorderWidth(self) -> float:
      """
      Reads Qt's data member 'qreal
      AreaRenderer::AreaPaintData::resolvedBorderWidth'.
      """
      #  reads the data member qreal
      #      AreaRenderer::AreaPaintData::resolvedBorderWidth
      return self.uglySide.call(
          'ritual_get_12AreaRenderer13AreaPaintData19resolvedBorderWidth',
      )

    @resolvedBorderColor.GET
    def _getResolvedBorderColor(self) -> QColor:
      """
      Reads Qt's data member 'QColor
      AreaRenderer::AreaPaintData::resolvedBorderColor' in place: what it
      gives stands for the member itself, and a change made through it
      changes this AreaRenderer::AreaPaintData. It keeps this object alive
      while it is held.
      """
      #  reads the data member QColor
      #      AreaRenderer::AreaPaintData::resolvedBorderColor
      address = self.uglySide.call(
          'ritual_get_12AreaRenderer13AreaPaintData19resolvedBorderColor',
      )
      from ..QtGui import QColor
      return QColor._cuteInside(address, self)

    @resolvedColor.GET
    def _getResolvedColor(self) -> QColor:
      """
      Reads Qt's data member 'QColor
      AreaRenderer::AreaPaintData::resolvedColor' in place: what it gives
      stands for the member itself, and a change made through it changes this
      AreaRenderer::AreaPaintData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QColor
      #      AreaRenderer::AreaPaintData::resolvedColor
      address = self.uglySide.call(
          'ritual_get_12AreaRenderer13AreaPaintData13resolvedColor',
      )
      from ..QtGui import QColor
      return QColor._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @gradient.SET
    def _setGradient(self, value: QGradient) -> None:
      """
      Writes Qt's data member 'QGradient
      AreaRenderer::AreaPaintData::gradient'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QGradient
      if not isinstance(value, QGradient):
        raise TypeException('gradient', value, QGradient)
      #  writes the data member QGradient
      #      AreaRenderer::AreaPaintData::gradient
      self.uglySide.call(
          'ritual_set_12AreaRenderer13AreaPaintData8gradient',
          self._valueOf(value),
      )

    @painterPath.SET
    def _setPainterPath(self, value: QPainterPath) -> None:
      """
      Writes Qt's data member 'QPainterPath
      AreaRenderer::AreaPaintData::painterPath'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QPainterPath
      if not isinstance(value, QPainterPath):
        raise TypeException('painterPath', value, QPainterPath)
      #  writes the data member QPainterPath
      #      AreaRenderer::AreaPaintData::painterPath
      self.uglySide.call(
          'ritual_set_12AreaRenderer13AreaPaintData11painterPath',
          self._valueOf(value),
      )

    @resolvedBorderWidth.SET
    def _setResolvedBorderWidth(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      AreaRenderer::AreaPaintData::resolvedBorderWidth'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('resolvedBorderWidth', value, int, float)
      #  writes the data member qreal
      #      AreaRenderer::AreaPaintData::resolvedBorderWidth
      self.uglySide.call(
          'ritual_set_12AreaRenderer13AreaPaintData19resolvedBorderWidth',
          value,
      )

    @resolvedBorderColor.SET
    def _setResolvedBorderColor(self, value: QColor) -> None:
      """
      Writes Qt's data member 'QColor
      AreaRenderer::AreaPaintData::resolvedBorderColor'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QColor
      if not isinstance(value, QColor):
        raise TypeException('resolvedBorderColor', value, QColor)
      #  writes the data member QColor
      #      AreaRenderer::AreaPaintData::resolvedBorderColor
      self.uglySide.call(
          'ritual_set_12AreaRenderer13AreaPaintData19resolvedBorderColor',
          self._valueOf(value),
      )

    @resolvedColor.SET
    def _setResolvedColor(self, value: QColor) -> None:
      """
      Writes Qt's data member 'QColor
      AreaRenderer::AreaPaintData::resolvedColor'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QColor
      if not isinstance(value, QColor):
        raise TypeException('resolvedColor', value, QColor)
      #  writes the data member QColor
      #      AreaRenderer::AreaPaintData::resolvedColor
      self.uglySide.call(
          'ritual_set_12AreaRenderer13AreaPaintData13resolvedColor',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> AreaPaintData:
      """
      Gives a new AreaRenderer::AreaPaintData made by Qt's copy constructor:
      a C++ AreaRenderer::AreaPaintData of its own, which Python owns,
      holding what this one holds.
      """
      return AreaRenderer.AreaPaintData(self)

    def __deepcopy__(self, memo: dict) -> AreaPaintData:
      """As '__copy__': C++ copies a AreaRenderer::AreaPaintData whole."""
      return AreaRenderer.AreaPaintData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'AreaRenderer::AreaPaintData::AreaPaintData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/arearenderer-areapaintdata.html#AreaPaintData
      """
      #  AreaRenderer::AreaPaintData::AreaPaintData()
      self._noteCreation(AreaRenderer.AreaPaintData, lambda: Rituals.call(
          'ritual_ZN12AreaRenderer13AreaPaintDataC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: AreaRenderer.AreaPaintData) -> None:
      """
      Notes what was given, for Qt's
      'AreaRenderer::AreaPaintData::AreaPaintData(const
      AreaRenderer::AreaPaintData &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/arearenderer-areapaintdata.html#AreaPaintData

      Parameters
      ----------

      other : AreaRenderer.AreaPaintData
        Passed on as a value: Qt reads the C++ AreaRenderer::AreaPaintData,
        which stays Python's own.
      """
      #  AreaRenderer::AreaPaintData::AreaPaintData(const
      #      AreaRenderer::AreaPaintData &other)
      self._noteCreation(AreaRenderer.AreaPaintData, lambda: Rituals.call(
          'ritual_ZN12AreaRenderer13AreaPaintDataC1ERKS0_',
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
  __qt_class__ = 'AreaRenderer'

  #  A C++ AreaRenderer Python makes is of a C++ class of ours, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_AreaRenderer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's AreaRenderer, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_graph = Field()
  m_currentShapePathIndex = Field()
  m_areaPaintSnapshot = Field()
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

  @m_graph.GET
  def _getM_graph(self) -> Optional[QGraphsView]:
    """
    Reads Qt's data member 'QGraphsView * AreaRenderer::m_graph'.
    """
    #  reads the data member QGraphsView * AreaRenderer::m_graph
    address = self.uglySide.call('ritual_get_12AreaRenderer7m_graph')
    from . import QGraphsView
    return QGraphsView._cuteAt(address)

  @m_currentShapePathIndex.GET
  def _getM_currentShapePathIndex(self) -> int:
    """
    Reads Qt's data member 'qsizetype AreaRenderer::m_currentShapePathIndex'.
    """
    #  reads the data member qsizetype AreaRenderer::m_currentShapePathIndex
    return self.uglySide.call(
        'ritual_get_12AreaRenderer23m_currentShapePathIndex',
    )

  @m_areaPaintSnapshot.GET
  def _getM_areaPaintSnapshot(self) -> QList[AreaPaintData]:
    """
    Reads Qt's data member 'AreaRenderer::PaintSnapshot
    AreaRenderer::m_areaPaintSnapshot' in place: what it gives stands for the
    member itself, and a change made through it changes this AreaRenderer. It
    keeps this object alive while it is held.
    """
    #  reads the data member PaintSnapshot AreaRenderer::m_areaPaintSnapshot
    address = self.uglySide.call(
        'ritual_get_12AreaRenderer19m_areaPaintSnapshot',
    )
    return QList[AreaRenderer.AreaPaintData]._cuteInside(address, self)

  @m_maxVertical.GET
  def _getM_maxVertical(self) -> float:
    """
    Reads Qt's data member 'qreal AreaRenderer::m_maxVertical'.
    """
    #  reads the data member qreal AreaRenderer::m_maxVertical
    return self.uglySide.call('ritual_get_12AreaRenderer13m_maxVertical')

  @m_maxHorizontal.GET
  def _getM_maxHorizontal(self) -> float:
    """
    Reads Qt's data member 'qreal AreaRenderer::m_maxHorizontal'.
    """
    #  reads the data member qreal AreaRenderer::m_maxHorizontal
    return self.uglySide.call('ritual_get_12AreaRenderer15m_maxHorizontal')

  @m_verticalOffset.GET
  def _getM_verticalOffset(self) -> float:
    """
    Reads Qt's data member 'qreal AreaRenderer::m_verticalOffset'.
    """
    #  reads the data member qreal AreaRenderer::m_verticalOffset
    return self.uglySide.call('ritual_get_12AreaRenderer16m_verticalOffset')

  @m_horizontalOffset.GET
  def _getM_horizontalOffset(self) -> float:
    """
    Reads Qt's data member 'qreal AreaRenderer::m_horizontalOffset'.
    """
    #  reads the data member qreal AreaRenderer::m_horizontalOffset
    return self.uglySide.call(
        'ritual_get_12AreaRenderer18m_horizontalOffset',
    )

  @m_areaWidth.GET
  def _getM_areaWidth(self) -> float:
    """
    Reads Qt's data member 'qreal AreaRenderer::m_areaWidth'.
    """
    #  reads the data member qreal AreaRenderer::m_areaWidth
    return self.uglySide.call('ritual_get_12AreaRenderer11m_areaWidth')

  @m_areaHeight.GET
  def _getM_areaHeight(self) -> float:
    """
    Reads Qt's data member 'qreal AreaRenderer::m_areaHeight'.
    """
    #  reads the data member qreal AreaRenderer::m_areaHeight
    return self.uglySide.call('ritual_get_12AreaRenderer12m_areaHeight')

  @m_tapHandler.GET
  def _getM_tapHandler(self) -> Optional[QQuickTapHandler]:
    """
    Reads Qt's data member 'QQuickTapHandler * AreaRenderer::m_tapHandler'.
    """
    #  reads the data member QQuickTapHandler * AreaRenderer::m_tapHandler
    address = self.uglySide.call('ritual_get_12AreaRenderer12m_tapHandler')
    from ..QtQuick import QQuickTapHandler
    return QQuickTapHandler._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *AreaRenderer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/arearenderer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *AreaRenderer::metaObject() const
    address = self.uglySide.call('ritual_ZNK12AreaRenderer10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload()
  def paintSnapshot(self) -> QList[AreaPaintData]:
    """
    Calls Qt's 'PaintSnapshot AreaRenderer::paintSnapshot() const'.

    Qt's own words: https://doc.qt.io/qt-6/arearenderer.html#paintSnapshot

    Returns
    -------

    QList[AreaPaintData]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  PaintSnapshot AreaRenderer::paintSnapshot() const
    address = self.uglySide.call('ritual_ZNK12AreaRenderer13paintSnapshotEv')
    return QList[AreaRenderer.AreaPaintData]._cuteOwning(address)

  @staticmethod
  @overload(QList[AreaPaintData], QCanvasPainter)
  @overload(QList[AreaPaintData], NoneType)
  def paintSnapshot(
      snapshot: QList[AreaPaintData],
      p: Optional[QCanvasPainter],
  ) -> None:
    """
    Calls Qt's 'void AreaRenderer::paintSnapshot(const PaintSnapshot
    &snapshot, QCanvasPainter *p)'.

    Qt's own words: https://doc.qt.io/qt-6/arearenderer.html#paintSnapshot

    Parameters
    ----------

    snapshot : QList[AreaPaintData]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    p : Optional[QCanvasPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void AreaRenderer::paintSnapshot(const PaintSnapshot &snapshot,
    #      QCanvasPainter *p)
    Rituals.call(
        'ritual_ZN12AreaRenderer13paintSnapshotERK5QListINS_13AreaPaintData'
        'EEP14QCanvasPainter',
        CuteMixin._valueOf(snapshot), CuteMixin._addressOf(p),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_graph.SET
  def _setM_graph(self, value: QGraphsView) -> None:
    """
    Writes Qt's data member 'QGraphsView * AreaRenderer::m_graph'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QGraphsView
    if not isinstance(value, (QGraphsView, NoneType)):
      raise TypeException('m_graph', value, QGraphsView, NoneType)
    #  writes the data member QGraphsView * AreaRenderer::m_graph
    self.uglySide.call(
        'ritual_set_12AreaRenderer7m_graph', self._addressOf(value),
    )

  @m_currentShapePathIndex.SET
  def _setM_currentShapePathIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    AreaRenderer::m_currentShapePathIndex'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currentShapePathIndex', value, int)
    #  writes the data member qsizetype AreaRenderer::m_currentShapePathIndex
    self.uglySide.call(
        'ritual_set_12AreaRenderer23m_currentShapePathIndex', value,
    )

  @m_areaPaintSnapshot.SET
  def _setM_areaPaintSnapshot(self, value: QList[AreaPaintData]) -> None:
    """
    Writes Qt's data member 'AreaRenderer::PaintSnapshot
    AreaRenderer::m_areaPaintSnapshot'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[AreaRenderer.AreaPaintData](value)
    if not isinstance(value, QList[AreaRenderer.AreaPaintData]):
      raise TypeException(
          'm_areaPaintSnapshot', value, QList[AreaRenderer.AreaPaintData])
    #  writes the data member PaintSnapshot AreaRenderer::m_areaPaintSnapshot
    self.uglySide.call(
        'ritual_set_12AreaRenderer19m_areaPaintSnapshot',
        self._valueOf(value),
    )

  @m_maxVertical.SET
  def _setM_maxVertical(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal AreaRenderer::m_maxVertical'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxVertical', value, int, float)
    #  writes the data member qreal AreaRenderer::m_maxVertical
    self.uglySide.call('ritual_set_12AreaRenderer13m_maxVertical', value)

  @m_maxHorizontal.SET
  def _setM_maxHorizontal(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal AreaRenderer::m_maxHorizontal'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxHorizontal', value, int, float)
    #  writes the data member qreal AreaRenderer::m_maxHorizontal
    self.uglySide.call('ritual_set_12AreaRenderer15m_maxHorizontal', value)

  @m_verticalOffset.SET
  def _setM_verticalOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal AreaRenderer::m_verticalOffset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_verticalOffset', value, int, float)
    #  writes the data member qreal AreaRenderer::m_verticalOffset
    self.uglySide.call('ritual_set_12AreaRenderer16m_verticalOffset', value)

  @m_horizontalOffset.SET
  def _setM_horizontalOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal AreaRenderer::m_horizontalOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_horizontalOffset', value, int, float)
    #  writes the data member qreal AreaRenderer::m_horizontalOffset
    self.uglySide.call(
        'ritual_set_12AreaRenderer18m_horizontalOffset', value,
    )

  @m_areaWidth.SET
  def _setM_areaWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal AreaRenderer::m_areaWidth'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_areaWidth', value, int, float)
    #  writes the data member qreal AreaRenderer::m_areaWidth
    self.uglySide.call('ritual_set_12AreaRenderer11m_areaWidth', value)

  @m_areaHeight.SET
  def _setM_areaHeight(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal AreaRenderer::m_areaHeight'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_areaHeight', value, int, float)
    #  writes the data member qreal AreaRenderer::m_areaHeight
    self.uglySide.call('ritual_set_12AreaRenderer12m_areaHeight', value)

  @m_tapHandler.SET
  def _setM_tapHandler(self, value: QQuickTapHandler) -> None:
    """
    Writes Qt's data member 'QQuickTapHandler * AreaRenderer::m_tapHandler'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickTapHandler
    if not isinstance(value, (QQuickTapHandler, NoneType)):
      raise TypeException('m_tapHandler', value, QQuickTapHandler, NoneType)
    #  writes the data member QQuickTapHandler * AreaRenderer::m_tapHandler
    self.uglySide.call(
        'ritual_set_12AreaRenderer12m_tapHandler', self._addressOf(value),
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
    Qt's 'AreaRenderer::AreaRenderer(QGraphsView *graph, bool clipPlotArea)':
    leans on 'AreaRenderer::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'AreaRenderer.__init__' has no cute function yet. Qt's "
        "'AreaRenderer::AreaRenderer(QGraphsView *graph, bool "
        "clipPlotArea)': leans on "
        "'AreaRenderer::qt_metacall(QMetaObject::Call, int, void**)', which "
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

  def resetShapePathCount(self) -> None:
    """
    Calls Qt's 'void AreaRenderer::resetShapePathCount()'.

    Qt's own words:
    https://doc.qt.io/qt-6/arearenderer.html#resetShapePathCount
    """
    #  void AreaRenderer::resetShapePathCount()
    self.uglySide.call('ritual_ZN12AreaRenderer19resetShapePathCountEv')

  def synchronizeData(self) -> None:
    """
    Calls Qt's 'void AreaRenderer::synchronizeData()'.

    Qt's own words: https://doc.qt.io/qt-6/arearenderer.html#synchronizeData
    """
    #  void AreaRenderer::synchronizeData()
    self.uglySide.call('ritual_ZN12AreaRenderer15synchronizeDataEv')

  @overload(QAreaSeries)
  @overload(NoneType)
  def updateSeries(self, series: Optional[QAreaSeries]) -> None:
    """
    Calls Qt's 'void AreaRenderer::updateSeries(QAreaSeries *series)'.

    Qt's own words: https://doc.qt.io/qt-6/arearenderer.html#updateSeries

    Parameters
    ----------

    series : Optional[QAreaSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void AreaRenderer::updateSeries(QAreaSeries *series)
    self.uglySide.call(
        'ritual_ZN12AreaRenderer12updateSeriesEP11QAreaSeries',
        self._addressOf(series),
    )

  @overload(QAbstractSeries)
  @overload(NoneType)
  def seriesAboutToBeRemoved(
      self,
      series: Optional[QAbstractSeries],
  ) -> None:
    """
    Calls Qt's 'void AreaRenderer::seriesAboutToBeRemoved(QAbstractSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/arearenderer.html#seriesAboutToBeRemoved

    Parameters
    ----------

    series : Optional[QAbstractSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void AreaRenderer::seriesAboutToBeRemoved(QAbstractSeries *series)
    self.uglySide.call(
        'ritual_ZN12AreaRenderer22seriesAboutToBeRemovedEP15QAbstractSeries',
        self._addressOf(series),
    )

  @overload(QAreaSeries, float, float)
  @overload(NoneType, float, float)
  def calculateRenderCoordinates(
      self,
      series: Optional[QAreaSeries],
      origX: float,
      origY: float,
  ) -> Tuple[float, float]:
    """
    Calls Qt's 'void AreaRenderer::calculateRenderCoordinates(QAreaSeries
    *series, qreal origX, qreal origY, qreal *renderX, qreal *renderY)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/arearenderer.html#calculateRenderCoordinates

    Parameters
    ----------

    series : Optional[QAreaSeries]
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
    #  void AreaRenderer::calculateRenderCoordinates(QAreaSeries *series,
    #      qreal origX, qreal origY, qreal *renderX, qreal *renderY) const
    renderX = ctypes.c_double()
    renderY = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZNK12AreaRenderer26calculateRenderCoordinatesEP11QAreaSerie'
        'sddPdS2_',
        self._addressOf(series), origX, origY, ctypes.addressof(renderX),
        ctypes.addressof(renderY),
    )
    return renderX.value, renderY.value

  @overload(QAreaSeries, float, float)
  @overload(NoneType, float, float)
  def calculateAxisCoordinates(
      self,
      series: Optional[QAreaSeries],
      origX: float,
      origY: float,
  ) -> Tuple[float, float]:
    """
    Calls Qt's 'void AreaRenderer::calculateAxisCoordinates(QAreaSeries
    *series, qreal origX, qreal origY, qreal *axisX, qreal *axisY) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/arearenderer.html#calculateAxisCoordinates

    Parameters
    ----------

    series : Optional[QAreaSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    origX : float
      Passed on as it is.

    origY : float
      Passed on as it is.

    Returns
    -------

    Tuple[float, float]
      What Qt left in 'axisX' and 'axisY', in that order.
    """
    #  void AreaRenderer::calculateAxisCoordinates(QAreaSeries *series, qreal
    #      origX, qreal origY, qreal *axisX, qreal *axisY) const
    axisX = ctypes.c_double()
    axisY = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZNK12AreaRenderer24calculateAxisCoordinatesEP11QAreaSeriesd'
        'dPdS2_',
        self._addressOf(series), origX, origY, ctypes.addressof(axisX),
        ctypes.addressof(axisY),
    )
    return axisX.value, axisY.value

  @staticmethod
  def afterPolish(*__, **_) -> Never:
    """
    Qt's 'void AreaRenderer::afterPolish(QList<QAbstractSeries *>
    &cleanupSeries)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'QGraphs2DAreaRendereAfterPolish'.
    """
    raise NotImplementedError(
        "'AreaRenderer.afterPolish' has no cute function yet. Qt's 'void "
        "AreaRenderer::afterPolish(QList<QAbstractSeries *> "
        "&cleanupSeries)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'QGraphs2DAreaRendereAfterPolish'.")

  @staticmethod
  def afterUpdate(*__, **_) -> Never:
    """
    Qt's 'void AreaRenderer::afterUpdate(QList<QAbstractSeries *>
    &cleanupSeries)': names 'QList<QAbstractSeries *>', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'AreaRenderer.afterUpdate' has no cute function yet. Qt's 'void "
        "AreaRenderer::afterUpdate(QList<QAbstractSeries *> "
        "&cleanupSeries)': names 'QList<QAbstractSeries *>', which has no "
        "cute class yet.")

  @staticmethod
  def getSeriesStyle(*__, **_) -> Never:
    """
    Qt's 'SeriesStyle AreaRenderer::getSeriesStyle(PointGroup *group)': names
    'AreaRenderer::PointGroup', which has no cute class yet.
    """
    raise NotImplementedError(
        "'AreaRenderer.getSeriesStyle' has no cute function yet. Qt's "
        "'SeriesStyle AreaRenderer::getSeriesStyle(PointGroup *group)': "
        "names 'AreaRenderer::PointGroup', which has no cute class yet.")

  @staticmethod
  def handleHoverMove(*__, **_) -> Never:
    """
    Qt's 'bool AreaRenderer::handleHoverMove(QHoverEvent *event)': leans on
    'AreaRenderer::pointInArea(QPoint, QAreaSeries*) const', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'AreaRenderer.handleHoverMove' has no cute function yet. Qt's "
        "'bool AreaRenderer::handleHoverMove(QHoverEvent *event)': leans on "
        "'AreaRenderer::pointInArea(QPoint, QAreaSeries*) const', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def handlePolish(*__, **_) -> Never:
    """
    Qt's 'void AreaRenderer::handlePolish(QAreaSeries *series)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier
    'QGraphs2DAreaRendererCalculateSeriesU'.
    """
    raise NotImplementedError(
        "'AreaRenderer.handlePolish' has no cute function yet. Qt's 'void "
        "AreaRenderer::handlePolish(QAreaSeries *series)': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier "
        "'QGraphs2DAreaRendererCalculateSeriesU'.")

  @staticmethod
  def onDoubleTapped(*__, **_) -> Never:
    """
    Qt's 'void AreaRenderer::onDoubleTapped(QEventPoint eventPoint,
    Qt::MouseButton button)': leans on 'AreaRenderer::pointInArea(QPoint,
    QAreaSeries*) const', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'AreaRenderer.onDoubleTapped' has no cute function yet. Qt's 'void "
        "AreaRenderer::onDoubleTapped(QEventPoint eventPoint, "
        "Qt::MouseButton button)': leans on "
        "'AreaRenderer::pointInArea(QPoint, QAreaSeries*) const', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def onPressedChanged(*__, **_) -> Never:
    """
    Qt's 'void AreaRenderer::onPressedChanged()': leans on
    'AreaRenderer::pointInArea(QPoint, QAreaSeries*) const', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'AreaRenderer.onPressedChanged' has no cute function yet. Qt's "
        "'void AreaRenderer::onPressedChanged()': leans on "
        "'AreaRenderer::pointInArea(QPoint, QAreaSeries*) const', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def onSingleTapped(*__, **_) -> Never:
    """
    Qt's 'void AreaRenderer::onSingleTapped(QEventPoint eventPoint,
    Qt::MouseButton button)': leans on 'AreaRenderer::pointInArea(QPoint,
    QAreaSeries*) const', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'AreaRenderer.onSingleTapped' has no cute function yet. Qt's 'void "
        "AreaRenderer::onSingleTapped(QEventPoint eventPoint, "
        "Qt::MouseButton button)': leans on "
        "'AreaRenderer::pointInArea(QPoint, QAreaSeries*) const', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def pointInArea(*__, **_) -> Never:
    """
    Qt's 'bool AreaRenderer::pointInArea(QPoint pt, QAreaSeries *series)
    const': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: use of undeclared identifier
    'QGraphs2DAreaRenderePointInArea'.
    """
    raise NotImplementedError(
        "'AreaRenderer.pointInArea' has no cute function yet. Qt's 'bool "
        "AreaRenderer::pointInArea(QPoint pt, QAreaSeries *series) const': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'QGraphs2DAreaRenderePointInArea'.")
