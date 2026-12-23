"""
QPolygon binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qpolygon.h, Qt 6.12.0. Changes made here are lost, save '__doc__',
#  '__empty_ritual__', written by hand on 2026-12-17, and 'point',
#  'setPoint', 'putPoints', 'setPoints', '__init__', '_checkNumbers', written
#  by hand on 2026-12-17, and '__implicit_from__', written by hand on
#  2026-12-22, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Tuple

  from ..QtCore import QPoint, QRect
  from . import QPolygonF
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPoint = WAIT['QPoint']
  QRect = WAIT['QRect']


class QPolygon(QList[QPoint]):
  """
  The cute side of Qt's QPolygon: a plain Python object standing in front of
  one C++ QPolygon.

  C++ hands a QPolygon around as a copy, so every C++ QPolygon behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  It is a list of QPoint, as in Qt: 'append', 'len', '[0]', a loop and
  whatever else a 'QList[QPoint]' has, it has as well; see 'QList'. A
  function taking such a list takes it too, and one taking a QPolygon takes a
  list or a tuple of Python.

  What exists
  -----------

  Every function of Qt's QPolygon that has a ritual and that Python can call
  so far, 14 names in all: 'swap', 'translate', 'translated', 'boundingRect',
  'point', 'setPoint', 'setPoints', 'putPoints', 'containsPoint', 'united',
  'intersected', 'subtracted', 'intersects', 'toPolygonF'. It can be made
  from Python, in 5 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPolygon::QPolygon(QList<QPoint> &&v)': takes a type Python has no
    way to hand over yet.
  - Qt's 'QVariant QPolygon::operator QVariant() const': an operator Python
    has no name for.
  - Qt's 'QPoint QPolygon::point(int i) const': takes in Python what 'void
    QPolygon::point(int i, int *x, int *y) const' takes.
  - Qt's 'QPolygon::~QPolygon()': the destructor: Python removes its C++
    QPolygon by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 29 functions Qt declares: 2 takes any number of arguments.

  What to expect
  --------------

  - The C++ QPolygon is created by 'QPolygon(...)' at once where it is handed
    a cute object, a list, a map or memory, which Qt reads as it is then, as
    C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - A function giving a QPolygon back gives a copy the ritual made for
    Python, in a new cute QPolygon.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPolygon'

  #  What C++ makes a QPolygon of, unasked, where a QPolygon is taken: the
  #  one argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QPolygon is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QRect',)

  #  Qt's '~QPolygon()'. Naming it makes this a value class: Python owns
  #  every C++ QPolygon behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8QPolygonD1Ev'

  #  The ritual making an empty one, for what is made of a list of Python;
  #  see 'QList'. By hand, as is the class this one is built on.
  __empty_ritual__ = 'ritual_ZN8QPolygonC1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, int)
  def translated(self, dx: int, dy: int) -> QPolygon:
    """
    Calls Qt's 'QPolygon QPolygon::translated(int dx, int dy) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpolygon.html#translated

    Parameters
    ----------

    dx : int
      Passed on as it is.

    dy : int
      Passed on as it is.

    Returns
    -------

    QPolygon
      A new cute QPolygon around the copy Qt gave back. Python owns it.
    """
    #  QPolygon QPolygon::translated(int dx, int dy) const
    address = self.uglySide.call(
        'ritual_ZNK8QPolygon10translatedEii', dx, dy,
    )
    return QPolygon._cuteOwning(address)

  @overload(QPoint)
  def translated(self, offset: QPoint) -> QPolygon:
    """
    Calls Qt's 'QPolygon QPolygon::translated(const QPoint &offset) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpolygon.html#translated

    Parameters
    ----------

    offset : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    QPolygon
      A new cute QPolygon around the copy Qt gave back. Python owns it.
    """
    #  QPolygon QPolygon::translated(const QPoint &offset) const
    address = self.uglySide.call(
        'ritual_ZNK8QPolygon10translatedERK6QPoint', self._valueOf(offset),
    )
    return QPolygon._cuteOwning(address)

  def boundingRect(self) -> QRect:
    """
    Calls Qt's 'QRect QPolygon::boundingRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpolygon.html#boundingRect

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QPolygon::boundingRect() const
    address = self.uglySide.call('ritual_ZNK8QPolygon12boundingRectEv')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QPoint, Qt.FillRule)
  def containsPoint(self, pt: QPoint, fillRule: Qt.FillRule) -> bool:
    """
    Calls Qt's 'bool QPolygon::containsPoint(const QPoint &pt, Qt::FillRule
    fillRule) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpolygon.html#containsPoint

    Parameters
    ----------

    pt : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    fillRule : Qt.FillRule
      Passed on as its number.
    """
    #  bool QPolygon::containsPoint(const QPoint &pt, Qt::FillRule fillRule)
    #      const
    return self.uglySide.call(
        'ritual_ZNK8QPolygon13containsPointERK6QPointN2Qt8FillRuleE',
        self._valueOf(pt), fillRule.value,
    )

  @overload(THIS)
  def united(self, r: QPolygon) -> QPolygon:
    """
    Calls Qt's 'QPolygon QPolygon::united(const QPolygon &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpolygon.html#united

    Parameters
    ----------

    r : QPolygon
      Passed on as a value: Qt reads the C++ QPolygon, which stays Python's
      own.

    Returns
    -------

    QPolygon
      A new cute QPolygon around the copy Qt gave back. Python owns it.
    """
    #  QPolygon QPolygon::united(const QPolygon &r) const
    address = self.uglySide.call(
        'ritual_ZNK8QPolygon6unitedERKS_', self._valueOf(r),
    )
    return QPolygon._cuteOwning(address)

  @overload(THIS)
  def intersected(self, r: QPolygon) -> QPolygon:
    """
    Calls Qt's 'QPolygon QPolygon::intersected(const QPolygon &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpolygon.html#intersected

    Parameters
    ----------

    r : QPolygon
      Passed on as a value: Qt reads the C++ QPolygon, which stays Python's
      own.

    Returns
    -------

    QPolygon
      A new cute QPolygon around the copy Qt gave back. Python owns it.
    """
    #  QPolygon QPolygon::intersected(const QPolygon &r) const
    address = self.uglySide.call(
        'ritual_ZNK8QPolygon11intersectedERKS_', self._valueOf(r),
    )
    return QPolygon._cuteOwning(address)

  @overload(THIS)
  def subtracted(self, r: QPolygon) -> QPolygon:
    """
    Calls Qt's 'QPolygon QPolygon::subtracted(const QPolygon &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpolygon.html#subtracted

    Parameters
    ----------

    r : QPolygon
      Passed on as a value: Qt reads the C++ QPolygon, which stays Python's
      own.

    Returns
    -------

    QPolygon
      A new cute QPolygon around the copy Qt gave back. Python owns it.
    """
    #  QPolygon QPolygon::subtracted(const QPolygon &r) const
    address = self.uglySide.call(
        'ritual_ZNK8QPolygon10subtractedERKS_', self._valueOf(r),
    )
    return QPolygon._cuteOwning(address)

  @overload(THIS)
  def intersects(self, r: QPolygon) -> bool:
    """
    Calls Qt's 'bool QPolygon::intersects(const QPolygon &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpolygon.html#intersects

    Parameters
    ----------

    r : QPolygon
      Passed on as a value: Qt reads the C++ QPolygon, which stays Python's
      own.
    """
    #  bool QPolygon::intersects(const QPolygon &r) const
    return self.uglySide.call(
        'ritual_ZNK8QPolygon10intersectsERKS_', self._valueOf(r),
    )

  def toPolygonF(self) -> QPolygonF:
    """
    Calls Qt's 'QPolygonF QPolygon::toPolygonF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpolygon.html#toPolygonF

    Returns
    -------

    QPolygonF
      A new cute QPolygonF around the copy Qt gave back. Python owns it.
    """
    #  QPolygonF QPolygon::toPolygonF() const
    address = self.uglySide.call('ritual_ZNK8QPolygon10toPolygonFEv')
    from . import QPolygonF
    return QPolygonF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, int, int)
  def setPoint(self, index: int, x: int, y: int) -> None:
    """
    Calls Qt's 'void QPolygon::setPoint(int index, int x, int y)'.

    Qt's own words: https://doc.qt.io/qt-6/qpolygon.html#setPoint

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    Raises
    ------

    IndexError
      There is no such point: Qt would write over what is not its own.
    """
    #  void QPolygon::setPoint(int index, int x, int y)
    self._placeAt(index, self.size())
    self.uglySide.call('ritual_ZN8QPolygon8setPointEiii', index, x, y)

  @overload(int, QPoint)
  def setPoint(self, index: int, p: QPoint) -> None:
    """
    Calls Qt's 'void QPolygon::setPoint(int index, const QPoint &p)'.

    Qt's own words: https://doc.qt.io/qt-6/qpolygon.html#setPoint

    Parameters
    ----------

    index : int
      Passed on as it is.

    p : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Raises
    ------

    IndexError
      There is no such point: Qt would write over what is not its own.
    """
    #  void QPolygon::setPoint(int index, const QPoint &p)
    self._placeAt(index, self.size())
    self.uglySide.call(
        'ritual_ZN8QPolygon8setPointEiRK6QPoint', index, self._valueOf(p),
    )

  @overload(int, object)
  def setPoints(self, nPoints: int, points: object) -> None:
    """
    Calls Qt's 'void QPolygon::setPoints(int nPoints, const int *points)'.

    Qt's own words: https://doc.qt.io/qt-6/qpolygon.html#setPoints

    Parameters
    ----------

    nPoints : int
      Passed on as it is.

    points : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    Raises
    ------

    ValueError
      There are fewer than two numbers for each point.
    """
    #  void QPolygon::setPoints(int nPoints, const int *points)
    self._checkNumbers(points, nPoints)
    points = self._memoryOf(points, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN8QPolygon9setPointsEiPKi', nPoints, points[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPolygon:
    """
    Gives a new QPolygon made by Qt's copy constructor: a C++ QPolygon of its
    own, which Python owns, holding what this one holds.
    """
    return QPolygon(self)

  def __deepcopy__(self, memo: dict) -> QPolygon:
    """As '__copy__': C++ copies a QPolygon whole."""
    return QPolygon(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QPolygon::QPolygon()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpolygon.html#QPolygon
    """
    #  QPolygon::QPolygon()
    self._noteCreation(QPolygon, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8QPolygonC1Ev',
    ))

  @overload(QList[QPoint])
  def __init__(self, v: QList[QPoint]) -> None:
    """
    Calls Qt's 'QPolygon::QPolygon(const QList<QPoint> &v)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qpolygon.html#QPolygon

    Parameters
    ----------

    v : QList[QPoint]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QPolygon::QPolygon(const QList<QPoint> &v)
    self._noteCreation(QPolygon, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8QPolygonC1ERK5QListI6QPointE', self._valueOf(v),
    ))
    self._getUglySide()

  @overload(QRect)
  @overload(QRect, bool)
  def __init__(self, r: QRect, closed: bool = False) -> None:
    """
    Calls Qt's 'QPolygon::QPolygon(const QRect &r, bool closed)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qpolygon.html#QPolygon

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    closed : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  QPolygon::QPolygon(const QRect &r, bool closed)
    self._noteCreation(QPolygon, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8QPolygonC1ERK5QRectb', self._valueOf(r), closed,
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QPolygon) -> None:
    """
    Calls Qt's 'QPolygon::QPolygon(const QPolygon &other)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qpolygon.html#QPolygon

    Parameters
    ----------

    other : QPolygon
      Passed on as a value: Qt reads the C++ QPolygon, which stays Python's
      own.
    """
    #  QPolygon::QPolygon(const QPolygon &other)
    self._noteCreation(QPolygon, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8QPolygonC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

  @overload(int, object)
  def __init__(self, nPoints: int, points: object) -> None:
    """
    Calls Qt's 'QPolygon::QPolygon(int nPoints, const int *points)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qpolygon.html#QPolygon

    Parameters
    ----------

    nPoints : int
      Passed on as it is.

    points : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  QPolygon::QPolygon(int nPoints, const int *points)
    self._checkNumbers(points, nPoints)
    points = self._memoryOf(points, ctypes.c_int, False)
    self._noteCreation(QPolygon, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8QPolygonC1EiPKi', nPoints, points[0],
    ))
    self._getUglySide()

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

  @overload(THIS)
  def swap(self, other: QPolygon) -> None:
    """
    Calls Qt's 'void QPolygon::swap(QPolygon &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qpolygon.html#swap

    Parameters
    ----------

    other : QPolygon
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QPolygon::swap(QPolygon &other)
    self.uglySide.call('ritual_ZN8QPolygon4swapERS_', self._valueOf(other))

  @overload(int, int)
  def translate(self, dx: int, dy: int) -> None:
    """
    Calls Qt's 'void QPolygon::translate(int dx, int dy)'.

    Qt's own words: https://doc.qt.io/qt-6/qpolygon.html#translate

    Parameters
    ----------

    dx : int
      Passed on as it is.

    dy : int
      Passed on as it is.
    """
    #  void QPolygon::translate(int dx, int dy)
    self.uglySide.call('ritual_ZN8QPolygon9translateEii', dx, dy)

  @overload(QPoint)
  def translate(self, offset: QPoint) -> None:
    """
    Calls Qt's 'void QPolygon::translate(const QPoint &offset)'.

    Qt's own words: https://doc.qt.io/qt-6/qpolygon.html#translate

    Parameters
    ----------

    offset : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QPolygon::translate(const QPoint &offset)
    self.uglySide.call(
        'ritual_ZN8QPolygon9translateERK6QPoint', self._valueOf(offset),
    )

  @staticmethod
  def _checkNumbers(points: object, nPoints: int) -> None:
    """Raises ValueError where what is handed as the numbers of points, two
    for each, has fewer, or is a number that is no address, as the 4 of
    'QPolygon(4, 4)'. Of another address nobody can tell. By hand."""
    if isinstance(points, int) and nPoints >= 0:
      QPolygon._memoryHolds(
          (points, None), 2 * nPoints, ctypes.sizeof(ctypes.c_int),
          'QPolygon::setPoints')
      return
    count = 0
    if isinstance(points, (list, tuple)):
      count = len(points)
    elif points is not None and not isinstance(points, int):
      count = memoryview(points).nbytes // ctypes.sizeof(ctypes.c_int)
    if nPoints < 0 or count < 2 * nPoints:
      infoSpec = """%d points have two numbers each, and %d were
      given."""
      info = infoSpec % (nPoints, count)
      raise ValueError(' '.join(info.split()))

  @overload(int)
  def point(self, i: int) -> Tuple[int, int]:
    """
    Calls Qt's 'void QPolygon::point(int i, int *x, int *y) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpolygon.html#point

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    Tuple[int, int]
      What Qt left in 'x' and 'y', in that order.

    Raises
    ------

    IndexError
      There is no such point: Qt would read what is not its own.
    """
    #  void QPolygon::point(int i, int *x, int *y) const
    self._placeAt(i, self.size())
    x = ctypes.c_int()
    y = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZNK8QPolygon5pointEiPiS0_',
        i, ctypes.addressof(x), ctypes.addressof(y),
    )
    return x.value, y.value

  @overload(int, int, THIS)
  @overload(int, int, THIS, int)
  def putPoints(
      self,
      index: int,
      nPoints: int,
      from_: QPolygon,
      fromIndex: int = 0,
  ) -> None:
    """
    Calls Qt's 'void QPolygon::putPoints(int index, int nPoints, const
    QPolygon &from, int fromIndex)'.

    Qt's own words: https://doc.qt.io/qt-6/qpolygon.html#putPoints

    Parameters
    ----------

    index : int
      Passed on as it is.

    nPoints : int
      Passed on as it is.

    from_ : QPolygon
      Passed on as a value: Qt reads the C++ QPolygon, which stays Python's
      own.

    fromIndex : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Raises
    ------

    IndexError
      'index' is below 0, or 'from_' does not have as many points from
      'fromIndex' on: Qt would read and write what is not its own.
    """
    #  void QPolygon::putPoints(int index, int nPoints, const QPolygon &from,
    #      int fromIndex)
    self._checkPart(index, 0, max(index, 0))
    from_._checkPart(fromIndex, nPoints, from_.size())
    self.uglySide.call(
        'ritual_ZN8QPolygon9putPointsEiiRKS_i',
        index, nPoints, self._valueOf(from_), fromIndex,
    )

  @overload(int, int, object)
  def putPoints(self, index: int, nPoints: int, points: object) -> None:
    """
    Calls Qt's 'void QPolygon::putPoints(int index, int nPoints, const int
    *points)'.

    Qt's own words: https://doc.qt.io/qt-6/qpolygon.html#putPoints

    Parameters
    ----------

    index : int
      Passed on as it is.

    nPoints : int
      Passed on as it is.

    points : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    Raises
    ------

    IndexError
      'index' is below 0: Qt would write over what is not its own.

    ValueError
      There are fewer than two numbers for each point.
    """
    #  void QPolygon::putPoints(int index, int nPoints, const int *points)
    self._checkPart(index, 0, max(index, 0))
    self._checkNumbers(points, nPoints)
    points = self._memoryOf(points, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN8QPolygon9putPointsEiiPKi', index, nPoints, points[0],
    )
