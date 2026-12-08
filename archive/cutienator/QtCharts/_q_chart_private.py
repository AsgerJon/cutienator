"""
QChartPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/qchart_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QChartPrivate to be private: it declares the class in a header it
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
from . import QChart

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRectF
  from ..QtGui import QBrush, QFont, QPen
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QChartPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QChartPrivate: a plain Python object standing in
  front of one C++ QChartPrivate.

  C++ hands a QChartPrivate around as a copy, so every C++ QChartPrivate
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QChartPrivate that has a ritual and that Python can
  call so far, 9 names in all: 'defaultPen', 'defaultBrush', 'defaultFont',
  'init', 'zoomIn', 'zoomOut', 'zoomReset', 'isZoomed', 'scroll'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QChartPrivate that Python can read are attributes, 6 in all: 'q_ptr',
  'm_legend', 'm_dataset', 'm_presenter', 'm_themeManager', 'm_type'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QChartPrivate::~QChartPrivate()': the destructor: Python removes
    its C++ QChartPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QChartPrivate is created at the first use, not by
    'QChartPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QChartPrivate back gives a copy the ritual made for
    Python, in a new cute QChartPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def defaultPen() -> Optional[QPen]:
    """
    Calls Qt's 'QPen &QChartPrivate::defaultPen()'.

    Qt's own words: https://doc.qt.io/qt-6/qchartprivate.html#defaultPen

    Returns
    -------

    Optional[QPen]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QPen &QChartPrivate::defaultPen()
    address = Rituals.callFrom(
        'QtCharts', 'ritual_ZN13QChartPrivate10defaultPenEv',
    )
    from ..QtGui import QPen
    return QPen._cuteAt(address)

  @staticmethod
  def defaultBrush() -> Optional[QBrush]:
    """
    Calls Qt's 'QBrush &QChartPrivate::defaultBrush()'.

    Qt's own words: https://doc.qt.io/qt-6/qchartprivate.html#defaultBrush

    Returns
    -------

    Optional[QBrush]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QBrush &QChartPrivate::defaultBrush()
    address = Rituals.callFrom(
        'QtCharts', 'ritual_ZN13QChartPrivate12defaultBrushEv',
    )
    from ..QtGui import QBrush
    return QBrush._cuteAt(address)

  @staticmethod
  def defaultFont() -> Optional[QFont]:
    """
    Calls Qt's 'QFont &QChartPrivate::defaultFont()'.

    Qt's own words: https://doc.qt.io/qt-6/qchartprivate.html#defaultFont

    Returns
    -------

    Optional[QFont]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QFont &QChartPrivate::defaultFont()
    address = Rituals.callFrom(
        'QtCharts', 'ritual_ZN13QChartPrivate11defaultFontEv',
    )
    from ..QtGui import QFont
    return QFont._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QChartPrivate'

  #  Qt's '~QChartPrivate()'. Naming it makes this a value class: Python owns
  #  every C++ QChartPrivate behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QChartPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QChartPrivate, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  q_ptr = Field()
  m_legend = Field()
  m_dataset = Field()
  m_presenter = Field()
  m_themeManager = Field()
  m_type = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QChart]:
    """
    Reads Qt's data member 'QChart * QChartPrivate::q_ptr'.
    """
    #  reads the data member QChart * QChartPrivate::q_ptr
    address = self.uglySide.call('ritual_get_13QChartPrivate5q_ptr')
    return QChart._cuteAt(address)

  @m_legend.GET
  def _getM_legend(self) -> Optional[QLegend]:
    """
    Reads Qt's data member 'QLegend * QChartPrivate::m_legend'.
    """
    #  reads the data member QLegend * QChartPrivate::m_legend
    address = self.uglySide.call('ritual_get_13QChartPrivate8m_legend')
    from . import QLegend
    return QLegend._cuteAt(address)

  @m_dataset.GET
  def _getM_dataset(self) -> Optional[ChartDataSet]:
    """
    Reads Qt's data member 'ChartDataSet * QChartPrivate::m_dataset'.
    """
    #  reads the data member ChartDataSet * QChartPrivate::m_dataset
    address = self.uglySide.call('ritual_get_13QChartPrivate9m_dataset')
    from . import ChartDataSet
    return ChartDataSet._cuteAt(address)

  @m_presenter.GET
  def _getM_presenter(self) -> Optional[ChartPresenter]:
    """
    Reads Qt's data member 'ChartPresenter * QChartPrivate::m_presenter'.
    """
    #  reads the data member ChartPresenter * QChartPrivate::m_presenter
    address = self.uglySide.call('ritual_get_13QChartPrivate11m_presenter')
    from . import ChartPresenter
    return ChartPresenter._cuteAt(address)

  @m_themeManager.GET
  def _getM_themeManager(self) -> Optional[ChartThemeManager]:
    """
    Reads Qt's data member 'ChartThemeManager *
    QChartPrivate::m_themeManager'.
    """
    #  reads the data member ChartThemeManager *
    #      QChartPrivate::m_themeManager
    address = self.uglySide.call(
        'ritual_get_13QChartPrivate14m_themeManager',
    )
    from . import ChartThemeManager
    return ChartThemeManager._cuteAt(address)

  @m_type.GET
  def _getM_type(self) -> QChart.ChartType:
    """
    Reads Qt's data member 'QChart::ChartType QChartPrivate::m_type'.
    """
    #  reads the data member QChart::ChartType QChartPrivate::m_type
    return QChart.ChartType(self.uglySide.call(
        'ritual_get_13QChartPrivate6m_type',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QChart) -> None:
    """
    Writes Qt's data member 'QChart * QChartPrivate::q_ptr'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QChart, NoneType)):
      raise TypeException('q_ptr', value, QChart, NoneType)
    #  writes the data member QChart * QChartPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_13QChartPrivate5q_ptr', self._addressOf(value),
    )

  @m_legend.SET
  def _setM_legend(self, value: QLegend) -> None:
    """
    Writes Qt's data member 'QLegend * QChartPrivate::m_legend'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QLegend
    if not isinstance(value, (QLegend, NoneType)):
      raise TypeException('m_legend', value, QLegend, NoneType)
    #  writes the data member QLegend * QChartPrivate::m_legend
    self.uglySide.call(
        'ritual_set_13QChartPrivate8m_legend', self._addressOf(value),
    )

  @m_dataset.SET
  def _setM_dataset(self, value: ChartDataSet) -> None:
    """
    Writes Qt's data member 'ChartDataSet * QChartPrivate::m_dataset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import ChartDataSet
    if not isinstance(value, (ChartDataSet, NoneType)):
      raise TypeException('m_dataset', value, ChartDataSet, NoneType)
    #  writes the data member ChartDataSet * QChartPrivate::m_dataset
    self.uglySide.call(
        'ritual_set_13QChartPrivate9m_dataset', self._addressOf(value),
    )

  @m_presenter.SET
  def _setM_presenter(self, value: ChartPresenter) -> None:
    """
    Writes Qt's data member 'ChartPresenter * QChartPrivate::m_presenter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import ChartPresenter
    if not isinstance(value, (ChartPresenter, NoneType)):
      raise TypeException('m_presenter', value, ChartPresenter, NoneType)
    #  writes the data member ChartPresenter * QChartPrivate::m_presenter
    self.uglySide.call(
        'ritual_set_13QChartPrivate11m_presenter', self._addressOf(value),
    )

  @m_themeManager.SET
  def _setM_themeManager(self, value: ChartThemeManager) -> None:
    """
    Writes Qt's data member 'ChartThemeManager *
    QChartPrivate::m_themeManager'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import ChartThemeManager
    if not isinstance(value, (ChartThemeManager, NoneType)):
      raise TypeException(
          'm_themeManager', value, ChartThemeManager, NoneType)
    #  writes the data member ChartThemeManager *
    #      QChartPrivate::m_themeManager
    self.uglySide.call(
        'ritual_set_13QChartPrivate14m_themeManager', self._addressOf(value),
    )

  @m_type.SET
  def _setM_type(self, value: QChart.ChartType) -> None:
    """
    Writes Qt's data member 'QChart::ChartType QChartPrivate::m_type'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QChart.ChartType):
      raise TypeException('m_type', value, QChart.ChartType)
    #  writes the data member QChart::ChartType QChartPrivate::m_type
    self.uglySide.call('ritual_set_13QChartPrivate6m_type', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QChartPrivate:
    """
    Gives a new QChartPrivate made by Qt's copy constructor: a C++
    QChartPrivate of its own, which Python owns, holding what this one holds.
    """
    return QChartPrivate(self)

  def __deepcopy__(self, memo: dict) -> QChartPrivate:
    """As '__copy__': C++ copies a QChartPrivate whole."""
    return QChartPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QChart, QChart.ChartType)
  @overload(NoneType, QChart.ChartType)
  def __init__(self, q: Optional[QChart], type: QChart.ChartType) -> None:
    """
    Notes what was given, for Qt's 'QChartPrivate::QChartPrivate(QChart *q,
    QChart::ChartType type)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qchartprivate.html#QChartPrivate

    Parameters
    ----------

    q : Optional[QChart]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : QChart.ChartType
      Passed on as its number.
    """
    #  QChartPrivate::QChartPrivate(QChart *q, QChart::ChartType type)
    self._noteCreation(QChartPrivate, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN13QChartPrivateC1EP6QChartNS0_9ChartTypeE',
        self._addressOf(q), type.value,
    ))

  @overload(THIS)
  def __init__(self, other: QChartPrivate) -> None:
    """
    Notes what was given, for Qt's 'QChartPrivate::QChartPrivate(const
    QChartPrivate &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qchartprivate.html#QChartPrivate

    Parameters
    ----------

    other : QChartPrivate
      Passed on as a value: Qt reads the C++ QChartPrivate, which stays
      Python's own.
    """
    #  QChartPrivate::QChartPrivate(const QChartPrivate &other)
    self._noteCreation(QChartPrivate, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN13QChartPrivateC1ERKS_', self._valueOf(other),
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

  def init(self) -> None:
    """
    Calls Qt's 'void QChartPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qchartprivate.html#init
    """
    #  void QChartPrivate::init()
    self.uglySide.call('ritual_ZN13QChartPrivate4initEv')

  @overload(float)
  def zoomIn(self, factor: float) -> None:
    """
    Calls Qt's 'void QChartPrivate::zoomIn(qreal factor)'.

    Qt's own words: https://doc.qt.io/qt-6/qchartprivate.html#zoomIn

    Parameters
    ----------

    factor : float
      Passed on as it is.
    """
    #  void QChartPrivate::zoomIn(qreal factor)
    self.uglySide.call('ritual_ZN13QChartPrivate6zoomInEd', factor)

  @overload(QRectF)
  def zoomIn(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QChartPrivate::zoomIn(const QRectF &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qchartprivate.html#zoomIn

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QChartPrivate::zoomIn(const QRectF &rect)
    self.uglySide.call(
        'ritual_ZN13QChartPrivate6zoomInERK6QRectF', self._valueOf(rect),
    )

  @overload(float)
  def zoomOut(self, factor: float) -> None:
    """
    Calls Qt's 'void QChartPrivate::zoomOut(qreal factor)'.

    Qt's own words: https://doc.qt.io/qt-6/qchartprivate.html#zoomOut

    Parameters
    ----------

    factor : float
      Passed on as it is.
    """
    #  void QChartPrivate::zoomOut(qreal factor)
    self.uglySide.call('ritual_ZN13QChartPrivate7zoomOutEd', factor)

  def zoomReset(self) -> None:
    """
    Calls Qt's 'void QChartPrivate::zoomReset()'.

    Qt's own words: https://doc.qt.io/qt-6/qchartprivate.html#zoomReset
    """
    #  void QChartPrivate::zoomReset()
    self.uglySide.call('ritual_ZN13QChartPrivate9zoomResetEv')

  def isZoomed(self) -> bool:
    """
    Calls Qt's 'bool QChartPrivate::isZoomed()'.

    Qt's own words: https://doc.qt.io/qt-6/qchartprivate.html#isZoomed
    """
    #  bool QChartPrivate::isZoomed()
    return self.uglySide.call('ritual_ZN13QChartPrivate8isZoomedEv')

  @overload(float, float)
  def scroll(self, dx: float, dy: float) -> None:
    """
    Calls Qt's 'void QChartPrivate::scroll(qreal dx, qreal dy)'.

    Qt's own words: https://doc.qt.io/qt-6/qchartprivate.html#scroll

    Parameters
    ----------

    dx : float
      Passed on as it is.

    dy : float
      Passed on as it is.
    """
    #  void QChartPrivate::scroll(qreal dx, qreal dy)
    self.uglySide.call('ritual_ZN13QChartPrivate6scrollEdd', dx, dy)
