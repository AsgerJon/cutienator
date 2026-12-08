"""
CandlestickAnimation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/candlestickanimation_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means CandlestickAnimation to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEasingCurve, QMetaObject
  from . import Candlestick, CandlestickChartItem, ChartAnimation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  Candlestick = WAIT['Candlestick']
  CandlestickChartItem = WAIT['CandlestickChartItem']
  QEasingCurve = WAIT['QEasingCurve']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class CandlestickAnimation(QObject):
  """
  The cute side of Qt's CandlestickAnimation: a plain Python object standing
  in front of one C++ CandlestickAnimation.

  It is built on the cute 'QObject', as Qt's CandlestickAnimation is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's CandlestickAnimation that has a ritual and that
  Python can call so far, 8 names in all: 'metaObject', 'tr',
  'addCandlestick', 'candlestickAnimation', 'candlestickChangeAnimation',
  'setAnimationStart', 'stopAll', 'removeCandlestickAnimation'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  CandlestickAnimation that Python can read are attributes, 4 in all:
  'm_animations', 'm_item', 'm_animationDuration', 'm_animationCurve'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *CandlestickAnimation::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int CandlestickAnimation::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'CandlestickAnimation::~CandlestickAnimation()': the destructor:
    Python never removes a C++ CandlestickAnimation.

  What has no ritual
  ------------------

  2 of the 14 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ CandlestickAnimation is created at the first use, not by
    'CandlestickAnimation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ CandlestickAnimation.
  - Qt tells when it has removed the C++ CandlestickAnimation. Every call on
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
    Calls Qt's 'QString CandlestickAnimation::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/candlestickanimation.html#tr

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
    #  QString CandlestickAnimation::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN20CandlestickAnimation2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'CandlestickAnimation'

  #  A C++ CandlestickAnimation Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_CandlestickAnimation'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's CandlestickAnimation, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_animations = Field()
  m_item = Field()
  m_animationDuration = Field()
  m_animationCurve = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_animations.GET
  def _getM_animations(
      self,
  ) -> QHash[Candlestick, CandlestickBodyWicksAnimation]:
    """
    Reads Qt's data member 'QHash<Candlestick *,
    CandlestickBodyWicksAnimation *> CandlestickAnimation::m_animations' in
    place: what it gives stands for the member itself, and a change made
    through it changes this CandlestickAnimation. It keeps this object alive
    while it is held.
    """
    #  reads the data member QHash<Candlestick *,
    #      CandlestickBodyWicksAnimation *>
    #      CandlestickAnimation::m_animations
    address = self.uglySide.call(
        'ritual_get_20CandlestickAnimation12m_animations',
    )
    from . import CandlestickBodyWicksAnimation
    return QHash[Candlestick, CandlestickBodyWicksAnimation]._cuteInside(address, self)

  @m_item.GET
  def _getM_item(self) -> Optional[CandlestickChartItem]:
    """
    Reads Qt's data member 'CandlestickChartItem *
    CandlestickAnimation::m_item'.
    """
    #  reads the data member CandlestickChartItem *
    #      CandlestickAnimation::m_item
    address = self.uglySide.call('ritual_get_20CandlestickAnimation6m_item')
    from . import CandlestickChartItem
    return CandlestickChartItem._cuteAt(address)

  @m_animationDuration.GET
  def _getM_animationDuration(self) -> int:
    """
    Reads Qt's data member 'int CandlestickAnimation::m_animationDuration'.
    """
    #  reads the data member int CandlestickAnimation::m_animationDuration
    return self.uglySide.call(
        'ritual_get_20CandlestickAnimation19m_animationDuration',
    )

  @m_animationCurve.GET
  def _getM_animationCurve(self) -> QEasingCurve:
    """
    Reads Qt's data member 'QEasingCurve
    CandlestickAnimation::m_animationCurve' in place: what it gives stands
    for the member itself, and a change made through it changes this
    CandlestickAnimation. It keeps this object alive while it is held.
    """
    #  reads the data member QEasingCurve
    #      CandlestickAnimation::m_animationCurve
    address = self.uglySide.call(
        'ritual_get_20CandlestickAnimation16m_animationCurve',
    )
    from ..QtCore import QEasingCurve
    return QEasingCurve._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *CandlestickAnimation::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/candlestickanimation.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *CandlestickAnimation::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20CandlestickAnimation10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_animations.SET
  def _setM_animations(
      self,
      value: QHash[Candlestick, CandlestickBodyWicksAnimation],
  ) -> None:
    """
    Writes Qt's data member 'QHash<Candlestick *,
    CandlestickBodyWicksAnimation *> CandlestickAnimation::m_animations'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import CandlestickBodyWicksAnimation
    if isinstance(value, (list, tuple)):
      value = QHash[Candlestick, CandlestickBodyWicksAnimation](value)
    if not isinstance(value, QHash[Candlestick, CandlestickBodyWicksAnimation]):
      raise TypeException(
          'm_animations', value, QHash[Candlestick, CandlestickBodyWicksAnimation])
    #  writes the data member QHash<Candlestick *,
    #      CandlestickBodyWicksAnimation *>
    #      CandlestickAnimation::m_animations
    self.uglySide.call(
        'ritual_set_20CandlestickAnimation12m_animations',
        self._valueOf(value),
    )

  @m_item.SET
  def _setM_item(self, value: CandlestickChartItem) -> None:
    """
    Writes Qt's data member 'CandlestickChartItem *
    CandlestickAnimation::m_item'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import CandlestickChartItem
    if not isinstance(value, (CandlestickChartItem, NoneType)):
      raise TypeException('m_item', value, CandlestickChartItem, NoneType)
    #  writes the data member CandlestickChartItem *
    #      CandlestickAnimation::m_item
    self.uglySide.call(
        'ritual_set_20CandlestickAnimation6m_item', self._addressOf(value),
    )

  @m_animationDuration.SET
  def _setM_animationDuration(self, value: int) -> None:
    """
    Writes Qt's data member 'int CandlestickAnimation::m_animationDuration'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_animationDuration', value, int)
    #  writes the data member int CandlestickAnimation::m_animationDuration
    self.uglySide.call(
        'ritual_set_20CandlestickAnimation19m_animationDuration', value,
    )

  @m_animationCurve.SET
  def _setM_animationCurve(self, value: QEasingCurve) -> None:
    """
    Writes Qt's data member 'QEasingCurve
    CandlestickAnimation::m_animationCurve'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QEasingCurve
    if not isinstance(value, QEasingCurve):
      raise TypeException('m_animationCurve', value, QEasingCurve)
    #  writes the data member QEasingCurve
    #      CandlestickAnimation::m_animationCurve
    self.uglySide.call(
        'ritual_set_20CandlestickAnimation16m_animationCurve',
        self._valueOf(value),
    )

  @overload(Candlestick)
  @overload(NoneType)
  def setAnimationStart(self, candlestick: Optional[Candlestick]) -> None:
    """
    Calls Qt's 'void CandlestickAnimation::setAnimationStart(Candlestick
    *candlestick)'.

    Qt's own words:
    https://doc.qt.io/qt-6/candlestickanimation.html#setAnimationStart

    Parameters
    ----------

    candlestick : Optional[Candlestick]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void CandlestickAnimation::setAnimationStart(Candlestick *candlestick)
    self.uglySide.call(
        'ritual_ZN20CandlestickAnimation17setAnimationStartEP11Candlestick',
        self._addressOf(candlestick),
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

  @overload(CandlestickChartItem, int, QEasingCurve)
  @overload(NoneType, int, QEasingCurve)
  def __init__(
      self,
      item: Optional[CandlestickChartItem],
      duration: int,
      curve: QEasingCurve,
  ) -> None:
    """
    Notes what was given, for Qt's
    'CandlestickAnimation::CandlestickAnimation(CandlestickChartItem *item,
    int duration, QEasingCurve &curve)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/candlestickanimation.html#CandlestickAnimation

    Parameters
    ----------

    item : Optional[CandlestickChartItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    duration : int
      Passed on as it is.

    curve : QEasingCurve
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  CandlestickAnimation::CandlestickAnimation(CandlestickChartItem *item,
    #      int duration, QEasingCurve &curve)
    self._noteCreation(CandlestickAnimation, lambda: Rituals.callFrom(
        'QtCharts',
        'ritual_ZN20CandlestickAnimationC1EP20CandlestickChartItemiR12QEasi'
        'ngCurve',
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

  @overload(Candlestick)
  @overload(NoneType)
  def addCandlestick(self, candlestick: Optional[Candlestick]) -> None:
    """
    Calls Qt's 'void CandlestickAnimation::addCandlestick(Candlestick
    *candlestick)'.

    Qt's own words:
    https://doc.qt.io/qt-6/candlestickanimation.html#addCandlestick

    Parameters
    ----------

    candlestick : Optional[Candlestick]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void CandlestickAnimation::addCandlestick(Candlestick *candlestick)
    self.uglySide.call(
        'ritual_ZN20CandlestickAnimation14addCandlestickEP11Candlestick',
        self._addressOf(candlestick),
    )

  @overload(Candlestick)
  @overload(NoneType)
  def candlestickAnimation(
      self,
      candlestick: Optional[Candlestick],
  ) -> Optional[ChartAnimation]:
    """
    Calls Qt's 'ChartAnimation
    *CandlestickAnimation::candlestickAnimation(Candlestick *candlestick)'.

    Qt's own words:
    https://doc.qt.io/qt-6/candlestickanimation.html#candlestickAnimation

    Parameters
    ----------

    candlestick : Optional[Candlestick]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[ChartAnimation]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ChartAnimation *CandlestickAnimation::candlestickAnimation(Candlestick
    #      *candlestick)
    address = self.uglySide.call(
        'ritual_ZN20CandlestickAnimation20candlestickAnimationEP11Candlesti'
        'ck',
        self._addressOf(candlestick),
    )
    from . import ChartAnimation
    return ChartAnimation._cuteAt(address)

  @overload(Candlestick)
  @overload(NoneType)
  def candlestickChangeAnimation(
      self,
      candlestick: Optional[Candlestick],
  ) -> Optional[ChartAnimation]:
    """
    Calls Qt's 'ChartAnimation
    *CandlestickAnimation::candlestickChangeAnimation(Candlestick
    *candlestick)'.

    Qt's own words:
    https://doc.qt.io/qt-6/candlestickanimation.html

    Parameters
    ----------

    candlestick : Optional[Candlestick]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[ChartAnimation]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ChartAnimation
    #      *CandlestickAnimation::candlestickChangeAnimation(Candlestick
    #      *candlestick)
    address = self.uglySide.call(
        'ritual_ZN20CandlestickAnimation26candlestickChangeAnimationEP11Can'
        'dlestick',
        self._addressOf(candlestick),
    )
    from . import ChartAnimation
    return ChartAnimation._cuteAt(address)

  def stopAll(self) -> None:
    """
    Calls Qt's 'void CandlestickAnimation::stopAll()'.

    Qt's own words: https://doc.qt.io/qt-6/candlestickanimation.html#stopAll
    """
    #  void CandlestickAnimation::stopAll()
    self.uglySide.call('ritual_ZN20CandlestickAnimation7stopAllEv')

  @overload(Candlestick)
  @overload(NoneType)
  def removeCandlestickAnimation(
      self,
      candlestick: Optional[Candlestick],
  ) -> None:
    """
    Calls Qt's 'void
    CandlestickAnimation::removeCandlestickAnimation(Candlestick
    *candlestick)'.

    Qt's own words:
    https://doc.qt.io/qt-6/candlestickanimation.html

    Parameters
    ----------

    candlestick : Optional[Candlestick]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void CandlestickAnimation::removeCandlestickAnimation(Candlestick
    #      *candlestick)
    self.uglySide.call(
        'ritual_ZN20CandlestickAnimation26removeCandlestickAnimationEP11Can'
        'dlestick',
        self._addressOf(candlestick),
    )
