"""
AxisAnimation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/axisanimation_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means AxisAnimation to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import ChartAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEasingCurve, QPointF, QVariant
  from . import ChartAxisElement
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  ChartAxisElement = WAIT['ChartAxisElement']
  QEasingCurve = WAIT['QEasingCurve']
  QPointF = WAIT['QPointF']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class AxisAnimation(ChartAnimation):
  """
  The cute side of Qt's AxisAnimation: a plain Python object standing in
  front of one C++ AxisAnimation.

  It is built on the cute 'ChartAnimation', as Qt's AxisAnimation is built on
  Qt's ChartAnimation, and has everything that class has.

  What exists
  -----------

  Every function of Qt's AxisAnimation that has a ritual and that Python can
  call so far, 5 names in all: 'setAnimationType', 'setAnimationPoint',
  'setValues', 'interpolated', 'updateCurrentValue'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's AxisAnimation
  that Python can read are attributes, 3 in all: 'm_axis', 'm_type',
  'm_point'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'AxisAnimation::~AxisAnimation()': the destructor: Python never
    removes a C++ AxisAnimation.

  What to expect
  --------------

  - The C++ AxisAnimation is created at the first use, not by
    'AxisAnimation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ AxisAnimation.
  - Qt tells when it has removed the C++ AxisAnimation. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside AxisAnimation, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Animation(CuteNum):
    """
    The enum 'AxisAnimation::Animation' of Qt, with the 5 names Qt gives in
    it.
    """

    DefaultAnimation = Kee[int](0)
    ZoomOutAnimation = Kee[int](1)
    ZoomInAnimation = Kee[int](2)
    MoveForwardAnimation = Kee[int](3)
    MoveBackwordAnimation = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'AxisAnimation'

  #  A C++ AxisAnimation Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_AxisAnimation'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's AxisAnimation, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_axis = Field()
  m_type = Field()
  m_point = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_axis.GET
  def _getM_axis(self) -> Optional[ChartAxisElement]:
    """
    Reads Qt's data member 'ChartAxisElement * AxisAnimation::m_axis'.
    """
    #  reads the data member ChartAxisElement * AxisAnimation::m_axis
    address = self.uglySide.call('ritual_get_13AxisAnimation6m_axis')
    from . import ChartAxisElement
    return ChartAxisElement._cuteAt(address)

  @m_type.GET
  def _getM_type(self) -> Animation:
    """
    Reads Qt's data member 'AxisAnimation::Animation AxisAnimation::m_type'.
    """
    #  reads the data member Animation AxisAnimation::m_type
    return AxisAnimation.Animation(self.uglySide.call(
        'ritual_get_13AxisAnimation6m_type',
    ))

  @m_point.GET
  def _getM_point(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF AxisAnimation::m_point' in place: what it
    gives stands for the member itself, and a change made through it changes
    this AxisAnimation. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF AxisAnimation::m_point
    address = self.uglySide.call('ritual_get_13AxisAnimation7m_point')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @overload(QVariant, QVariant, float)
  def interpolated(
      self,
      from_: QVariant,
      to: QVariant,
      progress: float,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant AxisAnimation::interpolated(const QVariant &from,
    const QVariant &to, qreal progress) const'.

    Qt's own words: https://doc.qt.io/qt-6/axisanimation.html#interpolated

    Parameters
    ----------

    from_ : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    to : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    progress : float
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant AxisAnimation::interpolated(const QVariant &from, const
    #      QVariant &to, qreal progress) const
    ritual = 'ritual_ZNK13AxisAnimation12interpolatedERK8QVariantS2_d'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13AxisAnimation12interpolatedERK8QVariantS2_d'
    address = self.uglySide.call(
        ritual, self._valueOf(from_), self._valueOf(to), progress,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_axis.SET
  def _setM_axis(self, value: ChartAxisElement) -> None:
    """
    Writes Qt's data member 'ChartAxisElement * AxisAnimation::m_axis'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import ChartAxisElement
    if not isinstance(value, (ChartAxisElement, NoneType)):
      raise TypeException('m_axis', value, ChartAxisElement, NoneType)
    #  writes the data member ChartAxisElement * AxisAnimation::m_axis
    self.uglySide.call(
        'ritual_set_13AxisAnimation6m_axis', self._addressOf(value),
    )

  @m_type.SET
  def _setM_type(self, value: Animation) -> None:
    """
    Writes Qt's data member 'AxisAnimation::Animation AxisAnimation::m_type'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, AxisAnimation.Animation):
      raise TypeException('m_type', value, AxisAnimation.Animation)
    #  writes the data member Animation AxisAnimation::m_type
    self.uglySide.call('ritual_set_13AxisAnimation6m_type', value.value)

  @m_point.SET
  def _setM_point(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF AxisAnimation::m_point'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_point', value, QPointF)
    #  writes the data member QPointF AxisAnimation::m_point
    self.uglySide.call(
        'ritual_set_13AxisAnimation7m_point',
        self._valueOf(value, 'QPointF'),
    )

  @overload(Animation)
  def setAnimationType(self, type: Animation) -> None:
    """
    Calls Qt's 'void AxisAnimation::setAnimationType(Animation type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisanimation.html#setAnimationType

    Parameters
    ----------

    type : Animation
      Passed on as its number.
    """
    #  void AxisAnimation::setAnimationType(Animation type)
    self.uglySide.call(
        'ritual_ZN13AxisAnimation16setAnimationTypeENS_9AnimationE',
        type.value,
    )

  @overload(QPointF)
  def setAnimationPoint(self, point: QPointF) -> None:
    """
    Calls Qt's 'void AxisAnimation::setAnimationPoint(const QPointF &point)'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisanimation.html#setAnimationPoint

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void AxisAnimation::setAnimationPoint(const QPointF &point)
    self.uglySide.call(
        'ritual_ZN13AxisAnimation17setAnimationPointERK7QPointF',
        self._valueOf(point, 'QPointF'),
    )

  @overload(QList[float], QList[float])
  def setValues(
      self,
      oldLayout: QList[float],
      newLayout: QList[float],
  ) -> QList[float]:
    """
    Calls Qt's 'void AxisAnimation::setValues(QList<qreal> &oldLayout, const
    QList<qreal> &newLayout)'.

    Qt's own words: https://doc.qt.io/qt-6/axisanimation.html#setValues

    Parameters
    ----------

    oldLayout : QList[float]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    newLayout : QList[float]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QList[float]
      What Qt left in 'oldLayout', in that order.
    """
    #  void AxisAnimation::setValues(QList<qreal> &oldLayout, const
    #      QList<qreal> &newLayout)
    self.uglySide.call(
        'ritual_ZN13AxisAnimation9setValuesER5QListIdERKS1_',
        self._valueOf(oldLayout), self._valueOf(newLayout),
    )
    return oldLayout

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(ChartAxisElement, int, QEasingCurve)
  @overload(NoneType, int, QEasingCurve)
  def __init__(
      self,
      axis: Optional[ChartAxisElement],
      duration: int,
      curve: QEasingCurve,
  ) -> None:
    """
    Notes what was given, for Qt's
    'AxisAnimation::AxisAnimation(ChartAxisElement *axis, int duration,
    QEasingCurve &curve)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/axisanimation.html#AxisAnimation

    Parameters
    ----------

    axis : Optional[ChartAxisElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    duration : int
      Passed on as it is.

    curve : QEasingCurve
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  AxisAnimation::AxisAnimation(ChartAxisElement *axis, int duration,
    #      QEasingCurve &curve)
    self._noteCreation(AxisAnimation, lambda: Rituals.callFrom(
        'QtCharts',
        'ritual_ZN13AxisAnimationC1EP16ChartAxisElementiR12QEasingCurve',
        self._addressOf(axis), duration, self._addressOf(curve),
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

  @overload(QVariant)
  def updateCurrentValue(self, value: QVariant) -> None:
    """
    Calls Qt's 'void AxisAnimation::updateCurrentValue(const QVariant
    &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/axisanimation.html#updateCurrentValue

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void AxisAnimation::updateCurrentValue(const QVariant &value)
    ritual = 'ritual_ZN13AxisAnimation18updateCurrentValueERK8QVariant'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13AxisAnimation18updateCurrentValueERK8QVariant'
    self.uglySide.call(ritual, self._valueOf(value))
