"""
QValueAxisPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/qvalueaxis_p.h, Qt 6.12.0. Changes made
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

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QAbstractAxisPrivate, QValueAxis

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QVariant
  from ..QtWidgets import QGraphicsItem
  from . import AbstractDomain
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  AbstractDomain = WAIT['AbstractDomain']
  QGraphicsItem = WAIT['QGraphicsItem']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QValueAxisPrivate(QAbstractAxisPrivate):
  """
  The cute side of Qt's QValueAxisPrivate: a plain Python object standing in
  front of one C++ QValueAxisPrivate.

  It is built on the cute 'QAbstractAxisPrivate', as Qt's QValueAxisPrivate
  is built on Qt's QAbstractAxisPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QValueAxisPrivate that has a ritual and that Python
  can call so far, 12 names in all: 'metaObject', 'tr', 'initializeGraphics',
  'initializeDomain', 'min', 'max', 'setRange', 'tickInterval', 'tickAnchor',
  'setMin', 'setMax', 'q_func'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QValueAxisPrivate that Python can read
  are attributes, 9 in all: 'm_min', 'm_max', 'm_tickCount',
  'm_minorTickCount', 'm_format', 'm_applying', 'm_tickInterval',
  'm_tickAnchor', 'm_tickType'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QValueAxisPrivate::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QValueAxisPrivate::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QValueAxisPrivate::~QValueAxisPrivate()': the destructor: Python
    never removes a C++ QValueAxisPrivate.
  - Qt's 'const QValueAxis *QValueAxisPrivate::q_func() const': takes in
    Python what 'QValueAxis *QValueAxisPrivate::q_func()' takes.

  What has no ritual
  ------------------

  2 of the 20 functions Qt declares: 2 not a gap.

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
  - Qt tells when it has removed the C++ QValueAxisPrivate. Every call on the
    cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString QValueAxisPrivate::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qvalueaxisprivate.html#tr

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
    #  QString QValueAxisPrivate::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN17QValueAxisPrivate2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QValueAxisPrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtCharts'

  #  What C++ makes a QValueAxisPrivate of, unasked, where a
  #  QValueAxisPrivate is taken: the one argument of each constructor Qt does
  #  not declare 'explicit'. A call given one of these where a
  #  QValueAxisPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QValueAxis',)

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
  m_tickCount = Field()
  m_minorTickCount = Field()
  m_format = Field()
  m_applying = Field()
  m_tickInterval = Field()
  m_tickAnchor = Field()
  m_tickType = Field()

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

  @m_tickCount.GET
  def _getM_tickCount(self) -> int:
    """
    Reads Qt's data member 'int QValueAxisPrivate::m_tickCount'.
    """
    #  reads the data member int QValueAxisPrivate::m_tickCount
    return self.uglySide.call('ritual_get_17QValueAxisPrivate11m_tickCount')

  @m_minorTickCount.GET
  def _getM_minorTickCount(self) -> int:
    """
    Reads Qt's data member 'int QValueAxisPrivate::m_minorTickCount'.
    """
    #  reads the data member int QValueAxisPrivate::m_minorTickCount
    return self.uglySide.call(
        'ritual_get_17QValueAxisPrivate16m_minorTickCount',
    )

  @m_format.GET
  def _getM_format(self) -> str:
    """
    Reads Qt's data member 'QString QValueAxisPrivate::m_format'.
    """
    #  reads the data member QString QValueAxisPrivate::m_format
    return self.uglySide.call('ritual_get_17QValueAxisPrivate8m_format')

  @m_applying.GET
  def _getM_applying(self) -> bool:
    """
    Reads Qt's data member 'bool QValueAxisPrivate::m_applying'.
    """
    #  reads the data member bool QValueAxisPrivate::m_applying
    return self.uglySide.call('ritual_get_17QValueAxisPrivate10m_applying')

  @m_tickInterval.GET
  def _getM_tickInterval(self) -> float:
    """
    Reads Qt's data member 'qreal QValueAxisPrivate::m_tickInterval'.
    """
    #  reads the data member qreal QValueAxisPrivate::m_tickInterval
    return self.uglySide.call(
        'ritual_get_17QValueAxisPrivate14m_tickInterval',
    )

  @m_tickAnchor.GET
  def _getM_tickAnchor(self) -> float:
    """
    Reads Qt's data member 'qreal QValueAxisPrivate::m_tickAnchor'.
    """
    #  reads the data member qreal QValueAxisPrivate::m_tickAnchor
    return self.uglySide.call('ritual_get_17QValueAxisPrivate12m_tickAnchor')

  @m_tickType.GET
  def _getM_tickType(self) -> QValueAxis.TickType:
    """
    Reads Qt's data member 'QValueAxis::TickType
    QValueAxisPrivate::m_tickType'.
    """
    #  reads the data member QValueAxis::TickType
    #      QValueAxisPrivate::m_tickType
    return QValueAxis.TickType(self.uglySide.call(
        'ritual_get_17QValueAxisPrivate10m_tickType',
    ))

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QValueAxisPrivate::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvalueaxisprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QValueAxisPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK17QValueAxisPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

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

  @m_tickCount.SET
  def _setM_tickCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QValueAxisPrivate::m_tickCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_tickCount', value, int)
    #  writes the data member int QValueAxisPrivate::m_tickCount
    self.uglySide.call('ritual_set_17QValueAxisPrivate11m_tickCount', value)

  @m_minorTickCount.SET
  def _setM_minorTickCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QValueAxisPrivate::m_minorTickCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_minorTickCount', value, int)
    #  writes the data member int QValueAxisPrivate::m_minorTickCount
    self.uglySide.call(
        'ritual_set_17QValueAxisPrivate16m_minorTickCount', value,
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

  @m_applying.SET
  def _setM_applying(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QValueAxisPrivate::m_applying'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_applying', value, bool)
    #  writes the data member bool QValueAxisPrivate::m_applying
    self.uglySide.call('ritual_set_17QValueAxisPrivate10m_applying', value)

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

  @m_tickType.SET
  def _setM_tickType(self, value: QValueAxis.TickType) -> None:
    """
    Writes Qt's data member 'QValueAxis::TickType
    QValueAxisPrivate::m_tickType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QValueAxis.TickType):
      raise TypeException('m_tickType', value, QValueAxis.TickType)
    #  writes the data member QValueAxis::TickType
    #      QValueAxisPrivate::m_tickType
    self.uglySide.call(
        'ritual_set_17QValueAxisPrivate10m_tickType', value.value,
    )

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

  @overload(QValueAxis)
  @overload(NoneType)
  def __init__(self, q: Optional[QValueAxis]) -> None:
    """
    Notes what was given, for Qt's
    'QValueAxisPrivate::QValueAxisPrivate(QValueAxis *q)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalueaxisprivate.html#QValueAxisPrivate

    Parameters
    ----------

    q : Optional[QValueAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QValueAxisPrivate::QValueAxisPrivate(QValueAxis *q)
    self._noteCreation(QValueAxisPrivate, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN17QValueAxisPrivateC1EP10QValueAxis',
        self._addressOf(q),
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

  @overload(QGraphicsItem)
  @overload(NoneType)
  def initializeGraphics(self, parent: Optional[QGraphicsItem]) -> None:
    """
    Calls Qt's 'void QValueAxisPrivate::initializeGraphics(QGraphicsItem
    *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalueaxisprivate.html#initializeGraphics

    Parameters
    ----------

    parent : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QValueAxisPrivate::initializeGraphics(QGraphicsItem *parent)
    ritual = (
        'ritual_ZN17QValueAxisPrivate18initializeGraphicsEP13QGraphicsItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QValueAxisPrivate18initializeGraphicsEP13QGraphic'
          'sItem')
    self.uglySide.call(ritual, self._addressOf(parent, 'QGraphicsItem'))

  @overload(AbstractDomain)
  @overload(NoneType)
  def initializeDomain(self, domain: Optional[AbstractDomain]) -> None:
    """
    Calls Qt's 'void QValueAxisPrivate::initializeDomain(AbstractDomain
    *domain)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalueaxisprivate.html#initializeDomain

    Parameters
    ----------

    domain : Optional[AbstractDomain]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QValueAxisPrivate::initializeDomain(AbstractDomain *domain)
    ritual = (
        'ritual_ZN17QValueAxisPrivate16initializeDomainEP14AbstractDomain')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QValueAxisPrivate16initializeDomainEP14AbstractDo'
          'main')
    self.uglySide.call(ritual, self._addressOf(domain))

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

  def tickInterval(self) -> float:
    """
    Calls Qt's 'qreal QValueAxisPrivate::tickInterval()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalueaxisprivate.html#tickInterval
    """
    #  qreal QValueAxisPrivate::tickInterval()
    return self.uglySide.call('ritual_ZN17QValueAxisPrivate12tickIntervalEv')

  def tickAnchor(self) -> float:
    """
    Calls Qt's 'qreal QValueAxisPrivate::tickAnchor()'.

    Qt's own words: https://doc.qt.io/qt-6/qvalueaxisprivate.html#tickAnchor
    """
    #  qreal QValueAxisPrivate::tickAnchor()
    return self.uglySide.call('ritual_ZN17QValueAxisPrivate10tickAnchorEv')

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
    return QValueAxis._cuteAt(address)
