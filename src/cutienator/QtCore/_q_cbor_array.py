"""
QCborArray binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qcborarray.h, Qt 6.12.0. Changes made here are lost, save 'begin',
#  'cbegin', 'cend', 'constBegin', 'constEnd', 'end', 'erase', 'insert',
#  written by hand on 2026-12-05, and '__getitem__', '__len__', written by
#  hand on 2026-12-17, and 'removeAt', 'takeAt', 'removeFirst', 'removeLast',
#  'takeFirst', 'takeLast', written by hand on 2026-12-17, and
#  'const_iterator', 'iterator', written by hand on 2026-12-17, and
#  'ConstIterator.__init__', 'ConstIterator.__ge__', 'ConstIterator.__le__',
#  'ConstIterator.__gt__', 'ConstIterator.__lt__', 'ConstIterator.__ne__',
#  'ConstIterator.__eq__', 'ConstIterator.__sub__', 'ConstIterator.__add__',
#  'ConstIterator.__isub__', 'ConstIterator.__iadd__', 'Iterator.__init__',
#  'Iterator.__ge__', 'Iterator.__le__', 'Iterator.__gt__',
#  'Iterator.__lt__', 'Iterator.__ne__', 'Iterator.__eq__',
#  'Iterator.__sub__', 'Iterator.__add__', 'Iterator.__isub__',
#  'Iterator.__iadd__', 'insert', 'extract', 'erase', 'ConstIterator',
#  'Iterator', '__getitem__', 'ConstIterator.__getitem__',
#  'Iterator.__getitem__', written by hand on 2026-12-18, and '__init__',
#  '__setitem__', '__implicit_from__', '__doc__', written by hand on
#  2026-12-22, and 'pop_back', 'pop_front', written by hand on 2026-12-23,
#  and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ._container_part import ContainerPart
#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)
from . import QList, QStringList, Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Iterator, Optional, Union

  from . import QCborValue, QCborValueConstRef, QCborValueRef, QJsonArray
  from . import QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCborValue = WAIT['QCborValue']
  QCborValueConstRef = WAIT['QCborValueConstRef']
  QJsonArray = WAIT['QJsonArray']
  QVariant = WAIT['QVariant']


class QCborArray(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCborArray: a plain Python object standing in front
  of one C++ QCborArray.

  C++ hands a QCborArray around as a copy, so every C++ QCborArray behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCborArray that has a ritual and that Python can
  call so far, 49 names in all: 'swap', 'toCborValue', 'size', 'isEmpty',
  'clear', 'at', 'first', 'last', '__getitem__', 'insert', 'prepend',
  'append', 'extract', 'removeAt', 'takeAt', 'removeFirst', 'removeLast',
  'takeFirst', 'takeLast', 'contains', 'compare', 'begin', 'constBegin',
  'cbegin', 'end', 'constEnd', 'cend', 'erase', 'push_back', 'push_front',
  'pop_front', 'pop_back', 'empty', '__add__', '__iadd__', '__lshift__',
  'fromStringList', 'fromVariantList', 'fromJsonArray', 'toVariantList',
  'toJsonArray', '__eq__', '__ne__', '__lt__', '__gt__', '__le__', '__ge__',
  'comparesEqual_helper', 'compareThreeWay_helper'. 'array[i] = value' is
  written by hand. It can be made from Python, in 4 ways, of a list or a
  tuple of values too; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCborArray::QCborArray(QCborArray &&other)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QCborArray &QCborArray::operator=(const QCborArray &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QCborArray &QCborArray::operator=(QCborArray &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QCborArray::~QCborArray()': the destructor: Python removes its C++
    QCborArray by it, and has no other use for it.
  - Qt's 'QCborValueRef QCborArray::first()': takes in Python what
    'QCborValue QCborArray::first() const' takes.
  - Qt's 'QCborValueRef QCborArray::last()': takes in Python what 'QCborValue
    QCborArray::last() const' takes.
  - Qt's 'QCborValueRef QCborArray::operator[](qsizetype i)': takes in Python
    what 'const QCborValue QCborArray::operator[](qsizetype i) const' takes.
  - Qt's 'void QCborArray::insert(qsizetype i, QCborValue &&value)': takes a
    type Python has no way to hand over yet.
  - Qt's 'void QCborArray::prepend(QCborValue &&value)': takes a type Python
    has no way to hand over yet.
  - Qt's 'void QCborArray::append(QCborValue &&value)': takes a type Python
    has no way to hand over yet.
  - Qt's 'const_iterator QCborArray::begin() const': takes in Python what
    'iterator QCborArray::begin()' takes.
  - Qt's 'const_iterator QCborArray::end() const': takes in Python what
    'iterator QCborArray::end()' takes.
  - Qt's 'QCborArray QCborArray::fromJsonArray(QJsonArray &&array)': takes a
    type Python has no way to hand over yet.
  - Qt's 'bool operator==(const QCborValue &lhs, const QCborArray &rhs)':
    takes in Python what 'bool operator==(const QCborArray &lhs, const
    QCborValue &rhs)' takes.
  - Qt's 'bool operator!=(const QCborValue &lhs, const QCborArray &rhs)':
    takes in Python what 'bool operator!=(const QCborArray &lhs, const
    QCborValue &rhs)' takes.
  - Qt's 'bool operator<(const QCborValue &lhs, const QCborArray &rhs)':
    takes in Python what 'bool operator>(const QCborArray &lhs, const
    QCborValue &rhs)' takes.
  - Qt's 'bool operator>(const QCborValue &lhs, const QCborArray &rhs)':
    takes in Python what 'bool operator<(const QCborArray &lhs, const
    QCborValue &rhs)' takes.
  - Qt's 'bool operator<=(const QCborValue &lhs, const QCborArray &rhs)':
    takes in Python what 'bool operator>=(const QCborArray &lhs, const
    QCborValue &rhs)' takes.
  - Qt's 'bool operator>=(const QCborValue &lhs, const QCborArray &rhs)':
    takes in Python what 'bool operator<=(const QCborArray &lhs, const
    QCborValue &rhs)' takes.
  - Qt's 'bool operator==(const QCborValueConstRef &lhs, const QCborArray
    &rhs)': takes in Python what 'bool operator==(const QCborArray &lhs,
    const QCborValueConstRef &rhs)' takes.
  - Qt's 'bool operator!=(const QCborValueConstRef &lhs, const QCborArray
    &rhs)': takes in Python what 'bool operator!=(const QCborArray &lhs,
    const QCborValueConstRef &rhs)' takes.
  - Qt's 'bool operator<(const QCborValueConstRef &lhs, const QCborArray
    &rhs)': takes in Python what 'bool operator>(const QCborArray &lhs, const
    QCborValueConstRef &rhs)' takes.
  - Qt's 'bool operator>(const QCborValueConstRef &lhs, const QCborArray
    &rhs)': takes in Python what 'bool operator<(const QCborArray &lhs, const
    QCborValueConstRef &rhs)' takes.
  - Qt's 'bool operator<=(const QCborValueConstRef &lhs, const QCborArray
    &rhs)': takes in Python what 'bool operator>=(const QCborArray &lhs,
    const QCborValueConstRef &rhs)' takes.
  - Qt's 'bool operator>=(const QCborValueConstRef &lhs, const QCborArray
    &rhs)': takes in Python what 'bool operator<=(const QCborArray &lhs,
    const QCborValueConstRef &rhs)' takes.

  What to expect
  --------------

  - The C++ QCborArray is created at the first use, not by 'QCborArray(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCborArray back gives a copy the ritual made for
    Python, in a new cute QCborArray.
  """

  #  The classes Qt writes inside QCborArray, each a class in here as in C++.

  class ConstIterator(ContainerPart, metaclass=MetaCute):
    """
    The cute side of Qt's QCborArray::ConstIterator: a plain Python object
    standing in front of one C++ QCborArray::ConstIterator.

    C++ hands a QCborArray::ConstIterator around as a copy, so every C++
    QCborArray::ConstIterator behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QCborArray::ConstIterator that has a ritual and
    that Python can call so far, 11 names in all: '__getitem__', '__iadd__',
    '__isub__', '__add__', '__sub__', '__eq__', '__ne__', '__lt__', '__gt__',
    '__le__', '__ge__'. It can be made from Python, in 2 ways; see
    '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'ConstIterator &QCborArray::ConstIterator::operator=(const
      ConstIterator &other)': assignment: Python binds a name and has no
      operator for it.
    - Qt's 'QCborValueConstRef QCborArray::ConstIterator::operator*() const':
      an operator Python has no name for.
    - Qt's 'const QCborValueConstRef *QCborArray::ConstIterator::operator->()
      const': an operator Python has no name for.
    - Qt's 'ConstIterator &QCborArray::ConstIterator::operator++()': an
      operator Python has no name for.
    - Qt's 'ConstIterator QCborArray::ConstIterator::operator++(int a0)': an
      operator Python has no name for.
    - Qt's 'ConstIterator &QCborArray::ConstIterator::operator--()': an
      operator Python has no name for.
    - Qt's 'ConstIterator QCborArray::ConstIterator::operator--(int a0)': an
      operator Python has no name for.
    - Qt's 'QCborArray::ConstIterator::~ConstIterator()': the destructor:
      Python removes its C++ QCborArray::ConstIterator by it, and has no
      other use for it.

    What has no ritual
    ------------------

    3 of the 25 functions Qt declares: 3 not a gap.

    What to expect
    --------------

    - The C++ QCborArray::ConstIterator is created by
      'QCborArray::ConstIterator(...)' at once where it is handed a cute
      object, a list, a map or memory, which Qt reads as it is then, as C++
      does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCborArray::ConstIterator back gives a copy the
      ritual made for Python, in a new cute QCborArray::ConstIterator.
    - It stands in the QCborArray it was taken from, which it holds, and is
      looked for in it before each use that reads or writes at its place:
      where the QCborArray has no value there, as at its end, each such use
      raises 'IndexError', where C++ reads and writes without a look; see
      'ContainerPart'. Comparing, copying and stepping it read nothing, and
      are taken anywhere. Written by hand on 2026-12-18.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCborArray::ConstIterator'

    #  The rituals that look where one stands in its container; see
    #  'ContainerPart'.
    __find_rituals__ = {
        'QCborArray': 'ritual_cute_cbor_array_const_iterator_find',
    }

    #  Qt's '~QCborArray::ConstIterator()'. Naming it makes this a value
    #  class: Python owns every C++ QCborArray::ConstIterator behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10QCborArray13ConstIteratorD1Ev'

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

    def __copy__(self) -> ConstIterator:
      """
      Gives a new QCborArray::ConstIterator made by Qt's copy constructor: a
      C++ QCborArray::ConstIterator of its own, which Python owns, holding
      what this one holds.
      """
      return QCborArray.ConstIterator(self)

    def __deepcopy__(self, memo: dict) -> ConstIterator:
      """As '__copy__': C++ copies a QCborArray::ConstIterator whole."""
      return QCborArray.ConstIterator(self)

    @overload(int)
    def __getitem__(self, j: int) -> QCborValueConstRef:
      """
      Calls Qt's 'QCborValueConstRef
      QCborArray::ConstIterator::operator[](qsizetype j) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-constiterator.html#operator[]

      Parameters
      ----------

      j : int
        Passed on as it is.

      Returns
      -------

      QCborValueConstRef
        A new cute QCborValueConstRef around the copy Qt gave back. Python
        owns it.

      Raises
      ------

      IndexError
        The container this one stands in has no value 'j' places from it,
        where C++ would read without a look.
      """
      #  QCborValueConstRef QCborArray::ConstIterator::operator[](qsizetype
      #      j) const
      self._lookAt(j)
      address = self._getBareSide().call(
          'ritual_ZNK10QCborArray13ConstIteratorixEx', j,
      )
      from . import QCborValueConstRef
      return QCborValueConstRef._cuteBeside(address, self)

    @overload(int)
    def __iadd__(self, j: int) -> QCborArray.ConstIterator:
      """
      Calls Qt's 'ConstIterator
      &QCborArray::ConstIterator::operator+=(qsizetype j)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-constiterator.html#operator+=

      Parameters
      ----------

      j : int
        Passed on as it is.
      """
      #  ConstIterator &QCborArray::ConstIterator::operator+=(qsizetype j)
      self._getBareSide().call('ritual_ZN10QCborArray13ConstIteratorpLEx', j)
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
    def __isub__(self, j: int) -> QCborArray.ConstIterator:
      """
      Calls Qt's 'ConstIterator
      &QCborArray::ConstIterator::operator-=(qsizetype j)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-constiterator.html#operator-=

      Parameters
      ----------

      j : int
        Passed on as it is.
      """
      #  ConstIterator &QCborArray::ConstIterator::operator-=(qsizetype j)
      self._getBareSide().call('ritual_ZN10QCborArray13ConstIteratormIEx', j)
      return self

    @overload.fallback
    def __isub__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __add__(self, j: int) -> QCborArray.ConstIterator:
      """
      Calls Qt's 'ConstIterator
      QCborArray::ConstIterator::operator+(qsizetype j) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-constiterator.html#operator+

      Parameters
      ----------

      j : int
        Passed on as it is.

      Returns
      -------

      QCborArray.ConstIterator
        A new cute QCborArray::ConstIterator around the copy Qt gave back.
        Python owns it.
      """
      #  ConstIterator QCborArray::ConstIterator::operator+(qsizetype j)
      #      const
      address = self._getBareSide().call(
          'ritual_ZNK10QCborArray13ConstIteratorplEx', j,
      )
      return QCborArray.ConstIterator._cuteBeside(address, self)

    @overload.fallback
    def __add__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __sub__(self, j: int) -> QCborArray.ConstIterator:
      """
      Calls Qt's 'ConstIterator
      QCborArray::ConstIterator::operator-(qsizetype j) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-constiterator.html#operator-

      Parameters
      ----------

      j : int
        Passed on as it is.

      Returns
      -------

      QCborArray.ConstIterator
        A new cute QCborArray::ConstIterator around the copy Qt gave back.
        Python owns it.
      """
      #  ConstIterator QCborArray::ConstIterator::operator-(qsizetype j)
      #      const
      address = self._getBareSide().call(
          'ritual_ZNK10QCborArray13ConstIteratormiEx', j,
      )
      return QCborArray.ConstIterator._cuteBeside(address, self)

    @overload(THIS)
    def __sub__(self, j: QCborArray.ConstIterator) -> int:
      """
      Calls Qt's 'qsizetype
      QCborArray::ConstIterator::operator-(ConstIterator j) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-constiterator.html#operator-

      Parameters
      ----------

      j : QCborArray.ConstIterator
        Passed on as a value: Qt reads the C++ QCborArray::ConstIterator,
        which stays Python's own.
      """
      #  qsizetype QCborArray::ConstIterator::operator-(ConstIterator j)
      #      const
      return self._getBareSide().call(
          'ritual_ZNK10QCborArray13ConstIteratormiES0_',
          j._getBareSide().getAddress(),
      )

    @overload.fallback
    def __sub__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __eq__(self, rhs: QCborArray.ConstIterator) -> bool:
      """
      Calls Qt's 'bool operator==(const ConstIterator &lhs, const
      ConstIterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-constiterator.html#operator==

      Parameters
      ----------

      rhs : QCborArray.ConstIterator
        Passed on as a value: Qt reads the C++ QCborArray::ConstIterator,
        which stays Python's own.
      """
      #  bool operator==(const ConstIterator &lhs, const ConstIterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZeqRKN10QCborArray13ConstIteratorES2_',
          self._getBareSide().getAddress(), rhs._getBareSide().getAddress(),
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
    def __ne__(self, rhs: QCborArray.ConstIterator) -> bool:
      """
      Calls Qt's 'bool operator!=(const ConstIterator &lhs, const
      ConstIterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-constiterator.html#operator!=

      Parameters
      ----------

      rhs : QCborArray.ConstIterator
        Passed on as a value: Qt reads the C++ QCborArray::ConstIterator,
        which stays Python's own.
      """
      #  bool operator!=(const ConstIterator &lhs, const ConstIterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZneRKN10QCborArray13ConstIteratorES2_',
          self._getBareSide().getAddress(), rhs._getBareSide().getAddress(),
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
    def __lt__(self, rhs: QCborArray.ConstIterator) -> bool:
      """
      Calls Qt's 'bool operator<(const ConstIterator &lhs, const
      ConstIterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-constiterator.html#operator<

      Parameters
      ----------

      rhs : QCborArray.ConstIterator
        Passed on as a value: Qt reads the C++ QCborArray::ConstIterator,
        which stays Python's own.
      """
      #  bool operator<(const ConstIterator &lhs, const ConstIterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZltRKN10QCborArray13ConstIteratorES2_',
          self._getBareSide().getAddress(), rhs._getBareSide().getAddress(),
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
    def __gt__(self, rhs: QCborArray.ConstIterator) -> bool:
      """
      Calls Qt's 'bool operator>(const ConstIterator &lhs, const
      ConstIterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-constiterator.html#operator>

      Parameters
      ----------

      rhs : QCborArray.ConstIterator
        Passed on as a value: Qt reads the C++ QCborArray::ConstIterator,
        which stays Python's own.
      """
      #  bool operator>(const ConstIterator &lhs, const ConstIterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZgtRKN10QCborArray13ConstIteratorES2_',
          self._getBareSide().getAddress(), rhs._getBareSide().getAddress(),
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
    def __le__(self, rhs: QCborArray.ConstIterator) -> bool:
      """
      Calls Qt's 'bool operator<=(const ConstIterator &lhs, const
      ConstIterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-constiterator.html#operator<=

      Parameters
      ----------

      rhs : QCborArray.ConstIterator
        Passed on as a value: Qt reads the C++ QCborArray::ConstIterator,
        which stays Python's own.
      """
      #  bool operator<=(const ConstIterator &lhs, const ConstIterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZleRKN10QCborArray13ConstIteratorES2_',
          self._getBareSide().getAddress(), rhs._getBareSide().getAddress(),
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
    def __ge__(self, rhs: QCborArray.ConstIterator) -> bool:
      """
      Calls Qt's 'bool operator>=(const ConstIterator &lhs, const
      ConstIterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-constiterator.html#operator>=

      Parameters
      ----------

      rhs : QCborArray.ConstIterator
        Passed on as a value: Qt reads the C++ QCborArray::ConstIterator,
        which stays Python's own.
      """
      #  bool operator>=(const ConstIterator &lhs, const ConstIterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZgeRKN10QCborArray13ConstIteratorES2_',
          self._getBareSide().getAddress(), rhs._getBareSide().getAddress(),
      )

    @overload.fallback
    def __ge__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QCborArray::ConstIterator::ConstIterator()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-constiterator.html#ConstIterator
      """
      #  QCborArray::ConstIterator::ConstIterator()
      self._noteCreation(QCborArray.ConstIterator, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN10QCborArray13ConstIteratorC1Ev',
      ))

    @overload(THIS)
    def __init__(self, a0: QCborArray.ConstIterator) -> None:
      """
      Calls Qt's 'QCborArray::ConstIterator::ConstIterator(const
      ConstIterator &a0)' at once, as C++ does: Qt reads what it is handed as
      it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-constiterator.html#ConstIterator

      Parameters
      ----------

      a0 : QCborArray.ConstIterator
        Passed on as a value: Qt reads the C++ QCborArray::ConstIterator,
        which stays Python's own.
      """
      #  QCborArray::ConstIterator::ConstIterator(const ConstIterator &a0)
      self._noteCreation(QCborArray.ConstIterator, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN10QCborArray13ConstIteratorC1ERKS0_',
          a0._getBareSide().getAddress(),
      ))
      #  The copy stands in the container the one copied stands in.
      self._standOn(*(a0.__stands_on__ or ()))
      self._getBareSide()

  #  Qt's other name for it: 'typedef ConstIterator const_iterator;'.
  const_iterator = ConstIterator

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

  class Iterator(ContainerPart, metaclass=MetaCute):
    """
    The cute side of Qt's QCborArray::Iterator: a plain Python object
    standing in front of one C++ QCborArray::Iterator.

    C++ hands a QCborArray::Iterator around as a copy, so every C++
    QCborArray::Iterator behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QCborArray::Iterator that has a ritual and that
    Python can call so far, 11 names in all: '__getitem__', '__iadd__',
    '__isub__', '__add__', '__sub__', '__eq__', '__ne__', '__lt__', '__gt__',
    '__le__', '__ge__'. It can be made from Python, in 2 ways; see
    '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Iterator &QCborArray::Iterator::operator=(const Iterator
      &other)': assignment: Python binds a name and has no operator for it.
    - Qt's 'QCborValueRef QCborArray::Iterator::operator*() const': an
      operator Python has no name for.
    - Qt's 'QCborValueRef *QCborArray::Iterator::operator->()': an operator
      Python has no name for.
    - Qt's 'const QCborValueConstRef *QCborArray::Iterator::operator->()
      const': an operator Python has no name for.
    - Qt's 'Iterator &QCborArray::Iterator::operator++()': an operator Python
      has no name for.
    - Qt's 'Iterator QCborArray::Iterator::operator++(int a0)': an operator
      Python has no name for.
    - Qt's 'Iterator &QCborArray::Iterator::operator--()': an operator Python
      has no name for.
    - Qt's 'Iterator QCborArray::Iterator::operator--(int a0)': an operator
      Python has no name for.
    - Qt's 'bool operator==(const Iterator &lhs, const ConstIterator &rhs)':
      names 'QCborArray::ConstIterator', which stands beside this class
      inside 'QCborArray' and cannot be named from here.
    - Qt's 'bool operator!=(const Iterator &lhs, const ConstIterator &rhs)':
      names 'QCborArray::ConstIterator', which stands beside this class
      inside 'QCborArray' and cannot be named from here.
    - Qt's 'bool operator<(const Iterator &lhs, const ConstIterator &rhs)':
      names 'QCborArray::ConstIterator', which stands beside this class
      inside 'QCborArray' and cannot be named from here.
    - Qt's 'bool operator>(const Iterator &lhs, const ConstIterator &rhs)':
      names 'QCborArray::ConstIterator', which stands beside this class
      inside 'QCborArray' and cannot be named from here.
    - Qt's 'bool operator<=(const Iterator &lhs, const ConstIterator &rhs)':
      names 'QCborArray::ConstIterator', which stands beside this class
      inside 'QCborArray' and cannot be named from here.
    - Qt's 'bool operator>=(const Iterator &lhs, const ConstIterator &rhs)':
      names 'QCborArray::ConstIterator', which stands beside this class
      inside 'QCborArray' and cannot be named from here.
    - Qt's 'bool operator==(const ConstIterator &lhs, const Iterator &rhs)':
      names 'QCborArray::ConstIterator', which stands beside this class
      inside 'QCborArray' and cannot be named from here.
    - Qt's 'bool operator!=(const ConstIterator &lhs, const Iterator &rhs)':
      names 'QCborArray::ConstIterator', which stands beside this class
      inside 'QCborArray' and cannot be named from here.
    - Qt's 'bool operator<(const ConstIterator &lhs, const Iterator &rhs)':
      names 'QCborArray::ConstIterator', which stands beside this class
      inside 'QCborArray' and cannot be named from here.
    - Qt's 'bool operator>(const ConstIterator &lhs, const Iterator &rhs)':
      names 'QCborArray::ConstIterator', which stands beside this class
      inside 'QCborArray' and cannot be named from here.
    - Qt's 'bool operator<=(const ConstIterator &lhs, const Iterator &rhs)':
      names 'QCborArray::ConstIterator', which stands beside this class
      inside 'QCborArray' and cannot be named from here.
    - Qt's 'bool operator>=(const ConstIterator &lhs, const Iterator &rhs)':
      names 'QCborArray::ConstIterator', which stands beside this class
      inside 'QCborArray' and cannot be named from here.
    - Qt's 'QCborArray::Iterator::~Iterator()': the destructor: Python
      removes its C++ QCborArray::Iterator by it, and has no other use for
      it.

    What has no ritual
    ------------------

    5 of the 40 functions Qt declares: 5 not a gap.

    What to expect
    --------------

    - The C++ QCborArray::Iterator is created by 'QCborArray::Iterator(...)'
      at once where it is handed a cute object, a list, a map or memory,
      which Qt reads as it is then, as C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCborArray::Iterator back gives a copy the ritual
      made for Python, in a new cute QCborArray::Iterator.
    - It stands in the QCborArray it was taken from, which it holds, and is
      looked for in it before each use that reads or writes at its place:
      where the QCborArray has no value there, as at its end, each such use
      raises 'IndexError', where C++ reads and writes without a look; see
      'ContainerPart'. Comparing, copying and stepping it read nothing, and
      are taken anywhere. Written by hand on 2026-12-18.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCborArray::Iterator'

    #  The rituals that look where one stands in its container; see
    #  'ContainerPart'.
    __find_rituals__ = {
        'QCborArray': 'ritual_cute_cbor_array_iterator_find',
    }

    #  Qt's '~QCborArray::Iterator()'. Naming it makes this a value class:
    #  Python owns every C++ QCborArray::Iterator behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10QCborArray8IteratorD1Ev'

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

    def __copy__(self) -> Iterator:
      """
      Gives a new QCborArray::Iterator made by Qt's copy constructor: a C++
      QCborArray::Iterator of its own, which Python owns, holding what this
      one holds.
      """
      return QCborArray.Iterator(self)

    def __deepcopy__(self, memo: dict) -> Iterator:
      """As '__copy__': C++ copies a QCborArray::Iterator whole."""
      return QCborArray.Iterator(self)

    @overload(int)
    def __getitem__(self, j: int) -> QCborValueRef:
      """
      Calls Qt's 'QCborValueRef QCborArray::Iterator::operator[](qsizetype j)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-iterator.html#operator[]

      Parameters
      ----------

      j : int
        Passed on as it is.

      Returns
      -------

      QCborValueRef
        A new cute QCborValueRef around the copy Qt gave back. Python owns
        it.

      Raises
      ------

      IndexError
        The container this one stands in has no value 'j' places from it,
        where C++ would read without a look.
      """
      #  QCborValueRef QCborArray::Iterator::operator[](qsizetype j) const
      self._lookAt(j)
      address = self._getBareSide().call(
          'ritual_ZNK10QCborArray8IteratorixEx', j)
      from . import QCborValueRef
      return QCborValueRef._cuteBeside(address, self)

    @overload(int)
    def __iadd__(self, j: int) -> QCborArray.Iterator:
      """
      Calls Qt's 'Iterator &QCborArray::Iterator::operator+=(qsizetype j)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-iterator.html#operator+=

      Parameters
      ----------

      j : int
        Passed on as it is.
      """
      #  Iterator &QCborArray::Iterator::operator+=(qsizetype j)
      self._getBareSide().call('ritual_ZN10QCborArray8IteratorpLEx', j)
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
    def __isub__(self, j: int) -> QCborArray.Iterator:
      """
      Calls Qt's 'Iterator &QCborArray::Iterator::operator-=(qsizetype j)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-iterator.html#operator-=

      Parameters
      ----------

      j : int
        Passed on as it is.
      """
      #  Iterator &QCborArray::Iterator::operator-=(qsizetype j)
      self._getBareSide().call('ritual_ZN10QCborArray8IteratormIEx', j)
      return self

    @overload.fallback
    def __isub__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __add__(self, j: int) -> QCborArray.Iterator:
      """
      Calls Qt's 'Iterator QCborArray::Iterator::operator+(qsizetype j)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-iterator.html#operator+

      Parameters
      ----------

      j : int
        Passed on as it is.

      Returns
      -------

      QCborArray.Iterator
        A new cute QCborArray::Iterator around the copy Qt gave back. Python
        owns it.
      """
      #  Iterator QCborArray::Iterator::operator+(qsizetype j) const
      address = self._getBareSide().call(
          'ritual_ZNK10QCborArray8IteratorplEx', j)
      return QCborArray.Iterator._cuteBeside(address, self)

    @overload.fallback
    def __add__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __sub__(self, j: int) -> QCborArray.Iterator:
      """
      Calls Qt's 'Iterator QCborArray::Iterator::operator-(qsizetype j)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-iterator.html#operator-

      Parameters
      ----------

      j : int
        Passed on as it is.

      Returns
      -------

      QCborArray.Iterator
        A new cute QCborArray::Iterator around the copy Qt gave back. Python
        owns it.
      """
      #  Iterator QCborArray::Iterator::operator-(qsizetype j) const
      address = self._getBareSide().call(
          'ritual_ZNK10QCborArray8IteratormiEx', j)
      return QCborArray.Iterator._cuteBeside(address, self)

    @overload(THIS)
    def __sub__(self, j: QCborArray.Iterator) -> int:
      """
      Calls Qt's 'qsizetype QCborArray::Iterator::operator-(Iterator j)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-iterator.html#operator-

      Parameters
      ----------

      j : QCborArray.Iterator
        Passed on as a value: Qt reads the C++ QCborArray::Iterator, which
        stays Python's own.
      """
      #  qsizetype QCborArray::Iterator::operator-(Iterator j) const
      return self._getBareSide().call(
          'ritual_ZNK10QCborArray8IteratormiES0_',
          j._getBareSide().getAddress(),
      )

    @overload.fallback
    def __sub__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __eq__(self, rhs: QCborArray.Iterator) -> bool:
      """
      Calls Qt's 'bool operator==(const Iterator &lhs, const Iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-iterator.html#operator==

      Parameters
      ----------

      rhs : QCborArray.Iterator
        Passed on as a value: Qt reads the C++ QCborArray::Iterator, which
        stays Python's own.
      """
      #  bool operator==(const Iterator &lhs, const Iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZeqRKN10QCborArray8IteratorES2_',
          self._getBareSide().getAddress(), rhs._getBareSide().getAddress(),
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
    def __ne__(self, rhs: QCborArray.Iterator) -> bool:
      """
      Calls Qt's 'bool operator!=(const Iterator &lhs, const Iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-iterator.html#operator!=

      Parameters
      ----------

      rhs : QCborArray.Iterator
        Passed on as a value: Qt reads the C++ QCborArray::Iterator, which
        stays Python's own.
      """
      #  bool operator!=(const Iterator &lhs, const Iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZneRKN10QCborArray8IteratorES2_',
          self._getBareSide().getAddress(), rhs._getBareSide().getAddress(),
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
    def __lt__(self, rhs: QCborArray.Iterator) -> bool:
      """
      Calls Qt's 'bool operator<(const Iterator &lhs, const Iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-iterator.html#operator<

      Parameters
      ----------

      rhs : QCborArray.Iterator
        Passed on as a value: Qt reads the C++ QCborArray::Iterator, which
        stays Python's own.
      """
      #  bool operator<(const Iterator &lhs, const Iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZltRKN10QCborArray8IteratorES2_',
          self._getBareSide().getAddress(), rhs._getBareSide().getAddress(),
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
    def __gt__(self, rhs: QCborArray.Iterator) -> bool:
      """
      Calls Qt's 'bool operator>(const Iterator &lhs, const Iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-iterator.html#operator>

      Parameters
      ----------

      rhs : QCborArray.Iterator
        Passed on as a value: Qt reads the C++ QCborArray::Iterator, which
        stays Python's own.
      """
      #  bool operator>(const Iterator &lhs, const Iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZgtRKN10QCborArray8IteratorES2_',
          self._getBareSide().getAddress(), rhs._getBareSide().getAddress(),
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
    def __le__(self, rhs: QCborArray.Iterator) -> bool:
      """
      Calls Qt's 'bool operator<=(const Iterator &lhs, const Iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-iterator.html#operator<=

      Parameters
      ----------

      rhs : QCborArray.Iterator
        Passed on as a value: Qt reads the C++ QCborArray::Iterator, which
        stays Python's own.
      """
      #  bool operator<=(const Iterator &lhs, const Iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZleRKN10QCborArray8IteratorES2_',
          self._getBareSide().getAddress(), rhs._getBareSide().getAddress(),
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
    def __ge__(self, rhs: QCborArray.Iterator) -> bool:
      """
      Calls Qt's 'bool operator>=(const Iterator &lhs, const Iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-iterator.html#operator>=

      Parameters
      ----------

      rhs : QCborArray.Iterator
        Passed on as a value: Qt reads the C++ QCborArray::Iterator, which
        stays Python's own.
      """
      #  bool operator>=(const Iterator &lhs, const Iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZgeRKN10QCborArray8IteratorES2_',
          self._getBareSide().getAddress(), rhs._getBareSide().getAddress(),
      )

    @overload.fallback
    def __ge__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QCborArray::Iterator::Iterator()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-iterator.html#Iterator
      """
      #  QCborArray::Iterator::Iterator()
      self._noteCreation(QCborArray.Iterator, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN10QCborArray8IteratorC1Ev',
      ))

    @overload(THIS)
    def __init__(self, a0: QCborArray.Iterator) -> None:
      """
      Calls Qt's 'QCborArray::Iterator::Iterator(const Iterator &a0)' at
      once, as C++ does: Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qcborarray-iterator.html#Iterator

      Parameters
      ----------

      a0 : QCborArray.Iterator
        Passed on as a value: Qt reads the C++ QCborArray::Iterator, which
        stays Python's own.
      """
      #  QCborArray::Iterator::Iterator(const Iterator &a0)
      self._noteCreation(QCborArray.Iterator, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN10QCborArray8IteratorC1ERKS0_',
          a0._getBareSide().getAddress(),
      ))
      #  The copy stands in the container the one copied stands in.
      self._standOn(*(a0.__stands_on__ or ()))
      self._getBareSide()

  #  Qt's other name for it: 'typedef Iterator iterator;'.
  iterator = Iterator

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
  @overload(QStringList)
  def fromStringList(list: QStringList) -> QCborArray:
    """
    Calls Qt's 'QCborArray QCborArray::fromStringList(const QStringList
    &list)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#fromStringList

    Parameters
    ----------

    list : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QCborArray
      A new cute QCborArray around the copy Qt gave back. Python owns it.
    """
    #  QCborArray QCborArray::fromStringList(const QStringList &list)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN10QCborArray14fromStringListERK5QListI7QStringE',
        CuteMixin._valueOf(list),
    )
    return QCborArray._cuteOwning(address)

  @staticmethod
  @overload(QList[QVariant])
  def fromVariantList(list: QList[QVariant]) -> QCborArray:
    """
    Calls Qt's 'QCborArray QCborArray::fromVariantList(const QVariantList
    &list)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#fromVariantList

    Parameters
    ----------

    list : QList[QVariant]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QCborArray
      A new cute QCborArray around the copy Qt gave back. Python owns it.
    """
    #  QCborArray QCborArray::fromVariantList(const QVariantList &list)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN10QCborArray15fromVariantListERK5QListI8QVariantE',
        CuteMixin._valueOf(list),
    )
    return QCborArray._cuteOwning(address)

  @staticmethod
  @overload(QJsonArray)
  def fromJsonArray(array: QJsonArray) -> QCborArray:
    """
    Calls Qt's 'QCborArray QCborArray::fromJsonArray(const QJsonArray
    &array)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#fromJsonArray

    Parameters
    ----------

    array : QJsonArray
      Passed on as a value: Qt reads the C++ QJsonArray, which stays Python's
      own.

    Returns
    -------

    QCborArray
      A new cute QCborArray around the copy Qt gave back. Python owns it.
    """
    #  QCborArray QCborArray::fromJsonArray(const QJsonArray &array)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN10QCborArray13fromJsonArrayERK10QJsonArray',
        CuteMixin._valueOf(array),
    )
    return QCborArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCborArray'

  #  What C++ makes a QCborArray of, unasked, where a QCborArray is taken: Qt
  #  does not declare its constructor taking the values one by one
  #  'explicit', and a list or a tuple of Python is what holds them. A call
  #  given one where a QCborArray is taken makes one of it; see 'CuteSpace'.
  #  Written by hand on 2026-12-22.
  __implicit_from__ = ('list', 'tuple')

  #  Qt's '~QCborArray()'. Naming it makes this a value class: Python owns
  #  every C++ QCborArray behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QCborArrayD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def toCborValue(self) -> QCborValue:
    """
    Calls Qt's 'QCborValue QCborArray::toCborValue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#toCborValue

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  QCborValue QCborArray::toCborValue() const
    address = self.uglySide.call('ritual_ZNK10QCborArray11toCborValueEv')
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  def size(self) -> int:
    """
    Calls Qt's 'qsizetype QCborArray::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#size
    """
    #  qsizetype QCborArray::size() const
    return self.uglySide.call('ritual_ZNK10QCborArray4sizeEv')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QCborArray::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#isEmpty
    """
    #  bool QCborArray::isEmpty() const
    return self.uglySide.call('ritual_ZNK10QCborArray7isEmptyEv')

  @overload(int)
  def at(self, i: int) -> QCborValue:
    """
    Calls Qt's 'QCborValue QCborArray::at(qsizetype i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#at

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  QCborValue QCborArray::at(qsizetype i) const
    address = self.uglySide.call('ritual_ZNK10QCborArray2atEx', i)
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  def first(self) -> QCborValue:
    """
    Calls Qt's 'QCborValue QCborArray::first() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#first

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  QCborValue QCborArray::first() const
    address = self.uglySide.call('ritual_ZNK10QCborArray5firstEv')
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  def last(self) -> QCborValue:
    """
    Calls Qt's 'QCborValue QCborArray::last() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#last

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  QCborValue QCborArray::last() const
    address = self.uglySide.call('ritual_ZNK10QCborArray4lastEv')
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  @overload(QCborValue)
  def contains(self, value: QCborValue) -> bool:
    """
    Calls Qt's 'bool QCborArray::contains(const QCborValue &value) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#contains

    Parameters
    ----------

    value : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  bool QCborArray::contains(const QCborValue &value) const
    return self.uglySide.call(
        'ritual_ZNK10QCborArray8containsERK10QCborValue',
        self._valueOf(value),
    )

  @overload(THIS)
  def compare(self, other: QCborArray) -> int:
    """
    Calls Qt's 'int QCborArray::compare(const QCborArray &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#compare

    Parameters
    ----------

    other : QCborArray
      Passed on as a value: Qt reads the C++ QCborArray, which stays Python's
      own.
    """
    #  int QCborArray::compare(const QCborArray &other) const
    return self.uglySide.call(
        'ritual_ZNK10QCborArray7compareERKS_', self._valueOf(other),
    )

  def constBegin(self) -> ConstIterator:
    """
    Calls Qt's 'const_iterator QCborArray::constBegin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#constBegin

    Returns
    -------

    ConstIterator
      A new cute QCborArray::ConstIterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QCborArray::constBegin() const
    address = self.uglySide.call('ritual_ZNK10QCborArray10constBeginEv')
    return QCborArray.ConstIterator._cuteIn(address, self)

  def cbegin(self) -> ConstIterator:
    """
    Calls Qt's 'const_iterator QCborArray::cbegin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#cbegin

    Returns
    -------

    ConstIterator
      A new cute QCborArray::ConstIterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QCborArray::cbegin() const
    address = self.uglySide.call('ritual_ZNK10QCborArray6cbeginEv')
    return QCborArray.ConstIterator._cuteIn(address, self)

  def constEnd(self) -> ConstIterator:
    """
    Calls Qt's 'const_iterator QCborArray::constEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#constEnd

    Returns
    -------

    ConstIterator
      A new cute QCborArray::ConstIterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QCborArray::constEnd() const
    address = self.uglySide.call('ritual_ZNK10QCborArray8constEndEv')
    return QCborArray.ConstIterator._cuteIn(address, self)

  def cend(self) -> ConstIterator:
    """
    Calls Qt's 'const_iterator QCborArray::cend() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#cend

    Returns
    -------

    ConstIterator
      A new cute QCborArray::ConstIterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QCborArray::cend() const
    address = self.uglySide.call('ritual_ZNK10QCborArray4cendEv')
    return QCborArray.ConstIterator._cuteIn(address, self)

  def empty(self) -> bool:
    """
    Calls Qt's 'bool QCborArray::empty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#empty
    """
    #  bool QCborArray::empty() const
    return self.uglySide.call('ritual_ZNK10QCborArray5emptyEv')

  def toVariantList(self) -> QList[QVariant]:
    """
    Calls Qt's 'QVariantList QCborArray::toVariantList() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#toVariantList

    Returns
    -------

    QList[QVariant]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QVariantList QCborArray::toVariantList() const
    address = self.uglySide.call('ritual_ZNK10QCborArray13toVariantListEv')
    from . import QVariant
    return QList[QVariant]._cuteOwning(address)

  def toJsonArray(self) -> QJsonArray:
    """
    Calls Qt's 'QJsonArray QCborArray::toJsonArray() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#toJsonArray

    Returns
    -------

    QJsonArray
      A new cute QJsonArray around the copy Qt gave back. Python owns it.
    """
    #  QJsonArray QCborArray::toJsonArray() const
    address = self.uglySide.call('ritual_ZNK10QCborArray11toJsonArrayEv')
    from . import QJsonArray
    return QJsonArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCborArray:
    """
    Gives a new QCborArray made by Qt's copy constructor: a C++ QCborArray of
    its own, which Python owns, holding what this one holds.
    """
    return QCborArray(self)

  def __deepcopy__(self, memo: dict) -> QCborArray:
    """As '__copy__': C++ copies a QCborArray whole."""
    return QCborArray(self)

  def __iter__(self) -> Iterator[QCborValue]:
    """
    Gives each element in turn, as 'at' gives it, from the first up to the
    count 'size' gives. Qt goes through them by 'begin()' and 'end()', whose
    iterators have no cute class: this stands in for them.
    """
    for index in range(self.size()):
      yield self.at(index)

  @overload(int)
  def __getitem__(self, i: int) -> QCborValue:
    """
    Calls Qt's 'const QCborValue QCborArray::operator[](qsizetype i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#operator[]

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      There is no such place, where C++, and 'at', give a QCborValue that is
      undefined. A negative one is counted from the end, as in a list of
      Python.
    """
    #  const QCborValue QCborArray::operator[](qsizetype i) const
    i = self._placeFromEnd(i, self.size())
    address = self.uglySide.call('ritual_ZNK10QCborArrayixEx', i)
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  @overload(int, object)
  def __setitem__(self, i: int, value: object) -> None:
    """
    Puts a value in the place of the one that stands at a place, as C++
    writes it with Qt's 'QCborValueRef QCborArray::operator[](qsizetype i)':
    'array[0] = 5'. Written by hand on 2026-12-22.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#operator-5b-5d

    Parameters
    ----------

    i : int
      The place. A negative one is counted from the end, as in a list of
      Python.

    value : object
      What C++ makes a QCborValue of by itself, None for null, or a dict,
      list or tuple of such values.

    Raises
    ------

    IndexError
      There is no such place; 'append' puts a value at the end.

    TypeException
      The value is none CBOR has.
    """
    from . import QCborValue
    place = self._placeFromEnd(i, self.size())
    given = ContainerPart._valueFor(QCborValue, 'value', value)
    QCborArray.insert(self, place, given)
    QCborArray.removeAt(self, place + 1)

  def __len__(self) -> int:
    """Gives how many values it holds, as 'size()'. Written by hand."""
    return self.size()

  @overload(QCborValue)
  def __add__(self, v: QCborValue) -> QCborArray:
    """
    Calls Qt's 'QCborArray QCborArray::operator+(const QCborValue &v) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#operator+

    Parameters
    ----------

    v : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.

    Returns
    -------

    QCborArray
      A new cute QCborArray around the copy Qt gave back. Python owns it.
    """
    #  QCborArray QCborArray::operator+(const QCborValue &v) const
    address = self.uglySide.call(
        'ritual_ZNK10QCborArrayplERK10QCborValue', self._valueOf(v),
    )
    return QCborArray._cuteOwning(address)

  @overload.fallback
  def __add__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QCborValue)
  def __iadd__(self, v: QCborValue) -> QCborArray:
    """
    Calls Qt's 'QCborArray &QCborArray::operator+=(const QCborValue &v)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#operator+=

    Parameters
    ----------

    v : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  QCborArray &QCborArray::operator+=(const QCborValue &v)
    self.uglySide.call(
        'ritual_ZN10QCborArraypLERK10QCborValue', self._valueOf(v),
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

  @overload(QCborValue)
  def __lshift__(self, v: QCborValue) -> Optional[QCborArray]:
    """
    Calls Qt's 'QCborArray &QCborArray::operator<<(const QCborValue &v)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#operator<<

    Parameters
    ----------

    v : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.

    Returns
    -------

    Optional[QCborArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QCborArray &QCborArray::operator<<(const QCborValue &v)
    address = self.uglySide.call(
        'ritual_ZN10QCborArraylsERK10QCborValue', self._valueOf(v),
    )
    return QCborArray._cuteAt(address)

  @overload.fallback
  def __lshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __eq__(self, rhs: QCborArray) -> bool:
    """
    Calls Qt's 'bool operator==(const QCborArray &lhs, const QCborArray
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#operator==

    Parameters
    ----------

    rhs : QCborArray
      Passed on as a value: Qt reads the C++ QCborArray, which stays Python's
      own.
    """
    #  bool operator==(const QCborArray &lhs, const QCborArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK10QCborArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValue)
  def __eq__(self, rhs: QCborValue) -> bool:
    """
    Calls Qt's 'bool operator==(const QCborArray &lhs, const QCborValue
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#operator==

    Parameters
    ----------

    rhs : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  bool operator==(const QCborArray &lhs, const QCborValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK10QCborArrayRK10QCborValue',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValueConstRef)
  def __eq__(self, rhs: QCborValueConstRef) -> bool:
    """
    Calls Qt's 'bool operator==(const QCborArray &lhs, const
    QCborValueConstRef &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#operator==

    Parameters
    ----------

    rhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.
    """
    #  bool operator==(const QCborArray &lhs, const QCborValueConstRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK10QCborArrayRK18QCborValueConstRef',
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
  def __ne__(self, rhs: QCborArray) -> bool:
    """
    Calls Qt's 'bool operator!=(const QCborArray &lhs, const QCborArray
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#operator!=

    Parameters
    ----------

    rhs : QCborArray
      Passed on as a value: Qt reads the C++ QCborArray, which stays Python's
      own.
    """
    #  bool operator!=(const QCborArray &lhs, const QCborArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK10QCborArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValue)
  def __ne__(self, rhs: QCborValue) -> bool:
    """
    Calls Qt's 'bool operator!=(const QCborArray &lhs, const QCborValue
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#operator!=

    Parameters
    ----------

    rhs : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  bool operator!=(const QCborArray &lhs, const QCborValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK10QCborArrayRK10QCborValue',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValueConstRef)
  def __ne__(self, rhs: QCborValueConstRef) -> bool:
    """
    Calls Qt's 'bool operator!=(const QCborArray &lhs, const
    QCborValueConstRef &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#operator!=

    Parameters
    ----------

    rhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.
    """
    #  bool operator!=(const QCborArray &lhs, const QCborValueConstRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK10QCborArrayRK18QCborValueConstRef',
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
  def __lt__(self, rhs: QCborArray) -> bool:
    """
    Calls Qt's 'bool operator<(const QCborArray &lhs, const QCborArray
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#operator<

    Parameters
    ----------

    rhs : QCborArray
      Passed on as a value: Qt reads the C++ QCborArray, which stays Python's
      own.
    """
    #  bool operator<(const QCborArray &lhs, const QCborArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK10QCborArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValue)
  def __lt__(self, rhs: QCborValue) -> bool:
    """
    Calls Qt's 'bool operator<(const QCborArray &lhs, const QCborValue
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#operator<

    Parameters
    ----------

    rhs : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  bool operator<(const QCborArray &lhs, const QCborValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK10QCborArrayRK10QCborValue',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValueConstRef)
  def __lt__(self, rhs: QCborValueConstRef) -> bool:
    """
    Calls Qt's 'bool operator<(const QCborArray &lhs, const
    QCborValueConstRef &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#operator<

    Parameters
    ----------

    rhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.
    """
    #  bool operator<(const QCborArray &lhs, const QCborValueConstRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK10QCborArrayRK18QCborValueConstRef',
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
  def __gt__(self, rhs: QCborArray) -> bool:
    """
    Calls Qt's 'bool operator>(const QCborArray &lhs, const QCborArray
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#operator>

    Parameters
    ----------

    rhs : QCborArray
      Passed on as a value: Qt reads the C++ QCborArray, which stays Python's
      own.
    """
    #  bool operator>(const QCborArray &lhs, const QCborArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK10QCborArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValue)
  def __gt__(self, rhs: QCborValue) -> bool:
    """
    Calls Qt's 'bool operator>(const QCborArray &lhs, const QCborValue
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#operator>

    Parameters
    ----------

    rhs : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  bool operator>(const QCborArray &lhs, const QCborValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK10QCborArrayRK10QCborValue',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValueConstRef)
  def __gt__(self, rhs: QCborValueConstRef) -> bool:
    """
    Calls Qt's 'bool operator>(const QCborArray &lhs, const
    QCborValueConstRef &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#operator>

    Parameters
    ----------

    rhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.
    """
    #  bool operator>(const QCborArray &lhs, const QCborValueConstRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK10QCborArrayRK18QCborValueConstRef',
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
  def __le__(self, rhs: QCborArray) -> bool:
    """
    Calls Qt's 'bool operator<=(const QCborArray &lhs, const QCborArray
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#operator<=

    Parameters
    ----------

    rhs : QCborArray
      Passed on as a value: Qt reads the C++ QCborArray, which stays Python's
      own.
    """
    #  bool operator<=(const QCborArray &lhs, const QCborArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK10QCborArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValue)
  def __le__(self, rhs: QCborValue) -> bool:
    """
    Calls Qt's 'bool operator<=(const QCborArray &lhs, const QCborValue
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#operator<=

    Parameters
    ----------

    rhs : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  bool operator<=(const QCborArray &lhs, const QCborValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK10QCborArrayRK10QCborValue',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValueConstRef)
  def __le__(self, rhs: QCborValueConstRef) -> bool:
    """
    Calls Qt's 'bool operator<=(const QCborArray &lhs, const
    QCborValueConstRef &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#operator<=

    Parameters
    ----------

    rhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.
    """
    #  bool operator<=(const QCborArray &lhs, const QCborValueConstRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK10QCborArrayRK18QCborValueConstRef',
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
  def __ge__(self, rhs: QCborArray) -> bool:
    """
    Calls Qt's 'bool operator>=(const QCborArray &lhs, const QCborArray
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#operator>=

    Parameters
    ----------

    rhs : QCborArray
      Passed on as a value: Qt reads the C++ QCborArray, which stays Python's
      own.
    """
    #  bool operator>=(const QCborArray &lhs, const QCborArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK10QCborArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValue)
  def __ge__(self, rhs: QCborValue) -> bool:
    """
    Calls Qt's 'bool operator>=(const QCborArray &lhs, const QCborValue
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#operator>=

    Parameters
    ----------

    rhs : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  bool operator>=(const QCborArray &lhs, const QCborValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK10QCborArrayRK10QCborValue',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValueConstRef)
  def __ge__(self, rhs: QCborValueConstRef) -> bool:
    """
    Calls Qt's 'bool operator>=(const QCborArray &lhs, const
    QCborValueConstRef &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#operator>=

    Parameters
    ----------

    rhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.
    """
    #  bool operator>=(const QCborArray &lhs, const QCborValueConstRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK10QCborArrayRK18QCborValueConstRef',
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
    Notes what was given, for Qt's 'QCborArray::QCborArray()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#QCborArray
    """
    #  QCborArray::QCborArray()
    self._noteCreation(QCborArray, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QCborArrayC1Ev',
    ))

  @overload(list)
  @overload(tuple)
  def __init__(self, args: Union[list, tuple]) -> None:
    """
    Does what Qt's 'QCborArray::QCborArray(std::initializer_list<QCborValue>
    args)' does, 'QCborArray([1, "a", None, [2.5]])': a new QCborArray with
    each value put in at the end, at once. Written by hand on 2026-12-22.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#QCborArray-1

    Parameters
    ----------

    args : Union[list, tuple]
      The values: what C++ makes a QCborValue of by itself, None for null,
      and bytes, dicts, lists and tuples of such values.

    Raises
    ------

    TypeException
      One of them is no such value.
    """
    from . import QCborValue
    values = [ContainerPart._valueFor(QCborValue, 'args', one)
              for one in args]
    #  QCborArray::QCborArray(), and what Qt's own constructor of a list does
    self._noteCreation(QCborArray, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QCborArrayC1Ev',
    ))
    for one in values:
      QCborArray.append(self, one)

  @overload(THIS)
  def __init__(self, other: QCborArray) -> None:
    """
    Calls Qt's 'QCborArray::QCborArray(const QCborArray &other)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#QCborArray

    Parameters
    ----------

    other : QCborArray
      Passed on as a value: Qt reads the C++ QCborArray, which stays Python's
      own.
    """
    #  QCborArray::QCborArray(const QCborArray &other)
    self._noteCreation(QCborArray, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QCborArrayC1ERKS_', self._valueOf(other),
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
  def swap(self, other: QCborArray) -> None:
    """
    Calls Qt's 'void QCborArray::swap(QCborArray &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#swap

    Parameters
    ----------

    other : QCborArray
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QCborArray::swap(QCborArray &other)
    self.uglySide.call(
        'ritual_ZN10QCborArray4swapERS_', self._valueOf(other),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QCborArray::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#clear
    """
    #  void QCborArray::clear()
    self.uglySide.call('ritual_ZN10QCborArray5clearEv')

  @overload(int, QCborValue)
  def insert(self, i: int, value: QCborValue) -> None:
    """
    Calls Qt's 'void QCborArray::insert(qsizetype i, const QCborValue
    &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#insert

    Parameters
    ----------

    i : int
      Passed on as it is.

    value : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.

    Raises
    ------

    IndexError
      'i' is below -1, where C++ asks no more.

    MemoryError
      'i' is so far past the end that the values Qt fills the place up to
      with take more memory than the system has, where C++ ends the program.
    """
    #  void QCborArray::insert(qsizetype i, const QCborValue &value)
    if i < -1:
      infoSpec = """A QCborArray takes -1 for its end, and no place below:
      %d."""
      raise IndexError(' '.join((infoSpec % i).split()))
    if i > self.size() and not Rituals.callFrom(
        'QtCore', 'ritual_cute_cbor_array_room', i + 1):
      infoSpec = """Qt would fill this QCborArray of %d with undefined
      values up to place %d, and there is no room for so many: C++ ends the
      program there."""
      raise MemoryError(' '.join((infoSpec % (self.size(), i)).split()))
    self.uglySide.call(
        'ritual_ZN10QCborArray6insertExRK10QCborValue',
        i, self._valueOf(value),
    )

  @overload(Iterator, QCborValue)
  def insert(self, before: Iterator, value: QCborValue) -> Iterator:
    """
    Calls Qt's 'iterator QCborArray::insert(iterator before, const QCborValue
    &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#insert

    Parameters
    ----------

    before : Iterator
      Passed on as a value: Qt reads the C++ QCborArray::Iterator, which
      stays Python's own.

    value : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.

    Returns
    -------

    Iterator
      A new cute QCborArray::Iterator around the copy Qt gave back. Python
      owns it.

    Raises
    ------

    ValueError
      'before' stands in another QCborArray, or in none.

    IndexError
      The QCborArray has no place where 'before' stands: past its end, or
      before the first, where C++ would write without a look.
    """
    #  iterator QCborArray::insert(iterator before, const QCborValue &value)
    before._placeIn(self, 1)
    address = self.uglySide.call(
        'ritual_ZN10QCborArray6insertENS_8IteratorERK10QCborValue',
        before._getBareSide().getAddress(), self._valueOf(value),
    )
    return QCborArray.Iterator._cuteIn(address, self)

  @overload(ConstIterator, QCborValue)
  def insert(self, before: ConstIterator, value: QCborValue) -> Iterator:
    """
    Calls Qt's 'iterator QCborArray::insert(const_iterator before, const
    QCborValue &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#insert

    Parameters
    ----------

    before : ConstIterator
      Passed on as a value: Qt reads the C++ QCborArray::ConstIterator, which
      stays Python's own.

    value : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.

    Returns
    -------

    Iterator
      A new cute QCborArray::Iterator around the copy Qt gave back. Python
      owns it.

    Raises
    ------

    ValueError
      'before' stands in another QCborArray, or in none.

    IndexError
      The QCborArray has no place where 'before' stands: past its end, or
      before the first, where C++ would write without a look.
    """
    #  iterator QCborArray::insert(const_iterator before, const QCborValue
    #      &value)
    before._placeIn(self, 1)
    address = self.uglySide.call(
        'ritual_ZN10QCborArray6insertENS_13ConstIteratorERK10QCborValue',
        before._getBareSide().getAddress(), self._valueOf(value),
    )
    return QCborArray.Iterator._cuteIn(address, self)

  @overload(QCborValue)
  def prepend(self, value: QCborValue) -> None:
    """
    Calls Qt's 'void QCborArray::prepend(const QCborValue &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#prepend

    Parameters
    ----------

    value : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  void QCborArray::prepend(const QCborValue &value)
    self.uglySide.call(
        'ritual_ZN10QCborArray7prependERK10QCborValue', self._valueOf(value),
    )

  @overload(QCborValue)
  def append(self, value: QCborValue) -> None:
    """
    Calls Qt's 'void QCborArray::append(const QCborValue &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#append

    Parameters
    ----------

    value : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  void QCborArray::append(const QCborValue &value)
    self.uglySide.call(
        'ritual_ZN10QCborArray6appendERK10QCborValue', self._valueOf(value),
    )

  @overload(ConstIterator)
  def extract(self, it: ConstIterator) -> QCborValue:
    """
    Calls Qt's 'QCborValue QCborArray::extract(ConstIterator it)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#extract

    Parameters
    ----------

    it : ConstIterator
      Passed on as a value: Qt reads the C++ QCborArray::ConstIterator, which
      stays Python's own.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      'it' stands in another QCborArray, or in none.

    IndexError
      The QCborArray holds no value where 'it' stands: at its end, past it,
      or before the first, where C++ would read and write without a look.
    """
    #  QCborValue QCborArray::extract(ConstIterator it)
    it._placeIn(self)
    address = self.uglySide.call(
        'ritual_ZN10QCborArray7extractENS_13ConstIteratorE',
        it._getBareSide().getAddress(),
    )
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  @overload(Iterator)
  def extract(self, it: Iterator) -> QCborValue:
    """
    Calls Qt's 'QCborValue QCborArray::extract(Iterator it)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#extract

    Parameters
    ----------

    it : Iterator
      Passed on as a value: Qt reads the C++ QCborArray::Iterator, which
      stays Python's own.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      'it' stands in another QCborArray, or in none.

    IndexError
      The QCborArray holds no value where 'it' stands: at its end, past it,
      or before the first, where C++ would read and write without a look.
    """
    #  QCborValue QCborArray::extract(Iterator it)
    it._placeIn(self)
    address = self.uglySide.call(
        'ritual_ZN10QCborArray7extractENS_8IteratorE',
        it._getBareSide().getAddress(),
    )
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  @overload(int)
  def removeAt(self, i: int) -> None:
    """
    Calls Qt's 'void QCborArray::removeAt(qsizetype i)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#removeAt

    Parameters
    ----------

    i : int
      Passed on as it is.

    Raises
    ------

    IndexError
      The array has no such place: Qt would end the program.
    """
    #  void QCborArray::removeAt(qsizetype i)
    self._placeAt(i, self.size())
    self.uglySide.call('ritual_ZN10QCborArray8removeAtEx', i)

  @overload(int)
  def takeAt(self, i: int) -> QCborValue:
    """
    Calls Qt's 'QCborValue QCborArray::takeAt(qsizetype i)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#takeAt

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      The array has no such place: Qt would end the program.
    """
    #  QCborValue QCborArray::takeAt(qsizetype i)
    self._placeAt(i, self.size())
    address = self.uglySide.call('ritual_ZN10QCborArray6takeAtEx', i)
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  def removeFirst(self) -> None:
    """
    Calls Qt's 'void QCborArray::removeFirst()'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#removeFirst

    Raises
    ------

    IndexError
      The array is empty: Qt would end the program.
    """
    #  void QCborArray::removeFirst()
    self._placeAt(0, self.size())
    self.uglySide.call('ritual_ZN10QCborArray11removeFirstEv')

  def removeLast(self) -> None:
    """
    Calls Qt's 'void QCborArray::removeLast()'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#removeLast

    Raises
    ------

    IndexError
      The array is empty: Qt would end the program.
    """
    #  void QCborArray::removeLast()
    self._placeAt(0, self.size())
    self.uglySide.call('ritual_ZN10QCborArray10removeLastEv')

  def takeFirst(self) -> QCborValue:
    """
    Calls Qt's 'QCborValue QCborArray::takeFirst()'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#takeFirst

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      The array is empty: Qt would end the program.
    """
    #  QCborValue QCborArray::takeFirst()
    self._placeAt(0, self.size())
    address = self.uglySide.call('ritual_ZN10QCborArray9takeFirstEv')
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  def takeLast(self) -> QCborValue:
    """
    Calls Qt's 'QCborValue QCborArray::takeLast()'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#takeLast

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      The array is empty: Qt would end the program.
    """
    #  QCborValue QCborArray::takeLast()
    self._placeAt(0, self.size())
    address = self.uglySide.call('ritual_ZN10QCborArray8takeLastEv')
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  def begin(self) -> Iterator:
    """
    Calls Qt's 'iterator QCborArray::begin()'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#begin

    Returns
    -------

    Iterator
      A new cute QCborArray::Iterator around the copy Qt gave back. Python
      owns it.
    """
    #  iterator QCborArray::begin()
    address = self.uglySide.call('ritual_ZN10QCborArray5beginEv')
    return QCborArray.Iterator._cuteIn(address, self)

  def end(self) -> Iterator:
    """
    Calls Qt's 'iterator QCborArray::end()'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#end

    Returns
    -------

    Iterator
      A new cute QCborArray::Iterator around the copy Qt gave back. Python
      owns it.
    """
    #  iterator QCborArray::end()
    address = self.uglySide.call('ritual_ZN10QCborArray3endEv')
    return QCborArray.Iterator._cuteIn(address, self)

  @overload(Iterator)
  def erase(self, it: Iterator) -> Iterator:
    """
    Calls Qt's 'iterator QCborArray::erase(iterator it)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#erase

    Parameters
    ----------

    it : Iterator
      Passed on as a value: Qt reads the C++ QCborArray::Iterator, which
      stays Python's own.

    Returns
    -------

    Iterator
      A new cute QCborArray::Iterator around the copy Qt gave back. Python
      owns it.

    Raises
    ------

    ValueError
      'it' stands in another QCborArray, or in none.

    IndexError
      The QCborArray holds no value where 'it' stands: at its end, past it,
      or before the first, where C++ would read and write without a look.
    """
    #  iterator QCborArray::erase(iterator it)
    it._placeIn(self)
    address = self.uglySide.call(
        'ritual_ZN10QCborArray5eraseENS_8IteratorE',
        it._getBareSide().getAddress(),
    )
    return QCborArray.Iterator._cuteIn(address, self)

  @overload(ConstIterator)
  def erase(self, it: ConstIterator) -> Iterator:
    """
    Calls Qt's 'iterator QCborArray::erase(const_iterator it)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#erase

    Parameters
    ----------

    it : ConstIterator
      Passed on as a value: Qt reads the C++ QCborArray::ConstIterator, which
      stays Python's own.

    Returns
    -------

    Iterator
      A new cute QCborArray::Iterator around the copy Qt gave back. Python
      owns it.

    Raises
    ------

    ValueError
      'it' stands in another QCborArray, or in none.

    IndexError
      The QCborArray holds no value where 'it' stands: at its end, past it,
      or before the first, where C++ would read and write without a look.
    """
    #  iterator QCborArray::erase(const_iterator it)
    it._placeIn(self)
    address = self.uglySide.call(
        'ritual_ZN10QCborArray5eraseENS_13ConstIteratorE',
        it._getBareSide().getAddress(),
    )
    return QCborArray.Iterator._cuteIn(address, self)

  @overload(QCborValue)
  def push_back(self, t: QCborValue) -> None:
    """
    Calls Qt's 'void QCborArray::push_back(const QCborValue &t)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#push_back

    Parameters
    ----------

    t : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  void QCborArray::push_back(const QCborValue &t)
    self.uglySide.call(
        'ritual_ZN10QCborArray9push_backERK10QCborValue', self._valueOf(t),
    )

  @overload(QCborValue)
  def push_front(self, t: QCborValue) -> None:
    """
    Calls Qt's 'void QCborArray::push_front(const QCborValue &t)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#push_front

    Parameters
    ----------

    t : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  void QCborArray::push_front(const QCborValue &t)
    self.uglySide.call(
        'ritual_ZN10QCborArray10push_frontERK10QCborValue', self._valueOf(t),
    )

  def pop_front(self) -> None:
    """
    Calls Qt's 'void QCborArray::pop_front()'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#pop_front

    Raises
    ------

    IndexError
      The array is empty, where Qt reads what is not there.
    """
    #  void QCborArray::pop_front()
    QCborArray.removeFirst(self)

  def pop_back(self) -> None:
    """
    Calls Qt's 'void QCborArray::pop_back()'.

    Qt's own words: https://doc.qt.io/qt-6/qcborarray.html#pop_back

    Raises
    ------

    IndexError
      The array is empty, where Qt reads what is not there.
    """
    #  void QCborArray::pop_back()
    QCborArray.removeLast(self)
