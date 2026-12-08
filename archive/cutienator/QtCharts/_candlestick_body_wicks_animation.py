"""
CandlestickBodyWicksAnimation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/candlestickbodywicksanimation_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means CandlestickBodyWicksAnimation to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QHash
from . import ChartAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEasingCurve, QMetaObject, QVariant
  from . import Candlestick, CandlestickAnimation, CandlestickData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  Candlestick = WAIT['Candlestick']
  CandlestickAnimation = WAIT['CandlestickAnimation']
  CandlestickData = WAIT['CandlestickData']
  QEasingCurve = WAIT['QEasingCurve']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class CandlestickBodyWicksAnimation(ChartAnimation):
  """
  The cute side of Qt's CandlestickBodyWicksAnimation: a plain Python object
  standing in front of one C++ CandlestickBodyWicksAnimation.

  It is built on the cute 'ChartAnimation', as Qt's
  CandlestickBodyWicksAnimation is built on Qt's ChartAnimation, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's CandlestickBodyWicksAnimation that has a ritual and
  that Python can call so far, 7 names in all: 'metaObject', 'tr', 'setup',
  'setStartData', 'setEndData', 'updateCurrentValue', 'interpolated'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  CandlestickBodyWicksAnimation that Python can read are attributes, 3 in
  all: 'm_candlestick', 'm_candlestickAnimation', 'm_changeAnimation'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *CandlestickBodyWicksAnimation::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int CandlestickBodyWicksAnimation::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'CandlestickBodyWicksAnimation::~CandlestickBodyWicksAnimation()':
    the destructor: Python never removes a C++ CandlestickBodyWicksAnimation.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ CandlestickBodyWicksAnimation is created at the first use, not by
    'CandlestickBodyWicksAnimation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ CandlestickBodyWicksAnimation.
  - Qt tells when it has removed the C++ CandlestickBodyWicksAnimation. Every
    call on the cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString CandlestickBodyWicksAnimation::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/candlestickbodywicksanimation.html#tr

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
    #  QString CandlestickBodyWicksAnimation::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN29CandlestickBodyWicksAnimation2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'CandlestickBodyWicksAnimation'

  #  A C++ CandlestickBodyWicksAnimation Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_CandlestickBodyWicksAnimation'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's CandlestickBodyWicksAnimation, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_candlestick = Field()
  m_candlestickAnimation = Field()
  m_changeAnimation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_candlestick.GET
  def _getM_candlestick(self) -> Optional[Candlestick]:
    """
    Reads Qt's data member 'Candlestick *
    CandlestickBodyWicksAnimation::m_candlestick'.
    """
    #  reads the data member Candlestick *
    #      CandlestickBodyWicksAnimation::m_candlestick
    address = self.uglySide.call(
        'ritual_get_29CandlestickBodyWicksAnimation13m_candlestick',
    )
    from . import Candlestick
    return Candlestick._cuteAt(address)

  @m_candlestickAnimation.GET
  def _getM_candlestickAnimation(self) -> Optional[CandlestickAnimation]:
    """
    Reads Qt's data member 'CandlestickAnimation *
    CandlestickBodyWicksAnimation::m_candlestickAnimation'.
    """
    #  reads the data member CandlestickAnimation *
    #      CandlestickBodyWicksAnimation::m_candlestickAnimation
    address = self.uglySide.call(
        'ritual_get_29CandlestickBodyWicksAnimation22m_candlestickAnimation',
    )
    from . import CandlestickAnimation
    return CandlestickAnimation._cuteAt(address)

  @m_changeAnimation.GET
  def _getM_changeAnimation(self) -> bool:
    """
    Reads Qt's data member 'bool
    CandlestickBodyWicksAnimation::m_changeAnimation'.
    """
    #  reads the data member bool
    #      CandlestickBodyWicksAnimation::m_changeAnimation
    return self.uglySide.call(
        'ritual_get_29CandlestickBodyWicksAnimation17m_changeAnimation',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *CandlestickBodyWicksAnimation::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/candlestickbodywicksanimation.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *CandlestickBodyWicksAnimation::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK29CandlestickBodyWicksAnimation10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QVariant, QVariant, float)
  def interpolated(
      self,
      from_: QVariant,
      to: QVariant,
      progress: float,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant CandlestickBodyWicksAnimation::interpolated(const
    QVariant &from, const QVariant &to, qreal progress) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/candlestickbodywicksanimation.html#interpolated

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
    #  QVariant CandlestickBodyWicksAnimation::interpolated(const QVariant
    #      &from, const QVariant &to, qreal progress) const
    ritual = (
        'ritual_ZNK29CandlestickBodyWicksAnimation12interpolatedERK8QVarian'
        'tS2_d')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK29CandlestickBodyWicksAnimation12interpolatedERK8Q'
          'VariantS2_d')
    address = self.uglySide.call(
        ritual, self._valueOf(from_), self._valueOf(to), progress,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_candlestick.SET
  def _setM_candlestick(self, value: Candlestick) -> None:
    """
    Writes Qt's data member 'Candlestick *
    CandlestickBodyWicksAnimation::m_candlestick'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import Candlestick
    if not isinstance(value, (Candlestick, NoneType)):
      raise TypeException('m_candlestick', value, Candlestick, NoneType)
    #  writes the data member Candlestick *
    #      CandlestickBodyWicksAnimation::m_candlestick
    self.uglySide.call(
        'ritual_set_29CandlestickBodyWicksAnimation13m_candlestick',
        self._addressOf(value),
    )

  @m_candlestickAnimation.SET
  def _setM_candlestickAnimation(self, value: CandlestickAnimation) -> None:
    """
    Writes Qt's data member 'CandlestickAnimation *
    CandlestickBodyWicksAnimation::m_candlestickAnimation'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import CandlestickAnimation
    if not isinstance(value, (CandlestickAnimation, NoneType)):
      raise TypeException(
          'm_candlestickAnimation', value, CandlestickAnimation, NoneType)
    #  writes the data member CandlestickAnimation *
    #      CandlestickBodyWicksAnimation::m_candlestickAnimation
    self.uglySide.call(
        'ritual_set_29CandlestickBodyWicksAnimation22m_candlestickAnimation',
        self._addressOf(value),
    )

  @m_changeAnimation.SET
  def _setM_changeAnimation(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    CandlestickBodyWicksAnimation::m_changeAnimation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_changeAnimation', value, bool)
    #  writes the data member bool
    #      CandlestickBodyWicksAnimation::m_changeAnimation
    self.uglySide.call(
        'ritual_set_29CandlestickBodyWicksAnimation17m_changeAnimation',
        value,
    )

  @overload(CandlestickData)
  def setStartData(self, startData: CandlestickData) -> None:
    """
    Calls Qt's 'void CandlestickBodyWicksAnimation::setStartData(const
    CandlestickData &startData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/candlestickbodywicksanimation.html#setStartData

    Parameters
    ----------

    startData : CandlestickData
      Passed on as a value: Qt reads the C++ CandlestickData, which stays
      Python's own.
    """
    #  void CandlestickBodyWicksAnimation::setStartData(const CandlestickData
    #      &startData)
    self.uglySide.call(
        'ritual_ZN29CandlestickBodyWicksAnimation12setStartDataERK15Candles'
        'tickData',
        self._valueOf(startData),
    )

  @overload(CandlestickData)
  def setEndData(self, endData: CandlestickData) -> None:
    """
    Calls Qt's 'void CandlestickBodyWicksAnimation::setEndData(const
    CandlestickData &endData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/candlestickbodywicksanimation.html#setEndData

    Parameters
    ----------

    endData : CandlestickData
      Passed on as a value: Qt reads the C++ CandlestickData, which stays
      Python's own.
    """
    #  void CandlestickBodyWicksAnimation::setEndData(const CandlestickData
    #      &endData)
    self.uglySide.call(
        'ritual_ZN29CandlestickBodyWicksAnimation10setEndDataERK15Candlesti'
        'ckData',
        self._valueOf(endData),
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

  @overload(Candlestick, CandlestickAnimation, int, QEasingCurve)
  @overload(Candlestick, NoneType, int, QEasingCurve)
  @overload(NoneType, CandlestickAnimation, int, QEasingCurve)
  @overload(NoneType, NoneType, int, QEasingCurve)
  def __init__(
      self,
      candlestick: Optional[Candlestick],
      animation: Optional[CandlestickAnimation],
      duration: int,
      curve: QEasingCurve,
  ) -> None:
    """
    Notes what was given, for Qt's
    'CandlestickBodyWicksAnimation::CandlestickBodyWicksAnimation(Candlestick
    *candlestick, CandlestickAnimation *animation, int duration, QEasingCurve
    &curve)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/candlestickbodywicksanimation.html

    Parameters
    ----------

    candlestick : Optional[Candlestick]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    animation : Optional[CandlestickAnimation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    duration : int
      Passed on as it is.

    curve : QEasingCurve
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  CandlestickBodyWicksAnimation::CandlestickBodyWicksAnimation(
    #      Candlestick *candlestick, CandlestickAnimation *animation, int
    #      duration, QEasingCurve &curve)
    self._noteCreation(
        CandlestickBodyWicksAnimation, lambda: Rituals.callFrom(
            'QtCharts',
            'ritual_ZN29CandlestickBodyWicksAnimationC1EP11CandlestickP20Ca'
            'ndlestickAnimationiR12QEasingCurve',
            self._addressOf(candlestick), self._addressOf(animation),
            duration, self._addressOf(curve),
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

  @overload(CandlestickData, CandlestickData)
  def setup(
      self,
      startData: CandlestickData,
      endData: CandlestickData,
  ) -> None:
    """
    Calls Qt's 'void CandlestickBodyWicksAnimation::setup(const
    CandlestickData &startData, const CandlestickData &endData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/candlestickbodywicksanimation.html#setup

    Parameters
    ----------

    startData : CandlestickData
      Passed on as a value: Qt reads the C++ CandlestickData, which stays
      Python's own.

    endData : CandlestickData
      Passed on as a value: Qt reads the C++ CandlestickData, which stays
      Python's own.
    """
    #  void CandlestickBodyWicksAnimation::setup(const CandlestickData
    #      &startData, const CandlestickData &endData)
    self.uglySide.call(
        'ritual_ZN29CandlestickBodyWicksAnimation5setupERK15CandlestickData'
        'S2_',
        self._valueOf(startData), self._valueOf(endData),
    )

  @overload(QVariant)
  def updateCurrentValue(self, value: QVariant) -> None:
    """
    Calls Qt's 'void CandlestickBodyWicksAnimation::updateCurrentValue(const
    QVariant &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/candlestickbodywicksanimation.html

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void CandlestickBodyWicksAnimation::updateCurrentValue(const QVariant
    #      &value)
    ritual = (
        'ritual_ZN29CandlestickBodyWicksAnimation18updateCurrentValueERK8QV'
        'ariant')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN29CandlestickBodyWicksAnimation18updateCurrentValue'
          'ERK8QVariant')
    self.uglySide.call(ritual, self._valueOf(value))


#  Qt's 'QHash<Candlestick *, CandlestickBodyWicksAnimation *>', which
#  'QHash[Candlestick, CandlestickBodyWicksAnimation]' gives. It is completed
#  here, in the file of the class whose rituals it has.
from . import Candlestick
QHash.createSpecialization(
    Candlestick, CandlestickBodyWicksAnimation, 'address',
    keyCrossing='address',
    make='ritual_map_make_QHash_Candlestick_ptr_CandlestickBodyWicksAnimation_ptr',
    put='ritual_map_put_QHash_Candlestick_ptr_CandlestickBodyWicksAnimation_ptr',
    size='ritual_map_size_QHash_Candlestick_ptr_CandlestickBodyWicksAnimation_ptr',
    key='ritual_map_key_QHash_Candlestick_ptr_CandlestickBodyWicksAnimation_ptr',
    value='ritual_map_value_QHash_Candlestick_ptr_CandlestickBodyWicksAnimation_ptr',
    has='ritual_map_has_QHash_Candlestick_ptr_CandlestickBodyWicksAnimation_ptr',
    get='ritual_map_get_QHash_Candlestick_ptr_CandlestickBodyWicksAnimation_ptr',
    drop='ritual_map_drop_QHash_Candlestick_ptr_CandlestickBodyWicksAnimation_ptr',
)
