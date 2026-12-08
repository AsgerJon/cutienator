"""
QVersionNumber binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qversionnumber.h, Qt 6.12.0. Changes made here are lost, save
#  'begin', 'end', 'cbegin', 'cend', 'constBegin', 'constEnd', 'crbegin',
#  'crend', 'rbegin', 'rend', '__iter__', '__reversed__', written by hand
#  on 2026-12-05 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QList, QMap
#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Iterator, Never, Optional, Tuple


class QVersionNumber(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QVersionNumber: a plain Python object standing in
  front of one C++ QVersionNumber.

  C++ hands a QVersionNumber around as a copy, so every C++ QVersionNumber
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QVersionNumber that has a ritual and that Python can
  call so far, 26 names in all: 'isNull', 'isNormalized', 'majorVersion',
  'minorVersion', 'microVersion', 'normalized', 'segments', 'segmentAt',
  'segmentCount', 'begin', 'end', 'cbegin', 'cend', 'constBegin',
  'constEnd', 'isPrefixOf', 'compare', 'commonPrefix', 'toString',
  'fromString', '__eq__', '__ne__', '__lt__', '__gt__', '__le__', '__ge__'.
  It can be made from Python, in 5 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVersionNumber::QVersionNumber(std::initializer_list<int> args)':
    takes a type Python has no way to hand over yet.
  - Qt's 'QVersionNumber::QVersionNumber(QSpan<const int> args)': takes a
    type Python has no way to hand over yet.
  - Qt's 'const_reverse_iterator QVersionNumber::rbegin() const': gives
    'QVersionNumber::const_reverse_iterator', a C++
    'std::reverse_iterator', which has no cute class: Python goes
    through it backwards with reversed(x).
  - Qt's 'const_reverse_iterator QVersionNumber::rend() const': gives
    'QVersionNumber::const_reverse_iterator', a C++
    'std::reverse_iterator', which has no cute class: Python goes
    through it backwards with reversed(x).
  - Qt's 'const_reverse_iterator QVersionNumber::crbegin() const': gives
    'QVersionNumber::const_reverse_iterator', a C++
    'std::reverse_iterator', which has no cute class: Python goes
    through it backwards with reversed(x).
  - Qt's 'const_reverse_iterator QVersionNumber::crend() const': gives
    'QVersionNumber::const_reverse_iterator', a C++
    'std::reverse_iterator', which has no cute class: Python goes
    through it backwards with reversed(x).
  - Qt's 'QDataStream &operator>>(QDataStream &in, QVersionNumber &version)':
    an operator between other classes, written inside this one.
  - Qt's 'QVersionNumber::~QVersionNumber()': the destructor: Python removes
    its C++ QVersionNumber by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 42 functions Qt declares: 3 a template.

  What to expect
  --------------

  - The C++ QVersionNumber is created at the first use, not by
    'QVersionNumber(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QVersionNumber back gives a copy the ritual made for
    Python, in a new cute QVersionNumber.
  - Each name of Qt's QVersionNumber that has no cute function yet,
    'crbegin', 'crend', 'rbegin', 'rend', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(THIS, THIS)
  def compare(v1: QVersionNumber, v2: QVersionNumber) -> int:
    """
    Calls Qt's 'int QVersionNumber::compare(const QVersionNumber &v1, const
    QVersionNumber &v2)'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#compare

    Parameters
    ----------

    v1 : QVersionNumber
      Passed on as a value: Qt reads the C++ QVersionNumber, which stays
      Python's own.

    v2 : QVersionNumber
      Passed on as a value: Qt reads the C++ QVersionNumber, which stays
      Python's own.
    """
    #  int QVersionNumber::compare(const QVersionNumber &v1, const
    #      QVersionNumber &v2)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN14QVersionNumber7compareERKS_S1_',
        CuteMixin._valueOf(v1), CuteMixin._valueOf(v2),
    )

  @staticmethod
  @overload(THIS, THIS)
  def commonPrefix(v1: QVersionNumber, v2: QVersionNumber) -> QVersionNumber:
    """
    Calls Qt's 'QVersionNumber QVersionNumber::commonPrefix(const
    QVersionNumber &v1, const QVersionNumber &v2)'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#commonPrefix

    Parameters
    ----------

    v1 : QVersionNumber
      Passed on as a value: Qt reads the C++ QVersionNumber, which stays
      Python's own.

    v2 : QVersionNumber
      Passed on as a value: Qt reads the C++ QVersionNumber, which stays
      Python's own.

    Returns
    -------

    QVersionNumber
      A new cute QVersionNumber around the copy Qt gave back. Python owns it.
    """
    #  QVersionNumber QVersionNumber::commonPrefix(const QVersionNumber &v1,
    #      const QVersionNumber &v2)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN14QVersionNumber12commonPrefixERKS_S1_',
        CuteMixin._valueOf(v1), CuteMixin._valueOf(v2),
    )
    return QVersionNumber._cuteOwning(address)

  @staticmethod
  @overload(str)
  def fromString(string: str) -> Tuple[QVersionNumber, int]:
    """
    Calls Qt's 'QVersionNumber QVersionNumber::fromString(QAnyStringView
    string, qsizetype *suffixIndex)'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#fromString

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Tuple[QVersionNumber, int]
      A new cute QVersionNumber around the copy Qt gave back. Python owns it.
      Then what Qt left in 'suffixIndex'.
    """
    #  QVersionNumber QVersionNumber::fromString(QAnyStringView string,
    #      qsizetype *suffixIndex)
    suffixIndex = ctypes.c_longlong()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN14QVersionNumber10fromStringE14QAnyStringViewPx',
        string, ctypes.addressof(suffixIndex),
    )
    given = QVersionNumber._cuteOwning(address)
    return given, suffixIndex.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVersionNumber'

  #  Qt's '~QVersionNumber()'. Naming it makes this a value class: Python
  #  owns every C++ QVersionNumber behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QVersionNumberD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QVersionNumber::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#isNull
    """
    #  bool QVersionNumber::isNull() const
    return self.uglySide.call('ritual_ZNK14QVersionNumber6isNullEv')

  def isNormalized(self) -> bool:
    """
    Calls Qt's 'bool QVersionNumber::isNormalized() const'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#isNormalized
    """
    #  bool QVersionNumber::isNormalized() const
    return self.uglySide.call('ritual_ZNK14QVersionNumber12isNormalizedEv')

  def majorVersion(self) -> int:
    """
    Calls Qt's 'int QVersionNumber::majorVersion() const'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#majorVersion
    """
    #  int QVersionNumber::majorVersion() const
    return self.uglySide.call('ritual_ZNK14QVersionNumber12majorVersionEv')

  def minorVersion(self) -> int:
    """
    Calls Qt's 'int QVersionNumber::minorVersion() const'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#minorVersion
    """
    #  int QVersionNumber::minorVersion() const
    return self.uglySide.call('ritual_ZNK14QVersionNumber12minorVersionEv')

  def microVersion(self) -> int:
    """
    Calls Qt's 'int QVersionNumber::microVersion() const'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#microVersion
    """
    #  int QVersionNumber::microVersion() const
    return self.uglySide.call('ritual_ZNK14QVersionNumber12microVersionEv')

  def normalized(self) -> QVersionNumber:
    """
    Calls Qt's 'QVersionNumber QVersionNumber::normalized() const'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#normalized

    Returns
    -------

    QVersionNumber
      A new cute QVersionNumber around the copy Qt gave back. Python owns it.
    """
    #  QVersionNumber QVersionNumber::normalized() const
    address = self.uglySide.call('ritual_ZNK14QVersionNumber10normalizedEv')
    return QVersionNumber._cuteOwning(address)

  def segments(self) -> QList[int]:
    """
    Calls Qt's 'QList<int> QVersionNumber::segments() const'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#segments

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> QVersionNumber::segments() const
    address = self.uglySide.call('ritual_ZNK14QVersionNumber8segmentsEv')
    return QList[int]._cuteOwning(address)

  @overload(int)
  def segmentAt(self, index: int) -> int:
    """
    Calls Qt's 'int QVersionNumber::segmentAt(qsizetype index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#segmentAt

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QVersionNumber::segmentAt(qsizetype index) const
    return self.uglySide.call(
        'ritual_ZNK14QVersionNumber9segmentAtEx', index,
    )

  def segmentCount(self) -> int:
    """
    Calls Qt's 'qsizetype QVersionNumber::segmentCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#segmentCount
    """
    #  qsizetype QVersionNumber::segmentCount() const
    return self.uglySide.call('ritual_ZNK14QVersionNumber12segmentCountEv')

  @overload(THIS)
  def isPrefixOf(self, other: QVersionNumber) -> bool:
    """
    Calls Qt's 'bool QVersionNumber::isPrefixOf(const QVersionNumber &other)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#isPrefixOf

    Parameters
    ----------

    other : QVersionNumber
      Passed on as a value: Qt reads the C++ QVersionNumber, which stays
      Python's own.
    """
    #  bool QVersionNumber::isPrefixOf(const QVersionNumber &other) const
    return self.uglySide.call(
        'ritual_ZNK14QVersionNumber10isPrefixOfERKS_', self._valueOf(other),
    )

  def toString(self) -> str:
    """
    Calls Qt's 'QString QVersionNumber::toString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#toString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QVersionNumber::toString() const
    return self.uglySide.call('ritual_ZNK14QVersionNumber8toStringEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QVersionNumber:
    """
    Gives a new QVersionNumber made by Qt's copy constructor: a C++
    QVersionNumber of its own, which Python owns, holding what this one
    holds.
    """
    return QVersionNumber(self)

  def __deepcopy__(self, memo: dict) -> QVersionNumber:
    """As '__copy__': C++ copies a QVersionNumber whole."""
    return QVersionNumber(self)

  def __iter__(self) -> Iterator[int]:
    """
    Gives each segment in turn, as 'segmentAt' gives it, from the first up
    to the count 'segmentCount' gives. Qt goes through them by 'begin()' and
    'end()': this does the same in Python.
    """
    for index in range(self.segmentCount()):
      yield self.segmentAt(index)

  def __reversed__(self) -> Iterator[int]:
    """
    Gives each segment in turn, as 'segmentAt' gives it, from the last down
    to the first. Qt goes through them backwards by 'rbegin()' and 'rend()',
    whose iterators have no cute class: this stands in for them.
    """
    for index in range(self.segmentCount() - 1, -1, -1):
      yield self.segmentAt(index)

  @overload(THIS)
  def __eq__(self, rhs: QVersionNumber) -> bool:
    """
    Calls Qt's 'bool operator==(const QVersionNumber &lhs, const
    QVersionNumber &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#operator==

    Parameters
    ----------

    rhs : QVersionNumber
      Passed on as a value: Qt reads the C++ QVersionNumber, which stays
      Python's own.
    """
    #  bool operator==(const QVersionNumber &lhs, const QVersionNumber &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK14QVersionNumberS1_',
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
  def __ne__(self, rhs: QVersionNumber) -> bool:
    """
    Calls Qt's 'bool operator!=(const QVersionNumber &lhs, const
    QVersionNumber &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#operator!=

    Parameters
    ----------

    rhs : QVersionNumber
      Passed on as a value: Qt reads the C++ QVersionNumber, which stays
      Python's own.
    """
    #  bool operator!=(const QVersionNumber &lhs, const QVersionNumber &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK14QVersionNumberS1_',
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
  def __lt__(self, rhs: QVersionNumber) -> bool:
    """
    Calls Qt's 'bool operator<(const QVersionNumber &lhs, const
    QVersionNumber &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#operator<

    Parameters
    ----------

    rhs : QVersionNumber
      Passed on as a value: Qt reads the C++ QVersionNumber, which stays
      Python's own.
    """
    #  bool operator<(const QVersionNumber &lhs, const QVersionNumber &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK14QVersionNumberS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __gt__(self, rhs: QVersionNumber) -> bool:
    """
    Calls Qt's 'bool operator>(const QVersionNumber &lhs, const
    QVersionNumber &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#operator>

    Parameters
    ----------

    rhs : QVersionNumber
      Passed on as a value: Qt reads the C++ QVersionNumber, which stays
      Python's own.
    """
    #  bool operator>(const QVersionNumber &lhs, const QVersionNumber &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK14QVersionNumberS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __gt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __le__(self, rhs: QVersionNumber) -> bool:
    """
    Calls Qt's 'bool operator<=(const QVersionNumber &lhs, const
    QVersionNumber &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#operator<=

    Parameters
    ----------

    rhs : QVersionNumber
      Passed on as a value: Qt reads the C++ QVersionNumber, which stays
      Python's own.
    """
    #  bool operator<=(const QVersionNumber &lhs, const QVersionNumber &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK14QVersionNumberS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __le__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ge__(self, rhs: QVersionNumber) -> bool:
    """
    Calls Qt's 'bool operator>=(const QVersionNumber &lhs, const
    QVersionNumber &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#operator>=

    Parameters
    ----------

    rhs : QVersionNumber
      Passed on as a value: Qt reads the C++ QVersionNumber, which stays
      Python's own.
    """
    #  bool operator>=(const QVersionNumber &lhs, const QVersionNumber &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK14QVersionNumberS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ge__(self, *args: object) -> object:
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
    Notes what was given, for Qt's 'QVersionNumber::QVersionNumber()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#QVersionNumber
    """
    #  QVersionNumber::QVersionNumber()
    self._noteCreation(QVersionNumber, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QVersionNumberC1Ev',
    ))

  @overload(int)
  def __init__(self, maj: int) -> None:
    """
    Notes what was given, for Qt's 'QVersionNumber::QVersionNumber(int maj)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#QVersionNumber

    Parameters
    ----------

    maj : int
      Passed on as it is.
    """
    #  QVersionNumber::QVersionNumber(int maj)
    self._noteCreation(QVersionNumber, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QVersionNumberC1Ei', maj,
    ))

  @overload(int, int)
  def __init__(self, maj: int, min: int) -> None:
    """
    Notes what was given, for Qt's 'QVersionNumber::QVersionNumber(int maj,
    int min)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#QVersionNumber

    Parameters
    ----------

    maj : int
      Passed on as it is.

    min : int
      Passed on as it is.
    """
    #  QVersionNumber::QVersionNumber(int maj, int min)
    self._noteCreation(QVersionNumber, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QVersionNumberC1Eii', maj, min,
    ))

  @overload(int, int, int)
  def __init__(self, maj: int, min: int, mic: int) -> None:
    """
    Notes what was given, for Qt's 'QVersionNumber::QVersionNumber(int maj,
    int min, int mic)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#QVersionNumber

    Parameters
    ----------

    maj : int
      Passed on as it is.

    min : int
      Passed on as it is.

    mic : int
      Passed on as it is.
    """
    #  QVersionNumber::QVersionNumber(int maj, int min, int mic)
    self._noteCreation(QVersionNumber, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QVersionNumberC1Eiii', maj, min, mic,
    ))

  @overload(THIS)
  def __init__(self, other: QVersionNumber) -> None:
    """
    Notes what was given, for Qt's 'QVersionNumber::QVersionNumber(const
    QVersionNumber &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#QVersionNumber

    Parameters
    ----------

    other : QVersionNumber
      Passed on as a value: Qt reads the C++ QVersionNumber, which stays
      Python's own.
    """
    #  QVersionNumber::QVersionNumber(const QVersionNumber &other)
    self._noteCreation(QVersionNumber, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QVersionNumberC1ERKS_', self._valueOf(other),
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

  def begin(self) -> It:
    """
    Calls Qt's 'const_iterator QVersionNumber::begin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#begin

    Returns
    -------

    It
      A new cute QVersionNumber::It around the copy Qt gave back. Python
      owns it.
    """
    #  const_iterator QVersionNumber::begin() const
    address = self.uglySide.call('ritual_ZNK14QVersionNumber5beginEv')
    return QVersionNumber.It._cuteOwning(address)

  def cbegin(self) -> It:
    """
    Calls Qt's 'const_iterator QVersionNumber::cbegin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#cbegin

    Returns
    -------

    It
      A new cute QVersionNumber::It around the copy Qt gave back. Python
      owns it.
    """
    #  const_iterator QVersionNumber::cbegin() const
    address = self.uglySide.call('ritual_ZNK14QVersionNumber6cbeginEv')
    return QVersionNumber.It._cuteOwning(address)

  def cend(self) -> It:
    """
    Calls Qt's 'const_iterator QVersionNumber::cend() const'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#cend

    Returns
    -------

    It
      A new cute QVersionNumber::It around the copy Qt gave back. Python
      owns it.
    """
    #  const_iterator QVersionNumber::cend() const
    address = self.uglySide.call('ritual_ZNK14QVersionNumber4cendEv')
    return QVersionNumber.It._cuteOwning(address)

  def constBegin(self) -> It:
    """
    Calls Qt's 'const_iterator QVersionNumber::constBegin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#constBegin

    Returns
    -------

    It
      A new cute QVersionNumber::It around the copy Qt gave back. Python
      owns it.
    """
    #  const_iterator QVersionNumber::constBegin() const
    address = self.uglySide.call('ritual_ZNK14QVersionNumber10constBeginEv')
    return QVersionNumber.It._cuteOwning(address)

  def constEnd(self) -> It:
    """
    Calls Qt's 'const_iterator QVersionNumber::constEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#constEnd

    Returns
    -------

    It
      A new cute QVersionNumber::It around the copy Qt gave back. Python
      owns it.
    """
    #  const_iterator QVersionNumber::constEnd() const
    address = self.uglySide.call('ritual_ZNK14QVersionNumber8constEndEv')
    return QVersionNumber.It._cuteOwning(address)

  @staticmethod
  def crbegin(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QVersionNumber::crbegin() const': gives
    'QVersionNumber::const_reverse_iterator', a C++
    'std::reverse_iterator', which has no cute class: Python goes
    through it backwards with reversed(x).
    """
    raise NotImplementedError(
        "'QVersionNumber.crbegin' has no cute function. Qt's "
        "'const_reverse_iterator QVersionNumber::crbegin() const': "
        "gives 'QVersionNumber::const_reverse_iterator', a C++ "
        "'std::reverse_iterator', which has no cute class: Python "
        "goes through it backwards with reversed(x).")

  @staticmethod
  def crend(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QVersionNumber::crend() const': gives
    'QVersionNumber::const_reverse_iterator', a C++
    'std::reverse_iterator', which has no cute class: Python goes
    through it backwards with reversed(x).
    """
    raise NotImplementedError(
        "'QVersionNumber.crend' has no cute function. Qt's "
        "'const_reverse_iterator QVersionNumber::crend() const': "
        "gives 'QVersionNumber::const_reverse_iterator', a C++ "
        "'std::reverse_iterator', which has no cute class: Python "
        "goes through it backwards with reversed(x).")

  def end(self) -> It:
    """
    Calls Qt's 'const_iterator QVersionNumber::end() const'.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#end

    Returns
    -------

    It
      A new cute QVersionNumber::It around the copy Qt gave back. Python
      owns it.
    """
    #  const_iterator QVersionNumber::end() const
    address = self.uglySide.call('ritual_ZNK14QVersionNumber3endEv')
    return QVersionNumber.It._cuteOwning(address)

  @staticmethod
  def rbegin(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QVersionNumber::rbegin() const': gives
    'QVersionNumber::const_reverse_iterator', a C++
    'std::reverse_iterator', which has no cute class: Python goes
    through it backwards with reversed(x).
    """
    raise NotImplementedError(
        "'QVersionNumber.rbegin' has no cute function. Qt's "
        "'const_reverse_iterator QVersionNumber::rbegin() const': "
        "gives 'QVersionNumber::const_reverse_iterator', a C++ "
        "'std::reverse_iterator', which has no cute class: Python "
        "goes through it backwards with reversed(x).")

  @staticmethod
  def rend(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QVersionNumber::rend() const': gives
    'QVersionNumber::const_reverse_iterator', a C++
    'std::reverse_iterator', which has no cute class: Python goes
    through it backwards with reversed(x).
    """
    raise NotImplementedError(
        "'QVersionNumber.rend' has no cute function. Qt's "
        "'const_reverse_iterator QVersionNumber::rend() const': "
        "gives 'QVersionNumber::const_reverse_iterator', a C++ "
        "'std::reverse_iterator', which has no cute class: Python "
        "goes through it backwards with reversed(x).")


#  Qt's 'QList<QVersionNumber>': the list of QVersionNumber, which
#  'QList[QVersionNumber]' gives. It is made here, so that there is one as
#  soon as there can be a QVersionNumber.
QList.createSpecialization(
    QVersionNumber, 'value',
    make='ritual_list_make_QVersionNumber',
    add='ritual_list_add_QVersionNumber',
    size='ritual_list_size_QVersionNumber',
    at='ritual_list_at_QVersionNumber',
    drop='ritual_list_drop_QVersionNumber',
)


#  Qt's 'QMap<QString, QVersionNumber>', which 'QMap[str, QVersionNumber]'
#  gives. It is completed here, in the file of the class whose rituals it
#  has.
QMap.createSpecialization(
    str, QVersionNumber, 'value',
    make='ritual_map_make_QMap_QString_QVersionNumber',
    put='ritual_map_put_QMap_QString_QVersionNumber',
    size='ritual_map_size_QMap_QString_QVersionNumber',
    key='ritual_map_key_QMap_QString_QVersionNumber',
    value='ritual_map_value_QMap_QString_QVersionNumber',
    has='ritual_map_has_QMap_QString_QVersionNumber',
    get='ritual_map_get_QMap_QString_QVersionNumber',
    drop='ritual_map_drop_QMap_QString_QVersionNumber',
)
