"""
QSizeF binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtCore/qsize.h,
#  Qt 6.12.0. Changes made here are lost, save 'rheight', 'rwidth', written
#  by hand on 2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from . import QMarginsF, QSize
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMarginsF = WAIT['QMarginsF']
  QSize = WAIT['QSize']


class QSizeF(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSizeF: a plain Python object standing in front of
  one C++ QSizeF.

  C++ hands a QSizeF around as a copy, so every C++ QSizeF behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSizeF that has a ritual and that Python can call so
  far, 29 names in all: 'isNull', 'isEmpty', 'isValid', 'width', 'height',
  'setWidth', 'setHeight', 'transpose', 'transposed', 'scale', 'scaled',
  'expandedTo', 'boundedTo', 'grownBy', 'shrunkBy', '__iadd__', '__isub__',
  '__imul__', '__itruediv__', '__eq__', '__ne__', '__add__', '__sub__',
  '__mul__', '__rmul__', '__truediv__', 'toSize', 'rheight', 'rwidth'. It
  can be made from Python, in 4 ways; see '__init__'. The data members of
  Qt's QSizeF that Python can read are attributes, 2 in all: 'wd', 'ht'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'bool operator==(const QSize &lhs, const QSizeF &rhs)': takes in
    Python what 'bool operator==(const QSizeF &lhs, const QSize &rhs)' takes.
  - Qt's 'bool operator!=(const QSize &lhs, const QSizeF &rhs)': takes in
    Python what 'bool operator!=(const QSizeF &lhs, const QSize &rhs)' takes.
  - Qt's 'QSizeF::~QSizeF()': the destructor: Python removes its C++ QSizeF
    by it, and has no other use for it.

  What has no ritual
  ------------------

  None of the 40 functions Qt declares: the 2 RitualGenerator leaves out, as
  they give a type that could not be passed, 'rheight' and 'rwidth', have
  rituals written by hand on 2026-11-25.

  What to expect
  --------------

  - The C++ QSizeF is created at the first use, not by 'QSizeF(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSizeF back gives a copy the ritual made for Python,
    in a new cute QSizeF.
  - Qt's functions giving a side by reference, 'rheight', 'rwidth', are
    written by hand: each gives a 'ctypes.c_double' standing at the side of
    the C++ QSizeF, whose 'value' reads and writes it in place, as
    's.rwidth().value += 0.5'. It holds the QSizeF, which lives as long as
    it is held.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSizeF'

  #  What C++ makes a QSizeF of, unasked, where a QSizeF is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QSizeF is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QSize',)

  #  Qt's '~QSizeF()'. Naming it makes this a value class: Python owns every
  #  C++ QSizeF behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QSizeFD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSizeF, each read and written by rituals of its
  #  own. A member that is a value of a class is read in place: what reading
  #  it gives stands for the member itself, so a change made through it
  #  changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  wd = Field()
  ht = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @wd.GET
  def _getWd(self) -> float:
    """
    Reads Qt's data member 'qreal QSizeF::wd'.
    """
    #  reads the data member qreal QSizeF::wd
    return self.uglySide.call('ritual_get_6QSizeF2wd')

  @ht.GET
  def _getHt(self) -> float:
    """
    Reads Qt's data member 'qreal QSizeF::ht'.
    """
    #  reads the data member qreal QSizeF::ht
    return self.uglySide.call('ritual_get_6QSizeF2ht')

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QSizeF::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#isNull
    """
    #  bool QSizeF::isNull() const
    return self.uglySide.call('ritual_ZNK6QSizeF6isNullEv')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QSizeF::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#isEmpty
    """
    #  bool QSizeF::isEmpty() const
    return self.uglySide.call('ritual_ZNK6QSizeF7isEmptyEv')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QSizeF::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#isValid
    """
    #  bool QSizeF::isValid() const
    return self.uglySide.call('ritual_ZNK6QSizeF7isValidEv')

  def width(self) -> float:
    """
    Calls Qt's 'qreal QSizeF::width() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#width
    """
    #  qreal QSizeF::width() const
    return self.uglySide.call('ritual_ZNK6QSizeF5widthEv')

  def height(self) -> float:
    """
    Calls Qt's 'qreal QSizeF::height() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#height
    """
    #  qreal QSizeF::height() const
    return self.uglySide.call('ritual_ZNK6QSizeF6heightEv')

  def transposed(self) -> QSizeF:
    """
    Calls Qt's 'QSizeF QSizeF::transposed() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#transposed

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QSizeF::transposed() const
    address = self.uglySide.call('ritual_ZNK6QSizeF10transposedEv')
    return QSizeF._cuteOwning(address)

  @overload(float, float, Qt.AspectRatioMode)
  def scaled(self, w: float, h: float, mode: Qt.AspectRatioMode) -> QSizeF:
    """
    Calls Qt's 'QSizeF QSizeF::scaled(qreal w, qreal h, Qt::AspectRatioMode
    mode) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#scaled

    Parameters
    ----------

    w : float
      Passed on as it is.

    h : float
      Passed on as it is.

    mode : Qt.AspectRatioMode
      Passed on as its number.

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QSizeF::scaled(qreal w, qreal h, Qt::AspectRatioMode mode)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK6QSizeF6scaledEddN2Qt15AspectRatioModeE',
        w, h, mode.value,
    )
    return QSizeF._cuteOwning(address)

  @overload(THIS, Qt.AspectRatioMode)
  def scaled(self, s: QSizeF, mode: Qt.AspectRatioMode) -> QSizeF:
    """
    Calls Qt's 'QSizeF QSizeF::scaled(const QSizeF &s, Qt::AspectRatioMode
    mode) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#scaled

    Parameters
    ----------

    s : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.

    mode : Qt.AspectRatioMode
      Passed on as its number.

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QSizeF::scaled(const QSizeF &s, Qt::AspectRatioMode mode) const
    address = self.uglySide.call(
        'ritual_ZNK6QSizeF6scaledERKS_N2Qt15AspectRatioModeE',
        self._valueOf(s), mode.value,
    )
    return QSizeF._cuteOwning(address)

  @overload(THIS)
  def expandedTo(self, a0: QSizeF) -> QSizeF:
    """
    Calls Qt's 'QSizeF QSizeF::expandedTo(const QSizeF &a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#expandedTo

    Parameters
    ----------

    a0 : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QSizeF::expandedTo(const QSizeF &a0) const
    address = self.uglySide.call(
        'ritual_ZNK6QSizeF10expandedToERKS_', self._valueOf(a0),
    )
    return QSizeF._cuteOwning(address)

  @overload(THIS)
  def boundedTo(self, a0: QSizeF) -> QSizeF:
    """
    Calls Qt's 'QSizeF QSizeF::boundedTo(const QSizeF &a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#boundedTo

    Parameters
    ----------

    a0 : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QSizeF::boundedTo(const QSizeF &a0) const
    address = self.uglySide.call(
        'ritual_ZNK6QSizeF9boundedToERKS_', self._valueOf(a0),
    )
    return QSizeF._cuteOwning(address)

  @overload(QMarginsF)
  def grownBy(self, m: QMarginsF) -> QSizeF:
    """
    Calls Qt's 'QSizeF QSizeF::grownBy(QMarginsF m) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#grownBy

    Parameters
    ----------

    m : QMarginsF
      Passed on as a value: Qt reads the C++ QMarginsF, which stays Python's
      own.

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QSizeF::grownBy(QMarginsF m) const
    address = self.uglySide.call(
        'ritual_ZNK6QSizeF7grownByE9QMarginsF', self._valueOf(m),
    )
    return QSizeF._cuteOwning(address)

  @overload(QMarginsF)
  def shrunkBy(self, m: QMarginsF) -> QSizeF:
    """
    Calls Qt's 'QSizeF QSizeF::shrunkBy(QMarginsF m) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#shrunkBy

    Parameters
    ----------

    m : QMarginsF
      Passed on as a value: Qt reads the C++ QMarginsF, which stays Python's
      own.

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QSizeF::shrunkBy(QMarginsF m) const
    address = self.uglySide.call(
        'ritual_ZNK6QSizeF8shrunkByE9QMarginsF', self._valueOf(m),
    )
    return QSizeF._cuteOwning(address)

  def toSize(self) -> QSize:
    """
    Calls Qt's 'QSize QSizeF::toSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#toSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QSizeF::toSize() const
    address = self.uglySide.call('ritual_ZNK6QSizeF6toSizeEv')
    from . import QSize
    return QSize._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @wd.SET
  def _setWd(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSizeF::wd'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('wd', value, int, float)
    #  writes the data member qreal QSizeF::wd
    self.uglySide.call('ritual_set_6QSizeF2wd', value)

  @ht.SET
  def _setHt(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSizeF::ht'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('ht', value, int, float)
    #  writes the data member qreal QSizeF::ht
    self.uglySide.call('ritual_set_6QSizeF2ht', value)

  @overload(float)
  def setWidth(self, w: float) -> None:
    """
    Calls Qt's 'void QSizeF::setWidth(qreal w)'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#setWidth

    Parameters
    ----------

    w : float
      Passed on as it is.
    """
    #  void QSizeF::setWidth(qreal w)
    self.uglySide.call('ritual_ZN6QSizeF8setWidthEd', w)

  @overload(float)
  def setHeight(self, h: float) -> None:
    """
    Calls Qt's 'void QSizeF::setHeight(qreal h)'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#setHeight

    Parameters
    ----------

    h : float
      Passed on as it is.
    """
    #  void QSizeF::setHeight(qreal h)
    self.uglySide.call('ritual_ZN6QSizeF9setHeightEd', h)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSizeF:
    """
    Gives a new QSizeF made by Qt's copy constructor: a C++ QSizeF of its
    own, which Python owns, holding what this one holds.
    """
    return QSizeF(self)

  def __deepcopy__(self, memo: dict) -> QSizeF:
    """As '__copy__': C++ copies a QSizeF whole."""
    return QSizeF(self)

  @overload(THIS)
  def __iadd__(self, a0: QSizeF) -> QSizeF:
    """
    Calls Qt's 'QSizeF &QSizeF::operator+=(const QSizeF &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#operator+=

    Parameters
    ----------

    a0 : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  QSizeF &QSizeF::operator+=(const QSizeF &a0)
    self.uglySide.call('ritual_ZN6QSizeFpLERKS_', self._valueOf(a0))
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
  def __isub__(self, a0: QSizeF) -> QSizeF:
    """
    Calls Qt's 'QSizeF &QSizeF::operator-=(const QSizeF &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#operator-=

    Parameters
    ----------

    a0 : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  QSizeF &QSizeF::operator-=(const QSizeF &a0)
    self.uglySide.call('ritual_ZN6QSizeFmIERKS_', self._valueOf(a0))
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
  def __imul__(self, c: float) -> QSizeF:
    """
    Calls Qt's 'QSizeF &QSizeF::operator*=(qreal c)'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#operator*=

    Parameters
    ----------

    c : float
      Passed on as it is.
    """
    #  QSizeF &QSizeF::operator*=(qreal c)
    self.uglySide.call('ritual_ZN6QSizeFmLEd', c)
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
  def __itruediv__(self, c: float) -> QSizeF:
    """
    Calls Qt's 'QSizeF &QSizeF::operator/=(qreal c)'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#operator/=

    Parameters
    ----------

    c : float
      Passed on as it is.
    """
    #  QSizeF &QSizeF::operator/=(qreal c)
    self.uglySide.call('ritual_ZN6QSizeFdVEd', c)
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
  def __eq__(self, rhs: QSizeF) -> bool:
    """
    Calls Qt's 'bool operator==(const QSizeF &lhs, const QSizeF &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#operator==

    Parameters
    ----------

    rhs : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  bool operator==(const QSizeF &lhs, const QSizeF &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK6QSizeFS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QSize)
  def __eq__(self, rhs: QSize) -> bool:
    """
    Calls Qt's 'bool operator==(const QSizeF &lhs, const QSize &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#operator==

    Parameters
    ----------

    rhs : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  bool operator==(const QSizeF &lhs, const QSize &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK6QSizeFRK5QSize',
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
  def __ne__(self, rhs: QSizeF) -> bool:
    """
    Calls Qt's 'bool operator!=(const QSizeF &lhs, const QSizeF &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#operator!=

    Parameters
    ----------

    rhs : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  bool operator!=(const QSizeF &lhs, const QSizeF &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK6QSizeFS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QSize)
  def __ne__(self, rhs: QSize) -> bool:
    """
    Calls Qt's 'bool operator!=(const QSizeF &lhs, const QSize &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#operator!=

    Parameters
    ----------

    rhs : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  bool operator!=(const QSizeF &lhs, const QSize &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK6QSizeFRK5QSize',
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

  @overload(THIS)
  def __add__(self, s2: QSizeF) -> QSizeF:
    """
    Calls Qt's 'QSizeF operator+(const QSizeF &s1, const QSizeF &s2)'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#operator+

    Parameters
    ----------

    s2 : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF operator+(const QSizeF &s1, const QSizeF &s2)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZplRK6QSizeFS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(s2),
    )
    return QSizeF._cuteOwning(address)

  @overload.fallback
  def __add__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __sub__(self, s2: QSizeF) -> QSizeF:
    """
    Calls Qt's 'QSizeF operator-(const QSizeF &s1, const QSizeF &s2)'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#operator-

    Parameters
    ----------

    s2 : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF operator-(const QSizeF &s1, const QSizeF &s2)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZmiRK6QSizeFS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(s2),
    )
    return QSizeF._cuteOwning(address)

  @overload.fallback
  def __sub__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(float)
  def __mul__(self, c: float) -> QSizeF:
    """
    Calls Qt's 'QSizeF operator*(const QSizeF &s, qreal c)'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#operator*

    Parameters
    ----------

    c : float
      Passed on as it is.

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF operator*(const QSizeF &s, qreal c)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZmlRK6QSizeFd', CuteMixin._valueOf(self), c,
    )
    return QSizeF._cuteOwning(address)

  @overload.fallback
  def __mul__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(float)
  def __rmul__(self, c: float) -> QSizeF:
    """
    Calls Qt's 'QSizeF operator*(qreal c, const QSizeF &s)'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#operator*

    Parameters
    ----------

    c : float
      Passed on as it is.

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF operator*(qreal c, const QSizeF &s)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZmldRK6QSizeF', c, CuteMixin._valueOf(self),
    )
    return QSizeF._cuteOwning(address)

  @overload.fallback
  def __rmul__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(float)
  def __truediv__(self, c: float) -> QSizeF:
    """
    Calls Qt's 'QSizeF operator/(const QSizeF &s, qreal c)'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#operator/

    Parameters
    ----------

    c : float
      Passed on as it is.

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF operator/(const QSizeF &s, qreal c)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZdvRK6QSizeFd', CuteMixin._valueOf(self), c,
    )
    return QSizeF._cuteOwning(address)

  @overload.fallback
  def __truediv__(self, *args: object) -> object:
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
    Notes what was given, for Qt's 'QSizeF::QSizeF()', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#QSizeF
    """
    #  QSizeF::QSizeF()
    self._noteCreation(QSizeF, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QSizeFC1Ev',
    ))

  @overload(QSize)
  def __init__(self, sz: QSize) -> None:
    """
    Notes what was given, for Qt's 'QSizeF::QSizeF(const QSize &sz)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#QSizeF

    Parameters
    ----------

    sz : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  QSizeF::QSizeF(const QSize &sz)
    self._noteCreation(QSizeF, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QSizeFC1ERK5QSize', self._valueOf(sz),
    ))

  @overload(float, float)
  def __init__(self, w: float, h: float) -> None:
    """
    Notes what was given, for Qt's 'QSizeF::QSizeF(qreal w, qreal h)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#QSizeF

    Parameters
    ----------

    w : float
      Passed on as it is.

    h : float
      Passed on as it is.
    """
    #  QSizeF::QSizeF(qreal w, qreal h)
    self._noteCreation(QSizeF, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QSizeFC1Edd', w, h,
    ))

  @overload(THIS)
  def __init__(self, other: QSizeF) -> None:
    """
    Notes what was given, for Qt's 'QSizeF::QSizeF(const QSizeF &other)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#QSizeF

    Parameters
    ----------

    other : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  QSizeF::QSizeF(const QSizeF &other)
    self._noteCreation(QSizeF, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QSizeFC1ERKS_', self._valueOf(other),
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

  def transpose(self) -> None:
    """
    Calls Qt's 'void QSizeF::transpose()'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#transpose
    """
    #  void QSizeF::transpose()
    self.uglySide.call('ritual_ZN6QSizeF9transposeEv')

  @overload(float, float, Qt.AspectRatioMode)
  def scale(self, w: float, h: float, mode: Qt.AspectRatioMode) -> None:
    """
    Calls Qt's 'void QSizeF::scale(qreal w, qreal h, Qt::AspectRatioMode
    mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#scale

    Parameters
    ----------

    w : float
      Passed on as it is.

    h : float
      Passed on as it is.

    mode : Qt.AspectRatioMode
      Passed on as its number.
    """
    #  void QSizeF::scale(qreal w, qreal h, Qt::AspectRatioMode mode)
    self.uglySide.call(
        'ritual_ZN6QSizeF5scaleEddN2Qt15AspectRatioModeE', w, h, mode.value,
    )

  @overload(THIS, Qt.AspectRatioMode)
  def scale(self, s: QSizeF, mode: Qt.AspectRatioMode) -> None:
    """
    Calls Qt's 'void QSizeF::scale(const QSizeF &s, Qt::AspectRatioMode
    mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#scale

    Parameters
    ----------

    s : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.

    mode : Qt.AspectRatioMode
      Passed on as its number.
    """
    #  void QSizeF::scale(const QSizeF &s, Qt::AspectRatioMode mode)
    self.uglySide.call(
        'ritual_ZN6QSizeF5scaleERKS_N2Qt15AspectRatioModeE',
        self._valueOf(s), mode.value,
    )

  def rheight(self) -> object:
    """
    Gives the height in place, as Qt's 'qreal &QSizeF::rheight()': a
    'ctypes.c_double' standing at the height of the C++ QSizeF, whose
    'value' reads and writes it, so that 's.rheight().value += 0.5' grows
    the size as 's.rheight() += 0.5' does in C++. Written by hand, on the
    ritual written by hand on 2026-11-25. Qt's 'qreal' is C's 'double'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#rheight

    How long it is good
    -------------------

    The number holds this QSizeF, whose C++ QSizeF lives as long as the
    number is held, and it is the height of this QSizeF itself, not a
    copy.

    Returns
    -------

    ctypes.c_double
      The height in place.
    """
    import ctypes
    #  qreal &QSizeF::rheight()
    address = self.uglySide.call('ritual_ZN6QSizeF7rheightEv')
    number = ctypes.c_double.from_address(address)
    number.__held_inside__ = self
    return number

  def rwidth(self) -> object:
    """
    Gives the width in place, as Qt's 'qreal &QSizeF::rwidth()': a
    'ctypes.c_double' standing at the width of the C++ QSizeF, whose
    'value' reads and writes it, so that 's.rwidth().value += 0.5' grows
    the size as 's.rwidth() += 0.5' does in C++. Written by hand, on the
    ritual written by hand on 2026-11-25. Qt's 'qreal' is C's 'double'.

    Qt's own words: https://doc.qt.io/qt-6/qsizef.html#rwidth

    How long it is good
    -------------------

    The number holds this QSizeF, whose C++ QSizeF lives as long as the
    number is held, and it is the width of this QSizeF itself, not a
    copy.

    Returns
    -------

    ctypes.c_double
      The width in place.
    """
    import ctypes
    #  qreal &QSizeF::rwidth()
    address = self.uglySide.call('ritual_ZN6QSizeF6rwidthEv')
    number = ctypes.c_double.from_address(address)
    number.__held_inside__ = self
    return number
