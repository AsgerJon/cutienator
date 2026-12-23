"""
QMarginsF binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmargins.h, Qt 6.12.0. Changes made here are lost, save '__add__',
#  '__radd__', '__sub__', '__rsub__', '__mul__', '__rmul__', '__truediv__',
#  '__or__', '__ror__', '__pos__', '__neg__', '__doc__', written by hand on
#  2026-12-22, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Union

  from . import QMargins
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMargins = WAIT['QMargins']


class QMarginsF(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMarginsF: a plain Python object standing in front of
  one C++ QMarginsF.

  C++ hands a QMarginsF around as a copy, so every C++ QMarginsF behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMarginsF that has a ritual and that Python can call
  so far, 16 names in all: 'isNull', 'left', 'top', 'right', 'bottom',
  'setLeft', 'setTop', 'setRight', 'setBottom', '__iadd__', '__isub__',
  '__imul__', '__itruediv__', 'toMargins', '__eq__', '__ne__'. Those Qt's
  header writes outside of the class are written by hand on these, 11 names
  in all: '__add__', '__radd__', '__sub__', '__rsub__', '__mul__',
  '__rmul__', '__truediv__', '__or__', '__ror__', '__pos__', '__neg__'. It
  can be made from Python, in 4 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'bool operator==(const QMargins &lhs, const QMarginsF &rhs)': takes
    in Python what 'bool operator==(const QMarginsF &lhs, const QMargins
    &rhs)' takes.
  - Qt's 'bool operator!=(const QMargins &lhs, const QMarginsF &rhs)': takes
    in Python what 'bool operator!=(const QMarginsF &lhs, const QMargins
    &rhs)' takes.
  - Qt's 'QMarginsF::~QMarginsF()': the destructor: Python removes its C++
    QMarginsF by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QMarginsF is created by 'QMarginsF(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMarginsF back gives a copy the ritual made for
    Python, in a new cute QMarginsF.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMarginsF'

  #  What C++ makes a QMarginsF of, unasked, where a QMarginsF is taken: the
  #  one argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QMarginsF is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QMargins',)

  #  Qt's '~QMarginsF()'. Naming it makes this a value class: Python owns
  #  every C++ QMarginsF behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QMarginsFD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QMarginsF::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#isNull
    """
    #  bool QMarginsF::isNull() const
    return self.uglySide.call('ritual_ZNK9QMarginsF6isNullEv')

  def left(self) -> float:
    """
    Calls Qt's 'qreal QMarginsF::left() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#left
    """
    #  qreal QMarginsF::left() const
    return self.uglySide.call('ritual_ZNK9QMarginsF4leftEv')

  def top(self) -> float:
    """
    Calls Qt's 'qreal QMarginsF::top() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#top
    """
    #  qreal QMarginsF::top() const
    return self.uglySide.call('ritual_ZNK9QMarginsF3topEv')

  def right(self) -> float:
    """
    Calls Qt's 'qreal QMarginsF::right() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#right
    """
    #  qreal QMarginsF::right() const
    return self.uglySide.call('ritual_ZNK9QMarginsF5rightEv')

  def bottom(self) -> float:
    """
    Calls Qt's 'qreal QMarginsF::bottom() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#bottom
    """
    #  qreal QMarginsF::bottom() const
    return self.uglySide.call('ritual_ZNK9QMarginsF6bottomEv')

  def toMargins(self) -> QMargins:
    """
    Calls Qt's 'QMargins QMarginsF::toMargins() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#toMargins

    Returns
    -------

    QMargins
      A new cute QMargins around the copy Qt gave back. Python owns it.
    """
    #  QMargins QMarginsF::toMargins() const
    address = self.uglySide.call('ritual_ZNK9QMarginsF9toMarginsEv')
    from . import QMargins
    return QMargins._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float)
  def setLeft(self, aleft: float) -> None:
    """
    Calls Qt's 'void QMarginsF::setLeft(qreal aleft)'.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#setLeft

    Parameters
    ----------

    aleft : float
      Passed on as it is.
    """
    #  void QMarginsF::setLeft(qreal aleft)
    self.uglySide.call('ritual_ZN9QMarginsF7setLeftEd', aleft)

  @overload(float)
  def setTop(self, atop: float) -> None:
    """
    Calls Qt's 'void QMarginsF::setTop(qreal atop)'.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#setTop

    Parameters
    ----------

    atop : float
      Passed on as it is.
    """
    #  void QMarginsF::setTop(qreal atop)
    self.uglySide.call('ritual_ZN9QMarginsF6setTopEd', atop)

  @overload(float)
  def setRight(self, aright: float) -> None:
    """
    Calls Qt's 'void QMarginsF::setRight(qreal aright)'.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#setRight

    Parameters
    ----------

    aright : float
      Passed on as it is.
    """
    #  void QMarginsF::setRight(qreal aright)
    self.uglySide.call('ritual_ZN9QMarginsF8setRightEd', aright)

  @overload(float)
  def setBottom(self, abottom: float) -> None:
    """
    Calls Qt's 'void QMarginsF::setBottom(qreal abottom)'.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#setBottom

    Parameters
    ----------

    abottom : float
      Passed on as it is.
    """
    #  void QMarginsF::setBottom(qreal abottom)
    self.uglySide.call('ritual_ZN9QMarginsF9setBottomEd', abottom)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMarginsF:
    """
    Gives a new QMarginsF made by Qt's copy constructor: a C++ QMarginsF of
    its own, which Python owns, holding what this one holds.
    """
    return QMarginsF(self)

  def __deepcopy__(self, memo: dict) -> QMarginsF:
    """As '__copy__': C++ copies a QMarginsF whole."""
    return QMarginsF(self)

  @overload(THIS)
  def __iadd__(self, margins: QMarginsF) -> QMarginsF:
    """
    Calls Qt's 'QMarginsF &QMarginsF::operator+=(const QMarginsF &margins)'.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#operator+=

    Parameters
    ----------

    margins : QMarginsF
      Passed on as a value: Qt reads the C++ QMarginsF, which stays Python's
      own.
    """
    #  QMarginsF &QMarginsF::operator+=(const QMarginsF &margins)
    self.uglySide.call('ritual_ZN9QMarginsFpLERKS_', self._valueOf(margins))
    return self

  @overload(float)
  def __iadd__(self, addend: float) -> QMarginsF:
    """
    Calls Qt's 'QMarginsF &QMarginsF::operator+=(qreal addend)'.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#operator+=

    Parameters
    ----------

    addend : float
      Passed on as it is.
    """
    #  QMarginsF &QMarginsF::operator+=(qreal addend)
    self.uglySide.call('ritual_ZN9QMarginsFpLEd', addend)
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
  def __isub__(self, margins: QMarginsF) -> QMarginsF:
    """
    Calls Qt's 'QMarginsF &QMarginsF::operator-=(const QMarginsF &margins)'.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#operator-=

    Parameters
    ----------

    margins : QMarginsF
      Passed on as a value: Qt reads the C++ QMarginsF, which stays Python's
      own.
    """
    #  QMarginsF &QMarginsF::operator-=(const QMarginsF &margins)
    self.uglySide.call('ritual_ZN9QMarginsFmIERKS_', self._valueOf(margins))
    return self

  @overload(float)
  def __isub__(self, subtrahend: float) -> QMarginsF:
    """
    Calls Qt's 'QMarginsF &QMarginsF::operator-=(qreal subtrahend)'.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#operator-=

    Parameters
    ----------

    subtrahend : float
      Passed on as it is.
    """
    #  QMarginsF &QMarginsF::operator-=(qreal subtrahend)
    self.uglySide.call('ritual_ZN9QMarginsFmIEd', subtrahend)
    return self

  @overload.fallback
  def __isub__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(float)
  def __imul__(self, factor: float) -> QMarginsF:
    """
    Calls Qt's 'QMarginsF &QMarginsF::operator*=(qreal factor)'.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#operator*=

    Parameters
    ----------

    factor : float
      Passed on as it is.
    """
    #  QMarginsF &QMarginsF::operator*=(qreal factor)
    self.uglySide.call('ritual_ZN9QMarginsFmLEd', factor)
    return self

  @overload.fallback
  def __imul__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(float)
  def __itruediv__(self, divisor: float) -> QMarginsF:
    """
    Calls Qt's 'QMarginsF &QMarginsF::operator/=(qreal divisor)'.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#operator/=

    Parameters
    ----------

    divisor : float
      Passed on as it is.
    """
    #  QMarginsF &QMarginsF::operator/=(qreal divisor)
    self.uglySide.call('ritual_ZN9QMarginsFdVEd', divisor)
    return self

  @overload.fallback
  def __itruediv__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  @overload(float)
  def __add__(self, other: Union[QMarginsF, float]) -> QMarginsF:
    """
    Gives what Qt's 'QMarginsF operator+(const QMarginsF &lhs, const
    QMarginsF &rhs)' and its form with a number, 'qreal rhs', give: a copy of
    these margins with '+=' of the other. Written by hand on 2026-12-22, on
    no ritual of its own. A QMargins is made a QMarginsF first, as in C++.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#operator-2b

    Parameters
    ----------

    other : Union[QMarginsF, float]
      What is added, side by side, or to each of the four sides.

    Returns
    -------

    QMarginsF
      New margins. Python owns them, and neither side is changed.
    """
    made = QMarginsF(self)
    made += other
    return made

  @overload.fallback
  def __add__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(float)
  @overload(QMargins)
  def __radd__(self, other: Union[QMargins, float]) -> QMarginsF:
    """
    Gives what Qt's 'QMarginsF operator+(qreal lhs, const QMarginsF &rhs)'
    gives, and the sum with a QMargins on the left, which C++ makes a
    QMarginsF of; see '__add__'.

    Parameters
    ----------

    other : Union[QMargins, float]
      What stands on the left.
    """
    return self + other

  @overload.fallback
  def __radd__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  @overload(float)
  def __sub__(self, other: Union[QMarginsF, float]) -> QMarginsF:
    """
    Gives what Qt's 'QMarginsF operator-(const QMarginsF &lhs, const
    QMarginsF &rhs)' and its form with a number, 'qreal rhs', give: a copy of
    these margins with '-=' of the other. Written by hand on 2026-12-22, on
    no ritual of its own. A QMargins is made a QMarginsF first, as in C++.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#operator-

    Parameters
    ----------

    other : Union[QMarginsF, float]
      What is taken away, side by side, or from each of the four sides.

    Returns
    -------

    QMarginsF
      New margins. Python owns them, and neither side is changed.
    """
    made = QMarginsF(self)
    made -= other
    return made

  @overload.fallback
  def __sub__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QMargins)
  def __rsub__(self, other: QMargins) -> QMarginsF:
    """
    Gives the difference with a QMargins on the left, which C++ makes a
    QMarginsF of; see '__sub__'.

    Parameters
    ----------

    other : QMargins
      What stands on the left.
    """
    return QMarginsF(other) - self

  @overload.fallback
  def __rsub__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(float)
  def __mul__(self, factor: float) -> QMarginsF:
    """
    Gives what Qt's 'QMarginsF operator*(const QMarginsF &lhs, qreal rhs)'
    gives: a copy of these margins with '*=' of the number. Written by hand
    on 2026-12-22, on no ritual of its own.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#operator-2a

    Parameters
    ----------

    factor : float
      What each of the four sides is multiplied by.

    Returns
    -------

    QMarginsF
      New margins. Python owns them, and these are not changed.
    """
    made = QMarginsF(self)
    made *= factor
    return made

  @overload.fallback
  def __mul__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(float)
  def __rmul__(self, factor: float) -> QMarginsF:
    """
    Gives what Qt's 'QMarginsF operator*(qreal lhs, const QMarginsF &rhs)'
    gives; see '__mul__'.

    Parameters
    ----------

    factor : float
      What stands on the left.
    """
    return self * factor

  @overload.fallback
  def __rmul__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(float)
  def __truediv__(self, divisor: float) -> QMarginsF:
    """
    Gives what Qt's 'QMarginsF operator/(const QMarginsF &lhs, qreal
    divisor)' gives: a copy of these margins with '/=' of the number. Written
    by hand on 2026-12-22, on no ritual of its own.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#operator-2f

    Parameters
    ----------

    divisor : float
      What each of the four sides is divided by.

    Returns
    -------

    QMarginsF
      New margins. Python owns them, and these are not changed.
    """
    made = QMarginsF(self)
    made /= divisor
    return made

  @overload.fallback
  def __truediv__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  @overload(QMargins)
  def __or__(self, other: Union[QMarginsF, QMargins]) -> QMarginsF:
    """
    Gives what Qt's 'QMarginsF operator|(const QMarginsF &m1, const QMarginsF
    &m2)' gives, the larger of both on each of the four sides. Written by
    hand on 2026-12-22, on no ritual of its own.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#operator-7c

    Parameters
    ----------

    other : Union[QMarginsF, QMargins]
      The other margins.

    Returns
    -------

    QMarginsF
      New margins. Python owns them, and neither side is changed.
    """
    return QMarginsF(
        max(self.left(), other.left()), max(self.top(), other.top()),
        max(self.right(), other.right()),
        max(self.bottom(), other.bottom()))

  @overload.fallback
  def __or__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QMargins)
  def __ror__(self, other: QMargins) -> QMarginsF:
    """
    Gives the larger sides with a QMargins on the left, which C++ makes a
    QMarginsF of; see '__or__'.

    Parameters
    ----------

    other : QMargins
      What stands on the left.
    """
    return self | other

  @overload.fallback
  def __ror__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  def __pos__(self) -> QMarginsF:
    """
    Gives what Qt's 'QMarginsF operator+(const QMarginsF &margins)' gives, a
    copy of these margins. Written by hand on 2026-12-22, on no ritual of its
    own.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#operator-2b
    """
    return QMarginsF(self)

  def __neg__(self) -> QMarginsF:
    """
    Gives what Qt's 'QMarginsF operator-(const QMarginsF &margins)' gives,
    new margins with each of the four numbers of the other sign: '-margins'.
    Written by hand on 2026-12-22, on no ritual of its own.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#operator-
    """
    return QMarginsF(self) * -1

  @overload(THIS)
  def __eq__(self, rhs: QMarginsF) -> bool:
    """
    Calls Qt's 'bool operator==(const QMarginsF &lhs, const QMarginsF &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#operator==

    Parameters
    ----------

    rhs : QMarginsF
      Passed on as a value: Qt reads the C++ QMarginsF, which stays Python's
      own.
    """
    #  bool operator==(const QMarginsF &lhs, const QMarginsF &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK9QMarginsFS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QMargins)
  def __eq__(self, rhs: QMargins) -> bool:
    """
    Calls Qt's 'bool operator==(const QMarginsF &lhs, const QMargins &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#operator==

    Parameters
    ----------

    rhs : QMargins
      Passed on as a value: Qt reads the C++ QMargins, which stays Python's
      own.
    """
    #  bool operator==(const QMarginsF &lhs, const QMargins &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK9QMarginsFRK8QMargins',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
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
  def __ne__(self, rhs: QMarginsF) -> bool:
    """
    Calls Qt's 'bool operator!=(const QMarginsF &lhs, const QMarginsF &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#operator!=

    Parameters
    ----------

    rhs : QMarginsF
      Passed on as a value: Qt reads the C++ QMarginsF, which stays Python's
      own.
    """
    #  bool operator!=(const QMarginsF &lhs, const QMarginsF &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK9QMarginsFS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QMargins)
  def __ne__(self, rhs: QMargins) -> bool:
    """
    Calls Qt's 'bool operator!=(const QMarginsF &lhs, const QMargins &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#operator!=

    Parameters
    ----------

    rhs : QMargins
      Passed on as a value: Qt reads the C++ QMargins, which stays Python's
      own.
    """
    #  bool operator!=(const QMarginsF &lhs, const QMargins &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK9QMarginsFRK8QMargins',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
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
    Notes what was given, for Qt's 'QMarginsF::QMarginsF()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#QMarginsF
    """
    #  QMarginsF::QMarginsF()
    self._noteCreation(QMarginsF, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMarginsFC1Ev',
    ))

  @overload(float, float, float, float)
  def __init__(
      self,
      left: float,
      top: float,
      right: float,
      bottom: float,
  ) -> None:
    """
    Notes what was given, for Qt's 'QMarginsF::QMarginsF(qreal left, qreal
    top, qreal right, qreal bottom)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#QMarginsF

    Parameters
    ----------

    left : float
      Passed on as it is.

    top : float
      Passed on as it is.

    right : float
      Passed on as it is.

    bottom : float
      Passed on as it is.
    """
    #  QMarginsF::QMarginsF(qreal left, qreal top, qreal right, qreal bottom)
    self._noteCreation(QMarginsF, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMarginsFC1Edddd', left, top, right, bottom,
    ))

  @overload(QMargins)
  def __init__(self, margins: QMargins) -> None:
    """
    Calls Qt's 'QMarginsF::QMarginsF(const QMargins &margins)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#QMarginsF

    Parameters
    ----------

    margins : QMargins
      Passed on as a value: Qt reads the C++ QMargins, which stays Python's
      own.
    """
    #  QMarginsF::QMarginsF(const QMargins &margins)
    self._noteCreation(QMarginsF, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMarginsFC1ERK8QMargins',
        self._valueOf(margins),
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QMarginsF) -> None:
    """
    Calls Qt's 'QMarginsF::QMarginsF(const QMarginsF &other)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qmarginsf.html#QMarginsF

    Parameters
    ----------

    other : QMarginsF
      Passed on as a value: Qt reads the C++ QMarginsF, which stays Python's
      own.
    """
    #  QMarginsF::QMarginsF(const QMarginsF &other)
    self._noteCreation(QMarginsF, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMarginsFC1ERKS_', self._valueOf(other),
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
