"""
QJsonArray binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qjsonarray.h, Qt 6.12.0. Changes made here are lost, save
#  '__getitem__', '__len__', written by hand on 2026-12-17, and
#  'ConstIterator', 'Iterator', written by hand on 2026-12-17, and
#  'const_iterator.__init__', 'const_iterator.__ge__',
#  'const_iterator.__le__', 'const_iterator.__gt__', 'const_iterator.__lt__',
#  'const_iterator.__ne__', 'const_iterator.__eq__',
#  'const_iterator.__sub__', 'const_iterator.__add__',
#  'const_iterator.__isub__', 'const_iterator.__iadd__', 'iterator.__init__',
#  'iterator.__ge__', 'iterator.__le__', 'iterator.__gt__',
#  'iterator.__lt__', 'iterator.__ne__', 'iterator.__eq__',
#  'iterator.__sub__', 'iterator.__add__', 'iterator.__isub__',
#  'iterator.__iadd__', 'insert', 'erase', 'const_iterator', 'iterator',
#  '__getitem__', 'const_iterator.__getitem__', 'iterator.__getitem__',
#  'replace', written by hand on 2026-12-18, and '__init__', '__setitem__',
#  '__implicit_from__', '__doc__', written by hand on 2026-12-22, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ._container_part import ContainerPart
from . import QList, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Iterator, Optional, Union

  from . import QDebug, QJsonValue, QJsonValueConstRef, QJsonValueRef
  from . import QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDebug = WAIT['QDebug']
  QJsonValue = WAIT['QJsonValue']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QJsonArray(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QJsonArray: a plain Python object standing in front
  of one C++ QJsonArray.

  C++ hands a QJsonArray around as a copy, so every C++ QJsonArray behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QJsonArray that has a ritual and that Python can
  call so far, 38 names in all: 'fromStringList', 'fromVariantList',
  'toVariantList', 'size', 'count', 'isEmpty', 'at', 'first', 'last',
  'prepend', 'append', 'removeAt', 'takeAt', 'removeFirst', 'removeLast',
  'insert', 'replace', 'contains', '__getitem__', 'swap', 'begin',
  'constBegin', 'cbegin', 'end', 'constEnd', 'cend', 'erase', '__add__',
  '__iadd__', '__lshift__', 'push_back', 'push_front', 'pop_front',
  'pop_back', 'empty', '__rlshift__', '__eq__', '__ne__'. 'array[i] = value'
  is written by hand. It can be made from Python, in 3 ways, of a list or a
  tuple of values too; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QJsonArray::~QJsonArray()': the destructor: Python removes its C++
    QJsonArray by it, and has no other use for it.
  - Qt's 'QJsonArray &QJsonArray::operator=(const QJsonArray &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QJsonArray::QJsonArray(QJsonArray &&other)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QJsonArray &QJsonArray::operator=(QJsonArray &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QJsonValue QJsonArray::operator[](qsizetype i) const': takes in
    Python what 'QJsonValueRef QJsonArray::operator[](qsizetype i)' takes.
  - Qt's 'const_iterator QJsonArray::begin() const': takes in Python what
    'iterator QJsonArray::begin()' takes.
  - Qt's 'const_iterator QJsonArray::end() const': takes in Python what
    'iterator QJsonArray::end()' takes.
  - Qt's 'bool operator==(const QJsonValue &lhs, const QJsonArray &rhs)':
    takes in Python what 'bool operator==(const QJsonArray &lhs, const
    QJsonValue &rhs)' takes.
  - Qt's 'bool operator!=(const QJsonValue &lhs, const QJsonArray &rhs)':
    takes in Python what 'bool operator!=(const QJsonArray &lhs, const
    QJsonValue &rhs)' takes.

  What has no ritual
  ------------------

  2 of the 55 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QJsonArray is created by 'QJsonArray(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QJsonArray back gives a copy the ritual made for
    Python, in a new cute QJsonArray.
  """

  #  The classes Qt writes inside QJsonArray, each a class in here as in C++.

  class const_iterator(ContainerPart, metaclass=MetaCute):
    """
    The cute side of Qt's QJsonArray::const_iterator: a plain Python object
    standing in front of one C++ QJsonArray::const_iterator.

    C++ hands a QJsonArray::const_iterator around as a copy, so every C++
    QJsonArray::const_iterator behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QJsonArray::const_iterator that has a ritual and
    that Python can call so far, 11 names in all: '__getitem__', '__iadd__',
    '__isub__', '__add__', '__sub__', '__eq__', '__ne__', '__lt__', '__gt__',
    '__le__', '__ge__'. It can be made from Python, in 3 ways; see
    '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QJsonArray::const_iterator::const_iterator(const iterator &o)':
      names 'QJsonArray::iterator', which stands beside this class inside
      'QJsonArray' and cannot be named from here.
    - Qt's 'const_iterator &QJsonArray::const_iterator::operator=(const
      const_iterator &other)': assignment: Python binds a name and has no
      operator for it.
    - Qt's 'const QJsonValueConstRef QJsonArray::const_iterator::operator*()
      const': an operator Python has no name for.
    - Qt's 'const QJsonValueConstRef
      *QJsonArray::const_iterator::operator->() const': an operator Python
      has no name for.
    - Qt's 'const_iterator &QJsonArray::const_iterator::operator++()': an
      operator Python has no name for.
    - Qt's 'const_iterator QJsonArray::const_iterator::operator++(int a0)':
      an operator Python has no name for.
    - Qt's 'const_iterator &QJsonArray::const_iterator::operator--()': an
      operator Python has no name for.
    - Qt's 'const_iterator QJsonArray::const_iterator::operator--(int a0)':
      an operator Python has no name for.
    - Qt's 'QJsonArray::const_iterator::~const_iterator()': the destructor:
      Python removes its C++ QJsonArray::const_iterator by it, and has no
      other use for it.

    What has no ritual
    ------------------

    2 of the 26 functions Qt declares: 2 not a gap.

    What to expect
    --------------

    - The C++ QJsonArray::const_iterator is created by
      'QJsonArray::const_iterator(...)' at once where it is handed a cute
      object, a list, a map or memory, which Qt reads as it is then, as C++
      does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QJsonArray::const_iterator back gives a copy the
      ritual made for Python, in a new cute QJsonArray::const_iterator.
    - It stands in the QJsonArray it was taken from, which it holds, and is
      looked for in it before each use that reads or writes at its place:
      where the QJsonArray has no value there, as at its end, each such use
      raises 'IndexError', where C++ reads and writes without a look; see
      'ContainerPart'. Comparing, copying and stepping it read nothing, and
      are taken anywhere. Written by hand on 2026-12-18.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QJsonArray = WAIT['QJsonArray']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QJsonArray::const_iterator'

    #  The rituals that look where one stands in its container; see
    #  'ContainerPart'.
    __find_rituals__ = {
        'QJsonArray': 'ritual_cute_json_array_const_iterator_find',
    }

    #  Qt's '~QJsonArray::const_iterator()'. Naming it makes this a value
    #  class: Python owns every C++ QJsonArray::const_iterator behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10QJsonArray14const_iteratorD1Ev'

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

    def __copy__(self) -> const_iterator:
      """
      Gives a new QJsonArray::const_iterator made by Qt's copy constructor: a
      C++ QJsonArray::const_iterator of its own, which Python owns, holding
      what this one holds.
      """
      return QJsonArray.const_iterator(self)

    def __deepcopy__(self, memo: dict) -> const_iterator:
      """As '__copy__': C++ copies a QJsonArray::const_iterator whole."""
      return QJsonArray.const_iterator(self)

    @overload(int)
    def __getitem__(self, j: int) -> QJsonValueConstRef:
      """
      Calls Qt's 'QJsonValueConstRef
      QJsonArray::const_iterator::operator[](qsizetype j) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-const_iterator.html#operator[]

      Parameters
      ----------

      j : int
        Passed on as it is.

      Returns
      -------

      QJsonValueConstRef
        A new cute QJsonValueConstRef around the copy Qt gave back. Python
        owns it.

      Raises
      ------

      IndexError
        The container this one stands in has no value 'j' places from it,
        where C++ would read without a look.
      """
      #  QJsonValueConstRef QJsonArray::const_iterator::operator[](qsizetype
      #      j) const
      self._lookAt(j)
      address = self._getBareSide().call(
          'ritual_ZNK10QJsonArray14const_iteratorixEx', j,
      )
      from . import QJsonValueConstRef
      return QJsonValueConstRef._cuteBeside(address, self)

    @overload(int)
    def __iadd__(self, j: int) -> QJsonArray.const_iterator:
      """
      Calls Qt's 'const_iterator
      &QJsonArray::const_iterator::operator+=(qsizetype j)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-const_iterator.html#operator+=

      Parameters
      ----------

      j : int
        Passed on as it is.
      """
      #  const_iterator &QJsonArray::const_iterator::operator+=(qsizetype j)
      self._getBareSide().call(
          'ritual_ZN10QJsonArray14const_iteratorpLEx', j)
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
    def __isub__(self, j: int) -> QJsonArray.const_iterator:
      """
      Calls Qt's 'const_iterator
      &QJsonArray::const_iterator::operator-=(qsizetype j)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-const_iterator.html#operator-=

      Parameters
      ----------

      j : int
        Passed on as it is.
      """
      #  const_iterator &QJsonArray::const_iterator::operator-=(qsizetype j)
      self._getBareSide().call(
          'ritual_ZN10QJsonArray14const_iteratormIEx', j)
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
    def __add__(self, j: int) -> QJsonArray.const_iterator:
      """
      Calls Qt's 'const_iterator
      QJsonArray::const_iterator::operator+(qsizetype j) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-const_iterator.html#operator+

      Parameters
      ----------

      j : int
        Passed on as it is.

      Returns
      -------

      QJsonArray.const_iterator
        A new cute QJsonArray::const_iterator around the copy Qt gave back.
        Python owns it.
      """
      #  const_iterator QJsonArray::const_iterator::operator+(qsizetype j)
      #      const
      address = self._getBareSide().call(
          'ritual_ZNK10QJsonArray14const_iteratorplEx', j,
      )
      return QJsonArray.const_iterator._cuteBeside(address, self)

    @overload.fallback
    def __add__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __sub__(self, j: int) -> QJsonArray.const_iterator:
      """
      Calls Qt's 'const_iterator
      QJsonArray::const_iterator::operator-(qsizetype j) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-const_iterator.html#operator-

      Parameters
      ----------

      j : int
        Passed on as it is.

      Returns
      -------

      QJsonArray.const_iterator
        A new cute QJsonArray::const_iterator around the copy Qt gave back.
        Python owns it.
      """
      #  const_iterator QJsonArray::const_iterator::operator-(qsizetype j)
      #      const
      address = self._getBareSide().call(
          'ritual_ZNK10QJsonArray14const_iteratormiEx', j,
      )
      return QJsonArray.const_iterator._cuteBeside(address, self)

    @overload(THIS)
    def __sub__(self, j: QJsonArray.const_iterator) -> int:
      """
      Calls Qt's 'qsizetype
      QJsonArray::const_iterator::operator-(const_iterator j) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-const_iterator.html#operator-

      Parameters
      ----------

      j : QJsonArray.const_iterator
        Passed on as a value: Qt reads the C++ QJsonArray::const_iterator,
        which stays Python's own.
      """
      #  qsizetype QJsonArray::const_iterator::operator-(const_iterator j)
      #      const
      return self._getBareSide().call(
          'ritual_ZNK10QJsonArray14const_iteratormiES0_',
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
    def __eq__(self, rhs: QJsonArray.const_iterator) -> bool:
      """
      Calls Qt's 'bool operator==(const const_iterator &lhs, const
      const_iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-const_iterator.html#operator==

      Parameters
      ----------

      rhs : QJsonArray.const_iterator
        Passed on as a value: Qt reads the C++ QJsonArray::const_iterator,
        which stays Python's own.
      """
      #  bool operator==(const const_iterator &lhs, const const_iterator
      #      &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZeqRKN10QJsonArray14const_iteratorES2_',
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
    def __ne__(self, rhs: QJsonArray.const_iterator) -> bool:
      """
      Calls Qt's 'bool operator!=(const const_iterator &lhs, const
      const_iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-const_iterator.html#operator!=

      Parameters
      ----------

      rhs : QJsonArray.const_iterator
        Passed on as a value: Qt reads the C++ QJsonArray::const_iterator,
        which stays Python's own.
      """
      #  bool operator!=(const const_iterator &lhs, const const_iterator
      #      &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZneRKN10QJsonArray14const_iteratorES2_',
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
    def __lt__(self, rhs: QJsonArray.const_iterator) -> bool:
      """
      Calls Qt's 'bool operator<(const const_iterator &lhs, const
      const_iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-const_iterator.html#operator<

      Parameters
      ----------

      rhs : QJsonArray.const_iterator
        Passed on as a value: Qt reads the C++ QJsonArray::const_iterator,
        which stays Python's own.
      """
      #  bool operator<(const const_iterator &lhs, const const_iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZltRKN10QJsonArray14const_iteratorES2_',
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
    def __gt__(self, rhs: QJsonArray.const_iterator) -> bool:
      """
      Calls Qt's 'bool operator>(const const_iterator &lhs, const
      const_iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-const_iterator.html#operator>

      Parameters
      ----------

      rhs : QJsonArray.const_iterator
        Passed on as a value: Qt reads the C++ QJsonArray::const_iterator,
        which stays Python's own.
      """
      #  bool operator>(const const_iterator &lhs, const const_iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZgtRKN10QJsonArray14const_iteratorES2_',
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
    def __le__(self, rhs: QJsonArray.const_iterator) -> bool:
      """
      Calls Qt's 'bool operator<=(const const_iterator &lhs, const
      const_iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-const_iterator.html#operator<=

      Parameters
      ----------

      rhs : QJsonArray.const_iterator
        Passed on as a value: Qt reads the C++ QJsonArray::const_iterator,
        which stays Python's own.
      """
      #  bool operator<=(const const_iterator &lhs, const const_iterator
      #      &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZleRKN10QJsonArray14const_iteratorES2_',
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
    def __ge__(self, rhs: QJsonArray.const_iterator) -> bool:
      """
      Calls Qt's 'bool operator>=(const const_iterator &lhs, const
      const_iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-const_iterator.html#operator>=

      Parameters
      ----------

      rhs : QJsonArray.const_iterator
        Passed on as a value: Qt reads the C++ QJsonArray::const_iterator,
        which stays Python's own.
      """
      #  bool operator>=(const const_iterator &lhs, const const_iterator
      #      &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZgeRKN10QJsonArray14const_iteratorES2_',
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
      'QJsonArray::const_iterator::const_iterator()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-const_iterator.html#const_iterator
      """
      #  QJsonArray::const_iterator::const_iterator()
      self._noteCreation(QJsonArray.const_iterator, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN10QJsonArray14const_iteratorC1Ev',
      ))

    @overload(QJsonArray, int)
    @overload(NoneType, int)
    def __init__(self, array: Optional[QJsonArray], index: int) -> None:
      """
      Calls Qt's 'QJsonArray::const_iterator::const_iterator(const QJsonArray
      *array, qsizetype index)' at once, as C++ does: Qt reads what it is
      handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-const_iterator.html#const_iterator

      Parameters
      ----------

      array : Optional[QJsonArray]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      index : int
        Passed on as it is.
      """
      #  QJsonArray::const_iterator::const_iterator(const QJsonArray *array,
      #      qsizetype index)
      self._noteCreation(QJsonArray.const_iterator, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN10QJsonArray14const_iteratorC1EPKS_x',
          self._lentAddressOf(array), index,
      ))
      #  It stands in the QJsonArray, which it holds; see
      #  'ContainerPart'.
      if array is not None:
        self._standOn(array)
      self._getBareSide()

    @overload(THIS)
    def __init__(self, other: QJsonArray.const_iterator) -> None:
      """
      Calls Qt's 'QJsonArray::const_iterator::const_iterator(const
      const_iterator &other)' at once, as C++ does: Qt reads what it is
      handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-const_iterator.html#const_iterator

      Parameters
      ----------

      other : QJsonArray.const_iterator
        Passed on as a value: Qt reads the C++ QJsonArray::const_iterator,
        which stays Python's own.
      """
      #  QJsonArray::const_iterator::const_iterator(const const_iterator
      #      &other)
      self._noteCreation(QJsonArray.const_iterator, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN10QJsonArray14const_iteratorC1ERKS0_',
          other._getBareSide().getAddress(),
      ))
      #  The copy stands in the container the one copied stands in.
      self._standOn(*(other.__stands_on__ or ()))
      self._getBareSide()

  #  Qt's other name for it: 'typedef const_iterator ConstIterator;'.
  ConstIterator = const_iterator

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

  class iterator(ContainerPart, metaclass=MetaCute):
    """
    The cute side of Qt's QJsonArray::iterator: a plain Python object
    standing in front of one C++ QJsonArray::iterator.

    C++ hands a QJsonArray::iterator around as a copy, so every C++
    QJsonArray::iterator behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QJsonArray::iterator that has a ritual and that
    Python can call so far, 11 names in all: '__getitem__', '__iadd__',
    '__isub__', '__add__', '__sub__', '__eq__', '__ne__', '__lt__', '__gt__',
    '__le__', '__ge__'. It can be made from Python, in 3 ways; see
    '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'iterator &QJsonArray::iterator::operator=(const iterator
      &other)': assignment: Python binds a name and has no operator for it.
    - Qt's 'QJsonValueRef QJsonArray::iterator::operator*() const': an
      operator Python has no name for.
    - Qt's 'const QJsonValueConstRef *QJsonArray::iterator::operator->()
      const': an operator Python has no name for.
    - Qt's 'QJsonValueRef *QJsonArray::iterator::operator->()': an operator
      Python has no name for.
    - Qt's 'iterator &QJsonArray::iterator::operator++()': an operator Python
      has no name for.
    - Qt's 'iterator QJsonArray::iterator::operator++(int a0)': an operator
      Python has no name for.
    - Qt's 'iterator &QJsonArray::iterator::operator--()': an operator Python
      has no name for.
    - Qt's 'iterator QJsonArray::iterator::operator--(int a0)': an operator
      Python has no name for.
    - Qt's 'bool operator==(const iterator &lhs, const const_iterator &rhs)':
      names 'QJsonArray::const_iterator', which stands beside this class
      inside 'QJsonArray' and cannot be named from here.
    - Qt's 'bool operator!=(const iterator &lhs, const const_iterator &rhs)':
      names 'QJsonArray::const_iterator', which stands beside this class
      inside 'QJsonArray' and cannot be named from here.
    - Qt's 'bool operator<(const iterator &lhs, const const_iterator &rhs)':
      names 'QJsonArray::const_iterator', which stands beside this class
      inside 'QJsonArray' and cannot be named from here.
    - Qt's 'bool operator>(const iterator &lhs, const const_iterator &rhs)':
      names 'QJsonArray::const_iterator', which stands beside this class
      inside 'QJsonArray' and cannot be named from here.
    - Qt's 'bool operator<=(const iterator &lhs, const const_iterator &rhs)':
      names 'QJsonArray::const_iterator', which stands beside this class
      inside 'QJsonArray' and cannot be named from here.
    - Qt's 'bool operator>=(const iterator &lhs, const const_iterator &rhs)':
      names 'QJsonArray::const_iterator', which stands beside this class
      inside 'QJsonArray' and cannot be named from here.
    - Qt's 'bool operator==(const const_iterator &lhs, const iterator &rhs)':
      names 'QJsonArray::const_iterator', which stands beside this class
      inside 'QJsonArray' and cannot be named from here.
    - Qt's 'bool operator!=(const const_iterator &lhs, const iterator &rhs)':
      names 'QJsonArray::const_iterator', which stands beside this class
      inside 'QJsonArray' and cannot be named from here.
    - Qt's 'bool operator<(const const_iterator &lhs, const iterator &rhs)':
      names 'QJsonArray::const_iterator', which stands beside this class
      inside 'QJsonArray' and cannot be named from here.
    - Qt's 'bool operator>(const const_iterator &lhs, const iterator &rhs)':
      names 'QJsonArray::const_iterator', which stands beside this class
      inside 'QJsonArray' and cannot be named from here.
    - Qt's 'bool operator<=(const const_iterator &lhs, const iterator &rhs)':
      names 'QJsonArray::const_iterator', which stands beside this class
      inside 'QJsonArray' and cannot be named from here.
    - Qt's 'bool operator>=(const const_iterator &lhs, const iterator &rhs)':
      names 'QJsonArray::const_iterator', which stands beside this class
      inside 'QJsonArray' and cannot be named from here.
    - Qt's 'QJsonArray::iterator::~iterator()': the destructor: Python
      removes its C++ QJsonArray::iterator by it, and has no other use for
      it.

    What has no ritual
    ------------------

    4 of the 40 functions Qt declares: 4 not a gap.

    What to expect
    --------------

    - The C++ QJsonArray::iterator is created by 'QJsonArray::iterator(...)'
      at once where it is handed a cute object, a list, a map or memory,
      which Qt reads as it is then, as C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QJsonArray::iterator back gives a copy the ritual
      made for Python, in a new cute QJsonArray::iterator.
    - It stands in the QJsonArray it was taken from, which it holds, and is
      looked for in it before each use that reads or writes at its place:
      where the QJsonArray has no value there, as at its end, each such use
      raises 'IndexError', where C++ reads and writes without a look; see
      'ContainerPart'. Comparing, copying and stepping it read nothing, and
      are taken anywhere. Written by hand on 2026-12-18.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QJsonArray = WAIT['QJsonArray']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QJsonArray::iterator'

    #  The rituals that look where one stands in its container; see
    #  'ContainerPart'.
    __find_rituals__ = {
        'QJsonArray': 'ritual_cute_json_array_iterator_find',
    }

    #  Qt's '~QJsonArray::iterator()'. Naming it makes this a value class:
    #  Python owns every C++ QJsonArray::iterator behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10QJsonArray8iteratorD1Ev'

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

    def __copy__(self) -> iterator:
      """
      Gives a new QJsonArray::iterator made by Qt's copy constructor: a C++
      QJsonArray::iterator of its own, which Python owns, holding what this
      one holds.
      """
      return QJsonArray.iterator(self)

    def __deepcopy__(self, memo: dict) -> iterator:
      """As '__copy__': C++ copies a QJsonArray::iterator whole."""
      return QJsonArray.iterator(self)

    @overload(int)
    def __getitem__(self, j: int) -> QJsonValueRef:
      """
      Calls Qt's 'QJsonValueRef QJsonArray::iterator::operator[](qsizetype j)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-iterator.html#operator[]

      Parameters
      ----------

      j : int
        Passed on as it is.

      Returns
      -------

      QJsonValueRef
        A new cute QJsonValueRef around the copy Qt gave back. Python owns
        it.

      Raises
      ------

      IndexError
        The container this one stands in has no value 'j' places from it,
        where C++ would read without a look.
      """
      #  QJsonValueRef QJsonArray::iterator::operator[](qsizetype j) const
      self._lookAt(j)
      address = self._getBareSide().call(
          'ritual_ZNK10QJsonArray8iteratorixEx', j)
      from . import QJsonValueRef
      return QJsonValueRef._cuteBeside(address, self)

    @overload(int)
    def __iadd__(self, j: int) -> QJsonArray.iterator:
      """
      Calls Qt's 'iterator &QJsonArray::iterator::operator+=(qsizetype j)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-iterator.html#operator+=

      Parameters
      ----------

      j : int
        Passed on as it is.
      """
      #  iterator &QJsonArray::iterator::operator+=(qsizetype j)
      self._getBareSide().call('ritual_ZN10QJsonArray8iteratorpLEx', j)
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
    def __isub__(self, j: int) -> QJsonArray.iterator:
      """
      Calls Qt's 'iterator &QJsonArray::iterator::operator-=(qsizetype j)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-iterator.html#operator-=

      Parameters
      ----------

      j : int
        Passed on as it is.
      """
      #  iterator &QJsonArray::iterator::operator-=(qsizetype j)
      self._getBareSide().call('ritual_ZN10QJsonArray8iteratormIEx', j)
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
    def __add__(self, j: int) -> QJsonArray.iterator:
      """
      Calls Qt's 'iterator QJsonArray::iterator::operator+(qsizetype j)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-iterator.html#operator+

      Parameters
      ----------

      j : int
        Passed on as it is.

      Returns
      -------

      QJsonArray.iterator
        A new cute QJsonArray::iterator around the copy Qt gave back. Python
        owns it.
      """
      #  iterator QJsonArray::iterator::operator+(qsizetype j) const
      address = self._getBareSide().call(
          'ritual_ZNK10QJsonArray8iteratorplEx', j)
      return QJsonArray.iterator._cuteBeside(address, self)

    @overload.fallback
    def __add__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __sub__(self, j: int) -> QJsonArray.iterator:
      """
      Calls Qt's 'iterator QJsonArray::iterator::operator-(qsizetype j)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-iterator.html#operator-

      Parameters
      ----------

      j : int
        Passed on as it is.

      Returns
      -------

      QJsonArray.iterator
        A new cute QJsonArray::iterator around the copy Qt gave back. Python
        owns it.
      """
      #  iterator QJsonArray::iterator::operator-(qsizetype j) const
      address = self._getBareSide().call(
          'ritual_ZNK10QJsonArray8iteratormiEx', j)
      return QJsonArray.iterator._cuteBeside(address, self)

    @overload(THIS)
    def __sub__(self, j: QJsonArray.iterator) -> int:
      """
      Calls Qt's 'qsizetype QJsonArray::iterator::operator-(iterator j)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-iterator.html#operator-

      Parameters
      ----------

      j : QJsonArray.iterator
        Passed on as a value: Qt reads the C++ QJsonArray::iterator, which
        stays Python's own.
      """
      #  qsizetype QJsonArray::iterator::operator-(iterator j) const
      return self._getBareSide().call(
          'ritual_ZNK10QJsonArray8iteratormiES0_',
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
    def __eq__(self, rhs: QJsonArray.iterator) -> bool:
      """
      Calls Qt's 'bool operator==(const iterator &lhs, const iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-iterator.html#operator==

      Parameters
      ----------

      rhs : QJsonArray.iterator
        Passed on as a value: Qt reads the C++ QJsonArray::iterator, which
        stays Python's own.
      """
      #  bool operator==(const iterator &lhs, const iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZeqRKN10QJsonArray8iteratorES2_',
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
    def __ne__(self, rhs: QJsonArray.iterator) -> bool:
      """
      Calls Qt's 'bool operator!=(const iterator &lhs, const iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-iterator.html#operator!=

      Parameters
      ----------

      rhs : QJsonArray.iterator
        Passed on as a value: Qt reads the C++ QJsonArray::iterator, which
        stays Python's own.
      """
      #  bool operator!=(const iterator &lhs, const iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZneRKN10QJsonArray8iteratorES2_',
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
    def __lt__(self, rhs: QJsonArray.iterator) -> bool:
      """
      Calls Qt's 'bool operator<(const iterator &lhs, const iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-iterator.html#operator<

      Parameters
      ----------

      rhs : QJsonArray.iterator
        Passed on as a value: Qt reads the C++ QJsonArray::iterator, which
        stays Python's own.
      """
      #  bool operator<(const iterator &lhs, const iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZltRKN10QJsonArray8iteratorES2_',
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
    def __gt__(self, rhs: QJsonArray.iterator) -> bool:
      """
      Calls Qt's 'bool operator>(const iterator &lhs, const iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-iterator.html#operator>

      Parameters
      ----------

      rhs : QJsonArray.iterator
        Passed on as a value: Qt reads the C++ QJsonArray::iterator, which
        stays Python's own.
      """
      #  bool operator>(const iterator &lhs, const iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZgtRKN10QJsonArray8iteratorES2_',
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
    def __le__(self, rhs: QJsonArray.iterator) -> bool:
      """
      Calls Qt's 'bool operator<=(const iterator &lhs, const iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-iterator.html#operator<=

      Parameters
      ----------

      rhs : QJsonArray.iterator
        Passed on as a value: Qt reads the C++ QJsonArray::iterator, which
        stays Python's own.
      """
      #  bool operator<=(const iterator &lhs, const iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZleRKN10QJsonArray8iteratorES2_',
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
    def __ge__(self, rhs: QJsonArray.iterator) -> bool:
      """
      Calls Qt's 'bool operator>=(const iterator &lhs, const iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-iterator.html#operator>=

      Parameters
      ----------

      rhs : QJsonArray.iterator
        Passed on as a value: Qt reads the C++ QJsonArray::iterator, which
        stays Python's own.
      """
      #  bool operator>=(const iterator &lhs, const iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZgeRKN10QJsonArray8iteratorES2_',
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
      Notes what was given, for Qt's 'QJsonArray::iterator::iterator()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-iterator.html#iterator
      """
      #  QJsonArray::iterator::iterator()
      self._noteCreation(QJsonArray.iterator, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN10QJsonArray8iteratorC1Ev',
      ))

    @overload(QJsonArray, int)
    @overload(NoneType, int)
    def __init__(self, array: Optional[QJsonArray], index: int) -> None:
      """
      Calls Qt's 'QJsonArray::iterator::iterator(QJsonArray *array, qsizetype
      index)' at once, as C++ does: Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-iterator.html#iterator

      Parameters
      ----------

      array : Optional[QJsonArray]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      index : int
        Passed on as it is.
      """
      #  QJsonArray::iterator::iterator(QJsonArray *array, qsizetype index)
      self._noteCreation(QJsonArray.iterator, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN10QJsonArray8iteratorC1EPS_x',
          self._lentAddressOf(array), index,
      ))
      #  It stands in the QJsonArray, which it holds; see
      #  'ContainerPart'.
      if array is not None:
        self._standOn(array)
      self._getBareSide()

    @overload(THIS)
    def __init__(self, other: QJsonArray.iterator) -> None:
      """
      Calls Qt's 'QJsonArray::iterator::iterator(const iterator &other)' at
      once, as C++ does: Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonarray-iterator.html#iterator

      Parameters
      ----------

      other : QJsonArray.iterator
        Passed on as a value: Qt reads the C++ QJsonArray::iterator, which
        stays Python's own.
      """
      #  QJsonArray::iterator::iterator(const iterator &other)
      self._noteCreation(QJsonArray.iterator, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN10QJsonArray8iteratorC1ERKS0_',
          other._getBareSide().getAddress(),
      ))
      #  The copy stands in the container the one copied stands in.
      self._standOn(*(other.__stands_on__ or ()))
      self._getBareSide()

  #  Qt's other name for it: 'typedef iterator Iterator;'.
  Iterator = iterator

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
  def fromStringList(list: QStringList) -> QJsonArray:
    """
    Calls Qt's 'QJsonArray QJsonArray::fromStringList(const QStringList
    &list)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#fromStringList

    Parameters
    ----------

    list : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QJsonArray
      A new cute QJsonArray around the copy Qt gave back. Python owns it.
    """
    #  QJsonArray QJsonArray::fromStringList(const QStringList &list)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN10QJsonArray14fromStringListERK5QListI7QStringE',
        CuteMixin._valueOf(list),
    )
    return QJsonArray._cuteOwning(address)

  @staticmethod
  @overload(QList[QVariant])
  def fromVariantList(list: QList[QVariant]) -> QJsonArray:
    """
    Calls Qt's 'QJsonArray QJsonArray::fromVariantList(const QVariantList
    &list)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#fromVariantList

    Parameters
    ----------

    list : QList[QVariant]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QJsonArray
      A new cute QJsonArray around the copy Qt gave back. Python owns it.
    """
    #  QJsonArray QJsonArray::fromVariantList(const QVariantList &list)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN10QJsonArray15fromVariantListERK5QListI8QVariantE',
        CuteMixin._valueOf(list),
    )
    return QJsonArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QJsonArray'

  #  What C++ makes a QJsonArray of, unasked, where a QJsonArray is taken: Qt
  #  does not declare its constructor taking the values one by one
  #  'explicit', and a list or a tuple of Python is what holds them. A call
  #  given one where a QJsonArray is taken makes one of it; see 'CuteSpace'.
  #  Written by hand on 2026-12-22.
  __implicit_from__ = ('list', 'tuple')

  #  Qt's '~QJsonArray()'. Naming it makes this a value class: Python owns
  #  every C++ QJsonArray behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QJsonArrayD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def toVariantList(self) -> QList[QVariant]:
    """
    Calls Qt's 'QVariantList QJsonArray::toVariantList() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#toVariantList

    Returns
    -------

    QList[QVariant]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QVariantList QJsonArray::toVariantList() const
    address = self.uglySide.call('ritual_ZNK10QJsonArray13toVariantListEv')
    from . import QVariant
    return QList[QVariant]._cuteOwning(address)

  def size(self) -> int:
    """
    Calls Qt's 'qsizetype QJsonArray::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#size
    """
    #  qsizetype QJsonArray::size() const
    return self.uglySide.call('ritual_ZNK10QJsonArray4sizeEv')

  def count(self) -> int:
    """
    Calls Qt's 'qsizetype QJsonArray::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#count
    """
    #  qsizetype QJsonArray::count() const
    return self.uglySide.call('ritual_ZNK10QJsonArray5countEv')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QJsonArray::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#isEmpty
    """
    #  bool QJsonArray::isEmpty() const
    return self.uglySide.call('ritual_ZNK10QJsonArray7isEmptyEv')

  @overload(int)
  def at(self, i: int) -> QJsonValue:
    """
    Calls Qt's 'QJsonValue QJsonArray::at(qsizetype i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#at

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  QJsonValue QJsonArray::at(qsizetype i) const
    address = self.uglySide.call('ritual_ZNK10QJsonArray2atEx', i)
    from . import QJsonValue
    return QJsonValue._cuteOwning(address)

  def first(self) -> QJsonValue:
    """
    Calls Qt's 'QJsonValue QJsonArray::first() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#first

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  QJsonValue QJsonArray::first() const
    address = self.uglySide.call('ritual_ZNK10QJsonArray5firstEv')
    from . import QJsonValue
    return QJsonValue._cuteOwning(address)

  def last(self) -> QJsonValue:
    """
    Calls Qt's 'QJsonValue QJsonArray::last() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#last

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  QJsonValue QJsonArray::last() const
    address = self.uglySide.call('ritual_ZNK10QJsonArray4lastEv')
    from . import QJsonValue
    return QJsonValue._cuteOwning(address)

  @overload(QJsonValue)
  def contains(self, element: QJsonValue) -> bool:
    """
    Calls Qt's 'bool QJsonArray::contains(const QJsonValue &element) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#contains

    Parameters
    ----------

    element : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.
    """
    #  bool QJsonArray::contains(const QJsonValue &element) const
    return self.uglySide.call(
        'ritual_ZNK10QJsonArray8containsERK10QJsonValue',
        self._valueOf(element),
    )

  def constBegin(self) -> const_iterator:
    """
    Calls Qt's 'const_iterator QJsonArray::constBegin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#constBegin

    Returns
    -------

    const_iterator
      A new cute QJsonArray::const_iterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QJsonArray::constBegin() const
    address = self.uglySide.call('ritual_ZNK10QJsonArray10constBeginEv')
    return QJsonArray.const_iterator._cuteIn(address, self)

  def cbegin(self) -> const_iterator:
    """
    Calls Qt's 'const_iterator QJsonArray::cbegin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#cbegin

    Returns
    -------

    const_iterator
      A new cute QJsonArray::const_iterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QJsonArray::cbegin() const
    address = self.uglySide.call('ritual_ZNK10QJsonArray6cbeginEv')
    return QJsonArray.const_iterator._cuteIn(address, self)

  def constEnd(self) -> const_iterator:
    """
    Calls Qt's 'const_iterator QJsonArray::constEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#constEnd

    Returns
    -------

    const_iterator
      A new cute QJsonArray::const_iterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QJsonArray::constEnd() const
    address = self.uglySide.call('ritual_ZNK10QJsonArray8constEndEv')
    return QJsonArray.const_iterator._cuteIn(address, self)

  def cend(self) -> const_iterator:
    """
    Calls Qt's 'const_iterator QJsonArray::cend() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#cend

    Returns
    -------

    const_iterator
      A new cute QJsonArray::const_iterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QJsonArray::cend() const
    address = self.uglySide.call('ritual_ZNK10QJsonArray4cendEv')
    return QJsonArray.const_iterator._cuteIn(address, self)

  def empty(self) -> bool:
    """
    Calls Qt's 'bool QJsonArray::empty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#empty
    """
    #  bool QJsonArray::empty() const
    return self.uglySide.call('ritual_ZNK10QJsonArray5emptyEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QJsonArray:
    """
    Gives a new QJsonArray made by Qt's copy constructor: a C++ QJsonArray of
    its own, which Python owns, holding what this one holds.
    """
    return QJsonArray(self)

  def __deepcopy__(self, memo: dict) -> QJsonArray:
    """As '__copy__': C++ copies a QJsonArray whole."""
    return QJsonArray(self)

  def __iter__(self) -> Iterator[QJsonValue]:
    """
    Gives each element in turn, as 'at' gives it, from the first up to the
    count 'size' gives. Qt goes through them by 'begin()' and 'end()', whose
    iterators have no cute class: this stands in for them.
    """
    for index in range(self.size()):
      yield self.at(index)

  @overload(int)
  def __getitem__(self, i: int) -> QJsonValueRef:
    """
    Calls Qt's 'QJsonValueRef QJsonArray::operator[](qsizetype i)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#operator[]

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    QJsonValueRef
      A new cute QJsonValueRef around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      There is no such place, where C++ may end the program; 'at' gives a
      QJsonValue that is undefined. A negative one is counted from the end,
      as in a list of Python.
    """
    #  QJsonValueRef QJsonArray::operator[](qsizetype i)
    i = self._placeFromEnd(i, self.size())
    address = self.uglySide.call('ritual_ZN10QJsonArrayixEx', i)
    from . import QJsonValueRef
    return QJsonValueRef._cuteIn(address, self)

  @overload(int, object)
  def __setitem__(self, i: int, value: object) -> None:
    """
    Puts a value in the place of the one that stands at a place, as C++
    writes it with Qt's 'QJsonValueRef QJsonArray::operator[](qsizetype i)':
    'array[0] = 5'. Written by hand on 2026-12-22.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#operator-5b-5d

    Parameters
    ----------

    i : int
      The place. A negative one is counted from the end, as in a list of
      Python.

    value : object
      What C++ makes a QJsonValue of by itself, None for null, or a dict,
      list or tuple of such values.

    Raises
    ------

    IndexError
      There is no such place; 'append' puts a value at the end.

    TypeException
      The value is none JSON has.
    """
    from . import QJsonValue
    place = self._placeFromEnd(i, self.size())
    given = ContainerPart._valueFor(QJsonValue, 'value', value)
    QJsonArray.replace(self, place, given)

  def __len__(self) -> int:
    """Gives how many values it holds, as 'size()'. Written by hand."""
    return self.size()

  @overload(QJsonValue)
  def __add__(self, v: QJsonValue) -> QJsonArray:
    """
    Calls Qt's 'QJsonArray QJsonArray::operator+(const QJsonValue &v) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#operator+

    Parameters
    ----------

    v : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.

    Returns
    -------

    QJsonArray
      A new cute QJsonArray around the copy Qt gave back. Python owns it.
    """
    #  QJsonArray QJsonArray::operator+(const QJsonValue &v) const
    address = self.uglySide.call(
        'ritual_ZNK10QJsonArrayplERK10QJsonValue', self._valueOf(v),
    )
    return QJsonArray._cuteOwning(address)

  @overload.fallback
  def __add__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QJsonValue)
  def __iadd__(self, v: QJsonValue) -> QJsonArray:
    """
    Calls Qt's 'QJsonArray &QJsonArray::operator+=(const QJsonValue &v)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#operator+=

    Parameters
    ----------

    v : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.
    """
    #  QJsonArray &QJsonArray::operator+=(const QJsonValue &v)
    self.uglySide.call(
        'ritual_ZN10QJsonArraypLERK10QJsonValue', self._valueOf(v),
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

  @overload(QJsonValue)
  def __lshift__(self, v: QJsonValue) -> Optional[QJsonArray]:
    """
    Calls Qt's 'QJsonArray &QJsonArray::operator<<(const QJsonValue &v)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#operator<<

    Parameters
    ----------

    v : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.

    Returns
    -------

    Optional[QJsonArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QJsonArray &QJsonArray::operator<<(const QJsonValue &v)
    address = self.uglySide.call(
        'ritual_ZN10QJsonArraylsERK10QJsonValue', self._valueOf(v),
    )
    return QJsonArray._cuteAt(address)

  @overload.fallback
  def __lshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QDebug)
  def __rlshift__(self, a0: QDebug) -> QDebug:
    """
    Calls Qt's 'QDebug operator<<(QDebug a0, const QJsonArray &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#operator<<

    Parameters
    ----------

    a0 : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug operator<<(QDebug a0, const QJsonArray &a1)
    address = Rituals.callFrom(
        'QtCore', 'ritual_Zls6QDebugRK10QJsonArray',
        CuteMixin._valueOf(a0), CuteMixin._valueOf(self),
    )
    from . import QDebug
    return QDebug._cuteOwning(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __eq__(self, rhs: QJsonArray) -> bool:
    """
    Calls Qt's 'bool operator==(const QJsonArray &lhs, const QJsonArray
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#operator==

    Parameters
    ----------

    rhs : QJsonArray
      Passed on as a value: Qt reads the C++ QJsonArray, which stays Python's
      own.
    """
    #  bool operator==(const QJsonArray &lhs, const QJsonArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK10QJsonArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QJsonValue)
  def __eq__(self, rhs: QJsonValue) -> bool:
    """
    Calls Qt's 'bool operator==(const QJsonArray &lhs, const QJsonValue
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#operator==

    Parameters
    ----------

    rhs : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.
    """
    #  bool operator==(const QJsonArray &lhs, const QJsonValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK10QJsonArrayRK10QJsonValue',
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
  def __ne__(self, rhs: QJsonArray) -> bool:
    """
    Calls Qt's 'bool operator!=(const QJsonArray &lhs, const QJsonArray
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#operator!=

    Parameters
    ----------

    rhs : QJsonArray
      Passed on as a value: Qt reads the C++ QJsonArray, which stays Python's
      own.
    """
    #  bool operator!=(const QJsonArray &lhs, const QJsonArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK10QJsonArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QJsonValue)
  def __ne__(self, rhs: QJsonValue) -> bool:
    """
    Calls Qt's 'bool operator!=(const QJsonArray &lhs, const QJsonValue
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#operator!=

    Parameters
    ----------

    rhs : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.
    """
    #  bool operator!=(const QJsonArray &lhs, const QJsonValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK10QJsonArrayRK10QJsonValue',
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
    Notes what was given, for Qt's 'QJsonArray::QJsonArray()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#QJsonArray
    """
    #  QJsonArray::QJsonArray()
    self._noteCreation(QJsonArray, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QJsonArrayC1Ev',
    ))

  @overload(list)
  @overload(tuple)
  def __init__(self, args: Union[list, tuple]) -> None:
    """
    Does what Qt's 'QJsonArray::QJsonArray(std::initializer_list<QJsonValue>
    args)' does, 'QJsonArray([1, "a", None, [2.5]])': a new QJsonArray with
    each value put in at the end, at once. Written by hand on 2026-12-22.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#QJsonArray-1

    Parameters
    ----------

    args : Union[list, tuple]
      The values: what C++ makes a QJsonValue of by itself, None for null,
      and dicts, lists and tuples of such values.

    Raises
    ------

    TypeException
      One of them is no such value.
    """
    from . import QJsonValue
    values = [ContainerPart._valueFor(QJsonValue, 'args', one)
              for one in args]
    #  QJsonArray::QJsonArray(), and what Qt's own constructor of a list does
    self._noteCreation(QJsonArray, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QJsonArrayC1Ev',
    ))
    for one in values:
      QJsonArray.append(self, one)

  @overload(THIS)
  def __init__(self, other: QJsonArray) -> None:
    """
    Calls Qt's 'QJsonArray::QJsonArray(const QJsonArray &other)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#QJsonArray

    Parameters
    ----------

    other : QJsonArray
      Passed on as a value: Qt reads the C++ QJsonArray, which stays Python's
      own.
    """
    #  QJsonArray::QJsonArray(const QJsonArray &other)
    self._noteCreation(QJsonArray, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QJsonArrayC1ERKS_', self._valueOf(other),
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

  @overload(QJsonValue)
  def prepend(self, value: QJsonValue) -> None:
    """
    Calls Qt's 'void QJsonArray::prepend(const QJsonValue &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#prepend

    Parameters
    ----------

    value : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.
    """
    #  void QJsonArray::prepend(const QJsonValue &value)
    self.uglySide.call(
        'ritual_ZN10QJsonArray7prependERK10QJsonValue', self._valueOf(value),
    )

  @overload(QJsonValue)
  def append(self, value: QJsonValue) -> None:
    """
    Calls Qt's 'void QJsonArray::append(const QJsonValue &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#append

    Parameters
    ----------

    value : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.
    """
    #  void QJsonArray::append(const QJsonValue &value)
    self.uglySide.call(
        'ritual_ZN10QJsonArray6appendERK10QJsonValue', self._valueOf(value),
    )

  @overload(int)
  def removeAt(self, i: int) -> None:
    """
    Calls Qt's 'void QJsonArray::removeAt(qsizetype i)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#removeAt

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  void QJsonArray::removeAt(qsizetype i)
    self.uglySide.call('ritual_ZN10QJsonArray8removeAtEx', i)

  @overload(int)
  def takeAt(self, i: int) -> QJsonValue:
    """
    Calls Qt's 'QJsonValue QJsonArray::takeAt(qsizetype i)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#takeAt

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  QJsonValue QJsonArray::takeAt(qsizetype i)
    address = self.uglySide.call('ritual_ZN10QJsonArray6takeAtEx', i)
    from . import QJsonValue
    return QJsonValue._cuteOwning(address)

  def removeFirst(self) -> None:
    """
    Calls Qt's 'void QJsonArray::removeFirst()'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#removeFirst
    """
    #  void QJsonArray::removeFirst()
    self.uglySide.call('ritual_ZN10QJsonArray11removeFirstEv')

  def removeLast(self) -> None:
    """
    Calls Qt's 'void QJsonArray::removeLast()'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#removeLast
    """
    #  void QJsonArray::removeLast()
    self.uglySide.call('ritual_ZN10QJsonArray10removeLastEv')

  @overload(int, QJsonValue)
  def insert(self, i: int, value: QJsonValue) -> None:
    """
    Calls Qt's 'void QJsonArray::insert(qsizetype i, const QJsonValue
    &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#insert

    Parameters
    ----------

    i : int
      Passed on as it is.

    value : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.

    Raises
    ------

    IndexError
      There is no such place, where C++ writes without a look: the end is the
      last one.
    """
    #  void QJsonArray::insert(qsizetype i, const QJsonValue &value)
    if not 0 <= i <= self.size():
      infoSpec = """This 'QJsonArray' holds %d and has no place %d to put a
      value in."""
      raise IndexError(' '.join((infoSpec % (self.size(), i)).split()))
    self.uglySide.call(
        'ritual_ZN10QJsonArray6insertExRK10QJsonValue',
        i, self._valueOf(value),
    )

  @overload(iterator, QJsonValue)
  def insert(self, before: iterator, value: QJsonValue) -> iterator:
    """
    Calls Qt's 'iterator QJsonArray::insert(iterator before, const QJsonValue
    &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#insert

    Parameters
    ----------

    before : iterator
      Passed on as a value: Qt reads the C++ QJsonArray::iterator, which
      stays Python's own.

    value : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.

    Returns
    -------

    iterator
      A new cute QJsonArray::iterator around the copy Qt gave back. Python
      owns it.

    Raises
    ------

    ValueError
      'before' stands in another QJsonArray, or in none.

    IndexError
      The QJsonArray has no place where 'before' stands: past its end, or
      before the first, where C++ would write without a look.
    """
    #  iterator QJsonArray::insert(iterator before, const QJsonValue &value)
    before._placeIn(self, 1)
    address = self.uglySide.call(
        'ritual_ZN10QJsonArray6insertENS_8iteratorERK10QJsonValue',
        before._getBareSide().getAddress(), self._valueOf(value),
    )
    return QJsonArray.iterator._cuteIn(address, self)

  @overload(int, QJsonValue)
  def replace(self, i: int, value: QJsonValue) -> None:
    """
    Calls Qt's 'void QJsonArray::replace(qsizetype i, const QJsonValue
    &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#replace

    Parameters
    ----------

    i : int
      Passed on as it is.

    value : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.

    Raises
    ------

    IndexError
      There is no such place, where C++ writes without a look.
    """
    #  void QJsonArray::replace(qsizetype i, const QJsonValue &value)
    i = self._placeAt(i, self.size())
    self.uglySide.call(
        'ritual_ZN10QJsonArray7replaceExRK10QJsonValue',
        i, self._valueOf(value),
    )

  @overload(THIS)
  def swap(self, other: QJsonArray) -> None:
    """
    Calls Qt's 'void QJsonArray::swap(QJsonArray &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#swap

    Parameters
    ----------

    other : QJsonArray
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QJsonArray::swap(QJsonArray &other)
    self.uglySide.call(
        'ritual_ZN10QJsonArray4swapERS_', self._valueOf(other),
    )

  def begin(self) -> iterator:
    """
    Calls Qt's 'iterator QJsonArray::begin()'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#begin

    Returns
    -------

    iterator
      A new cute QJsonArray::iterator around the copy Qt gave back. Python
      owns it.
    """
    #  iterator QJsonArray::begin()
    address = self.uglySide.call('ritual_ZN10QJsonArray5beginEv')
    return QJsonArray.iterator._cuteIn(address, self)

  def end(self) -> iterator:
    """
    Calls Qt's 'iterator QJsonArray::end()'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#end

    Returns
    -------

    iterator
      A new cute QJsonArray::iterator around the copy Qt gave back. Python
      owns it.
    """
    #  iterator QJsonArray::end()
    address = self.uglySide.call('ritual_ZN10QJsonArray3endEv')
    return QJsonArray.iterator._cuteIn(address, self)

  @overload(iterator)
  def erase(self, it: iterator) -> iterator:
    """
    Calls Qt's 'iterator QJsonArray::erase(iterator it)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#erase

    Parameters
    ----------

    it : iterator
      Passed on as a value: Qt reads the C++ QJsonArray::iterator, which
      stays Python's own.

    Returns
    -------

    iterator
      A new cute QJsonArray::iterator around the copy Qt gave back. Python
      owns it.

    Raises
    ------

    ValueError
      'it' stands in another QJsonArray, or in none.

    IndexError
      The QJsonArray holds no value where 'it' stands: at its end, past it,
      or before the first, where C++ would read and write without a look.
    """
    #  iterator QJsonArray::erase(iterator it)
    it._placeIn(self)
    address = self.uglySide.call(
        'ritual_ZN10QJsonArray5eraseENS_8iteratorE',
        it._getBareSide().getAddress(),
    )
    return QJsonArray.iterator._cuteIn(address, self)

  @overload(QJsonValue)
  def push_back(self, t: QJsonValue) -> None:
    """
    Calls Qt's 'void QJsonArray::push_back(const QJsonValue &t)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#push_back

    Parameters
    ----------

    t : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.
    """
    #  void QJsonArray::push_back(const QJsonValue &t)
    self.uglySide.call(
        'ritual_ZN10QJsonArray9push_backERK10QJsonValue', self._valueOf(t),
    )

  @overload(QJsonValue)
  def push_front(self, t: QJsonValue) -> None:
    """
    Calls Qt's 'void QJsonArray::push_front(const QJsonValue &t)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#push_front

    Parameters
    ----------

    t : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.
    """
    #  void QJsonArray::push_front(const QJsonValue &t)
    self.uglySide.call(
        'ritual_ZN10QJsonArray10push_frontERK10QJsonValue', self._valueOf(t),
    )

  def pop_front(self) -> None:
    """
    Calls Qt's 'void QJsonArray::pop_front()'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#pop_front
    """
    #  void QJsonArray::pop_front()
    self.uglySide.call('ritual_ZN10QJsonArray9pop_frontEv')

  def pop_back(self) -> None:
    """
    Calls Qt's 'void QJsonArray::pop_back()'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonarray.html#pop_back
    """
    #  void QJsonArray::pop_back()
    self.uglySide.call('ritual_ZN10QJsonArray8pop_backEv')
