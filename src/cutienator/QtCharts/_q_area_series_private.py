"""
QAreaSeriesPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/qareaseries_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QAreaSeriesPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from . import QAbstractAxis, QAbstractSeriesPrivate, QChart

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEasingCurve, QMetaObject
  from ..QtWidgets import QGraphicsItem
  from . import ChartTheme, QAreaSeries, QLegend, QLegendMarker, QLineSeries
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  ChartTheme = WAIT['ChartTheme']
  QAreaSeries = WAIT['QtCharts:QAreaSeries']
  QEasingCurve = WAIT['QEasingCurve']
  QGraphicsItem = WAIT['QGraphicsItem']
  QLegend = WAIT['QLegend']
  QLineSeries = WAIT['QtCharts:QLineSeries']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAreaSeriesPrivate(QAbstractSeriesPrivate):
  """
  The cute side of Qt's QAreaSeriesPrivate: a plain Python object standing in
  front of one C++ QAreaSeriesPrivate.

  It is built on the cute 'QAbstractSeriesPrivate', as Qt's
  QAreaSeriesPrivate is built on Qt's QAbstractSeriesPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QAreaSeriesPrivate that has a ritual and that Python
  can call so far, 12 names in all: 'metaObject', 'tr', 'initializeDomain',
  'initializeAxes', 'initializeGraphics', 'initializeTheme',
  'initializeAnimations', 'createLegendMarkers', 'defaultAxisType',
  'createDefaultAxis', 'updated', 'q_func'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QAreaSeriesPrivate that
  Python can read are attributes, 10 in all: 'm_brush', 'm_pen',
  'm_upperSeries', 'm_lowerSeries', 'm_pointsVisible', 'm_pointLabelsFormat',
  'm_pointLabelsVisible', 'm_pointLabelsFont', 'm_pointLabelsColor',
  'm_pointLabelsClipping'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAreaSeriesPrivate::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QAreaSeriesPrivate::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'const QAreaSeries *QAreaSeriesPrivate::q_func() const': takes in
    Python what 'QAreaSeries *QAreaSeriesPrivate::q_func()' takes.

  What has no ritual
  ------------------

  2 of the 18 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QAreaSeriesPrivate is created at the first use, not by
    'QAreaSeriesPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAreaSeriesPrivate.
  - Qt tells when it has removed the C++ QAreaSeriesPrivate. Every call on
    the cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString QAreaSeriesPrivate::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qareaseriesprivate.html#tr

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
    #  QString QAreaSeriesPrivate::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN18QAreaSeriesPrivate2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAreaSeriesPrivate'
  #  The signals Qt declares in QAreaSeriesPrivate, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('updated',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAreaSeriesPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_brush = Field()
  m_pen = Field()
  m_upperSeries = Field()
  m_lowerSeries = Field()
  m_pointsVisible = Field()
  m_pointLabelsFormat = Field()
  m_pointLabelsVisible = Field()
  m_pointLabelsFont = Field()
  m_pointLabelsColor = Field()
  m_pointLabelsClipping = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_brush.GET
  def _getM_brush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QAreaSeriesPrivate::m_brush' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QAreaSeriesPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QBrush QAreaSeriesPrivate::m_brush
    address = self.uglySide.call('ritual_get_18QAreaSeriesPrivate7m_brush')
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @m_pen.GET
  def _getM_pen(self) -> QPen:
    """
    Reads Qt's data member 'QPen QAreaSeriesPrivate::m_pen' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QAreaSeriesPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPen QAreaSeriesPrivate::m_pen
    address = self.uglySide.call('ritual_get_18QAreaSeriesPrivate5m_pen')
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_upperSeries.GET
  def _getM_upperSeries(self) -> Optional[QLineSeries]:
    """
    Reads Qt's data member 'QLineSeries * QAreaSeriesPrivate::m_upperSeries'.
    """
    #  reads the data member QLineSeries * QAreaSeriesPrivate::m_upperSeries
    address = self.uglySide.call(
        'ritual_get_18QAreaSeriesPrivate13m_upperSeries',
    )
    from . import QLineSeries
    return QLineSeries._cuteAt(address)

  @m_lowerSeries.GET
  def _getM_lowerSeries(self) -> Optional[QLineSeries]:
    """
    Reads Qt's data member 'QLineSeries * QAreaSeriesPrivate::m_lowerSeries'.
    """
    #  reads the data member QLineSeries * QAreaSeriesPrivate::m_lowerSeries
    address = self.uglySide.call(
        'ritual_get_18QAreaSeriesPrivate13m_lowerSeries',
    )
    from . import QLineSeries
    return QLineSeries._cuteAt(address)

  @m_pointsVisible.GET
  def _getM_pointsVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QAreaSeriesPrivate::m_pointsVisible'.
    """
    #  reads the data member bool QAreaSeriesPrivate::m_pointsVisible
    return self.uglySide.call(
        'ritual_get_18QAreaSeriesPrivate15m_pointsVisible',
    )

  @m_pointLabelsFormat.GET
  def _getM_pointLabelsFormat(self) -> str:
    """
    Reads Qt's data member 'QString QAreaSeriesPrivate::m_pointLabelsFormat'.
    """
    #  reads the data member QString QAreaSeriesPrivate::m_pointLabelsFormat
    return self.uglySide.call(
        'ritual_get_18QAreaSeriesPrivate19m_pointLabelsFormat',
    )

  @m_pointLabelsVisible.GET
  def _getM_pointLabelsVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QAreaSeriesPrivate::m_pointLabelsVisible'.
    """
    #  reads the data member bool QAreaSeriesPrivate::m_pointLabelsVisible
    return self.uglySide.call(
        'ritual_get_18QAreaSeriesPrivate20m_pointLabelsVisible',
    )

  @m_pointLabelsFont.GET
  def _getM_pointLabelsFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QAreaSeriesPrivate::m_pointLabelsFont' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAreaSeriesPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QFont QAreaSeriesPrivate::m_pointLabelsFont
    address = self.uglySide.call(
        'ritual_get_18QAreaSeriesPrivate17m_pointLabelsFont',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_pointLabelsColor.GET
  def _getM_pointLabelsColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QAreaSeriesPrivate::m_pointLabelsColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAreaSeriesPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QAreaSeriesPrivate::m_pointLabelsColor
    address = self.uglySide.call(
        'ritual_get_18QAreaSeriesPrivate18m_pointLabelsColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_pointLabelsClipping.GET
  def _getM_pointLabelsClipping(self) -> bool:
    """
    Reads Qt's data member 'bool QAreaSeriesPrivate::m_pointLabelsClipping'.
    """
    #  reads the data member bool QAreaSeriesPrivate::m_pointLabelsClipping
    return self.uglySide.call(
        'ritual_get_18QAreaSeriesPrivate21m_pointLabelsClipping',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QAreaSeriesPrivate::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qareaseriesprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAreaSeriesPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18QAreaSeriesPrivate10metaObjectEv',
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
    QAreaSeriesPrivate::defaultAxisType(Qt::Orientation orientation) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qareaseriesprivate.html#defaultAxisType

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
    #      QAreaSeriesPrivate::defaultAxisType(Qt::Orientation orientation)
    #      const
    ritual = (
        'ritual_ZNK18QAreaSeriesPrivate15defaultAxisTypeEN2Qt11OrientationE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK18QAreaSeriesPrivate15defaultAxisTypeEN2Qt11Orient'
          'ationE')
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
    *QAreaSeriesPrivate::createDefaultAxis(Qt::Orientation a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qareaseriesprivate.html#createDefaultAxis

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
    #  QAbstractAxis *QAreaSeriesPrivate::createDefaultAxis(Qt::Orientation
    #      a0) const
    ritual = (
        'ritual_ZNK18QAreaSeriesPrivate17createDefaultAxisEN2Qt11Orientatio'
        'nE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK18QAreaSeriesPrivate17createDefaultAxisEN2Qt11Orie'
          'ntationE')
    address = self.uglySide.call(ritual, orientation.value)
    return QAbstractAxis._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_brush.SET
  def _setM_brush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QAreaSeriesPrivate::m_brush'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('m_brush', value, QBrush)
    #  writes the data member QBrush QAreaSeriesPrivate::m_brush
    self.uglySide.call(
        'ritual_set_18QAreaSeriesPrivate7m_brush', self._valueOf(value),
    )

  @m_pen.SET
  def _setM_pen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QAreaSeriesPrivate::m_pen'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_pen', value, QPen)
    #  writes the data member QPen QAreaSeriesPrivate::m_pen
    self.uglySide.call(
        'ritual_set_18QAreaSeriesPrivate5m_pen', self._valueOf(value),
    )

  @m_upperSeries.SET
  def _setM_upperSeries(self, value: QLineSeries) -> None:
    """
    Writes Qt's data member 'QLineSeries *
    QAreaSeriesPrivate::m_upperSeries'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QLineSeries
    if not isinstance(value, (QLineSeries, NoneType)):
      raise TypeException('m_upperSeries', value, QLineSeries, NoneType)
    #  writes the data member QLineSeries * QAreaSeriesPrivate::m_upperSeries
    self.uglySide.call(
        'ritual_set_18QAreaSeriesPrivate13m_upperSeries',
        self._addressOf(value),
    )

  @m_lowerSeries.SET
  def _setM_lowerSeries(self, value: QLineSeries) -> None:
    """
    Writes Qt's data member 'QLineSeries *
    QAreaSeriesPrivate::m_lowerSeries'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QLineSeries
    if not isinstance(value, (QLineSeries, NoneType)):
      raise TypeException('m_lowerSeries', value, QLineSeries, NoneType)
    #  writes the data member QLineSeries * QAreaSeriesPrivate::m_lowerSeries
    self.uglySide.call(
        'ritual_set_18QAreaSeriesPrivate13m_lowerSeries',
        self._addressOf(value),
    )

  @m_pointsVisible.SET
  def _setM_pointsVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAreaSeriesPrivate::m_pointsVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pointsVisible', value, bool)
    #  writes the data member bool QAreaSeriesPrivate::m_pointsVisible
    self.uglySide.call(
        'ritual_set_18QAreaSeriesPrivate15m_pointsVisible', value,
    )

  @m_pointLabelsFormat.SET
  def _setM_pointLabelsFormat(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QAreaSeriesPrivate::m_pointLabelsFormat'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_pointLabelsFormat', value, str)
    #  writes the data member QString QAreaSeriesPrivate::m_pointLabelsFormat
    self.uglySide.call(
        'ritual_set_18QAreaSeriesPrivate19m_pointLabelsFormat', value,
    )

  @m_pointLabelsVisible.SET
  def _setM_pointLabelsVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAreaSeriesPrivate::m_pointLabelsVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pointLabelsVisible', value, bool)
    #  writes the data member bool QAreaSeriesPrivate::m_pointLabelsVisible
    self.uglySide.call(
        'ritual_set_18QAreaSeriesPrivate20m_pointLabelsVisible', value,
    )

  @m_pointLabelsFont.SET
  def _setM_pointLabelsFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QAreaSeriesPrivate::m_pointLabelsFont'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_pointLabelsFont', value, QFont)
    #  writes the data member QFont QAreaSeriesPrivate::m_pointLabelsFont
    self.uglySide.call(
        'ritual_set_18QAreaSeriesPrivate17m_pointLabelsFont',
        self._valueOf(value),
    )

  @m_pointLabelsColor.SET
  def _setM_pointLabelsColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QAreaSeriesPrivate::m_pointLabelsColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_pointLabelsColor', value, QColor)
    #  writes the data member QColor QAreaSeriesPrivate::m_pointLabelsColor
    self.uglySide.call(
        'ritual_set_18QAreaSeriesPrivate18m_pointLabelsColor',
        self._valueOf(value),
    )

  @m_pointLabelsClipping.SET
  def _setM_pointLabelsClipping(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAreaSeriesPrivate::m_pointLabelsClipping'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pointLabelsClipping', value, bool)
    #  writes the data member bool QAreaSeriesPrivate::m_pointLabelsClipping
    self.uglySide.call(
        'ritual_set_18QAreaSeriesPrivate21m_pointLabelsClipping', value,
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

  @overload(QLineSeries, QLineSeries, QAreaSeries)
  @overload(QLineSeries, QLineSeries, NoneType)
  @overload(QLineSeries, NoneType, QAreaSeries)
  @overload(QLineSeries, NoneType, NoneType)
  @overload(NoneType, QLineSeries, QAreaSeries)
  @overload(NoneType, QLineSeries, NoneType)
  @overload(NoneType, NoneType, QAreaSeries)
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      upperSeries: Optional[QLineSeries],
      lowerSeries: Optional[QLineSeries],
      q: Optional[QAreaSeries],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QAreaSeriesPrivate::QAreaSeriesPrivate(QLineSeries *upperSeries,
    QLineSeries *lowerSeries, QAreaSeries *q)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qareaseriesprivate.html#QAreaSeriesPrivate

    Parameters
    ----------

    upperSeries : Optional[QLineSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    lowerSeries : Optional[QLineSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    q : Optional[QAreaSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QAreaSeriesPrivate::QAreaSeriesPrivate(QLineSeries *upperSeries,
    #      QLineSeries *lowerSeries, QAreaSeries *q)
    self._noteCreation(QAreaSeriesPrivate, lambda: Rituals.callFrom(
        'QtCharts',
        'ritual_ZN18QAreaSeriesPrivateC1EP11QLineSeriesS1_P11QAreaSeries',
        self._addressOf(upperSeries), self._addressOf(lowerSeries),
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

  def initializeDomain(self) -> None:
    """
    Calls Qt's 'void QAreaSeriesPrivate::initializeDomain()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qareaseriesprivate.html#initializeDomain
    """
    #  void QAreaSeriesPrivate::initializeDomain()
    ritual = 'ritual_ZN18QAreaSeriesPrivate16initializeDomainEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QAreaSeriesPrivate16initializeDomainEv'
    self.uglySide.call(ritual)

  def initializeAxes(self) -> None:
    """
    Calls Qt's 'void QAreaSeriesPrivate::initializeAxes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qareaseriesprivate.html#initializeAxes
    """
    #  void QAreaSeriesPrivate::initializeAxes()
    ritual = 'ritual_ZN18QAreaSeriesPrivate14initializeAxesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QAreaSeriesPrivate14initializeAxesEv'
    self.uglySide.call(ritual)

  @overload(QGraphicsItem)
  @overload(NoneType)
  def initializeGraphics(self, parent: Optional[QGraphicsItem]) -> None:
    """
    Calls Qt's 'void QAreaSeriesPrivate::initializeGraphics(QGraphicsItem
    *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qareaseriesprivate.html#initializeGraphics

    Parameters
    ----------

    parent : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAreaSeriesPrivate::initializeGraphics(QGraphicsItem *parent)
    ritual = (
        'ritual_ZN18QAreaSeriesPrivate18initializeGraphicsEP13QGraphicsItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QAreaSeriesPrivate18initializeGraphicsEP13QGraphi'
          'csItem')
    self.uglySide.call(ritual, self._addressOf(parent, 'QGraphicsItem'))

  @overload(int, ChartTheme)
  @overload(int, NoneType)
  @overload(int, ChartTheme, bool)
  @overload(int, NoneType, bool)
  def initializeTheme(
      self,
      index: int,
      theme: Optional[ChartTheme],
      forced: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QAreaSeriesPrivate::initializeTheme(int index,
    ChartTheme *theme, bool forced)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qareaseriesprivate.html#initializeTheme

    Parameters
    ----------

    index : int
      Passed on as it is.

    theme : Optional[ChartTheme]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    forced : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QAreaSeriesPrivate::initializeTheme(int index, ChartTheme *theme,
    #      bool forced)
    ritual = 'ritual_ZN18QAreaSeriesPrivate15initializeThemeEiP10ChartThemeb'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QAreaSeriesPrivate15initializeThemeEiP10ChartThem'
          'eb')
    self.uglySide.call(ritual, index, self._addressOf(theme), forced)

  @overload(QChart.AnimationOptions, int, QEasingCurve)
  def initializeAnimations(
      self,
      options: QChart.AnimationOptions,
      duration: int,
      curve: QEasingCurve,
  ) -> None:
    """
    Calls Qt's 'void
    QAreaSeriesPrivate::initializeAnimations(QChart::AnimationOptions
    options, int duration, QEasingCurve &curve)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qareaseriesprivate.html#initializeAnimations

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
    #  void QAreaSeriesPrivate::initializeAnimations(QChart::AnimationOptions
    #      options, int duration, QEasingCurve &curve)
    ritual = (
        'ritual_ZN18QAreaSeriesPrivate20initializeAnimationsE6QFlagsIN6QCha'
        'rt15AnimationOptionEEiR12QEasingCurve')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QAreaSeriesPrivate20initializeAnimationsE6QFlagsI'
          'N6QChart15AnimationOptionEEiR12QEasingCurve')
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
    QAreaSeriesPrivate::createLegendMarkers(QLegend *legend)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qareaseriesprivate.html#createLegendMarkers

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
    #  QList<QLegendMarker *> QAreaSeriesPrivate::createLegendMarkers(QLegend
    #      *legend)
    ritual = 'ritual_ZN18QAreaSeriesPrivate19createLegendMarkersEP7QLegend'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QAreaSeriesPrivate19createLegendMarkersEP7QLegend')
    address = self.uglySide.call(ritual, self._addressOf(legend))
    from . import QLegendMarker
    return QList[QLegendMarker]._cuteOwning(address)

  def updated(self) -> None:
    """
    Calls Qt's 'void QAreaSeriesPrivate::updated()'.

    Qt's own words: https://doc.qt.io/qt-6/qareaseriesprivate.html#updated
    """
    #  void QAreaSeriesPrivate::updated()
    self.uglySide.call('ritual_ZN18QAreaSeriesPrivate7updatedEv')

  def q_func(self) -> Optional[QAreaSeries]:
    """
    Calls Qt's 'QAreaSeries *QAreaSeriesPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qareaseriesprivate.html#q_func

    Returns
    -------

    Optional[QAreaSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAreaSeries *QAreaSeriesPrivate::q_func()
    address = self.uglySide.call('ritual_ZN18QAreaSeriesPrivate6q_funcEv')
    from . import QAreaSeries
    return QAreaSeries._cuteAt(address)
