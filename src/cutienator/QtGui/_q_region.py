"""
QRegion binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qregion.h,
#  Qt 6.12.0. Changes made here are lost, save 'rects', written by hand on
#  2026-12-06, and 'crbegin', 'crend', 'rbegin', 'rend', written by hand on
#  2026-12-05 and again on 2026-12-12, and '__iter__', '__reversed__',
#  '__contains__', '__doc__', written by hand on 2026-12-12, and 'setRects',
#  written by hand on 2026-12-18, and '__init__', written by hand on
#  2026-12-23, and 'begin', 'cbegin', 'end', 'cend', written by hand on
#  2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QDataStream, Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Iterator, Never, Optional, Union

  from ..QtCore import QByteArray, QDataStream, QPoint, QRect
  from . import QBitmap, QPolygon
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBitmap = WAIT['QBitmap']
  QByteArray = WAIT['QByteArray']
  QPoint = WAIT['QPoint']
  QPolygon = WAIT['QPolygon']
  QRect = WAIT['QRect']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRegion(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRegion: a plain Python object standing in front of
  one C++ QRegion.

  C++ hands a QRegion around as a copy, so every C++ QRegion behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QRegion that has a ritual and that Python can call
  so far, 35 names in all: 'swap', 'isEmpty', 'isNull', 'begin', 'cbegin',
  'end', 'cend', 'contains', 'translate', 'translated', 'united',
  'intersected', 'subtracted', 'xored', 'intersects', 'boundingRect',
  'setRects', 'rectCount', '__or__', '__add__', '__and__', '__sub__',
  '__xor__', '__ior__', '__iadd__', '__iand__', '__isub__', '__ixor__',
  '__eq__', '__ne__', '__rlshift__', 'rects', '__iter__', '__reversed__',
  '__contains__'. It can be made from Python, in 6 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRegion::QRegion(QRegion &&other)': takes a type Python has no way
    to hand over yet.
  - Qt's 'QRegion::~QRegion()': the destructor: Python removes its C++
    QRegion by it, and has no other use for it.
  - Qt's 'QRegion &QRegion::operator=(const QRegion &a0)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'QRegion &QRegion::operator=(QRegion &&other)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'const_reverse_iterator QRegion::rbegin() const': gives an iterator
    of C++, 'QRegion::const_reverse_iterator', a 'std::reverse_iterator'
    over 'const QRect *', which has no cute class: Python goes through the
    rectangles backwards with reversed(x), as '__reversed__' gives them.
  - Qt's 'const_reverse_iterator QRegion::crbegin() const': gives an iterator
    of C++, 'QRegion::const_reverse_iterator', a 'std::reverse_iterator'
    over 'const QRect *', which has no cute class: Python goes through the
    rectangles backwards with reversed(x), as '__reversed__' gives them.
  - Qt's 'const_reverse_iterator QRegion::rend() const': gives an iterator
    of C++, 'QRegion::const_reverse_iterator', a 'std::reverse_iterator'
    over 'const QRect *', which has no cute class: Python goes through the
    rectangles backwards with reversed(x), as '__reversed__' gives them.
  - Qt's 'const_reverse_iterator QRegion::crend() const': gives an iterator
    of C++, 'QRegion::const_reverse_iterator', a 'std::reverse_iterator'
    over 'const QRect *', which has no cute class: Python goes through the
    rectangles backwards with reversed(x), as '__reversed__' gives them.
  - Qt's 'void QRegion::setRects(QSpan<const QRect> r)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QVariant QRegion::operator QVariant() const': an operator Python
    has no name for.
  - Qt's 'QDataStream &operator>>(QDataStream &a0, QRegion &a1)': an operator
    between other classes, written inside this one.

  What to expect
  --------------

  - The C++ QRegion is created at the first use, not by 'QRegion(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRegion back gives a copy the ritual made for Python,
    in a new cute QRegion.
  - Each name of Qt's QRegion that has no cute function yet, 'crbegin',
    'crend', 'rbegin', 'rend', holds a function that raises
    'NotImplementedError', and its docstring says why.
  - Qt's 'rects', which gives a QSpan, a view of memory the QRegion owns,
    is written by hand: it gives a list of Python's own, of a copy of each
    rectangle, made at the call.
  - 'for rect in region' and 'reversed(region)' go through the rectangles
    as 'rects' gives them, from the first and from the last: '__iter__'
    and '__reversed__', written by hand, stand in for Qt's iterators of
    C++, 'begin()' and 'end()', 'rbegin()' and 'rend()'.
  - 'point in region' and 'rect in region' are Qt's 'contains', written
    by hand as '__contains__': a QRect is 'in' a region it overlaps.
  """

  #  The enums Qt writes inside QRegion, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class RegionType(CuteNum):
    """
    The enum 'QRegion::RegionType' of Qt, with the 2 names Qt gives in it.
    """

    Rectangle = Kee[int](0)
    Ellipse = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRegion'

  #  What C++ makes a QRegion of, unasked, where a QRegion is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QRegion is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QRect', 'QPolygon', 'QBitmap',)

  #  Qt's '~QRegion()'. Naming it makes this a value class: Python owns every
  #  C++ QRegion behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN7QRegionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QRegion::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#isEmpty
    """
    #  bool QRegion::isEmpty() const
    return self.uglySide.call('ritual_ZNK7QRegion7isEmptyEv')

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QRegion::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#isNull
    """
    #  bool QRegion::isNull() const
    return self.uglySide.call('ritual_ZNK7QRegion6isNullEv')

  def begin(self) -> Optional[QRect]:
    """
    Calls Qt's 'const_iterator QRegion::begin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#begin

    Returns
    -------

    Optional[QRect]
      A copy of the first rectangle, which Python owns, or None where there
      is none: Qt gives an address inside of the region, which was read once
      the region was gone. By hand on 2026-12-24 (the ledger's P283).
    """
    #  const_iterator QRegion::begin() const
    if self.isEmpty():
      return None
    address = self.uglySide.call('ritual_ZNK7QRegion5beginEv')
    from ..QtCore import QRect
    return QRect(QRect._cuteAt(address))

  def cbegin(self) -> Optional[QRect]:
    """
    Calls Qt's 'const_iterator QRegion::cbegin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#cbegin

    Returns
    -------

    Optional[QRect]
      A copy of the first rectangle, which Python owns, or None where there
      is none: Qt gives an address inside of the region, which was read once
      the region was gone. By hand on 2026-12-24 (the ledger's P283).
    """
    #  const_iterator QRegion::cbegin() const
    if self.isEmpty():
      return None
    address = self.uglySide.call('ritual_ZNK7QRegion6cbeginEv')
    from ..QtCore import QRect
    return QRect(QRect._cuteAt(address))

  def end(self) -> Optional[QRect]:
    """
    Calls Qt's 'const_iterator QRegion::end() const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#end

    Returns
    -------

    Optional[QRect]
      None: Qt gives the address behind the last rectangle, where there is
      nothing to read. 'for rect in region' goes through them. By hand on
      2026-12-24 (the ledger's P283).
    """
    return None

  def cend(self) -> Optional[QRect]:
    """
    Calls Qt's 'const_iterator QRegion::cend() const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#cend

    Returns
    -------

    Optional[QRect]
      None: Qt gives the address behind the last rectangle, where there is
      nothing to read. 'for rect in region' goes through them. By hand on
      2026-12-24 (the ledger's P283).
    """
    return None

  @overload(QPoint)
  def contains(self, p: QPoint) -> bool:
    """
    Calls Qt's 'bool QRegion::contains(const QPoint &p) const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#contains

    Parameters
    ----------

    p : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  bool QRegion::contains(const QPoint &p) const
    return self.uglySide.call(
        'ritual_ZNK7QRegion8containsERK6QPoint', self._valueOf(p),
    )

  @overload(QRect)
  def contains(self, r: QRect) -> bool:
    """
    Calls Qt's 'bool QRegion::contains(const QRect &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#contains

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  bool QRegion::contains(const QRect &r) const
    return self.uglySide.call(
        'ritual_ZNK7QRegion8containsERK5QRect', self._valueOf(r),
    )

  @overload(int, int)
  def translated(self, dx: int, dy: int) -> QRegion:
    """
    Calls Qt's 'QRegion QRegion::translated(int dx, int dy) const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#translated

    Parameters
    ----------

    dx : int
      Passed on as it is.

    dy : int
      Passed on as it is.

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QRegion::translated(int dx, int dy) const
    address = self.uglySide.call('ritual_ZNK7QRegion10translatedEii', dx, dy)
    return QRegion._cuteOwning(address)

  @overload(QPoint)
  def translated(self, p: QPoint) -> QRegion:
    """
    Calls Qt's 'QRegion QRegion::translated(const QPoint &p) const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#translated

    Parameters
    ----------

    p : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QRegion::translated(const QPoint &p) const
    address = self.uglySide.call(
        'ritual_ZNK7QRegion10translatedERK6QPoint', self._valueOf(p),
    )
    return QRegion._cuteOwning(address)

  @overload(THIS)
  def united(self, r: QRegion) -> QRegion:
    """
    Calls Qt's 'QRegion QRegion::united(const QRegion &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#united

    Parameters
    ----------

    r : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QRegion::united(const QRegion &r) const
    address = self.uglySide.call(
        'ritual_ZNK7QRegion6unitedERKS_', self._valueOf(r),
    )
    return QRegion._cuteOwning(address)

  @overload(QRect)
  def united(self, r: QRect) -> QRegion:
    """
    Calls Qt's 'QRegion QRegion::united(const QRect &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#united

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QRegion::united(const QRect &r) const
    address = self.uglySide.call(
        'ritual_ZNK7QRegion6unitedERK5QRect', self._valueOf(r),
    )
    return QRegion._cuteOwning(address)

  @overload(THIS)
  def intersected(self, r: QRegion) -> QRegion:
    """
    Calls Qt's 'QRegion QRegion::intersected(const QRegion &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#intersected

    Parameters
    ----------

    r : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QRegion::intersected(const QRegion &r) const
    address = self.uglySide.call(
        'ritual_ZNK7QRegion11intersectedERKS_', self._valueOf(r),
    )
    return QRegion._cuteOwning(address)

  @overload(QRect)
  def intersected(self, r: QRect) -> QRegion:
    """
    Calls Qt's 'QRegion QRegion::intersected(const QRect &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#intersected

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QRegion::intersected(const QRect &r) const
    address = self.uglySide.call(
        'ritual_ZNK7QRegion11intersectedERK5QRect', self._valueOf(r),
    )
    return QRegion._cuteOwning(address)

  @overload(THIS)
  def subtracted(self, r: QRegion) -> QRegion:
    """
    Calls Qt's 'QRegion QRegion::subtracted(const QRegion &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#subtracted

    Parameters
    ----------

    r : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QRegion::subtracted(const QRegion &r) const
    address = self.uglySide.call(
        'ritual_ZNK7QRegion10subtractedERKS_', self._valueOf(r),
    )
    return QRegion._cuteOwning(address)

  @overload(THIS)
  def xored(self, r: QRegion) -> QRegion:
    """
    Calls Qt's 'QRegion QRegion::xored(const QRegion &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#xored

    Parameters
    ----------

    r : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QRegion::xored(const QRegion &r) const
    address = self.uglySide.call(
        'ritual_ZNK7QRegion5xoredERKS_', self._valueOf(r),
    )
    return QRegion._cuteOwning(address)

  @overload(THIS)
  def intersects(self, r: QRegion) -> bool:
    """
    Calls Qt's 'bool QRegion::intersects(const QRegion &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#intersects

    Parameters
    ----------

    r : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  bool QRegion::intersects(const QRegion &r) const
    return self.uglySide.call(
        'ritual_ZNK7QRegion10intersectsERKS_', self._valueOf(r),
    )

  @overload(QRect)
  def intersects(self, r: QRect) -> bool:
    """
    Calls Qt's 'bool QRegion::intersects(const QRect &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#intersects

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  bool QRegion::intersects(const QRect &r) const
    return self.uglySide.call(
        'ritual_ZNK7QRegion10intersectsERK5QRect', self._valueOf(r),
    )

  def boundingRect(self) -> QRect:
    """
    Calls Qt's 'QRect QRegion::boundingRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#boundingRect

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QRegion::boundingRect() const
    address = self.uglySide.call('ritual_ZNK7QRegion12boundingRectEv')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def rectCount(self) -> int:
    """
    Calls Qt's 'int QRegion::rectCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#rectCount
    """
    #  int QRegion::rectCount() const
    return self.uglySide.call('ritual_ZNK7QRegion9rectCountEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRect, int)
  @overload(NoneType, int)
  def setRects(self, rect: Optional[QRect], num: int) -> None:
    """
    Calls Qt's 'void QRegion::setRects(const QRect *rect, int num)'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#setRects

    Parameters
    ----------

    rect : Optional[QRect]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    num : int
      Passed on as it is.

    Raises
    ------

    ValueError
      'num' is above 1 where 'rect' is one QRect a program made: Qt reads so
      many from there on.
    """
    #  void QRegion::setRects(const QRect *rect, int num)
    self._oneThere(rect, num, 'QRegion::setRects', True)
    self.uglySide.call(
        'ritual_ZN7QRegion8setRectsEPK5QRecti', self._addressOf(rect), num,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRegion:
    """
    Gives a new QRegion made by Qt's copy constructor: a C++ QRegion of its
    own, which Python owns, holding what this one holds.
    """
    return QRegion(self)

  def __deepcopy__(self, memo: dict) -> QRegion:
    """As '__copy__': C++ copies a QRegion whole."""
    return QRegion(self)

  def __iter__(self) -> Iterator[QRect]:
    """
    Gives each rectangle the region is made of in turn, from the first to
    the last, as 'rects' gives them: a new cute QRect around a copy
    Python owns, all of them copied at the call, so a change of the
    region after it changes none of them. Qt goes through them by
    'begin()' and 'end()', which give the address of Qt's own rectangles
    and hold only until the region changes: this stands in for them.
    Written by hand, on the hand ritual 'ritual_cute_region_rect_at'.
    """
    return iter(self.rects())

  def __reversed__(self) -> Iterator[QRect]:
    """
    Gives each rectangle the region is made of in turn, from the last to
    the first, as 'rects' gives them, copied at the call as for
    '__iter__'. Qt goes through them backwards by 'rbegin()' and 'rend()',
    or 'crbegin()' and 'crend()', whose 'std::reverse_iterator' over
    'const QRect *' has no cute class: this stands in for them. Written
    by hand, on the hand ritual 'ritual_cute_region_rect_at'.
    """
    return reversed(self.rects())

  def __contains__(self, other: Union[QPoint, QRect]) -> bool:
    """
    Tells what Qt's 'contains' tells, as 'point in region' or 'rect in
    region': for a QPoint, whether the region holds the point; for a
    QRect, whether the region overlaps the rectangle anywhere, as Qt's
    'bool QRegion::contains(const QRect &r) const' does, not whether it
    is one of the rectangles 'iter(region)' gives. Anything else is
    refused with 'DispatchException', as 'contains' refuses it. Written
    by hand, so that 'in' never answers otherwise than 'contains'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#contains
    """
    return self.contains(other)

  @overload(THIS)
  def __or__(self, r: QRegion) -> QRegion:
    """
    Calls Qt's 'QRegion QRegion::operator|(const QRegion &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#operator|

    Parameters
    ----------

    r : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QRegion::operator|(const QRegion &r) const
    address = self.uglySide.call(
        'ritual_ZNK7QRegionorERKS_', self._valueOf(r),
    )
    return QRegion._cuteOwning(address)

  @overload.fallback
  def __or__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __add__(self, r: QRegion) -> QRegion:
    """
    Calls Qt's 'QRegion QRegion::operator+(const QRegion &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#operator+

    Parameters
    ----------

    r : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QRegion::operator+(const QRegion &r) const
    address = self.uglySide.call(
        'ritual_ZNK7QRegionplERKS_', self._valueOf(r),
    )
    return QRegion._cuteOwning(address)

  @overload(QRect)
  def __add__(self, r: QRect) -> QRegion:
    """
    Calls Qt's 'QRegion QRegion::operator+(const QRect &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#operator+

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QRegion::operator+(const QRect &r) const
    address = self.uglySide.call(
        'ritual_ZNK7QRegionplERK5QRect', self._valueOf(r),
    )
    return QRegion._cuteOwning(address)

  @overload.fallback
  def __add__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __and__(self, r: QRegion) -> QRegion:
    """
    Calls Qt's 'QRegion QRegion::operator&(const QRegion &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#operator&

    Parameters
    ----------

    r : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QRegion::operator&(const QRegion &r) const
    address = self.uglySide.call(
        'ritual_ZNK7QRegionanERKS_', self._valueOf(r),
    )
    return QRegion._cuteOwning(address)

  @overload(QRect)
  def __and__(self, r: QRect) -> QRegion:
    """
    Calls Qt's 'QRegion QRegion::operator&(const QRect &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#operator&

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QRegion::operator&(const QRect &r) const
    address = self.uglySide.call(
        'ritual_ZNK7QRegionanERK5QRect', self._valueOf(r),
    )
    return QRegion._cuteOwning(address)

  @overload.fallback
  def __and__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __sub__(self, r: QRegion) -> QRegion:
    """
    Calls Qt's 'QRegion QRegion::operator-(const QRegion &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#operator-

    Parameters
    ----------

    r : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QRegion::operator-(const QRegion &r) const
    address = self.uglySide.call(
        'ritual_ZNK7QRegionmiERKS_', self._valueOf(r),
    )
    return QRegion._cuteOwning(address)

  @overload.fallback
  def __sub__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __xor__(self, r: QRegion) -> QRegion:
    """
    Calls Qt's 'QRegion QRegion::operator^(const QRegion &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#operator^

    Parameters
    ----------

    r : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QRegion::operator^(const QRegion &r) const
    address = self.uglySide.call(
        'ritual_ZNK7QRegioneoERKS_', self._valueOf(r),
    )
    return QRegion._cuteOwning(address)

  @overload.fallback
  def __xor__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ior__(self, r: QRegion) -> QRegion:
    """
    Calls Qt's 'QRegion &QRegion::operator|=(const QRegion &r)'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#operator|=

    Parameters
    ----------

    r : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  QRegion &QRegion::operator|=(const QRegion &r)
    self.uglySide.call('ritual_ZN7QRegionoRERKS_', self._valueOf(r))
    return self

  @overload.fallback
  def __ior__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __iadd__(self, r: QRegion) -> QRegion:
    """
    Calls Qt's 'QRegion &QRegion::operator+=(const QRegion &r)'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#operator+=

    Parameters
    ----------

    r : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  QRegion &QRegion::operator+=(const QRegion &r)
    self.uglySide.call('ritual_ZN7QRegionpLERKS_', self._valueOf(r))
    return self

  @overload(QRect)
  def __iadd__(self, r: QRect) -> QRegion:
    """
    Calls Qt's 'QRegion &QRegion::operator+=(const QRect &r)'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#operator+=

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  QRegion &QRegion::operator+=(const QRect &r)
    self.uglySide.call('ritual_ZN7QRegionpLERK5QRect', self._valueOf(r))
    return self

  @overload.fallback
  def __iadd__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __iand__(self, r: QRegion) -> QRegion:
    """
    Calls Qt's 'QRegion &QRegion::operator&=(const QRegion &r)'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#operator&=

    Parameters
    ----------

    r : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  QRegion &QRegion::operator&=(const QRegion &r)
    self.uglySide.call('ritual_ZN7QRegionaNERKS_', self._valueOf(r))
    return self

  @overload(QRect)
  def __iand__(self, r: QRect) -> QRegion:
    """
    Calls Qt's 'QRegion &QRegion::operator&=(const QRect &r)'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#operator&=

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  QRegion &QRegion::operator&=(const QRect &r)
    self.uglySide.call('ritual_ZN7QRegionaNERK5QRect', self._valueOf(r))
    return self

  @overload.fallback
  def __iand__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __isub__(self, r: QRegion) -> QRegion:
    """
    Calls Qt's 'QRegion &QRegion::operator-=(const QRegion &r)'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#operator-=

    Parameters
    ----------

    r : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  QRegion &QRegion::operator-=(const QRegion &r)
    self.uglySide.call('ritual_ZN7QRegionmIERKS_', self._valueOf(r))
    return self

  @overload.fallback
  def __isub__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ixor__(self, r: QRegion) -> QRegion:
    """
    Calls Qt's 'QRegion &QRegion::operator^=(const QRegion &r)'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#operator^=

    Parameters
    ----------

    r : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  QRegion &QRegion::operator^=(const QRegion &r)
    self.uglySide.call('ritual_ZN7QRegioneOERKS_', self._valueOf(r))
    return self

  @overload.fallback
  def __ixor__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __eq__(self, r: QRegion) -> bool:
    """
    Calls Qt's 'bool QRegion::operator==(const QRegion &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#operator==

    Parameters
    ----------

    r : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  bool QRegion::operator==(const QRegion &r) const
    return self.uglySide.call('ritual_ZNK7QRegioneqERKS_', self._valueOf(r))

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, r: QRegion) -> bool:
    """
    Calls Qt's 'bool QRegion::operator!=(const QRegion &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#operator!=

    Parameters
    ----------

    r : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  bool QRegion::operator!=(const QRegion &r) const
    return self.uglySide.call('ritual_ZNK7QRegionneERKS_', self._valueOf(r))

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QDataStream)
  def __rlshift__(self, a0: QDataStream) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &operator<<(QDataStream &a0, const QRegion &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#operator<<

    Parameters
    ----------

    a0 : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &operator<<(QDataStream &a0, const QRegion &a1)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZlsR11QDataStreamRK7QRegion',
        CuteMixin._addressOf(a0), CuteMixin._valueOf(self),
    )
    from ..QtCore import QDataStream
    return QDataStream._cuteAt(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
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
    Notes what was given, for Qt's 'QRegion::QRegion()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#QRegion
    """
    #  QRegion::QRegion()
    self._noteCreation(QRegion, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN7QRegionC1Ev',
    ))

  @overload(int, int, int, int)
  @overload(int, int, int, int, RegionType)
  def __init__(
      self,
      x: int,
      y: int,
      w: int,
      h: int,
      t: RegionType = RegionType.Rectangle,
  ) -> None:
    """
    Notes what was given, for Qt's 'QRegion::QRegion(int x, int y, int w, int
    h, RegionType t)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#QRegion

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    w : int
      Passed on as it is.

    h : int
      Passed on as it is.

    t : RegionType
      Passed on as its number. May be left out, as in Qt: it is then
      RegionType.Rectangle.
    """
    #  QRegion::QRegion(int x, int y, int w, int h, RegionType t)
    CuteMixin._refuseNameless(t)
    self._noteCreation(QRegion, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN7QRegionC1EiiiiNS_10RegionTypeE',
        x, y, w, h, t.value,
    ))

  @overload(QRect)
  @overload(QRect, RegionType)
  def __init__(self, r: QRect, t: RegionType = RegionType.Rectangle) -> None:
    """
    Calls Qt's 'QRegion::QRegion(const QRect &r, RegionType t)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#QRegion

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    t : RegionType
      Passed on as its number. May be left out, as in Qt: it is then
      RegionType.Rectangle.
    """
    #  QRegion::QRegion(const QRect &r, RegionType t)
    CuteMixin._refuseNameless(t)
    self._noteCreation(QRegion, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN7QRegionC1ERK5QRectNS_10RegionTypeE',
        self._valueOf(r), t.value,
    ))
    self._getUglySide()

  @overload(QPolygon)
  @overload(QPolygon, Qt.FillRule)
  def __init__(
      self,
      pa: QPolygon,
      fillRule: Qt.FillRule = Qt.FillRule.OddEvenFill,
  ) -> None:
    """
    Calls Qt's 'QRegion::QRegion(const QPolygon &pa, Qt::FillRule fillRule)'
    at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#QRegion

    Parameters
    ----------

    pa : QPolygon
      Passed on as a value: Qt reads the C++ QPolygon, which stays Python's
      own.

    fillRule : Qt.FillRule
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.FillRule.OddEvenFill.
    """
    #  QRegion::QRegion(const QPolygon &pa, Qt::FillRule fillRule)
    self._noteCreation(QRegion, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN7QRegionC1ERK8QPolygonN2Qt8FillRuleE',
        self._valueOf(pa), fillRule.value,
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, region: QRegion) -> None:
    """
    Calls Qt's 'QRegion::QRegion(const QRegion &region)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#QRegion

    Parameters
    ----------

    region : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  QRegion::QRegion(const QRegion &region)
    self._noteCreation(QRegion, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN7QRegionC1ERKS_', self._valueOf(region),
    ))
    self._getUglySide()

  @overload(QBitmap)
  def __init__(self, bitmap: QBitmap) -> None:
    """
    Calls Qt's 'QRegion::QRegion(const QBitmap &bitmap)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#QRegion

    Parameters
    ----------

    bitmap : QBitmap
      Passed on as a value: Qt reads the C++ QBitmap, which stays Python's
      own.
    """
    #  QRegion::QRegion(const QBitmap &bitmap)
    self._noteCreation(QRegion, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN7QRegionC1ERK7QBitmap', self._valueOf(bitmap),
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
  def swap(self, other: QRegion) -> None:
    """
    Calls Qt's 'void QRegion::swap(QRegion &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#swap

    Parameters
    ----------

    other : QRegion
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QRegion::swap(QRegion &other)
    self.uglySide.call('ritual_ZN7QRegion4swapERS_', self._valueOf(other))

  @overload(int, int)
  def translate(self, dx: int, dy: int) -> None:
    """
    Calls Qt's 'void QRegion::translate(int dx, int dy)'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#translate

    Parameters
    ----------

    dx : int
      Passed on as it is.

    dy : int
      Passed on as it is.
    """
    #  void QRegion::translate(int dx, int dy)
    self.uglySide.call('ritual_ZN7QRegion9translateEii', dx, dy)

  @overload(QPoint)
  def translate(self, p: QPoint) -> None:
    """
    Calls Qt's 'void QRegion::translate(const QPoint &p)'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#translate

    Parameters
    ----------

    p : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QRegion::translate(const QPoint &p)
    self.uglySide.call(
        'ritual_ZN7QRegion9translateERK6QPoint', self._valueOf(p),
    )

  @staticmethod
  def crbegin(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QRegion::crbegin() const': gives an iterator
    of C++, 'QRegion::const_reverse_iterator', a 'std::reverse_iterator'
    over 'const QRect *', which has no cute class: Python goes through
    the rectangles backwards with reversed(x), as '__reversed__' gives
    them.
    """
    raise NotImplementedError(
        "'QRegion.crbegin' has no cute function yet. Qt's "
        "'const_reverse_iterator QRegion::crbegin() const': gives an "
        "iterator of C++, 'QRegion::const_reverse_iterator', a "
        "'std::reverse_iterator' over 'const QRect *', which has no cute "
        "class: Python goes through the rectangles backwards with "
        "reversed(x), as '__reversed__' gives them.")

  @staticmethod
  def crend(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QRegion::crend() const': gives an iterator
    of C++, 'QRegion::const_reverse_iterator', a 'std::reverse_iterator'
    over 'const QRect *', which has no cute class: Python goes through
    the rectangles backwards with reversed(x), as '__reversed__' gives
    them.
    """
    raise NotImplementedError(
        "'QRegion.crend' has no cute function yet. Qt's "
        "'const_reverse_iterator QRegion::crend() const': gives an iterator "
        "of C++, 'QRegion::const_reverse_iterator', a "
        "'std::reverse_iterator' over 'const QRect *', which has no cute "
        "class: Python goes through the rectangles backwards with "
        "reversed(x), as '__reversed__' gives them.")

  @staticmethod
  def rbegin(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QRegion::rbegin() const': gives an iterator
    of C++, 'QRegion::const_reverse_iterator', a 'std::reverse_iterator'
    over 'const QRect *', which has no cute class: Python goes through
    the rectangles backwards with reversed(x), as '__reversed__' gives
    them.
    """
    raise NotImplementedError(
        "'QRegion.rbegin' has no cute function yet. Qt's "
        "'const_reverse_iterator QRegion::rbegin() const': gives an "
        "iterator of C++, 'QRegion::const_reverse_iterator', a "
        "'std::reverse_iterator' over 'const QRect *', which has no cute "
        "class: Python goes through the rectangles backwards with "
        "reversed(x), as '__reversed__' gives them.")

  def rects(self) -> list:
    """
    Gives the rectangles the region is made of, as Qt's 'QSpan<const
    QRect> QRegion::rects() const'. Written by hand, on the hand ritual
    'ritual_cute_region_rect_at': a QSpan is a view of memory the QRegion
    owns, and holds only until the QRegion changes, so each rectangle is
    copied at the call, by its place, into a list of Python's own.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#rects

    Returns
    -------

    list
      A list of new cute QRect, 'rectCount()' of them, each around a copy
      Python owns; changing one changes nothing of the region. An empty
      list for an empty region.
    """
    from ..QtCore import QRect
    rectangles = []
    #  QSpan<const QRect> QRegion::rects() const, one rectangle at a time
    for index in range(self.rectCount()):
      address = self.uglySide.call('ritual_cute_region_rect_at', index)
      rectangles.append(QRect._cuteOwning(address))
    return rectangles

  @staticmethod
  def rend(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QRegion::rend() const': gives an iterator
    of C++, 'QRegion::const_reverse_iterator', a 'std::reverse_iterator'
    over 'const QRect *', which has no cute class: Python goes through
    the rectangles backwards with reversed(x), as '__reversed__' gives
    them.
    """
    raise NotImplementedError(
        "'QRegion.rend' has no cute function yet. Qt's "
        "'const_reverse_iterator QRegion::rend() const': gives an iterator "
        "of C++, 'QRegion::const_reverse_iterator', a "
        "'std::reverse_iterator' over 'const QRect *', which has no cute "
        "class: Python goes through the rectangles backwards with "
        "reversed(x), as '__reversed__' gives them.")
