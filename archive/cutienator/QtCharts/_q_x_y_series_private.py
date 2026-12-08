"""
QXYSeriesPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/qxyseries_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QXYSeriesPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QHash, QList, QSet
from . import QAbstractAxis, QAbstractSeriesPrivate, QChart

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QEasingCurve, QMetaObject, QPointF, QRectF
  from ..QtGui import QPainter
  from . import QLegend, QLegendMarker, QXYSeries
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEasingCurve = WAIT['QEasingCurve']
  QLegend = WAIT['QLegend']
  QPainter = WAIT['QPainter']
  QPointF = WAIT['QPointF']
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QXYSeriesPrivate(QAbstractSeriesPrivate):
  """
  The cute side of Qt's QXYSeriesPrivate: a plain Python object standing in
  front of one C++ QXYSeriesPrivate.

  It is built on the cute 'QAbstractSeriesPrivate', as Qt's QXYSeriesPrivate
  is built on Qt's QAbstractSeriesPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QXYSeriesPrivate that has a ritual and that Python
  can call so far, 18 names in all: 'metaObject', 'tr', 'initializeDomain',
  'initializeAxes', 'initializeAnimations', 'createLegendMarkers',
  'defaultAxisType', 'createDefaultAxis', 'drawPointLabels',
  'drawSeriesPointLabels', 'drawBestFitLine', 'setPointSelected',
  'isPointSelected', 'isMarkerSizeDefault', 'setMarkerSize', 'colorByData',
  'seriesUpdated', 'q_func'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QXYSeriesPrivate that Python can read are attributes, 18 in all:
  'm_points', 'm_selectedPoints', 'm_pen', 'm_selectedColor', 'm_brush',
  'm_pointsVisible', 'm_pointLabelsFormat', 'm_pointLabelsVisible',
  'm_pointLabelsFont', 'm_pointLabelsColor', 'm_pointLabelsClipping',
  'm_lightMarker', 'm_selectedLightMarker', 'm_bestFitLinePen',
  'm_bestFitLineVisible', 'm_markerSize', 'm_markerSizeDefault',
  'm_colorByData'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QXYSeriesPrivate::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QXYSeriesPrivate::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QPair<qreal, qreal> QXYSeriesPrivate::bestFitLineEquation(bool &ok)
    const': gives a type Python has no way to take yet.
  - Qt's 'bool QXYSeriesPrivate::setPointConfiguration(const int index, const
    QXYSeries::PointConfiguration key, const QVariant &value)': takes a type
    Python has no way to hand over yet.
  - Qt's 'const QXYSeries *QXYSeriesPrivate::q_func() const': takes in Python
    what 'QXYSeries *QXYSeriesPrivate::q_func()' takes.

  What has no ritual
  ------------------

  3 of the 26 functions Qt declares: 2 not a gap; 1 the class is abstract, so
  C++ cannot make one, and the Cute++ class does not fill in every function
  it leaves open.

  What to expect
  --------------

  - The C++ QXYSeriesPrivate is created at the first use, not by
    'QXYSeriesPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QXYSeriesPrivate.
  - Qt tells when it has removed the C++ QXYSeriesPrivate. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QXYSeriesPrivate that has no cute function yet,
    '__init__', 'bestFitLineEquation', 'setPointConfiguration', holds a
    function that raises 'NotImplementedError', and its docstring says why.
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
    Calls Qt's 'QString QXYSeriesPrivate::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseriesprivate.html#tr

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
    #  QString QXYSeriesPrivate::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN16QXYSeriesPrivate2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QXYSeriesPrivate'
  #  The signals Qt declares in QXYSeriesPrivate, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('seriesUpdated',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QXYSeriesPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_points = Field()
  m_selectedPoints = Field()
  m_pen = Field()
  m_selectedColor = Field()
  m_brush = Field()
  m_pointsVisible = Field()
  m_pointLabelsFormat = Field()
  m_pointLabelsVisible = Field()
  m_pointLabelsFont = Field()
  m_pointLabelsColor = Field()
  m_pointLabelsClipping = Field()
  m_lightMarker = Field()
  m_selectedLightMarker = Field()
  m_bestFitLinePen = Field()
  m_bestFitLineVisible = Field()
  m_markerSize = Field()
  m_markerSizeDefault = Field()
  m_colorByData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_points.GET
  def _getM_points(self) -> QList[QPointF]:
    """
    Reads Qt's data member 'QList<QPointF> QXYSeriesPrivate::m_points' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QXYSeriesPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QPointF> QXYSeriesPrivate::m_points
    address = self.uglySide.call('ritual_get_16QXYSeriesPrivate8m_points')
    from ..QtCore import QPointF
    return QList[QPointF]._cuteInside(address, self)

  @m_selectedPoints.GET
  def _getM_selectedPoints(self) -> QSet[int]:
    """
    Reads Qt's data member 'QSet<int> QXYSeriesPrivate::m_selectedPoints' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QXYSeriesPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSet<int> QXYSeriesPrivate::m_selectedPoints
    address = self.uglySide.call(
        'ritual_get_16QXYSeriesPrivate16m_selectedPoints',
    )
    return QSet[int]._cuteInside(address, self)

  @m_pen.GET
  def _getM_pen(self) -> QPen:
    """
    Reads Qt's data member 'QPen QXYSeriesPrivate::m_pen' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QXYSeriesPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPen QXYSeriesPrivate::m_pen
    address = self.uglySide.call('ritual_get_16QXYSeriesPrivate5m_pen')
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_selectedColor.GET
  def _getM_selectedColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QXYSeriesPrivate::m_selectedColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QXYSeriesPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QXYSeriesPrivate::m_selectedColor
    address = self.uglySide.call(
        'ritual_get_16QXYSeriesPrivate15m_selectedColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_brush.GET
  def _getM_brush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QXYSeriesPrivate::m_brush' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QXYSeriesPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QBrush QXYSeriesPrivate::m_brush
    address = self.uglySide.call('ritual_get_16QXYSeriesPrivate7m_brush')
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @m_pointsVisible.GET
  def _getM_pointsVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QXYSeriesPrivate::m_pointsVisible'.
    """
    #  reads the data member bool QXYSeriesPrivate::m_pointsVisible
    return self.uglySide.call(
        'ritual_get_16QXYSeriesPrivate15m_pointsVisible',
    )

  @m_pointLabelsFormat.GET
  def _getM_pointLabelsFormat(self) -> str:
    """
    Reads Qt's data member 'QString QXYSeriesPrivate::m_pointLabelsFormat'.
    """
    #  reads the data member QString QXYSeriesPrivate::m_pointLabelsFormat
    return self.uglySide.call(
        'ritual_get_16QXYSeriesPrivate19m_pointLabelsFormat',
    )

  @m_pointLabelsVisible.GET
  def _getM_pointLabelsVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QXYSeriesPrivate::m_pointLabelsVisible'.
    """
    #  reads the data member bool QXYSeriesPrivate::m_pointLabelsVisible
    return self.uglySide.call(
        'ritual_get_16QXYSeriesPrivate20m_pointLabelsVisible',
    )

  @m_pointLabelsFont.GET
  def _getM_pointLabelsFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QXYSeriesPrivate::m_pointLabelsFont' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QXYSeriesPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QFont QXYSeriesPrivate::m_pointLabelsFont
    address = self.uglySide.call(
        'ritual_get_16QXYSeriesPrivate17m_pointLabelsFont',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_pointLabelsColor.GET
  def _getM_pointLabelsColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QXYSeriesPrivate::m_pointLabelsColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QXYSeriesPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QXYSeriesPrivate::m_pointLabelsColor
    address = self.uglySide.call(
        'ritual_get_16QXYSeriesPrivate18m_pointLabelsColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_pointLabelsClipping.GET
  def _getM_pointLabelsClipping(self) -> bool:
    """
    Reads Qt's data member 'bool QXYSeriesPrivate::m_pointLabelsClipping'.
    """
    #  reads the data member bool QXYSeriesPrivate::m_pointLabelsClipping
    return self.uglySide.call(
        'ritual_get_16QXYSeriesPrivate21m_pointLabelsClipping',
    )

  @m_lightMarker.GET
  def _getM_lightMarker(self) -> QImage:
    """
    Reads Qt's data member 'QImage QXYSeriesPrivate::m_lightMarker' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QXYSeriesPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QImage QXYSeriesPrivate::m_lightMarker
    address = self.uglySide.call(
        'ritual_get_16QXYSeriesPrivate13m_lightMarker',
    )
    from ..QtGui import QImage
    return QImage._cuteInside(address, self)

  @m_selectedLightMarker.GET
  def _getM_selectedLightMarker(self) -> QImage:
    """
    Reads Qt's data member 'QImage QXYSeriesPrivate::m_selectedLightMarker'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QXYSeriesPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QImage QXYSeriesPrivate::m_selectedLightMarker
    address = self.uglySide.call(
        'ritual_get_16QXYSeriesPrivate21m_selectedLightMarker',
    )
    from ..QtGui import QImage
    return QImage._cuteInside(address, self)

  @m_bestFitLinePen.GET
  def _getM_bestFitLinePen(self) -> QPen:
    """
    Reads Qt's data member 'QPen QXYSeriesPrivate::m_bestFitLinePen' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QXYSeriesPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPen QXYSeriesPrivate::m_bestFitLinePen
    address = self.uglySide.call(
        'ritual_get_16QXYSeriesPrivate16m_bestFitLinePen',
    )
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_bestFitLineVisible.GET
  def _getM_bestFitLineVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QXYSeriesPrivate::m_bestFitLineVisible'.
    """
    #  reads the data member bool QXYSeriesPrivate::m_bestFitLineVisible
    return self.uglySide.call(
        'ritual_get_16QXYSeriesPrivate20m_bestFitLineVisible',
    )

  @m_markerSize.GET
  def _getM_markerSize(self) -> float:
    """
    Reads Qt's data member 'qreal QXYSeriesPrivate::m_markerSize'.
    """
    #  reads the data member qreal QXYSeriesPrivate::m_markerSize
    return self.uglySide.call('ritual_get_16QXYSeriesPrivate12m_markerSize')

  @m_markerSizeDefault.GET
  def _getM_markerSizeDefault(self) -> bool:
    """
    Reads Qt's data member 'bool QXYSeriesPrivate::m_markerSizeDefault'.
    """
    #  reads the data member bool QXYSeriesPrivate::m_markerSizeDefault
    return self.uglySide.call(
        'ritual_get_16QXYSeriesPrivate19m_markerSizeDefault',
    )

  @m_colorByData.GET
  def _getM_colorByData(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qreal> QXYSeriesPrivate::m_colorByData' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QXYSeriesPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<qreal> QXYSeriesPrivate::m_colorByData
    address = self.uglySide.call(
        'ritual_get_16QXYSeriesPrivate13m_colorByData',
    )
    return QList[float]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QXYSeriesPrivate::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseriesprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QXYSeriesPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QXYSeriesPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(Qt.Orientation)
  def defaultAxisType(
      self,
      orientation: Qt.Orientation,
  ) -> QAbstractAxis.AxisType:
    """
    Calls Qt's 'QAbstractAxis::AxisType
    QXYSeriesPrivate::defaultAxisType(Qt::Orientation orientation) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseriesprivate.html#defaultAxisType

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.

    Returns
    -------

    QAbstractAxis.AxisType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QAbstractAxis.AxisType(number)' gives.
    """
    #  QAbstractAxis::AxisType
    #      QXYSeriesPrivate::defaultAxisType(Qt::Orientation orientation)
    #      const
    ritual = (
        'ritual_ZNK16QXYSeriesPrivate15defaultAxisTypeEN2Qt11OrientationE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK16QXYSeriesPrivate15defaultAxisTypeEN2Qt11Orientat'
          'ionE')
    return QAbstractAxis.AxisType(self.uglySide.call(
        ritual, orientation.value,
    ))

  @overload(Qt.Orientation)
  def createDefaultAxis(
      self,
      orientation: Qt.Orientation,
  ) -> Optional[QAbstractAxis]:
    """
    Calls Qt's 'QAbstractAxis
    *QXYSeriesPrivate::createDefaultAxis(Qt::Orientation orientation) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseriesprivate.html#createDefaultAxis

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.

    Returns
    -------

    Optional[QAbstractAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractAxis *QXYSeriesPrivate::createDefaultAxis(Qt::Orientation
    #      orientation) const
    ritual = (
        'ritual_ZNK16QXYSeriesPrivate17createDefaultAxisEN2Qt11OrientationE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK16QXYSeriesPrivate17createDefaultAxisEN2Qt11Orient'
          'ationE')
    address = self.uglySide.call(ritual, orientation.value)
    return QAbstractAxis._cuteAt(address)

  def colorByData(self) -> QList[float]:
    """
    Calls Qt's 'QList<qreal> QXYSeriesPrivate::colorByData() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseriesprivate.html#colorByData

    Returns
    -------

    QList[float]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<qreal> QXYSeriesPrivate::colorByData() const
    address = self.uglySide.call(
        'ritual_ZNK16QXYSeriesPrivate11colorByDataEv',
    )
    return QList[float]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_points.SET
  def _setM_points(self, value: QList[QPointF]) -> None:
    """
    Writes Qt's data member 'QList<QPointF> QXYSeriesPrivate::m_points'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if isinstance(value, (list, tuple)):
      value = QList[QPointF](value)
    if not isinstance(value, QList[QPointF]):
      raise TypeException('m_points', value, QList[QPointF])
    #  writes the data member QList<QPointF> QXYSeriesPrivate::m_points
    self.uglySide.call(
        'ritual_set_16QXYSeriesPrivate8m_points', self._valueOf(value),
    )

  @m_selectedPoints.SET
  def _setM_selectedPoints(self, value: QSet[int]) -> None:
    """
    Writes Qt's data member 'QSet<int> QXYSeriesPrivate::m_selectedPoints'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[int](value)
    if not isinstance(value, QSet[int]):
      raise TypeException('m_selectedPoints', value, QSet[int])
    #  writes the data member QSet<int> QXYSeriesPrivate::m_selectedPoints
    self.uglySide.call(
        'ritual_set_16QXYSeriesPrivate16m_selectedPoints',
        self._valueOf(value),
    )

  @m_pen.SET
  def _setM_pen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QXYSeriesPrivate::m_pen'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_pen', value, QPen)
    #  writes the data member QPen QXYSeriesPrivate::m_pen
    self.uglySide.call(
        'ritual_set_16QXYSeriesPrivate5m_pen', self._valueOf(value),
    )

  @m_selectedColor.SET
  def _setM_selectedColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QXYSeriesPrivate::m_selectedColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_selectedColor', value, QColor)
    #  writes the data member QColor QXYSeriesPrivate::m_selectedColor
    self.uglySide.call(
        'ritual_set_16QXYSeriesPrivate15m_selectedColor',
        self._valueOf(value),
    )

  @m_brush.SET
  def _setM_brush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QXYSeriesPrivate::m_brush'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('m_brush', value, QBrush)
    #  writes the data member QBrush QXYSeriesPrivate::m_brush
    self.uglySide.call(
        'ritual_set_16QXYSeriesPrivate7m_brush', self._valueOf(value),
    )

  @m_pointsVisible.SET
  def _setM_pointsVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QXYSeriesPrivate::m_pointsVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pointsVisible', value, bool)
    #  writes the data member bool QXYSeriesPrivate::m_pointsVisible
    self.uglySide.call(
        'ritual_set_16QXYSeriesPrivate15m_pointsVisible', value,
    )

  @m_pointLabelsFormat.SET
  def _setM_pointLabelsFormat(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QXYSeriesPrivate::m_pointLabelsFormat'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_pointLabelsFormat', value, str)
    #  writes the data member QString QXYSeriesPrivate::m_pointLabelsFormat
    self.uglySide.call(
        'ritual_set_16QXYSeriesPrivate19m_pointLabelsFormat', value,
    )

  @m_pointLabelsVisible.SET
  def _setM_pointLabelsVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QXYSeriesPrivate::m_pointLabelsVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pointLabelsVisible', value, bool)
    #  writes the data member bool QXYSeriesPrivate::m_pointLabelsVisible
    self.uglySide.call(
        'ritual_set_16QXYSeriesPrivate20m_pointLabelsVisible', value,
    )

  @m_pointLabelsFont.SET
  def _setM_pointLabelsFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QXYSeriesPrivate::m_pointLabelsFont'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_pointLabelsFont', value, QFont)
    #  writes the data member QFont QXYSeriesPrivate::m_pointLabelsFont
    self.uglySide.call(
        'ritual_set_16QXYSeriesPrivate17m_pointLabelsFont',
        self._valueOf(value),
    )

  @m_pointLabelsColor.SET
  def _setM_pointLabelsColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QXYSeriesPrivate::m_pointLabelsColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_pointLabelsColor', value, QColor)
    #  writes the data member QColor QXYSeriesPrivate::m_pointLabelsColor
    self.uglySide.call(
        'ritual_set_16QXYSeriesPrivate18m_pointLabelsColor',
        self._valueOf(value),
    )

  @m_pointLabelsClipping.SET
  def _setM_pointLabelsClipping(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QXYSeriesPrivate::m_pointLabelsClipping'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pointLabelsClipping', value, bool)
    #  writes the data member bool QXYSeriesPrivate::m_pointLabelsClipping
    self.uglySide.call(
        'ritual_set_16QXYSeriesPrivate21m_pointLabelsClipping', value,
    )

  @m_lightMarker.SET
  def _setM_lightMarker(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage QXYSeriesPrivate::m_lightMarker'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if not isinstance(value, QImage):
      raise TypeException('m_lightMarker', value, QImage)
    #  writes the data member QImage QXYSeriesPrivate::m_lightMarker
    self.uglySide.call(
        'ritual_set_16QXYSeriesPrivate13m_lightMarker', self._valueOf(value),
    )

  @m_selectedLightMarker.SET
  def _setM_selectedLightMarker(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage QXYSeriesPrivate::m_selectedLightMarker'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if not isinstance(value, QImage):
      raise TypeException('m_selectedLightMarker', value, QImage)
    #  writes the data member QImage QXYSeriesPrivate::m_selectedLightMarker
    self.uglySide.call(
        'ritual_set_16QXYSeriesPrivate21m_selectedLightMarker',
        self._valueOf(value),
    )

  @m_bestFitLinePen.SET
  def _setM_bestFitLinePen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QXYSeriesPrivate::m_bestFitLinePen'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_bestFitLinePen', value, QPen)
    #  writes the data member QPen QXYSeriesPrivate::m_bestFitLinePen
    self.uglySide.call(
        'ritual_set_16QXYSeriesPrivate16m_bestFitLinePen',
        self._valueOf(value),
    )

  @m_bestFitLineVisible.SET
  def _setM_bestFitLineVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QXYSeriesPrivate::m_bestFitLineVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_bestFitLineVisible', value, bool)
    #  writes the data member bool QXYSeriesPrivate::m_bestFitLineVisible
    self.uglySide.call(
        'ritual_set_16QXYSeriesPrivate20m_bestFitLineVisible', value,
    )

  @m_markerSize.SET
  def _setM_markerSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QXYSeriesPrivate::m_markerSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_markerSize', value, int, float)
    #  writes the data member qreal QXYSeriesPrivate::m_markerSize
    self.uglySide.call('ritual_set_16QXYSeriesPrivate12m_markerSize', value)

  @m_markerSizeDefault.SET
  def _setM_markerSizeDefault(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QXYSeriesPrivate::m_markerSizeDefault'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_markerSizeDefault', value, bool)
    #  writes the data member bool QXYSeriesPrivate::m_markerSizeDefault
    self.uglySide.call(
        'ritual_set_16QXYSeriesPrivate19m_markerSizeDefault', value,
    )

  @m_colorByData.SET
  def _setM_colorByData(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qreal> QXYSeriesPrivate::m_colorByData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('m_colorByData', value, QList[float])
    #  writes the data member QList<qreal> QXYSeriesPrivate::m_colorByData
    self.uglySide.call(
        'ritual_set_16QXYSeriesPrivate13m_colorByData', self._valueOf(value),
    )

  @overload(int, bool, bool)
  def setPointSelected(
      self,
      index: int,
      selected: bool,
      callSignal: bool,
  ) -> bool:
    """
    Calls Qt's 'void QXYSeriesPrivate::setPointSelected(int index, bool
    selected, bool &callSignal)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseriesprivate.html#setPointSelected

    Parameters
    ----------

    index : int
      Passed on as it is.

    selected : bool
      Passed on as it is.

    callSignal : bool
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    bool
      What Qt left in 'callSignal', in that order.
    """
    #  void QXYSeriesPrivate::setPointSelected(int index, bool selected, bool
    #      &callSignal)
    callSignal = ctypes.c_bool(callSignal)
    self.uglySide.call(
        'ritual_ZN16QXYSeriesPrivate16setPointSelectedEibRb',
        index, selected, ctypes.addressof(callSignal),
    )
    return callSignal.value

  @overload(float)
  def setMarkerSize(self, markerSize: float) -> None:
    """
    Calls Qt's 'void QXYSeriesPrivate::setMarkerSize(qreal markerSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseriesprivate.html#setMarkerSize

    Parameters
    ----------

    markerSize : float
      Passed on as it is.
    """
    #  void QXYSeriesPrivate::setMarkerSize(qreal markerSize)
    self.uglySide.call(
        'ritual_ZN16QXYSeriesPrivate13setMarkerSizeEd', markerSize,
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
    Qt's 'QXYSeriesPrivate::QXYSeriesPrivate(QXYSeries *q)': the class is
    abstract, so C++ cannot make one, and the Cute++ class does not fill in
    every function it leaves open.
    """
    raise NotImplementedError(
        "'QXYSeriesPrivate.__init__' has no cute function yet. Qt's "
        "'QXYSeriesPrivate::QXYSeriesPrivate(QXYSeries *q)': the class is "
        "abstract, so C++ cannot make one, and the Cute++ class does not "
        "fill in every function it leaves open.")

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

  def initializeDomain(self) -> None:
    """
    Calls Qt's 'void QXYSeriesPrivate::initializeDomain()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseriesprivate.html#initializeDomain
    """
    #  void QXYSeriesPrivate::initializeDomain()
    ritual = 'ritual_ZN16QXYSeriesPrivate16initializeDomainEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QXYSeriesPrivate16initializeDomainEv'
    self.uglySide.call(ritual)

  def initializeAxes(self) -> None:
    """
    Calls Qt's 'void QXYSeriesPrivate::initializeAxes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseriesprivate.html#initializeAxes
    """
    #  void QXYSeriesPrivate::initializeAxes()
    ritual = 'ritual_ZN16QXYSeriesPrivate14initializeAxesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QXYSeriesPrivate14initializeAxesEv'
    self.uglySide.call(ritual)

  @overload(QChart.AnimationOptions, int, QEasingCurve)
  def initializeAnimations(
      self,
      options: QChart.AnimationOptions,
      duration: int,
      curve: QEasingCurve,
  ) -> None:
    """
    Calls Qt's 'void
    QXYSeriesPrivate::initializeAnimations(QChart::AnimationOptions options,
    int duration, QEasingCurve &curve)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseriesprivate.html#initializeAnimations

    Parameters
    ----------

    options : QChart.AnimationOptions
      Passed on as its number.

    duration : int
      Passed on as it is.

    curve : QEasingCurve
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QXYSeriesPrivate::initializeAnimations(QChart::AnimationOptions
    #      options, int duration, QEasingCurve &curve)
    ritual = (
        'ritual_ZN16QXYSeriesPrivate20initializeAnimationsE6QFlagsIN6QChart'
        '15AnimationOptionEEiR12QEasingCurve')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QXYSeriesPrivate20initializeAnimationsE6QFlagsIN6'
          'QChart15AnimationOptionEEiR12QEasingCurve')
    self.uglySide.call(
        ritual, options.value, duration, self._addressOf(curve),
    )

  @overload(QLegend)
  @overload(NoneType)
  def createLegendMarkers(
      self,
      legend: Optional[QLegend],
  ) -> QList[QLegendMarker]:
    """
    Calls Qt's 'QList<QLegendMarker *>
    QXYSeriesPrivate::createLegendMarkers(QLegend *legend)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseriesprivate.html#createLegendMarkers

    Parameters
    ----------

    legend : Optional[QLegend]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[QLegendMarker]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QLegendMarker *> QXYSeriesPrivate::createLegendMarkers(QLegend
    #      *legend)
    ritual = 'ritual_ZN16QXYSeriesPrivate19createLegendMarkersEP7QLegend'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QXYSeriesPrivate19createLegendMarkersEP7QLegend')
    address = self.uglySide.call(ritual, self._addressOf(legend))
    from . import QLegendMarker
    return QList[QLegendMarker]._cuteOwning(address)

  @overload(QPainter, QList[QPointF])
  @overload(NoneType, QList[QPointF])
  @overload(QPainter, QList[QPointF], int)
  @overload(NoneType, QList[QPointF], int)
  def drawPointLabels(
      self,
      painter: Optional[QPainter],
      allPoints: QList[QPointF],
      offset: int = 0,
  ) -> None:
    """
    Calls Qt's 'void QXYSeriesPrivate::drawPointLabels(QPainter *painter,
    const QList<QPointF> &allPoints, const int offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseriesprivate.html#drawPointLabels

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    allPoints : QList[QPointF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    offset : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void QXYSeriesPrivate::drawPointLabels(QPainter *painter, const
    #      QList<QPointF> &allPoints, const int offset)
    self.uglySide.call(
        'ritual_ZN16QXYSeriesPrivate15drawPointLabelsEP8QPainterRK5QListI7Q'
        'PointFEi',
        self._addressOf(painter), self._valueOf(allPoints), offset,
    )

  @overload(QPainter, QList[QPointF])
  @overload(NoneType, QList[QPointF])
  @overload(QPainter, QList[QPointF], int)
  @overload(NoneType, QList[QPointF], int)
  @overload(QPainter, QList[QPointF], int, QHash[int, int])
  @overload(NoneType, QList[QPointF], int, QHash[int, int])
  @overload(QPainter, QList[QPointF], int, QHash[int, int], QList[int])
  @overload(NoneType, QList[QPointF], int, QHash[int, int], QList[int])
  @overload(
      QPainter, QList[QPointF], int, QHash[int, int], QList[int], QHash[int,
      str],
  )
  @overload(
      NoneType, QList[QPointF], int, QHash[int, int], QList[int], QHash[int,
      str],
  )
  def drawSeriesPointLabels(
      self,
      painter: Optional[QPainter],
      points: QList[QPointF],
      offset: int = 0,
      offsets: Optional[QHash[int, int]] = None,
      indexesToSkip: Optional[QList[int]] = None,
      customLabels: Optional[QHash[int, str]] = None,
  ) -> None:
    """
    Calls Qt's 'void QXYSeriesPrivate::drawSeriesPointLabels(QPainter
    *painter, const QList<QPointF> &points, const int offset, const
    QHash<int, int> &offsets, const QList<int> &indexesToSkip, const
    QHash<int, QString> &customLabels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseriesprivate.html#drawSeriesPointLabels

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    points : QList[QPointF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    offset : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    offsets : Optional[QHash[int, int]]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit. May be left out, as in Qt: a new 'QHash[int,
      int]()' is then passed on.

    indexesToSkip : Optional[QList[int]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QList[int]()' is then passed on.

    customLabels : Optional[QHash[int, str]]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit. May be left out, as in Qt: a new 'QHash[int,
      str]()' is then passed on.
    """
    #  void QXYSeriesPrivate::drawSeriesPointLabels(QPainter *painter, const
    #      QList<QPointF> &points, const int offset, const QHash<int, int>
    #      &offsets, const QList<int> &indexesToSkip, const QHash<int,
    #      QString> &customLabels)
    if offsets is None:
      offsets = QHash[int, int]()
    if indexesToSkip is None:
      indexesToSkip = QList[int]()
    if customLabels is None:
      customLabels = QHash[int, str]()
    self.uglySide.call(
        'ritual_ZN16QXYSeriesPrivate21drawSeriesPointLabelsEP8QPainterRK5QL'
        'istI7QPointFEiRK5QHashIiiERKS2_IiERKS7_Ii7QStringE',
        self._addressOf(painter), self._valueOf(points), offset,
        self._valueOf(offsets), self._valueOf(indexesToSkip),
        self._valueOf(customLabels),
    )

  @overload(QPainter, QRectF)
  @overload(NoneType, QRectF)
  def drawBestFitLine(
      self,
      painter: Optional[QPainter],
      clipRect: QRectF,
  ) -> None:
    """
    Calls Qt's 'void QXYSeriesPrivate::drawBestFitLine(QPainter *painter,
    const QRectF &clipRect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseriesprivate.html#drawBestFitLine

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    clipRect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QXYSeriesPrivate::drawBestFitLine(QPainter *painter, const QRectF
    #      &clipRect)
    self.uglySide.call(
        'ritual_ZN16QXYSeriesPrivate15drawBestFitLineEP8QPainterRK6QRectF',
        self._addressOf(painter), self._valueOf(clipRect),
    )

  @overload(int)
  def isPointSelected(self, index: int) -> bool:
    """
    Calls Qt's 'bool QXYSeriesPrivate::isPointSelected(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseriesprivate.html#isPointSelected

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  bool QXYSeriesPrivate::isPointSelected(int index)
    return self.uglySide.call(
        'ritual_ZN16QXYSeriesPrivate15isPointSelectedEi', index,
    )

  def isMarkerSizeDefault(self) -> bool:
    """
    Calls Qt's 'bool QXYSeriesPrivate::isMarkerSizeDefault()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseriesprivate.html#isMarkerSizeDefault
    """
    #  bool QXYSeriesPrivate::isMarkerSizeDefault()
    return self.uglySide.call(
        'ritual_ZN16QXYSeriesPrivate19isMarkerSizeDefaultEv',
    )

  def seriesUpdated(self) -> None:
    """
    Calls Qt's 'void QXYSeriesPrivate::seriesUpdated()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseriesprivate.html#seriesUpdated
    """
    #  void QXYSeriesPrivate::seriesUpdated()
    self.uglySide.call('ritual_ZN16QXYSeriesPrivate13seriesUpdatedEv')

  def q_func(self) -> Optional[QXYSeries]:
    """
    Calls Qt's 'QXYSeries *QXYSeriesPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseriesprivate.html#q_func

    Returns
    -------

    Optional[QXYSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QXYSeries *QXYSeriesPrivate::q_func()
    address = self.uglySide.call('ritual_ZN16QXYSeriesPrivate6q_funcEv')
    from . import QXYSeries
    return QXYSeries._cuteAt(address)

  @staticmethod
  def bestFitLineEquation(*__, **_) -> Never:
    """
    Qt's 'QPair<qreal, qreal> QXYSeriesPrivate::bestFitLineEquation(bool &ok)
    const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QXYSeriesPrivate.bestFitLineEquation' has no cute function yet. "
        "Qt's 'QPair<qreal, qreal> "
        "QXYSeriesPrivate::bestFitLineEquation(bool &ok) const': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def setPointConfiguration(*__, **_) -> Never:
    """
    Qt's 'bool QXYSeriesPrivate::setPointConfiguration(const int index, const
    QXYSeries::PointConfiguration key, const QVariant &value)': takes a type
    Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QXYSeriesPrivate.setPointConfiguration' has no cute function yet. "
        "Qt's 'bool QXYSeriesPrivate::setPointConfiguration(const int "
        "index, const QXYSeries::PointConfiguration key, const QVariant "
        "&value)': takes a type Python has no way to hand over yet.")
