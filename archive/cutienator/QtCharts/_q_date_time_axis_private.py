"""
QDateTimeAxisPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/qdatetimeaxis_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QDateTimeAxisPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QAbstractAxisPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QVariant
  from ..QtWidgets import QGraphicsItem
  from . import AbstractDomain, QDateTimeAxis
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  AbstractDomain = WAIT['AbstractDomain']
  QDateTimeAxis = WAIT['QtCharts:QDateTimeAxis']
  QGraphicsItem = WAIT['QGraphicsItem']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDateTimeAxisPrivate(QAbstractAxisPrivate):
  """
  The cute side of Qt's QDateTimeAxisPrivate: a plain Python object standing
  in front of one C++ QDateTimeAxisPrivate.

  It is built on the cute 'QAbstractAxisPrivate', as Qt's
  QDateTimeAxisPrivate is built on Qt's QAbstractAxisPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QDateTimeAxisPrivate that has a ritual and that
  Python can call so far, 10 names in all: 'metaObject', 'tr',
  'initializeGraphics', 'initializeDomain', 'setMin', 'setMax', 'setRange',
  'min', 'max', 'q_func'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QDateTimeAxisPrivate that Python can
  read are attributes, 4 in all: 'm_min', 'm_max', 'm_tickCount', 'm_format';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QDateTimeAxisPrivate::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QDateTimeAxisPrivate::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QDateTimeAxisPrivate::~QDateTimeAxisPrivate()': the destructor:
    Python never removes a C++ QDateTimeAxisPrivate.
  - Qt's 'const QDateTimeAxis *QDateTimeAxisPrivate::q_func() const': takes
    in Python what 'QDateTimeAxis *QDateTimeAxisPrivate::q_func()' takes.

  What has no ritual
  ------------------

  3 of the 19 functions Qt declares: 2 not a gap; 1 cannot be called and
  cannot be called through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QDateTimeAxisPrivate is created at the first use, not by
    'QDateTimeAxisPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDateTimeAxisPrivate.
  - Qt tells when it has removed the C++ QDateTimeAxisPrivate. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QDateTimeAxisPrivate that has no cute function yet,
    'tickCount', holds a function that raises 'NotImplementedError', and its
    docstring says why.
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
    Calls Qt's 'QString QDateTimeAxisPrivate::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeaxisprivate.html#tr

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
    #  QString QDateTimeAxisPrivate::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN20QDateTimeAxisPrivate2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDateTimeAxisPrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtCharts'

  #  What C++ makes a QDateTimeAxisPrivate of, unasked, where a
  #  QDateTimeAxisPrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QDateTimeAxisPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QDateTimeAxis',)

  #  A C++ QDateTimeAxisPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDateTimeAxisPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDateTimeAxisPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_min = Field()
  m_max = Field()
  m_tickCount = Field()
  m_format = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_min.GET
  def _getM_min(self) -> float:
    """
    Reads Qt's data member 'qreal QDateTimeAxisPrivate::m_min'.
    """
    #  reads the data member qreal QDateTimeAxisPrivate::m_min
    return self.uglySide.call('ritual_get_20QDateTimeAxisPrivate5m_min')

  @m_max.GET
  def _getM_max(self) -> float:
    """
    Reads Qt's data member 'qreal QDateTimeAxisPrivate::m_max'.
    """
    #  reads the data member qreal QDateTimeAxisPrivate::m_max
    return self.uglySide.call('ritual_get_20QDateTimeAxisPrivate5m_max')

  @m_tickCount.GET
  def _getM_tickCount(self) -> int:
    """
    Reads Qt's data member 'int QDateTimeAxisPrivate::m_tickCount'.
    """
    #  reads the data member int QDateTimeAxisPrivate::m_tickCount
    return self.uglySide.call(
        'ritual_get_20QDateTimeAxisPrivate11m_tickCount',
    )

  @m_format.GET
  def _getM_format(self) -> str:
    """
    Reads Qt's data member 'QString QDateTimeAxisPrivate::m_format'.
    """
    #  reads the data member QString QDateTimeAxisPrivate::m_format
    return self.uglySide.call('ritual_get_20QDateTimeAxisPrivate8m_format')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QDateTimeAxisPrivate::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetimeaxisprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QDateTimeAxisPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QDateTimeAxisPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_min.SET
  def _setM_min(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QDateTimeAxisPrivate::m_min'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_min', value, int, float)
    #  writes the data member qreal QDateTimeAxisPrivate::m_min
    self.uglySide.call('ritual_set_20QDateTimeAxisPrivate5m_min', value)

  @m_max.SET
  def _setM_max(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QDateTimeAxisPrivate::m_max'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_max', value, int, float)
    #  writes the data member qreal QDateTimeAxisPrivate::m_max
    self.uglySide.call('ritual_set_20QDateTimeAxisPrivate5m_max', value)

  @m_tickCount.SET
  def _setM_tickCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QDateTimeAxisPrivate::m_tickCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_tickCount', value, int)
    #  writes the data member int QDateTimeAxisPrivate::m_tickCount
    self.uglySide.call(
        'ritual_set_20QDateTimeAxisPrivate11m_tickCount', value,
    )

  @m_format.SET
  def _setM_format(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDateTimeAxisPrivate::m_format'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_format', value, str)
    #  writes the data member QString QDateTimeAxisPrivate::m_format
    self.uglySide.call('ritual_set_20QDateTimeAxisPrivate8m_format', value)

  @overload(QVariant)
  def setMin(self, min: QVariant) -> None:
    """
    Calls Qt's 'void QDateTimeAxisPrivate::setMin(const QVariant &min)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeaxisprivate.html#setMin

    Parameters
    ----------

    min : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QDateTimeAxisPrivate::setMin(const QVariant &min)
    ritual = 'ritual_ZN20QDateTimeAxisPrivate6setMinERK8QVariant'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QDateTimeAxisPrivate6setMinERK8QVariant'
    self.uglySide.call(ritual, self._valueOf(min))

  @overload(QVariant)
  def setMax(self, max: QVariant) -> None:
    """
    Calls Qt's 'void QDateTimeAxisPrivate::setMax(const QVariant &max)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeaxisprivate.html#setMax

    Parameters
    ----------

    max : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QDateTimeAxisPrivate::setMax(const QVariant &max)
    ritual = 'ritual_ZN20QDateTimeAxisPrivate6setMaxERK8QVariant'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QDateTimeAxisPrivate6setMaxERK8QVariant'
    self.uglySide.call(ritual, self._valueOf(max))

  @overload(QVariant, QVariant)
  def setRange(self, min: QVariant, max: QVariant) -> None:
    """
    Calls Qt's 'void QDateTimeAxisPrivate::setRange(const QVariant &min,
    const QVariant &max)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeaxisprivate.html#setRange

    Parameters
    ----------

    min : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    max : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QDateTimeAxisPrivate::setRange(const QVariant &min, const
    #      QVariant &max)
    ritual = 'ritual_ZN20QDateTimeAxisPrivate8setRangeERK8QVariantS2_'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QDateTimeAxisPrivate8setRangeERK8QVariantS2_'
    self.uglySide.call(ritual, self._valueOf(min), self._valueOf(max))

  @overload(float, float)
  def setRange(self, min: float, max: float) -> None:
    """
    Calls Qt's 'void QDateTimeAxisPrivate::setRange(qreal min, qreal max)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeaxisprivate.html#setRange

    Parameters
    ----------

    min : float
      Passed on as it is.

    max : float
      Passed on as it is.
    """
    #  void QDateTimeAxisPrivate::setRange(qreal min, qreal max)
    ritual = 'ritual_ZN20QDateTimeAxisPrivate8setRangeEdd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QDateTimeAxisPrivate8setRangeEdd'
    self.uglySide.call(ritual, min, max)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QDateTimeAxis)
  @overload(NoneType)
  def __init__(self, q: Optional[QDateTimeAxis]) -> None:
    """
    Notes what was given, for Qt's
    'QDateTimeAxisPrivate::QDateTimeAxisPrivate(QDateTimeAxis *q)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetimeaxisprivate.html#QDateTimeAxisPrivate

    Parameters
    ----------

    q : Optional[QDateTimeAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QDateTimeAxisPrivate::QDateTimeAxisPrivate(QDateTimeAxis *q)
    self._noteCreation(QDateTimeAxisPrivate, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN20QDateTimeAxisPrivateC1EP13QDateTimeAxis',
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
    Calls Qt's 'void QDateTimeAxisPrivate::initializeGraphics(QGraphicsItem
    *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetimeaxisprivate.html#initializeGraphics

    Parameters
    ----------

    parent : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDateTimeAxisPrivate::initializeGraphics(QGraphicsItem *parent)
    ritual = (
        'ritual_ZN20QDateTimeAxisPrivate18initializeGraphicsEP13QGraphicsIt'
        'em')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QDateTimeAxisPrivate18initializeGraphicsEP13QGrap'
          'hicsItem')
    self.uglySide.call(ritual, self._addressOf(parent, 'QGraphicsItem'))

  @overload(AbstractDomain)
  @overload(NoneType)
  def initializeDomain(self, domain: Optional[AbstractDomain]) -> None:
    """
    Calls Qt's 'void QDateTimeAxisPrivate::initializeDomain(AbstractDomain
    *domain)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetimeaxisprivate.html#initializeDomain

    Parameters
    ----------

    domain : Optional[AbstractDomain]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDateTimeAxisPrivate::initializeDomain(AbstractDomain *domain)
    ritual = (
        'ritual_ZN20QDateTimeAxisPrivate16initializeDomainEP14AbstractDomai'
        'n')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QDateTimeAxisPrivate16initializeDomainEP14Abstrac'
          'tDomain')
    self.uglySide.call(ritual, self._addressOf(domain))

  def min(self) -> float:
    """
    Calls Qt's 'qreal QDateTimeAxisPrivate::min()'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeaxisprivate.html#min
    """
    #  qreal QDateTimeAxisPrivate::min()
    ritual = 'ritual_ZN20QDateTimeAxisPrivate3minEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QDateTimeAxisPrivate3minEv'
    return self.uglySide.call(ritual)

  def max(self) -> float:
    """
    Calls Qt's 'qreal QDateTimeAxisPrivate::max()'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeaxisprivate.html#max
    """
    #  qreal QDateTimeAxisPrivate::max()
    ritual = 'ritual_ZN20QDateTimeAxisPrivate3maxEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QDateTimeAxisPrivate3maxEv'
    return self.uglySide.call(ritual)

  def q_func(self) -> Optional[QDateTimeAxis]:
    """
    Calls Qt's 'QDateTimeAxis *QDateTimeAxisPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeaxisprivate.html#q_func

    Returns
    -------

    Optional[QDateTimeAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDateTimeAxis *QDateTimeAxisPrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QDateTimeAxisPrivate6q_funcEv')
    from . import QDateTimeAxis
    return QDateTimeAxis._cuteAt(address)

  @staticmethod
  def tickCount(*__, **_) -> Never:
    """
    Qt's 'int QDateTimeAxisPrivate::tickCount() const': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QDateTimeAxisPrivate.tickCount' has no cute function yet. Qt's "
        "'int QDateTimeAxisPrivate::tickCount() const': cannot be called "
        "and cannot be called through the meta-object and cannot be copied: "
        "no header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")
