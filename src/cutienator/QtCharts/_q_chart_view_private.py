"""
QChartViewPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/qchartview_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QChartViewPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QChartView

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QChart
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QChart = WAIT['QChart']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QChartViewPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QChartViewPrivate: a plain Python object standing in
  front of one C++ QChartViewPrivate.

  C++ hands a QChartViewPrivate around as a copy, so every C++
  QChartViewPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QChartViewPrivate that has a ritual and that Python
  can call so far, 2 names in all: 'setChart', 'resize'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QChartViewPrivate that Python can read are attributes, 6 in all: 'q_ptr',
  'm_scene', 'm_chart', 'm_rubberBandOrigin', 'm_rubberBand',
  'm_rubberBandFlags'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QChartViewPrivate::~QChartViewPrivate()': the destructor: Python
    removes its C++ QChartViewPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QChartViewPrivate is created at the first use, not by
    'QChartViewPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QChartViewPrivate back gives a copy the ritual made
    for Python, in a new cute QChartViewPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QChartViewPrivate'

  #  Qt's '~QChartViewPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QChartViewPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QChartViewPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QChartViewPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  m_scene = Field()
  m_chart = Field()
  m_rubberBandOrigin = Field()
  m_rubberBand = Field()
  m_rubberBandFlags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QChartView]:
    """
    Reads Qt's data member 'QChartView * QChartViewPrivate::q_ptr'.
    """
    #  reads the data member QChartView * QChartViewPrivate::q_ptr
    address = self.uglySide.call('ritual_get_17QChartViewPrivate5q_ptr')
    return QChartView._cuteAt(address)

  @m_scene.GET
  def _getM_scene(self) -> Optional[QGraphicsScene]:
    """
    Reads Qt's data member 'QGraphicsScene * QChartViewPrivate::m_scene'.
    """
    #  reads the data member QGraphicsScene * QChartViewPrivate::m_scene
    address = self.uglySide.call('ritual_get_17QChartViewPrivate7m_scene')
    from ..QtWidgets import QGraphicsScene
    return QGraphicsScene._cuteAt(address)

  @m_chart.GET
  def _getM_chart(self) -> Optional[QChart]:
    """
    Reads Qt's data member 'QChart * QChartViewPrivate::m_chart'.
    """
    #  reads the data member QChart * QChartViewPrivate::m_chart
    address = self.uglySide.call('ritual_get_17QChartViewPrivate7m_chart')
    from . import QChart
    return QChart._cuteAt(address)

  @m_rubberBandOrigin.GET
  def _getM_rubberBandOrigin(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QChartViewPrivate::m_rubberBandOrigin' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QChartViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPoint QChartViewPrivate::m_rubberBandOrigin
    address = self.uglySide.call(
        'ritual_get_17QChartViewPrivate18m_rubberBandOrigin',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_rubberBand.GET
  def _getM_rubberBand(self) -> Optional[QRubberBand]:
    """
    Reads Qt's data member 'QRubberBand * QChartViewPrivate::m_rubberBand'.
    """
    #  reads the data member QRubberBand * QChartViewPrivate::m_rubberBand
    address = self.uglySide.call(
        'ritual_get_17QChartViewPrivate12m_rubberBand',
    )
    from ..QtWidgets import QRubberBand
    return QRubberBand._cuteAt(address)

  @m_rubberBandFlags.GET
  def _getM_rubberBandFlags(self) -> QChartView.RubberBands:
    """
    Reads Qt's data member 'QChartView::RubberBands
    QChartViewPrivate::m_rubberBandFlags'.
    """
    #  reads the data member QChartView::RubberBands
    #      QChartViewPrivate::m_rubberBandFlags
    return QChartView.RubberBands(self.uglySide.call(
        'ritual_get_17QChartViewPrivate17m_rubberBandFlags',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QChartView) -> None:
    """
    Writes Qt's data member 'QChartView * QChartViewPrivate::q_ptr'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QChartView, NoneType)):
      raise TypeException('q_ptr', value, QChartView, NoneType)
    #  writes the data member QChartView * QChartViewPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_17QChartViewPrivate5q_ptr', self._addressOf(value),
    )

  @m_scene.SET
  def _setM_scene(self, value: QGraphicsScene) -> None:
    """
    Writes Qt's data member 'QGraphicsScene * QChartViewPrivate::m_scene'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QGraphicsScene
    if not isinstance(value, (QGraphicsScene, NoneType)):
      raise TypeException('m_scene', value, QGraphicsScene, NoneType)
    #  writes the data member QGraphicsScene * QChartViewPrivate::m_scene
    self.uglySide.call(
        'ritual_set_17QChartViewPrivate7m_scene', self._addressOf(value),
    )

  @m_chart.SET
  def _setM_chart(self, value: QChart) -> None:
    """
    Writes Qt's data member 'QChart * QChartViewPrivate::m_chart'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QChart
    if not isinstance(value, (QChart, NoneType)):
      raise TypeException('m_chart', value, QChart, NoneType)
    #  writes the data member QChart * QChartViewPrivate::m_chart
    self.uglySide.call(
        'ritual_set_17QChartViewPrivate7m_chart', self._addressOf(value),
    )

  @m_rubberBandOrigin.SET
  def _setM_rubberBandOrigin(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QChartViewPrivate::m_rubberBandOrigin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_rubberBandOrigin', value, QPoint)
    #  writes the data member QPoint QChartViewPrivate::m_rubberBandOrigin
    self.uglySide.call(
        'ritual_set_17QChartViewPrivate18m_rubberBandOrigin',
        self._valueOf(value),
    )

  @m_rubberBand.SET
  def _setM_rubberBand(self, value: QRubberBand) -> None:
    """
    Writes Qt's data member 'QRubberBand * QChartViewPrivate::m_rubberBand'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QRubberBand
    if not isinstance(value, (QRubberBand, NoneType)):
      raise TypeException('m_rubberBand', value, QRubberBand, NoneType)
    #  writes the data member QRubberBand * QChartViewPrivate::m_rubberBand
    self.uglySide.call(
        'ritual_set_17QChartViewPrivate12m_rubberBand',
        self._addressOf(value),
    )

  @m_rubberBandFlags.SET
  def _setM_rubberBandFlags(self, value: QChartView.RubberBands) -> None:
    """
    Writes Qt's data member 'QChartView::RubberBands
    QChartViewPrivate::m_rubberBandFlags'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QChartView.RubberBands):
      raise TypeException('m_rubberBandFlags', value, QChartView.RubberBands)
    #  writes the data member QChartView::RubberBands
    #      QChartViewPrivate::m_rubberBandFlags
    self.uglySide.call(
        'ritual_set_17QChartViewPrivate17m_rubberBandFlags', value.value,
    )

  @overload(QChart)
  @overload(NoneType)
  def setChart(self, chart: Optional[QChart]) -> None:
    """
    Calls Qt's 'void QChartViewPrivate::setChart(QChart *chart)'.

    Qt's own words: https://doc.qt.io/qt-6/qchartviewprivate.html#setChart

    Parameters
    ----------

    chart : Optional[QChart]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QChartViewPrivate::setChart(QChart *chart)
    self.uglySide.call(
        'ritual_ZN17QChartViewPrivate8setChartEP6QChart',
        self._addressOf(chart),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QChartViewPrivate:
    """
    Gives a new QChartViewPrivate made by Qt's copy constructor: a C++
    QChartViewPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QChartViewPrivate(self)

  def __deepcopy__(self, memo: dict) -> QChartViewPrivate:
    """As '__copy__': C++ copies a QChartViewPrivate whole."""
    return QChartViewPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QChartView)
  @overload(NoneType)
  @overload(QChartView, QChart)
  @overload(QChartView, NoneType)
  @overload(NoneType, QChart)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      q: Optional[QChartView],
      chart: Optional[QChart] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QChartViewPrivate::QChartViewPrivate(QChartView *q, QChart *chart)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qchartviewprivate.html#QChartViewPrivate

    Parameters
    ----------

    q : Optional[QChartView]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    chart : Optional[QChart]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QChartViewPrivate::QChartViewPrivate(QChartView *q, QChart *chart)
    self._noteCreation(QChartViewPrivate, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN17QChartViewPrivateC1EP10QChartViewP6QChart',
        self._addressOf(q), self._addressOf(chart),
    ))

  @overload(THIS)
  def __init__(self, other: QChartViewPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QChartViewPrivate::QChartViewPrivate(const QChartViewPrivate &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qchartviewprivate.html#QChartViewPrivate

    Parameters
    ----------

    other : QChartViewPrivate
      Passed on as a value: Qt reads the C++ QChartViewPrivate, which stays
      Python's own.
    """
    #  QChartViewPrivate::QChartViewPrivate(const QChartViewPrivate &other)
    self._noteCreation(QChartViewPrivate, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN17QChartViewPrivateC1ERKS_',
        self._valueOf(other),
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

  def resize(self) -> None:
    """
    Calls Qt's 'void QChartViewPrivate::resize()'.

    Qt's own words: https://doc.qt.io/qt-6/qchartviewprivate.html#resize
    """
    #  void QChartViewPrivate::resize()
    self.uglySide.call('ritual_ZN17QChartViewPrivate6resizeEv')
