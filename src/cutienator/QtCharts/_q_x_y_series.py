"""
QXYSeries binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/qxyseries.h, Qt 6.12.0. Changes made here are lost, save
#  'bestFitLineEquation', written by hand on 2026-12-06, and
#  '_cutePointsConfigurationHash', 'pointsConfiguration',
#  'pointsConfigurationChanged', 'setPointsConfiguration', written by hand on
#  2026-12-07, and 'setPointConfiguration', 'clearPointConfiguration',
#  'clearPointsConfiguration', written by hand on 2026-12-17, and 'at',
#  'replace', 'remove', 'removePoints', written by hand on 2026-12-18, and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList, QObject
from . import QAbstractSeries

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QPointF, QVariant
  from ..QtGui import QBrush, QColor, QFont, QImage, QLinearGradient, QPen
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBrush = WAIT['QBrush']
  QColor = WAIT['QColor']
  QFont = WAIT['QFont']
  QImage = WAIT['QImage']
  QLinearGradient = WAIT['QLinearGradient']
  QPen = WAIT['QPen']
  QPointF = WAIT['QPointF']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QXYSeries(QAbstractSeries):
  """
  The cute side of Qt's QXYSeries: a plain Python object standing in front of
  one C++ QXYSeries.

  It is built on the cute 'QAbstractSeries', as Qt's QXYSeries is built on
  Qt's QAbstractSeries, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QXYSeries that has a ritual and that Python can call
  so far, 90 names in all: 'metaObject', 'tr', 'append', 'replace', 'remove',
  'removePoints', 'insert', 'clear', 'count', 'points', 'pointsVector', 'at',
  '__lshift__', 'setPen', 'pen', 'setBrush', 'brush', 'setColor', 'color',
  'setSelectedColor', 'selectedColor', 'setPointsVisible', 'pointsVisible',
  'setPointLabelsFormat', 'pointLabelsFormat', 'setPointLabelsVisible',
  'pointLabelsVisible', 'setPointLabelsFont', 'pointLabelsFont',
  'setPointLabelsColor', 'pointLabelsColor', 'setPointLabelsClipping',
  'pointLabelsClipping', 'isPointSelected', 'selectPoint', 'deselectPoint',
  'setPointSelected', 'selectAllPoints', 'deselectAllPoints', 'selectPoints',
  'deselectPoints', 'toggleSelection', 'selectedPoints', 'setLightMarker',
  'lightMarker', 'setSelectedLightMarker', 'selectedLightMarker',
  'setMarkerSize', 'markerSize', 'setBestFitLineVisible',
  'bestFitLineVisible', 'setBestFitLinePen', 'bestFitLinePen',
  'setBestFitLineColor', 'bestFitLineColor', 'clearPointConfiguration',
  'clearPointsConfiguration', 'setPointConfiguration', 'pointConfiguration',
  'sizeBy', 'colorBy', 'clicked', 'hovered', 'pressed', 'released',
  'doubleClicked', 'pointReplaced', 'pointRemoved', 'pointAdded',
  'colorChanged', 'selectedColorChanged', 'pointsReplaced',
  'pointLabelsFormatChanged', 'pointLabelsVisibilityChanged',
  'pointLabelsFontChanged', 'pointLabelsColorChanged',
  'pointLabelsClippingChanged', 'pointsRemoved', 'penChanged',
  'selectedPointsChanged', 'lightMarkerChanged',
  'selectedLightMarkerChanged', 'bestFitLineVisibilityChanged',
  'bestFitLinePenChanged', 'bestFitLineColorChanged', 'markerSizeChanged',
  'bestFitLineEquation', 'pointsConfiguration', 'pointsConfigurationChanged',
  'setPointsConfiguration'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QXYSeries::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QXYSeries::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QXYSeries::~QXYSeries()': the destructor: Python never removes a
    C++ QXYSeries.

  What has no ritual
  ------------------

  4 of the 112 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QXYSeries is created at the first use, not by 'QXYSeries(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QXYSeries.
  - Qt tells when it has removed the C++ QXYSeries. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Qt's function giving a pair and writing a bool, 'bestFitLineEquation',
    is written by hand: it gives the pair as a tuple and the bool after it,
    as '(a, b), ok = series.bestFitLineEquation()'.
  - Qt's map of the configurations of the points,
    'QXYSeries::PointsConfigurationHash', a QHash of an 'int' to a QHash,
    is 'QHash[int, QHash[QXYSeries.PointConfiguration, QVariant]]', written
    by hand with its rituals: 'pointsConfiguration' gives one,
    'setPointsConfiguration' takes one or a dict of dicts, and
    'pointsConfigurationChanged' hands one to a function connected to it.
  """

  #  The enums Qt writes inside QXYSeries, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class PointConfiguration(CuteNum, scoped=True):
    """
    The enum 'QXYSeries::PointConfiguration' of Qt, with the 5 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Color = Kee[int](0)
    Size = Kee[int](1)
    Visibility = Kee[int](2)
    LabelVisibility = Kee[int](3)
    LabelFormat = Kee[int](4)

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
    Calls Qt's 'QString QXYSeries::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#tr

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
    #  QString QXYSeries::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN9QXYSeries2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QXYSeries'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtCharts'
  #  The signals Qt declares in QXYSeries, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = (
      'clicked', 'hovered', 'pressed', 'released', 'doubleClicked',
      'pointReplaced', 'pointRemoved', 'pointAdded', 'colorChanged',
      'selectedColorChanged', 'pointsReplaced', 'pointLabelsFormatChanged',
      'pointLabelsVisibilityChanged', 'pointLabelsFontChanged',
      'pointLabelsColorChanged', 'pointLabelsClippingChanged',
      'pointsRemoved', 'penChanged', 'selectedPointsChanged',
      'lightMarkerChanged', 'selectedLightMarkerChanged',
      'bestFitLineVisibilityChanged', 'bestFitLinePenChanged',
      'bestFitLineColorChanged', 'pointsConfigurationChanged',
      'markerSizeChanged',
  )

  #  A C++ QXYSeries Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QXYSeries'

  #  The functions Qt calls itself that QXYSeries is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'setPen': (
          ('_ZN9QXYSeries6setPenERK4QPen',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QPen'),
           )),
      ),
      'setBrush': (
          ('_ZN9QXYSeries8setBrushERK6QBrush',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QBrush'),
           )),
      ),
      'setColor': (
          ('_ZN9QXYSeries8setColorERK6QColor',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QColor'),
           )),
      ),
      'color': (
          ('_ZNK9QXYSeries5colorEv',
           ('address', 'value', 'QtGui:QColor'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QXYSeries::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QXYSeries::metaObject() const
    address = self.uglySide.call('ritual_ZNK9QXYSeries10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def count(self) -> int:
    """
    Calls Qt's 'int QXYSeries::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#count
    """
    #  int QXYSeries::count() const
    return self.uglySide.call('ritual_ZNK9QXYSeries5countEv')

  def points(self) -> QList[QPointF]:
    """
    Calls Qt's 'QList<QPointF> QXYSeries::points() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#points

    Returns
    -------

    QList[QPointF]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QPointF> QXYSeries::points() const
    address = self.uglySide.call('ritual_ZNK9QXYSeries6pointsEv')
    from ..QtCore import QPointF
    return QList[QPointF]._cuteOwning(address)

  def pointsVector(self) -> QList[QPointF]:
    """
    Calls Qt's 'QList<QPointF> QXYSeries::pointsVector() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#pointsVector

    Returns
    -------

    QList[QPointF]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QPointF> QXYSeries::pointsVector() const
    address = self.uglySide.call('ritual_ZNK9QXYSeries12pointsVectorEv')
    from ..QtCore import QPointF
    return QList[QPointF]._cuteOwning(address)

  @overload(int)
  def at(self, index: int) -> QPointF:
    """
    Calls Qt's 'const QPointF &QXYSeries::at(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#at

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      There is no such point, where C++ reads memory that is not its own.
    """
    #  const QPointF &QXYSeries::at(int index) const
    self._placeAt(index, QXYSeries.count(self))
    address = self.uglySide.call('ritual_ZNK9QXYSeries2atEi', index)
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def pen(self) -> QPen:
    """
    Calls Qt's 'QPen QXYSeries::pen() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#pen

    Returns
    -------

    QPen
      A new cute QPen around the copy Qt gave back. Python owns it.
    """
    #  QPen QXYSeries::pen() const
    address = self.uglySide.call('ritual_ZNK9QXYSeries3penEv')
    from ..QtGui import QPen
    return QPen._cuteOwning(address)

  def brush(self) -> QBrush:
    """
    Calls Qt's 'QBrush QXYSeries::brush() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#brush

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  QBrush QXYSeries::brush() const
    address = self.uglySide.call('ritual_ZNK9QXYSeries5brushEv')
    from ..QtGui import QBrush
    return QBrush._cuteOwning(address)

  def color(self) -> QColor:
    """
    Calls Qt's 'QColor QXYSeries::color() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#color

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QXYSeries::color() const
    ritual = 'ritual_ZNK9QXYSeries5colorEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QXYSeries5colorEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def selectedColor(self) -> QColor:
    """
    Calls Qt's 'QColor QXYSeries::selectedColor() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#selectedColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QXYSeries::selectedColor() const
    address = self.uglySide.call('ritual_ZNK9QXYSeries13selectedColorEv')
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def pointsVisible(self) -> bool:
    """
    Calls Qt's 'bool QXYSeries::pointsVisible() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#pointsVisible
    """
    #  bool QXYSeries::pointsVisible() const
    return self.uglySide.call('ritual_ZNK9QXYSeries13pointsVisibleEv')

  def pointLabelsFormat(self) -> str:
    """
    Calls Qt's 'QString QXYSeries::pointLabelsFormat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#pointLabelsFormat

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QXYSeries::pointLabelsFormat() const
    return self.uglySide.call('ritual_ZNK9QXYSeries17pointLabelsFormatEv')

  def pointLabelsVisible(self) -> bool:
    """
    Calls Qt's 'bool QXYSeries::pointLabelsVisible() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#pointLabelsVisible
    """
    #  bool QXYSeries::pointLabelsVisible() const
    return self.uglySide.call('ritual_ZNK9QXYSeries18pointLabelsVisibleEv')

  def pointLabelsFont(self) -> QFont:
    """
    Calls Qt's 'QFont QXYSeries::pointLabelsFont() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#pointLabelsFont

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  QFont QXYSeries::pointLabelsFont() const
    address = self.uglySide.call('ritual_ZNK9QXYSeries15pointLabelsFontEv')
    from ..QtGui import QFont
    return QFont._cuteOwning(address)

  def pointLabelsColor(self) -> QColor:
    """
    Calls Qt's 'QColor QXYSeries::pointLabelsColor() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#pointLabelsColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QXYSeries::pointLabelsColor() const
    address = self.uglySide.call('ritual_ZNK9QXYSeries16pointLabelsColorEv')
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def pointLabelsClipping(self) -> bool:
    """
    Calls Qt's 'bool QXYSeries::pointLabelsClipping() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#pointLabelsClipping
    """
    #  bool QXYSeries::pointLabelsClipping() const
    return self.uglySide.call('ritual_ZNK9QXYSeries19pointLabelsClippingEv')

  def selectedPoints(self) -> QList[int]:
    """
    Calls Qt's 'QList<int> QXYSeries::selectedPoints() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#selectedPoints

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> QXYSeries::selectedPoints() const
    address = self.uglySide.call('ritual_ZNK9QXYSeries14selectedPointsEv')
    return QList[int]._cuteOwning(address)

  def lightMarker(self) -> QImage:
    """
    Calls Qt's 'const QImage &QXYSeries::lightMarker() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#lightMarker

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  const QImage &QXYSeries::lightMarker() const
    address = self.uglySide.call('ritual_ZNK9QXYSeries11lightMarkerEv')
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  def selectedLightMarker(self) -> QImage:
    """
    Calls Qt's 'const QImage &QXYSeries::selectedLightMarker() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#selectedLightMarker

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  const QImage &QXYSeries::selectedLightMarker() const
    address = self.uglySide.call(
        'ritual_ZNK9QXYSeries19selectedLightMarkerEv',
    )
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  def markerSize(self) -> float:
    """
    Calls Qt's 'qreal QXYSeries::markerSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#markerSize
    """
    #  qreal QXYSeries::markerSize() const
    return self.uglySide.call('ritual_ZNK9QXYSeries10markerSizeEv')

  def bestFitLineVisible(self) -> bool:
    """
    Calls Qt's 'bool QXYSeries::bestFitLineVisible() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#bestFitLineVisible
    """
    #  bool QXYSeries::bestFitLineVisible() const
    return self.uglySide.call('ritual_ZNK9QXYSeries18bestFitLineVisibleEv')

  def bestFitLinePen(self) -> QPen:
    """
    Calls Qt's 'QPen QXYSeries::bestFitLinePen() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#bestFitLinePen

    Returns
    -------

    QPen
      A new cute QPen around the copy Qt gave back. Python owns it.
    """
    #  QPen QXYSeries::bestFitLinePen() const
    address = self.uglySide.call('ritual_ZNK9QXYSeries14bestFitLinePenEv')
    from ..QtGui import QPen
    return QPen._cuteOwning(address)

  def bestFitLineColor(self) -> QColor:
    """
    Calls Qt's 'QColor QXYSeries::bestFitLineColor() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#bestFitLineColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QXYSeries::bestFitLineColor() const
    address = self.uglySide.call('ritual_ZNK9QXYSeries16bestFitLineColorEv')
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  @overload(int)
  def pointConfiguration(
      self,
      index: int,
  ) -> QHash[PointConfiguration, QVariant]:
    """
    Calls Qt's 'QHash<PointConfiguration, QVariant>
    QXYSeries::pointConfiguration(const int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#pointConfiguration

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QHash[PointConfiguration, QVariant]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QHash<PointConfiguration, QVariant>
    #      QXYSeries::pointConfiguration(const int index) const
    address = self.uglySide.call(
        'ritual_ZNK9QXYSeries18pointConfigurationEi', index,
    )
    from ..QtCore import QVariant
    return QHash[QXYSeries.PointConfiguration, QVariant]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QPen)
  def setPen(self, pen: QPen) -> None:
    """
    Calls Qt's 'void QXYSeries::setPen(const QPen &pen)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#setPen

    Parameters
    ----------

    pen : QPen
      Passed on as a value: Qt reads the C++ QPen, which stays Python's own.
    """
    #  void QXYSeries::setPen(const QPen &pen)
    ritual = 'ritual_ZN9QXYSeries6setPenERK4QPen'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QXYSeries6setPenERK4QPen'
    self.uglySide.call(ritual, self._valueOf(pen))

  @overload(QBrush)
  def setBrush(self, brush: QBrush) -> None:
    """
    Calls Qt's 'void QXYSeries::setBrush(const QBrush &brush)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#setBrush

    Parameters
    ----------

    brush : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.
    """
    #  void QXYSeries::setBrush(const QBrush &brush)
    ritual = 'ritual_ZN9QXYSeries8setBrushERK6QBrush'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QXYSeries8setBrushERK6QBrush'
    self.uglySide.call(ritual, self._valueOf(brush))

  @overload(QColor)
  def setColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QXYSeries::setColor(const QColor &color)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#setColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QXYSeries::setColor(const QColor &color)
    ritual = 'ritual_ZN9QXYSeries8setColorERK6QColor'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QXYSeries8setColorERK6QColor'
    self.uglySide.call(ritual, self._valueOf(color))

  @overload(QColor)
  def setSelectedColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QXYSeries::setSelectedColor(const QColor &color)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#setSelectedColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QXYSeries::setSelectedColor(const QColor &color)
    self.uglySide.call(
        'ritual_ZN9QXYSeries16setSelectedColorERK6QColor',
        self._valueOf(color),
    )

  @overload()
  @overload(bool)
  def setPointsVisible(self, visible: bool = True) -> None:
    """
    Calls Qt's 'void QXYSeries::setPointsVisible(bool visible)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#setPointsVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QXYSeries::setPointsVisible(bool visible)
    self.uglySide.call('ritual_ZN9QXYSeries16setPointsVisibleEb', visible)

  @overload(str)
  def setPointLabelsFormat(self, format: str) -> None:
    """
    Calls Qt's 'void QXYSeries::setPointLabelsFormat(const QString &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#setPointLabelsFormat

    Parameters
    ----------

    format : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QXYSeries::setPointLabelsFormat(const QString &format)
    self.uglySide.call(
        'ritual_ZN9QXYSeries20setPointLabelsFormatERK7QString', format,
    )

  @overload()
  @overload(bool)
  def setPointLabelsVisible(self, visible: bool = True) -> None:
    """
    Calls Qt's 'void QXYSeries::setPointLabelsVisible(bool visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#setPointLabelsVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QXYSeries::setPointLabelsVisible(bool visible)
    self.uglySide.call(
        'ritual_ZN9QXYSeries21setPointLabelsVisibleEb', visible,
    )

  @overload(QFont)
  def setPointLabelsFont(self, font: QFont) -> None:
    """
    Calls Qt's 'void QXYSeries::setPointLabelsFont(const QFont &font)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#setPointLabelsFont

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QXYSeries::setPointLabelsFont(const QFont &font)
    self.uglySide.call(
        'ritual_ZN9QXYSeries18setPointLabelsFontERK5QFont',
        self._valueOf(font),
    )

  @overload(QColor)
  def setPointLabelsColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QXYSeries::setPointLabelsColor(const QColor &color)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#setPointLabelsColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QXYSeries::setPointLabelsColor(const QColor &color)
    self.uglySide.call(
        'ritual_ZN9QXYSeries19setPointLabelsColorERK6QColor',
        self._valueOf(color),
    )

  @overload()
  @overload(bool)
  def setPointLabelsClipping(self, enabled: bool = True) -> None:
    """
    Calls Qt's 'void QXYSeries::setPointLabelsClipping(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#setPointLabelsClipping

    Parameters
    ----------

    enabled : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QXYSeries::setPointLabelsClipping(bool enabled)
    self.uglySide.call(
        'ritual_ZN9QXYSeries22setPointLabelsClippingEb', enabled,
    )

  @overload(int, bool)
  def setPointSelected(self, index: int, selected: bool) -> None:
    """
    Calls Qt's 'void QXYSeries::setPointSelected(int index, bool selected)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#setPointSelected

    Parameters
    ----------

    index : int
      Passed on as it is.

    selected : bool
      Passed on as it is.
    """
    #  void QXYSeries::setPointSelected(int index, bool selected)
    self.uglySide.call(
        'ritual_ZN9QXYSeries16setPointSelectedEib', index, selected,
    )

  @overload(QImage)
  def setLightMarker(self, lightMarker: QImage) -> None:
    """
    Calls Qt's 'void QXYSeries::setLightMarker(const QImage &lightMarker)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#setLightMarker

    Parameters
    ----------

    lightMarker : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  void QXYSeries::setLightMarker(const QImage &lightMarker)
    self.uglySide.call(
        'ritual_ZN9QXYSeries14setLightMarkerERK6QImage',
        self._valueOf(lightMarker),
    )

  @overload(QImage)
  def setSelectedLightMarker(self, selectedLightMarker: QImage) -> None:
    """
    Calls Qt's 'void QXYSeries::setSelectedLightMarker(const QImage
    &selectedLightMarker)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#setSelectedLightMarker

    Parameters
    ----------

    selectedLightMarker : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  void QXYSeries::setSelectedLightMarker(const QImage
    #      &selectedLightMarker)
    self.uglySide.call(
        'ritual_ZN9QXYSeries22setSelectedLightMarkerERK6QImage',
        self._valueOf(selectedLightMarker),
    )

  @overload(float)
  def setMarkerSize(self, size: float) -> None:
    """
    Calls Qt's 'void QXYSeries::setMarkerSize(qreal size)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#setMarkerSize

    Parameters
    ----------

    size : float
      Passed on as it is.
    """
    #  void QXYSeries::setMarkerSize(qreal size)
    self.uglySide.call('ritual_ZN9QXYSeries13setMarkerSizeEd', size)

  @overload()
  @overload(bool)
  def setBestFitLineVisible(self, visible: bool = True) -> None:
    """
    Calls Qt's 'void QXYSeries::setBestFitLineVisible(bool visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#setBestFitLineVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QXYSeries::setBestFitLineVisible(bool visible)
    self.uglySide.call(
        'ritual_ZN9QXYSeries21setBestFitLineVisibleEb', visible,
    )

  @overload(QPen)
  def setBestFitLinePen(self, pen: QPen) -> None:
    """
    Calls Qt's 'void QXYSeries::setBestFitLinePen(const QPen &pen)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#setBestFitLinePen

    Parameters
    ----------

    pen : QPen
      Passed on as a value: Qt reads the C++ QPen, which stays Python's own.
    """
    #  void QXYSeries::setBestFitLinePen(const QPen &pen)
    self.uglySide.call(
        'ritual_ZN9QXYSeries17setBestFitLinePenERK4QPen', self._valueOf(pen),
    )

  @overload(QColor)
  def setBestFitLineColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QXYSeries::setBestFitLineColor(const QColor &color)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#setBestFitLineColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QXYSeries::setBestFitLineColor(const QColor &color)
    self.uglySide.call(
        'ritual_ZN9QXYSeries19setBestFitLineColorERK6QColor',
        self._valueOf(color),
    )

  @overload(int, QHash[PointConfiguration, QVariant])
  def setPointConfiguration(
      self,
      index: int,
      configuration: QHash[PointConfiguration, QVariant],
  ) -> None:
    """
    Calls Qt's 'void QXYSeries::setPointConfiguration(const int index, const
    QHash<PointConfiguration, QVariant> &configuration)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#setPointConfiguration

    Parameters
    ----------

    index : int
      Passed on as it is.

    configuration : QHash[PointConfiguration, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  void QXYSeries::setPointConfiguration(const int index, const
    #      QHash<PointConfiguration, QVariant> &configuration)
    self.uglySide.call(
        'ritual_ZN9QXYSeries21setPointConfigurationEiRK5QHashINS_18PointCon'
        'figurationE8QVariantE',
        index, self._valueOf(configuration),
    )

  @overload(int, PointConfiguration, QVariant)
  def setPointConfiguration(
      self,
      index: int,
      key: PointConfiguration,
      value: QVariant,
  ) -> None:
    """
    Calls Qt's 'void QXYSeries::setPointConfiguration(const int index, const
    PointConfiguration key, const QVariant &value)':
    'series.setPointConfiguration(0, QXYSeries.PointConfiguration.Color,
    QColor("red"))'. Written by hand.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#setPointConfiguration-1

    Parameters
    ----------

    index : int
      The place of the point in the series.

    key : PointConfiguration
      Passed on as its number.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QXYSeries::setPointConfiguration(const int index, const
    #      PointConfiguration key, const QVariant &value)
    held = self._memoryOf([key.value], ctypes.c_int)
    self.uglySide.call(
        'ritual_ZN9QXYSeries21setPointConfigurationEiNS_18PointConfiguratio'
        'nERK8QVariant',
        index, held[0], self._valueOf(value),
    )

  @staticmethod
  def _cutePointsConfigurationHash(configurationClass: type) -> type:
    """
    Gives the specialization 'QHash[int, QHash[QXYSeries.PointConfiguration,
    QVariant]]', Qt's 'QXYSeries::PointsConfigurationHash', completing it
    on its 8 rituals, written by hand on 2026-12-07 at the end of the
    ritual file of QXYSeries. Written by hand on 2026-12-07: MapExpert
    writes no map whose values are maps, so ClassGenerator writes no line
    completing this one, and a class run drops a line written by hand
    outside a function. The form of 'pointsConfigurationChanged' names the
    map while the class body runs, so the body calls this on the line of
    its '@overload', with the enum PointConfiguration as the body has it;
    a class run keeps both, this one first, after the banner 'Python
    API'. Completing it again changes nothing.
    """
    rituals = {
        role: 'ritual_map_%s_QHash_int_QHash_QXYSeries__PointConfigura'
              'tion_QVariant' % role
        for role in ('make', 'put', 'size', 'key', 'value', 'has', 'get',
                     'drop')}
    return QHash.createSpecialization(
        int, QHash[configurationClass, QVariant], 'value', **rituals)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QPointF)
  def __lshift__(self, point: QPointF) -> Optional[QXYSeries]:
    """
    Calls Qt's 'QXYSeries &QXYSeries::operator<<(const QPointF &point)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#operator<<

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    Optional[QXYSeries]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QXYSeries &QXYSeries::operator<<(const QPointF &point)
    address = self.uglySide.call(
        'ritual_ZN9QXYSerieslsERK7QPointF', self._valueOf(point),
    )
    return QXYSeries._cuteAt(address)

  @overload(QList[QPointF])
  def __lshift__(self, points: QList[QPointF]) -> Optional[QXYSeries]:
    """
    Calls Qt's 'QXYSeries &QXYSeries::operator<<(const QList<QPointF>
    &points)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#operator<<

    Parameters
    ----------

    points : QList[QPointF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[QXYSeries]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QXYSeries &QXYSeries::operator<<(const QList<QPointF> &points)
    address = self.uglySide.call(
        'ritual_ZN9QXYSerieslsERK5QListI7QPointFE', self._valueOf(points),
    )
    return QXYSeries._cuteAt(address)

  @overload.fallback
  def __lshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  @overload(float, float)
  def append(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QXYSeries::append(qreal x, qreal y)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#append

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QXYSeries::append(qreal x, qreal y)
    self.uglySide.call('ritual_ZN9QXYSeries6appendEdd', x, y)

  @overload(QPointF)
  def append(self, point: QPointF) -> None:
    """
    Calls Qt's 'void QXYSeries::append(const QPointF &point)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#append

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QXYSeries::append(const QPointF &point)
    self.uglySide.call(
        'ritual_ZN9QXYSeries6appendERK7QPointF', self._valueOf(point),
    )

  @overload(QList[QPointF])
  def append(self, points: QList[QPointF]) -> None:
    """
    Calls Qt's 'void QXYSeries::append(const QList<QPointF> &points)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#append

    Parameters
    ----------

    points : QList[QPointF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QXYSeries::append(const QList<QPointF> &points)
    self.uglySide.call(
        'ritual_ZN9QXYSeries6appendERK5QListI7QPointFE',
        self._valueOf(points),
    )

  @overload(float, float, float, float)
  def replace(
      self,
      oldX: float,
      oldY: float,
      newX: float,
      newY: float,
  ) -> None:
    """
    Calls Qt's 'void QXYSeries::replace(qreal oldX, qreal oldY, qreal newX,
    qreal newY)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#replace

    Parameters
    ----------

    oldX : float
      Passed on as it is.

    oldY : float
      Passed on as it is.

    newX : float
      Passed on as it is.

    newY : float
      Passed on as it is.
    """
    #  void QXYSeries::replace(qreal oldX, qreal oldY, qreal newX, qreal
    #      newY)
    self.uglySide.call(
        'ritual_ZN9QXYSeries7replaceEdddd', oldX, oldY, newX, newY,
    )

  @overload(QPointF, QPointF)
  def replace(self, oldPoint: QPointF, newPoint: QPointF) -> None:
    """
    Calls Qt's 'void QXYSeries::replace(const QPointF &oldPoint, const
    QPointF &newPoint)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#replace

    Parameters
    ----------

    oldPoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    newPoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QXYSeries::replace(const QPointF &oldPoint, const QPointF
    #      &newPoint)
    self.uglySide.call(
        'ritual_ZN9QXYSeries7replaceERK7QPointFS2_',
        self._valueOf(oldPoint), self._valueOf(newPoint),
    )

  @overload(int, float, float)
  def replace(self, index: int, newX: float, newY: float) -> None:
    """
    Calls Qt's 'void QXYSeries::replace(int index, qreal newX, qreal newY)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#replace

    Parameters
    ----------

    index : int
      Passed on as it is.

    newX : float
      Passed on as it is.

    newY : float
      Passed on as it is.

    Raises
    ------

    IndexError
      There is no such point, where C++ writes memory that is not its own.
    """
    #  void QXYSeries::replace(int index, qreal newX, qreal newY)
    self._placeAt(index, QXYSeries.count(self))
    self.uglySide.call('ritual_ZN9QXYSeries7replaceEidd', index, newX, newY)

  @overload(int, QPointF)
  def replace(self, index: int, newPoint: QPointF) -> None:
    """
    Calls Qt's 'void QXYSeries::replace(int index, const QPointF &newPoint)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#replace

    Parameters
    ----------

    index : int
      Passed on as it is.

    newPoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Raises
    ------

    IndexError
      There is no such point, where C++ writes memory that is not its own.
    """
    #  void QXYSeries::replace(int index, const QPointF &newPoint)
    self._placeAt(index, QXYSeries.count(self))
    self.uglySide.call(
        'ritual_ZN9QXYSeries7replaceEiRK7QPointF',
        index, self._valueOf(newPoint),
    )

  @overload(QList[QPointF])
  def replace(self, points: QList[QPointF]) -> None:
    """
    Calls Qt's 'void QXYSeries::replace(const QList<QPointF> &points)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#replace

    Parameters
    ----------

    points : QList[QPointF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QXYSeries::replace(const QList<QPointF> &points)
    self.uglySide.call(
        'ritual_ZN9QXYSeries7replaceERK5QListI7QPointFE',
        self._valueOf(points),
    )

  @overload(float, float)
  def remove(self, x: float, y: float) -> None:
    """
    Calls Qt's 'void QXYSeries::remove(qreal x, qreal y)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#remove

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QXYSeries::remove(qreal x, qreal y)
    self.uglySide.call('ritual_ZN9QXYSeries6removeEdd', x, y)

  @overload(QPointF)
  def remove(self, point: QPointF) -> None:
    """
    Calls Qt's 'void QXYSeries::remove(const QPointF &point)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#remove

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QXYSeries::remove(const QPointF &point)
    self.uglySide.call(
        'ritual_ZN9QXYSeries6removeERK7QPointF', self._valueOf(point),
    )

  @overload(int)
  def remove(self, index: int) -> None:
    """
    Calls Qt's 'void QXYSeries::remove(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#remove

    Parameters
    ----------

    index : int
      Passed on as it is.

    Raises
    ------

    IndexError
      There is no such point, where C++ reads memory that is not its own.
    """
    #  void QXYSeries::remove(int index)
    self._placeAt(index, QXYSeries.count(self))
    self.uglySide.call('ritual_ZN9QXYSeries6removeEi', index)

  @overload(int, int)
  def removePoints(self, index: int, count: int) -> None:
    """
    Calls Qt's 'void QXYSeries::removePoints(int index, int count)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#removePoints

    Parameters
    ----------

    index : int
      Passed on as it is.

    count : int
      Passed on as it is.

    Raises
    ------

    IndexError
      The points from 'index' on are fewer than 'count', or 'index' is
      below 0: C++ moves memory that is not its own.
    """
    #  void QXYSeries::removePoints(int index, int count)
    if count > 0:
      self._checkPart(index, count, QXYSeries.count(self))
    self.uglySide.call('ritual_ZN9QXYSeries12removePointsEii', index, count)

  @overload(int, QPointF)
  def insert(self, index: int, point: QPointF) -> None:
    """
    Calls Qt's 'void QXYSeries::insert(int index, const QPointF &point)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#insert

    Parameters
    ----------

    index : int
      Passed on as it is.

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QXYSeries::insert(int index, const QPointF &point)
    self.uglySide.call(
        'ritual_ZN9QXYSeries6insertEiRK7QPointF',
        index, self._valueOf(point),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QXYSeries::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#clear
    """
    #  void QXYSeries::clear()
    self.uglySide.call('ritual_ZN9QXYSeries5clearEv')

  @overload(int)
  def isPointSelected(self, index: int) -> bool:
    """
    Calls Qt's 'bool QXYSeries::isPointSelected(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#isPointSelected

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  bool QXYSeries::isPointSelected(int index)
    return self.uglySide.call(
        'ritual_ZN9QXYSeries15isPointSelectedEi', index,
    )

  @overload(int)
  def selectPoint(self, index: int) -> None:
    """
    Calls Qt's 'void QXYSeries::selectPoint(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#selectPoint

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QXYSeries::selectPoint(int index)
    self.uglySide.call('ritual_ZN9QXYSeries11selectPointEi', index)

  @overload(int)
  def deselectPoint(self, index: int) -> None:
    """
    Calls Qt's 'void QXYSeries::deselectPoint(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#deselectPoint

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QXYSeries::deselectPoint(int index)
    self.uglySide.call('ritual_ZN9QXYSeries13deselectPointEi', index)

  def selectAllPoints(self) -> None:
    """
    Calls Qt's 'void QXYSeries::selectAllPoints()'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#selectAllPoints
    """
    #  void QXYSeries::selectAllPoints()
    self.uglySide.call('ritual_ZN9QXYSeries15selectAllPointsEv')

  def deselectAllPoints(self) -> None:
    """
    Calls Qt's 'void QXYSeries::deselectAllPoints()'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#deselectAllPoints
    """
    #  void QXYSeries::deselectAllPoints()
    self.uglySide.call('ritual_ZN9QXYSeries17deselectAllPointsEv')

  @overload(QList[int])
  def selectPoints(self, indexes: QList[int]) -> None:
    """
    Calls Qt's 'void QXYSeries::selectPoints(const QList<int> &indexes)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#selectPoints

    Parameters
    ----------

    indexes : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QXYSeries::selectPoints(const QList<int> &indexes)
    self.uglySide.call(
        'ritual_ZN9QXYSeries12selectPointsERK5QListIiE',
        self._valueOf(indexes),
    )

  @overload(QList[int])
  def deselectPoints(self, indexes: QList[int]) -> None:
    """
    Calls Qt's 'void QXYSeries::deselectPoints(const QList<int> &indexes)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#deselectPoints

    Parameters
    ----------

    indexes : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QXYSeries::deselectPoints(const QList<int> &indexes)
    self.uglySide.call(
        'ritual_ZN9QXYSeries14deselectPointsERK5QListIiE',
        self._valueOf(indexes),
    )

  @overload(QList[int])
  def toggleSelection(self, indexes: QList[int]) -> None:
    """
    Calls Qt's 'void QXYSeries::toggleSelection(const QList<int> &indexes)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#toggleSelection

    Parameters
    ----------

    indexes : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QXYSeries::toggleSelection(const QList<int> &indexes)
    self.uglySide.call(
        'ritual_ZN9QXYSeries15toggleSelectionERK5QListIiE',
        self._valueOf(indexes),
    )

  @overload(int)
  def clearPointConfiguration(self, index: int) -> None:
    """
    Calls Qt's 'void QXYSeries::clearPointConfiguration(const int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#clearPointConfiguration

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QXYSeries::clearPointConfiguration(const int index)
    self.uglySide.call(
        'ritual_ZN9QXYSeries23clearPointConfigurationEi', index,
    )

  @overload(int, PointConfiguration)
  def clearPointConfiguration(
      self,
      index: int,
      key: PointConfiguration,
  ) -> None:
    """
    Calls Qt's 'void QXYSeries::clearPointConfiguration(const int index,
    const PointConfiguration key)'. Written by hand.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#clearPointConfiguration-1

    Parameters
    ----------

    index : int
      The place of the point in the series.

    key : PointConfiguration
      Passed on as its number.
    """
    #  void QXYSeries::clearPointConfiguration(const int index, const
    #      PointConfiguration key)
    held = self._memoryOf([key.value], ctypes.c_int)
    self.uglySide.call(
        'ritual_ZN9QXYSeries23clearPointConfigurationEiNS_18PointConfigurat'
        'ionE',
        index, held[0],
    )

  @overload()
  def clearPointsConfiguration(self) -> None:
    """
    Calls Qt's 'void QXYSeries::clearPointsConfiguration()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#clearPointsConfiguration
    """
    #  void QXYSeries::clearPointsConfiguration()
    self.uglySide.call('ritual_ZN9QXYSeries24clearPointsConfigurationEv')

  @overload(PointConfiguration)
  def clearPointsConfiguration(self, key: PointConfiguration) -> None:
    """
    Calls Qt's 'void QXYSeries::clearPointsConfiguration(const
    PointConfiguration key)': takes one setting off every point. Written by
    hand.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#clearPointsConfiguration-1

    Parameters
    ----------

    key : PointConfiguration
      Passed on as its number.
    """
    #  void QXYSeries::clearPointsConfiguration(const PointConfiguration key)
    held = self._memoryOf([key.value], ctypes.c_int)
    self.uglySide.call(
        'ritual_ZN9QXYSeries24clearPointsConfigurationENS_18PointConfigurat'
        'ionE',
        held[0],
    )

  @overload(QList[float], float, float)
  def sizeBy(
      self,
      sourceData: QList[float],
      minSize: float,
      maxSize: float,
  ) -> None:
    """
    Calls Qt's 'void QXYSeries::sizeBy(const QList<qreal> &sourceData, const
    qreal minSize, const qreal maxSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#sizeBy

    Parameters
    ----------

    sourceData : QList[float]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    minSize : float
      Passed on as it is.

    maxSize : float
      Passed on as it is.
    """
    #  void QXYSeries::sizeBy(const QList<qreal> &sourceData, const qreal
    #      minSize, const qreal maxSize)
    self.uglySide.call(
        'ritual_ZN9QXYSeries6sizeByERK5QListIdEdd',
        self._valueOf(sourceData), minSize, maxSize,
    )

  @overload(QList[float])
  @overload(QList[float], QLinearGradient)
  def colorBy(
      self,
      sourceData: QList[float],
      gradient: Optional[QLinearGradient] = None,
  ) -> None:
    """
    Calls Qt's 'void QXYSeries::colorBy(const QList<qreal> &sourceData, const
    QLinearGradient &gradient)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#colorBy

    Parameters
    ----------

    sourceData : QList[float]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    gradient : Optional[QLinearGradient]
      Passed on as a value: Qt reads the C++ QLinearGradient, which stays
      Python's own. May be left out, as in Qt: a new 'QLinearGradient()' is
      then passed on.
    """
    #  void QXYSeries::colorBy(const QList<qreal> &sourceData, const
    #      QLinearGradient &gradient)
    if gradient is None:
      from ..QtGui import QLinearGradient
      gradient = QLinearGradient()
    self.uglySide.call(
        'ritual_ZN9QXYSeries7colorByERK5QListIdERK15QLinearGradient',
        self._valueOf(sourceData), self._valueOf(gradient),
    )

  @overload(QPointF)
  def clicked(self, point: QPointF) -> None:
    """
    Calls Qt's 'void QXYSeries::clicked(const QPointF &point)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#clicked

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QXYSeries::clicked(const QPointF &point)
    self.uglySide.call(
        'ritual_ZN9QXYSeries7clickedERK7QPointF', self._valueOf(point),
    )

  @overload(QPointF, bool)
  def hovered(self, point: QPointF, state: bool) -> None:
    """
    Calls Qt's 'void QXYSeries::hovered(const QPointF &point, bool state)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#hovered

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    state : bool
      Passed on as it is.
    """
    #  void QXYSeries::hovered(const QPointF &point, bool state)
    self.uglySide.call(
        'ritual_ZN9QXYSeries7hoveredERK7QPointFb',
        self._valueOf(point), state,
    )

  @overload(QPointF)
  def pressed(self, point: QPointF) -> None:
    """
    Calls Qt's 'void QXYSeries::pressed(const QPointF &point)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#pressed

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QXYSeries::pressed(const QPointF &point)
    self.uglySide.call(
        'ritual_ZN9QXYSeries7pressedERK7QPointF', self._valueOf(point),
    )

  @overload(QPointF)
  def released(self, point: QPointF) -> None:
    """
    Calls Qt's 'void QXYSeries::released(const QPointF &point)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#released

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QXYSeries::released(const QPointF &point)
    self.uglySide.call(
        'ritual_ZN9QXYSeries8releasedERK7QPointF', self._valueOf(point),
    )

  @overload(QPointF)
  def doubleClicked(self, point: QPointF) -> None:
    """
    Calls Qt's 'void QXYSeries::doubleClicked(const QPointF &point)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#doubleClicked

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QXYSeries::doubleClicked(const QPointF &point)
    self.uglySide.call(
        'ritual_ZN9QXYSeries13doubleClickedERK7QPointF',
        self._valueOf(point),
    )

  @overload(int)
  def pointReplaced(self, index: int) -> None:
    """
    Calls Qt's 'void QXYSeries::pointReplaced(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#pointReplaced

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QXYSeries::pointReplaced(int index)
    self.uglySide.call('ritual_ZN9QXYSeries13pointReplacedEi', index)

  @overload(int)
  def pointRemoved(self, index: int) -> None:
    """
    Calls Qt's 'void QXYSeries::pointRemoved(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#pointRemoved

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QXYSeries::pointRemoved(int index)
    self.uglySide.call('ritual_ZN9QXYSeries12pointRemovedEi', index)

  @overload(int)
  def pointAdded(self, index: int) -> None:
    """
    Calls Qt's 'void QXYSeries::pointAdded(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#pointAdded

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QXYSeries::pointAdded(int index)
    self.uglySide.call('ritual_ZN9QXYSeries10pointAddedEi', index)

  @overload(QColor)
  def colorChanged(self, color: QColor) -> None:
    """
    Calls Qt's 'void QXYSeries::colorChanged(QColor color)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#colorChanged

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QXYSeries::colorChanged(QColor color)
    self.uglySide.call(
        'ritual_ZN9QXYSeries12colorChangedE6QColor', self._valueOf(color),
    )

  @overload(QColor)
  def selectedColorChanged(self, color: QColor) -> None:
    """
    Calls Qt's 'void QXYSeries::selectedColorChanged(const QColor &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#selectedColorChanged

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QXYSeries::selectedColorChanged(const QColor &color)
    self.uglySide.call(
        'ritual_ZN9QXYSeries20selectedColorChangedERK6QColor',
        self._valueOf(color),
    )

  def pointsReplaced(self) -> None:
    """
    Calls Qt's 'void QXYSeries::pointsReplaced()'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#pointsReplaced
    """
    #  void QXYSeries::pointsReplaced()
    self.uglySide.call('ritual_ZN9QXYSeries14pointsReplacedEv')

  @overload(str)
  def pointLabelsFormatChanged(self, format: str) -> None:
    """
    Calls Qt's 'void QXYSeries::pointLabelsFormatChanged(const QString
    &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#pointLabelsFormatChanged

    Parameters
    ----------

    format : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QXYSeries::pointLabelsFormatChanged(const QString &format)
    self.uglySide.call(
        'ritual_ZN9QXYSeries24pointLabelsFormatChangedERK7QString', format,
    )

  @overload(bool)
  def pointLabelsVisibilityChanged(self, visible: bool) -> None:
    """
    Calls Qt's 'void QXYSeries::pointLabelsVisibilityChanged(bool visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#pointLabelsVisibilityChanged

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QXYSeries::pointLabelsVisibilityChanged(bool visible)
    self.uglySide.call(
        'ritual_ZN9QXYSeries28pointLabelsVisibilityChangedEb', visible,
    )

  @overload(QFont)
  def pointLabelsFontChanged(self, font: QFont) -> None:
    """
    Calls Qt's 'void QXYSeries::pointLabelsFontChanged(const QFont &font)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#pointLabelsFontChanged

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QXYSeries::pointLabelsFontChanged(const QFont &font)
    self.uglySide.call(
        'ritual_ZN9QXYSeries22pointLabelsFontChangedERK5QFont',
        self._valueOf(font),
    )

  @overload(QColor)
  def pointLabelsColorChanged(self, color: QColor) -> None:
    """
    Calls Qt's 'void QXYSeries::pointLabelsColorChanged(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#pointLabelsColorChanged

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QXYSeries::pointLabelsColorChanged(const QColor &color)
    self.uglySide.call(
        'ritual_ZN9QXYSeries23pointLabelsColorChangedERK6QColor',
        self._valueOf(color),
    )

  @overload(bool)
  def pointLabelsClippingChanged(self, clipping: bool) -> None:
    """
    Calls Qt's 'void QXYSeries::pointLabelsClippingChanged(bool clipping)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#pointLabelsClippingChanged

    Parameters
    ----------

    clipping : bool
      Passed on as it is.
    """
    #  void QXYSeries::pointLabelsClippingChanged(bool clipping)
    self.uglySide.call(
        'ritual_ZN9QXYSeries26pointLabelsClippingChangedEb', clipping,
    )

  @overload(int, int)
  def pointsRemoved(self, index: int, count: int) -> None:
    """
    Calls Qt's 'void QXYSeries::pointsRemoved(int index, int count)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#pointsRemoved

    Parameters
    ----------

    index : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QXYSeries::pointsRemoved(int index, int count)
    self.uglySide.call('ritual_ZN9QXYSeries13pointsRemovedEii', index, count)

  @overload(QPen)
  def penChanged(self, pen: QPen) -> None:
    """
    Calls Qt's 'void QXYSeries::penChanged(const QPen &pen)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#penChanged

    Parameters
    ----------

    pen : QPen
      Passed on as a value: Qt reads the C++ QPen, which stays Python's own.
    """
    #  void QXYSeries::penChanged(const QPen &pen)
    self.uglySide.call(
        'ritual_ZN9QXYSeries10penChangedERK4QPen', self._valueOf(pen),
    )

  def selectedPointsChanged(self) -> None:
    """
    Calls Qt's 'void QXYSeries::selectedPointsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#selectedPointsChanged
    """
    #  void QXYSeries::selectedPointsChanged()
    self.uglySide.call('ritual_ZN9QXYSeries21selectedPointsChangedEv')

  @overload(QImage)
  def lightMarkerChanged(self, lightMarker: QImage) -> None:
    """
    Calls Qt's 'void QXYSeries::lightMarkerChanged(const QImage
    &lightMarker)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#lightMarkerChanged

    Parameters
    ----------

    lightMarker : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  void QXYSeries::lightMarkerChanged(const QImage &lightMarker)
    self.uglySide.call(
        'ritual_ZN9QXYSeries18lightMarkerChangedERK6QImage',
        self._valueOf(lightMarker),
    )

  @overload(QImage)
  def selectedLightMarkerChanged(self, selectedLightMarker: QImage) -> None:
    """
    Calls Qt's 'void QXYSeries::selectedLightMarkerChanged(const QImage
    &selectedLightMarker)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#selectedLightMarkerChanged

    Parameters
    ----------

    selectedLightMarker : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  void QXYSeries::selectedLightMarkerChanged(const QImage
    #      &selectedLightMarker)
    self.uglySide.call(
        'ritual_ZN9QXYSeries26selectedLightMarkerChangedERK6QImage',
        self._valueOf(selectedLightMarker),
    )

  @overload(bool)
  def bestFitLineVisibilityChanged(self, visible: bool) -> None:
    """
    Calls Qt's 'void QXYSeries::bestFitLineVisibilityChanged(bool visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#bestFitLineVisibilityChanged

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QXYSeries::bestFitLineVisibilityChanged(bool visible)
    self.uglySide.call(
        'ritual_ZN9QXYSeries28bestFitLineVisibilityChangedEb', visible,
    )

  @overload(QPen)
  def bestFitLinePenChanged(self, pen: QPen) -> None:
    """
    Calls Qt's 'void QXYSeries::bestFitLinePenChanged(const QPen &pen)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#bestFitLinePenChanged

    Parameters
    ----------

    pen : QPen
      Passed on as a value: Qt reads the C++ QPen, which stays Python's own.
    """
    #  void QXYSeries::bestFitLinePenChanged(const QPen &pen)
    self.uglySide.call(
        'ritual_ZN9QXYSeries21bestFitLinePenChangedERK4QPen',
        self._valueOf(pen),
    )

  @overload(QColor)
  def bestFitLineColorChanged(self, color: QColor) -> None:
    """
    Calls Qt's 'void QXYSeries::bestFitLineColorChanged(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#bestFitLineColorChanged

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QXYSeries::bestFitLineColorChanged(const QColor &color)
    self.uglySide.call(
        'ritual_ZN9QXYSeries23bestFitLineColorChangedERK6QColor',
        self._valueOf(color),
    )

  @overload(float)
  def markerSizeChanged(self, size: float) -> None:
    """
    Calls Qt's 'void QXYSeries::markerSizeChanged(qreal size)'.

    Qt's own words: https://doc.qt.io/qt-6/qxyseries.html#markerSizeChanged

    Parameters
    ----------

    size : float
      Passed on as it is.
    """
    #  void QXYSeries::markerSizeChanged(qreal size)
    self.uglySide.call('ritual_ZN9QXYSeries17markerSizeChangedEd', size)

  def bestFitLineEquation(self) -> tuple:
    """
    Gives the line that fits the points of the series best, as Qt's
    'QPair<qreal, qreal> QXYSeries::bestFitLineEquation(bool &ok) const':
    the pair Qt gives, the numbers 'a' and 'b' of the line 'y = a * x +
    b', as a tuple, and after it the bool Qt writes into 'ok', which C++
    hands in only as a place for Qt to write: '(a, b), ok =
    series.bestFitLineEquation()'. Written by hand, on two rituals
    RitualGenerator writes: the one of the function, which gives the
    pair as a new C++ QPair, and the one that removes that QPair once
    its two numbers are read.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#bestFitLineEquation

    Returns
    -------

    tuple
      '((a, b), ok)', 'a' and 'b' floats and 'ok' a bool. Where the
      series has fewer than two points, or the divisor of Qt's sums is
      exactly 0, as for points that all have one x, Qt finds no line:
      'ok' is False and the pair is (0.0, 0.0). Where rounding leaves
      that divisor a little off 0, Qt gives what it computes, as in C++.
    """
    import ctypes
    ok = ctypes.c_bool(False)
    #  QPair<qreal, qreal> QXYSeries::bestFitLineEquation(bool &ok) const
    address = self.uglySide.call(
        'ritual_ZNK9QXYSeries19bestFitLineEquationERb',
        ctypes.addressof(ok))
    try:
      #  QPair<qreal, qreal> is a std::pair of two of C's 'double',
      #  'first' and then 'second', with nothing between them.
      pair = (ctypes.c_double * 2).from_address(address)
      first, second = pair[0], pair[1]
    finally:
      Rituals.callFrom(
          'QtCharts', 'ritual_drop_QXYSeries__QPair_qreal_qreal', address)
    return (first, second), ok.value

  def pointsConfiguration(
      self,
  ) -> QHash[int, QHash[PointConfiguration, QVariant]]:
    """
    Calls Qt's 'PointsConfigurationHash QXYSeries::pointsConfiguration()
    const'. Written by hand on 2026-12-07: Qt's 'PointsConfigurationHash'
    is its name for 'QHash<int, QHash<QXYSeries::PointConfiguration,
    QVariant>>', the configuration of each point that has one, by the
    index of the point. Here it is 'QHash[int,
    QHash[QXYSeries.PointConfiguration, QVariant]]', made where
    'pointsConfigurationChanged' is declared, on rituals of the ritual
    file of this class written by hand.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#pointsConfiguration

    Returns
    -------

    QHash[int, QHash[PointConfiguration, QVariant]]
      A new cute map around the copy Qt gave back, from the index of each
      point to its configuration. Python owns it, and each configuration
      it gives is a copy Python owns.
    """
    from ..QtCore import QVariant
    kind = QHash[int, QHash[QXYSeries.PointConfiguration, QVariant]]
    #  PointsConfigurationHash QXYSeries::pointsConfiguration() const
    address = self.uglySide.call(
        'ritual_ZNK9QXYSeries19pointsConfigurationEv')
    return kind._cuteOwning(address)

  @overload(_cutePointsConfigurationHash.__func__(PointConfiguration))
  def pointsConfigurationChanged(
      self,
      configuration: QHash[int, QHash[PointConfiguration, QVariant]],
  ) -> None:
    """
    Calls Qt's 'void QXYSeries::pointsConfigurationChanged(const
    QXYSeries::PointsConfigurationHash &configuration)', the signal Qt
    emits when the configuration of the points changes. Written by hand on
    2026-12-07: Qt's 'PointsConfigurationHash' is 'QHash[int,
    QHash[QXYSeries.PointConfiguration, QVariant]]' here, which the line
    of '@overload' of this signal makes, through
    '_cutePointsConfigurationHash'; a function connected to the signal is
    handed one, a copy Python owns.

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#pointsConfigurationChanged

    Parameters
    ----------

    configuration : QHash[int, QHash[PointConfiguration, QVariant]]
      Passed on as a value: Qt reads the C++ map, which stays Python's
      own. A dict of Python whose every value is already a
      'QHash[QXYSeries.PointConfiguration, QVariant]' is made into one.
    """
    #  void QXYSeries::pointsConfigurationChanged(const
    #      QXYSeries::PointsConfigurationHash &configuration)
    self.uglySide.call(
        'ritual_ZN9QXYSeries26pointsConfigurationChangedERK5QHashIiS0_INS_'
        '18PointConfigurationE8QVariantEE',
        self._valueOf(configuration),
    )

  @overload(dict)
  @overload(QHash)
  def setPointsConfiguration(self, pointsConfiguration: object) -> None:
    """
    Calls Qt's 'void QXYSeries::setPointsConfiguration(const QHash<int,
    QHash<QXYSeries::PointConfiguration, QVariant>> &pointsConfiguration)':
    sets the configuration of each point named, by its index, and clears
    it for every other point. Written by hand on 2026-12-07: the map is
    'QHash[int, QHash[QXYSeries.PointConfiguration, QVariant]]' here,
    made where 'pointsConfigurationChanged' is declared, or a dict of
    Python, as

      series.setPointsConfiguration({
          0: {QXYSeries.PointConfiguration.Color: QVariant(QColor('red'))},
      })

    Qt's own words:
    https://doc.qt.io/qt-6/qxyseries.html#setPointsConfiguration

    Parameters
    ----------

    pointsConfiguration : object
      A 'QHash[int, QHash[QXYSeries.PointConfiguration, QVariant]]',
      passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. Or a dict of Python from the index of each point to its
      configuration, each a 'QHash[QXYSeries.PointConfiguration,
      QVariant]' or a dict of Python from members of
      QXYSeries.PointConfiguration to QVariant, which is made into such a
      map first.

    Raises
    ------

    TypeError
      A key of the dict is no int, or a configuration has a key that is no
      QXYSeries.PointConfiguration or a value that is no QVariant.

    TypeException
      The map is a QHash of another kind. Nothing reaches C++ then.

    OverflowError
      An index of the dict does not fit in C++'s 'int'.
    """
    from worktoy.waitaminute import TypeException
    from ..QtCore import QVariant
    inner = QHash[QXYSeries.PointConfiguration, QVariant]
    kind = QHash[int, inner]
    if isinstance(pointsConfiguration, dict):
      pairs = dict()
      for index, configuration in pointsConfiguration.items():
        if isinstance(index, int) and not isinstance(index, bool) and not (
            -2 ** 31 <= index < 2 ** 31):
          infoSpec = """The index %d of a point does not fit in C++'s
          'int', which Qt takes."""
          raise OverflowError(' '.join((infoSpec % index).split()))
        if isinstance(configuration, (dict, list, tuple)):
          configuration = inner(configuration)
        pairs[index] = configuration
      pointsConfiguration = kind(pairs)
    if not isinstance(pointsConfiguration, kind):
      raise TypeException(
          'pointsConfiguration', pointsConfiguration, kind)
    #  void QXYSeries::setPointsConfiguration(const QHash<int,
    #      QHash<QXYSeries::PointConfiguration, QVariant>>
    #      &pointsConfiguration)
    self.uglySide.call(
        'ritual_ZN9QXYSeries22setPointsConfigurationERK5QHashIiS0_INS_18Poi'
        'ntConfigurationE8QVariantEE',
        self._valueOf(pointsConfiguration),
    )


#  Qt's 'QHash<QXYSeries::PointConfiguration, QVariant>', which
#  'QHash[QXYSeries.PointConfiguration, QVariant]' gives. It is completed
#  here, in the file of the class whose rituals it has.
from ..QtCore import QVariant
QHash.createSpecialization(
    QXYSeries.PointConfiguration, QVariant, 'value',
    keyCrossing='enum',
    make='ritual_map_make_QHash_QXYSeries__PointConfiguration_QVariant',
    put='ritual_map_put_QHash_QXYSeries__PointConfiguration_QVariant',
    size='ritual_map_size_QHash_QXYSeries__PointConfiguration_QVariant',
    key='ritual_map_key_QHash_QXYSeries__PointConfiguration_QVariant',
    value='ritual_map_value_QHash_QXYSeries__PointConfiguration_QVariant',
    has='ritual_map_has_QHash_QXYSeries__PointConfiguration_QVariant',
    get='ritual_map_get_QHash_QXYSeries__PointConfiguration_QVariant',
    drop='ritual_map_drop_QHash_QXYSeries__PointConfiguration_QVariant',
)
