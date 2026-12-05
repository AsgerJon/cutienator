"""
QAbstractAxisPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/qabstractaxis_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QAbstractAxisPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QObject
from . import QChart

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEasingCurve, QMetaObject, QVariant
  from ..QtWidgets import QGraphicsItem
  from . import AbstractDomain, ChartAxisElement, ChartTheme, QAbstractAxis
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  AbstractDomain = WAIT['AbstractDomain']
  ChartTheme = WAIT['ChartTheme']
  QAbstractAxis = WAIT['QtCharts:QAbstractAxis']
  QEasingCurve = WAIT['QEasingCurve']
  QGraphicsItem = WAIT['QGraphicsItem']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractAxisPrivate(QObject):
  """
  The cute side of Qt's QAbstractAxisPrivate: a plain Python object standing
  in front of one C++ QAbstractAxisPrivate.

  It is built on the cute 'QObject', as Qt's QAbstractAxisPrivate is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractAxisPrivate that has a ritual and that
  Python can call so far, 19 names in all: 'metaObject', 'tr', 'alignment',
  'orientation', 'setAlignment', 'setLabelsTruncated', 'initializeDomain',
  'initializeGraphics', 'initializeTheme', 'initializeAnimations', 'setMin',
  'setMax', 'setRange', 'min', 'max', 'axisItem', 'handleRangeChanged',
  'rangeChanged', 'q_func'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QAbstractAxisPrivate that Python can
  read are attributes, 30 in all: 'q_ptr', 'm_chart', 'm_series',
  'm_alignment', 'm_orientation', 'm_visible', 'm_arrowVisible', 'm_axisPen',
  'm_axisBrush', 'm_gridLineVisible', 'm_gridLinePen',
  'm_minorGridLineVisible', 'm_minorGridLinePen', 'm_labelsVisible',
  'm_labelsEditable', 'm_labelsBrush', 'm_labelsFont', 'm_labelsAngle',
  'm_labelsTruncated', 'm_truncateLabels', 'm_titleVisible', 'm_titleBrush',
  'm_titleFont', 'm_title', 'm_shadesVisible', 'm_shadesPen',
  'm_shadesBrush', 'm_shadesOpacity', 'm_dirty', 'm_reverse'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAbstractAxisPrivate::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QAbstractAxisPrivate::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QAbstractAxisPrivate::~QAbstractAxisPrivate()': the destructor:
    Python never removes a C++ QAbstractAxisPrivate.
  - Qt's 'const QAbstractAxis *QAbstractAxisPrivate::q_func() const': takes
    in Python what 'QAbstractAxis *QAbstractAxisPrivate::q_func()' takes.

  What has no ritual
  ------------------

  2 of the 27 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QAbstractAxisPrivate is created at the first use, not by
    'QAbstractAxisPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractAxisPrivate.
  - Qt tells when it has removed the C++ QAbstractAxisPrivate. Every call on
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
    Calls Qt's 'QString QAbstractAxisPrivate::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractaxisprivate.html#tr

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
    #  QString QAbstractAxisPrivate::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN20QAbstractAxisPrivate2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractAxisPrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtCharts'
  #  The signals Qt declares in QAbstractAxisPrivate, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('rangeChanged',)

  #  What C++ makes a QAbstractAxisPrivate of, unasked, where a
  #  QAbstractAxisPrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QAbstractAxisPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QAbstractAxis',)

  #  A C++ QAbstractAxisPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractAxisPrivate'

  #  The functions Qt calls itself that QAbstractAxisPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'initializeDomain': (
          ('_ZN20QAbstractAxisPrivate16initializeDomainEP14AbstractDomain',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCharts:AbstractDomain'),
           )),
      ),
      'initializeGraphics': (
          ('_ZN20QAbstractAxisPrivate18initializeGraphicsEP13QGraphicsItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QGraphicsItem'),
           )),
      ),
      'initializeTheme': (
          ('_ZN20QAbstractAxisPrivate15initializeThemeEP10ChartThemeb',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCharts:ChartTheme'),
               ('bool', 'number', ''),
           )),
      ),
      'initializeAnimations': (
          ('_ZN20QAbstractAxisPrivate20initializeAnimationsE6QFlagsIN6QChar'
           't15AnimationOptionEEiR12QEasingCurve',
           ('nothing', 'nothing', ''),
           (
               ('int', 'flags', 'QtCharts:QChart.AnimationOption'),
               ('int', 'number', ''),
               ('address', 'address', 'QtCore:QEasingCurve'),
           )),
      ),
      'setMin': (
          ('_ZN20QAbstractAxisPrivate6setMinERK8QVariant',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
      'setMax': (
          ('_ZN20QAbstractAxisPrivate6setMaxERK8QVariant',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
      'setRange': (
          ('_ZN20QAbstractAxisPrivate8setRangeERK8QVariantS2_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QVariant'),
               ('address', 'value', 'QtCore:QVariant'),
           )),
          ('_ZN20QAbstractAxisPrivate8setRangeEdd',
           ('nothing', 'nothing', ''),
           (
               ('double', 'number', ''),
               ('double', 'number', ''),
           )),
      ),
      'min': (
          ('_ZN20QAbstractAxisPrivate3minEv',
           ('double', 'number', ''),
           ()),
      ),
      'max': (
          ('_ZN20QAbstractAxisPrivate3maxEv',
           ('double', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractAxisPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  m_chart = Field()
  m_series = Field()
  m_alignment = Field()
  m_orientation = Field()
  m_visible = Field()
  m_arrowVisible = Field()
  m_axisPen = Field()
  m_axisBrush = Field()
  m_gridLineVisible = Field()
  m_gridLinePen = Field()
  m_minorGridLineVisible = Field()
  m_minorGridLinePen = Field()
  m_labelsVisible = Field()
  m_labelsEditable = Field()
  m_labelsBrush = Field()
  m_labelsFont = Field()
  m_labelsAngle = Field()
  m_labelsTruncated = Field()
  m_truncateLabels = Field()
  m_titleVisible = Field()
  m_titleBrush = Field()
  m_titleFont = Field()
  m_title = Field()
  m_shadesVisible = Field()
  m_shadesPen = Field()
  m_shadesBrush = Field()
  m_shadesOpacity = Field()
  m_dirty = Field()
  m_reverse = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QAbstractAxis]:
    """
    Reads Qt's data member 'QAbstractAxis * QAbstractAxisPrivate::q_ptr'.
    """
    #  reads the data member QAbstractAxis * QAbstractAxisPrivate::q_ptr
    address = self.uglySide.call('ritual_get_20QAbstractAxisPrivate5q_ptr')
    from . import QAbstractAxis
    return QAbstractAxis._cuteAt(address)

  @m_chart.GET
  def _getM_chart(self) -> Optional[QChart]:
    """
    Reads Qt's data member 'QChart * QAbstractAxisPrivate::m_chart'.
    """
    #  reads the data member QChart * QAbstractAxisPrivate::m_chart
    address = self.uglySide.call('ritual_get_20QAbstractAxisPrivate7m_chart')
    return QChart._cuteAt(address)

  @m_series.GET
  def _getM_series(self) -> QList[QAbstractSeries]:
    """
    Reads Qt's data member 'QList<QAbstractSeries *>
    QAbstractAxisPrivate::m_series' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QAbstractAxisPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAbstractSeries *>
    #      QAbstractAxisPrivate::m_series
    address = self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate8m_series',
    )
    from . import QAbstractSeries
    return QList[QAbstractSeries]._cuteInside(address, self)

  @m_alignment.GET
  def _getM_alignment(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment QAbstractAxisPrivate::m_alignment'.
    """
    #  reads the data member Qt::Alignment QAbstractAxisPrivate::m_alignment
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate11m_alignment',
    ))

  @m_orientation.GET
  def _getM_orientation(self) -> Qt.Orientation:
    """
    Reads Qt's data member 'Qt::Orientation
    QAbstractAxisPrivate::m_orientation'.
    """
    #  reads the data member Qt::Orientation
    #      QAbstractAxisPrivate::m_orientation
    return Qt.Orientation(self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate13m_orientation',
    ))

  @m_visible.GET
  def _getM_visible(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractAxisPrivate::m_visible'.
    """
    #  reads the data member bool QAbstractAxisPrivate::m_visible
    return self.uglySide.call('ritual_get_20QAbstractAxisPrivate9m_visible')

  @m_arrowVisible.GET
  def _getM_arrowVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractAxisPrivate::m_arrowVisible'.
    """
    #  reads the data member bool QAbstractAxisPrivate::m_arrowVisible
    return self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate14m_arrowVisible',
    )

  @m_axisPen.GET
  def _getM_axisPen(self) -> QPen:
    """
    Reads Qt's data member 'QPen QAbstractAxisPrivate::m_axisPen' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QAbstractAxisPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPen QAbstractAxisPrivate::m_axisPen
    address = self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate9m_axisPen',
    )
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_axisBrush.GET
  def _getM_axisBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QAbstractAxisPrivate::m_axisBrush' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractAxisPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QBrush QAbstractAxisPrivate::m_axisBrush
    address = self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate11m_axisBrush',
    )
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @m_gridLineVisible.GET
  def _getM_gridLineVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractAxisPrivate::m_gridLineVisible'.
    """
    #  reads the data member bool QAbstractAxisPrivate::m_gridLineVisible
    return self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate17m_gridLineVisible',
    )

  @m_gridLinePen.GET
  def _getM_gridLinePen(self) -> QPen:
    """
    Reads Qt's data member 'QPen QAbstractAxisPrivate::m_gridLinePen' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractAxisPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPen QAbstractAxisPrivate::m_gridLinePen
    address = self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate13m_gridLinePen',
    )
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_minorGridLineVisible.GET
  def _getM_minorGridLineVisible(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractAxisPrivate::m_minorGridLineVisible'.
    """
    #  reads the data member bool
    #      QAbstractAxisPrivate::m_minorGridLineVisible
    return self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate22m_minorGridLineVisible',
    )

  @m_minorGridLinePen.GET
  def _getM_minorGridLinePen(self) -> QPen:
    """
    Reads Qt's data member 'QPen QAbstractAxisPrivate::m_minorGridLinePen' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractAxisPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPen QAbstractAxisPrivate::m_minorGridLinePen
    address = self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate18m_minorGridLinePen',
    )
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_labelsVisible.GET
  def _getM_labelsVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractAxisPrivate::m_labelsVisible'.
    """
    #  reads the data member bool QAbstractAxisPrivate::m_labelsVisible
    return self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate15m_labelsVisible',
    )

  @m_labelsEditable.GET
  def _getM_labelsEditable(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractAxisPrivate::m_labelsEditable'.
    """
    #  reads the data member bool QAbstractAxisPrivate::m_labelsEditable
    return self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate16m_labelsEditable',
    )

  @m_labelsBrush.GET
  def _getM_labelsBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QAbstractAxisPrivate::m_labelsBrush' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractAxisPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QBrush QAbstractAxisPrivate::m_labelsBrush
    address = self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate13m_labelsBrush',
    )
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @m_labelsFont.GET
  def _getM_labelsFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QAbstractAxisPrivate::m_labelsFont' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractAxisPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QFont QAbstractAxisPrivate::m_labelsFont
    address = self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate12m_labelsFont',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_labelsAngle.GET
  def _getM_labelsAngle(self) -> int:
    """
    Reads Qt's data member 'int QAbstractAxisPrivate::m_labelsAngle'.
    """
    #  reads the data member int QAbstractAxisPrivate::m_labelsAngle
    return self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate13m_labelsAngle',
    )

  @m_labelsTruncated.GET
  def _getM_labelsTruncated(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractAxisPrivate::m_labelsTruncated'.
    """
    #  reads the data member bool QAbstractAxisPrivate::m_labelsTruncated
    return self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate17m_labelsTruncated',
    )

  @m_truncateLabels.GET
  def _getM_truncateLabels(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractAxisPrivate::m_truncateLabels'.
    """
    #  reads the data member bool QAbstractAxisPrivate::m_truncateLabels
    return self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate16m_truncateLabels',
    )

  @m_titleVisible.GET
  def _getM_titleVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractAxisPrivate::m_titleVisible'.
    """
    #  reads the data member bool QAbstractAxisPrivate::m_titleVisible
    return self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate14m_titleVisible',
    )

  @m_titleBrush.GET
  def _getM_titleBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QAbstractAxisPrivate::m_titleBrush' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractAxisPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QBrush QAbstractAxisPrivate::m_titleBrush
    address = self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate12m_titleBrush',
    )
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @m_titleFont.GET
  def _getM_titleFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QAbstractAxisPrivate::m_titleFont' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractAxisPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QFont QAbstractAxisPrivate::m_titleFont
    address = self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate11m_titleFont',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_title.GET
  def _getM_title(self) -> str:
    """
    Reads Qt's data member 'QString QAbstractAxisPrivate::m_title'.
    """
    #  reads the data member QString QAbstractAxisPrivate::m_title
    return self.uglySide.call('ritual_get_20QAbstractAxisPrivate7m_title')

  @m_shadesVisible.GET
  def _getM_shadesVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractAxisPrivate::m_shadesVisible'.
    """
    #  reads the data member bool QAbstractAxisPrivate::m_shadesVisible
    return self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate15m_shadesVisible',
    )

  @m_shadesPen.GET
  def _getM_shadesPen(self) -> QPen:
    """
    Reads Qt's data member 'QPen QAbstractAxisPrivate::m_shadesPen' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QAbstractAxisPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPen QAbstractAxisPrivate::m_shadesPen
    address = self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate11m_shadesPen',
    )
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_shadesBrush.GET
  def _getM_shadesBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QAbstractAxisPrivate::m_shadesBrush' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractAxisPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QBrush QAbstractAxisPrivate::m_shadesBrush
    address = self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate13m_shadesBrush',
    )
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @m_shadesOpacity.GET
  def _getM_shadesOpacity(self) -> float:
    """
    Reads Qt's data member 'qreal QAbstractAxisPrivate::m_shadesOpacity'.
    """
    #  reads the data member qreal QAbstractAxisPrivate::m_shadesOpacity
    return self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate15m_shadesOpacity',
    )

  @m_dirty.GET
  def _getM_dirty(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractAxisPrivate::m_dirty'.
    """
    #  reads the data member bool QAbstractAxisPrivate::m_dirty
    return self.uglySide.call('ritual_get_20QAbstractAxisPrivate7m_dirty')

  @m_reverse.GET
  def _getM_reverse(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractAxisPrivate::m_reverse'.
    """
    #  reads the data member bool QAbstractAxisPrivate::m_reverse
    return self.uglySide.call('ritual_get_20QAbstractAxisPrivate9m_reverse')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QAbstractAxisPrivate::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractaxisprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAbstractAxisPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QAbstractAxisPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def alignment(self) -> Qt.Alignment:
    """
    Calls Qt's 'Qt::Alignment QAbstractAxisPrivate::alignment() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractaxisprivate.html#alignment

    Returns
    -------

    Qt.Alignment
      The value standing for the combination Qt gave back.
    """
    #  Qt::Alignment QAbstractAxisPrivate::alignment() const
    return Qt.Alignment(self.uglySide.call(
        'ritual_ZNK20QAbstractAxisPrivate9alignmentEv',
    ))

  def orientation(self) -> Qt.Orientation:
    """
    Calls Qt's 'Qt::Orientation QAbstractAxisPrivate::orientation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractaxisprivate.html#orientation

    Returns
    -------

    Qt.Orientation
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.Orientation(number)'
      gives.
    """
    #  Qt::Orientation QAbstractAxisPrivate::orientation() const
    return Qt.Orientation(self.uglySide.call(
        'ritual_ZNK20QAbstractAxisPrivate11orientationEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QAbstractAxis) -> None:
    """
    Writes Qt's data member 'QAbstractAxis * QAbstractAxisPrivate::q_ptr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QAbstractAxis
    if not isinstance(value, (QAbstractAxis, NoneType)):
      raise TypeException('q_ptr', value, QAbstractAxis, NoneType)
    #  writes the data member QAbstractAxis * QAbstractAxisPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate5q_ptr', self._addressOf(value),
    )

  @m_chart.SET
  def _setM_chart(self, value: QChart) -> None:
    """
    Writes Qt's data member 'QChart * QAbstractAxisPrivate::m_chart'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QChart, NoneType)):
      raise TypeException('m_chart', value, QChart, NoneType)
    #  writes the data member QChart * QAbstractAxisPrivate::m_chart
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate7m_chart', self._addressOf(value),
    )

  @m_series.SET
  def _setM_series(self, value: QList[QAbstractSeries]) -> None:
    """
    Writes Qt's data member 'QList<QAbstractSeries *>
    QAbstractAxisPrivate::m_series'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QAbstractSeries
    if isinstance(value, (list, tuple)):
      value = QList[QAbstractSeries](value)
    if not isinstance(value, QList[QAbstractSeries]):
      raise TypeException('m_series', value, QList[QAbstractSeries])
    #  writes the data member QList<QAbstractSeries *>
    #      QAbstractAxisPrivate::m_series
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate8m_series', self._valueOf(value),
    )

  @m_alignment.SET
  def _setM_alignment(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment
    QAbstractAxisPrivate::m_alignment'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('m_alignment', value, Qt.Alignment)
    #  writes the data member Qt::Alignment QAbstractAxisPrivate::m_alignment
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate11m_alignment', value.value,
    )

  @m_orientation.SET
  def _setM_orientation(self, value: Qt.Orientation) -> None:
    """
    Writes Qt's data member 'Qt::Orientation
    QAbstractAxisPrivate::m_orientation'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Orientation):
      raise TypeException('m_orientation', value, Qt.Orientation)
    #  writes the data member Qt::Orientation
    #      QAbstractAxisPrivate::m_orientation
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate13m_orientation', value.value,
    )

  @m_visible.SET
  def _setM_visible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractAxisPrivate::m_visible'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_visible', value, bool)
    #  writes the data member bool QAbstractAxisPrivate::m_visible
    self.uglySide.call('ritual_set_20QAbstractAxisPrivate9m_visible', value)

  @m_arrowVisible.SET
  def _setM_arrowVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractAxisPrivate::m_arrowVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_arrowVisible', value, bool)
    #  writes the data member bool QAbstractAxisPrivate::m_arrowVisible
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate14m_arrowVisible', value,
    )

  @m_axisPen.SET
  def _setM_axisPen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QAbstractAxisPrivate::m_axisPen'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_axisPen', value, QPen)
    #  writes the data member QPen QAbstractAxisPrivate::m_axisPen
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate9m_axisPen', self._valueOf(value),
    )

  @m_axisBrush.SET
  def _setM_axisBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QAbstractAxisPrivate::m_axisBrush'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('m_axisBrush', value, QBrush)
    #  writes the data member QBrush QAbstractAxisPrivate::m_axisBrush
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate11m_axisBrush',
        self._valueOf(value),
    )

  @m_gridLineVisible.SET
  def _setM_gridLineVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractAxisPrivate::m_gridLineVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_gridLineVisible', value, bool)
    #  writes the data member bool QAbstractAxisPrivate::m_gridLineVisible
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate17m_gridLineVisible', value,
    )

  @m_gridLinePen.SET
  def _setM_gridLinePen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QAbstractAxisPrivate::m_gridLinePen'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_gridLinePen', value, QPen)
    #  writes the data member QPen QAbstractAxisPrivate::m_gridLinePen
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate13m_gridLinePen',
        self._valueOf(value),
    )

  @m_minorGridLineVisible.SET
  def _setM_minorGridLineVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractAxisPrivate::m_minorGridLineVisible'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_minorGridLineVisible', value, bool)
    #  writes the data member bool
    #      QAbstractAxisPrivate::m_minorGridLineVisible
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate22m_minorGridLineVisible', value,
    )

  @m_minorGridLinePen.SET
  def _setM_minorGridLinePen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QAbstractAxisPrivate::m_minorGridLinePen'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_minorGridLinePen', value, QPen)
    #  writes the data member QPen QAbstractAxisPrivate::m_minorGridLinePen
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate18m_minorGridLinePen',
        self._valueOf(value),
    )

  @m_labelsVisible.SET
  def _setM_labelsVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractAxisPrivate::m_labelsVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_labelsVisible', value, bool)
    #  writes the data member bool QAbstractAxisPrivate::m_labelsVisible
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate15m_labelsVisible', value,
    )

  @m_labelsEditable.SET
  def _setM_labelsEditable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractAxisPrivate::m_labelsEditable'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_labelsEditable', value, bool)
    #  writes the data member bool QAbstractAxisPrivate::m_labelsEditable
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate16m_labelsEditable', value,
    )

  @m_labelsBrush.SET
  def _setM_labelsBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QAbstractAxisPrivate::m_labelsBrush'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('m_labelsBrush', value, QBrush)
    #  writes the data member QBrush QAbstractAxisPrivate::m_labelsBrush
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate13m_labelsBrush',
        self._valueOf(value),
    )

  @m_labelsFont.SET
  def _setM_labelsFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QAbstractAxisPrivate::m_labelsFont'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_labelsFont', value, QFont)
    #  writes the data member QFont QAbstractAxisPrivate::m_labelsFont
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate12m_labelsFont',
        self._valueOf(value),
    )

  @m_labelsAngle.SET
  def _setM_labelsAngle(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractAxisPrivate::m_labelsAngle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_labelsAngle', value, int)
    #  writes the data member int QAbstractAxisPrivate::m_labelsAngle
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate13m_labelsAngle', value,
    )

  @m_labelsTruncated.SET
  def _setM_labelsTruncated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractAxisPrivate::m_labelsTruncated'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_labelsTruncated', value, bool)
    #  writes the data member bool QAbstractAxisPrivate::m_labelsTruncated
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate17m_labelsTruncated', value,
    )

  @m_truncateLabels.SET
  def _setM_truncateLabels(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractAxisPrivate::m_truncateLabels'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_truncateLabels', value, bool)
    #  writes the data member bool QAbstractAxisPrivate::m_truncateLabels
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate16m_truncateLabels', value,
    )

  @m_titleVisible.SET
  def _setM_titleVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractAxisPrivate::m_titleVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_titleVisible', value, bool)
    #  writes the data member bool QAbstractAxisPrivate::m_titleVisible
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate14m_titleVisible', value,
    )

  @m_titleBrush.SET
  def _setM_titleBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QAbstractAxisPrivate::m_titleBrush'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('m_titleBrush', value, QBrush)
    #  writes the data member QBrush QAbstractAxisPrivate::m_titleBrush
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate12m_titleBrush',
        self._valueOf(value),
    )

  @m_titleFont.SET
  def _setM_titleFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QAbstractAxisPrivate::m_titleFont'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_titleFont', value, QFont)
    #  writes the data member QFont QAbstractAxisPrivate::m_titleFont
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate11m_titleFont',
        self._valueOf(value),
    )

  @m_title.SET
  def _setM_title(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAbstractAxisPrivate::m_title'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_title', value, str)
    #  writes the data member QString QAbstractAxisPrivate::m_title
    self.uglySide.call('ritual_set_20QAbstractAxisPrivate7m_title', value)

  @m_shadesVisible.SET
  def _setM_shadesVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractAxisPrivate::m_shadesVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_shadesVisible', value, bool)
    #  writes the data member bool QAbstractAxisPrivate::m_shadesVisible
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate15m_shadesVisible', value,
    )

  @m_shadesPen.SET
  def _setM_shadesPen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QAbstractAxisPrivate::m_shadesPen'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_shadesPen', value, QPen)
    #  writes the data member QPen QAbstractAxisPrivate::m_shadesPen
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate11m_shadesPen',
        self._valueOf(value),
    )

  @m_shadesBrush.SET
  def _setM_shadesBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QAbstractAxisPrivate::m_shadesBrush'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('m_shadesBrush', value, QBrush)
    #  writes the data member QBrush QAbstractAxisPrivate::m_shadesBrush
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate13m_shadesBrush',
        self._valueOf(value),
    )

  @m_shadesOpacity.SET
  def _setM_shadesOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QAbstractAxisPrivate::m_shadesOpacity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_shadesOpacity', value, int, float)
    #  writes the data member qreal QAbstractAxisPrivate::m_shadesOpacity
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate15m_shadesOpacity', value,
    )

  @m_dirty.SET
  def _setM_dirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractAxisPrivate::m_dirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirty', value, bool)
    #  writes the data member bool QAbstractAxisPrivate::m_dirty
    self.uglySide.call('ritual_set_20QAbstractAxisPrivate7m_dirty', value)

  @m_reverse.SET
  def _setM_reverse(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractAxisPrivate::m_reverse'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_reverse', value, bool)
    #  writes the data member bool QAbstractAxisPrivate::m_reverse
    self.uglySide.call('ritual_set_20QAbstractAxisPrivate9m_reverse', value)

  @overload(Qt.Alignment)
  def setAlignment(self, alignment: Qt.Alignment) -> None:
    """
    Calls Qt's 'void QAbstractAxisPrivate::setAlignment(Qt::Alignment
    alignment)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractaxisprivate.html#setAlignment

    Parameters
    ----------

    alignment : Qt.Alignment
      Passed on as its number.
    """
    #  void QAbstractAxisPrivate::setAlignment(Qt::Alignment alignment)
    self.uglySide.call(
        'ritual_ZN20QAbstractAxisPrivate12setAlignmentE6QFlagsIN2Qt13Alignm'
        'entFlagEE',
        alignment.value,
    )

  @overload(bool)
  def setLabelsTruncated(self, labelsTruncated: bool) -> None:
    """
    Calls Qt's 'void QAbstractAxisPrivate::setLabelsTruncated(bool
    labelsTruncated)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractaxisprivate.html#setLabelsTruncated

    Parameters
    ----------

    labelsTruncated : bool
      Passed on as it is.
    """
    #  void QAbstractAxisPrivate::setLabelsTruncated(bool labelsTruncated)
    self.uglySide.call(
        'ritual_ZN20QAbstractAxisPrivate18setLabelsTruncatedEb',
        labelsTruncated,
    )

  @overload(QVariant)
  @abstract
  def setMin(self, min: QVariant) -> None:
    """
    Qt's 'void QAbstractAxisPrivate::setMin(const QVariant &min)', an
    abstract method: a class built on QAbstractAxisPrivate writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qabstractaxisprivate.html#setMin

    Parameters
    ----------

    min : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """

  @overload(QVariant)
  @abstract
  def setMax(self, max: QVariant) -> None:
    """
    Qt's 'void QAbstractAxisPrivate::setMax(const QVariant &max)', an
    abstract method: a class built on QAbstractAxisPrivate writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qabstractaxisprivate.html#setMax

    Parameters
    ----------

    max : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """

  @overload(QVariant, QVariant)
  @abstract
  def setRange(self, min: QVariant, max: QVariant) -> None:
    """
    Qt's 'void QAbstractAxisPrivate::setRange(const QVariant &min, const
    QVariant &max)', an abstract method: a class built on
    QAbstractAxisPrivate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qabstractaxisprivate.html#setRange

    Parameters
    ----------

    min : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    max : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """

  @overload(float, float)
  @abstract
  def setRange(self, min: float, max: float) -> None:
    """
    Qt's 'void QAbstractAxisPrivate::setRange(qreal min, qreal max)', an
    abstract method: a class built on QAbstractAxisPrivate writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qabstractaxisprivate.html#setRange

    Parameters
    ----------

    min : float
      Passed on as it is.

    max : float
      Passed on as it is.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QAbstractAxis)
  @overload(NoneType)
  def __init__(self, q: Optional[QAbstractAxis]) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractAxisPrivate::QAbstractAxisPrivate(QAbstractAxis *q)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractaxisprivate.html#QAbstractAxisPrivate

    Parameters
    ----------

    q : Optional[QAbstractAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QAbstractAxisPrivate::QAbstractAxisPrivate(QAbstractAxis *q)
    self._noteCreation(QAbstractAxisPrivate, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN20QAbstractAxisPrivateC1EP13QAbstractAxis',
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

  @overload(AbstractDomain)
  @overload(NoneType)
  @abstract
  def initializeDomain(self, domain: Optional[AbstractDomain]) -> None:
    """
    Qt's 'void QAbstractAxisPrivate::initializeDomain(AbstractDomain
    *domain)', an abstract method: a class built on QAbstractAxisPrivate
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractaxisprivate.html#initializeDomain

    Parameters
    ----------

    domain : Optional[AbstractDomain]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QGraphicsItem)
  @overload(NoneType)
  @abstract
  def initializeGraphics(self, parent: Optional[QGraphicsItem]) -> None:
    """
    Qt's 'void QAbstractAxisPrivate::initializeGraphics(QGraphicsItem
    *parent)', an abstract method: a class built on QAbstractAxisPrivate
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractaxisprivate.html#initializeGraphics

    Parameters
    ----------

    parent : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(ChartTheme)
  @overload(NoneType)
  @overload(ChartTheme, bool)
  @overload(NoneType, bool)
  def initializeTheme(
      self,
      theme: Optional[ChartTheme],
      forced: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QAbstractAxisPrivate::initializeTheme(ChartTheme *theme,
    bool forced)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractaxisprivate.html#initializeTheme

    Parameters
    ----------

    theme : Optional[ChartTheme]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    forced : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QAbstractAxisPrivate::initializeTheme(ChartTheme *theme, bool
    #      forced)
    ritual = (
        'ritual_ZN20QAbstractAxisPrivate15initializeThemeEP10ChartThemeb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QAbstractAxisPrivate15initializeThemeEP10ChartThe'
          'meb')
    self.uglySide.call(ritual, self._addressOf(theme), forced)

  @overload(QChart.AnimationOptions, int, QEasingCurve)
  def initializeAnimations(
      self,
      options: QChart.AnimationOptions,
      duration: int,
      curve: QEasingCurve,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractAxisPrivate::initializeAnimations(QChart::AnimationOptions
    options, int duration, QEasingCurve &curve)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractaxisprivate.html#initializeAnimations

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
    #  void QAbstractAxisPrivate::initializeAnimations(QChart::
    #      AnimationOptions options, int duration, QEasingCurve &curve)
    ritual = (
        'ritual_ZN20QAbstractAxisPrivate20initializeAnimationsE6QFlagsIN6QC'
        'hart15AnimationOptionEEiR12QEasingCurve')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QAbstractAxisPrivate20initializeAnimationsE6QFlag'
          'sIN6QChart15AnimationOptionEEiR12QEasingCurve')
    self.uglySide.call(
        ritual, options.value, duration, self._addressOf(curve),
    )

  @abstract
  def min(self) -> float:
    """
    Qt's 'qreal QAbstractAxisPrivate::min()', an abstract method: a class
    built on QAbstractAxisPrivate writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qabstractaxisprivate.html#min
    """

  @abstract
  def max(self) -> float:
    """
    Qt's 'qreal QAbstractAxisPrivate::max()', an abstract method: a class
    built on QAbstractAxisPrivate writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qabstractaxisprivate.html#max
    """

  def axisItem(self) -> Optional[ChartAxisElement]:
    """
    Calls Qt's 'ChartAxisElement *QAbstractAxisPrivate::axisItem()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractaxisprivate.html#axisItem

    Returns
    -------

    Optional[ChartAxisElement]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ChartAxisElement *QAbstractAxisPrivate::axisItem()
    address = self.uglySide.call(
        'ritual_ZN20QAbstractAxisPrivate8axisItemEv',
    )
    from . import ChartAxisElement
    return ChartAxisElement._cuteAt(address)

  @overload(float, float)
  def handleRangeChanged(self, min: float, max: float) -> None:
    """
    Calls Qt's 'void QAbstractAxisPrivate::handleRangeChanged(qreal min,
    qreal max)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractaxisprivate.html#handleRangeChanged

    Parameters
    ----------

    min : float
      Passed on as it is.

    max : float
      Passed on as it is.
    """
    #  void QAbstractAxisPrivate::handleRangeChanged(qreal min, qreal max)
    self.uglySide.call(
        'ritual_ZN20QAbstractAxisPrivate18handleRangeChangedEdd', min, max,
    )

  @overload(float, float)
  def rangeChanged(self, min: float, max: float) -> None:
    """
    Calls Qt's 'void QAbstractAxisPrivate::rangeChanged(qreal min, qreal
    max)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractaxisprivate.html#rangeChanged

    Parameters
    ----------

    min : float
      Passed on as it is.

    max : float
      Passed on as it is.
    """
    #  void QAbstractAxisPrivate::rangeChanged(qreal min, qreal max)
    self.uglySide.call(
        'ritual_ZN20QAbstractAxisPrivate12rangeChangedEdd', min, max,
    )

  def q_func(self) -> Optional[QAbstractAxis]:
    """
    Calls Qt's 'QAbstractAxis *QAbstractAxisPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractaxisprivate.html#q_func

    Returns
    -------

    Optional[QAbstractAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractAxis *QAbstractAxisPrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QAbstractAxisPrivate6q_funcEv')
    from . import QAbstractAxis
    return QAbstractAxis._cuteAt(address)
