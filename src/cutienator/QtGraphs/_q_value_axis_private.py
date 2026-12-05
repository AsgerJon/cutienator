"""
QValueAxisPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/qvalueaxis_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QValueAxisPrivate to be private: it declares the class in a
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
  from . import QValueAxis
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']


class QValueAxisPrivate(QAbstractAxisPrivate):
  """
  The cute side of Qt's QValueAxisPrivate: a plain Python object standing in
  front of one C++ QValueAxisPrivate.

  It is built on the cute 'QAbstractAxisPrivate', as Qt's QValueAxisPrivate
  is built on Qt's QAbstractAxisPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QValueAxisPrivate that has a ritual and that Python
  can call so far, 7 names in all: 'min', 'max', 'setRange',
  'calculateVisualRange', 'setMin', 'setMax', 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QValueAxisPrivate that Python can read are attributes, 12 in all: 'm_min',
  'm_max', 'm_subTickCount', 'm_format', 'm_postFormat', 'm_decimals',
  'm_tickAnchor', 'm_tickInterval', 'm_zoom', 'm_pan', 'm_visualMin',
  'm_visualMax'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QValueAxisPrivate::~QValueAxisPrivate()': the destructor: Python
    never removes a C++ QValueAxisPrivate.
  - Qt's 'const QValueAxis *QValueAxisPrivate::q_func() const': takes in
    Python what 'QValueAxis *QValueAxisPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QValueAxisPrivate is created at the first use, not by
    'QValueAxisPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QValueAxisPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QValueAxisPrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtGraphs'

  #  A C++ QValueAxisPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QValueAxisPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QValueAxisPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_min = Field()
  m_max = Field()
  m_subTickCount = Field()
  m_format = Field()
  m_postFormat = Field()
  m_decimals = Field()
  m_tickAnchor = Field()
  m_tickInterval = Field()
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
    Reads Qt's data member 'qreal QValueAxisPrivate::m_min'.
    """
    #  reads the data member qreal QValueAxisPrivate::m_min
    return self.uglySide.call('ritual_get_17QValueAxisPrivate5m_min')

  @m_max.GET
  def _getM_max(self) -> float:
    """
    Reads Qt's data member 'qreal QValueAxisPrivate::m_max'.
    """
    #  reads the data member qreal QValueAxisPrivate::m_max
    return self.uglySide.call('ritual_get_17QValueAxisPrivate5m_max')

  @m_subTickCount.GET
  def _getM_subTickCount(self) -> int:
    """
    Reads Qt's data member 'qsizetype QValueAxisPrivate::m_subTickCount'.
    """
    #  reads the data member qsizetype QValueAxisPrivate::m_subTickCount
    return self.uglySide.call(
        'ritual_get_17QValueAxisPrivate14m_subTickCount',
    )

  @m_format.GET
  def _getM_format(self) -> str:
    """
    Reads Qt's data member 'QString QValueAxisPrivate::m_format'.
    """
    #  reads the data member QString QValueAxisPrivate::m_format
    return self.uglySide.call('ritual_get_17QValueAxisPrivate8m_format')

  @m_postFormat.GET
  def _getM_postFormat(self) -> str:
    """
    Reads Qt's data member 'QString QValueAxisPrivate::m_postFormat'.
    """
    #  reads the data member QString QValueAxisPrivate::m_postFormat
    return self.uglySide.call('ritual_get_17QValueAxisPrivate12m_postFormat')

  @m_decimals.GET
  def _getM_decimals(self) -> int:
    """
    Reads Qt's data member 'int QValueAxisPrivate::m_decimals'.
    """
    #  reads the data member int QValueAxisPrivate::m_decimals
    return self.uglySide.call('ritual_get_17QValueAxisPrivate10m_decimals')

  @m_tickAnchor.GET
  def _getM_tickAnchor(self) -> float:
    """
    Reads Qt's data member 'qreal QValueAxisPrivate::m_tickAnchor'.
    """
    #  reads the data member qreal QValueAxisPrivate::m_tickAnchor
    return self.uglySide.call('ritual_get_17QValueAxisPrivate12m_tickAnchor')

  @m_tickInterval.GET
  def _getM_tickInterval(self) -> float:
    """
    Reads Qt's data member 'qreal QValueAxisPrivate::m_tickInterval'.
    """
    #  reads the data member qreal QValueAxisPrivate::m_tickInterval
    return self.uglySide.call(
        'ritual_get_17QValueAxisPrivate14m_tickInterval',
    )

  @m_zoom.GET
  def _getM_zoom(self) -> float:
    """
    Reads Qt's data member 'qreal QValueAxisPrivate::m_zoom'.
    """
    #  reads the data member qreal QValueAxisPrivate::m_zoom
    return self.uglySide.call('ritual_get_17QValueAxisPrivate6m_zoom')

  @m_pan.GET
  def _getM_pan(self) -> float:
    """
    Reads Qt's data member 'qreal QValueAxisPrivate::m_pan'.
    """
    #  reads the data member qreal QValueAxisPrivate::m_pan
    return self.uglySide.call('ritual_get_17QValueAxisPrivate5m_pan')

  @m_visualMin.GET
  def _getM_visualMin(self) -> float:
    """
    Reads Qt's data member 'qreal QValueAxisPrivate::m_visualMin'.
    """
    #  reads the data member qreal QValueAxisPrivate::m_visualMin
    return self.uglySide.call('ritual_get_17QValueAxisPrivate11m_visualMin')

  @m_visualMax.GET
  def _getM_visualMax(self) -> float:
    """
    Reads Qt's data member 'qreal QValueAxisPrivate::m_visualMax'.
    """
    #  reads the data member qreal QValueAxisPrivate::m_visualMax
    return self.uglySide.call('ritual_get_17QValueAxisPrivate11m_visualMax')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_min.SET
  def _setM_min(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QValueAxisPrivate::m_min'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_min', value, int, float)
    #  writes the data member qreal QValueAxisPrivate::m_min
    self.uglySide.call('ritual_set_17QValueAxisPrivate5m_min', value)

  @m_max.SET
  def _setM_max(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QValueAxisPrivate::m_max'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_max', value, int, float)
    #  writes the data member qreal QValueAxisPrivate::m_max
    self.uglySide.call('ritual_set_17QValueAxisPrivate5m_max', value)

  @m_subTickCount.SET
  def _setM_subTickCount(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QValueAxisPrivate::m_subTickCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_subTickCount', value, int)
    #  writes the data member qsizetype QValueAxisPrivate::m_subTickCount
    self.uglySide.call(
        'ritual_set_17QValueAxisPrivate14m_subTickCount', value,
    )

  @m_format.SET
  def _setM_format(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QValueAxisPrivate::m_format'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_format', value, str)
    #  writes the data member QString QValueAxisPrivate::m_format
    self.uglySide.call('ritual_set_17QValueAxisPrivate8m_format', value)

  @m_postFormat.SET
  def _setM_postFormat(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QValueAxisPrivate::m_postFormat'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_postFormat', value, str)
    #  writes the data member QString QValueAxisPrivate::m_postFormat
    self.uglySide.call('ritual_set_17QValueAxisPrivate12m_postFormat', value)

  @m_decimals.SET
  def _setM_decimals(self, value: int) -> None:
    """
    Writes Qt's data member 'int QValueAxisPrivate::m_decimals'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_decimals', value, int)
    #  writes the data member int QValueAxisPrivate::m_decimals
    self.uglySide.call('ritual_set_17QValueAxisPrivate10m_decimals', value)

  @m_tickAnchor.SET
  def _setM_tickAnchor(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QValueAxisPrivate::m_tickAnchor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_tickAnchor', value, int, float)
    #  writes the data member qreal QValueAxisPrivate::m_tickAnchor
    self.uglySide.call('ritual_set_17QValueAxisPrivate12m_tickAnchor', value)

  @m_tickInterval.SET
  def _setM_tickInterval(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QValueAxisPrivate::m_tickInterval'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_tickInterval', value, int, float)
    #  writes the data member qreal QValueAxisPrivate::m_tickInterval
    self.uglySide.call(
        'ritual_set_17QValueAxisPrivate14m_tickInterval', value,
    )

  @m_zoom.SET
  def _setM_zoom(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QValueAxisPrivate::m_zoom'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_zoom', value, int, float)
    #  writes the data member qreal QValueAxisPrivate::m_zoom
    self.uglySide.call('ritual_set_17QValueAxisPrivate6m_zoom', value)

  @m_pan.SET
  def _setM_pan(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QValueAxisPrivate::m_pan'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_pan', value, int, float)
    #  writes the data member qreal QValueAxisPrivate::m_pan
    self.uglySide.call('ritual_set_17QValueAxisPrivate5m_pan', value)

  @m_visualMin.SET
  def _setM_visualMin(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QValueAxisPrivate::m_visualMin'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_visualMin', value, int, float)
    #  writes the data member qreal QValueAxisPrivate::m_visualMin
    self.uglySide.call('ritual_set_17QValueAxisPrivate11m_visualMin', value)

  @m_visualMax.SET
  def _setM_visualMax(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QValueAxisPrivate::m_visualMax'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_visualMax', value, int, float)
    #  writes the data member qreal QValueAxisPrivate::m_visualMax
    self.uglySide.call('ritual_set_17QValueAxisPrivate11m_visualMax', value)

  @overload(float, float)
  def setRange(self, min: float, max: float) -> None:
    """
    Calls Qt's 'void QValueAxisPrivate::setRange(qreal min, qreal max)'.

    Qt's own words: https://doc.qt.io/qt-6/qvalueaxisprivate.html#setRange

    Parameters
    ----------

    min : float
      Passed on as it is.

    max : float
      Passed on as it is.
    """
    #  void QValueAxisPrivate::setRange(qreal min, qreal max)
    ritual = 'ritual_ZN17QValueAxisPrivate8setRangeEdd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QValueAxisPrivate8setRangeEdd'
    self.uglySide.call(ritual, min, max)

  @overload(QVariant, QVariant)
  def setRange(self, min: QVariant, max: QVariant) -> None:
    """
    Calls Qt's 'void QValueAxisPrivate::setRange(const QVariant &min, const
    QVariant &max)'.

    Qt's own words: https://doc.qt.io/qt-6/qvalueaxisprivate.html#setRange

    Parameters
    ----------

    min : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    max : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QValueAxisPrivate::setRange(const QVariant &min, const QVariant
    #      &max)
    ritual = 'ritual_ZN17QValueAxisPrivate8setRangeERK8QVariantS2_'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QValueAxisPrivate8setRangeERK8QVariantS2_'
    self.uglySide.call(ritual, self._valueOf(min), self._valueOf(max))

  @overload(QVariant)
  def setMin(self, min: QVariant) -> None:
    """
    Calls Qt's 'void QValueAxisPrivate::setMin(const QVariant &min)'.

    Qt's own words: https://doc.qt.io/qt-6/qvalueaxisprivate.html#setMin

    Parameters
    ----------

    min : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QValueAxisPrivate::setMin(const QVariant &min)
    ritual = 'ritual_ZN17QValueAxisPrivate6setMinERK8QVariant'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QValueAxisPrivate6setMinERK8QVariant'
    self.uglySide.call(ritual, self._valueOf(min))

  @overload(QVariant)
  def setMax(self, max: QVariant) -> None:
    """
    Calls Qt's 'void QValueAxisPrivate::setMax(const QVariant &max)'.

    Qt's own words: https://doc.qt.io/qt-6/qvalueaxisprivate.html#setMax

    Parameters
    ----------

    max : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QValueAxisPrivate::setMax(const QVariant &max)
    ritual = 'ritual_ZN17QValueAxisPrivate6setMaxERK8QVariant'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QValueAxisPrivate6setMaxERK8QVariant'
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
    Notes what was given, for Qt's 'QValueAxisPrivate::QValueAxisPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalueaxisprivate.html#QValueAxisPrivate
    """
    #  QValueAxisPrivate::QValueAxisPrivate()
    self._noteCreation(QValueAxisPrivate, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN17QValueAxisPrivateC1Ev',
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
    Calls Qt's 'qreal QValueAxisPrivate::min()'.

    Qt's own words: https://doc.qt.io/qt-6/qvalueaxisprivate.html#min
    """
    #  qreal QValueAxisPrivate::min()
    ritual = 'ritual_ZN17QValueAxisPrivate3minEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QValueAxisPrivate3minEv'
    return self.uglySide.call(ritual)

  def max(self) -> float:
    """
    Calls Qt's 'qreal QValueAxisPrivate::max()'.

    Qt's own words: https://doc.qt.io/qt-6/qvalueaxisprivate.html#max
    """
    #  qreal QValueAxisPrivate::max()
    ritual = 'ritual_ZN17QValueAxisPrivate3maxEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QValueAxisPrivate3maxEv'
    return self.uglySide.call(ritual)

  def calculateVisualRange(self) -> None:
    """
    Calls Qt's 'void QValueAxisPrivate::calculateVisualRange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalueaxisprivate.html#calculateVisualRange
    """
    #  void QValueAxisPrivate::calculateVisualRange()
    self.uglySide.call(
        'ritual_ZN17QValueAxisPrivate20calculateVisualRangeEv',
    )

  def q_func(self) -> Optional[QValueAxis]:
    """
    Calls Qt's 'QValueAxis *QValueAxisPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qvalueaxisprivate.html#q_func

    Returns
    -------

    Optional[QValueAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QValueAxis *QValueAxisPrivate::q_func()
    address = self.uglySide.call('ritual_ZN17QValueAxisPrivate6q_funcEv')
    from . import QValueAxis
    return QValueAxis._cuteAt(address)
