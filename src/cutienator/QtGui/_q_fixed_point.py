"""
QFixedPoint binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qfixed_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QFixedPoint to be private: it declares the class in a header it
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
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QPointF
  from . import QFixed
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFixed = WAIT['QFixed']
  QPointF = WAIT['QPointF']


class QFixedPoint(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFixedPoint: a plain Python object standing in front
  of one C++ QFixedPoint.

  C++ hands a QFixedPoint around as a copy, so every C++ QFixedPoint behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QFixedPoint that has a ritual and that Python can
  call so far, 3 names in all: 'toPointF', 'fromPointF', '__eq__'. It can be
  made from Python, in 3 ways; see '__init__'. The data members of Qt's
  QFixedPoint that Python can read are attributes, 2 in all: 'x', 'y'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFixedPoint::~QFixedPoint()': the destructor: Python removes its
    C++ QFixedPoint by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QFixedPoint is created at the first use, not by
    'QFixedPoint(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QFixedPoint back gives a copy the ritual made for
    Python, in a new cute QFixedPoint.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QPointF)
  def fromPointF(p: QPointF) -> QFixedPoint:
    """
    Calls Qt's 'QFixedPoint QFixedPoint::fromPointF(const QPointF &p)'.

    Qt's own words: https://doc.qt.io/qt-6/qfixedpoint.html#fromPointF

    Parameters
    ----------

    p : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    QFixedPoint
      A new cute QFixedPoint around the copy Qt gave back. Python owns it.
    """
    #  QFixedPoint QFixedPoint::fromPointF(const QPointF &p)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN11QFixedPoint10fromPointFERK7QPointF',
        CuteMixin._valueOf(p, 'QPointF'),
    )
    return QFixedPoint._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFixedPoint'

  #  Qt's '~QFixedPoint()'. Naming it makes this a value class: Python owns
  #  every C++ QFixedPoint behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QFixedPointD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFixedPoint, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  x = Field()
  y = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.GET
  def _getX(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QFixedPoint::x' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QFixedPoint. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QFixedPoint::x
    address = self.uglySide.call('ritual_get_11QFixedPoint1x')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @y.GET
  def _getY(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QFixedPoint::y' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QFixedPoint. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QFixedPoint::y
    address = self.uglySide.call('ritual_get_11QFixedPoint1y')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  def toPointF(self) -> QPointF:
    """
    Calls Qt's 'QPointF QFixedPoint::toPointF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfixedpoint.html#toPointF

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QFixedPoint::toPointF() const
    address = self.uglySide.call('ritual_ZNK11QFixedPoint8toPointFEv')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.SET
  def _setX(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QFixedPoint::x'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('x', value, QFixed)
    #  writes the data member QFixed QFixedPoint::x
    self.uglySide.call('ritual_set_11QFixedPoint1x', self._valueOf(value))

  @y.SET
  def _setY(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QFixedPoint::y'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('y', value, QFixed)
    #  writes the data member QFixed QFixedPoint::y
    self.uglySide.call('ritual_set_11QFixedPoint1y', self._valueOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QFixedPoint:
    """
    Gives a new QFixedPoint made by Qt's copy constructor: a C++ QFixedPoint
    of its own, which Python owns, holding what this one holds.
    """
    return QFixedPoint(self)

  def __deepcopy__(self, memo: dict) -> QFixedPoint:
    """As '__copy__': C++ copies a QFixedPoint whole."""
    return QFixedPoint(self)

  @overload(THIS)
  def __eq__(self, other: QFixedPoint) -> bool:
    """
    Calls Qt's 'bool QFixedPoint::operator==(const QFixedPoint &other)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qfixedpoint.html#operator==

    Parameters
    ----------

    other : QFixedPoint
      Passed on as a value: Qt reads the C++ QFixedPoint, which stays
      Python's own.
    """
    #  bool QFixedPoint::operator==(const QFixedPoint &other) const
    return self.uglySide.call(
        'ritual_ZNK11QFixedPointeqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QFixedPoint::QFixedPoint()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfixedpoint.html#QFixedPoint
    """
    #  QFixedPoint::QFixedPoint()
    self._noteCreation(QFixedPoint, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QFixedPointC1Ev',
    ))

  @overload(QFixed, QFixed)
  def __init__(self, _x: QFixed, _y: QFixed) -> None:
    """
    Notes what was given, for Qt's 'QFixedPoint::QFixedPoint(QFixed _x,
    QFixed _y)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfixedpoint.html#QFixedPoint

    Parameters
    ----------

    _x : QFixed
      Passed on as a value: Qt reads the C++ QFixed, which stays Python's
      own.

    _y : QFixed
      Passed on as a value: Qt reads the C++ QFixed, which stays Python's
      own.
    """
    #  QFixedPoint::QFixedPoint(QFixed _x, QFixed _y)
    self._noteCreation(QFixedPoint, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QFixedPointC1E6QFixedS0_',
        self._valueOf(_x), self._valueOf(_y),
    ))

  @overload(THIS)
  def __init__(self, other: QFixedPoint) -> None:
    """
    Notes what was given, for Qt's 'QFixedPoint::QFixedPoint(const
    QFixedPoint &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfixedpoint.html#QFixedPoint

    Parameters
    ----------

    other : QFixedPoint
      Passed on as a value: Qt reads the C++ QFixedPoint, which stays
      Python's own.
    """
    #  QFixedPoint::QFixedPoint(const QFixedPoint &other)
    self._noteCreation(QFixedPoint, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QFixedPointC1ERKS_', self._valueOf(other),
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


#  Qt's 'QList<QFixedPoint>': the list of QFixedPoint, which
#  'QList[QFixedPoint]' gives. It is made here, so that there is one as soon
#  as there can be a QFixedPoint.
QList.createSpecialization(
    QFixedPoint, 'value',
    make='ritual_list_make_QFixedPoint',
    add='ritual_list_add_QFixedPoint',
    size='ritual_list_size_QFixedPoint',
    at='ritual_list_at_QFixedPoint',
    drop='ritual_list_drop_QFixedPoint',
)
