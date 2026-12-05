"""
QQuickVelocityCalculator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickvelocitycalculator_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickVelocityCalculator to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QPointF
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']


class QQuickVelocityCalculator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickVelocityCalculator: a plain Python object
  standing in front of one C++ QQuickVelocityCalculator.

  C++ hands a QQuickVelocityCalculator around as a copy, so every C++
  QQuickVelocityCalculator behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickVelocityCalculator that has a ritual and that
  Python can call so far, 4 names in all: 'startMeasuring', 'stopMeasuring',
  'reset', 'velocity'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's QQuickVelocityCalculator that Python can read are
  attributes, 4 in all: 'm_point1', 'm_point2', 'm_point1Timestamp',
  'm_point2Timestamp'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickVelocityCalculator::~QQuickVelocityCalculator()': the
    destructor: Python removes its C++ QQuickVelocityCalculator by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQuickVelocityCalculator is created at the first use, not by
    'QQuickVelocityCalculator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickVelocityCalculator back gives a copy the ritual
    made for Python, in a new cute QQuickVelocityCalculator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickVelocityCalculator'

  #  Qt's '~QQuickVelocityCalculator()'. Naming it makes this a value class:
  #  Python owns every C++ QQuickVelocityCalculator behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QQuickVelocityCalculatorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickVelocityCalculator, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_point1 = Field()
  m_point2 = Field()
  m_point1Timestamp = Field()
  m_point2Timestamp = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_point1.GET
  def _getM_point1(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickVelocityCalculator::m_point1' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickVelocityCalculator. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickVelocityCalculator::m_point1
    address = self.uglySide.call(
        'ritual_get_24QQuickVelocityCalculator8m_point1',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_point2.GET
  def _getM_point2(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickVelocityCalculator::m_point2' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickVelocityCalculator. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickVelocityCalculator::m_point2
    address = self.uglySide.call(
        'ritual_get_24QQuickVelocityCalculator8m_point2',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_point1Timestamp.GET
  def _getM_point1Timestamp(self) -> int:
    """
    Reads Qt's data member 'qint64
    QQuickVelocityCalculator::m_point1Timestamp'.
    """
    #  reads the data member qint64
    #      QQuickVelocityCalculator::m_point1Timestamp
    return self.uglySide.call(
        'ritual_get_24QQuickVelocityCalculator17m_point1Timestamp',
    )

  @m_point2Timestamp.GET
  def _getM_point2Timestamp(self) -> int:
    """
    Reads Qt's data member 'qint64
    QQuickVelocityCalculator::m_point2Timestamp'.
    """
    #  reads the data member qint64
    #      QQuickVelocityCalculator::m_point2Timestamp
    return self.uglySide.call(
        'ritual_get_24QQuickVelocityCalculator17m_point2Timestamp',
    )

  def velocity(self) -> QPointF:
    """
    Calls Qt's 'QPointF QQuickVelocityCalculator::velocity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickvelocitycalculator.html#velocity

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QQuickVelocityCalculator::velocity() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickVelocityCalculator8velocityEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_point1.SET
  def _setM_point1(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickVelocityCalculator::m_point1'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_point1', value, QPointF)
    #  writes the data member QPointF QQuickVelocityCalculator::m_point1
    self.uglySide.call(
        'ritual_set_24QQuickVelocityCalculator8m_point1',
        self._valueOf(value, 'QPointF'),
    )

  @m_point2.SET
  def _setM_point2(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickVelocityCalculator::m_point2'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_point2', value, QPointF)
    #  writes the data member QPointF QQuickVelocityCalculator::m_point2
    self.uglySide.call(
        'ritual_set_24QQuickVelocityCalculator8m_point2',
        self._valueOf(value, 'QPointF'),
    )

  @m_point1Timestamp.SET
  def _setM_point1Timestamp(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QQuickVelocityCalculator::m_point1Timestamp'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_point1Timestamp', value, int)
    #  writes the data member qint64
    #      QQuickVelocityCalculator::m_point1Timestamp
    self.uglySide.call(
        'ritual_set_24QQuickVelocityCalculator17m_point1Timestamp', value,
    )

  @m_point2Timestamp.SET
  def _setM_point2Timestamp(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QQuickVelocityCalculator::m_point2Timestamp'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_point2Timestamp', value, int)
    #  writes the data member qint64
    #      QQuickVelocityCalculator::m_point2Timestamp
    self.uglySide.call(
        'ritual_set_24QQuickVelocityCalculator17m_point2Timestamp', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickVelocityCalculator:
    """
    Gives a new QQuickVelocityCalculator made by Qt's copy constructor: a C++
    QQuickVelocityCalculator of its own, which Python owns, holding what this
    one holds.
    """
    return QQuickVelocityCalculator(self)

  def __deepcopy__(self, memo: dict) -> QQuickVelocityCalculator:
    """As '__copy__': C++ copies a QQuickVelocityCalculator whole."""
    return QQuickVelocityCalculator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickVelocityCalculator::QQuickVelocityCalculator()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickvelocitycalculator.html
    """
    #  QQuickVelocityCalculator::QQuickVelocityCalculator()
    self._noteCreation(QQuickVelocityCalculator, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN24QQuickVelocityCalculatorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickVelocityCalculator) -> None:
    """
    Notes what was given, for Qt's
    'QQuickVelocityCalculator::QQuickVelocityCalculator(const
    QQuickVelocityCalculator &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickvelocitycalculator.html

    Parameters
    ----------

    other : QQuickVelocityCalculator
      Passed on as a value: Qt reads the C++ QQuickVelocityCalculator, which
      stays Python's own.
    """
    #  QQuickVelocityCalculator::QQuickVelocityCalculator(const
    #      QQuickVelocityCalculator &other)
    self._noteCreation(QQuickVelocityCalculator, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN24QQuickVelocityCalculatorC1ERKS_',
        self._valueOf(other),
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

  @overload(QPointF, int)
  def startMeasuring(self, point1: QPointF, timestamp: int) -> None:
    """
    Calls Qt's 'void QQuickVelocityCalculator::startMeasuring(const QPointF
    &point1, qint64 timestamp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickvelocitycalculator.html#startMeasuring

    Parameters
    ----------

    point1 : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    timestamp : int
      Passed on as it is.
    """
    #  void QQuickVelocityCalculator::startMeasuring(const QPointF &point1,
    #      qint64 timestamp)
    self.uglySide.call(
        'ritual_ZN24QQuickVelocityCalculator14startMeasuringERK7QPointFx',
        self._valueOf(point1, 'QPointF'), timestamp,
    )

  @overload(QPointF, int)
  def stopMeasuring(self, m_point2: QPointF, timestamp: int) -> None:
    """
    Calls Qt's 'void QQuickVelocityCalculator::stopMeasuring(const QPointF
    &m_point2, qint64 timestamp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickvelocitycalculator.html#stopMeasuring

    Parameters
    ----------

    m_point2 : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    timestamp : int
      Passed on as it is.
    """
    #  void QQuickVelocityCalculator::stopMeasuring(const QPointF &m_point2,
    #      qint64 timestamp)
    self.uglySide.call(
        'ritual_ZN24QQuickVelocityCalculator13stopMeasuringERK7QPointFx',
        self._valueOf(m_point2, 'QPointF'), timestamp,
    )

  def reset(self) -> None:
    """
    Calls Qt's 'void QQuickVelocityCalculator::reset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickvelocitycalculator.html#reset
    """
    #  void QQuickVelocityCalculator::reset()
    self.uglySide.call('ritual_ZN24QQuickVelocityCalculator5resetEv')
