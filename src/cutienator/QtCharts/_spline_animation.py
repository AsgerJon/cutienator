"""
SplineAnimation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/splineanimation_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means SplineAnimation to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QAbstractAnimation, QList
from . import XYAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEasingCurve, QPointF, QVariant
  from . import SplineChartItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEasingCurve = WAIT['QEasingCurve']
  QPointF = WAIT['QPointF']
  QVariant = WAIT['QVariant']
  SplineChartItem = WAIT['SplineChartItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class SplineAnimation(XYAnimation):
  """
  The cute side of Qt's SplineAnimation: a plain Python object standing in
  front of one C++ SplineAnimation.

  It is built on the cute 'XYAnimation', as Qt's SplineAnimation is built on
  Qt's XYAnimation, and has everything that class has.

  What exists
  -----------

  Every function of Qt's SplineAnimation that has a ritual and that Python
  can call so far, 4 names in all: 'setup', 'interpolated',
  'updateCurrentValue', 'updateState'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's SplineAnimation that Python can
  read are attributes, 2 in all: 'm_item', 'm_valid'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'SplineAnimation::~SplineAnimation()': the destructor: Python never
    removes a C++ SplineAnimation.

  What to expect
  --------------

  - The C++ SplineAnimation is created at the first use, not by
    'SplineAnimation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ SplineAnimation.
  - Qt tells when it has removed the C++ SplineAnimation. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'SplineAnimation'

  #  A C++ SplineAnimation Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_SplineAnimation'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's SplineAnimation, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_item = Field()
  m_valid = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_item.GET
  def _getM_item(self) -> Optional[SplineChartItem]:
    """
    Reads Qt's data member 'SplineChartItem * SplineAnimation::m_item'.
    """
    #  reads the data member SplineChartItem * SplineAnimation::m_item
    address = self.uglySide.call('ritual_get_15SplineAnimation6m_item')
    from . import SplineChartItem
    return SplineChartItem._cuteAt(address)

  @m_valid.GET
  def _getM_valid(self) -> bool:
    """
    Reads Qt's data member 'bool SplineAnimation::m_valid'.
    """
    #  reads the data member bool SplineAnimation::m_valid
    return self.uglySide.call('ritual_get_15SplineAnimation7m_valid')

  @overload(QVariant, QVariant, float)
  def interpolated(
      self,
      start: QVariant,
      end: QVariant,
      progress: float,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant SplineAnimation::interpolated(const QVariant &start,
    const QVariant &end, qreal progress) const'.

    Qt's own words: https://doc.qt.io/qt-6/splineanimation.html#interpolated

    Parameters
    ----------

    start : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    end : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    progress : float
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant SplineAnimation::interpolated(const QVariant &start, const
    #      QVariant &end, qreal progress) const
    ritual = 'ritual_ZNK15SplineAnimation12interpolatedERK8QVariantS2_d'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK15SplineAnimation12interpolatedERK8QVariantS2_d')
    address = self.uglySide.call(
        ritual, self._valueOf(start), self._valueOf(end), progress,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_item.SET
  def _setM_item(self, value: SplineChartItem) -> None:
    """
    Writes Qt's data member 'SplineChartItem * SplineAnimation::m_item'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import SplineChartItem
    if not isinstance(value, (SplineChartItem, NoneType)):
      raise TypeException('m_item', value, SplineChartItem, NoneType)
    #  writes the data member SplineChartItem * SplineAnimation::m_item
    self.uglySide.call(
        'ritual_set_15SplineAnimation6m_item', self._addressOf(value),
    )

  @m_valid.SET
  def _setM_valid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool SplineAnimation::m_valid'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_valid', value, bool)
    #  writes the data member bool SplineAnimation::m_valid
    self.uglySide.call('ritual_set_15SplineAnimation7m_valid', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(SplineChartItem, int, QEasingCurve)
  @overload(NoneType, int, QEasingCurve)
  def __init__(
      self,
      item: Optional[SplineChartItem],
      duration: int,
      curve: QEasingCurve,
  ) -> None:
    """
    Notes what was given, for Qt's
    'SplineAnimation::SplineAnimation(SplineChartItem *item, int duration,
    QEasingCurve &curve)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/splineanimation.html#SplineAnimation

    Parameters
    ----------

    item : Optional[SplineChartItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    duration : int
      Passed on as it is.

    curve : QEasingCurve
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  SplineAnimation::SplineAnimation(SplineChartItem *item, int duration,
    #      QEasingCurve &curve)
    self._noteCreation(SplineAnimation, lambda: Rituals.callFrom(
        'QtCharts',
        'ritual_ZN15SplineAnimationC1EP15SplineChartItemiR12QEasingCurve',
        self._addressOf(item), duration, self._addressOf(curve),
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

  @overload(QList[QPointF], QList[QPointF], QList[QPointF], QList[QPointF])
  @overload(
      QList[QPointF], QList[QPointF], QList[QPointF], QList[QPointF], int,
  )
  def setup(
      self,
      oldPoints: QList[QPointF],
      newPoints: QList[QPointF],
      oldContorlPoints: QList[QPointF],
      newControlPoints: QList[QPointF],
      index: int = -1,
  ) -> None:
    """
    Calls Qt's 'void SplineAnimation::setup(const QList<QPointF> &oldPoints,
    const QList<QPointF> &newPoints, const QList<QPointF> &oldContorlPoints,
    const QList<QPointF> &newControlPoints, int index)'.

    Qt's own words: https://doc.qt.io/qt-6/splineanimation.html#setup

    Parameters
    ----------

    oldPoints : QList[QPointF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    newPoints : QList[QPointF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    oldContorlPoints : QList[QPointF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    newControlPoints : QList[QPointF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    index : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  void SplineAnimation::setup(const QList<QPointF> &oldPoints, const
    #      QList<QPointF> &newPoints, const QList<QPointF> &oldContorlPoints,
    #      const QList<QPointF> &newControlPoints, int index)
    self.uglySide.call(
        'ritual_ZN15SplineAnimation5setupERK5QListI7QPointFES4_S4_S4_i',
        self._valueOf(oldPoints), self._valueOf(newPoints),
        self._valueOf(oldContorlPoints), self._valueOf(newControlPoints),
        index,
    )

  @overload(QVariant)
  def updateCurrentValue(self, value: QVariant) -> None:
    """
    Calls Qt's 'void SplineAnimation::updateCurrentValue(const QVariant
    &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/splineanimation.html#updateCurrentValue

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void SplineAnimation::updateCurrentValue(const QVariant &value)
    ritual = 'ritual_ZN15SplineAnimation18updateCurrentValueERK8QVariant'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15SplineAnimation18updateCurrentValueERK8QVariant')
    self.uglySide.call(ritual, self._valueOf(value))

  @overload(QAbstractAnimation.State, QAbstractAnimation.State)
  def updateState(
      self,
      newState: QAbstractAnimation.State,
      oldState: QAbstractAnimation.State,
  ) -> None:
    """
    Calls Qt's 'void SplineAnimation::updateState(QAbstractAnimation::State
    newState, QAbstractAnimation::State oldState)'.

    Qt's own words: https://doc.qt.io/qt-6/splineanimation.html#updateState

    Parameters
    ----------

    newState : QAbstractAnimation.State
      Passed on as its number.

    oldState : QAbstractAnimation.State
      Passed on as its number.
    """
    #  void SplineAnimation::updateState(QAbstractAnimation::State newState,
    #      QAbstractAnimation::State oldState)
    ritual = (
        'ritual_ZN15SplineAnimation11updateStateEN18QAbstractAnimation5Stat'
        'eES1_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15SplineAnimation11updateStateEN18QAbstractAnimatio'
          'n5StateES1_')
    self.uglySide.call(ritual, newState.value, oldState.value)
