"""
QXYLegendMarkerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/qxylegendmarker_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QXYLegendMarkerPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import QLegendMarkerPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QAbstractSeries, QLegend, QXYLegendMarker, QXYSeries
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QLegend = WAIT['QLegend']
  QXYLegendMarker = WAIT['QXYLegendMarker']
  QXYSeries = WAIT['QtCharts:QXYSeries']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QXYLegendMarkerPrivate(QLegendMarkerPrivate):
  """
  The cute side of Qt's QXYLegendMarkerPrivate: a plain Python object
  standing in front of one C++ QXYLegendMarkerPrivate.

  It is built on the cute 'QLegendMarkerPrivate', as Qt's
  QXYLegendMarkerPrivate is built on Qt's QLegendMarkerPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QXYLegendMarkerPrivate that has a ritual and that
  Python can call so far, 6 names in all: 'metaObject', 'tr', 'series',
  'relatedObject', 'updated', 'q_func'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QXYLegendMarkerPrivate that Python
  can read are attributes, 2 in all: 'q_ptr', 'm_series'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QXYLegendMarkerPrivate::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QXYLegendMarkerPrivate::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QXYLegendMarkerPrivate::~QXYLegendMarkerPrivate()': the destructor:
    Python never removes a C++ QXYLegendMarkerPrivate.
  - Qt's 'const QXYLegendMarker *QXYLegendMarkerPrivate::q_func() const':
    takes in Python what 'QXYLegendMarker *QXYLegendMarkerPrivate::q_func()'
    takes.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QXYLegendMarkerPrivate is created at the first use, not by
    'QXYLegendMarkerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QXYLegendMarkerPrivate.
  - Qt tells when it has removed the C++ QXYLegendMarkerPrivate. Every call
    on the cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString QXYLegendMarkerPrivate::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qxylegendmarkerprivate.html#tr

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
    #  QString QXYLegendMarkerPrivate::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN22QXYLegendMarkerPrivate2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QXYLegendMarkerPrivate'

  #  A C++ QXYLegendMarkerPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QXYLegendMarkerPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QXYLegendMarkerPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  m_series = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QXYLegendMarker]:
    """
    Reads Qt's data member 'QXYLegendMarker * QXYLegendMarkerPrivate::q_ptr'.
    """
    #  reads the data member QXYLegendMarker * QXYLegendMarkerPrivate::q_ptr
    address = self.uglySide.call('ritual_get_22QXYLegendMarkerPrivate5q_ptr')
    from . import QXYLegendMarker
    return QXYLegendMarker._cuteAt(address)

  @m_series.GET
  def _getM_series(self) -> Optional[QXYSeries]:
    """
    Reads Qt's data member 'QXYSeries * QXYLegendMarkerPrivate::m_series'.
    """
    #  reads the data member QXYSeries * QXYLegendMarkerPrivate::m_series
    address = self.uglySide.call(
        'ritual_get_22QXYLegendMarkerPrivate8m_series',
    )
    from . import QXYSeries
    return QXYSeries._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QXYLegendMarkerPrivate::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxylegendmarkerprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QXYLegendMarkerPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK22QXYLegendMarkerPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QXYLegendMarker) -> None:
    """
    Writes Qt's data member 'QXYLegendMarker *
    QXYLegendMarkerPrivate::q_ptr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QXYLegendMarker
    if not isinstance(value, (QXYLegendMarker, NoneType)):
      raise TypeException('q_ptr', value, QXYLegendMarker, NoneType)
    #  writes the data member QXYLegendMarker * QXYLegendMarkerPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_22QXYLegendMarkerPrivate5q_ptr', self._addressOf(value),
    )

  @m_series.SET
  def _setM_series(self, value: QXYSeries) -> None:
    """
    Writes Qt's data member 'QXYSeries * QXYLegendMarkerPrivate::m_series'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QXYSeries
    if not isinstance(value, (QXYSeries, NoneType)):
      raise TypeException('m_series', value, QXYSeries, NoneType)
    #  writes the data member QXYSeries * QXYLegendMarkerPrivate::m_series
    self.uglySide.call(
        'ritual_set_22QXYLegendMarkerPrivate8m_series',
        self._addressOf(value),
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

  @overload(QXYLegendMarker, QXYSeries, QLegend)
  @overload(QXYLegendMarker, QXYSeries, NoneType)
  @overload(QXYLegendMarker, NoneType, QLegend)
  @overload(QXYLegendMarker, NoneType, NoneType)
  @overload(NoneType, QXYSeries, QLegend)
  @overload(NoneType, QXYSeries, NoneType)
  @overload(NoneType, NoneType, QLegend)
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      q: Optional[QXYLegendMarker],
      series: Optional[QXYSeries],
      legend: Optional[QLegend],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QXYLegendMarkerPrivate::QXYLegendMarkerPrivate(QXYLegendMarker *q,
    QXYSeries *series, QLegend *legend)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qxylegendmarkerprivate.html#QXYLegendMarkerPrivate

    Parameters
    ----------

    q : Optional[QXYLegendMarker]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    series : Optional[QXYSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    legend : Optional[QLegend]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QXYLegendMarkerPrivate::QXYLegendMarkerPrivate(QXYLegendMarker *q,
    #      QXYSeries *series, QLegend *legend)
    self._noteCreation(QXYLegendMarkerPrivate, lambda: Rituals.callFrom(
        'QtCharts',
        'ritual_ZN22QXYLegendMarkerPrivateC1EP15QXYLegendMarkerP9QXYSeriesP'
        '7QLegend',
        self._addressOf(q), self._addressOf(series), self._addressOf(legend),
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

  def series(self) -> Optional[QAbstractSeries]:
    """
    Calls Qt's 'QAbstractSeries *QXYLegendMarkerPrivate::series()'.

    Qt's own words: https://doc.qt.io/qt-6/qxylegendmarkerprivate.html#series

    Returns
    -------

    Optional[QAbstractSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractSeries *QXYLegendMarkerPrivate::series()
    ritual = 'ritual_ZN22QXYLegendMarkerPrivate6seriesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QXYLegendMarkerPrivate6seriesEv'
    address = self.uglySide.call(ritual)
    from . import QAbstractSeries
    return QAbstractSeries._cuteAt(address)

  def relatedObject(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QXYLegendMarkerPrivate::relatedObject()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxylegendmarkerprivate.html#relatedObject

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QXYLegendMarkerPrivate::relatedObject()
    ritual = 'ritual_ZN22QXYLegendMarkerPrivate13relatedObjectEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QXYLegendMarkerPrivate13relatedObjectEv'
    address = self.uglySide.call(ritual)
    return QObject._cuteAt(address)

  def updated(self) -> None:
    """
    Calls Qt's 'void QXYLegendMarkerPrivate::updated()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxylegendmarkerprivate.html#updated
    """
    #  void QXYLegendMarkerPrivate::updated()
    ritual = 'ritual_ZN22QXYLegendMarkerPrivate7updatedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QXYLegendMarkerPrivate7updatedEv'
    self.uglySide.call(ritual)

  def q_func(self) -> Optional[QXYLegendMarker]:
    """
    Calls Qt's 'QXYLegendMarker *QXYLegendMarkerPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qxylegendmarkerprivate.html#q_func

    Returns
    -------

    Optional[QXYLegendMarker]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QXYLegendMarker *QXYLegendMarkerPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QXYLegendMarkerPrivate6q_funcEv',
    )
    from . import QXYLegendMarker
    return QXYLegendMarker._cuteAt(address)
