"""
QCborMap binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qcbormap.h, Qt 6.12.0. Changes made here are lost, save '__iter__',
#  'asKeyValueRange', 'begin', 'cbegin', 'cend', 'constBegin', 'constEnd',
#  'constFind', 'constKeyValueBegin', 'constKeyValueEnd', 'end', 'erase',
#  'find', 'insert', 'keyValueBegin', 'keyValueEnd', written by hand on
#  2026-12-05 (the key-value ones again on 2026-12-12, and what each iterator
#  holds), 'key_value_iterator', 'const_key_value_iterator',
#  'Iterator.keyRef', 'Iterator.value', 'Iterator.__add__',
#  'Iterator.__sub__', 'Iterator.__init__', 'ConstIterator.keyRef',
#  'ConstIterator.value', 'ConstIterator.__add__', 'ConstIterator.__sub__',
#  'ConstIterator.__init__', written by hand on 2026-12-12, and '__len__',
#  '__reversed__', written by hand on 2026-12-17, and 'const_iterator',
#  'iterator', written by hand on 2026-12-17, and 'ConstIterator.__init__',
#  'ConstIterator.__ge__', 'ConstIterator.__le__', 'ConstIterator.__gt__',
#  'ConstIterator.__lt__', 'ConstIterator.__ne__', 'ConstIterator.__eq__',
#  'ConstIterator.__sub__', 'ConstIterator.__add__',
#  'ConstIterator.__isub__', 'ConstIterator.__iadd__', 'Iterator.__init__',
#  'Iterator.__ge__', 'Iterator.__le__', 'Iterator.__gt__',
#  'Iterator.__lt__', 'Iterator.__ne__', 'Iterator.__eq__',
#  'Iterator.__sub__', 'Iterator.__add__', 'Iterator.__isub__',
#  'Iterator.__iadd__', 'erase', 'extract', 'ConstIterator', 'Iterator',
#  written by hand on 2026-12-18, and '__init__', '__setitem__',
#  '__implicit_from__', '__doc__', written by hand on 2026-12-22, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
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
from . import QHash, QList, QMap, QMultiHash, Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Iterable, Iterator, List, Never, Optional, Tuple

  from . import QCborValue, QCborValueConstRef, QCborValueRef, QJsonObject
  from . import QLatin1String, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCborValue = WAIT['QCborValue']
  QCborValueConstRef = WAIT['QCborValueConstRef']
  QJsonObject = WAIT['QJsonObject']
  QLatin1String = WAIT['QLatin1String']
  QVariant = WAIT['QVariant']


class QCborMap(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCborMap: a plain Python object standing in front of
  one C++ QCborMap.

  C++ hands a QCborMap around as a copy, so every C++ QCborMap behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCborMap that has a ritual and that Python can call
  so far, 43 names in all: 'swap', 'toCborValue', 'size', 'isEmpty', 'clear',
  'keys', 'value', '__getitem__', 'take', 'remove', 'contains', 'compare',
  'begin', 'constBegin', 'cbegin', 'end', 'constEnd', 'cend', 'erase',
  'extract', 'empty', 'find', 'constFind', 'insert', 'fromVariantMap',
  'fromVariantHash', 'fromJsonObject', 'toVariantMap', 'toVariantHash',
  'toJsonObject', '__eq__', '__ne__', '__lt__', '__gt__', '__le__', '__ge__',
  'comparesEqual_helper', 'compareThreeWay_helper', 'keyValueBegin',
  'keyValueEnd', 'constKeyValueBegin', 'constKeyValueEnd',
  'asKeyValueRange'. 'map[key] = value' is written by hand. It can be made
  from Python, in 4 ways, of a dict of values too; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCborMap::QCborMap(QCborMap &&other)': takes a type Python has no
    way to hand over yet.
  - Qt's 'QCborMap &QCborMap::operator=(const QCborMap &other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QCborMap &QCborMap::operator=(QCborMap &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QCborMap::~QCborMap()': the destructor: Python removes its C++
    QCborMap by it, and has no other use for it.
  - Qt's 'QCborValueRef QCborMap::operator[](qint64 key)': takes in Python
    what 'const QCborValue QCborMap::operator[](qint64 key) const' takes.
  - Qt's 'QCborValueRef QCborMap::operator[](QLatin1StringView key)': takes
    in Python what 'const QCborValue QCborMap::operator[](QLatin1StringView
    key) const' takes.
  - Qt's 'QCborValueRef QCborMap::operator[](const QString &key)': takes in
    Python what 'const QCborValue QCborMap::operator[](const QString &key)
    const' takes.
  - Qt's 'QCborValueRef QCborMap::operator[](const QCborValue &key)': takes
    in Python what 'const QCborValue QCborMap::operator[](const QCborValue
    &key) const' takes.
  - Qt's 'const_iterator QCborMap::begin() const': takes in Python what
    'iterator QCborMap::begin()' takes.
  - Qt's 'const_iterator QCborMap::end() const': takes in Python what
    'iterator QCborMap::end()' takes.
  - Qt's 'const_key_value_iterator QCborMap::keyValueBegin() const': takes
    in Python what 'key_value_iterator QCborMap::keyValueBegin()' takes.
  - Qt's 'const_key_value_iterator QCborMap::keyValueEnd() const': takes in
    Python what 'key_value_iterator QCborMap::keyValueEnd()' takes.
  - Qt's 'QtPrivate::QKeyValueRange<const QCborMap &>
    QCborMap::asKeyValueRange() const': takes in Python what
    'QtPrivate::QKeyValueRange<QCborMap &> QCborMap::asKeyValueRange()'
    takes.
  - Qt's 'QtPrivate::QKeyValueRange<QCborMap &> QCborMap::asKeyValueRange()'
    gives a range of Qt's private namespace, which no ritual on Qt's
    public API reads: 'asKeyValueRange' is written by hand, walking what
    the range walks, 'keyValueBegin()' to 'keyValueEnd()'.
  - Qt's 'const_iterator QCborMap::find(qint64 key) const': takes in Python
    what 'iterator QCborMap::find(qint64 key)' takes.
  - Qt's 'const_iterator QCborMap::find(QLatin1StringView key) const': takes
    in Python what 'iterator QCborMap::find(QLatin1StringView key)' takes.
  - Qt's 'const_iterator QCborMap::find(const QString &key) const': takes in
    Python what 'iterator QCborMap::find(const QString &key)' takes.
  - Qt's 'const_iterator QCborMap::find(const QCborValue &key) const': takes
    in Python what 'iterator QCborMap::find(const QCborValue &key)' takes.
  - Qt's 'iterator QCborMap::insert(value_type v)': takes a type Python has
    no way to hand over yet.
  - Qt's 'QCborMap QCborMap::fromJsonObject(QJsonObject &&o)': takes a type
    Python has no way to hand over yet.
  - Qt's 'bool operator==(const QCborValue &lhs, const QCborMap &rhs)': takes
    in Python what 'bool operator==(const QCborMap &lhs, const QCborValue
    &rhs)' takes.
  - Qt's 'bool operator!=(const QCborValue &lhs, const QCborMap &rhs)': takes
    in Python what 'bool operator!=(const QCborMap &lhs, const QCborValue
    &rhs)' takes.
  - Qt's 'bool operator<(const QCborValue &lhs, const QCborMap &rhs)': takes
    in Python what 'bool operator>(const QCborMap &lhs, const QCborValue
    &rhs)' takes.
  - Qt's 'bool operator>(const QCborValue &lhs, const QCborMap &rhs)': takes
    in Python what 'bool operator<(const QCborMap &lhs, const QCborValue
    &rhs)' takes.
  - Qt's 'bool operator<=(const QCborValue &lhs, const QCborMap &rhs)': takes
    in Python what 'bool operator>=(const QCborMap &lhs, const QCborValue
    &rhs)' takes.
  - Qt's 'bool operator>=(const QCborValue &lhs, const QCborMap &rhs)': takes
    in Python what 'bool operator<=(const QCborMap &lhs, const QCborValue
    &rhs)' takes.
  - Qt's 'bool operator==(const QCborValueConstRef &lhs, const QCborMap
    &rhs)': takes in Python what 'bool operator==(const QCborMap &lhs, const
    QCborValueConstRef &rhs)' takes.
  - Qt's 'bool operator!=(const QCborValueConstRef &lhs, const QCborMap
    &rhs)': takes in Python what 'bool operator!=(const QCborMap &lhs, const
    QCborValueConstRef &rhs)' takes.
  - Qt's 'bool operator<(const QCborValueConstRef &lhs, const QCborMap
    &rhs)': takes in Python what 'bool operator>(const QCborMap &lhs, const
    QCborValueConstRef &rhs)' takes.
  - Qt's 'bool operator>(const QCborValueConstRef &lhs, const QCborMap
    &rhs)': takes in Python what 'bool operator<(const QCborMap &lhs, const
    QCborValueConstRef &rhs)' takes.
  - Qt's 'bool operator<=(const QCborValueConstRef &lhs, const QCborMap
    &rhs)': takes in Python what 'bool operator>=(const QCborMap &lhs, const
    QCborValueConstRef &rhs)' takes.
  - Qt's 'bool operator>=(const QCborValueConstRef &lhs, const QCborMap
    &rhs)': takes in Python what 'bool operator<=(const QCborMap &lhs, const
    QCborValueConstRef &rhs)' takes.

  What has no ritual
  ------------------

  4 of the 123 functions Qt declares: 2 a template; 2 not a gap.

  What to expect
  --------------

  - The C++ QCborMap is created at the first use, not by 'QCborMap(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCborMap back gives a copy the ritual made for
    Python, in a new cute QCborMap.
  - Qt's 'keyValueBegin', 'keyValueEnd', 'constKeyValueBegin' and
    'constKeyValueEnd' are written by hand: each gives a cute
    'QCborMap.key_value_iterator' or 'QCborMap.const_key_value_iterator',
    Qt's QKeyValueIterator on the map's own iterators, with 'base()',
    '==', '!=' and 'for key, value in it', on rituals written by hand. It
    holds the map. 'asKeyValueRange' walks the pairs as Qt's range does:
    'for key, value in map.asKeyValueRange()'.
  """

  #  The classes Qt writes inside QCborMap, each a class in here as in C++.

  class ConstIterator(ContainerPart, metaclass=MetaCute):
    """
    The cute side of Qt's QCborMap::ConstIterator: a plain Python object
    standing in front of one C++ QCborMap::ConstIterator.

    C++ hands a QCborMap::ConstIterator around as a copy, so every C++
    QCborMap::ConstIterator behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QCborMap::ConstIterator that has a ritual and that
    Python can call so far, 13 names in all: 'key', 'keyRef', 'value',
    '__iadd__', '__isub__', '__add__', '__sub__', '__eq__', '__ne__',
    '__lt__', '__gt__', '__le__', '__ge__'. It can be made from Python, in 2
    ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCborMap::ConstIterator::~ConstIterator()': the destructor:
      Python removes its C++ QCborMap::ConstIterator by it, and has no other
      use for it.
    - Qt's 'ConstIterator &QCborMap::ConstIterator::operator=(const
      ConstIterator &other)': assignment: Python binds a name and has no
      operator for it.
    - Qt's 'value_type QCborMap::ConstIterator::operator*() const': an
      operator Python has no name for.
    - Qt's 'value_type QCborMap::ConstIterator::operator[](qsizetype j)
      const': gives a type Python has no way to take yet.
    - Qt's 'const QCborValueConstRef *QCborMap::ConstIterator::operator->()
      const': an operator Python has no name for.
    - Qt's 'ConstIterator &QCborMap::ConstIterator::operator++()': an
      operator Python has no name for.
    - Qt's 'ConstIterator QCborMap::ConstIterator::operator++(int a0)': an
      operator Python has no name for.
    - Qt's 'ConstIterator &QCborMap::ConstIterator::operator--()': an
      operator Python has no name for.
    - Qt's 'ConstIterator QCborMap::ConstIterator::operator--(int a0)': an
      operator Python has no name for.

    What has no ritual
    ------------------

    4 of the 29 functions Qt declares: 4 not a gap.

    What to expect
    --------------

    - The C++ QCborMap::ConstIterator is created by
      'QCborMap::ConstIterator(...)' at once where it is handed a cute
      object, a list, a map or memory, which Qt reads as it is then, as C++
      does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCborMap::ConstIterator back gives a copy the
      ritual made for Python, in a new cute QCborMap::ConstIterator.
    - It stands in the QCborMap it was taken from, which it holds, and is
      looked for in it before each use that reads or writes at its place:
      where the QCborMap has no pair there, as at its end, each such use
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
    __qt_class__ = 'QCborMap::ConstIterator'

    #  The rituals that look where one stands in its container; see
    #  'ContainerPart'.
    __find_rituals__ = {
        'QCborMap': 'ritual_cute_cbor_map_const_iterator_find',
    }

    #  What C++ makes a QCborMap::ConstIterator of, unasked, where a
    #  QCborMap::ConstIterator is taken: the one argument of each constructor
    #  Qt does not declare 'explicit'. A call given one of these where a
    #  QCborMap::ConstIterator is taken makes one of it; see 'CuteSpace'.
    __implicit_from__ = ('QCborValueConstRef',)

    #  Qt's '~QCborMap::ConstIterator()'. Naming it makes this a value class:
    #  Python owns every C++ QCborMap::ConstIterator behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN8QCborMap13ConstIteratorD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def key(self) -> QCborValue:
      """
      Calls Qt's 'QCborValue QCborMap::ConstIterator::key() const'.

      Qt's own words: https://doc.qt.io/qt-6/qcbormap-constiterator.html#key

      Returns
      -------

      QCborValue
        A new cute QCborValue around the copy Qt gave back. Python owns it.
      """
      #  QCborValue QCborMap::ConstIterator::key() const
      address = self.uglySide.call(
          'ritual_ZNK8QCborMap13ConstIterator3keyEv',
      )
      from . import QCborValue
      return QCborValue._cuteOwning(address)

    def keyRef(self) -> QCborValueConstRef:
      """
      Calls Qt's 'QCborValueConstRef QCborMap::ConstIterator::keyRef()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcbormap-constiterator.html#keyRef

      Returns
      -------

      QCborValueConstRef
        A new cute QCborValueConstRef around the copy Qt gave back. Python
        owns it, and it holds the QCborMap this iterator holds, which it
        stands in.
      """
      #  QCborValueConstRef QCborMap::ConstIterator::keyRef() const
      address = self.uglySide.call(
          'ritual_ZNK8QCborMap13ConstIterator6keyRefEv',
      )
      from . import QCborValueConstRef
      ref = QCborValueConstRef._cuteOwning(address)
      ref._standOn(*(self.__stands_on__ or ()))
      return ref

    def value(self) -> QCborValueConstRef:
      """
      Calls Qt's 'QCborValueConstRef QCborMap::ConstIterator::value() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcbormap-constiterator.html#value

      Returns
      -------

      QCborValueConstRef
        A new cute QCborValueConstRef around the copy Qt gave back. Python
        owns it, and it holds the QCborMap this iterator holds, which it
        stands in.
      """
      #  QCborValueConstRef QCborMap::ConstIterator::value() const
      address = self.uglySide.call(
          'ritual_ZNK8QCborMap13ConstIterator5valueEv',
      )
      from . import QCborValueConstRef
      ref = QCborValueConstRef._cuteOwning(address)
      ref._standOn(*(self.__stands_on__ or ()))
      return ref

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
      Gives a new QCborMap::ConstIterator made by Qt's copy constructor: a
      C++ QCborMap::ConstIterator of its own, which Python owns, holding what
      this one holds.
      """
      return QCborMap.ConstIterator(self)

    def __deepcopy__(self, memo: dict) -> ConstIterator:
      """As '__copy__': C++ copies a QCborMap::ConstIterator whole."""
      return QCborMap.ConstIterator(self)

    @overload(int)
    def __iadd__(self, j: int) -> QCborMap.ConstIterator:
      """
      Calls Qt's 'ConstIterator
      &QCborMap::ConstIterator::operator+=(qsizetype j)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcbormap-constiterator.html#operator+=

      Parameters
      ----------

      j : int
        Passed on as it is.
      """
      #  ConstIterator &QCborMap::ConstIterator::operator+=(qsizetype j)
      self._getBareSide().call('ritual_ZN8QCborMap13ConstIteratorpLEx', j)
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
    def __isub__(self, j: int) -> QCborMap.ConstIterator:
      """
      Calls Qt's 'ConstIterator
      &QCborMap::ConstIterator::operator-=(qsizetype j)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcbormap-constiterator.html#operator-=

      Parameters
      ----------

      j : int
        Passed on as it is.
      """
      #  ConstIterator &QCborMap::ConstIterator::operator-=(qsizetype j)
      self._getBareSide().call('ritual_ZN8QCborMap13ConstIteratormIEx', j)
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
    def __add__(self, j: int) -> QCborMap.ConstIterator:
      """
      Calls Qt's 'ConstIterator QCborMap::ConstIterator::operator+(qsizetype
      j) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcbormap-constiterator.html#operator+

      Parameters
      ----------

      j : int
        Passed on as it is.

      Returns
      -------

      QCborMap.ConstIterator
        A new cute QCborMap::ConstIterator around the copy Qt gave back.
        Python owns it, and it holds the QCborMap this one holds.
      """
      #  ConstIterator QCborMap::ConstIterator::operator+(qsizetype j) const
      address = self._getBareSide().call(
          'ritual_ZNK8QCborMap13ConstIteratorplEx', j,
      )
      iterator = QCborMap.ConstIterator._cuteOwning(address)
      iterator._standOn(*(self.__stands_on__ or ()))
      return iterator

    @overload.fallback
    def __add__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __sub__(self, j: int) -> QCborMap.ConstIterator:
      """
      Calls Qt's 'ConstIterator QCborMap::ConstIterator::operator-(qsizetype
      j) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcbormap-constiterator.html#operator-

      Parameters
      ----------

      j : int
        Passed on as it is.

      Returns
      -------

      QCborMap.ConstIterator
        A new cute QCborMap::ConstIterator around the copy Qt gave back.
        Python owns it, and it holds the QCborMap this one holds.
      """
      #  ConstIterator QCborMap::ConstIterator::operator-(qsizetype j) const
      address = self._getBareSide().call(
          'ritual_ZNK8QCborMap13ConstIteratormiEx', j,
      )
      iterator = QCborMap.ConstIterator._cuteOwning(address)
      iterator._standOn(*(self.__stands_on__ or ()))
      return iterator

    @overload(THIS)
    def __sub__(self, j: QCborMap.ConstIterator) -> int:
      """
      Calls Qt's 'qsizetype QCborMap::ConstIterator::operator-(ConstIterator
      j) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcbormap-constiterator.html#operator-

      Parameters
      ----------

      j : QCborMap.ConstIterator
        Passed on as a value: Qt reads the C++ QCborMap::ConstIterator, which
        stays Python's own.
      """
      #  qsizetype QCborMap::ConstIterator::operator-(ConstIterator j) const
      return self._getBareSide().call(
          'ritual_ZNK8QCborMap13ConstIteratormiES0_',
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
    def __eq__(self, rhs: QCborMap.ConstIterator) -> bool:
      """
      Calls Qt's 'bool operator==(const ConstIterator &lhs, const
      ConstIterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcbormap-constiterator.html#operator==

      Parameters
      ----------

      rhs : QCborMap.ConstIterator
        Passed on as a value: Qt reads the C++ QCborMap::ConstIterator, which
        stays Python's own.
      """
      #  bool operator==(const ConstIterator &lhs, const ConstIterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZeqRKN8QCborMap13ConstIteratorES2_',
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
    def __ne__(self, rhs: QCborMap.ConstIterator) -> bool:
      """
      Calls Qt's 'bool operator!=(const ConstIterator &lhs, const
      ConstIterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcbormap-constiterator.html#operator!=

      Parameters
      ----------

      rhs : QCborMap.ConstIterator
        Passed on as a value: Qt reads the C++ QCborMap::ConstIterator, which
        stays Python's own.
      """
      #  bool operator!=(const ConstIterator &lhs, const ConstIterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZneRKN8QCborMap13ConstIteratorES2_',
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
    def __lt__(self, rhs: QCborMap.ConstIterator) -> bool:
      """
      Calls Qt's 'bool operator<(const ConstIterator &lhs, const
      ConstIterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcbormap-constiterator.html#operator<

      Parameters
      ----------

      rhs : QCborMap.ConstIterator
        Passed on as a value: Qt reads the C++ QCborMap::ConstIterator, which
        stays Python's own.
      """
      #  bool operator<(const ConstIterator &lhs, const ConstIterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZltRKN8QCborMap13ConstIteratorES2_',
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
    def __gt__(self, rhs: QCborMap.ConstIterator) -> bool:
      """
      Calls Qt's 'bool operator>(const ConstIterator &lhs, const
      ConstIterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcbormap-constiterator.html#operator>

      Parameters
      ----------

      rhs : QCborMap.ConstIterator
        Passed on as a value: Qt reads the C++ QCborMap::ConstIterator, which
        stays Python's own.
      """
      #  bool operator>(const ConstIterator &lhs, const ConstIterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZgtRKN8QCborMap13ConstIteratorES2_',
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
    def __le__(self, rhs: QCborMap.ConstIterator) -> bool:
      """
      Calls Qt's 'bool operator<=(const ConstIterator &lhs, const
      ConstIterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcbormap-constiterator.html#operator<=

      Parameters
      ----------

      rhs : QCborMap.ConstIterator
        Passed on as a value: Qt reads the C++ QCborMap::ConstIterator, which
        stays Python's own.
      """
      #  bool operator<=(const ConstIterator &lhs, const ConstIterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZleRKN8QCborMap13ConstIteratorES2_',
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
    def __ge__(self, rhs: QCborMap.ConstIterator) -> bool:
      """
      Calls Qt's 'bool operator>=(const ConstIterator &lhs, const
      ConstIterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcbormap-constiterator.html#operator>=

      Parameters
      ----------

      rhs : QCborMap.ConstIterator
        Passed on as a value: Qt reads the C++ QCborMap::ConstIterator, which
        stays Python's own.
      """
      #  bool operator>=(const ConstIterator &lhs, const ConstIterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZgeRKN8QCborMap13ConstIteratorES2_',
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
      'QCborMap::ConstIterator::ConstIterator()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcbormap-constiterator.html#ConstIterator
      """
      #  QCborMap::ConstIterator::ConstIterator()
      self._noteCreation(QCborMap.ConstIterator, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN8QCborMap13ConstIteratorC1Ev',
      ))

    @overload(THIS)
    def __init__(self, a0: QCborMap.ConstIterator) -> None:
      """
      Notes what was given, for Qt's
      'QCborMap::ConstIterator::ConstIterator(const ConstIterator &a0)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcbormap-constiterator.html#ConstIterator

      Parameters
      ----------

      a0 : QCborMap.ConstIterator
        Passed on as a value: Qt reads the C++ QCborMap::ConstIterator, which
        stays Python's own.
      """
      #  QCborMap::ConstIterator::ConstIterator(const ConstIterator &a0)
      self._noteCreation(QCborMap.ConstIterator, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN8QCborMap13ConstIteratorC1ERKS0_',
          a0._getBareSide().getAddress(),
      ))
      #  The copy stands in the QCborMap the one copied stands in.
      self._standOn(*(a0.__stands_on__ or ()))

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
    The cute side of Qt's QCborMap::Iterator: a plain Python object standing
    in front of one C++ QCborMap::Iterator.

    C++ hands a QCborMap::Iterator around as a copy, so every C++
    QCborMap::Iterator behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QCborMap::Iterator that has a ritual and that
    Python can call so far, 13 names in all: 'key', 'keyRef', 'value',
    '__iadd__', '__isub__', '__add__', '__sub__', '__eq__', '__ne__',
    '__lt__', '__gt__', '__le__', '__ge__'. It can be made from Python, in 2
    ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCborMap::Iterator::~Iterator()': the destructor: Python removes
      its C++ QCborMap::Iterator by it, and has no other use for it.
    - Qt's 'Iterator &QCborMap::Iterator::operator=(const Iterator &other)':
      assignment: Python binds a name and has no operator for it.
    - Qt's 'value_type QCborMap::Iterator::operator*() const': an operator
      Python has no name for.
    - Qt's 'value_type QCborMap::Iterator::operator[](qsizetype j) const':
      gives a type Python has no way to take yet.
    - Qt's 'QCborValueRef *QCborMap::Iterator::operator->()': an operator
      Python has no name for.
    - Qt's 'const QCborValueConstRef *QCborMap::Iterator::operator->()
      const': an operator Python has no name for.
    - Qt's 'Iterator &QCborMap::Iterator::operator++()': an operator Python
      has no name for.
    - Qt's 'Iterator QCborMap::Iterator::operator++(int a0)': an operator
      Python has no name for.
    - Qt's 'Iterator &QCborMap::Iterator::operator--()': an operator Python
      has no name for.
    - Qt's 'Iterator QCborMap::Iterator::operator--(int a0)': an operator
      Python has no name for.
    - Qt's 'bool operator==(const Iterator &lhs, const ConstIterator &rhs)':
      names 'QCborMap::ConstIterator', which stands beside this class inside
      'QCborMap' and cannot be named from here.
    - Qt's 'bool operator!=(const Iterator &lhs, const ConstIterator &rhs)':
      names 'QCborMap::ConstIterator', which stands beside this class inside
      'QCborMap' and cannot be named from here.
    - Qt's 'bool operator<(const Iterator &lhs, const ConstIterator &rhs)':
      names 'QCborMap::ConstIterator', which stands beside this class inside
      'QCborMap' and cannot be named from here.
    - Qt's 'bool operator>(const Iterator &lhs, const ConstIterator &rhs)':
      names 'QCborMap::ConstIterator', which stands beside this class inside
      'QCborMap' and cannot be named from here.
    - Qt's 'bool operator<=(const Iterator &lhs, const ConstIterator &rhs)':
      names 'QCborMap::ConstIterator', which stands beside this class inside
      'QCborMap' and cannot be named from here.
    - Qt's 'bool operator>=(const Iterator &lhs, const ConstIterator &rhs)':
      names 'QCborMap::ConstIterator', which stands beside this class inside
      'QCborMap' and cannot be named from here.
    - Qt's 'bool operator==(const ConstIterator &lhs, const Iterator &rhs)':
      names 'QCborMap::ConstIterator', which stands beside this class inside
      'QCborMap' and cannot be named from here.
    - Qt's 'bool operator!=(const ConstIterator &lhs, const Iterator &rhs)':
      names 'QCborMap::ConstIterator', which stands beside this class inside
      'QCborMap' and cannot be named from here.
    - Qt's 'bool operator<(const ConstIterator &lhs, const Iterator &rhs)':
      names 'QCborMap::ConstIterator', which stands beside this class inside
      'QCborMap' and cannot be named from here.
    - Qt's 'bool operator>(const ConstIterator &lhs, const Iterator &rhs)':
      names 'QCborMap::ConstIterator', which stands beside this class inside
      'QCborMap' and cannot be named from here.
    - Qt's 'bool operator<=(const ConstIterator &lhs, const Iterator &rhs)':
      names 'QCborMap::ConstIterator', which stands beside this class inside
      'QCborMap' and cannot be named from here.
    - Qt's 'bool operator>=(const ConstIterator &lhs, const Iterator &rhs)':
      names 'QCborMap::ConstIterator', which stands beside this class inside
      'QCborMap' and cannot be named from here.

    What has no ritual
    ------------------

    5 of the 43 functions Qt declares: 5 not a gap.

    What to expect
    --------------

    - The C++ QCborMap::Iterator is created by 'QCborMap::Iterator(...)' at
      once where it is handed a cute object, a list, a map or memory, which
      Qt reads as it is then, as C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCborMap::Iterator back gives a copy the ritual
      made for Python, in a new cute QCborMap::Iterator.
    - It stands in the QCborMap it was taken from, which it holds, and is
      looked for in it before each use that reads or writes at its place:
      where the QCborMap has no pair there, as at its end, each such use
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
    __qt_class__ = 'QCborMap::Iterator'

    #  The rituals that look where one stands in its container; see
    #  'ContainerPart'.
    __find_rituals__ = {
        'QCborMap': 'ritual_cute_cbor_map_iterator_find',
    }

    #  Qt's '~QCborMap::Iterator()'. Naming it makes this a value class:
    #  Python owns every C++ QCborMap::Iterator behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN8QCborMap8IteratorD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def key(self) -> QCborValue:
      """
      Calls Qt's 'QCborValue QCborMap::Iterator::key() const'.

      Qt's own words: https://doc.qt.io/qt-6/qcbormap-iterator.html#key

      Returns
      -------

      QCborValue
        A new cute QCborValue around the copy Qt gave back. Python owns it.
      """
      #  QCborValue QCborMap::Iterator::key() const
      address = self.uglySide.call('ritual_ZNK8QCborMap8Iterator3keyEv')
      from . import QCborValue
      return QCborValue._cuteOwning(address)

    def keyRef(self) -> QCborValueConstRef:
      """
      Calls Qt's 'QCborValueConstRef QCborMap::Iterator::keyRef() const'.

      Qt's own words: https://doc.qt.io/qt-6/qcbormap-iterator.html#keyRef

      Returns
      -------

      QCborValueConstRef
        A new cute QCborValueConstRef around the copy Qt gave back. Python
        owns it, and it holds the QCborMap this iterator holds, which it
        stands in.
      """
      #  QCborValueConstRef QCborMap::Iterator::keyRef() const
      address = self.uglySide.call('ritual_ZNK8QCborMap8Iterator6keyRefEv')
      from . import QCborValueConstRef
      ref = QCborValueConstRef._cuteOwning(address)
      ref._standOn(*(self.__stands_on__ or ()))
      return ref

    def value(self) -> QCborValueRef:
      """
      Calls Qt's 'QCborValueRef QCborMap::Iterator::value() const'.

      Qt's own words: https://doc.qt.io/qt-6/qcbormap-iterator.html#value

      Returns
      -------

      QCborValueRef
        A new cute QCborValueRef around the copy Qt gave back. Python owns
        it, and it holds the QCborMap this iterator holds, which it stands
        in.
      """
      #  QCborValueRef QCborMap::Iterator::value() const
      address = self.uglySide.call('ritual_ZNK8QCborMap8Iterator5valueEv')
      from . import QCborValueRef
      ref = QCborValueRef._cuteOwning(address)
      ref._standOn(*(self.__stands_on__ or ()))
      return ref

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
      Gives a new QCborMap::Iterator made by Qt's copy constructor: a C++
      QCborMap::Iterator of its own, which Python owns, holding what this one
      holds.
      """
      return QCborMap.Iterator(self)

    def __deepcopy__(self, memo: dict) -> Iterator:
      """As '__copy__': C++ copies a QCborMap::Iterator whole."""
      return QCborMap.Iterator(self)

    @overload(int)
    def __iadd__(self, j: int) -> QCborMap.Iterator:
      """
      Calls Qt's 'Iterator &QCborMap::Iterator::operator+=(qsizetype j)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcbormap-iterator.html#operator+=

      Parameters
      ----------

      j : int
        Passed on as it is.
      """
      #  Iterator &QCborMap::Iterator::operator+=(qsizetype j)
      self._getBareSide().call('ritual_ZN8QCborMap8IteratorpLEx', j)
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
    def __isub__(self, j: int) -> QCborMap.Iterator:
      """
      Calls Qt's 'Iterator &QCborMap::Iterator::operator-=(qsizetype j)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcbormap-iterator.html#operator-=

      Parameters
      ----------

      j : int
        Passed on as it is.
      """
      #  Iterator &QCborMap::Iterator::operator-=(qsizetype j)
      self._getBareSide().call('ritual_ZN8QCborMap8IteratormIEx', j)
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
    def __add__(self, j: int) -> QCborMap.Iterator:
      """
      Calls Qt's 'Iterator QCborMap::Iterator::operator+(qsizetype j) const'.

      Qt's own words: https://doc.qt.io/qt-6/qcbormap-iterator.html#operator+

      Parameters
      ----------

      j : int
        Passed on as it is.

      Returns
      -------

      QCborMap.Iterator
        A new cute QCborMap::Iterator around the copy Qt gave back. Python
        owns it, and it holds the QCborMap this one holds.
      """
      #  Iterator QCborMap::Iterator::operator+(qsizetype j) const
      address = self._getBareSide().call(
          'ritual_ZNK8QCborMap8IteratorplEx', j)
      iterator = QCborMap.Iterator._cuteOwning(address)
      iterator._standOn(*(self.__stands_on__ or ()))
      return iterator

    @overload.fallback
    def __add__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __sub__(self, j: int) -> QCborMap.Iterator:
      """
      Calls Qt's 'Iterator QCborMap::Iterator::operator-(qsizetype j) const'.

      Qt's own words: https://doc.qt.io/qt-6/qcbormap-iterator.html#operator-

      Parameters
      ----------

      j : int
        Passed on as it is.

      Returns
      -------

      QCborMap.Iterator
        A new cute QCborMap::Iterator around the copy Qt gave back. Python
        owns it, and it holds the QCborMap this one holds.
      """
      #  Iterator QCborMap::Iterator::operator-(qsizetype j) const
      address = self._getBareSide().call(
          'ritual_ZNK8QCborMap8IteratormiEx', j)
      iterator = QCborMap.Iterator._cuteOwning(address)
      iterator._standOn(*(self.__stands_on__ or ()))
      return iterator

    @overload(THIS)
    def __sub__(self, j: QCborMap.Iterator) -> int:
      """
      Calls Qt's 'qsizetype QCborMap::Iterator::operator-(Iterator j) const'.

      Qt's own words: https://doc.qt.io/qt-6/qcbormap-iterator.html#operator-

      Parameters
      ----------

      j : QCborMap.Iterator
        Passed on as a value: Qt reads the C++ QCborMap::Iterator, which
        stays Python's own.
      """
      #  qsizetype QCborMap::Iterator::operator-(Iterator j) const
      return self._getBareSide().call(
          'ritual_ZNK8QCborMap8IteratormiES0_',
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
    def __eq__(self, rhs: QCborMap.Iterator) -> bool:
      """
      Calls Qt's 'bool operator==(const Iterator &lhs, const Iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcbormap-iterator.html#operator==

      Parameters
      ----------

      rhs : QCborMap.Iterator
        Passed on as a value: Qt reads the C++ QCborMap::Iterator, which
        stays Python's own.
      """
      #  bool operator==(const Iterator &lhs, const Iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZeqRKN8QCborMap8IteratorES2_',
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
    def __ne__(self, rhs: QCborMap.Iterator) -> bool:
      """
      Calls Qt's 'bool operator!=(const Iterator &lhs, const Iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcbormap-iterator.html#operator!=

      Parameters
      ----------

      rhs : QCborMap.Iterator
        Passed on as a value: Qt reads the C++ QCborMap::Iterator, which
        stays Python's own.
      """
      #  bool operator!=(const Iterator &lhs, const Iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZneRKN8QCborMap8IteratorES2_',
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
    def __lt__(self, rhs: QCborMap.Iterator) -> bool:
      """
      Calls Qt's 'bool operator<(const Iterator &lhs, const Iterator &rhs)'.

      Qt's own words: https://doc.qt.io/qt-6/qcbormap-iterator.html#operator<

      Parameters
      ----------

      rhs : QCborMap.Iterator
        Passed on as a value: Qt reads the C++ QCborMap::Iterator, which
        stays Python's own.
      """
      #  bool operator<(const Iterator &lhs, const Iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZltRKN8QCborMap8IteratorES2_',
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
    def __gt__(self, rhs: QCborMap.Iterator) -> bool:
      """
      Calls Qt's 'bool operator>(const Iterator &lhs, const Iterator &rhs)'.

      Qt's own words: https://doc.qt.io/qt-6/qcbormap-iterator.html#operator>

      Parameters
      ----------

      rhs : QCborMap.Iterator
        Passed on as a value: Qt reads the C++ QCborMap::Iterator, which
        stays Python's own.
      """
      #  bool operator>(const Iterator &lhs, const Iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZgtRKN8QCborMap8IteratorES2_',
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
    def __le__(self, rhs: QCborMap.Iterator) -> bool:
      """
      Calls Qt's 'bool operator<=(const Iterator &lhs, const Iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcbormap-iterator.html#operator<=

      Parameters
      ----------

      rhs : QCborMap.Iterator
        Passed on as a value: Qt reads the C++ QCborMap::Iterator, which
        stays Python's own.
      """
      #  bool operator<=(const Iterator &lhs, const Iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZleRKN8QCborMap8IteratorES2_',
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
    def __ge__(self, rhs: QCborMap.Iterator) -> bool:
      """
      Calls Qt's 'bool operator>=(const Iterator &lhs, const Iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcbormap-iterator.html#operator>=

      Parameters
      ----------

      rhs : QCborMap.Iterator
        Passed on as a value: Qt reads the C++ QCborMap::Iterator, which
        stays Python's own.
      """
      #  bool operator>=(const Iterator &lhs, const Iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZgeRKN8QCborMap8IteratorES2_',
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
      Notes what was given, for Qt's 'QCborMap::Iterator::Iterator()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qcbormap-iterator.html#Iterator
      """
      #  QCborMap::Iterator::Iterator()
      self._noteCreation(QCborMap.Iterator, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN8QCborMap8IteratorC1Ev',
      ))

    @overload(THIS)
    def __init__(self, a0: QCborMap.Iterator) -> None:
      """
      Notes what was given, for Qt's 'QCborMap::Iterator::Iterator(const
      Iterator &a0)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qcbormap-iterator.html#Iterator

      Parameters
      ----------

      a0 : QCborMap.Iterator
        Passed on as a value: Qt reads the C++ QCborMap::Iterator, which
        stays Python's own.
      """
      #  QCborMap::Iterator::Iterator(const Iterator &a0)
      self._noteCreation(QCborMap.Iterator, lambda: Rituals.callFrom(
          'QtCore',
          'ritual_ZN8QCborMap8IteratorC1ERKS0_',
          a0._getBareSide().getAddress(),
      ))
      #  The copy stands in the QCborMap the one copied stands in.
      self._standOn(*(a0.__stands_on__ or ()))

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

  class key_value_iterator(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCborMap::key_value_iterator, a specialization of
    Qt's public class template QKeyValueIterator on QCborMap::Iterator: a
    plain Python object standing in front of one, which stands at a pair of
    key and value of a QCborMap. 'keyValueBegin' and 'keyValueEnd' give it.
    Written by hand on 2026-12-12, on rituals written by hand; no class run
    writes it.

    A C++ QCborMap::key_value_iterator behind a cute one is Python's own,
    made for it by a ritual: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes. It holds the QCborMap
    that gave it, which so lives at least as long.

    What exists
    -----------

    - 'base()', Qt's 'Iterator QKeyValueIterator::base() const': a copy of
      the QCborMap.Iterator it walks by.
    - 'it == other' and 'it != other', as C++ compares them.
    - 'for key, value in it': each pair from the one it stands at to the
      last, as C++'s '*it' gives it, '(key, value)': the key a
      QCborValueConstRef, the value a QCborValueRef, which writes into the
      map. The iterator itself stays where it stands.

    What has no ritual, and why
    ---------------------------

    - Qt's '*it' and 'it->', the pair where it stands, and '++it', 'it++',
      '--it' and 'it--', its steps: Python has no operator for them, and no
      ritual is written for them. Python reads and steps the iterator only
      by walking it: 'for key, value in it' reads each pair as Qt's '*it'
      does, by a copy of 'base()', and steps that copy as QCborMap.Iterator
      steps, by '+='; the iterator itself never moves.

    What to expect
    --------------

    - Python cannot make one: a function of the QCborMap gives it.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - As in C++, the iterator stands in the QCborMap: a change of the map
      that moves its pairs leaves it standing where they were. Walk it before
      changing the map.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCborMap::key_value_iterator'

    #  The ritual removing a C++ QCborMap::key_value_iterator a ritual made
    #  for Python. Naming it makes Python own every one behind a cute one.
    __delete_ritual__ = (
        'ritual_drop_QCborMap__QCborMap_key_value_iterator')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def base(self) -> QCborMap.Iterator:
      """
      Calls Qt's 'Iterator QKeyValueIterator::base() const' of
      QCborMap::key_value_iterator, by a ritual written by hand: the
      QCborMap::Iterator it walks by.

      Qt's own words:
      https://doc.qt.io/qt-6/qkeyvalueiterator.html#base

      Returns
      -------

      QCborMap.Iterator
        A new cute QCborMap::Iterator around the copy Qt gave back. Python
        owns it, and it holds the QCborMap this one holds.
      """
      #  Iterator QKeyValueIterator::base() const
      address = self.uglySide.call(
          'ritual_cute_cbor_map_key_value_iterator_base',
      )
      walker = QCborMap.Iterator._cuteOwning(address)
      walker._standOn(*(self.__stands_on__ or ()))
      return walker

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __eq__(self, other: QCborMap.key_value_iterator) -> bool:
      """
      Calls Qt's 'bool operator==(QKeyValueIterator lhs, QKeyValueIterator
      rhs)' of QCborMap::key_value_iterator, by a ritual written by hand:
      whether both stand at the same pair.

      Qt's own words:
      https://doc.qt.io/qt-6/qkeyvalueiterator.html

      Parameters
      ----------

      other : QCborMap.key_value_iterator
        Passed on as a value: Qt reads it, and it stays Python's own.
      """
      #  bool operator==(QKeyValueIterator lhs, QKeyValueIterator rhs)
      return self.uglySide.call(
          'ritual_cute_cbor_map_key_value_iterator_equal',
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
    def __ne__(self, other: QCborMap.key_value_iterator) -> bool:
      """
      Calls Qt's 'bool operator!=(QKeyValueIterator lhs, QKeyValueIterator
      rhs)' of QCborMap::key_value_iterator, which Qt writes as 'lhs.i !=
      rhs.i' and C++ as '!(lhs == rhs)': on the ritual of '__eq__'.

      Parameters
      ----------

      other : QCborMap.key_value_iterator
        Passed on as a value: Qt reads it, and it stays Python's own.
      """
      #  bool operator!=(QKeyValueIterator lhs, QKeyValueIterator rhs)
      return not self.uglySide.call(
          'ritual_cute_cbor_map_key_value_iterator_equal',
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

    def __iter__(
        self,
    ) -> Iterator[Tuple[QCborValueConstRef, QCborValueRef]]:
      """
      Gives each pair of key and value from the one this iterator stands at
      to the last of the QCborMap, as Qt's '*it' gives it, as C++'s 'for (;
      it != map.keyValueEnd(); ++it)' reads them: 'for key, value in
      map.keyValueBegin()'. Written by hand: a copy of 'base()', the
      QCborMap.Iterator this iterator walks by, walks to the QCborMap's
      'end()', which 'keyValueEnd()' wraps, and gives each pair as Qt's
      QKeyValueIterator makes it of that: 'keyRef()' and 'value()'. The
      iterator itself stays where it stands. As in C++, the map must not
      change while the walk goes on.

      Returns
      -------

      Iterator[Tuple[QCborValueConstRef, QCborValueRef]]
        Each pair, '(key, value)', each standing in the map, which it
        holds: the map lives as long as one of them does.

      Raises
      ------

      TypeError
        The iterator holds no QCborMap: no function of one gave it.
      """
      for owner in self.__stands_on__ or ():
        if isinstance(owner, QCborMap):
          break
      else:
        infoSpec = """This %s holds no QCborMap, so where it ends is
        not known: no function of one gave it."""
        raise TypeError(' '.join((infoSpec % 'key_value_iterator').split()))
      walker = self.base()
      #  iterator QCborMap::end(), which keyValueEnd() wraps
      end = owner.end()

      def walk() -> Iterator[Tuple[QCborValueConstRef, QCborValueRef]]:
        """Reads each pair, from where the iterator stands."""
        moving = walker
        while moving != end:
          yield moving.keyRef(), moving.value()
          moving += 1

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

  class const_key_value_iterator(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCborMap::const_key_value_iterator, a
    specialization of Qt's public class template QKeyValueIterator on
    QCborMap::ConstIterator: a plain Python object standing in front of one,
    which stands at a pair of key and value of a QCborMap.
    'constKeyValueBegin' and 'constKeyValueEnd' give it. Written by hand on
    2026-12-12, on rituals written by hand; no class run writes it.

    A C++ QCborMap::const_key_value_iterator behind a cute one is Python's
    own, made for it by a ritual: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes. It holds the QCborMap
    that gave it, which so lives at least as long.

    What exists
    -----------

    - 'base()', Qt's 'Iterator QKeyValueIterator::base() const': a copy of
      the QCborMap.ConstIterator it walks by.
    - 'it == other' and 'it != other', as C++ compares them.
    - 'for key, value in it': each pair from the one it stands at to the
      last, as C++'s '*it' gives it, '(key, value)': the key a
      QCborValueConstRef, the value a QCborValueConstRef. The iterator itself
      stays where it stands.

    What has no ritual, and why
    ---------------------------

    - Qt's '*it' and 'it->', the pair where it stands, and '++it', 'it++',
      '--it' and 'it--', its steps: Python has no operator for them, and no
      ritual is written for them. Python reads and steps the iterator only
      by walking it: 'for key, value in it' reads each pair as Qt's '*it'
      does, by a copy of 'base()', and steps that copy as
      QCborMap.ConstIterator steps, by '+='; the iterator itself never
      moves.

    What to expect
    --------------

    - Python cannot make one: a function of the QCborMap gives it.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - As in C++, the iterator stands in the QCborMap: a change of the map
      that moves its pairs leaves it standing where they were. Walk it before
      changing the map.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCborMap::const_key_value_iterator'

    #  The ritual removing a C++ QCborMap::const_key_value_iterator a ritual
    #  made for Python. Naming it makes Python own every one behind a cute
    #  one.
    __delete_ritual__ = (
        'ritual_drop_QCborMap__QCborMap_const_key_value_iterator')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def base(self) -> QCborMap.ConstIterator:
      """
      Calls Qt's 'Iterator QKeyValueIterator::base() const' of
      QCborMap::const_key_value_iterator, by a ritual written by hand: the
      QCborMap::ConstIterator it walks by.

      Qt's own words:
      https://doc.qt.io/qt-6/qkeyvalueiterator.html#base

      Returns
      -------

      QCborMap.ConstIterator
        A new cute QCborMap::ConstIterator around the copy Qt gave back.
        Python owns it, and it holds the QCborMap this one holds.
      """
      #  Iterator QKeyValueIterator::base() const
      address = self.uglySide.call(
          'ritual_cute_cbor_map_const_key_value_iterator_base',
      )
      walker = QCborMap.ConstIterator._cuteOwning(address)
      walker._standOn(*(self.__stands_on__ or ()))
      return walker

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __eq__(self, other: QCborMap.const_key_value_iterator) -> bool:
      """
      Calls Qt's 'bool operator==(QKeyValueIterator lhs, QKeyValueIterator
      rhs)' of QCborMap::const_key_value_iterator, by a ritual written by
      hand: whether both stand at the same pair.

      Qt's own words:
      https://doc.qt.io/qt-6/qkeyvalueiterator.html

      Parameters
      ----------

      other : QCborMap.const_key_value_iterator
        Passed on as a value: Qt reads it, and it stays Python's own.
      """
      #  bool operator==(QKeyValueIterator lhs, QKeyValueIterator rhs)
      return self.uglySide.call(
          'ritual_cute_cbor_map_const_key_value_iterator_equal',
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
    def __ne__(self, other: QCborMap.const_key_value_iterator) -> bool:
      """
      Calls Qt's 'bool operator!=(QKeyValueIterator lhs, QKeyValueIterator
      rhs)' of QCborMap::const_key_value_iterator, which Qt writes as 'lhs.i
      != rhs.i' and C++ as '!(lhs == rhs)': on the ritual of '__eq__'.

      Parameters
      ----------

      other : QCborMap.const_key_value_iterator
        Passed on as a value: Qt reads it, and it stays Python's own.
      """
      #  bool operator!=(QKeyValueIterator lhs, QKeyValueIterator rhs)
      return not self.uglySide.call(
          'ritual_cute_cbor_map_const_key_value_iterator_equal',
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

    def __iter__(
        self,
    ) -> Iterator[Tuple[QCborValueConstRef, QCborValueConstRef]]:
      """
      Gives each pair of key and value from the one this iterator stands at
      to the last of the QCborMap, as Qt's '*it' gives it, as C++'s 'for (;
      it != map.constKeyValueEnd(); ++it)' reads them: 'for key, value in
      map.constKeyValueBegin()'. Written by hand: a copy of 'base()', the
      QCborMap.ConstIterator this iterator walks by, walks to the QCborMap's
      'constEnd()', which 'constKeyValueEnd()' wraps, and gives each pair as
      Qt's QKeyValueIterator makes it of that: 'keyRef()' and 'value()'. The
      iterator itself stays where it stands. As in C++, the map must not
      change while the walk goes on.

      Returns
      -------

      Iterator[Tuple[QCborValueConstRef, QCborValueConstRef]]
        Each pair, '(key, value)', each standing in the map, which it
        holds: the map lives as long as one of them does.

      Raises
      ------

      TypeError
        The iterator holds no QCborMap: no function of one gave it.
      """
      for owner in self.__stands_on__ or ():
        if isinstance(owner, QCborMap):
          break
      else:
        infoSpec = """This %s holds no QCborMap, so where it ends is
        not known: no function of one gave it."""
        raise TypeError(
            ' '.join((infoSpec % 'const_key_value_iterator').split()))
      walker = self.base()
      #  const_iterator QCborMap::constEnd() const, which constKeyValueEnd()
      #  wraps
      end = owner.constEnd()

      def walk() -> Iterator[
          Tuple[QCborValueConstRef, QCborValueConstRef]]:
        """Reads each pair, from where the iterator stands."""
        moving = walker
        while moving != end:
          yield moving.keyRef(), moving.value()
          moving += 1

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
  @overload(QMap[str, QVariant])
  def fromVariantMap(map: QMap[str, QVariant]) -> QCborMap:
    """
    Calls Qt's 'QCborMap QCborMap::fromVariantMap(const QVariantMap &map)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#fromVariantMap

    Parameters
    ----------

    map : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    QCborMap
      A new cute QCborMap around the copy Qt gave back. Python owns it.
    """
    #  QCborMap QCborMap::fromVariantMap(const QVariantMap &map)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN8QCborMap14fromVariantMapERK4QMapI7QString8QVariantE',
        CuteMixin._valueOf(map),
    )
    return QCborMap._cuteOwning(address)

  @staticmethod
  @overload(QHash[str, QVariant])
  def fromVariantHash(hash: QHash[str, QVariant]) -> QCborMap:
    """
    Calls Qt's 'QCborMap QCborMap::fromVariantHash(const QVariantHash
    &hash)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#fromVariantHash

    Parameters
    ----------

    hash : QHash[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    QCborMap
      A new cute QCborMap around the copy Qt gave back. Python owns it.
    """
    #  QCborMap QCborMap::fromVariantHash(const QVariantHash &hash)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN8QCborMap15fromVariantHashERK5QHashI7QString8QVariantE',
        CuteMixin._valueOf(hash),
    )
    return QCborMap._cuteOwning(address)

  @staticmethod
  @overload(QJsonObject)
  def fromJsonObject(o: QJsonObject) -> QCborMap:
    """
    Calls Qt's 'QCborMap QCborMap::fromJsonObject(const QJsonObject &o)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#fromJsonObject

    Parameters
    ----------

    o : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.

    Returns
    -------

    QCborMap
      A new cute QCborMap around the copy Qt gave back. Python owns it.
    """
    #  QCborMap QCborMap::fromJsonObject(const QJsonObject &o)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN8QCborMap14fromJsonObjectERK11QJsonObject',
        CuteMixin._valueOf(o),
    )
    return QCborMap._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCborMap'

  #  What C++ makes a QCborMap of, unasked, where a QCborMap is taken: Qt
  #  does not declare its constructor taking the values one by one
  #  'explicit', and a dict of Python is what holds them. A call given one
  #  where a QCborMap is taken makes one of it; see 'CuteSpace'. Written by
  #  hand on 2026-12-22.
  __implicit_from__ = ('dict',)

  #  Qt's '~QCborMap()'. Naming it makes this a value class: Python owns
  #  every C++ QCborMap behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8QCborMapD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def toCborValue(self) -> QCborValue:
    """
    Calls Qt's 'QCborValue QCborMap::toCborValue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#toCborValue

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  QCborValue QCborMap::toCborValue() const
    address = self.uglySide.call('ritual_ZNK8QCborMap11toCborValueEv')
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  def size(self) -> int:
    """
    Calls Qt's 'qsizetype QCborMap::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#size
    """
    #  qsizetype QCborMap::size() const
    return self.uglySide.call('ritual_ZNK8QCborMap4sizeEv')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QCborMap::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#isEmpty
    """
    #  bool QCborMap::isEmpty() const
    return self.uglySide.call('ritual_ZNK8QCborMap7isEmptyEv')

  def keys(self) -> QList[QCborValue]:
    """
    Calls Qt's 'QList<QCborValue> QCborMap::keys() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#keys

    Returns
    -------

    QList[QCborValue]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QCborValue> QCborMap::keys() const
    address = self.uglySide.call('ritual_ZNK8QCborMap4keysEv')
    from . import QCborValue
    return QList[QCborValue]._cuteOwning(address)

  @overload(int)
  def value(self, key: int) -> QCborValue:
    """
    Calls Qt's 'QCborValue QCborMap::value(qint64 key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#value

    Parameters
    ----------

    key : int
      Passed on as it is.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  QCborValue QCborMap::value(qint64 key) const
    address = self.uglySide.call('ritual_ZNK8QCborMap5valueEx', key)
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  @overload(QLatin1String)
  def value(self, key: QLatin1String) -> QCborValue:
    """
    Calls Qt's 'QCborValue QCborMap::value(QLatin1StringView key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#value

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  QCborValue QCborMap::value(QLatin1StringView key) const
    address = self.uglySide.call(
        'ritual_ZNK8QCborMap5valueE13QLatin1String', self._valueOf(key),
    )
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  @overload(str)
  def value(self, key: str) -> QCborValue:
    """
    Calls Qt's 'QCborValue QCborMap::value(const QString &key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#value

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  QCborValue QCborMap::value(const QString &key) const
    address = self.uglySide.call('ritual_ZNK8QCborMap5valueERK7QString', key)
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  @overload(QCborValue)
  def value(self, key: QCborValue) -> QCborValue:
    """
    Calls Qt's 'QCborValue QCborMap::value(const QCborValue &key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#value

    Parameters
    ----------

    key : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  QCborValue QCborMap::value(const QCborValue &key) const
    address = self.uglySide.call(
        'ritual_ZNK8QCborMap5valueERK10QCborValue', self._valueOf(key),
    )
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  @overload(int)
  def contains(self, key: int) -> bool:
    """
    Calls Qt's 'bool QCborMap::contains(qint64 key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#contains

    Parameters
    ----------

    key : int
      Passed on as it is.
    """
    #  bool QCborMap::contains(qint64 key) const
    return self.uglySide.call('ritual_ZNK8QCborMap8containsEx', key)

  @overload(QLatin1String)
  def contains(self, key: QLatin1String) -> bool:
    """
    Calls Qt's 'bool QCborMap::contains(QLatin1StringView key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#contains

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  bool QCborMap::contains(QLatin1StringView key) const
    return self.uglySide.call(
        'ritual_ZNK8QCborMap8containsE13QLatin1String', self._valueOf(key),
    )

  @overload(str)
  def contains(self, key: str) -> bool:
    """
    Calls Qt's 'bool QCborMap::contains(const QString &key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#contains

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QCborMap::contains(const QString &key) const
    return self.uglySide.call('ritual_ZNK8QCborMap8containsERK7QString', key)

  @overload(QCborValue)
  def contains(self, key: QCborValue) -> bool:
    """
    Calls Qt's 'bool QCborMap::contains(const QCborValue &key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#contains

    Parameters
    ----------

    key : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  bool QCborMap::contains(const QCborValue &key) const
    return self.uglySide.call(
        'ritual_ZNK8QCborMap8containsERK10QCborValue', self._valueOf(key),
    )

  @overload(THIS)
  def compare(self, other: QCborMap) -> int:
    """
    Calls Qt's 'int QCborMap::compare(const QCborMap &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#compare

    Parameters
    ----------

    other : QCborMap
      Passed on as a value: Qt reads the C++ QCborMap, which stays Python's
      own.
    """
    #  int QCborMap::compare(const QCborMap &other) const
    return self.uglySide.call(
        'ritual_ZNK8QCborMap7compareERKS_', self._valueOf(other),
    )

  def constBegin(self) -> ConstIterator:
    """
    Calls Qt's 'const_iterator QCborMap::constBegin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#constBegin

    Returns
    -------

    ConstIterator
      A new cute QCborMap::ConstIterator around the copy Qt gave back. Python
      owns it, and it holds this QCborMap.
    """
    #  const_iterator QCborMap::constBegin() const
    address = self.uglySide.call('ritual_ZNK8QCborMap10constBeginEv')
    iterator = QCborMap.ConstIterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator

  def cbegin(self) -> ConstIterator:
    """
    Calls Qt's 'const_iterator QCborMap::cbegin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#cbegin

    Returns
    -------

    ConstIterator
      A new cute QCborMap::ConstIterator around the copy Qt gave back. Python
      owns it, and it holds this QCborMap.
    """
    #  const_iterator QCborMap::cbegin() const
    address = self.uglySide.call('ritual_ZNK8QCborMap6cbeginEv')
    iterator = QCborMap.ConstIterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator

  def constEnd(self) -> ConstIterator:
    """
    Calls Qt's 'const_iterator QCborMap::constEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#constEnd

    Returns
    -------

    ConstIterator
      A new cute QCborMap::ConstIterator around the copy Qt gave back. Python
      owns it, and it holds this QCborMap.
    """
    #  const_iterator QCborMap::constEnd() const
    address = self.uglySide.call('ritual_ZNK8QCborMap8constEndEv')
    iterator = QCborMap.ConstIterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator

  def cend(self) -> ConstIterator:
    """
    Calls Qt's 'const_iterator QCborMap::cend() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#cend

    Returns
    -------

    ConstIterator
      A new cute QCborMap::ConstIterator around the copy Qt gave back. Python
      owns it, and it holds this QCborMap.
    """
    #  const_iterator QCborMap::cend() const
    address = self.uglySide.call('ritual_ZNK8QCborMap4cendEv')
    iterator = QCborMap.ConstIterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator

  def empty(self) -> bool:
    """
    Calls Qt's 'bool QCborMap::empty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#empty
    """
    #  bool QCborMap::empty() const
    return self.uglySide.call('ritual_ZNK8QCborMap5emptyEv')

  @overload(int)
  def constFind(self, key: int) -> ConstIterator:
    """
    Calls Qt's 'const_iterator QCborMap::constFind(qint64 key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#constFind

    Parameters
    ----------

    key : int
      Passed on as it is.

    Returns
    -------

    ConstIterator
      A new cute QCborMap::ConstIterator around the copy Qt gave back. Python
      owns it, and it holds this QCborMap.
    """
    #  const_iterator QCborMap::constFind(qint64 key) const
    address = self.uglySide.call('ritual_ZNK8QCborMap9constFindEx', key)
    iterator = QCborMap.ConstIterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator

  @overload(QLatin1String)
  def constFind(self, key: QLatin1String) -> ConstIterator:
    """
    Calls Qt's 'const_iterator QCborMap::constFind(QLatin1StringView key)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#constFind

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    ConstIterator
      A new cute QCborMap::ConstIterator around the copy Qt gave back. Python
      owns it, and it holds this QCborMap.
    """
    #  const_iterator QCborMap::constFind(QLatin1StringView key) const
    address = self.uglySide.call(
        'ritual_ZNK8QCborMap9constFindE13QLatin1String', self._valueOf(key),
    )
    iterator = QCborMap.ConstIterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator

  @overload(str)
  def constFind(self, key: str) -> ConstIterator:
    """
    Calls Qt's 'const_iterator QCborMap::constFind(const QString &key)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#constFind

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    ConstIterator
      A new cute QCborMap::ConstIterator around the copy Qt gave back. Python
      owns it, and it holds this QCborMap.
    """
    #  const_iterator QCborMap::constFind(const QString &key) const
    address = self.uglySide.call(
        'ritual_ZNK8QCborMap9constFindERK7QString', key,
    )
    iterator = QCborMap.ConstIterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator

  @overload(QCborValue)
  def constFind(self, key: QCborValue) -> ConstIterator:
    """
    Calls Qt's 'const_iterator QCborMap::constFind(const QCborValue &key)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#constFind

    Parameters
    ----------

    key : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.

    Returns
    -------

    ConstIterator
      A new cute QCborMap::ConstIterator around the copy Qt gave back. Python
      owns it, and it holds this QCborMap.
    """
    #  const_iterator QCborMap::constFind(const QCborValue &key) const
    address = self.uglySide.call(
        'ritual_ZNK8QCborMap9constFindERK10QCborValue', self._valueOf(key),
    )
    iterator = QCborMap.ConstIterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator

  def toVariantMap(self) -> QMap[str, QVariant]:
    """
    Calls Qt's 'QVariantMap QCborMap::toVariantMap() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#toVariantMap

    Returns
    -------

    QMap[str, QVariant]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QVariantMap QCborMap::toVariantMap() const
    address = self.uglySide.call('ritual_ZNK8QCborMap12toVariantMapEv')
    from . import QVariant
    return QMap[str, QVariant]._cuteOwning(address)

  def toVariantHash(self) -> QHash[str, QVariant]:
    """
    Calls Qt's 'QVariantHash QCborMap::toVariantHash() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#toVariantHash

    Returns
    -------

    QHash[str, QVariant]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QVariantHash QCborMap::toVariantHash() const
    address = self.uglySide.call('ritual_ZNK8QCborMap13toVariantHashEv')
    from . import QVariant
    return QHash[str, QVariant]._cuteOwning(address)

  def toJsonObject(self) -> QJsonObject:
    """
    Calls Qt's 'QJsonObject QCborMap::toJsonObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#toJsonObject

    Returns
    -------

    QJsonObject
      A new cute QJsonObject around the copy Qt gave back. Python owns it.
    """
    #  QJsonObject QCborMap::toJsonObject() const
    address = self.uglySide.call('ritual_ZNK8QCborMap12toJsonObjectEv')
    from . import QJsonObject
    return QJsonObject._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCborMap:
    """
    Gives a new QCborMap made by Qt's copy constructor: a C++ QCborMap of its
    own, which Python owns, holding what this one holds.
    """
    return QCborMap(self)

  def __deepcopy__(self, memo: dict) -> QCborMap:
    """As '__copy__': C++ copies a QCborMap whole."""
    return QCborMap(self)

  def __iter__(self) -> Iterable[QCborValue]:
    """
    Gives the keys, in the order Qt keeps them, as 'keys' gives them, as
    a Python mapping gives its keys; 'value(key)' reads each value. Qt
    goes through the pairs of key and value by 'keyValueBegin()' and
    'keyValueEnd()', and so does 'for key, value in
    map.asKeyValueRange()'.
    """
    yield from self.keys()

  @overload(int)
  def __getitem__(self, key: int) -> QCborValue:
    """
    Calls Qt's 'const QCborValue QCborMap::operator[](qint64 key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#operator[]

    Parameters
    ----------

    key : int
      Passed on as it is.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  const QCborValue QCborMap::operator[](qint64 key) const
    address = self.uglySide.call('ritual_ZNK8QCborMapixEx', key)
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  @overload(QLatin1String)
  def __getitem__(self, key: QLatin1String) -> QCborValue:
    """
    Calls Qt's 'const QCborValue QCborMap::operator[](QLatin1StringView key)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#operator[]

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  const QCborValue QCborMap::operator[](QLatin1StringView key) const
    address = self.uglySide.call(
        'ritual_ZNK8QCborMapixE13QLatin1String', self._valueOf(key),
    )
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  @overload(str)
  def __getitem__(self, key: str) -> QCborValue:
    """
    Calls Qt's 'const QCborValue QCborMap::operator[](const QString &key)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#operator[]

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  const QCborValue QCborMap::operator[](const QString &key) const
    address = self.uglySide.call('ritual_ZNK8QCborMapixERK7QString', key)
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  @overload(QCborValue)
  def __getitem__(self, key: QCborValue) -> QCborValue:
    """
    Calls Qt's 'const QCborValue QCborMap::operator[](const QCborValue &key)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#operator[]

    Parameters
    ----------

    key : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  const QCborValue QCborMap::operator[](const QCborValue &key) const
    address = self.uglySide.call(
        'ritual_ZNK8QCborMapixERK10QCborValue', self._valueOf(key),
    )
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  def __setitem__(self, key: object, value: object) -> None:
    """
    Puts a value at a key, a new one or one there is, as C++ writes it with
    Qt's 'QCborValueRef QCborMap::operator[](const QCborValue &key)' and its
    forms for a number and a text: 'map["name"] = "Hero"'. It calls
    'insert'. Written by hand on 2026-12-22.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#operator-5b-5d

    Parameters
    ----------

    key : object
      What C++ makes a QCborValue of by itself, None for null, or bytes, a
      dict, list or tuple of such values.

    value : object
      As the key.

    Raises
    ------

    TypeException
      The key or the value is none CBOR has.
    """
    from . import QCborValue
    QCborMap.insert(self, ContainerPart._valueFor(QCborValue, 'key', key),
                    ContainerPart._valueFor(QCborValue, 'value', value))

  def __len__(self) -> int:
    """Gives how many keys it holds, as 'size()'. Written by hand."""
    return self.size()

  def __reversed__(self) -> Iterator[Any]:
    """Gives the keys, from the last to the first, as of a dict of Python.
    Written by hand: else Python asks '[]' for numbers."""
    return reversed([*self.keys()])

  @overload(THIS)
  def __eq__(self, rhs: QCborMap) -> bool:
    """
    Calls Qt's 'bool operator==(const QCborMap &lhs, const QCborMap &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#operator==

    Parameters
    ----------

    rhs : QCborMap
      Passed on as a value: Qt reads the C++ QCborMap, which stays Python's
      own.
    """
    #  bool operator==(const QCborMap &lhs, const QCborMap &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK8QCborMapS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValue)
  def __eq__(self, rhs: QCborValue) -> bool:
    """
    Calls Qt's 'bool operator==(const QCborMap &lhs, const QCborValue &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#operator==

    Parameters
    ----------

    rhs : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  bool operator==(const QCborMap &lhs, const QCborValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK8QCborMapRK10QCborValue',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValueConstRef)
  def __eq__(self, rhs: QCborValueConstRef) -> bool:
    """
    Calls Qt's 'bool operator==(const QCborMap &lhs, const QCborValueConstRef
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#operator==

    Parameters
    ----------

    rhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.
    """
    #  bool operator==(const QCborMap &lhs, const QCborValueConstRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK8QCborMapRK18QCborValueConstRef',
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
  def __ne__(self, rhs: QCborMap) -> bool:
    """
    Calls Qt's 'bool operator!=(const QCborMap &lhs, const QCborMap &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#operator!=

    Parameters
    ----------

    rhs : QCborMap
      Passed on as a value: Qt reads the C++ QCborMap, which stays Python's
      own.
    """
    #  bool operator!=(const QCborMap &lhs, const QCborMap &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK8QCborMapS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValue)
  def __ne__(self, rhs: QCborValue) -> bool:
    """
    Calls Qt's 'bool operator!=(const QCborMap &lhs, const QCborValue &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#operator!=

    Parameters
    ----------

    rhs : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  bool operator!=(const QCborMap &lhs, const QCborValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK8QCborMapRK10QCborValue',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValueConstRef)
  def __ne__(self, rhs: QCborValueConstRef) -> bool:
    """
    Calls Qt's 'bool operator!=(const QCborMap &lhs, const QCborValueConstRef
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#operator!=

    Parameters
    ----------

    rhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.
    """
    #  bool operator!=(const QCborMap &lhs, const QCborValueConstRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK8QCborMapRK18QCborValueConstRef',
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
  def __lt__(self, rhs: QCborMap) -> bool:
    """
    Calls Qt's 'bool operator<(const QCborMap &lhs, const QCborMap &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#operator<

    Parameters
    ----------

    rhs : QCborMap
      Passed on as a value: Qt reads the C++ QCborMap, which stays Python's
      own.
    """
    #  bool operator<(const QCborMap &lhs, const QCborMap &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK8QCborMapS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValue)
  def __lt__(self, rhs: QCborValue) -> bool:
    """
    Calls Qt's 'bool operator<(const QCborMap &lhs, const QCborValue &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#operator<

    Parameters
    ----------

    rhs : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  bool operator<(const QCborMap &lhs, const QCborValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK8QCborMapRK10QCborValue',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValueConstRef)
  def __lt__(self, rhs: QCborValueConstRef) -> bool:
    """
    Calls Qt's 'bool operator<(const QCborMap &lhs, const QCborValueConstRef
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#operator<

    Parameters
    ----------

    rhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.
    """
    #  bool operator<(const QCborMap &lhs, const QCborValueConstRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK8QCborMapRK18QCborValueConstRef',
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
  def __gt__(self, rhs: QCborMap) -> bool:
    """
    Calls Qt's 'bool operator>(const QCborMap &lhs, const QCborMap &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#operator>

    Parameters
    ----------

    rhs : QCborMap
      Passed on as a value: Qt reads the C++ QCborMap, which stays Python's
      own.
    """
    #  bool operator>(const QCborMap &lhs, const QCborMap &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK8QCborMapS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValue)
  def __gt__(self, rhs: QCborValue) -> bool:
    """
    Calls Qt's 'bool operator>(const QCborMap &lhs, const QCborValue &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#operator>

    Parameters
    ----------

    rhs : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  bool operator>(const QCborMap &lhs, const QCborValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK8QCborMapRK10QCborValue',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValueConstRef)
  def __gt__(self, rhs: QCborValueConstRef) -> bool:
    """
    Calls Qt's 'bool operator>(const QCborMap &lhs, const QCborValueConstRef
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#operator>

    Parameters
    ----------

    rhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.
    """
    #  bool operator>(const QCborMap &lhs, const QCborValueConstRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK8QCborMapRK18QCborValueConstRef',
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
  def __le__(self, rhs: QCborMap) -> bool:
    """
    Calls Qt's 'bool operator<=(const QCborMap &lhs, const QCborMap &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#operator<=

    Parameters
    ----------

    rhs : QCborMap
      Passed on as a value: Qt reads the C++ QCborMap, which stays Python's
      own.
    """
    #  bool operator<=(const QCborMap &lhs, const QCborMap &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK8QCborMapS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValue)
  def __le__(self, rhs: QCborValue) -> bool:
    """
    Calls Qt's 'bool operator<=(const QCborMap &lhs, const QCborValue &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#operator<=

    Parameters
    ----------

    rhs : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  bool operator<=(const QCborMap &lhs, const QCborValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK8QCborMapRK10QCborValue',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValueConstRef)
  def __le__(self, rhs: QCborValueConstRef) -> bool:
    """
    Calls Qt's 'bool operator<=(const QCborMap &lhs, const QCborValueConstRef
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#operator<=

    Parameters
    ----------

    rhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.
    """
    #  bool operator<=(const QCborMap &lhs, const QCborValueConstRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK8QCborMapRK18QCborValueConstRef',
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
  def __ge__(self, rhs: QCborMap) -> bool:
    """
    Calls Qt's 'bool operator>=(const QCborMap &lhs, const QCborMap &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#operator>=

    Parameters
    ----------

    rhs : QCborMap
      Passed on as a value: Qt reads the C++ QCborMap, which stays Python's
      own.
    """
    #  bool operator>=(const QCborMap &lhs, const QCborMap &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK8QCborMapS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValue)
  def __ge__(self, rhs: QCborValue) -> bool:
    """
    Calls Qt's 'bool operator>=(const QCborMap &lhs, const QCborValue &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#operator>=

    Parameters
    ----------

    rhs : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  bool operator>=(const QCborMap &lhs, const QCborValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK8QCborMapRK10QCborValue',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValueConstRef)
  def __ge__(self, rhs: QCborValueConstRef) -> bool:
    """
    Calls Qt's 'bool operator>=(const QCborMap &lhs, const QCborValueConstRef
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#operator>=

    Parameters
    ----------

    rhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.
    """
    #  bool operator>=(const QCborMap &lhs, const QCborValueConstRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK8QCborMapRK18QCborValueConstRef',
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
    Notes what was given, for Qt's 'QCborMap::QCborMap()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#QCborMap
    """
    #  QCborMap::QCborMap()
    self._noteCreation(QCborMap, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QCborMapC1Ev',
    ))

  @overload(dict)
  def __init__(self, args: dict) -> None:
    """
    Does what Qt's 'QCborMap::QCborMap(std::initializer_list<value_type>
    args)' does, 'QCborMap({"a": 1, 2: b"x", "b": [None]})': a new QCborMap
    with each value put in at its key, at once. Written by hand on
    2026-12-22.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#QCborMap-3

    Parameters
    ----------

    args : dict
      The values by their keys. Each of both is what C++ makes a QCborValue
      of by itself, None for null, or bytes, a dict, list or tuple of such
      values.

    Raises
    ------

    TypeException
      A key or a value is none CBOR has.
    """
    from . import QCborValue
    pairs = [(ContainerPart._valueFor(QCborValue, 'key', key),
              ContainerPart._valueFor(QCborValue, 'value', value))
             for key, value in args.items()]
    #  QCborMap::QCborMap(), and what Qt's own constructor of a list does
    self._noteCreation(QCborMap, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QCborMapC1Ev',
    ))
    for key, value in pairs:
      QCborMap.insert(self, key, value)

  @overload(THIS)
  def __init__(self, other: QCborMap) -> None:
    """
    Calls Qt's 'QCborMap::QCborMap(const QCborMap &other)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#QCborMap

    Parameters
    ----------

    other : QCborMap
      Passed on as a value: Qt reads the C++ QCborMap, which stays Python's
      own.
    """
    #  QCborMap::QCborMap(const QCborMap &other)
    self._noteCreation(QCborMap, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QCborMapC1ERKS_', self._valueOf(other),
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
  def swap(self, other: QCborMap) -> None:
    """
    Calls Qt's 'void QCborMap::swap(QCborMap &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#swap

    Parameters
    ----------

    other : QCborMap
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QCborMap::swap(QCborMap &other)
    self.uglySide.call('ritual_ZN8QCborMap4swapERS_', self._valueOf(other))

  def clear(self) -> None:
    """
    Calls Qt's 'void QCborMap::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#clear
    """
    #  void QCborMap::clear()
    self.uglySide.call('ritual_ZN8QCborMap5clearEv')

  @overload(int)
  def take(self, key: int) -> QCborValue:
    """
    Calls Qt's 'QCborValue QCborMap::take(qint64 key)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#take

    Parameters
    ----------

    key : int
      Passed on as it is.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  QCborValue QCborMap::take(qint64 key)
    address = self.uglySide.call('ritual_ZN8QCborMap4takeEx', key)
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  @overload(QLatin1String)
  def take(self, key: QLatin1String) -> QCborValue:
    """
    Calls Qt's 'QCborValue QCborMap::take(QLatin1StringView key)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#take

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  QCborValue QCborMap::take(QLatin1StringView key)
    address = self.uglySide.call(
        'ritual_ZN8QCborMap4takeE13QLatin1String', self._valueOf(key),
    )
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  @overload(str)
  def take(self, key: str) -> QCborValue:
    """
    Calls Qt's 'QCborValue QCborMap::take(const QString &key)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#take

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  QCborValue QCborMap::take(const QString &key)
    address = self.uglySide.call('ritual_ZN8QCborMap4takeERK7QString', key)
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  @overload(QCborValue)
  def take(self, key: QCborValue) -> QCborValue:
    """
    Calls Qt's 'QCborValue QCborMap::take(const QCborValue &key)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#take

    Parameters
    ----------

    key : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  QCborValue QCborMap::take(const QCborValue &key)
    address = self.uglySide.call(
        'ritual_ZN8QCborMap4takeERK10QCborValue', self._valueOf(key),
    )
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  @overload(int)
  def remove(self, key: int) -> None:
    """
    Calls Qt's 'void QCborMap::remove(qint64 key)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#remove

    Parameters
    ----------

    key : int
      Passed on as it is.
    """
    #  void QCborMap::remove(qint64 key)
    self.uglySide.call('ritual_ZN8QCborMap6removeEx', key)

  @overload(QLatin1String)
  def remove(self, key: QLatin1String) -> None:
    """
    Calls Qt's 'void QCborMap::remove(QLatin1StringView key)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#remove

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  void QCborMap::remove(QLatin1StringView key)
    self.uglySide.call(
        'ritual_ZN8QCborMap6removeE13QLatin1String', self._valueOf(key),
    )

  @overload(str)
  def remove(self, key: str) -> None:
    """
    Calls Qt's 'void QCborMap::remove(const QString &key)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#remove

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QCborMap::remove(const QString &key)
    self.uglySide.call('ritual_ZN8QCborMap6removeERK7QString', key)

  @overload(QCborValue)
  def remove(self, key: QCborValue) -> None:
    """
    Calls Qt's 'void QCborMap::remove(const QCborValue &key)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#remove

    Parameters
    ----------

    key : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  void QCborMap::remove(const QCborValue &key)
    self.uglySide.call(
        'ritual_ZN8QCborMap6removeERK10QCborValue', self._valueOf(key),
    )

  def begin(self) -> Iterator:
    """
    Calls Qt's 'iterator QCborMap::begin()'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#begin

    Returns
    -------

    Iterator
      A new cute QCborMap::Iterator around the copy Qt gave back. Python owns
      it, and it holds this QCborMap.
    """
    #  iterator QCborMap::begin()
    address = self.uglySide.call('ritual_ZN8QCborMap5beginEv')
    iterator = QCborMap.Iterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator

  def end(self) -> Iterator:
    """
    Calls Qt's 'iterator QCborMap::end()'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#end

    Returns
    -------

    Iterator
      A new cute QCborMap::Iterator around the copy Qt gave back. Python owns
      it, and it holds this QCborMap.
    """
    #  iterator QCborMap::end()
    address = self.uglySide.call('ritual_ZN8QCborMap3endEv')
    iterator = QCborMap.Iterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator

  @overload(Iterator)
  def erase(self, it: Iterator) -> Iterator:
    """
    Calls Qt's 'iterator QCborMap::erase(iterator it)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#erase

    Parameters
    ----------

    it : Iterator
      Passed on as a value: Qt reads the C++ QCborMap::Iterator, which stays
      Python's own.

    Returns
    -------

    Iterator
      A new cute QCborMap::Iterator around the copy Qt gave back. Python owns
      it, and it holds this QCborMap.

    Raises
    ------

    ValueError
      'it' stands in another QCborMap, or in none.

    IndexError
      The QCborMap holds no pair where 'it' stands: at its end, past it, or
      before the first, where C++ would read and write without a look.
    """
    #  iterator QCborMap::erase(iterator it)
    it._placeIn(self)
    address = self.uglySide.call(
        'ritual_ZN8QCborMap5eraseENS_8IteratorE',
        it._getBareSide().getAddress(),
    )
    iterator = QCborMap.Iterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator

  @overload(ConstIterator)
  def erase(self, it: ConstIterator) -> Iterator:
    """
    Calls Qt's 'iterator QCborMap::erase(const_iterator it)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#erase

    Parameters
    ----------

    it : ConstIterator
      Passed on as a value: Qt reads the C++ QCborMap::ConstIterator, which
      stays Python's own.

    Returns
    -------

    Iterator
      A new cute QCborMap::Iterator around the copy Qt gave back. Python owns
      it, and it holds this QCborMap.

    Raises
    ------

    ValueError
      'it' stands in another QCborMap, or in none.

    IndexError
      The QCborMap holds no pair where 'it' stands: at its end, past it, or
      before the first, where C++ would read and write without a look.
    """
    #  iterator QCborMap::erase(const_iterator it)
    it._placeIn(self)
    address = self.uglySide.call(
        'ritual_ZN8QCborMap5eraseENS_13ConstIteratorE',
        it._getBareSide().getAddress(),
    )
    iterator = QCborMap.Iterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator

  @overload(Iterator)
  def extract(self, it: Iterator) -> QCborValue:
    """
    Calls Qt's 'QCborValue QCborMap::extract(iterator it)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#extract

    Parameters
    ----------

    it : Iterator
      Passed on as a value: Qt reads the C++ QCborMap::Iterator, which stays
      Python's own.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      'it' stands in another QCborMap, or in none.

    IndexError
      The QCborMap holds no pair where 'it' stands: at its end, past it, or
      before the first, where C++ would read and write without a look.
    """
    #  QCborValue QCborMap::extract(iterator it)
    it._placeIn(self)
    address = self.uglySide.call(
        'ritual_ZN8QCborMap7extractENS_8IteratorE',
        it._getBareSide().getAddress(),
    )
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  @overload(ConstIterator)
  def extract(self, it: ConstIterator) -> QCborValue:
    """
    Calls Qt's 'QCborValue QCborMap::extract(const_iterator it)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#extract

    Parameters
    ----------

    it : ConstIterator
      Passed on as a value: Qt reads the C++ QCborMap::ConstIterator, which
      stays Python's own.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      'it' stands in another QCborMap, or in none.

    IndexError
      The QCborMap holds no pair where 'it' stands: at its end, past it, or
      before the first, where C++ would read and write without a look.
    """
    #  QCborValue QCborMap::extract(const_iterator it)
    it._placeIn(self)
    address = self.uglySide.call(
        'ritual_ZN8QCborMap7extractENS_13ConstIteratorE',
        it._getBareSide().getAddress(),
    )
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  @overload(int)
  def find(self, key: int) -> Iterator:
    """
    Calls Qt's 'iterator QCborMap::find(qint64 key)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#find

    Parameters
    ----------

    key : int
      Passed on as it is.

    Returns
    -------

    Iterator
      A new cute QCborMap::Iterator around the copy Qt gave back. Python owns
      it, and it holds this QCborMap.
    """
    #  iterator QCborMap::find(qint64 key)
    address = self.uglySide.call('ritual_ZN8QCborMap4findEx', key)
    iterator = QCborMap.Iterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator

  @overload(QLatin1String)
  def find(self, key: QLatin1String) -> Iterator:
    """
    Calls Qt's 'iterator QCborMap::find(QLatin1StringView key)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#find

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    Iterator
      A new cute QCborMap::Iterator around the copy Qt gave back. Python owns
      it, and it holds this QCborMap.
    """
    #  iterator QCborMap::find(QLatin1StringView key)
    address = self.uglySide.call(
        'ritual_ZN8QCborMap4findE13QLatin1String', self._valueOf(key),
    )
    iterator = QCborMap.Iterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator

  @overload(str)
  def find(self, key: str) -> Iterator:
    """
    Calls Qt's 'iterator QCborMap::find(const QString &key)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#find

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Iterator
      A new cute QCborMap::Iterator around the copy Qt gave back. Python owns
      it, and it holds this QCborMap.
    """
    #  iterator QCborMap::find(const QString &key)
    address = self.uglySide.call('ritual_ZN8QCborMap4findERK7QString', key)
    iterator = QCborMap.Iterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator

  @overload(QCborValue)
  def find(self, key: QCborValue) -> Iterator:
    """
    Calls Qt's 'iterator QCborMap::find(const QCborValue &key)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#find

    Parameters
    ----------

    key : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.

    Returns
    -------

    Iterator
      A new cute QCborMap::Iterator around the copy Qt gave back. Python owns
      it, and it holds this QCborMap.
    """
    #  iterator QCborMap::find(const QCborValue &key)
    address = self.uglySide.call(
        'ritual_ZN8QCborMap4findERK10QCborValue', self._valueOf(key),
    )
    iterator = QCborMap.Iterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator

  @overload(int, QCborValue)
  def insert(self, key: int, value_: QCborValue) -> Iterator:
    """
    Calls Qt's 'iterator QCborMap::insert(qint64 key, const QCborValue
    &value_)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#insert

    Parameters
    ----------

    key : int
      Passed on as it is.

    value_ : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.

    Returns
    -------

    Iterator
      A new cute QCborMap::Iterator around the copy Qt gave back. Python owns
      it, and it holds this QCborMap.
    """
    #  iterator QCborMap::insert(qint64 key, const QCborValue &value_)
    address = self.uglySide.call(
        'ritual_ZN8QCborMap6insertExRK10QCborValue',
        key, self._valueOf(value_),
    )
    iterator = QCborMap.Iterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator

  @overload(QLatin1String, QCborValue)
  def insert(self, key: QLatin1String, value_: QCborValue) -> Iterator:
    """
    Calls Qt's 'iterator QCborMap::insert(QLatin1StringView key, const
    QCborValue &value_)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#insert

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    value_ : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.

    Returns
    -------

    Iterator
      A new cute QCborMap::Iterator around the copy Qt gave back. Python owns
      it, and it holds this QCborMap.
    """
    #  iterator QCborMap::insert(QLatin1StringView key, const QCborValue
    #      &value_)
    address = self.uglySide.call(
        'ritual_ZN8QCborMap6insertE13QLatin1StringRK10QCborValue',
        self._valueOf(key), self._valueOf(value_),
    )
    iterator = QCborMap.Iterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator

  @overload(str, QCborValue)
  def insert(self, key: str, value_: QCborValue) -> Iterator:
    """
    Calls Qt's 'iterator QCborMap::insert(const QString &key, const
    QCborValue &value_)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#insert

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    value_ : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.

    Returns
    -------

    Iterator
      A new cute QCborMap::Iterator around the copy Qt gave back. Python owns
      it, and it holds this QCborMap.
    """
    #  iterator QCborMap::insert(const QString &key, const QCborValue
    #      &value_)
    address = self.uglySide.call(
        'ritual_ZN8QCborMap6insertERK7QStringRK10QCborValue',
        key, self._valueOf(value_),
    )
    iterator = QCborMap.Iterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator

  @overload(QCborValue, QCborValue)
  def insert(self, key: QCborValue, value_: QCborValue) -> Iterator:
    """
    Calls Qt's 'iterator QCborMap::insert(const QCborValue &key, const
    QCborValue &value_)'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#insert

    Parameters
    ----------

    key : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.

    value_ : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.

    Returns
    -------

    Iterator
      A new cute QCborMap::Iterator around the copy Qt gave back. Python owns
      it, and it holds this QCborMap.
    """
    #  iterator QCborMap::insert(const QCborValue &key, const QCborValue
    #      &value_)
    address = self.uglySide.call(
        'ritual_ZN8QCborMap6insertERK10QCborValueS2_',
        self._valueOf(key), self._valueOf(value_),
    )
    iterator = QCborMap.Iterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator

  def asKeyValueRange(
      self,
  ) -> List[Tuple[QCborValueConstRef, QCborValueRef]]:
    """
    Gives the pairs of key and value of the QCborMap, as Qt's
    'QtPrivate::QKeyValueRange<QCborMap &> QCborMap::asKeyValueRange()'
    gives them to C++'s 'for (auto [key, value] : map.asKeyValueRange())':
    'for key, value in map.asKeyValueRange()'. Written by hand: what Qt
    gives, a QtPrivate::QKeyValueRange, is of Qt's private namespace, and
    no ritual on Qt's public API reads it; its 'begin()' and 'end()' are
    'keyValueBegin()' and 'keyValueEnd()' of the map, so Python walks
    those, as the range does: the pairs come as 'for key, value in
    map.keyValueBegin()' gives them, the key a QCborValueConstRef and the
    value a QCborValueRef, which writes into the map. Qt's
    'QtPrivate::QKeyValueRange<const QCborMap &>
    QCborMap::asKeyValueRange() const', its form for a map that does not
    change, takes in Python what this one takes: 'constKeyValueBegin'
    walks those pairs. The walk is made at the call, into a list of
    Python, which can be gone through again, as
    'QMediaMetaData.asKeyValueRange' gives one; each pair still stands in
    the map, as in C++, so the map must not change while the list is used.
    Each pair holds the map, so it lives as long as the list does, as in
    'for key, value in made().asKeyValueRange()'.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#asKeyValueRange

    Returns
    -------

    List[Tuple[QCborValueConstRef, QCborValueRef]]
      Each pair, '(key, value)', each standing in the map, in the order
      Qt keeps them.
    """
    #  QtPrivate::QKeyValueRange<QCborMap &> QCborMap::asKeyValueRange(),
    #      walked from its begin(), keyValueBegin(), to its end(),
    #      keyValueEnd()
    return list(self.keyValueBegin())

  def constKeyValueBegin(self) -> const_key_value_iterator:
    """
    Calls Qt's 'const_key_value_iterator QCborMap::constKeyValueBegin()
    const': an iterator standing at the first pair of key and value, which
    'for key, value in x.constKeyValueBegin()' walks. Written by hand: the
    iterator, a specialization of Qt's QKeyValueIterator, is the cute
    QCborMap.const_key_value_iterator.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#constKeyValueBegin

    Returns
    -------

    const_key_value_iterator
      A new cute QCborMap::const_key_value_iterator around the copy Qt gave
      back. Python owns it, and it holds this QCborMap.
    """
    #  const_key_value_iterator QCborMap::constKeyValueBegin() const
    address = self.uglySide.call('ritual_ZNK8QCborMap18constKeyValueBeginEv')
    iterator = QCborMap.const_key_value_iterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator

  def constKeyValueEnd(self) -> const_key_value_iterator:
    """
    Calls Qt's 'const_key_value_iterator QCborMap::constKeyValueEnd() const':
    an iterator standing past the last pair, where one going through the
    pairs ends: nothing to walk, and what 'it == x.constKeyValueEnd()'
    compares with. Written by hand: the iterator, a specialization of Qt's
    QKeyValueIterator, is the cute QCborMap.const_key_value_iterator.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#constKeyValueEnd

    Returns
    -------

    const_key_value_iterator
      A new cute QCborMap::const_key_value_iterator around the copy Qt gave
      back. Python owns it, and it holds this QCborMap.
    """
    #  const_key_value_iterator QCborMap::constKeyValueEnd() const
    address = self.uglySide.call('ritual_ZNK8QCborMap16constKeyValueEndEv')
    iterator = QCborMap.const_key_value_iterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator

  def keyValueBegin(self) -> key_value_iterator:
    """
    Calls Qt's 'key_value_iterator QCborMap::keyValueBegin()': an iterator
    standing at the first pair of key and value, which 'for key, value in
    x.keyValueBegin()' walks. Written by hand: the iterator, a specialization
    of Qt's QKeyValueIterator, is the cute QCborMap.key_value_iterator. Qt's
    'const_key_value_iterator QCborMap::keyValueBegin() const', its form for
    a map that does not change, takes in Python what this one takes:
    'constKeyValueBegin' gives that iterator.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#keyValueBegin

    Returns
    -------

    key_value_iterator
      A new cute QCborMap::key_value_iterator around the copy Qt gave back.
      Python owns it, and it holds this QCborMap.
    """
    #  key_value_iterator QCborMap::keyValueBegin()
    address = self.uglySide.call('ritual_ZN8QCborMap13keyValueBeginEv')
    iterator = QCborMap.key_value_iterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator

  def keyValueEnd(self) -> key_value_iterator:
    """
    Calls Qt's 'key_value_iterator QCborMap::keyValueEnd()': an iterator
    standing past the last pair, where one going through the pairs ends:
    nothing to walk, and what 'it == x.keyValueEnd()' compares with. Written
    by hand: the iterator, a specialization of Qt's QKeyValueIterator, is the
    cute QCborMap.key_value_iterator. Qt's 'const_key_value_iterator
    QCborMap::keyValueEnd() const', its form for a map that does not change,
    takes in Python what this one takes: 'constKeyValueEnd' gives that
    iterator.

    Qt's own words: https://doc.qt.io/qt-6/qcbormap.html#keyValueEnd

    Returns
    -------

    key_value_iterator
      A new cute QCborMap::key_value_iterator around the copy Qt gave back.
      Python owns it, and it holds this QCborMap.
    """
    #  key_value_iterator QCborMap::keyValueEnd()
    address = self.uglySide.call('ritual_ZN8QCborMap11keyValueEndEv')
    iterator = QCborMap.key_value_iterator._cuteOwning(address)
    #  The iterator reads this QCborMap as long as it lives.
    iterator._standOn(self)
    return iterator
