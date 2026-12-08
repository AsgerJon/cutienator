"""
QLogValueAxisPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/qlogvalueaxis_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QLogValueAxisPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QAbstractAxisPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QVariant
  from . import QLogValueAxis
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']


class QLogValueAxisPrivate(QAbstractAxisPrivate):
  """
  The cute side of Qt's QLogValueAxisPrivate: a plain Python object standing
  in front of one C++ QLogValueAxisPrivate.

  It is built on the cute 'QAbstractAxisPrivate', as Qt's
  QLogValueAxisPrivate is built on Qt's QAbstractAxisPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QLogValueAxisPrivate that has a ritual and that
  Python can call so far, 7 names in all: 'min', 'max', 'setRange',
  'calculateVisualRange', 'setMin', 'setMax', 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QLogValueAxisPrivate that Python can read are attributes, 12 in all:
  'm_min', 'm_max', 'm_base', 'm_subTickCount', 'm_format', 'm_postFormat',
  'm_precision', 'm_tickCount', 'm_zoom', 'm_pan', 'm_visualMin',
  'm_visualMax'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLogValueAxisPrivate::~QLogValueAxisPrivate()': the destructor:
    Python never removes a C++ QLogValueAxisPrivate.
  - Qt's 'const QLogValueAxis *QLogValueAxisPrivate::q_func() const': takes
    in Python what 'QLogValueAxis *QLogValueAxisPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QLogValueAxisPrivate is created at the first use, not by
    'QLogValueAxisPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QLogValueAxisPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLogValueAxisPrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtGraphs'

  #  A C++ QLogValueAxisPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QLogValueAxisPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLogValueAxisPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_min = Field()
  m_max = Field()
  m_base = Field()
  m_subTickCount = Field()
  m_format = Field()
  m_postFormat = Field()
  m_precision = Field()
  m_tickCount = Field()
  m_zoom = Field()
  m_pan = Field()
  m_visualMin = Field()
  m_visualMax = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_min.GET
  def _getM_min(self) -> float:
    """
    Reads Qt's data member 'qreal QLogValueAxisPrivate::m_min'.
    """
    #  reads the data member qreal QLogValueAxisPrivate::m_min
    return self.uglySide.call('ritual_get_20QLogValueAxisPrivate5m_min')

  @m_max.GET
  def _getM_max(self) -> float:
    """
    Reads Qt's data member 'qreal QLogValueAxisPrivate::m_max'.
    """
    #  reads the data member qreal QLogValueAxisPrivate::m_max
    return self.uglySide.call('ritual_get_20QLogValueAxisPrivate5m_max')

  @m_base.GET
  def _getM_base(self) -> float:
    """
    Reads Qt's data member 'qreal QLogValueAxisPrivate::m_base'.
    """
    #  reads the data member qreal QLogValueAxisPrivate::m_base
    return self.uglySide.call('ritual_get_20QLogValueAxisPrivate6m_base')

  @m_subTickCount.GET
  def _getM_subTickCount(self) -> int:
    """
    Reads Qt's data member 'qsizetype QLogValueAxisPrivate::m_subTickCount'.
    """
    #  reads the data member qsizetype QLogValueAxisPrivate::m_subTickCount
    return self.uglySide.call(
        'ritual_get_20QLogValueAxisPrivate14m_subTickCount',
    )

  @m_format.GET
  def _getM_format(self) -> str:
    """
    Reads Qt's data member 'QString QLogValueAxisPrivate::m_format'.
    """
    #  reads the data member QString QLogValueAxisPrivate::m_format
    return self.uglySide.call('ritual_get_20QLogValueAxisPrivate8m_format')

  @m_postFormat.GET
  def _getM_postFormat(self) -> str:
    """
    Reads Qt's data member 'QString QLogValueAxisPrivate::m_postFormat'.
    """
    #  reads the data member QString QLogValueAxisPrivate::m_postFormat
    return self.uglySide.call(
        'ritual_get_20QLogValueAxisPrivate12m_postFormat',
    )

  @m_precision.GET
  def _getM_precision(self) -> int:
    """
    Reads Qt's data member 'int QLogValueAxisPrivate::m_precision'.
    """
    #  reads the data member int QLogValueAxisPrivate::m_precision
    return self.uglySide.call(
        'ritual_get_20QLogValueAxisPrivate11m_precision',
    )

  @m_tickCount.GET
  def _getM_tickCount(self) -> int:
    """
    Reads Qt's data member 'qsizetype QLogValueAxisPrivate::m_tickCount'.
    """
    #  reads the data member qsizetype QLogValueAxisPrivate::m_tickCount
    return self.uglySide.call(
        'ritual_get_20QLogValueAxisPrivate11m_tickCount',
    )

  @m_zoom.GET
  def _getM_zoom(self) -> float:
    """
    Reads Qt's data member 'qreal QLogValueAxisPrivate::m_zoom'.
    """
    #  reads the data member qreal QLogValueAxisPrivate::m_zoom
    return self.uglySide.call('ritual_get_20QLogValueAxisPrivate6m_zoom')

  @m_pan.GET
  def _getM_pan(self) -> float:
    """
    Reads Qt's data member 'qreal QLogValueAxisPrivate::m_pan'.
    """
    #  reads the data member qreal QLogValueAxisPrivate::m_pan
    return self.uglySide.call('ritual_get_20QLogValueAxisPrivate5m_pan')

  @m_visualMin.GET
  def _getM_visualMin(self) -> float:
    """
    Reads Qt's data member 'qreal QLogValueAxisPrivate::m_visualMin'.
    """
    #  reads the data member qreal QLogValueAxisPrivate::m_visualMin
    return self.uglySide.call(
        'ritual_get_20QLogValueAxisPrivate11m_visualMin',
    )

  @m_visualMax.GET
  def _getM_visualMax(self) -> float:
    """
    Reads Qt's data member 'qreal QLogValueAxisPrivate::m_visualMax'.
    """
    #  reads the data member qreal QLogValueAxisPrivate::m_visualMax
    return self.uglySide.call(
        'ritual_get_20QLogValueAxisPrivate11m_visualMax',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_min.SET
  def _setM_min(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QLogValueAxisPrivate::m_min'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_min', value, int, float)
    #  writes the data member qreal QLogValueAxisPrivate::m_min
    self.uglySide.call('ritual_set_20QLogValueAxisPrivate5m_min', value)

  @m_max.SET
  def _setM_max(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QLogValueAxisPrivate::m_max'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_max', value, int, float)
    #  writes the data member qreal QLogValueAxisPrivate::m_max
    self.uglySide.call('ritual_set_20QLogValueAxisPrivate5m_max', value)

  @m_base.SET
  def _setM_base(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QLogValueAxisPrivate::m_base'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_base', value, int, float)
    #  writes the data member qreal QLogValueAxisPrivate::m_base
    self.uglySide.call('ritual_set_20QLogValueAxisPrivate6m_base', value)

  @m_subTickCount.SET
  def _setM_subTickCount(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QLogValueAxisPrivate::m_subTickCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_subTickCount', value, int)
    #  writes the data member qsizetype QLogValueAxisPrivate::m_subTickCount
    self.uglySide.call(
        'ritual_set_20QLogValueAxisPrivate14m_subTickCount', value,
    )

  @m_format.SET
  def _setM_format(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QLogValueAxisPrivate::m_format'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_format', value, str)
    #  writes the data member QString QLogValueAxisPrivate::m_format
    self.uglySide.call('ritual_set_20QLogValueAxisPrivate8m_format', value)

  @m_postFormat.SET
  def _setM_postFormat(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QLogValueAxisPrivate::m_postFormat'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_postFormat', value, str)
    #  writes the data member QString QLogValueAxisPrivate::m_postFormat
    self.uglySide.call(
        'ritual_set_20QLogValueAxisPrivate12m_postFormat', value,
    )

  @m_precision.SET
  def _setM_precision(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLogValueAxisPrivate::m_precision'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_precision', value, int)
    #  writes the data member int QLogValueAxisPrivate::m_precision
    self.uglySide.call(
        'ritual_set_20QLogValueAxisPrivate11m_precision', value,
    )

  @m_tickCount.SET
  def _setM_tickCount(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QLogValueAxisPrivate::m_tickCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_tickCount', value, int)
    #  writes the data member qsizetype QLogValueAxisPrivate::m_tickCount
    self.uglySide.call(
        'ritual_set_20QLogValueAxisPrivate11m_tickCount', value,
    )

  @m_zoom.SET
  def _setM_zoom(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QLogValueAxisPrivate::m_zoom'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_zoom', value, int, float)
    #  writes the data member qreal QLogValueAxisPrivate::m_zoom
    self.uglySide.call('ritual_set_20QLogValueAxisPrivate6m_zoom', value)

  @m_pan.SET
  def _setM_pan(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QLogValueAxisPrivate::m_pan'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_pan', value, int, float)
    #  writes the data member qreal QLogValueAxisPrivate::m_pan
    self.uglySide.call('ritual_set_20QLogValueAxisPrivate5m_pan', value)

  @m_visualMin.SET
  def _setM_visualMin(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QLogValueAxisPrivate::m_visualMin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_visualMin', value, int, float)
    #  writes the data member qreal QLogValueAxisPrivate::m_visualMin
    self.uglySide.call(
        'ritual_set_20QLogValueAxisPrivate11m_visualMin', value,
    )

  @m_visualMax.SET
  def _setM_visualMax(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QLogValueAxisPrivate::m_visualMax'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_visualMax', value, int, float)
    #  writes the data member qreal QLogValueAxisPrivate::m_visualMax
    self.uglySide.call(
        'ritual_set_20QLogValueAxisPrivate11m_visualMax', value,
    )

  @overload(float, float)
  def setRange(self, min: float, max: float) -> None:
    """
    Calls Qt's 'void QLogValueAxisPrivate::setRange(qreal min, qreal max)'.

    Qt's own words: https://doc.qt.io/qt-6/qlogvalueaxisprivate.html#setRange

    Parameters
    ----------

    min : float
      Passed on as it is.

    max : float
      Passed on as it is.
    """
    #  void QLogValueAxisPrivate::setRange(qreal min, qreal max)
    ritual = 'ritual_ZN20QLogValueAxisPrivate8setRangeEdd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QLogValueAxisPrivate8setRangeEdd'
    self.uglySide.call(ritual, min, max)

  @overload(QVariant, QVariant)
  def setRange(self, min: QVariant, max: QVariant) -> None:
    """
    Calls Qt's 'void QLogValueAxisPrivate::setRange(const QVariant &min,
    const QVariant &max)'.

    Qt's own words: https://doc.qt.io/qt-6/qlogvalueaxisprivate.html#setRange

    Parameters
    ----------

    min : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    max : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QLogValueAxisPrivate::setRange(const QVariant &min, const
    #      QVariant &max)
    ritual = 'ritual_ZN20QLogValueAxisPrivate8setRangeERK8QVariantS2_'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QLogValueAxisPrivate8setRangeERK8QVariantS2_'
    self.uglySide.call(ritual, self._valueOf(min), self._valueOf(max))

  @overload(QVariant)
  def setMin(self, min: QVariant) -> None:
    """
    Calls Qt's 'void QLogValueAxisPrivate::setMin(const QVariant &min)'.

    Qt's own words: https://doc.qt.io/qt-6/qlogvalueaxisprivate.html#setMin

    Parameters
    ----------

    min : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QLogValueAxisPrivate::setMin(const QVariant &min)
    ritual = 'ritual_ZN20QLogValueAxisPrivate6setMinERK8QVariant'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QLogValueAxisPrivate6setMinERK8QVariant'
    self.uglySide.call(ritual, self._valueOf(min))

  @overload(QVariant)
  def setMax(self, max: QVariant) -> None:
    """
    Calls Qt's 'void QLogValueAxisPrivate::setMax(const QVariant &max)'.

    Qt's own words: https://doc.qt.io/qt-6/qlogvalueaxisprivate.html#setMax

    Parameters
    ----------

    max : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QLogValueAxisPrivate::setMax(const QVariant &max)
    ritual = 'ritual_ZN20QLogValueAxisPrivate6setMaxERK8QVariant'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QLogValueAxisPrivate6setMaxERK8QVariant'
    self.uglySide.call(ritual, self._valueOf(max))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QLogValueAxisPrivate::QLogValueAxisPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlogvalueaxisprivate.html#QLogValueAxisPrivate
    """
    #  QLogValueAxisPrivate::QLogValueAxisPrivate()
    self._noteCreation(QLogValueAxisPrivate, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN20QLogValueAxisPrivateC1Ev',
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

  def min(self) -> float:
    """
    Calls Qt's 'qreal QLogValueAxisPrivate::min()'.

    Qt's own words: https://doc.qt.io/qt-6/qlogvalueaxisprivate.html#min
    """
    #  qreal QLogValueAxisPrivate::min()
    ritual = 'ritual_ZN20QLogValueAxisPrivate3minEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QLogValueAxisPrivate3minEv'
    return self.uglySide.call(ritual)

  def max(self) -> float:
    """
    Calls Qt's 'qreal QLogValueAxisPrivate::max()'.

    Qt's own words: https://doc.qt.io/qt-6/qlogvalueaxisprivate.html#max
    """
    #  qreal QLogValueAxisPrivate::max()
    ritual = 'ritual_ZN20QLogValueAxisPrivate3maxEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QLogValueAxisPrivate3maxEv'
    return self.uglySide.call(ritual)

  def calculateVisualRange(self) -> None:
    """
    Calls Qt's 'void QLogValueAxisPrivate::calculateVisualRange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlogvalueaxisprivate.html#calculateVisualRange
    """
    #  void QLogValueAxisPrivate::calculateVisualRange()
    self.uglySide.call(
        'ritual_ZN20QLogValueAxisPrivate20calculateVisualRangeEv',
    )

  def q_func(self) -> Optional[QLogValueAxis]:
    """
    Calls Qt's 'QLogValueAxis *QLogValueAxisPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qlogvalueaxisprivate.html#q_func

    Returns
    -------

    Optional[QLogValueAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLogValueAxis *QLogValueAxisPrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QLogValueAxisPrivate6q_funcEv')
    from . import QLogValueAxis
    return QLogValueAxis._cuteAt(address)
