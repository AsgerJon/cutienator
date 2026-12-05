"""
QCategoryAxisPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/qcategoryaxis_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QCategoryAxisPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QStringList
from . import QCategoryAxis, QValueAxisPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtWidgets import QGraphicsItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGraphicsItem = WAIT['QGraphicsItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCategoryAxisPrivate(QValueAxisPrivate):
  """
  The cute side of Qt's QCategoryAxisPrivate: a plain Python object standing
  in front of one C++ QCategoryAxisPrivate.

  It is built on the cute 'QValueAxisPrivate', as Qt's QCategoryAxisPrivate
  is built on Qt's QValueAxisPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QCategoryAxisPrivate that has a ritual and that
  Python can call so far, 5 names in all: 'metaObject', 'tr',
  'initializeGraphics', 'ticksCount', 'q_func'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QCategoryAxisPrivate
  that Python can read are attributes, 3 in all: 'm_categories',
  'm_categoryMinimum', 'm_labelsPosition'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QCategoryAxisPrivate::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QCategoryAxisPrivate::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QCategoryAxisPrivate::~QCategoryAxisPrivate()': the destructor:
    Python never removes a C++ QCategoryAxisPrivate.
  - Qt's 'const QCategoryAxis *QCategoryAxisPrivate::q_func() const': takes
    in Python what 'QCategoryAxis *QCategoryAxisPrivate::q_func()' takes.

  What has no ritual
  ------------------

  2 of the 12 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QCategoryAxisPrivate is created at the first use, not by
    'QCategoryAxisPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCategoryAxisPrivate.
  - Qt tells when it has removed the C++ QCategoryAxisPrivate. Every call on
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
    Calls Qt's 'QString QCategoryAxisPrivate::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qcategoryaxisprivate.html#tr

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
    #  QString QCategoryAxisPrivate::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN20QCategoryAxisPrivate2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCategoryAxisPrivate'

  #  What C++ makes a QCategoryAxisPrivate of, unasked, where a
  #  QCategoryAxisPrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QCategoryAxisPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QCategoryAxis',)

  #  A C++ QCategoryAxisPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCategoryAxisPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCategoryAxisPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_categories = Field()
  m_categoryMinimum = Field()
  m_labelsPosition = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_categories.GET
  def _getM_categories(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QCategoryAxisPrivate::m_categories'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QCategoryAxisPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList QCategoryAxisPrivate::m_categories
    address = self.uglySide.call(
        'ritual_get_20QCategoryAxisPrivate12m_categories',
    )
    return QStringList._cuteInside(address, self)

  @m_categoryMinimum.GET
  def _getM_categoryMinimum(self) -> float:
    """
    Reads Qt's data member 'qreal QCategoryAxisPrivate::m_categoryMinimum'.
    """
    #  reads the data member qreal QCategoryAxisPrivate::m_categoryMinimum
    return self.uglySide.call(
        'ritual_get_20QCategoryAxisPrivate17m_categoryMinimum',
    )

  @m_labelsPosition.GET
  def _getM_labelsPosition(self) -> QCategoryAxis.AxisLabelsPosition:
    """
    Reads Qt's data member 'QCategoryAxis::AxisLabelsPosition
    QCategoryAxisPrivate::m_labelsPosition'.
    """
    #  reads the data member QCategoryAxis::AxisLabelsPosition
    #      QCategoryAxisPrivate::m_labelsPosition
    return QCategoryAxis.AxisLabelsPosition(self.uglySide.call(
        'ritual_get_20QCategoryAxisPrivate16m_labelsPosition',
    ))

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QCategoryAxisPrivate::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcategoryaxisprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QCategoryAxisPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QCategoryAxisPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def ticksCount(self) -> int:
    """
    Calls Qt's 'int QCategoryAxisPrivate::ticksCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcategoryaxisprivate.html#ticksCount
    """
    #  int QCategoryAxisPrivate::ticksCount() const
    return self.uglySide.call(
        'ritual_ZNK20QCategoryAxisPrivate10ticksCountEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_categories.SET
  def _setM_categories(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QCategoryAxisPrivate::m_categories'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_categories', value, QStringList)
    #  writes the data member QStringList QCategoryAxisPrivate::m_categories
    self.uglySide.call(
        'ritual_set_20QCategoryAxisPrivate12m_categories',
        self._valueOf(value),
    )

  @m_categoryMinimum.SET
  def _setM_categoryMinimum(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCategoryAxisPrivate::m_categoryMinimum'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_categoryMinimum', value, int, float)
    #  writes the data member qreal QCategoryAxisPrivate::m_categoryMinimum
    self.uglySide.call(
        'ritual_set_20QCategoryAxisPrivate17m_categoryMinimum', value,
    )

  @m_labelsPosition.SET
  def _setM_labelsPosition(
      self,
      value: QCategoryAxis.AxisLabelsPosition,
  ) -> None:
    """
    Writes Qt's data member 'QCategoryAxis::AxisLabelsPosition
    QCategoryAxisPrivate::m_labelsPosition'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QCategoryAxis.AxisLabelsPosition):
      raise TypeException(
          'm_labelsPosition', value, QCategoryAxis.AxisLabelsPosition)
    #  writes the data member QCategoryAxis::AxisLabelsPosition
    #      QCategoryAxisPrivate::m_labelsPosition
    self.uglySide.call(
        'ritual_set_20QCategoryAxisPrivate16m_labelsPosition', value.value,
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

  @overload(QCategoryAxis)
  @overload(NoneType)
  def __init__(self, q: Optional[QCategoryAxis]) -> None:
    """
    Notes what was given, for Qt's
    'QCategoryAxisPrivate::QCategoryAxisPrivate(QCategoryAxis *q)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcategoryaxisprivate.html#QCategoryAxisPrivate

    Parameters
    ----------

    q : Optional[QCategoryAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QCategoryAxisPrivate::QCategoryAxisPrivate(QCategoryAxis *q)
    self._noteCreation(QCategoryAxisPrivate, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN20QCategoryAxisPrivateC1EP13QCategoryAxis',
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
    Calls Qt's 'void QCategoryAxisPrivate::initializeGraphics(QGraphicsItem
    *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcategoryaxisprivate.html#initializeGraphics

    Parameters
    ----------

    parent : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCategoryAxisPrivate::initializeGraphics(QGraphicsItem *parent)
    ritual = (
        'ritual_ZN20QCategoryAxisPrivate18initializeGraphicsEP13QGraphicsIt'
        'em')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QCategoryAxisPrivate18initializeGraphicsEP13QGrap'
          'hicsItem')
    self.uglySide.call(ritual, self._addressOf(parent, 'QGraphicsItem'))

  def q_func(self) -> Optional[QCategoryAxis]:
    """
    Calls Qt's 'QCategoryAxis *QCategoryAxisPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qcategoryaxisprivate.html#q_func

    Returns
    -------

    Optional[QCategoryAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCategoryAxis *QCategoryAxisPrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QCategoryAxisPrivate6q_funcEv')
    return QCategoryAxis._cuteAt(address)
