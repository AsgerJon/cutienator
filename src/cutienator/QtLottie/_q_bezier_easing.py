"""
QBezierEasing binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLottie/6.12.0/QtLottie/private/qbeziereasing_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QBezierEasing to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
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
  from ..QtGui import QBezier
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']


class QBezierEasing(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBezierEasing: a plain Python object standing in
  front of one C++ QBezierEasing.

  C++ hands a QBezierEasing around as a copy, so every C++ QBezierEasing
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QBezierEasing that has a ritual and that Python can
  call so far, 4 names in all: 'addCubicBezierSegment', 'valueForProgress',
  'bezier', 'tForX'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's QBezierEasing that Python can read are attributes,
  1 in all: 'mBezier'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QBezierEasing::~QBezierEasing()': the destructor: Python removes
    its C++ QBezierEasing by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QBezierEasing is created at the first use, not by
    'QBezierEasing(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QBezierEasing back gives a copy the ritual made for
    Python, in a new cute QBezierEasing.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBezierEasing'

  #  Qt's '~QBezierEasing()'. Naming it makes this a value class: Python owns
  #  every C++ QBezierEasing behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QBezierEasingD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBezierEasing, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  mBezier = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mBezier.GET
  def _getMBezier(self) -> QBezier:
    """
    Reads Qt's data member 'QBezier QBezierEasing::mBezier' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QBezierEasing. It keeps this object alive while it is held.
    """
    #  reads the data member QBezier QBezierEasing::mBezier
    address = self.uglySide.call('ritual_get_13QBezierEasing7mBezier')
    from ..QtGui import QBezier
    return QBezier._cuteInside(address, self)

  @overload(float)
  def valueForProgress(self, progress: float) -> float:
    """
    Calls Qt's 'qreal QBezierEasing::valueForProgress(qreal progress) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbeziereasing.html#valueForProgress

    Parameters
    ----------

    progress : float
      Passed on as it is.
    """
    #  qreal QBezierEasing::valueForProgress(qreal progress) const
    return self.uglySide.call(
        'ritual_ZNK13QBezierEasing16valueForProgressEd', progress,
    )

  def bezier(self) -> QBezier:
    """
    Calls Qt's 'QBezier QBezierEasing::bezier() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbeziereasing.html#bezier

    Returns
    -------

    QBezier
      A new cute QBezier around the copy Qt gave back. Python owns it.
    """
    #  QBezier QBezierEasing::bezier() const
    address = self.uglySide.call('ritual_ZNK13QBezierEasing6bezierEv')
    from ..QtGui import QBezier
    return QBezier._cuteOwning(address)

  @overload(float)
  def tForX(self, x: float) -> float:
    """
    Calls Qt's 'qreal QBezierEasing::tForX(qreal x) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbeziereasing.html#tForX

    Parameters
    ----------

    x : float
      Passed on as it is.
    """
    #  qreal QBezierEasing::tForX(qreal x) const
    return self.uglySide.call('ritual_ZNK13QBezierEasing5tForXEd', x)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mBezier.SET
  def _setMBezier(self, value: QBezier) -> None:
    """
    Writes Qt's data member 'QBezier QBezierEasing::mBezier'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBezier
    if not isinstance(value, QBezier):
      raise TypeException('mBezier', value, QBezier)
    #  writes the data member QBezier QBezierEasing::mBezier
    self.uglySide.call(
        'ritual_set_13QBezierEasing7mBezier', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QBezierEasing:
    """
    Gives a new QBezierEasing made by Qt's copy constructor: a C++
    QBezierEasing of its own, which Python owns, holding what this one holds.
    """
    return QBezierEasing(self)

  def __deepcopy__(self, memo: dict) -> QBezierEasing:
    """As '__copy__': C++ copies a QBezierEasing whole."""
    return QBezierEasing(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QBezierEasing::QBezierEasing()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbeziereasing.html#QBezierEasing
    """
    #  QBezierEasing::QBezierEasing()
    self._noteCreation(QBezierEasing, lambda: Rituals.callFrom(
        'QtLottie', 'ritual_ZN13QBezierEasingC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QBezierEasing) -> None:
    """
    Notes what was given, for Qt's 'QBezierEasing::QBezierEasing(const
    QBezierEasing &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbeziereasing.html#QBezierEasing

    Parameters
    ----------

    other : QBezierEasing
      Passed on as a value: Qt reads the C++ QBezierEasing, which stays
      Python's own.
    """
    #  QBezierEasing::QBezierEasing(const QBezierEasing &other)
    self._noteCreation(QBezierEasing, lambda: Rituals.callFrom(
        'QtLottie', 'ritual_ZN13QBezierEasingC1ERKS_', self._valueOf(other),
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

  @overload(QPointF, QPointF, QPointF)
  def addCubicBezierSegment(
      self,
      c1: QPointF,
      c2: QPointF,
      endPoint: QPointF,
  ) -> None:
    """
    Calls Qt's 'void QBezierEasing::addCubicBezierSegment(const QPointF &c1,
    const QPointF &c2, const QPointF &endPoint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbeziereasing.html#addCubicBezierSegment

    Parameters
    ----------

    c1 : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    c2 : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    endPoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QBezierEasing::addCubicBezierSegment(const QPointF &c1, const
    #      QPointF &c2, const QPointF &endPoint)
    self.uglySide.call(
        'ritual_ZN13QBezierEasing21addCubicBezierSegmentERK7QPointFS2_S2_',
        self._valueOf(c1, 'QPointF'), self._valueOf(c2, 'QPointF'),
        self._valueOf(endPoint, 'QPointF'),
    )
