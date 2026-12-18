"""
QVersionNumber binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qversionnumber.h, Qt 6.12.0. Changes made here are lost, save
#  'begin', 'end', 'cbegin', 'cend', 'constBegin', 'constEnd', 'crbegin',
#  'crend', 'rbegin', 'rend', '__iter__', '__reversed__', written by hand on
#  2026-12-05 (all ten iterator ones again on 2026-12-12), and
#  'const_iterator', 'const_reverse_iterator', written by hand on 2026-12-12,
#  and '__init__', written by hand on 2026-12-17, and 'segmentAt', written by
#  hand on 2026-12-18, and kept by hand; see bin/dev_tooling/by_hand.txt.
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
  call so far, 30 names in all: 'isNull', 'isNormalized', 'majorVersion',
  'minorVersion', 'microVersion', 'normalized', 'segments', 'segmentAt',
  'segmentCount', 'begin', 'end', 'cbegin', 'cend', 'constBegin',
  'constEnd', 'isPrefixOf', 'compare', 'commonPrefix', 'toString',
  'fromString', '__eq__', '__ne__', '__lt__', '__gt__', '__le__', '__ge__',
  'rbegin', 'rend', 'crbegin', 'crend'. It can be made from Python, in 5
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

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
  - Qt's 'begin', 'end', 'cbegin', 'cend', 'constBegin' and 'constEnd' are
    written by hand: each gives a cute 'QVersionNumber.const_iterator', the
    class Qt writes as 'It' and names 'const_iterator' in its public part,
    with C++'s operators on rituals written by hand, as below. It holds the
    QVersionNumber.
  - Qt's 'rbegin', 'rend', 'crbegin' and 'crend' are written by hand: each
    gives a cute 'QVersionNumber.const_reverse_iterator', C++'s
    'std::reverse_iterator<QVersionNumber::const_iterator>', with C++'s
    operators on rituals written by hand: 'it[n]', 'it + n', 'it - other',
    'it += 1' as C++'s '++it', the comparisons, and 'for segment in it'.
    It holds the QVersionNumber.
  """

  class const_iterator(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QVersionNumber::const_iterator: a plain Python
    object standing in front of one, which stands at a segment of a
    QVersionNumber and goes from the first segment to the last. 'begin',
    'cbegin', 'constBegin', 'end', 'cend' and 'constEnd' give it. Qt writes
    the class as 'It' in a private part of QVersionNumber, and names it in
    its public part, 'using const_iterator = It;': Python names it by that
    public name only, as the rituals do. Written by hand on 2026-12-12, on
    rituals written by hand, each one public operator Qt writes on it; no
    class run writes it.

    A C++ QVersionNumber::const_iterator behind a cute one is Python's own,
    made for it by a ritual: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes. It holds the
    QVersionNumber that gave it, which so lives at least as long.

    What exists
    -----------

    - 'it[n]', C++'s 'it[n]': the segment 'n' steps on, towards the last;
      'it[0]' is C++'s '*it', the segment it stands at. An int, as
      'QVersionNumber.segmentAt' gives it.
    - 'it + n', 'n + it' and 'it - n': a new iterator 'n' steps on, or
      back; 'it += n' and 'it -= n' step this one, so C++'s '++it' is
      'it += 1' and '--it' is 'it -= 1'.
    - 'it - other': how many steps 'other' takes to stand where 'it'
      stands, so 'x.cend() - x.cbegin()' is the size.
    - 'it == other', 'it != other', 'it < other', 'it > other', 'it <=
      other' and 'it >= other', as C++ compares them: 'it < other' where
      'it' stands before 'other' on the way from the first segment to the
      last.
    - 'for segment in it': each segment from the one it stands at to the
      last, as C++'s 'for (; it != x.cend(); ++it)' reads them; the
      iterator itself stays where it stands.

    What to expect
    --------------

    - Python cannot make one: a function of the QVersionNumber gives it.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - As in C++, the iterator reads the QVersionNumber it came from, by
      the place of a segment: a change of that QVersionNumber leaves it
      reading what stands there then, and no step past the segments is
      checked. Walk it before changing the QVersionNumber.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QVersionNumber::const_iterator'

    #  The ritual removing a C++ QVersionNumber::const_iterator a ritual
    #  made for Python. Naming it makes Python own every one behind a cute
    #  one.
    __delete_ritual__ = (
        'ritual_drop_QVersionNumber__QVersionNumber_const_iterator')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(int)
    def __getitem__(self, n: int) -> int:
      """
      Calls Qt's 'reference QVersionNumber::const_iterator::operator[](
      difference_type n) const', by a ritual written by hand: the segment
      'n' steps on from where the iterator stands, towards the last;
      'it[0]' is the one it stands at, C++'s '*it'. As in C++, no step past
      the segments of the QVersionNumber is checked.

      Parameters
      ----------

      n : int
        Passed on as it is.

      Returns
      -------

      int
        The segment, as 'QVersionNumber.segmentAt' gives it.
      """
      #  reference const_iterator::operator[](difference_type n) const
      return self.uglySide.call(
          'ritual_cute_version_number_iterator_at', n,
      )

    @overload(THIS)
    def __eq__(self, other: QVersionNumber.const_iterator) -> bool:
      """
      Calls Qt's 'bool operator==(const_iterator lhs, const_iterator rhs)'
      of QVersionNumber::const_iterator, by a ritual written by hand:
      whether both stand at the same segment.

      Parameters
      ----------

      other : QVersionNumber.const_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      #  bool operator==(const_iterator lhs, const_iterator rhs)
      return self.uglySide.call(
          'ritual_cute_version_number_iterator_equal',
          self._valueOf(other),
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
    def __ne__(self, other: QVersionNumber.const_iterator) -> bool:
      """
      Calls Qt's 'bool operator!=(const_iterator lhs, const_iterator rhs)'
      of QVersionNumber::const_iterator, which is '!(lhs == rhs)': on the
      ritual of '__eq__'.

      Parameters
      ----------

      other : QVersionNumber.const_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      #  bool operator!=(const_iterator lhs, const_iterator rhs), as
      #      !(lhs == rhs)
      return not self.uglySide.call(
          'ritual_cute_version_number_iterator_equal',
          self._valueOf(other),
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
    def __lt__(self, other: QVersionNumber.const_iterator) -> bool:
      """
      Calls Qt's 'bool operator<(const_iterator lhs, const_iterator rhs)'
      of QVersionNumber::const_iterator: whether this iterator stands
      before 'other' on the way from the first segment to the last, which is
      'lhs - rhs < 0': on the ritual of '__sub__'.
      """
      return self - other < 0

    @overload.fallback
    def __lt__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __gt__(self, other: QVersionNumber.const_iterator) -> bool:
      """
      Calls Qt's 'bool operator>(const_iterator lhs, const_iterator rhs)'
      of QVersionNumber::const_iterator: whether this iterator stands
      after 'other' on the way from the first segment to the last, which is
      'lhs - rhs > 0': on the ritual of '__sub__'.
      """
      return self - other > 0

    @overload.fallback
    def __gt__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __le__(self, other: QVersionNumber.const_iterator) -> bool:
      """
      Calls Qt's 'bool operator<=(const_iterator lhs, const_iterator
      rhs)' of QVersionNumber::const_iterator, which is 'lhs - rhs <= 0': on
      the ritual of '__sub__'.
      """
      return self - other <= 0

    @overload.fallback
    def __le__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __ge__(self, other: QVersionNumber.const_iterator) -> bool:
      """
      Calls Qt's 'bool operator>=(const_iterator lhs, const_iterator
      rhs)' of QVersionNumber::const_iterator, which is 'lhs - rhs >= 0': on
      the ritual of '__sub__'.
      """
      return self - other >= 0

    @overload.fallback
    def __ge__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __add__(self, n: int) -> QVersionNumber.const_iterator:
      """
      Calls Qt's 'const_iterator operator+(const_iterator it,
      difference_type n)' of QVersionNumber::const_iterator, by a ritual
      written by hand: a new iterator 'n' steps on, towards the last
      segment, back with 'n' below 0. It holds the QVersionNumber this one
      holds.

      Parameters
      ----------

      n : int
        Passed on as it is.

      Returns
      -------

      QVersionNumber.const_iterator
        A new cute QVersionNumber::const_iterator around the one the
        ritual made. Python owns it.
      """
      #  const_iterator operator+(const_iterator it, difference_type n)
      address = self.uglySide.call(
          'ritual_cute_version_number_iterator_plus', n,
      )
      made = QVersionNumber.const_iterator._cuteOwning(address)
      made._standOn(*(self.__stands_on__ or ()))
      return made

    @overload.fallback
    def __add__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __radd__(self, n: int) -> QVersionNumber.const_iterator:
      """
      Calls Qt's 'const_iterator operator+(difference_type n,
      const_iterator it)', which is 'it + n': as '__add__'.
      """
      return self + n

    @overload.fallback
    def __radd__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __sub__(self, other: QVersionNumber.const_iterator) -> int:
      """
      Calls Qt's 'difference_type operator-(const_iterator lhs,
      const_iterator rhs)' of QVersionNumber::const_iterator, by a ritual
      written by hand: how many steps 'other' takes to stand where this
      iterator stands, below 0 where this one stands before it.

      Parameters
      ----------

      other : QVersionNumber.const_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      #  difference_type operator-(const_iterator lhs, const_iterator rhs)
      return self.uglySide.call(
          'ritual_cute_version_number_iterator_minus',
          self._valueOf(other),
      )

    @overload(int)
    def __sub__(self, n: int) -> QVersionNumber.const_iterator:
      """
      Calls Qt's 'const_iterator operator-(const_iterator it,
      difference_type n)', which is 'it += -n' on a copy: as '__add__'
      with '-n'.
      """
      return self + -n

    @overload.fallback
    def __sub__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __iadd__(self, n: int) -> QVersionNumber.const_iterator:
      """
      Calls Qt's 'const_iterator &QVersionNumber::const_iterator::
      operator+=(difference_type n)', by a ritual written by hand: this
      iterator steps 'n' on, towards the last segment, back with 'n' below
      0; C++'s '++it' is 'it += 1'.

      Parameters
      ----------

      n : int
        Passed on as it is.
      """
      #  const_iterator &const_iterator::operator+=(difference_type n)
      self.uglySide.call(
          'ritual_cute_version_number_iterator_step', n,
      )
      return self

    @overload.fallback
    def __iadd__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __isub__(self, n: int) -> QVersionNumber.const_iterator:
      """
      Calls Qt's 'const_iterator &QVersionNumber::const_iterator::
      operator-=(difference_type n)', which is 'it += -n': on the ritual of
      '__iadd__'; C++'s '--it' is 'it -= 1'.

      Parameters
      ----------

      n : int
        Passed on as its negative.
      """
      #  const_iterator &const_iterator::operator-=(difference_type n)
      self.uglySide.call(
          'ritual_cute_version_number_iterator_step', -n,
      )
      return self

    @overload.fallback
    def __isub__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    def __iter__(self) -> Iterator[int]:
      """
      Gives each segment from the one this iterator stands at to the last
      of the QVersionNumber, as C++'s 'for (; it != x.cend(); ++it)' reads
      them, as 'for segment in x.begin()'. Written by hand: '__sub__' counts
      the steps to 'cend()' of the QVersionNumber the iterator holds, once,
      and '__getitem__' reads each; the iterator itself stays where it
      stands. As in C++, the QVersionNumber must not change while the walk
      goes on.

      Returns
      -------

      Iterator[int]
        Each segment, as '__getitem__' gives it.

      Raises
      ------

      TypeError
        The iterator holds no QVersionNumber: no function of one gave it.
      """
      for owner in self.__stands_on__ or ():
        if isinstance(owner, QVersionNumber):
          break
      else:
        infoSpec = """This const_iterator holds no %s, so where it
        ends is not known: no function of one gave it."""
        raise TypeError(' '.join((infoSpec % 'QVersionNumber').split()))
      count = owner.cend() - self

      def walk() -> Iterator[int]:
        """Reads each, from where the iterator stands."""
        for n in range(count):
          yield self[n]

      return walk()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  class const_reverse_iterator(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QVersionNumber::const_reverse_iterator, C++'s
    'std::reverse_iterator<QVersionNumber::const_iterator>': a plain Python
    object standing in front of one, which stands at a segment of a
    QVersionNumber and goes from the last segment to the first. 'rbegin',
    'crbegin', 'rend' and 'crend' give it. Written by hand on 2026-12-12, on
    rituals written by hand, each one operator C++ writes on such an
    iterator; no class run writes it.

    A C++ QVersionNumber::const_reverse_iterator behind a cute one is
    Python's own, made for it by a ritual: it is removed, by the ritual named
    in '__delete_ritual__', when the cute object goes. It holds the
    QVersionNumber that gave it, which so lives at least as long.

    What exists
    -----------

    - 'it[n]', C++'s 'it[n]': the segment 'n' steps on, towards the first;
      'it[0]' is C++'s '*it', the segment it stands at. An int, as
      'QVersionNumber.segmentAt' gives it.
    - 'it + n', 'n + it' and 'it - n': a new iterator 'n' steps on, or
      back; 'it += n' and 'it -= n' step this one, so C++'s '++it' is
      'it += 1' and '--it' is 'it -= 1'.
    - 'it - other': how many steps 'other' takes to stand where 'it'
      stands, so 'x.crend() - x.crbegin()' is the size.
    - 'it == other', 'it != other', 'it < other', 'it > other', 'it <=
      other' and 'it >= other', as C++ compares them: 'it < other' where
      'it' stands before 'other' on the way from the last segment to the
      first.
    - 'for segment in it': each segment from the one it stands at to the
      first, as C++'s 'for (; it != x.crend(); ++it)' reads them; the
      iterator itself stays where it stands.

    What to expect
    --------------

    - Python cannot make one: a function of the QVersionNumber gives it.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - As in C++, the iterator reads the QVersionNumber it came from, by
      the place of a segment: a change of that QVersionNumber leaves it
      reading what stands there then, and no step past the segments is
      checked. Walk it before changing the QVersionNumber.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QVersionNumber::const_reverse_iterator'

    #  The ritual removing a C++ QVersionNumber::const_reverse_iterator a
    #  ritual made for Python. Naming it makes Python own every one behind a
    #  cute one.
    __delete_ritual__ = (
        'ritual_drop_QVersionNumber__QVersionNumber_const_reverse_iterator')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(int)
    def __getitem__(self, n: int) -> int:
      """
      Calls C++'s 'reference reverse_iterator::operator[](difference_type n)
      const' of 'QVersionNumber::const_reverse_iterator', by a ritual written
      by hand: the segment 'n' steps on from where the iterator stands,
      towards the first; 'it[0]' is the one it stands at, C++'s '*it'. As in
      C++, no step past the segments of the QVersionNumber is checked.

      Parameters
      ----------

      n : int
        Passed on as it is.

      Returns
      -------

      int
        The segment, as 'QVersionNumber.segmentAt' gives it.
      """
      #  reference reverse_iterator::operator[](difference_type n) const
      return self.uglySide.call(
          'ritual_cute_version_number_reverse_iterator_at', n,
      )

    @overload(THIS)
    def __eq__(self, other: QVersionNumber.const_reverse_iterator) -> bool:
      """
      Calls C++'s 'bool operator==(const reverse_iterator &x, const
      reverse_iterator &y)', by a ritual written by hand: whether both
      stand at the same segment.

      Parameters
      ----------

      other : QVersionNumber.const_reverse_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      #  bool operator==(const reverse_iterator &x, const reverse_iterator
      #      &y)
      return self.uglySide.call(
          'ritual_cute_version_number_reverse_iterator_equal',
          self._valueOf(other),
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
    def __ne__(self, other: QVersionNumber.const_reverse_iterator) -> bool:
      """
      Calls C++'s 'bool operator!=(const reverse_iterator &x, const
      reverse_iterator &y)', which is C++'s '!(x == y)': on the ritual of
      '__eq__'.

      Parameters
      ----------

      other : QVersionNumber.const_reverse_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      #  bool operator!=(const reverse_iterator &x, const reverse_iterator
      #      &y), as !(x == y)
      return not self.uglySide.call(
          'ritual_cute_version_number_reverse_iterator_equal',
          self._valueOf(other),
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
    def __lt__(self, other: QVersionNumber.const_reverse_iterator) -> bool:
      """
      Calls C++'s 'bool operator<(const reverse_iterator &x, const
      reverse_iterator &y)': whether this iterator stands before 'other'
      on the way from the last segment to the first, which is C++'s 'x - y <
      0': on the ritual of '__sub__'.
      """
      return self - other < 0

    @overload.fallback
    def __lt__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __gt__(self, other: QVersionNumber.const_reverse_iterator) -> bool:
      """
      Calls C++'s 'bool operator>(const reverse_iterator &x, const
      reverse_iterator &y)': whether this iterator stands after 'other'
      on the way from the last segment to the first, which is C++'s 'x - y >
      0': on the ritual of '__sub__'.
      """
      return self - other > 0

    @overload.fallback
    def __gt__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __le__(self, other: QVersionNumber.const_reverse_iterator) -> bool:
      """
      Calls C++'s 'bool operator<=(const reverse_iterator &x, const
      reverse_iterator &y)', which is C++'s 'x - y <= 0': on the ritual of
      '__sub__'.
      """
      return self - other <= 0

    @overload.fallback
    def __le__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __ge__(self, other: QVersionNumber.const_reverse_iterator) -> bool:
      """
      Calls C++'s 'bool operator>=(const reverse_iterator &x, const
      reverse_iterator &y)', which is C++'s 'x - y >= 0': on the ritual of
      '__sub__'.
      """
      return self - other >= 0

    @overload.fallback
    def __ge__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __add__(self, n: int) -> QVersionNumber.const_reverse_iterator:
      """
      Calls C++'s 'reverse_iterator reverse_iterator::operator+(
      difference_type n) const', by a ritual written by hand: a new
      iterator 'n' steps on, towards the first segment, back with 'n' below
      0. It holds the QVersionNumber this one holds.

      Parameters
      ----------

      n : int
        Passed on as it is.

      Returns
      -------

      QVersionNumber.const_reverse_iterator
        A new cute QVersionNumber::const_reverse_iterator around the one the
        ritual made. Python owns it.
      """
      #  reverse_iterator reverse_iterator::operator+(difference_type n)
      #      const
      address = self.uglySide.call(
          'ritual_cute_version_number_reverse_iterator_plus', n,
      )
      made = QVersionNumber.const_reverse_iterator._cuteOwning(address)
      made._standOn(*(self.__stands_on__ or ()))
      return made

    @overload.fallback
    def __add__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __radd__(self, n: int) -> QVersionNumber.const_reverse_iterator:
      """
      Calls C++'s 'reverse_iterator operator+(difference_type n, const
      reverse_iterator &x)', which is C++'s 'x + n': as '__add__'.
      """
      return self + n

    @overload.fallback
    def __radd__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __sub__(self, other: QVersionNumber.const_reverse_iterator) -> int:
      """
      Calls C++'s 'difference_type operator-(const reverse_iterator &x,
      const reverse_iterator &y)', by a ritual written by hand: how many
      steps 'other' takes to stand where this iterator stands, below 0
      where this one stands before it.

      Parameters
      ----------

      other : QVersionNumber.const_reverse_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      #  difference_type operator-(const reverse_iterator &x, const
      #      reverse_iterator &y)
      return self.uglySide.call(
          'ritual_cute_version_number_reverse_iterator_minus',
          self._valueOf(other),
      )

    @overload(int)
    def __sub__(self, n: int) -> QVersionNumber.const_reverse_iterator:
      """
      Calls C++'s 'reverse_iterator reverse_iterator::operator-(
      difference_type n) const', which is C++'s 'x + -n': as '__add__'.
      """
      return self + -n

    @overload.fallback
    def __sub__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __iadd__(self, n: int) -> QVersionNumber.const_reverse_iterator:
      """
      Calls C++'s 'reverse_iterator &reverse_iterator::operator+=(
      difference_type n)', by a ritual written by hand: this iterator
      steps 'n' on, towards the first segment, back with 'n' below 0; C++'s
      '++it' is 'it += 1'.

      Parameters
      ----------

      n : int
        Passed on as it is.
      """
      #  reverse_iterator &reverse_iterator::operator+=(difference_type n)
      self.uglySide.call(
          'ritual_cute_version_number_reverse_iterator_step', n,
      )
      return self

    @overload.fallback
    def __iadd__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __isub__(self, n: int) -> QVersionNumber.const_reverse_iterator:
      """
      Calls C++'s 'reverse_iterator &reverse_iterator::operator-=(
      difference_type n)', which is C++'s 'x += -n': on the ritual of
      '__iadd__'; C++'s '--it' is 'it -= 1'.

      Parameters
      ----------

      n : int
        Passed on as its negative.
      """
      #  reverse_iterator &reverse_iterator::operator-=(difference_type n)
      self.uglySide.call(
          'ritual_cute_version_number_reverse_iterator_step', -n,
      )
      return self

    @overload.fallback
    def __isub__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    def __iter__(self) -> Iterator[int]:
      """
      Gives each segment from the one this iterator stands at to the first of
      the QVersionNumber, as C++'s 'for (; it != x.crend(); ++it)' reads
      them, as 'for segment in x.rbegin()'. Written by hand: '__sub__' counts
      the steps to 'crend()' of the QVersionNumber the iterator holds, once,
      and '__getitem__' reads each; the iterator itself stays where it
      stands. As in C++, the QVersionNumber must not change while the walk
      goes on.

      Returns
      -------

      Iterator[int]
        Each segment, as '__getitem__' gives it.

      Raises
      ------

      TypeError
        The iterator holds no QVersionNumber: no function of one gave it.
      """
      for owner in self.__stands_on__ or ():
        if isinstance(owner, QVersionNumber):
          break
      else:
        infoSpec = """This const_reverse_iterator holds no %s, so
        where it ends is not known: no function of one gave it."""
        raise TypeError(' '.join((infoSpec % 'QVersionNumber').split()))
      count = owner.crend() - self

      def walk() -> Iterator[int]:
        """Reads each, from where the iterator stands."""
        for n in range(count):
          yield self[n]

      return walk()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    if index < 0:
      #  Qt gives 0 for a place it has no segment at, and looks only past
      #  the last: below 0 it reads before its segments.
      return 0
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
    and so does 'for segment in x.rbegin()'; this is Python's word for it.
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
    Calls Qt's 'QVersionNumber::QVersionNumber(const QVersionNumber &other)'
    at once, as C++ does: Qt reads what it is handed as it is now.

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
    self._getUglySide()

  @overload(QList[int])
  def __init__(self, segments: QList[int]) -> None:
    """
    Notes what was given, for Qt's 'QVersionNumber::QVersionNumber(const
    QList<int> &seg)': 'QVersionNumber([6, 12, 0, 1])', for a version of any
    number of parts. Written by hand, on a ritual written by hand.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#QVersionNumber

    Parameters
    ----------

    segments : QList[int]
      The parts, from the major one on; a list of Python is taken too.
    """
    #  QVersionNumber::QVersionNumber(const QList<int> &seg)
    self._noteCreation(QVersionNumber, lambda: Rituals.callFrom(
        'QtCore', 'ritual_cute_version_number_of_list',
        self._valueOf(segments),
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

  def begin(self) -> const_iterator:
    """
    Calls Qt's 'const_iterator QVersionNumber::begin() const'. Written by
    hand: the iterator, the class Qt writes as 'It' and names
    'const_iterator', is the cute QVersionNumber.const_iterator.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#begin

    Returns
    -------

    const_iterator
      A new cute QVersionNumber::const_iterator around the copy Qt gave
      back. Python owns it, and it holds this QVersionNumber.
    """
    #  const_iterator QVersionNumber::begin() const
    address = self.uglySide.call('ritual_ZNK14QVersionNumber5beginEv')
    iterator = QVersionNumber.const_iterator._cuteOwning(address)
    #  The iterator reads this QVersionNumber as long as it lives.
    iterator._standOn(self)
    return iterator

  def cbegin(self) -> const_iterator:
    """
    Calls Qt's 'const_iterator QVersionNumber::cbegin() const'. Written by
    hand: the iterator, the class Qt writes as 'It' and names
    'const_iterator', is the cute QVersionNumber.const_iterator.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#cbegin

    Returns
    -------

    const_iterator
      A new cute QVersionNumber::const_iterator around the copy Qt gave
      back. Python owns it, and it holds this QVersionNumber.
    """
    #  const_iterator QVersionNumber::cbegin() const
    address = self.uglySide.call('ritual_ZNK14QVersionNumber6cbeginEv')
    iterator = QVersionNumber.const_iterator._cuteOwning(address)
    #  The iterator reads this QVersionNumber as long as it lives.
    iterator._standOn(self)
    return iterator

  def cend(self) -> const_iterator:
    """
    Calls Qt's 'const_iterator QVersionNumber::cend() const'. Written by
    hand: the iterator, the class Qt writes as 'It' and names
    'const_iterator', is the cute QVersionNumber.const_iterator.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#cend

    Returns
    -------

    const_iterator
      A new cute QVersionNumber::const_iterator around the copy Qt gave
      back. Python owns it, and it holds this QVersionNumber.
    """
    #  const_iterator QVersionNumber::cend() const
    address = self.uglySide.call('ritual_ZNK14QVersionNumber4cendEv')
    iterator = QVersionNumber.const_iterator._cuteOwning(address)
    #  The iterator reads this QVersionNumber as long as it lives.
    iterator._standOn(self)
    return iterator

  def constBegin(self) -> const_iterator:
    """
    Calls Qt's 'const_iterator QVersionNumber::constBegin() const'.
    Written by hand: the iterator, the class Qt writes as 'It' and names
    'const_iterator', is the cute QVersionNumber.const_iterator.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#constBegin

    Returns
    -------

    const_iterator
      A new cute QVersionNumber::const_iterator around the copy Qt gave
      back. Python owns it, and it holds this QVersionNumber.
    """
    #  const_iterator QVersionNumber::constBegin() const
    address = self.uglySide.call('ritual_ZNK14QVersionNumber10constBeginEv')
    iterator = QVersionNumber.const_iterator._cuteOwning(address)
    #  The iterator reads this QVersionNumber as long as it lives.
    iterator._standOn(self)
    return iterator

  def constEnd(self) -> const_iterator:
    """
    Calls Qt's 'const_iterator QVersionNumber::constEnd() const'. Written by
    hand: the iterator, the class Qt writes as 'It' and names
    'const_iterator', is the cute QVersionNumber.const_iterator.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#constEnd

    Returns
    -------

    const_iterator
      A new cute QVersionNumber::const_iterator around the copy Qt gave
      back. Python owns it, and it holds this QVersionNumber.
    """
    #  const_iterator QVersionNumber::constEnd() const
    address = self.uglySide.call('ritual_ZNK14QVersionNumber8constEndEv')
    iterator = QVersionNumber.const_iterator._cuteOwning(address)
    #  The iterator reads this QVersionNumber as long as it lives.
    iterator._standOn(self)
    return iterator

  def crbegin(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator QVersionNumber::crbegin() const':
    an iterator standing at the last segment, going towards the first,
    which 'for segment in x.crbegin()' walks. Written by hand: the
    iterator, C++'s
    'std::reverse_iterator<QVersionNumber::const_iterator>', is the cute
    QVersionNumber.const_reverse_iterator.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#crbegin

    Returns
    -------

    const_reverse_iterator
      A new cute QVersionNumber::const_reverse_iterator around the copy Qt
      gave back. Python owns it, and it holds this QVersionNumber.
    """
    #  const_reverse_iterator QVersionNumber::crbegin() const
    address = self.uglySide.call('ritual_ZNK14QVersionNumber7crbeginEv')
    iterator = QVersionNumber.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QVersionNumber as long as it lives.
    iterator._standOn(self)
    return iterator

  def crend(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator QVersionNumber::crend() const': an
    iterator standing past the first segment, where an iterator going
    from the last segment to the first ends: nothing to walk, and what
    'it == x.crend()' compares with. Written by hand: the iterator, C++'s
    'std::reverse_iterator<QVersionNumber::const_iterator>', is the cute
    QVersionNumber.const_reverse_iterator.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#crend

    Returns
    -------

    const_reverse_iterator
      A new cute QVersionNumber::const_reverse_iterator around the copy Qt
      gave back. Python owns it, and it holds this QVersionNumber.
    """
    #  const_reverse_iterator QVersionNumber::crend() const
    address = self.uglySide.call('ritual_ZNK14QVersionNumber5crendEv')
    iterator = QVersionNumber.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QVersionNumber as long as it lives.
    iterator._standOn(self)
    return iterator

  def end(self) -> const_iterator:
    """
    Calls Qt's 'const_iterator QVersionNumber::end() const'. Written by
    hand: the iterator, the class Qt writes as 'It' and names
    'const_iterator', is the cute QVersionNumber.const_iterator.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#end

    Returns
    -------

    const_iterator
      A new cute QVersionNumber::const_iterator around the copy Qt gave
      back. Python owns it, and it holds this QVersionNumber.
    """
    #  const_iterator QVersionNumber::end() const
    address = self.uglySide.call('ritual_ZNK14QVersionNumber3endEv')
    iterator = QVersionNumber.const_iterator._cuteOwning(address)
    #  The iterator reads this QVersionNumber as long as it lives.
    iterator._standOn(self)
    return iterator

  def rbegin(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator QVersionNumber::rbegin() const':
    an iterator standing at the last segment, going towards the first,
    which 'for segment in x.rbegin()' walks. Written by hand: the
    iterator, C++'s
    'std::reverse_iterator<QVersionNumber::const_iterator>', is the cute
    QVersionNumber.const_reverse_iterator.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#rbegin

    Returns
    -------

    const_reverse_iterator
      A new cute QVersionNumber::const_reverse_iterator around the copy Qt
      gave back. Python owns it, and it holds this QVersionNumber.
    """
    #  const_reverse_iterator QVersionNumber::rbegin() const
    address = self.uglySide.call('ritual_ZNK14QVersionNumber6rbeginEv')
    iterator = QVersionNumber.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QVersionNumber as long as it lives.
    iterator._standOn(self)
    return iterator

  def rend(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator QVersionNumber::rend() const': an
    iterator standing past the first segment, where an iterator going
    from the last segment to the first ends: nothing to walk, and what
    'it == x.rend()' compares with. Written by hand: the iterator, C++'s
    'std::reverse_iterator<QVersionNumber::const_iterator>', is the cute
    QVersionNumber.const_reverse_iterator.

    Qt's own words: https://doc.qt.io/qt-6/qversionnumber.html#rend

    Returns
    -------

    const_reverse_iterator
      A new cute QVersionNumber::const_reverse_iterator around the copy Qt
      gave back. Python owns it, and it holds this QVersionNumber.
    """
    #  const_reverse_iterator QVersionNumber::rend() const
    address = self.uglySide.call('ritual_ZNK14QVersionNumber4rendEv')
    iterator = QVersionNumber.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QVersionNumber as long as it lives.
    iterator._standOn(self)
    return iterator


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
