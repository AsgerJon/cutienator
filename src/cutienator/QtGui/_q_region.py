"""
QRegion binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qregion.h,
#  Qt 6.12.0. Changes made here are lost, save 'crbegin', 'crend',
#  'rbegin', 'rend', written by hand on 2026-12-05, and 'rects', written by
#  hand on 2026-12-06, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QDataStream

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QPoint, QRect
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
  so far, 36 names in all: 'swap', 'isEmpty', 'isNull', 'begin', 'cbegin',
  'end', 'cend', 'contains', 'translate', 'translated', 'united',
  'intersected', 'subtracted', 'xored', 'intersects', 'boundingRect',
  'setRects', 'rectCount', '__or__', '__add__', '__and__', '__sub__',
  '__xor__', '__ior__', '__iadd__', '__iand__', '__isub__', '__ixor__',
  '__eq__', '__ne__', '__rlshift__', 'copy', 'detach', 'exec', 'cleanUp',
  'rects'. It can be made from Python, in 6 ways; see '__init__'. The data
  members of Qt's QRegion that Python can read are attributes, 1 in all:
  'd'; see the section 'NAMESPACE'.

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
    over 'const QRect *', which has no cute class. Python has no way yet
    to go through the rectangles backwards: QRegion has no function giving
    one rectangle by its place, and 'rects' has no cute function yet.
  - Qt's 'const_reverse_iterator QRegion::crbegin() const': gives an iterator
    of C++, 'QRegion::const_reverse_iterator', a 'std::reverse_iterator'
    over 'const QRect *', which has no cute class. Python has no way yet
    to go through the rectangles backwards: QRegion has no function giving
    one rectangle by its place, and 'rects' has no cute function yet.
  - Qt's 'const_reverse_iterator QRegion::rend() const': gives an iterator
    of C++, 'QRegion::const_reverse_iterator', a 'std::reverse_iterator'
    over 'const QRect *', which has no cute class. Python has no way yet
    to go through the rectangles backwards: QRegion has no function giving
    one rectangle by its place, and 'rects' has no cute function yet.
  - Qt's 'const_reverse_iterator QRegion::crend() const': gives an iterator
    of C++, 'QRegion::const_reverse_iterator', a 'std::reverse_iterator'
    over 'const QRect *', which has no cute class. Python has no way yet
    to go through the rectangles backwards: QRegion has no function giving
    one rectangle by its place, and 'rects' has no cute function yet.
  - Qt's 'void QRegion::setRects(QSpan<const QRect> r)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QVariant QRegion::operator QVariant() const': an operator Python
    has no name for.
  - Qt's 'QDataStream &operator>>(QDataStream &a0, QRegion &a1)': an operator
    between other classes, written inside this one.
  - Qt's 'writes the data member struct QRegionData * QRegion::d': a data
    member of a type Python has no way to hand over yet.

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
  """

  #  The enums Qt writes inside QRegion, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class RegionType(CuteNum):
    """
    The enum 'QRegion::RegionType' of Qt, with the 2 names Qt gives in it.
    """

    Rectangle = Kee[int](0)
    Ellipse = Kee[int](1)

  #  The classes Qt writes inside QRegion, each a class in here as in C++.

  class QRegionData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRegion::QRegionData: a plain Python object
    standing in front of one C++ QRegion::QRegionData.

    What exists
    -----------

    No function of Qt's QRegion::QRegionData yet. It can be made from Python,
    in 1 way; see '__init__'. The data members of Qt's QRegion::QRegionData
    that Python can read are attributes, 1 in all: 'qt_rgn'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'writes the data member QRegionPrivate *
      QRegion::QRegionData::qt_rgn': a data member of a type Python has no
      way to hand over yet.

    What to expect
    --------------

    - The C++ QRegion::QRegionData is created at the first use, not by
      'QRegion::QRegionData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QRegion::QRegionData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRegion::QRegionData'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRegion::QRegionData, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    qt_rgn = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @qt_rgn.GET
    def _getQt_rgn(self) -> Optional[int]:
      """
      Reads Qt's data member 'QRegionPrivate * QRegion::QRegionData::qt_rgn'.
      """
      #  reads the data member QRegionPrivate * QRegion::QRegionData::qt_rgn
      return self.uglySide.call('ritual_get_7QRegion11QRegionData6qt_rgn')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QRegion::QRegionData::QRegionData()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qregion-qregiondata.html#QRegionData
      """
      #  QRegion::QRegionData::QRegionData()
      self._noteCreation(QRegion.QRegionData, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN7QRegion11QRegionDataC1Ev',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QRegionData)
  @overload(NoneType)
  def cleanUp(x: Optional[QRegionData]) -> None:
    """
    Calls Qt's 'void QRegion::cleanUp(QRegionData *x)'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#cleanUp

    Parameters
    ----------

    x : Optional[QRegionData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRegion::cleanUp(QRegionData *x)
    Rituals.callFrom(
        'QtGui', 'ritual_ZN7QRegion7cleanUpEPNS_11QRegionDataE',
        CuteMixin._addressOf(x),
    )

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
  #  The data members of Qt's QRegion, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'struct QRegion::QRegionData * QRegion::d'.
    """
    #  reads the data member struct QRegionData * QRegion::d
    return self.uglySide.call('ritual_get_7QRegion1d')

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
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const_iterator QRegion::begin() const
    address = self.uglySide.call('ritual_ZNK7QRegion5beginEv')
    from ..QtCore import QRect
    return QRect._cuteAt(address)

  def cbegin(self) -> Optional[QRect]:
    """
    Calls Qt's 'const_iterator QRegion::cbegin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#cbegin

    Returns
    -------

    Optional[QRect]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const_iterator QRegion::cbegin() const
    address = self.uglySide.call('ritual_ZNK7QRegion6cbeginEv')
    from ..QtCore import QRect
    return QRect._cuteAt(address)

  def end(self) -> Optional[QRect]:
    """
    Calls Qt's 'const_iterator QRegion::end() const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#end

    Returns
    -------

    Optional[QRect]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const_iterator QRegion::end() const
    address = self.uglySide.call('ritual_ZNK7QRegion3endEv')
    from ..QtCore import QRect
    return QRect._cuteAt(address)

  def cend(self) -> Optional[QRect]:
    """
    Calls Qt's 'const_iterator QRegion::cend() const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#cend

    Returns
    -------

    Optional[QRect]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const_iterator QRegion::cend() const
    address = self.uglySide.call('ritual_ZNK7QRegion4cendEv')
    from ..QtCore import QRect
    return QRect._cuteAt(address)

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

  def copy(self) -> QRegion:
    """
    Calls Qt's 'QRegion QRegion::copy() const'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#copy

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QRegion::copy() const
    address = self.uglySide.call('ritual_ZNK7QRegion4copyEv')
    return QRegion._cuteOwning(address)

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
    """
    #  void QRegion::setRects(const QRect *rect, int num)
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
    self._noteCreation(QRegion, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN7QRegionC1EiiiiNS_10RegionTypeE',
        x, y, w, h, t.value,
    ))

  @overload(QRect)
  @overload(QRect, RegionType)
  def __init__(self, r: QRect, t: RegionType = RegionType.Rectangle) -> None:
    """
    Notes what was given, for Qt's 'QRegion::QRegion(const QRect &r,
    RegionType t)', which is called at the first use.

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
    self._noteCreation(QRegion, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN7QRegionC1ERK5QRectNS_10RegionTypeE',
        self._valueOf(r), t.value,
    ))

  @overload(QPolygon)
  @overload(QPolygon, Qt.FillRule)
  def __init__(
      self,
      pa: QPolygon,
      fillRule: Qt.FillRule = Qt.FillRule.OddEvenFill,
  ) -> None:
    """
    Notes what was given, for Qt's 'QRegion::QRegion(const QPolygon &pa,
    Qt::FillRule fillRule)', which is called at the first use.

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

  @overload(THIS)
  def __init__(self, region: QRegion) -> None:
    """
    Notes what was given, for Qt's 'QRegion::QRegion(const QRegion &region)',
    which is called at the first use.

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

  @overload(QBitmap)
  def __init__(self, bitmap: QBitmap) -> None:
    """
    Notes what was given, for Qt's 'QRegion::QRegion(const QBitmap &bitmap)',
    which is called at the first use.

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
    self.uglySide.call('ritual_ZN7QRegion4swapERS_', self._addressOf(other))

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

  def detach(self) -> None:
    """
    Calls Qt's 'void QRegion::detach()'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#detach
    """
    #  void QRegion::detach()
    self.uglySide.call('ritual_ZN7QRegion6detachEv')

  @overload(QByteArray)
  @overload(QByteArray, int)
  @overload(QByteArray, int, QDataStream.ByteOrder)
  def exec(
      self,
      ba: QByteArray,
      ver: int = 0,
      byteOrder: QDataStream.ByteOrder = QDataStream.ByteOrder.BigEndian,
  ) -> None:
    """
    Calls Qt's 'void QRegion::exec(const QByteArray &ba, int ver,
    QDataStream::ByteOrder byteOrder)'.

    Qt's own words: https://doc.qt.io/qt-6/qregion.html#exec

    Parameters
    ----------

    ba : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    ver : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    byteOrder : QDataStream.ByteOrder
      Passed on as its number. May be left out, as in Qt: it is then
      QDataStream.ByteOrder.BigEndian.
    """
    #  void QRegion::exec(const QByteArray &ba, int ver,
    #      QDataStream::ByteOrder byteOrder)
    self.uglySide.call(
        'ritual_ZN7QRegion4execERK10QByteArrayiN11QDataStream9ByteOrderE',
        self._valueOf(ba), ver, byteOrder.value,
    )

  @staticmethod
  def crbegin(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QRegion::crbegin() const': gives an iterator
    of C++, 'QRegion::const_reverse_iterator', a 'std::reverse_iterator'
    over 'const QRect *', which has no cute class. Python has no way yet
    to go through the rectangles backwards: QRegion has no function giving
    one rectangle by its place, and 'rects' has no cute function yet.
    """
    raise NotImplementedError(
        "'QRegion.crbegin' has no cute function yet. Qt's "
        "'const_reverse_iterator QRegion::crbegin() const': gives an "
        "iterator of C++, 'QRegion::const_reverse_iterator', a "
        "'std::reverse_iterator' over 'const QRect *', which has no cute "
        "class. Python has no way yet to go through the rectangles "
        "backwards: QRegion has no function giving one rectangle by its "
        "place, and 'rects' has no cute function yet.")

  @staticmethod
  def crend(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QRegion::crend() const': gives an iterator
    of C++, 'QRegion::const_reverse_iterator', a 'std::reverse_iterator'
    over 'const QRect *', which has no cute class. Python has no way yet
    to go through the rectangles backwards: QRegion has no function giving
    one rectangle by its place, and 'rects' has no cute function yet.
    """
    raise NotImplementedError(
        "'QRegion.crend' has no cute function yet. Qt's "
        "'const_reverse_iterator QRegion::crend() const': gives an "
        "iterator of C++, 'QRegion::const_reverse_iterator', a "
        "'std::reverse_iterator' over 'const QRect *', which has no cute "
        "class. Python has no way yet to go through the rectangles "
        "backwards: QRegion has no function giving one rectangle by its "
        "place, and 'rects' has no cute function yet.")

  @staticmethod
  def rbegin(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QRegion::rbegin() const': gives an iterator
    of C++, 'QRegion::const_reverse_iterator', a 'std::reverse_iterator'
    over 'const QRect *', which has no cute class. Python has no way yet
    to go through the rectangles backwards: QRegion has no function giving
    one rectangle by its place, and 'rects' has no cute function yet.
    """
    raise NotImplementedError(
        "'QRegion.rbegin' has no cute function yet. Qt's "
        "'const_reverse_iterator QRegion::rbegin() const': gives an "
        "iterator of C++, 'QRegion::const_reverse_iterator', a "
        "'std::reverse_iterator' over 'const QRect *', which has no cute "
        "class. Python has no way yet to go through the rectangles "
        "backwards: QRegion has no function giving one rectangle by its "
        "place, and 'rects' has no cute function yet.")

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
    over 'const QRect *', which has no cute class. Python has no way yet
    to go through the rectangles backwards: QRegion has no function giving
    one rectangle by its place, and 'rects' has no cute function yet.
    """
    raise NotImplementedError(
        "'QRegion.rend' has no cute function yet. Qt's "
        "'const_reverse_iterator QRegion::rend() const': gives an "
        "iterator of C++, 'QRegion::const_reverse_iterator', a "
        "'std::reverse_iterator' over 'const QRect *', which has no cute "
        "class. Python has no way yet to go through the rectangles "
        "backwards: QRegion has no function giving one rectangle by its "
        "place, and 'rects' has no cute function yet.")
