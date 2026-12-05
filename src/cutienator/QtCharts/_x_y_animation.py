"""
XYAnimation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/xyanimation_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means XYAnimation to be private: it declares the class in a header it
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
from ..QtCore import QAbstractAnimation, QList
from . import ChartAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEasingCurve, QPointF, QVariant
  from . import XYChart
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEasingCurve = WAIT['QEasingCurve']
  QPointF = WAIT['QPointF']
  QVariant = WAIT['QVariant']
  XYChart = WAIT['XYChart']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class XYAnimation(ChartAnimation):
  """
  The cute side of Qt's XYAnimation: a plain Python object standing in front
  of one C++ XYAnimation.

  It is built on the cute 'ChartAnimation', as Qt's XYAnimation is built on
  Qt's ChartAnimation, and has everything that class has.

  What exists
  -----------

  Every function of Qt's XYAnimation that has a ritual and that Python can
  call so far, 6 names in all: 'setup', 'animationType', 'interpolated',
  'updateCurrentValue', 'updateState', 'chartItem'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's XYAnimation that
  Python can read are attributes, 6 in all: 'm_type', 'm_dirty', 'm_index',
  'm_item', 'm_oldPoints', 'm_newPoints'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'XYAnimation::~XYAnimation()': the destructor: Python never removes
    a C++ XYAnimation.

  What to expect
  --------------

  - The C++ XYAnimation is created at the first use, not by
    'XYAnimation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ XYAnimation.
  - Qt tells when it has removed the C++ XYAnimation. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

  #  The enums Qt writes inside XYAnimation, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Animation(CuteNum):
    """
    The enum 'XYAnimation::Animation' of Qt, with the 4 names Qt gives in it.
    """

    AddPointAnimation = Kee[int](0)
    RemovePointAnimation = Kee[int](1)
    ReplacePointAnimation = Kee[int](2)
    NewAnimation = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'XYAnimation'

  #  A C++ XYAnimation Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_XYAnimation'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's XYAnimation, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_type = Field()
  m_dirty = Field()
  m_index = Field()
  m_item = Field()
  m_oldPoints = Field()
  m_newPoints = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.GET
  def _getM_type(self) -> Animation:
    """
    Reads Qt's data member 'XYAnimation::Animation XYAnimation::m_type'.
    """
    #  reads the data member Animation XYAnimation::m_type
    return XYAnimation.Animation(self.uglySide.call(
        'ritual_get_11XYAnimation6m_type',
    ))

  @m_dirty.GET
  def _getM_dirty(self) -> bool:
    """
    Reads Qt's data member 'bool XYAnimation::m_dirty'.
    """
    #  reads the data member bool XYAnimation::m_dirty
    return self.uglySide.call('ritual_get_11XYAnimation7m_dirty')

  @m_index.GET
  def _getM_index(self) -> int:
    """
    Reads Qt's data member 'int XYAnimation::m_index'.
    """
    #  reads the data member int XYAnimation::m_index
    return self.uglySide.call('ritual_get_11XYAnimation7m_index')

  @m_item.GET
  def _getM_item(self) -> Optional[XYChart]:
    """
    Reads Qt's data member 'XYChart * XYAnimation::m_item'.
    """
    #  reads the data member XYChart * XYAnimation::m_item
    address = self.uglySide.call('ritual_get_11XYAnimation6m_item')
    from . import XYChart
    return XYChart._cuteAt(address)

  @m_oldPoints.GET
  def _getM_oldPoints(self) -> QList[QPointF]:
    """
    Reads Qt's data member 'QList<QPointF> XYAnimation::m_oldPoints' in
    place: what it gives stands for the member itself, and a change made
    through it changes this XYAnimation. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<QPointF> XYAnimation::m_oldPoints
    address = self.uglySide.call('ritual_get_11XYAnimation11m_oldPoints')
    from ..QtCore import QPointF
    return QList[QPointF]._cuteInside(address, self)

  @m_newPoints.GET
  def _getM_newPoints(self) -> QList[QPointF]:
    """
    Reads Qt's data member 'QList<QPointF> XYAnimation::m_newPoints' in
    place: what it gives stands for the member itself, and a change made
    through it changes this XYAnimation. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<QPointF> XYAnimation::m_newPoints
    address = self.uglySide.call('ritual_get_11XYAnimation11m_newPoints')
    from ..QtCore import QPointF
    return QList[QPointF]._cuteInside(address, self)

  def animationType(self) -> Animation:
    """
    Calls Qt's 'Animation XYAnimation::animationType() const'.

    Qt's own words: https://doc.qt.io/qt-6/xyanimation.html#animationType

    Returns
    -------

    Animation
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Animation(number)' gives.
    """
    #  Animation XYAnimation::animationType() const
    return XYAnimation.Animation(self.uglySide.call(
        'ritual_ZNK11XYAnimation13animationTypeEv',
    ))

  @overload(QVariant, QVariant, float)
  def interpolated(
      self,
      start: QVariant,
      end: QVariant,
      progress: float,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant XYAnimation::interpolated(const QVariant &start,
    const QVariant &end, qreal progress) const'.

    Qt's own words: https://doc.qt.io/qt-6/xyanimation.html#interpolated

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
    #  QVariant XYAnimation::interpolated(const QVariant &start, const
    #      QVariant &end, qreal progress) const
    ritual = 'ritual_ZNK11XYAnimation12interpolatedERK8QVariantS2_d'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11XYAnimation12interpolatedERK8QVariantS2_d'
    address = self.uglySide.call(
        ritual, self._valueOf(start), self._valueOf(end), progress,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.SET
  def _setM_type(self, value: Animation) -> None:
    """
    Writes Qt's data member 'XYAnimation::Animation XYAnimation::m_type'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, XYAnimation.Animation):
      raise TypeException('m_type', value, XYAnimation.Animation)
    #  writes the data member Animation XYAnimation::m_type
    self.uglySide.call('ritual_set_11XYAnimation6m_type', value.value)

  @m_dirty.SET
  def _setM_dirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool XYAnimation::m_dirty'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirty', value, bool)
    #  writes the data member bool XYAnimation::m_dirty
    self.uglySide.call('ritual_set_11XYAnimation7m_dirty', value)

  @m_index.SET
  def _setM_index(self, value: int) -> None:
    """
    Writes Qt's data member 'int XYAnimation::m_index'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_index', value, int)
    #  writes the data member int XYAnimation::m_index
    self.uglySide.call('ritual_set_11XYAnimation7m_index', value)

  @m_item.SET
  def _setM_item(self, value: XYChart) -> None:
    """
    Writes Qt's data member 'XYChart * XYAnimation::m_item'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import XYChart
    if not isinstance(value, (XYChart, NoneType)):
      raise TypeException('m_item', value, XYChart, NoneType)
    #  writes the data member XYChart * XYAnimation::m_item
    self.uglySide.call(
        'ritual_set_11XYAnimation6m_item', self._addressOf(value),
    )

  @m_oldPoints.SET
  def _setM_oldPoints(self, value: QList[QPointF]) -> None:
    """
    Writes Qt's data member 'QList<QPointF> XYAnimation::m_oldPoints'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if isinstance(value, (list, tuple)):
      value = QList[QPointF](value)
    if not isinstance(value, QList[QPointF]):
      raise TypeException('m_oldPoints', value, QList[QPointF])
    #  writes the data member QList<QPointF> XYAnimation::m_oldPoints
    self.uglySide.call(
        'ritual_set_11XYAnimation11m_oldPoints', self._valueOf(value),
    )

  @m_newPoints.SET
  def _setM_newPoints(self, value: QList[QPointF]) -> None:
    """
    Writes Qt's data member 'QList<QPointF> XYAnimation::m_newPoints'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if isinstance(value, (list, tuple)):
      value = QList[QPointF](value)
    if not isinstance(value, QList[QPointF]):
      raise TypeException('m_newPoints', value, QList[QPointF])
    #  writes the data member QList<QPointF> XYAnimation::m_newPoints
    self.uglySide.call(
        'ritual_set_11XYAnimation11m_newPoints', self._valueOf(value),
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

  @overload(XYChart, int, QEasingCurve)
  @overload(NoneType, int, QEasingCurve)
  def __init__(
      self,
      item: Optional[XYChart],
      duration: int,
      curve: QEasingCurve,
  ) -> None:
    """
    Notes what was given, for Qt's 'XYAnimation::XYAnimation(XYChart *item,
    int duration, QEasingCurve &curve)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/xyanimation.html#XYAnimation

    Parameters
    ----------

    item : Optional[XYChart]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    duration : int
      Passed on as it is.

    curve : QEasingCurve
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  XYAnimation::XYAnimation(XYChart *item, int duration, QEasingCurve
    #      &curve)
    self._noteCreation(XYAnimation, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN11XYAnimationC1EP7XYChartiR12QEasingCurve',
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

  @overload(QList[QPointF], QList[QPointF])
  @overload(QList[QPointF], QList[QPointF], int)
  def setup(
      self,
      oldPoints: QList[QPointF],
      newPoints: QList[QPointF],
      index: int = -1,
  ) -> None:
    """
    Calls Qt's 'void XYAnimation::setup(const QList<QPointF> &oldPoints,
    const QList<QPointF> &newPoints, int index)'.

    Qt's own words: https://doc.qt.io/qt-6/xyanimation.html#setup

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

    index : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  void XYAnimation::setup(const QList<QPointF> &oldPoints, const
    #      QList<QPointF> &newPoints, int index)
    self.uglySide.call(
        'ritual_ZN11XYAnimation5setupERK5QListI7QPointFES4_i',
        self._valueOf(oldPoints), self._valueOf(newPoints), index,
    )

  @overload(QVariant)
  def updateCurrentValue(self, value: QVariant) -> None:
    """
    Calls Qt's 'void XYAnimation::updateCurrentValue(const QVariant &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/xyanimation.html#updateCurrentValue

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void XYAnimation::updateCurrentValue(const QVariant &value)
    ritual = 'ritual_ZN11XYAnimation18updateCurrentValueERK8QVariant'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11XYAnimation18updateCurrentValueERK8QVariant'
    self.uglySide.call(ritual, self._valueOf(value))

  @overload(QAbstractAnimation.State, QAbstractAnimation.State)
  def updateState(
      self,
      newState: QAbstractAnimation.State,
      oldState: QAbstractAnimation.State,
  ) -> None:
    """
    Calls Qt's 'void XYAnimation::updateState(QAbstractAnimation::State
    newState, QAbstractAnimation::State oldState)'.

    Qt's own words: https://doc.qt.io/qt-6/xyanimation.html#updateState

    Parameters
    ----------

    newState : QAbstractAnimation.State
      Passed on as its number.

    oldState : QAbstractAnimation.State
      Passed on as its number.
    """
    #  void XYAnimation::updateState(QAbstractAnimation::State newState,
    #      QAbstractAnimation::State oldState)
    ritual = (
        'ritual_ZN11XYAnimation11updateStateEN18QAbstractAnimation5StateES1'
        '_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11XYAnimation11updateStateEN18QAbstractAnimation5St'
          'ateES1_')
    self.uglySide.call(ritual, newState.value, oldState.value)

  def chartItem(self) -> Optional[XYChart]:
    """
    Calls Qt's 'XYChart *XYAnimation::chartItem()'.

    Qt's own words: https://doc.qt.io/qt-6/xyanimation.html#chartItem

    Returns
    -------

    Optional[XYChart]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  XYChart *XYAnimation::chartItem()
    address = self.uglySide.call('ritual_ZN11XYAnimation9chartItemEv')
    from . import XYChart
    return XYChart._cuteAt(address)
