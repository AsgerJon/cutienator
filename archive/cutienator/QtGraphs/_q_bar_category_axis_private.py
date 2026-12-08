"""
QBarCategoryAxisPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/qbarcategoryaxis_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QBarCategoryAxisPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QStringList
from . import QAbstractAxisPrivate, QBarCategoryAxis

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']


class QBarCategoryAxisPrivate(QAbstractAxisPrivate):
  """
  The cute side of Qt's QBarCategoryAxisPrivate: a plain Python object
  standing in front of one C++ QBarCategoryAxisPrivate.

  It is built on the cute 'QAbstractAxisPrivate', as Qt's
  QBarCategoryAxisPrivate is built on Qt's QAbstractAxisPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QBarCategoryAxisPrivate that has a ritual and that
  Python can call so far, 6 names in all: 'setRange', 'setMin', 'setMax',
  'min', 'max', 'q_func'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QBarCategoryAxisPrivate that Python
  can read are attributes, 7 in all: 'm_categories', 'm_minCategory',
  'm_maxCategory', 'm_min', 'm_max', 'm_count', 'm_labelPosition'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QBarCategoryAxisPrivate::~QBarCategoryAxisPrivate()': the
    destructor: Python never removes a C++ QBarCategoryAxisPrivate.
  - Qt's 'const QBarCategoryAxis *QBarCategoryAxisPrivate::q_func() const':
    takes in Python what 'QBarCategoryAxis
    *QBarCategoryAxisPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QBarCategoryAxisPrivate is created at the first use, not by
    'QBarCategoryAxisPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QBarCategoryAxisPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBarCategoryAxisPrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtGraphs'

  #  A C++ QBarCategoryAxisPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QBarCategoryAxisPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBarCategoryAxisPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_categories = Field()
  m_minCategory = Field()
  m_maxCategory = Field()
  m_min = Field()
  m_max = Field()
  m_count = Field()
  m_labelPosition = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_categories.GET
  def _getM_categories(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QBarCategoryAxisPrivate::m_categories' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QBarCategoryAxisPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList
    #      QBarCategoryAxisPrivate::m_categories
    address = self.uglySide.call(
        'ritual_get_23QBarCategoryAxisPrivate12m_categories',
    )
    return QStringList._cuteInside(address, self)

  @m_minCategory.GET
  def _getM_minCategory(self) -> str:
    """
    Reads Qt's data member 'QString QBarCategoryAxisPrivate::m_minCategory'.
    """
    #  reads the data member QString QBarCategoryAxisPrivate::m_minCategory
    return self.uglySide.call(
        'ritual_get_23QBarCategoryAxisPrivate13m_minCategory',
    )

  @m_maxCategory.GET
  def _getM_maxCategory(self) -> str:
    """
    Reads Qt's data member 'QString QBarCategoryAxisPrivate::m_maxCategory'.
    """
    #  reads the data member QString QBarCategoryAxisPrivate::m_maxCategory
    return self.uglySide.call(
        'ritual_get_23QBarCategoryAxisPrivate13m_maxCategory',
    )

  @m_min.GET
  def _getM_min(self) -> float:
    """
    Reads Qt's data member 'qreal QBarCategoryAxisPrivate::m_min'.
    """
    #  reads the data member qreal QBarCategoryAxisPrivate::m_min
    return self.uglySide.call('ritual_get_23QBarCategoryAxisPrivate5m_min')

  @m_max.GET
  def _getM_max(self) -> float:
    """
    Reads Qt's data member 'qreal QBarCategoryAxisPrivate::m_max'.
    """
    #  reads the data member qreal QBarCategoryAxisPrivate::m_max
    return self.uglySide.call('ritual_get_23QBarCategoryAxisPrivate5m_max')

  @m_count.GET
  def _getM_count(self) -> int:
    """
    Reads Qt's data member 'int QBarCategoryAxisPrivate::m_count'.
    """
    #  reads the data member int QBarCategoryAxisPrivate::m_count
    return self.uglySide.call('ritual_get_23QBarCategoryAxisPrivate7m_count')

  @m_labelPosition.GET
  def _getM_labelPosition(self) -> QBarCategoryAxis.LabelPosition:
    """
    Reads Qt's data member 'QBarCategoryAxis::LabelPosition
    QBarCategoryAxisPrivate::m_labelPosition'.
    """
    #  reads the data member QBarCategoryAxis::LabelPosition
    #      QBarCategoryAxisPrivate::m_labelPosition
    return QBarCategoryAxis.LabelPosition(self.uglySide.call(
        'ritual_get_23QBarCategoryAxisPrivate15m_labelPosition',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_categories.SET
  def _setM_categories(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QBarCategoryAxisPrivate::m_categories'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_categories', value, QStringList)
    #  writes the data member QStringList
    #      QBarCategoryAxisPrivate::m_categories
    self.uglySide.call(
        'ritual_set_23QBarCategoryAxisPrivate12m_categories',
        self._valueOf(value),
    )

  @m_minCategory.SET
  def _setM_minCategory(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QBarCategoryAxisPrivate::m_minCategory'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_minCategory', value, str)
    #  writes the data member QString QBarCategoryAxisPrivate::m_minCategory
    self.uglySide.call(
        'ritual_set_23QBarCategoryAxisPrivate13m_minCategory', value,
    )

  @m_maxCategory.SET
  def _setM_maxCategory(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QBarCategoryAxisPrivate::m_maxCategory'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_maxCategory', value, str)
    #  writes the data member QString QBarCategoryAxisPrivate::m_maxCategory
    self.uglySide.call(
        'ritual_set_23QBarCategoryAxisPrivate13m_maxCategory', value,
    )

  @m_min.SET
  def _setM_min(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QBarCategoryAxisPrivate::m_min'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_min', value, int, float)
    #  writes the data member qreal QBarCategoryAxisPrivate::m_min
    self.uglySide.call('ritual_set_23QBarCategoryAxisPrivate5m_min', value)

  @m_max.SET
  def _setM_max(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QBarCategoryAxisPrivate::m_max'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_max', value, int, float)
    #  writes the data member qreal QBarCategoryAxisPrivate::m_max
    self.uglySide.call('ritual_set_23QBarCategoryAxisPrivate5m_max', value)

  @m_count.SET
  def _setM_count(self, value: int) -> None:
    """
    Writes Qt's data member 'int QBarCategoryAxisPrivate::m_count'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_count', value, int)
    #  writes the data member int QBarCategoryAxisPrivate::m_count
    self.uglySide.call('ritual_set_23QBarCategoryAxisPrivate7m_count', value)

  @m_labelPosition.SET
  def _setM_labelPosition(
      self,
      value: QBarCategoryAxis.LabelPosition,
  ) -> None:
    """
    Writes Qt's data member 'QBarCategoryAxis::LabelPosition
    QBarCategoryAxisPrivate::m_labelPosition'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QBarCategoryAxis.LabelPosition):
      raise TypeException(
          'm_labelPosition', value, QBarCategoryAxis.LabelPosition)
    #  writes the data member QBarCategoryAxis::LabelPosition
    #      QBarCategoryAxisPrivate::m_labelPosition
    self.uglySide.call(
        'ritual_set_23QBarCategoryAxisPrivate15m_labelPosition', value.value,
    )

  @overload(QVariant, QVariant)
  def setRange(self, min: QVariant, max: QVariant) -> None:
    """
    Calls Qt's 'void QBarCategoryAxisPrivate::setRange(const QVariant &min,
    const QVariant &max)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbarcategoryaxisprivate.html#setRange

    Parameters
    ----------

    min : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    max : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QBarCategoryAxisPrivate::setRange(const QVariant &min, const
    #      QVariant &max)
    ritual = 'ritual_ZN23QBarCategoryAxisPrivate8setRangeERK8QVariantS2_'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QBarCategoryAxisPrivate8setRangeERK8QVariantS2_')
    self.uglySide.call(ritual, self._valueOf(min), self._valueOf(max))

  @overload(float, float)
  def setRange(self, min: float, max: float) -> None:
    """
    Calls Qt's 'void QBarCategoryAxisPrivate::setRange(qreal min, qreal
    max)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbarcategoryaxisprivate.html#setRange

    Parameters
    ----------

    min : float
      Passed on as it is.

    max : float
      Passed on as it is.
    """
    #  void QBarCategoryAxisPrivate::setRange(qreal min, qreal max)
    ritual = 'ritual_ZN23QBarCategoryAxisPrivate8setRangeEdd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QBarCategoryAxisPrivate8setRangeEdd'
    self.uglySide.call(ritual, min, max)

  @overload(str, str)
  def setRange(self, minCategory: str, maxCategory: str) -> None:
    """
    Calls Qt's 'void QBarCategoryAxisPrivate::setRange(const QString
    &minCategory, const QString &maxCategory)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbarcategoryaxisprivate.html#setRange

    Parameters
    ----------

    minCategory : str
      Passed on as it is: a QString is made of it for the call.

    maxCategory : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QBarCategoryAxisPrivate::setRange(const QString &minCategory,
    #      const QString &maxCategory)
    self.uglySide.call(
        'ritual_ZN23QBarCategoryAxisPrivate8setRangeERK7QStringS2_',
        minCategory, maxCategory,
    )

  @overload(QVariant)
  def setMin(self, min: QVariant) -> None:
    """
    Calls Qt's 'void QBarCategoryAxisPrivate::setMin(const QVariant &min)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbarcategoryaxisprivate.html#setMin

    Parameters
    ----------

    min : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QBarCategoryAxisPrivate::setMin(const QVariant &min)
    ritual = 'ritual_ZN23QBarCategoryAxisPrivate6setMinERK8QVariant'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QBarCategoryAxisPrivate6setMinERK8QVariant'
    self.uglySide.call(ritual, self._valueOf(min))

  @overload(QVariant)
  def setMax(self, max: QVariant) -> None:
    """
    Calls Qt's 'void QBarCategoryAxisPrivate::setMax(const QVariant &max)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbarcategoryaxisprivate.html#setMax

    Parameters
    ----------

    max : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QBarCategoryAxisPrivate::setMax(const QVariant &max)
    ritual = 'ritual_ZN23QBarCategoryAxisPrivate6setMaxERK8QVariant'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QBarCategoryAxisPrivate6setMaxERK8QVariant'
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
    'QBarCategoryAxisPrivate::QBarCategoryAxisPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbarcategoryaxisprivate.html
    """
    #  QBarCategoryAxisPrivate::QBarCategoryAxisPrivate()
    self._noteCreation(QBarCategoryAxisPrivate, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN23QBarCategoryAxisPrivateC1Ev',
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
    Calls Qt's 'qreal QBarCategoryAxisPrivate::min()'.

    Qt's own words: https://doc.qt.io/qt-6/qbarcategoryaxisprivate.html#min
    """
    #  qreal QBarCategoryAxisPrivate::min()
    ritual = 'ritual_ZN23QBarCategoryAxisPrivate3minEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QBarCategoryAxisPrivate3minEv'
    return self.uglySide.call(ritual)

  def max(self) -> float:
    """
    Calls Qt's 'qreal QBarCategoryAxisPrivate::max()'.

    Qt's own words: https://doc.qt.io/qt-6/qbarcategoryaxisprivate.html#max
    """
    #  qreal QBarCategoryAxisPrivate::max()
    ritual = 'ritual_ZN23QBarCategoryAxisPrivate3maxEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QBarCategoryAxisPrivate3maxEv'
    return self.uglySide.call(ritual)

  def q_func(self) -> Optional[QBarCategoryAxis]:
    """
    Calls Qt's 'QBarCategoryAxis *QBarCategoryAxisPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbarcategoryaxisprivate.html#q_func

    Returns
    -------

    Optional[QBarCategoryAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBarCategoryAxis *QBarCategoryAxisPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN23QBarCategoryAxisPrivate6q_funcEv',
    )
    return QBarCategoryAxis._cuteAt(address)
