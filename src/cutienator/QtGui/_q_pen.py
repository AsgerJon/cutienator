"""
QPen binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qpen.h, Qt
#  6.12.0. Changes made here are lost, save 'data_ptr', '__doc__', written by
#  hand on 2026-12-12, and '__eq__', '__ne__', written by hand on 2026-12-13,
#  and 'setDashPattern', 'setDashOffset', written by hand on 2026-12-24, and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QDataStream
  from . import QBrush, QColor
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBrush = WAIT['QBrush']
  QColor = WAIT['QColor']
  QDataStream = WAIT['QDataStream']


class QPen(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPen: a plain Python object standing in front of one
  C++ QPen.

  C++ hands a QPen around as a copy, so every C++ QPen behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPen that has a ritual and that Python can call so
  far, 28 names in all: 'swap', 'style', 'setStyle', 'dashPattern',
  'setDashPattern', 'dashOffset', 'setDashOffset', 'miterLimit',
  'setMiterLimit', 'widthF', 'setWidthF', 'width', 'setWidth', 'color',
  'setColor', 'brush', 'setBrush', 'isSolid', 'capStyle', 'setCapStyle',
  'joinStyle', 'setJoinStyle', 'isCosmetic', 'setCosmetic', '__eq__',
  '__ne__', 'isDetached', '__rlshift__'. It can be made from Python, in 5
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPen::~QPen()': the destructor: Python removes its C++ QPen by it,
    and has no other use for it.
  - Qt's 'QPen &QPen::operator=(const QPen &pen)': assignment: Python binds a
    name and has no operator for it.
  - Qt's 'QPen::QPen(QPen &&other)': takes a type Python has no way to hand
    over yet.
  - Qt's 'QPen &QPen::operator=(QPen &&other)': assignment: Python binds a
    name and has no operator for it.
  - Qt's 'QPen &QPen::operator=(QColor color)': assignment: Python binds a
    name and has no operator for it.
  - Qt's 'QPen &QPen::operator=(Qt::PenStyle style)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'QVariant QPen::operator QVariant() const': an operator Python has
    no name for.
  - Qt's 'QDataStream &operator>>(QDataStream &a0, QPen &a1)': an operator
    between other classes, written inside this one.
  - Qt's 'bool operator==(const QColor &lhs, const QPen &rhs)': takes in
    Python what 'bool operator==(const QPen &lhs, const QColor &rhs)' takes.
  - Qt's 'bool operator!=(const QColor &lhs, const QPen &rhs)': takes in
    Python what 'bool operator!=(const QPen &lhs, const QColor &rhs)' takes.
  - Qt's 'bool operator==(const Qt::PenStyle &lhs, const QPen &rhs)' and
    'bool operator!=(const Qt::PenStyle &lhs, const QPen &rhs)', the member
    on the left: Python asks the member first, which has Python ask the
    QPen, so 'style == pen' calls what 'pen == style' calls; see '__eq__'.
  - Qt's 'DataPtr &QPen::data_ptr()', which Qt marks internal: gives
    'QExplicitlySharedDataPointer<QPenPrivate>', of Qt's private header
    'qpen_p.h', outside Qt's public API, which cutienator binds alone; see
    'data_ptr'.

  What has no ritual
  ------------------

  4 of the 54 functions Qt declares: 4 not a gap.

  What to expect
  --------------

  - The C++ QPen is created at the first use, not by 'QPen(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPen back gives a copy the ritual made for Python, in
    a new cute QPen.
  - Each name of Qt's QPen that has no cute function yet, 'data_ptr', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  - 'pen == style' and 'pen != style', with a member of Qt.PenStyle, are
    written by hand: Qt takes the member by reference; see '__eq__'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPen'

  #  What C++ makes a QPen of, unasked, where a QPen is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QPen is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('Qt.PenStyle', 'QColor',)

  #  Qt's '~QPen()'. Naming it makes this a value class: Python owns every
  #  C++ QPen behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QPenD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def style(self) -> Qt.PenStyle:
    """
    Calls Qt's 'Qt::PenStyle QPen::style() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#style

    Returns
    -------

    Qt.PenStyle
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.PenStyle(number)'
      gives.
    """
    #  Qt::PenStyle QPen::style() const
    return Qt.PenStyle(self.uglySide.call('ritual_ZNK4QPen5styleEv'))

  def dashPattern(self) -> QList[float]:
    """
    Calls Qt's 'QList<qreal> QPen::dashPattern() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#dashPattern

    Returns
    -------

    QList[float]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<qreal> QPen::dashPattern() const
    address = self.uglySide.call('ritual_ZNK4QPen11dashPatternEv')
    return QList[float]._cuteOwning(address)

  def dashOffset(self) -> float:
    """
    Calls Qt's 'qreal QPen::dashOffset() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#dashOffset
    """
    #  qreal QPen::dashOffset() const
    return self.uglySide.call('ritual_ZNK4QPen10dashOffsetEv')

  def miterLimit(self) -> float:
    """
    Calls Qt's 'qreal QPen::miterLimit() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#miterLimit
    """
    #  qreal QPen::miterLimit() const
    return self.uglySide.call('ritual_ZNK4QPen10miterLimitEv')

  def widthF(self) -> float:
    """
    Calls Qt's 'qreal QPen::widthF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#widthF
    """
    #  qreal QPen::widthF() const
    return self.uglySide.call('ritual_ZNK4QPen6widthFEv')

  def width(self) -> int:
    """
    Calls Qt's 'int QPen::width() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#width
    """
    #  int QPen::width() const
    return self.uglySide.call('ritual_ZNK4QPen5widthEv')

  def color(self) -> QColor:
    """
    Calls Qt's 'QColor QPen::color() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#color

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QPen::color() const
    address = self.uglySide.call('ritual_ZNK4QPen5colorEv')
    from . import QColor
    return QColor._cuteOwning(address)

  def brush(self) -> QBrush:
    """
    Calls Qt's 'QBrush QPen::brush() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#brush

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  QBrush QPen::brush() const
    address = self.uglySide.call('ritual_ZNK4QPen5brushEv')
    from . import QBrush
    return QBrush._cuteOwning(address)

  def isSolid(self) -> bool:
    """
    Calls Qt's 'bool QPen::isSolid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#isSolid
    """
    #  bool QPen::isSolid() const
    return self.uglySide.call('ritual_ZNK4QPen7isSolidEv')

  def capStyle(self) -> Qt.PenCapStyle:
    """
    Calls Qt's 'Qt::PenCapStyle QPen::capStyle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#capStyle

    Returns
    -------

    Qt.PenCapStyle
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.PenCapStyle(number)'
      gives.
    """
    #  Qt::PenCapStyle QPen::capStyle() const
    return Qt.PenCapStyle(self.uglySide.call('ritual_ZNK4QPen8capStyleEv'))

  def joinStyle(self) -> Qt.PenJoinStyle:
    """
    Calls Qt's 'Qt::PenJoinStyle QPen::joinStyle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#joinStyle

    Returns
    -------

    Qt.PenJoinStyle
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.PenJoinStyle(number)'
      gives.
    """
    #  Qt::PenJoinStyle QPen::joinStyle() const
    return Qt.PenJoinStyle(self.uglySide.call('ritual_ZNK4QPen9joinStyleEv'))

  def isCosmetic(self) -> bool:
    """
    Calls Qt's 'bool QPen::isCosmetic() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#isCosmetic
    """
    #  bool QPen::isCosmetic() const
    return self.uglySide.call('ritual_ZNK4QPen10isCosmeticEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Qt.PenStyle)
  def setStyle(self, s: Qt.PenStyle) -> None:
    """
    Calls Qt's 'void QPen::setStyle(Qt::PenStyle a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#setStyle

    Parameters
    ----------

    s : Qt.PenStyle
      Passed on as its number.
    """
    #  void QPen::setStyle(Qt::PenStyle a0)
    self.uglySide.call('ritual_ZN4QPen8setStyleEN2Qt8PenStyleE', s.value)

  @overload(QList[float])
  def setDashPattern(self, pattern: QList[float]) -> None:
    """
    Calls Qt's 'void QPen::setDashPattern(const QList<qreal> &pattern)'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#setDashPattern

    Parameters
    ----------

    pattern : QList[float]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Raises
    ------

    ValueError
      A number of it is 'nan' or 'inf': Qt never comes back from painting
      with it. By hand on 2026-12-24 (the ledger's P297).
    """
    self._checkFinite("'QPen.setDashPattern'", *pattern)
    #  void QPen::setDashPattern(const QList<qreal> &pattern)
    self.uglySide.call(
        'ritual_ZN4QPen14setDashPatternERK5QListIdE', self._valueOf(pattern),
    )

  @overload(float)
  def setDashOffset(self, doffset: float) -> None:
    """
    Calls Qt's 'void QPen::setDashOffset(qreal doffset)'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#setDashOffset

    Parameters
    ----------

    doffset : float
      Passed on as it is.

    Raises
    ------

    ValueError
      It is 'nan' or 'inf': Qt never comes back from painting with it. By
      hand on 2026-12-24 (the ledger's P297).
    """
    self._checkFinite("'QPen.setDashOffset'", doffset)
    #  void QPen::setDashOffset(qreal doffset)
    self.uglySide.call('ritual_ZN4QPen13setDashOffsetEd', doffset)

  @overload(float)
  def setMiterLimit(self, limit: float) -> None:
    """
    Calls Qt's 'void QPen::setMiterLimit(qreal limit)'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#setMiterLimit

    Parameters
    ----------

    limit : float
      Passed on as it is.
    """
    #  void QPen::setMiterLimit(qreal limit)
    self.uglySide.call('ritual_ZN4QPen13setMiterLimitEd', limit)

  @overload(float)
  def setWidthF(self, width: float) -> None:
    """
    Calls Qt's 'void QPen::setWidthF(qreal width)'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#setWidthF

    Parameters
    ----------

    width : float
      Passed on as it is.
    """
    #  void QPen::setWidthF(qreal width)
    self.uglySide.call('ritual_ZN4QPen9setWidthFEd', width)

  @overload(int)
  def setWidth(self, width: int) -> None:
    """
    Calls Qt's 'void QPen::setWidth(int width)'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#setWidth

    Parameters
    ----------

    width : int
      Passed on as it is.
    """
    #  void QPen::setWidth(int width)
    self.uglySide.call('ritual_ZN4QPen8setWidthEi', width)

  @overload(QColor)
  def setColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QPen::setColor(const QColor &color)'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#setColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QPen::setColor(const QColor &color)
    self.uglySide.call(
        'ritual_ZN4QPen8setColorERK6QColor', self._valueOf(color),
    )

  @overload(QBrush)
  def setBrush(self, brush: QBrush) -> None:
    """
    Calls Qt's 'void QPen::setBrush(const QBrush &brush)'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#setBrush

    Parameters
    ----------

    brush : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.
    """
    #  void QPen::setBrush(const QBrush &brush)
    self.uglySide.call(
        'ritual_ZN4QPen8setBrushERK6QBrush', self._valueOf(brush),
    )

  @overload(Qt.PenCapStyle)
  def setCapStyle(self, pcs: Qt.PenCapStyle) -> None:
    """
    Calls Qt's 'void QPen::setCapStyle(Qt::PenCapStyle pcs)'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#setCapStyle

    Parameters
    ----------

    pcs : Qt.PenCapStyle
      Passed on as its number.
    """
    #  void QPen::setCapStyle(Qt::PenCapStyle pcs)
    self.uglySide.call(
        'ritual_ZN4QPen11setCapStyleEN2Qt11PenCapStyleE', pcs.value,
    )

  @overload(Qt.PenJoinStyle)
  def setJoinStyle(self, pcs: Qt.PenJoinStyle) -> None:
    """
    Calls Qt's 'void QPen::setJoinStyle(Qt::PenJoinStyle pcs)'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#setJoinStyle

    Parameters
    ----------

    pcs : Qt.PenJoinStyle
      Passed on as its number.
    """
    #  void QPen::setJoinStyle(Qt::PenJoinStyle pcs)
    self.uglySide.call(
        'ritual_ZN4QPen12setJoinStyleEN2Qt12PenJoinStyleE', pcs.value,
    )

  @overload(bool)
  def setCosmetic(self, cosmetic: bool) -> None:
    """
    Calls Qt's 'void QPen::setCosmetic(bool cosmetic)'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#setCosmetic

    Parameters
    ----------

    cosmetic : bool
      Passed on as it is.
    """
    #  void QPen::setCosmetic(bool cosmetic)
    self.uglySide.call('ritual_ZN4QPen11setCosmeticEb', cosmetic)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPen:
    """
    Gives a new QPen made by Qt's copy constructor: a C++ QPen of its own,
    which Python owns, holding what this one holds.
    """
    return QPen(self)

  def __deepcopy__(self, memo: dict) -> QPen:
    """As '__copy__': C++ copies a QPen whole."""
    return QPen(self)

  @overload(THIS)
  def __eq__(self, p: QPen) -> bool:
    """
    Calls Qt's 'bool QPen::operator==(const QPen &p) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#operator==

    Parameters
    ----------

    p : QPen
      Passed on as a value: Qt reads the C++ QPen, which stays Python's own.
    """
    #  bool QPen::operator==(const QPen &p) const
    return self.uglySide.call('ritual_ZNK4QPeneqERKS_', self._valueOf(p))

  @overload(QColor)
  def __eq__(self, rhs: QColor) -> bool:
    """
    Calls Qt's 'bool operator==(const QPen &lhs, const QColor &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#operator==

    Parameters
    ----------

    rhs : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  bool operator==(const QPen &lhs, const QColor &rhs)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZeqRK4QPenRK6QColor',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(Qt.PenStyle)
  def __eq__(self, rhs: Qt.PenStyle) -> bool:
    """
    Calls Qt's 'bool operator==(const QPen &lhs, const Qt::PenStyle &rhs)'.
    Written by hand on 2026-12-13 (the ledger's P72): Qt takes the member by
    reference, and the ritual RitualGenerator writes takes it by its address,
    'const Qt::PenStyle *'. It is called here with the address of a number of
    C holding the number of the member: C++ keeps a Qt::PenStyle, an enum
    with no type of its own named, in a number of four bytes on every system,
    here a C 'int'.

    'x == member' asks this function, and so does 'member == x': Python
    asks the member first, which has Python ask the cute object; see
    'CuteNum.__eq__'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#operator==

    Parameters
    ----------

    rhs : Qt.PenStyle
      A member of Qt.PenStyle, passed on as its number.
    """
    import ctypes
    #  The member as C++ keeps it, held here until the ritual has run.
    number = ctypes.c_int(rhs.value)
    #  bool operator==(const QPen &lhs, const Qt::PenStyle &rhs)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZeqRK4QPenRKN2Qt8PenStyleE',
        CuteMixin._valueOf(self), ctypes.addressof(number),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, p: QPen) -> bool:
    """
    Calls Qt's 'bool QPen::operator!=(const QPen &p) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#operator!=

    Parameters
    ----------

    p : QPen
      Passed on as a value: Qt reads the C++ QPen, which stays Python's own.
    """
    #  bool QPen::operator!=(const QPen &p) const
    return self.uglySide.call('ritual_ZNK4QPenneERKS_', self._valueOf(p))

  @overload(QColor)
  def __ne__(self, rhs: QColor) -> bool:
    """
    Calls Qt's 'bool operator!=(const QPen &lhs, const QColor &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#operator!=

    Parameters
    ----------

    rhs : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  bool operator!=(const QPen &lhs, const QColor &rhs)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZneRK4QPenRK6QColor',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(Qt.PenStyle)
  def __ne__(self, rhs: Qt.PenStyle) -> bool:
    """
    Calls Qt's 'bool operator!=(const QPen &lhs, const Qt::PenStyle &rhs)'.
    Written by hand on 2026-12-13 (the ledger's P72): Qt takes the member by
    reference, and the ritual RitualGenerator writes takes it by its address,
    'const Qt::PenStyle *'. It is called here with the address of a number of
    C holding the number of the member: C++ keeps a Qt::PenStyle, an enum
    with no type of its own named, in a number of four bytes on every system,
    here a C 'int'.

    'x != member' asks this function, and so does 'member != x': Python
    asks the member first, which has Python ask the cute object; see
    'CuteNum.__eq__'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#operator!=

    Parameters
    ----------

    rhs : Qt.PenStyle
      A member of Qt.PenStyle, passed on as its number.
    """
    import ctypes
    #  The member as C++ keeps it, held here until the ritual has run.
    number = ctypes.c_int(rhs.value)
    #  bool operator!=(const QPen &lhs, const Qt::PenStyle &rhs)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZneRK4QPenRKN2Qt8PenStyleE',
        CuteMixin._valueOf(self), ctypes.addressof(number),
    )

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
    Calls Qt's 'QDataStream &operator<<(QDataStream &a0, const QPen &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#operator<<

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
    #  QDataStream &operator<<(QDataStream &a0, const QPen &a1)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZlsR11QDataStreamRK4QPen',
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
    Notes what was given, for Qt's 'QPen::QPen()', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#QPen
    """
    #  QPen::QPen()
    self._noteCreation(QPen, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QPenC1Ev',
    ))

  @overload(Qt.PenStyle)
  def __init__(self, a0: Qt.PenStyle) -> None:
    """
    Notes what was given, for Qt's 'QPen::QPen(Qt::PenStyle a0)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#QPen

    Parameters
    ----------

    a0 : Qt.PenStyle
      Passed on as its number.
    """
    #  QPen::QPen(Qt::PenStyle a0)
    self._noteCreation(QPen, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QPenC1EN2Qt8PenStyleE', a0.value,
    ))

  @overload(QColor)
  def __init__(self, color: QColor) -> None:
    """
    Calls Qt's 'QPen::QPen(const QColor &color)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#QPen

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  QPen::QPen(const QColor &color)
    self._noteCreation(QPen, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QPenC1ERK6QColor', self._valueOf(color),
    ))
    self._getUglySide()

  @overload(QBrush, float)
  @overload(QBrush, float, Qt.PenStyle)
  @overload(QBrush, float, Qt.PenStyle, Qt.PenCapStyle)
  @overload(QBrush, float, Qt.PenStyle, Qt.PenCapStyle, Qt.PenJoinStyle)
  def __init__(
      self,
      brush: QBrush,
      width: float,
      s: Qt.PenStyle = Qt.PenStyle.SolidLine,
      c: Qt.PenCapStyle = Qt.PenCapStyle.SquareCap,
      j: Qt.PenJoinStyle = Qt.PenJoinStyle.BevelJoin,
  ) -> None:
    """
    Calls Qt's 'QPen::QPen(const QBrush &brush, qreal width, Qt::PenStyle s,
    Qt::PenCapStyle c, Qt::PenJoinStyle j)' at once, as C++ does: Qt reads
    what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#QPen

    Parameters
    ----------

    brush : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    width : float
      Passed on as it is.

    s : Qt.PenStyle
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.PenStyle.SolidLine.

    c : Qt.PenCapStyle
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.PenCapStyle.SquareCap.

    j : Qt.PenJoinStyle
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.PenJoinStyle.BevelJoin.
    """
    #  QPen::QPen(const QBrush &brush, qreal width, Qt::PenStyle s,
    #      Qt::PenCapStyle c, Qt::PenJoinStyle j)
    self._noteCreation(QPen, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN4QPenC1ERK6QBrushdN2Qt8PenStyleENS3_11PenCapStyleENS3_12P'
        'enJoinStyleE',
        self._valueOf(brush), width, s.value, c.value, j.value,
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, pen: QPen) -> None:
    """
    Calls Qt's 'QPen::QPen(const QPen &pen)' at once, as C++ does: Qt reads
    what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#QPen

    Parameters
    ----------

    pen : QPen
      Passed on as a value: Qt reads the C++ QPen, which stays Python's own.
    """
    #  QPen::QPen(const QPen &pen)
    self._noteCreation(QPen, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QPenC1ERKS_', self._valueOf(pen),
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
  def swap(self, other: QPen) -> None:
    """
    Calls Qt's 'void QPen::swap(QPen &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#swap

    Parameters
    ----------

    other : QPen
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QPen::swap(QPen &other)
    self.uglySide.call('ritual_ZN4QPen4swapERS_', self._valueOf(other))

  def isDetached(self) -> bool:
    """
    Calls Qt's 'bool QPen::isDetached()'.

    Qt's own words: https://doc.qt.io/qt-6/qpen.html#isDetached
    """
    #  bool QPen::isDetached()
    return self.uglySide.call('ritual_ZN4QPen10isDetachedEv')

  @staticmethod
  def data_ptr(*__, **_) -> Never:
    """
    Qt's 'DataPtr &QPen::data_ptr()': Qt marks it internal; it gives the
    pen's own 'QExplicitlySharedDataPointer<QPenPrivate>', the inside of the
    class. QPenPrivate is declared in Qt's private header 'qpen_p.h' alone,
    outside Qt's public API, which cutienator binds alone since 2026-12-08,
    so no cute class stands for it. What C++ reads it for, Python has by Qt's
    public functions: 'isDetached()' tells of the sharing of the data, and
    the functions of the pen read every value the data holds. So it stays a
    stub, as the ledger's ruling (b) on Qt's pointers to their own data has
    it. The road: the address of the data given as a number, which tells
    whether two pens share their data, as QUrl.data_ptr gives it since
    2026-12-12, read by a hand ritual calling Qt's public 'data()' of the
    QExplicitlySharedDataPointer; or a cute class of QPenPrivate, which needs
    an exception for Qt's private header 'qpen_p.h', as the one Signal/Slot
    has.
    """
    raise NotImplementedError(
        "'QPen.data_ptr' has no cute function. Qt's 'DataPtr "
        "&QPen::data_ptr()', which Qt marks internal: gives the pen's own "
        "'QExplicitlySharedDataPointer<QPenPrivate>', the inside of the "
        "class. QPenPrivate is declared in Qt's private header 'qpen_p.h' "
        "alone, outside Qt's public API, which cutienator binds alone since "
        "2026-12-08, so no cute class stands for it. What C++ reads it for, "
        "Python has by Qt's public functions: 'isDetached()' tells of the "
        "sharing of the data, and the functions of the pen read every value "
        "the data holds. So it stays a stub, as the ledger's ruling (b) on "
        "Qt's pointers to their own data has it. The road: the address of "
        "the data given as a number, which tells whether two pens share "
        "their data, as QUrl.data_ptr gives it since 2026-12-12, read by a "
        "hand ritual calling Qt's public 'data()' of the "
        "QExplicitlySharedDataPointer; or a cute class of QPenPrivate, "
        "which needs an exception for Qt's private header 'qpen_p.h', as "
        "the one Signal/Slot has.")
