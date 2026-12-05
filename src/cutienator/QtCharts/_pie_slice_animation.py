"""
PieSliceAnimation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/piesliceanimation_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means PieSliceAnimation to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QHash
from . import ChartAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QVariant
  from . import PieSliceData, PieSliceItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  PieSliceData = WAIT['PieSliceData']
  PieSliceItem = WAIT['PieSliceItem']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class PieSliceAnimation(ChartAnimation):
  """
  The cute side of Qt's PieSliceAnimation: a plain Python object standing in
  front of one C++ PieSliceAnimation.

  It is built on the cute 'ChartAnimation', as Qt's PieSliceAnimation is
  built on Qt's ChartAnimation, and has everything that class has.

  What exists
  -----------

  Every function of Qt's PieSliceAnimation that has a ritual and that Python
  can call so far, 5 names in all: 'setValue', 'updateValue',
  'currentSliceValue', 'interpolated', 'updateCurrentValue'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  PieSliceAnimation that Python can read are attributes, 2 in all:
  'm_sliceItem', 'm_currentValue'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'PieSliceAnimation::~PieSliceAnimation()': the destructor: Python
    never removes a C++ PieSliceAnimation.

  What to expect
  --------------

  - The C++ PieSliceAnimation is created at the first use, not by
    'PieSliceAnimation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ PieSliceAnimation.
  - Qt tells when it has removed the C++ PieSliceAnimation. Every call on the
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
  __qt_class__ = 'PieSliceAnimation'

  #  What C++ makes a PieSliceAnimation of, unasked, where a
  #  PieSliceAnimation is taken: the one argument of each constructor Qt does
  #  not declare 'explicit'. A call given one of these where a
  #  PieSliceAnimation is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('PieSliceItem',)

  #  A C++ PieSliceAnimation Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_PieSliceAnimation'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's PieSliceAnimation, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_sliceItem = Field()
  m_currentValue = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sliceItem.GET
  def _getM_sliceItem(self) -> Optional[PieSliceItem]:
    """
    Reads Qt's data member 'PieSliceItem * PieSliceAnimation::m_sliceItem'.
    """
    #  reads the data member PieSliceItem * PieSliceAnimation::m_sliceItem
    address = self.uglySide.call(
        'ritual_get_17PieSliceAnimation11m_sliceItem',
    )
    from . import PieSliceItem
    return PieSliceItem._cuteAt(address)

  @m_currentValue.GET
  def _getM_currentValue(self) -> PieSliceData:
    """
    Reads Qt's data member 'PieSliceData PieSliceAnimation::m_currentValue'
    in place: what it gives stands for the member itself, and a change made
    through it changes this PieSliceAnimation. It keeps this object alive
    while it is held.
    """
    #  reads the data member PieSliceData PieSliceAnimation::m_currentValue
    address = self.uglySide.call(
        'ritual_get_17PieSliceAnimation14m_currentValue',
    )
    from . import PieSliceData
    return PieSliceData._cuteInside(address, self)

  @overload(QVariant, QVariant, float)
  def interpolated(
      self,
      start: QVariant,
      end: QVariant,
      progress: float,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant PieSliceAnimation::interpolated(const QVariant
    &start, const QVariant &end, qreal progress) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/piesliceanimation.html#interpolated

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
    #  QVariant PieSliceAnimation::interpolated(const QVariant &start, const
    #      QVariant &end, qreal progress) const
    ritual = 'ritual_ZNK17PieSliceAnimation12interpolatedERK8QVariantS2_d'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK17PieSliceAnimation12interpolatedERK8QVariantS2_d')
    address = self.uglySide.call(
        ritual, self._valueOf(start), self._valueOf(end), progress,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sliceItem.SET
  def _setM_sliceItem(self, value: PieSliceItem) -> None:
    """
    Writes Qt's data member 'PieSliceItem * PieSliceAnimation::m_sliceItem'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import PieSliceItem
    if not isinstance(value, (PieSliceItem, NoneType)):
      raise TypeException('m_sliceItem', value, PieSliceItem, NoneType)
    #  writes the data member PieSliceItem * PieSliceAnimation::m_sliceItem
    self.uglySide.call(
        'ritual_set_17PieSliceAnimation11m_sliceItem',
        self._addressOf(value),
    )

  @m_currentValue.SET
  def _setM_currentValue(self, value: PieSliceData) -> None:
    """
    Writes Qt's data member 'PieSliceData PieSliceAnimation::m_currentValue'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import PieSliceData
    if not isinstance(value, PieSliceData):
      raise TypeException('m_currentValue', value, PieSliceData)
    #  writes the data member PieSliceData PieSliceAnimation::m_currentValue
    self.uglySide.call(
        'ritual_set_17PieSliceAnimation14m_currentValue',
        self._valueOf(value),
    )

  @overload(PieSliceData, PieSliceData)
  def setValue(
      self,
      startValue: PieSliceData,
      endValue: PieSliceData,
  ) -> None:
    """
    Calls Qt's 'void PieSliceAnimation::setValue(const PieSliceData
    &startValue, const PieSliceData &endValue)'.

    Qt's own words: https://doc.qt.io/qt-6/piesliceanimation.html#setValue

    Parameters
    ----------

    startValue : PieSliceData
      Passed on as a value: Qt reads the C++ PieSliceData, which stays
      Python's own.

    endValue : PieSliceData
      Passed on as a value: Qt reads the C++ PieSliceData, which stays
      Python's own.
    """
    #  void PieSliceAnimation::setValue(const PieSliceData &startValue, const
    #      PieSliceData &endValue)
    self.uglySide.call(
        'ritual_ZN17PieSliceAnimation8setValueERK12PieSliceDataS2_',
        self._valueOf(startValue), self._valueOf(endValue),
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

  @overload(PieSliceItem)
  @overload(NoneType)
  def __init__(self, sliceItem: Optional[PieSliceItem]) -> None:
    """
    Notes what was given, for Qt's
    'PieSliceAnimation::PieSliceAnimation(PieSliceItem *sliceItem)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/piesliceanimation.html#PieSliceAnimation

    Parameters
    ----------

    sliceItem : Optional[PieSliceItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  PieSliceAnimation::PieSliceAnimation(PieSliceItem *sliceItem)
    self._noteCreation(PieSliceAnimation, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN17PieSliceAnimationC1EP12PieSliceItem',
        self._addressOf(sliceItem),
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

  @overload(PieSliceData)
  def updateValue(self, endValue: PieSliceData) -> None:
    """
    Calls Qt's 'void PieSliceAnimation::updateValue(const PieSliceData
    &endValue)'.

    Qt's own words: https://doc.qt.io/qt-6/piesliceanimation.html#updateValue

    Parameters
    ----------

    endValue : PieSliceData
      Passed on as a value: Qt reads the C++ PieSliceData, which stays
      Python's own.
    """
    #  void PieSliceAnimation::updateValue(const PieSliceData &endValue)
    self.uglySide.call(
        'ritual_ZN17PieSliceAnimation11updateValueERK12PieSliceData',
        self._valueOf(endValue),
    )

  def currentSliceValue(self) -> PieSliceData:
    """
    Calls Qt's 'PieSliceData PieSliceAnimation::currentSliceValue()'.

    Qt's own words:
    https://doc.qt.io/qt-6/piesliceanimation.html#currentSliceValue

    Returns
    -------

    PieSliceData
      A new cute PieSliceData around the copy Qt gave back. Python owns it.
    """
    #  PieSliceData PieSliceAnimation::currentSliceValue()
    address = self.uglySide.call(
        'ritual_ZN17PieSliceAnimation17currentSliceValueEv',
    )
    from . import PieSliceData
    return PieSliceData._cuteOwning(address)

  @overload(QVariant)
  def updateCurrentValue(self, value: QVariant) -> None:
    """
    Calls Qt's 'void PieSliceAnimation::updateCurrentValue(const QVariant
    &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/piesliceanimation.html#updateCurrentValue

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void PieSliceAnimation::updateCurrentValue(const QVariant &value)
    ritual = 'ritual_ZN17PieSliceAnimation18updateCurrentValueERK8QVariant'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17PieSliceAnimation18updateCurrentValueERK8QVariant')
    self.uglySide.call(ritual, self._valueOf(value))


#  Qt's 'QHash<PieSliceItem *, PieSliceAnimation *>', which
#  'QHash[PieSliceItem, PieSliceAnimation]' gives. It is completed here, in
#  the file of the class whose rituals it has.
from . import PieSliceItem
QHash.createSpecialization(
    PieSliceItem, PieSliceAnimation, 'address',
    keyCrossing='address',
    make='ritual_map_make_QHash_PieSliceItem_ptr_PieSliceAnimation_ptr',
    put='ritual_map_put_QHash_PieSliceItem_ptr_PieSliceAnimation_ptr',
    size='ritual_map_size_QHash_PieSliceItem_ptr_PieSliceAnimation_ptr',
    key='ritual_map_key_QHash_PieSliceItem_ptr_PieSliceAnimation_ptr',
    value='ritual_map_value_QHash_PieSliceItem_ptr_PieSliceAnimation_ptr',
    has='ritual_map_has_QHash_PieSliceItem_ptr_PieSliceAnimation_ptr',
    get='ritual_map_get_QHash_PieSliceItem_ptr_PieSliceAnimation_ptr',
    drop='ritual_map_drop_QHash_PieSliceItem_ptr_PieSliceAnimation_ptr',
)
