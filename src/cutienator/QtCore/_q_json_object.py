"""
QJsonObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qjsonobject.h, Qt 6.12.0. Changes made here are lost,
#  save '__iter__', 'asKeyValueRange', 'constKeyValueBegin',
#  'constKeyValueEnd', 'keyValueBegin', 'keyValueEnd' (on 2026-12-05),
#  'insertAt', '_checkInsertPlace', 'atImpl', 'constFindImpl',
#  'containsImpl', 'findImpl', 'insertImpl', 'removeImpl', 'takeImpl',
#  'valueImpl', '_cuteHolding', written by hand on 2026-12-06 and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QHash, QMap, QStringList, Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Iterator, Never, Optional

  from . import QCborContainerPrivate, QDebug, QJsonValue, QJsonValueConstRef
  from . import QJsonValueRef, QLatin1String, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCborContainerPrivate = WAIT['QCborContainerPrivate']
  QDebug = WAIT['QDebug']
  QJsonValue = WAIT['QJsonValue']
  QJsonValueConstRef = WAIT['QJsonValueConstRef']
  QLatin1String = WAIT['QLatin1String']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QJsonObject(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QJsonObject: a plain Python object standing in front
  of one C++ QJsonObject.

  C++ hands a QJsonObject around as a copy, so every C++ QJsonObject behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QJsonObject that has a ritual and that Python can
  call so far, 35 names in all: 'swap', 'fromVariantMap', 'toVariantMap',
  'fromVariantHash', 'toVariantHash', 'keys', 'size', 'count', 'length',
  'isEmpty', 'value', '__getitem__', 'remove', 'take', 'contains', 'begin',
  'cbegin', 'constBegin', 'end', 'cend', 'constEnd', 'erase', 'find',
  'constFind', 'insert', 'empty', '__eq__', '__ne__', '__rlshift__',
  'detach', 'keyAt', 'valueAt', 'setValueAt', 'removeAt', 'insertAt'. It can
  be made from Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QJsonObject::QJsonObject(std::initializer_list<std::pair<QString,
    QJsonValue>> args)': takes a type Python has no way to hand over yet.
  - Qt's 'QJsonObject::~QJsonObject()': the destructor: Python removes its
    C++ QJsonObject by it, and has no other use for it.
  - Qt's 'QJsonObject &QJsonObject::operator=(const QJsonObject &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QJsonObject::QJsonObject(QJsonObject &&other)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QJsonObject &QJsonObject::operator=(QJsonObject &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QJsonValueRef QJsonObject::operator[](const QString &key)': takes
    in Python what 'QJsonValue QJsonObject::operator[](const QString &key)
    const' takes.
  - Qt's 'QJsonValue QJsonObject::value(QStringView key) const': takes in
    Python what 'QJsonValue QJsonObject::value(const QString &key) const'
    takes.
  - Qt's 'QJsonValue QJsonObject::operator[](QStringView key) const': takes
    in Python what 'QJsonValue QJsonObject::operator[](const QString &key)
    const' takes.
  - Qt's 'QJsonValueRef QJsonObject::operator[](QStringView key)': takes in
    Python what 'QJsonValue QJsonObject::operator[](const QString &key)
    const' takes.
  - Qt's 'QJsonValueRef QJsonObject::operator[](QLatin1StringView key)':
    takes in Python what 'QJsonValue
    QJsonObject::operator[](QLatin1StringView key) const' takes.
  - Qt's 'void QJsonObject::remove(QStringView key)': takes in Python what
    'void QJsonObject::remove(const QString &key)' takes.
  - Qt's 'QJsonValue QJsonObject::take(QStringView key)': takes in Python
    what 'QJsonValue QJsonObject::take(const QString &key)' takes.
  - Qt's 'bool QJsonObject::contains(QStringView key) const': takes in Python
    what 'bool QJsonObject::contains(const QString &key) const' takes.
  - Qt's 'const_iterator QJsonObject::begin() const': takes in Python what
    'iterator QJsonObject::begin()' takes.
  - Qt's 'const_iterator QJsonObject::end() const': takes in Python what
    'iterator QJsonObject::end()' takes.
  - Qt's 'key_value_iterator QJsonObject::keyValueBegin()': gives an iterator
    of C++, 'QJsonObject::key_value_iterator', which has no cute class:
    Python goes through the keys with a for loop over x and reads each value
    with x.value(key).
  - Qt's 'key_value_iterator QJsonObject::keyValueEnd()': gives an iterator
    of C++, 'QJsonObject::key_value_iterator', which has no cute class:
    Python goes through the keys with a for loop over x and reads each value
    with x.value(key).
  - Qt's 'const_key_value_iterator QJsonObject::keyValueBegin() const': gives
    an iterator of C++, 'QJsonObject::const_key_value_iterator', which has no
    cute class: Python goes through the keys with a for loop over x and reads
    each value with x.value(key).
  - Qt's 'const_key_value_iterator QJsonObject::constKeyValueBegin() const':
    gives an iterator of C++, 'QJsonObject::const_key_value_iterator', which
    has no cute class: Python goes through the keys with a for loop over x
    and reads each value with x.value(key).
  - Qt's 'const_key_value_iterator QJsonObject::keyValueEnd() const': gives
    an iterator of C++, 'QJsonObject::const_key_value_iterator', which has no
    cute class: Python goes through the keys with a for loop over x and reads
    each value with x.value(key).
  - Qt's 'const_key_value_iterator QJsonObject::constKeyValueEnd() const':
    gives an iterator of C++, 'QJsonObject::const_key_value_iterator', which
    has no cute class: Python goes through the keys with a for loop over x
    and reads each value with x.value(key).
  - Qt's 'QtPrivate::QKeyValueRange<QJsonObject &>
    QJsonObject::asKeyValueRange()': gives a range of C++,
    'QtPrivate::QKeyValueRange<QJsonObject &>', which has no cute class:
    Python goes through the keys with a for loop over x and reads each value
    with x.value(key).
  - Qt's 'QtPrivate::QKeyValueRange<const QJsonObject &>
    QJsonObject::asKeyValueRange() const': gives a range of C++,
    'QtPrivate::QKeyValueRange<const QJsonObject &>', which has no cute
    class: Python goes through the keys with a for loop over x and reads each
    value with x.value(key).
  - Qt's 'const_iterator QJsonObject::find(const QString &key) const': takes
    in Python what 'iterator QJsonObject::find(const QString &key)' takes.
  - Qt's 'iterator QJsonObject::find(QStringView key)': takes in Python what
    'iterator QJsonObject::find(const QString &key)' takes.
  - Qt's 'const_iterator QJsonObject::find(QStringView key) const': takes in
    Python what 'iterator QJsonObject::find(const QString &key)' takes.
  - Qt's 'const_iterator QJsonObject::find(QLatin1StringView key) const':
    takes in Python what 'iterator QJsonObject::find(QLatin1StringView key)'
    takes.
  - Qt's 'const_iterator QJsonObject::constFind(QStringView key) const':
    takes in Python what 'const_iterator QJsonObject::constFind(const QString
    &key) const' takes.
  - Qt's 'iterator QJsonObject::insert(QStringView key, const QJsonValue
    &value)': takes in Python what 'iterator QJsonObject::insert(const
    QString &key, const QJsonValue &value)' takes.
  - Qt's 'bool operator==(const QJsonValue &lhs, const QJsonObject &rhs)':
    takes in Python what 'bool operator==(const QJsonObject &lhs, const
    QJsonValue &rhs)' takes.
  - Qt's 'bool operator!=(const QJsonValue &lhs, const QJsonObject &rhs)':
    takes in Python what 'bool operator!=(const QJsonObject &lhs, const
    QJsonValue &rhs)' takes.
  - Qt's 'bool operator==(const QJsonValueConstRef &lhs, const QJsonObject
    &rhs)': takes in Python what 'bool operator==(const QJsonObject &lhs,
    const QJsonValueConstRef &rhs)' takes.
  - Qt's 'bool operator!=(const QJsonValueConstRef &lhs, const QJsonObject
    &rhs)': takes in Python what 'bool operator!=(const QJsonObject &lhs,
    const QJsonValueConstRef &rhs)' takes.

  What has no ritual
  ------------------

  10 of the 93 functions Qt declares: 8 a template; 2 not a gap. Its
  template 'insertAt' has two rituals written by hand, one for each type
  of key Qt itself gives it. The 8 templates, those named '...Impl', are
  private and written in Qt's own source alone, where no ritual can call
  them: each is called by the ritual of the function of Qt that hands
  its key to it; see 'What to expect'.

  What to expect
  --------------

  - The C++ QJsonObject is created at the first use, not by
    'QJsonObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QJsonObject back gives a copy the ritual made for
    Python, in a new cute QJsonObject.
  - Each name of Qt's QJsonObject that has no cute function yet,
    'asKeyValueRange', 'constKeyValueBegin', 'constKeyValueEnd',
    'keyValueBegin', 'keyValueEnd', holds a function that raises
    'NotImplementedError', and its docstring says why.
  - Qt's template taking the type from the argument, 'insertAt', is written
    by hand: the type is that of the key given, a str or a QLatin1String,
    as C++ takes it, so 'insertAt(0, 'key', value, False)' is
    'insertAt<QStringView>(0, key, value, false)'.
  - Qt's templates that are the inner steps of its own functions, 'atImpl',
    'constFindImpl', 'containsImpl', 'findImpl', 'insertImpl', 'removeImpl',
    'takeImpl', 'valueImpl', are written by hand: the type is that of the
    key given, a str or a QLatin1String, as C++ takes it, so
    'valueImpl('key')' is 'valueImpl<QStringView>(key)'. Each is called by
    the function of Qt that does nothing but hand its key to it, as
    'value(QStringView key)'. 'atImpl' gives a QJsonValueRef, as Qt's
    'operator[]' on an object that may be changed. What they give that
    points into the object, an iterator or a QJsonValueRef, holds the
    object.
  """

  #  The classes Qt writes inside QJsonObject, each a class in here as in
  #  C++.

  class const_iterator(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QJsonObject::const_iterator: a plain Python object
    standing in front of one C++ QJsonObject::const_iterator.

    C++ hands a QJsonObject::const_iterator around as a copy, so every C++
    QJsonObject::const_iterator behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QJsonObject::const_iterator that has a ritual and
    that Python can call so far, 16 names in all: 'key', 'keyView', 'value',
    '__getitem__', '__add__', '__sub__', '__iadd__', '__isub__',
    'comparesEqual_helper', 'compareThreeWay_helper', '__eq__', '__ne__',
    '__lt__', '__gt__', '__le__', '__ge__'. It can be made from Python, in 3
    ways; see '__init__'. The data members of Qt's
    QJsonObject::const_iterator that Python can read are attributes, 1 in
    all: 'item'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QJsonObject::const_iterator::const_iterator(const iterator
      &other)': names 'QJsonObject::iterator', which stands beside this class
      inside 'QJsonObject' and cannot be named from here.
    - Qt's 'const_iterator &QJsonObject::const_iterator::operator=(const
      const_iterator &other)': assignment: Python binds a name and has no
      operator for it.
    - Qt's 'const QJsonValueConstRef QJsonObject::const_iterator::operator*()
      const': an operator Python has no name for.
    - Qt's 'const QJsonValueConstRef
      *QJsonObject::const_iterator::operator->() const': an operator Python
      has no name for.
    - Qt's 'const_iterator &QJsonObject::const_iterator::operator++()': an
      operator Python has no name for.
    - Qt's 'const_iterator QJsonObject::const_iterator::operator++(int a0)':
      an operator Python has no name for.
    - Qt's 'const_iterator &QJsonObject::const_iterator::operator--()': an
      operator Python has no name for.
    - Qt's 'const_iterator QJsonObject::const_iterator::operator--(int a0)':
      an operator Python has no name for.
    - Qt's 'QJsonObject::const_iterator::~const_iterator()': the destructor:
      Python removes its C++ QJsonObject::const_iterator by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QJsonObject::const_iterator is created at the first use, not by
      'QJsonObject::const_iterator(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QJsonObject::const_iterator back gives a copy the
      ritual made for Python, in a new cute QJsonObject::const_iterator.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QJsonObject = WAIT['QJsonObject']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(THIS, THIS)
    def comparesEqual_helper(
        lhs: QJsonObject.const_iterator,
        rhs: QJsonObject.const_iterator,
    ) -> bool:
      """
      Calls Qt's 'bool
      QJsonObject::const_iterator::comparesEqual_helper(const const_iterator
      &lhs, const const_iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-const_iterator.html

      Parameters
      ----------

      lhs : QJsonObject.const_iterator
        Passed on as a value: Qt reads the C++ QJsonObject::const_iterator,
        which stays Python's own.

      rhs : QJsonObject.const_iterator
        Passed on as a value: Qt reads the C++ QJsonObject::const_iterator,
        which stays Python's own.
      """
      #  bool QJsonObject::const_iterator::comparesEqual_helper(const
      #      const_iterator &lhs, const const_iterator &rhs)
      return Rituals.callFrom(
          'QtCore',
          'ritual_ZN11QJsonObject14const_iterator20comparesEqual_helperERKS'
          '0_S2_',
          CuteMixin._valueOf(lhs), CuteMixin._valueOf(rhs),
      )

    @staticmethod
    @overload(THIS, THIS)
    def compareThreeWay_helper(
        lhs: QJsonObject.const_iterator,
        rhs: QJsonObject.const_iterator,
    ) -> Qt.strong_ordering:
      """
      Calls Qt's 'Qt::strong_ordering
      QJsonObject::const_iterator::compareThreeWay_helper(const
      const_iterator &lhs, const const_iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-const_iterator.html

      Parameters
      ----------

      lhs : QJsonObject.const_iterator
        Passed on as a value: Qt reads the C++ QJsonObject::const_iterator,
        which stays Python's own.

      rhs : QJsonObject.const_iterator
        Passed on as a value: Qt reads the C++ QJsonObject::const_iterator,
        which stays Python's own.

      Returns
      -------

      Qt.strong_ordering
        A new cute Qt::strong_ordering around the copy Qt gave back. Python
        owns it.
      """
      #  Qt::strong_ordering
      #      QJsonObject::const_iterator::compareThreeWay_helper(const
      #      const_iterator &lhs, const const_iterator &rhs)
      address = Rituals.callFrom(
          'QtCore',
          'ritual_ZN11QJsonObject14const_iterator22compareThreeWay_helperER'
          'KS0_S2_',
          CuteMixin._valueOf(lhs), CuteMixin._valueOf(rhs),
      )
      return Qt.strong_ordering._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QJsonObject::const_iterator'

    #  Qt's '~QJsonObject::const_iterator()'. Naming it makes this a value
    #  class: Python owns every C++ QJsonObject::const_iterator behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QJsonObject14const_iteratorD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QJsonObject::const_iterator, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    item = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @item.GET
    def _getItem(self) -> QJsonValueConstRef:
      """
      Reads Qt's data member 'QJsonValueConstRef
      QJsonObject::const_iterator::item' in place: what it gives stands for
      the member itself, and a change made through it changes this
      QJsonObject::const_iterator. It keeps this object alive while it is
      held.
      """
      #  reads the data member QJsonValueConstRef
      #      QJsonObject::const_iterator::item
      address = self.uglySide.call(
          'ritual_get_11QJsonObject14const_iterator4item',
      )
      from . import QJsonValueConstRef
      return QJsonValueConstRef._cuteInside(address, self)

    def key(self) -> str:
      """
      Calls Qt's 'QString QJsonObject::const_iterator::key() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-const_iterator.html#key

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QJsonObject::const_iterator::key() const
      return self.uglySide.call(
          'ritual_ZNK11QJsonObject14const_iterator3keyEv',
      )

    def keyView(self) -> str:
      """
      Calls Qt's 'QAnyStringView QJsonObject::const_iterator::keyView()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-const_iterator.html#keyView

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QAnyStringView QJsonObject::const_iterator::keyView() const
      return self.uglySide.call(
          'ritual_ZNK11QJsonObject14const_iterator7keyViewEv',
      )

    def value(self) -> QJsonValueConstRef:
      """
      Calls Qt's 'QJsonValueConstRef QJsonObject::const_iterator::value()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-const_iterator.html#value

      Returns
      -------

      QJsonValueConstRef
        A new cute QJsonValueConstRef around the copy Qt gave back. Python
        owns it.
      """
      #  QJsonValueConstRef QJsonObject::const_iterator::value() const
      address = self.uglySide.call(
          'ritual_ZNK11QJsonObject14const_iterator5valueEv',
      )
      from . import QJsonValueConstRef
      return QJsonValueConstRef._cuteOwning(address)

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
      Gives a new QJsonObject::const_iterator made by Qt's copy constructor:
      a C++ QJsonObject::const_iterator of its own, which Python owns,
      holding what this one holds.
      """
      return QJsonObject.const_iterator(self)

    def __deepcopy__(self, memo: dict) -> const_iterator:
      """As '__copy__': C++ copies a QJsonObject::const_iterator whole."""
      return QJsonObject.const_iterator(self)

    @overload(int)
    def __getitem__(self, j: int) -> QJsonValueConstRef:
      """
      Calls Qt's 'QJsonValueConstRef
      QJsonObject::const_iterator::operator[](qsizetype j) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-const_iterator.html#operator[]

      Parameters
      ----------

      j : int
        Passed on as it is.

      Returns
      -------

      QJsonValueConstRef
        A new cute QJsonValueConstRef around the copy Qt gave back. Python
        owns it.
      """
      #  QJsonValueConstRef QJsonObject::const_iterator::operator[](qsizetype
      #      j) const
      address = self.uglySide.call(
          'ritual_ZNK11QJsonObject14const_iteratorixEx', j,
      )
      from . import QJsonValueConstRef
      return QJsonValueConstRef._cuteOwning(address)

    @overload(int)
    def __add__(self, j: int) -> QJsonObject.const_iterator:
      """
      Calls Qt's 'const_iterator
      QJsonObject::const_iterator::operator+(qsizetype j) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-const_iterator.html#operator+

      Parameters
      ----------

      j : int
        Passed on as it is.

      Returns
      -------

      QJsonObject.const_iterator
        A new cute QJsonObject::const_iterator around the copy Qt gave back.
        Python owns it.
      """
      #  const_iterator QJsonObject::const_iterator::operator+(qsizetype j)
      #      const
      address = self.uglySide.call(
          'ritual_ZNK11QJsonObject14const_iteratorplEx', j,
      )
      return QJsonObject.const_iterator._cuteOwning(address)

    @overload.fallback
    def __add__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __sub__(self, j: int) -> QJsonObject.const_iterator:
      """
      Calls Qt's 'const_iterator
      QJsonObject::const_iterator::operator-(qsizetype j) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-const_iterator.html#operator-

      Parameters
      ----------

      j : int
        Passed on as it is.

      Returns
      -------

      QJsonObject.const_iterator
        A new cute QJsonObject::const_iterator around the copy Qt gave back.
        Python owns it.
      """
      #  const_iterator QJsonObject::const_iterator::operator-(qsizetype j)
      #      const
      address = self.uglySide.call(
          'ritual_ZNK11QJsonObject14const_iteratormiEx', j,
      )
      return QJsonObject.const_iterator._cuteOwning(address)

    @overload(THIS)
    def __sub__(self, j: QJsonObject.const_iterator) -> int:
      """
      Calls Qt's 'qsizetype
      QJsonObject::const_iterator::operator-(const_iterator j) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-const_iterator.html#operator-

      Parameters
      ----------

      j : QJsonObject.const_iterator
        Passed on as a value: Qt reads the C++ QJsonObject::const_iterator,
        which stays Python's own.
      """
      #  qsizetype QJsonObject::const_iterator::operator-(const_iterator j)
      #      const
      return self.uglySide.call(
          'ritual_ZNK11QJsonObject14const_iteratormiES0_', self._valueOf(j),
      )

    @overload.fallback
    def __sub__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __iadd__(self, j: int) -> QJsonObject.const_iterator:
      """
      Calls Qt's 'const_iterator
      &QJsonObject::const_iterator::operator+=(qsizetype j)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-const_iterator.html#operator+=

      Parameters
      ----------

      j : int
        Passed on as it is.
      """
      #  const_iterator &QJsonObject::const_iterator::operator+=(qsizetype j)
      self.uglySide.call('ritual_ZN11QJsonObject14const_iteratorpLEx', j)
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
    def __isub__(self, j: int) -> QJsonObject.const_iterator:
      """
      Calls Qt's 'const_iterator
      &QJsonObject::const_iterator::operator-=(qsizetype j)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-const_iterator.html#operator-=

      Parameters
      ----------

      j : int
        Passed on as it is.
      """
      #  const_iterator &QJsonObject::const_iterator::operator-=(qsizetype j)
      self.uglySide.call('ritual_ZN11QJsonObject14const_iteratormIEx', j)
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
    def __eq__(self, rhs: QJsonObject.const_iterator) -> bool:
      """
      Calls Qt's 'bool operator==(const const_iterator &lhs, const
      const_iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-const_iterator.html#operator==

      Parameters
      ----------

      rhs : QJsonObject.const_iterator
        Passed on as a value: Qt reads the C++ QJsonObject::const_iterator,
        which stays Python's own.
      """
      #  bool operator==(const const_iterator &lhs, const const_iterator
      #      &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZeqRKN11QJsonObject14const_iteratorES2_',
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
    def __ne__(self, rhs: QJsonObject.const_iterator) -> bool:
      """
      Calls Qt's 'bool operator!=(const const_iterator &lhs, const
      const_iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-const_iterator.html#operator!=

      Parameters
      ----------

      rhs : QJsonObject.const_iterator
        Passed on as a value: Qt reads the C++ QJsonObject::const_iterator,
        which stays Python's own.
      """
      #  bool operator!=(const const_iterator &lhs, const const_iterator
      #      &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZneRKN11QJsonObject14const_iteratorES2_',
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
    def __lt__(self, rhs: QJsonObject.const_iterator) -> bool:
      """
      Calls Qt's 'bool operator<(const const_iterator &lhs, const
      const_iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-const_iterator.html#operator<

      Parameters
      ----------

      rhs : QJsonObject.const_iterator
        Passed on as a value: Qt reads the C++ QJsonObject::const_iterator,
        which stays Python's own.
      """
      #  bool operator<(const const_iterator &lhs, const const_iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZltRKN11QJsonObject14const_iteratorES2_',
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
    def __gt__(self, rhs: QJsonObject.const_iterator) -> bool:
      """
      Calls Qt's 'bool operator>(const const_iterator &lhs, const
      const_iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-const_iterator.html#operator>

      Parameters
      ----------

      rhs : QJsonObject.const_iterator
        Passed on as a value: Qt reads the C++ QJsonObject::const_iterator,
        which stays Python's own.
      """
      #  bool operator>(const const_iterator &lhs, const const_iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZgtRKN11QJsonObject14const_iteratorES2_',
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
    def __le__(self, rhs: QJsonObject.const_iterator) -> bool:
      """
      Calls Qt's 'bool operator<=(const const_iterator &lhs, const
      const_iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-const_iterator.html#operator<=

      Parameters
      ----------

      rhs : QJsonObject.const_iterator
        Passed on as a value: Qt reads the C++ QJsonObject::const_iterator,
        which stays Python's own.
      """
      #  bool operator<=(const const_iterator &lhs, const const_iterator
      #      &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZleRKN11QJsonObject14const_iteratorES2_',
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
    def __ge__(self, rhs: QJsonObject.const_iterator) -> bool:
      """
      Calls Qt's 'bool operator>=(const const_iterator &lhs, const
      const_iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-const_iterator.html#operator>=

      Parameters
      ----------

      rhs : QJsonObject.const_iterator
        Passed on as a value: Qt reads the C++ QJsonObject::const_iterator,
        which stays Python's own.
      """
      #  bool operator>=(const const_iterator &lhs, const const_iterator
      #      &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZgeRKN11QJsonObject14const_iteratorES2_',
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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QJsonObject::const_iterator::const_iterator()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-const_iterator.html#const_iterator
      """
      #  QJsonObject::const_iterator::const_iterator()
      self._noteCreation(
          QJsonObject.const_iterator, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN11QJsonObject14const_iteratorC1Ev',
          ))

    @overload(QJsonObject, int)
    @overload(NoneType, int)
    def __init__(self, obj: Optional[QJsonObject], index: int) -> None:
      """
      Notes what was given, for Qt's
      'QJsonObject::const_iterator::const_iterator(const QJsonObject *obj,
      qsizetype index)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-const_iterator.html#const_iterator

      Parameters
      ----------

      obj : Optional[QJsonObject]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      index : int
        Passed on as it is.
      """
      #  QJsonObject::const_iterator::const_iterator(const QJsonObject *obj,
      #      qsizetype index)
      self._noteCreation(
          QJsonObject.const_iterator, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN11QJsonObject14const_iteratorC1EPKS_x',
              self._addressOf(obj), index,
          ))

    @overload(THIS)
    def __init__(self, other: QJsonObject.const_iterator) -> None:
      """
      Notes what was given, for Qt's
      'QJsonObject::const_iterator::const_iterator(const const_iterator
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-const_iterator.html#const_iterator

      Parameters
      ----------

      other : QJsonObject.const_iterator
        Passed on as a value: Qt reads the C++ QJsonObject::const_iterator,
        which stays Python's own.
      """
      #  QJsonObject::const_iterator::const_iterator(const const_iterator
      #      &other)
      self._noteCreation(
          QJsonObject.const_iterator, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN11QJsonObject14const_iteratorC1ERKS0_',
              self._valueOf(other),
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

  class iterator(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QJsonObject::iterator: a plain Python object
    standing in front of one C++ QJsonObject::iterator.

    C++ hands a QJsonObject::iterator around as a copy, so every C++
    QJsonObject::iterator behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QJsonObject::iterator that has a ritual and that
    Python can call so far, 16 names in all: 'key', 'keyView', 'value',
    '__getitem__', '__add__', '__sub__', '__iadd__', '__isub__',
    'comparesEqual_helper', 'compareThreeWay_helper', '__eq__', '__ne__',
    '__lt__', '__gt__', '__le__', '__ge__'. It can be made from Python, in 3
    ways; see '__init__'. The data members of Qt's QJsonObject::iterator that
    Python can read are attributes, 1 in all: 'item'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'iterator &QJsonObject::iterator::operator=(const iterator
      &other)': assignment: Python binds a name and has no operator for it.
    - Qt's 'QJsonValueRef QJsonObject::iterator::operator*() const': an
      operator Python has no name for.
    - Qt's 'const QJsonValueConstRef *QJsonObject::iterator::operator->()
      const': an operator Python has no name for.
    - Qt's 'QJsonValueRef *QJsonObject::iterator::operator->()': an operator
      Python has no name for.
    - Qt's 'iterator &QJsonObject::iterator::operator++()': an operator
      Python has no name for.
    - Qt's 'iterator QJsonObject::iterator::operator++(int a0)': an operator
      Python has no name for.
    - Qt's 'iterator &QJsonObject::iterator::operator--()': an operator
      Python has no name for.
    - Qt's 'iterator QJsonObject::iterator::operator--(int a0)': an operator
      Python has no name for.
    - Qt's 'bool QJsonObject::iterator::comparesEqual_helper(const iterator
      &lhs, const const_iterator &rhs)': names 'QJsonObject::const_iterator',
      which stands beside this class inside 'QJsonObject' and cannot be named
      from here.
    - Qt's 'Qt::strong_ordering
      QJsonObject::iterator::compareThreeWay_helper(const iterator &lhs,
      const const_iterator &rhs)': names 'QJsonObject::const_iterator', which
      stands beside this class inside 'QJsonObject' and cannot be named from
      here.
    - Qt's 'bool operator==(const iterator &lhs, const const_iterator &rhs)':
      names 'QJsonObject::const_iterator', which stands beside this class
      inside 'QJsonObject' and cannot be named from here.
    - Qt's 'bool operator!=(const iterator &lhs, const const_iterator &rhs)':
      names 'QJsonObject::const_iterator', which stands beside this class
      inside 'QJsonObject' and cannot be named from here.
    - Qt's 'bool operator<(const iterator &lhs, const const_iterator &rhs)':
      names 'QJsonObject::const_iterator', which stands beside this class
      inside 'QJsonObject' and cannot be named from here.
    - Qt's 'bool operator>(const iterator &lhs, const const_iterator &rhs)':
      names 'QJsonObject::const_iterator', which stands beside this class
      inside 'QJsonObject' and cannot be named from here.
    - Qt's 'bool operator<=(const iterator &lhs, const const_iterator &rhs)':
      names 'QJsonObject::const_iterator', which stands beside this class
      inside 'QJsonObject' and cannot be named from here.
    - Qt's 'bool operator>=(const iterator &lhs, const const_iterator &rhs)':
      names 'QJsonObject::const_iterator', which stands beside this class
      inside 'QJsonObject' and cannot be named from here.
    - Qt's 'bool operator==(const const_iterator &lhs, const iterator &rhs)':
      names 'QJsonObject::const_iterator', which stands beside this class
      inside 'QJsonObject' and cannot be named from here.
    - Qt's 'bool operator!=(const const_iterator &lhs, const iterator &rhs)':
      names 'QJsonObject::const_iterator', which stands beside this class
      inside 'QJsonObject' and cannot be named from here.
    - Qt's 'bool operator<(const const_iterator &lhs, const iterator &rhs)':
      names 'QJsonObject::const_iterator', which stands beside this class
      inside 'QJsonObject' and cannot be named from here.
    - Qt's 'bool operator>(const const_iterator &lhs, const iterator &rhs)':
      names 'QJsonObject::const_iterator', which stands beside this class
      inside 'QJsonObject' and cannot be named from here.
    - Qt's 'bool operator<=(const const_iterator &lhs, const iterator &rhs)':
      names 'QJsonObject::const_iterator', which stands beside this class
      inside 'QJsonObject' and cannot be named from here.
    - Qt's 'bool operator>=(const const_iterator &lhs, const iterator &rhs)':
      names 'QJsonObject::const_iterator', which stands beside this class
      inside 'QJsonObject' and cannot be named from here.
    - Qt's 'QJsonObject::iterator::~iterator()': the destructor: Python
      removes its C++ QJsonObject::iterator by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QJsonObject::iterator is created at the first use, not by
      'QJsonObject::iterator(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QJsonObject::iterator back gives a copy the ritual
      made for Python, in a new cute QJsonObject::iterator.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QJsonObject = WAIT['QJsonObject']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(THIS, THIS)
    def comparesEqual_helper(
        lhs: QJsonObject.iterator,
        rhs: QJsonObject.iterator,
    ) -> bool:
      """
      Calls Qt's 'bool QJsonObject::iterator::comparesEqual_helper(const
      iterator &lhs, const iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-iterator.html#comparesEqual_helper

      Parameters
      ----------

      lhs : QJsonObject.iterator
        Passed on as a value: Qt reads the C++ QJsonObject::iterator, which
        stays Python's own.

      rhs : QJsonObject.iterator
        Passed on as a value: Qt reads the C++ QJsonObject::iterator, which
        stays Python's own.
      """
      #  bool QJsonObject::iterator::comparesEqual_helper(const iterator
      #      &lhs, const iterator &rhs)
      return Rituals.callFrom(
          'QtCore',
          'ritual_ZN11QJsonObject8iterator20comparesEqual_helperERKS0_S2_',
          CuteMixin._valueOf(lhs), CuteMixin._valueOf(rhs),
      )

    @staticmethod
    @overload(THIS, THIS)
    def compareThreeWay_helper(
        lhs: QJsonObject.iterator,
        rhs: QJsonObject.iterator,
    ) -> Qt.strong_ordering:
      """
      Calls Qt's 'Qt::strong_ordering
      QJsonObject::iterator::compareThreeWay_helper(const iterator &lhs,
      const iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-iterator.html#compareThreeWay_helper

      Parameters
      ----------

      lhs : QJsonObject.iterator
        Passed on as a value: Qt reads the C++ QJsonObject::iterator, which
        stays Python's own.

      rhs : QJsonObject.iterator
        Passed on as a value: Qt reads the C++ QJsonObject::iterator, which
        stays Python's own.

      Returns
      -------

      Qt.strong_ordering
        A new cute Qt::strong_ordering around the copy Qt gave back. Python
        owns it.
      """
      #  Qt::strong_ordering
      #      QJsonObject::iterator::compareThreeWay_helper(const iterator
      #      &lhs, const iterator &rhs)
      address = Rituals.callFrom(
          'QtCore',
          'ritual_ZN11QJsonObject8iterator22compareThreeWay_helperERKS0_S2_',
          CuteMixin._valueOf(lhs), CuteMixin._valueOf(rhs),
      )
      return Qt.strong_ordering._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QJsonObject::iterator'

    #  Qt's '~QJsonObject::iterator()'. Naming it makes this a value class:
    #  Python owns every C++ QJsonObject::iterator behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QJsonObject8iteratorD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QJsonObject::iterator, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    item = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @item.GET
    def _getItem(self) -> QJsonValueRef:
      """
      Reads Qt's data member 'QJsonValueRef QJsonObject::iterator::item' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QJsonObject::iterator. It keeps this object
      alive while it is held.
      """
      #  reads the data member QJsonValueRef QJsonObject::iterator::item
      address = self.uglySide.call('ritual_get_11QJsonObject8iterator4item')
      from . import QJsonValueRef
      return QJsonValueRef._cuteInside(address, self)

    def key(self) -> str:
      """
      Calls Qt's 'QString QJsonObject::iterator::key() const'.

      Qt's own words: https://doc.qt.io/qt-6/qjsonobject-iterator.html#key

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QJsonObject::iterator::key() const
      return self.uglySide.call('ritual_ZNK11QJsonObject8iterator3keyEv')

    def keyView(self) -> str:
      """
      Calls Qt's 'QAnyStringView QJsonObject::iterator::keyView() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-iterator.html#keyView

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QAnyStringView QJsonObject::iterator::keyView() const
      return self.uglySide.call('ritual_ZNK11QJsonObject8iterator7keyViewEv')

    def value(self) -> QJsonValueRef:
      """
      Calls Qt's 'QJsonValueRef QJsonObject::iterator::value() const'.

      Qt's own words: https://doc.qt.io/qt-6/qjsonobject-iterator.html#value

      Returns
      -------

      QJsonValueRef
        A new cute QJsonValueRef around the copy Qt gave back. Python owns
        it.
      """
      #  QJsonValueRef QJsonObject::iterator::value() const
      address = self.uglySide.call(
          'ritual_ZNK11QJsonObject8iterator5valueEv',
      )
      from . import QJsonValueRef
      return QJsonValueRef._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @item.SET
    def _setItem(self, value: QJsonValueRef) -> None:
      """
      Writes Qt's data member 'QJsonValueRef QJsonObject::iterator::item'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QJsonValueRef
      if not isinstance(value, QJsonValueRef):
        raise TypeException('item', value, QJsonValueRef)
      #  writes the data member QJsonValueRef QJsonObject::iterator::item
      self.uglySide.call(
          'ritual_set_11QJsonObject8iterator4item', self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> iterator:
      """
      Gives a new QJsonObject::iterator made by Qt's copy constructor: a C++
      QJsonObject::iterator of its own, which Python owns, holding what this
      one holds.
      """
      return QJsonObject.iterator(self)

    def __deepcopy__(self, memo: dict) -> iterator:
      """As '__copy__': C++ copies a QJsonObject::iterator whole."""
      return QJsonObject.iterator(self)

    @overload(int)
    def __getitem__(self, j: int) -> QJsonValueRef:
      """
      Calls Qt's 'QJsonValueRef QJsonObject::iterator::operator[](qsizetype
      j) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-iterator.html#operator[]

      Parameters
      ----------

      j : int
        Passed on as it is.

      Returns
      -------

      QJsonValueRef
        A new cute QJsonValueRef around the copy Qt gave back. Python owns
        it.
      """
      #  QJsonValueRef QJsonObject::iterator::operator[](qsizetype j) const
      address = self.uglySide.call('ritual_ZNK11QJsonObject8iteratorixEx', j)
      from . import QJsonValueRef
      return QJsonValueRef._cuteOwning(address)

    @overload(int)
    def __add__(self, j: int) -> QJsonObject.iterator:
      """
      Calls Qt's 'iterator QJsonObject::iterator::operator+(qsizetype j)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-iterator.html#operator+

      Parameters
      ----------

      j : int
        Passed on as it is.

      Returns
      -------

      QJsonObject.iterator
        A new cute QJsonObject::iterator around the copy Qt gave back. Python
        owns it.
      """
      #  iterator QJsonObject::iterator::operator+(qsizetype j) const
      address = self.uglySide.call('ritual_ZNK11QJsonObject8iteratorplEx', j)
      return QJsonObject.iterator._cuteOwning(address)

    @overload.fallback
    def __add__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __sub__(self, j: int) -> QJsonObject.iterator:
      """
      Calls Qt's 'iterator QJsonObject::iterator::operator-(qsizetype j)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-iterator.html#operator-

      Parameters
      ----------

      j : int
        Passed on as it is.

      Returns
      -------

      QJsonObject.iterator
        A new cute QJsonObject::iterator around the copy Qt gave back. Python
        owns it.
      """
      #  iterator QJsonObject::iterator::operator-(qsizetype j) const
      address = self.uglySide.call('ritual_ZNK11QJsonObject8iteratormiEx', j)
      return QJsonObject.iterator._cuteOwning(address)

    @overload(THIS)
    def __sub__(self, j: QJsonObject.iterator) -> int:
      """
      Calls Qt's 'qsizetype QJsonObject::iterator::operator-(iterator j)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-iterator.html#operator-

      Parameters
      ----------

      j : QJsonObject.iterator
        Passed on as a value: Qt reads the C++ QJsonObject::iterator, which
        stays Python's own.
      """
      #  qsizetype QJsonObject::iterator::operator-(iterator j) const
      return self.uglySide.call(
          'ritual_ZNK11QJsonObject8iteratormiES0_', self._valueOf(j),
      )

    @overload.fallback
    def __sub__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __iadd__(self, j: int) -> QJsonObject.iterator:
      """
      Calls Qt's 'iterator &QJsonObject::iterator::operator+=(qsizetype j)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-iterator.html#operator+=

      Parameters
      ----------

      j : int
        Passed on as it is.
      """
      #  iterator &QJsonObject::iterator::operator+=(qsizetype j)
      self.uglySide.call('ritual_ZN11QJsonObject8iteratorpLEx', j)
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
    def __isub__(self, j: int) -> QJsonObject.iterator:
      """
      Calls Qt's 'iterator &QJsonObject::iterator::operator-=(qsizetype j)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-iterator.html#operator-=

      Parameters
      ----------

      j : int
        Passed on as it is.
      """
      #  iterator &QJsonObject::iterator::operator-=(qsizetype j)
      self.uglySide.call('ritual_ZN11QJsonObject8iteratormIEx', j)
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
    def __eq__(self, rhs: QJsonObject.iterator) -> bool:
      """
      Calls Qt's 'bool operator==(const iterator &lhs, const iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-iterator.html#operator==

      Parameters
      ----------

      rhs : QJsonObject.iterator
        Passed on as a value: Qt reads the C++ QJsonObject::iterator, which
        stays Python's own.
      """
      #  bool operator==(const iterator &lhs, const iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZeqRKN11QJsonObject8iteratorES2_',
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
    def __ne__(self, rhs: QJsonObject.iterator) -> bool:
      """
      Calls Qt's 'bool operator!=(const iterator &lhs, const iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-iterator.html#operator!=

      Parameters
      ----------

      rhs : QJsonObject.iterator
        Passed on as a value: Qt reads the C++ QJsonObject::iterator, which
        stays Python's own.
      """
      #  bool operator!=(const iterator &lhs, const iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZneRKN11QJsonObject8iteratorES2_',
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
    def __lt__(self, rhs: QJsonObject.iterator) -> bool:
      """
      Calls Qt's 'bool operator<(const iterator &lhs, const iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-iterator.html#operator<

      Parameters
      ----------

      rhs : QJsonObject.iterator
        Passed on as a value: Qt reads the C++ QJsonObject::iterator, which
        stays Python's own.
      """
      #  bool operator<(const iterator &lhs, const iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZltRKN11QJsonObject8iteratorES2_',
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
    def __gt__(self, rhs: QJsonObject.iterator) -> bool:
      """
      Calls Qt's 'bool operator>(const iterator &lhs, const iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-iterator.html#operator>

      Parameters
      ----------

      rhs : QJsonObject.iterator
        Passed on as a value: Qt reads the C++ QJsonObject::iterator, which
        stays Python's own.
      """
      #  bool operator>(const iterator &lhs, const iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZgtRKN11QJsonObject8iteratorES2_',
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
    def __le__(self, rhs: QJsonObject.iterator) -> bool:
      """
      Calls Qt's 'bool operator<=(const iterator &lhs, const iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-iterator.html#operator<=

      Parameters
      ----------

      rhs : QJsonObject.iterator
        Passed on as a value: Qt reads the C++ QJsonObject::iterator, which
        stays Python's own.
      """
      #  bool operator<=(const iterator &lhs, const iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZleRKN11QJsonObject8iteratorES2_',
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
    def __ge__(self, rhs: QJsonObject.iterator) -> bool:
      """
      Calls Qt's 'bool operator>=(const iterator &lhs, const iterator &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-iterator.html#operator>=

      Parameters
      ----------

      rhs : QJsonObject.iterator
        Passed on as a value: Qt reads the C++ QJsonObject::iterator, which
        stays Python's own.
      """
      #  bool operator>=(const iterator &lhs, const iterator &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZgeRKN11QJsonObject8iteratorES2_',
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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QJsonObject::iterator::iterator()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-iterator.html#iterator
      """
      #  QJsonObject::iterator::iterator()
      self._noteCreation(QJsonObject.iterator, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QJsonObject8iteratorC1Ev',
      ))

    @overload(QJsonObject, int)
    @overload(NoneType, int)
    def __init__(self, obj: Optional[QJsonObject], index: int) -> None:
      """
      Notes what was given, for Qt's
      'QJsonObject::iterator::iterator(QJsonObject *obj, qsizetype index)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-iterator.html#iterator

      Parameters
      ----------

      obj : Optional[QJsonObject]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      index : int
        Passed on as it is.
      """
      #  QJsonObject::iterator::iterator(QJsonObject *obj, qsizetype index)
      self._noteCreation(QJsonObject.iterator, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QJsonObject8iteratorC1EPS_x',
          self._addressOf(obj), index,
      ))

    @overload(THIS)
    def __init__(self, other: QJsonObject.iterator) -> None:
      """
      Notes what was given, for Qt's 'QJsonObject::iterator::iterator(const
      iterator &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsonobject-iterator.html#iterator

      Parameters
      ----------

      other : QJsonObject.iterator
        Passed on as a value: Qt reads the C++ QJsonObject::iterator, which
        stays Python's own.
      """
      #  QJsonObject::iterator::iterator(const iterator &other)
      self._noteCreation(QJsonObject.iterator, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QJsonObject8iteratorC1ERKS0_',
          self._valueOf(other),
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
  @overload(QMap[str, QVariant])
  def fromVariantMap(map: QMap[str, QVariant]) -> QJsonObject:
    """
    Calls Qt's 'QJsonObject QJsonObject::fromVariantMap(const QVariantMap
    &map)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#fromVariantMap

    Parameters
    ----------

    map : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    QJsonObject
      A new cute QJsonObject around the copy Qt gave back. Python owns it.
    """
    #  QJsonObject QJsonObject::fromVariantMap(const QVariantMap &map)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN11QJsonObject14fromVariantMapERK4QMapI7QString8QVariantE',
        CuteMixin._valueOf(map),
    )
    return QJsonObject._cuteOwning(address)

  @staticmethod
  @overload(QHash[str, QVariant])
  def fromVariantHash(map: QHash[str, QVariant]) -> QJsonObject:
    """
    Calls Qt's 'QJsonObject QJsonObject::fromVariantHash(const QVariantHash
    &map)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#fromVariantHash

    Parameters
    ----------

    map : QHash[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    QJsonObject
      A new cute QJsonObject around the copy Qt gave back. Python owns it.
    """
    #  QJsonObject QJsonObject::fromVariantHash(const QVariantHash &map)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN11QJsonObject15fromVariantHashERK5QHashI7QString8QVariant'
        'E',
        CuteMixin._valueOf(map),
    )
    return QJsonObject._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QJsonObject'

  #  What C++ makes a QJsonObject of, unasked, where a QJsonObject is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QJsonObject is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('QCborContainerPrivate',)

  #  Qt's '~QJsonObject()'. Naming it makes this a value class: Python owns
  #  every C++ QJsonObject behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QJsonObjectD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def toVariantMap(self) -> QMap[str, QVariant]:
    """
    Calls Qt's 'QVariantMap QJsonObject::toVariantMap() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#toVariantMap

    Returns
    -------

    QMap[str, QVariant]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QVariantMap QJsonObject::toVariantMap() const
    address = self.uglySide.call('ritual_ZNK11QJsonObject12toVariantMapEv')
    from . import QVariant
    return QMap[str, QVariant]._cuteOwning(address)

  def toVariantHash(self) -> QHash[str, QVariant]:
    """
    Calls Qt's 'QVariantHash QJsonObject::toVariantHash() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#toVariantHash

    Returns
    -------

    QHash[str, QVariant]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QVariantHash QJsonObject::toVariantHash() const
    address = self.uglySide.call('ritual_ZNK11QJsonObject13toVariantHashEv')
    from . import QVariant
    return QHash[str, QVariant]._cuteOwning(address)

  def keys(self) -> QStringList:
    """
    Calls Qt's 'QStringList QJsonObject::keys() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#keys

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QJsonObject::keys() const
    address = self.uglySide.call('ritual_ZNK11QJsonObject4keysEv')
    return QStringList._cuteOwning(address)

  def size(self) -> int:
    """
    Calls Qt's 'qsizetype QJsonObject::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#size
    """
    #  qsizetype QJsonObject::size() const
    return self.uglySide.call('ritual_ZNK11QJsonObject4sizeEv')

  def count(self) -> int:
    """
    Calls Qt's 'qsizetype QJsonObject::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#count
    """
    #  qsizetype QJsonObject::count() const
    return self.uglySide.call('ritual_ZNK11QJsonObject5countEv')

  def length(self) -> int:
    """
    Calls Qt's 'qsizetype QJsonObject::length() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#length
    """
    #  qsizetype QJsonObject::length() const
    return self.uglySide.call('ritual_ZNK11QJsonObject6lengthEv')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QJsonObject::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#isEmpty
    """
    #  bool QJsonObject::isEmpty() const
    return self.uglySide.call('ritual_ZNK11QJsonObject7isEmptyEv')

  @overload(str)
  def value(self, key: str) -> QJsonValue:
    """
    Calls Qt's 'QJsonValue QJsonObject::value(const QString &key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#value

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  QJsonValue QJsonObject::value(const QString &key) const
    address = self.uglySide.call(
        'ritual_ZNK11QJsonObject5valueERK7QString', key,
    )
    from . import QJsonValue
    return QJsonValue._cuteOwning(address)

  @overload(QLatin1String)
  def value(self, key: QLatin1String) -> QJsonValue:
    """
    Calls Qt's 'QJsonValue QJsonObject::value(QLatin1StringView key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#value

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  QJsonValue QJsonObject::value(QLatin1StringView key) const
    address = self.uglySide.call(
        'ritual_ZNK11QJsonObject5valueE13QLatin1String', self._valueOf(key),
    )
    from . import QJsonValue
    return QJsonValue._cuteOwning(address)

  @overload(str)
  def contains(self, key: str) -> bool:
    """
    Calls Qt's 'bool QJsonObject::contains(const QString &key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#contains

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QJsonObject::contains(const QString &key) const
    return self.uglySide.call(
        'ritual_ZNK11QJsonObject8containsERK7QString', key,
    )

  @overload(QLatin1String)
  def contains(self, key: QLatin1String) -> bool:
    """
    Calls Qt's 'bool QJsonObject::contains(QLatin1StringView key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#contains

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  bool QJsonObject::contains(QLatin1StringView key) const
    return self.uglySide.call(
        'ritual_ZNK11QJsonObject8containsE13QLatin1String',
        self._valueOf(key),
    )

  def cbegin(self) -> const_iterator:
    """
    Calls Qt's 'const_iterator QJsonObject::cbegin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#cbegin

    Returns
    -------

    const_iterator
      A new cute QJsonObject::const_iterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QJsonObject::cbegin() const
    address = self.uglySide.call('ritual_ZNK11QJsonObject6cbeginEv')
    return QJsonObject.const_iterator._cuteOwning(address)

  def constBegin(self) -> const_iterator:
    """
    Calls Qt's 'const_iterator QJsonObject::constBegin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#constBegin

    Returns
    -------

    const_iterator
      A new cute QJsonObject::const_iterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QJsonObject::constBegin() const
    address = self.uglySide.call('ritual_ZNK11QJsonObject10constBeginEv')
    return QJsonObject.const_iterator._cuteOwning(address)

  def cend(self) -> const_iterator:
    """
    Calls Qt's 'const_iterator QJsonObject::cend() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#cend

    Returns
    -------

    const_iterator
      A new cute QJsonObject::const_iterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QJsonObject::cend() const
    address = self.uglySide.call('ritual_ZNK11QJsonObject4cendEv')
    return QJsonObject.const_iterator._cuteOwning(address)

  def constEnd(self) -> const_iterator:
    """
    Calls Qt's 'const_iterator QJsonObject::constEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#constEnd

    Returns
    -------

    const_iterator
      A new cute QJsonObject::const_iterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QJsonObject::constEnd() const
    address = self.uglySide.call('ritual_ZNK11QJsonObject8constEndEv')
    return QJsonObject.const_iterator._cuteOwning(address)

  @overload(str)
  def constFind(self, key: str) -> const_iterator:
    """
    Calls Qt's 'const_iterator QJsonObject::constFind(const QString &key)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#constFind

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    const_iterator
      A new cute QJsonObject::const_iterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QJsonObject::constFind(const QString &key) const
    address = self.uglySide.call(
        'ritual_ZNK11QJsonObject9constFindERK7QString', key,
    )
    return QJsonObject.const_iterator._cuteOwning(address)

  @overload(QLatin1String)
  def constFind(self, key: QLatin1String) -> const_iterator:
    """
    Calls Qt's 'const_iterator QJsonObject::constFind(QLatin1StringView key)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#constFind

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    const_iterator
      A new cute QJsonObject::const_iterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QJsonObject::constFind(QLatin1StringView key) const
    address = self.uglySide.call(
        'ritual_ZNK11QJsonObject9constFindE13QLatin1String',
        self._valueOf(key),
    )
    return QJsonObject.const_iterator._cuteOwning(address)

  def empty(self) -> bool:
    """
    Calls Qt's 'bool QJsonObject::empty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#empty
    """
    #  bool QJsonObject::empty() const
    return self.uglySide.call('ritual_ZNK11QJsonObject5emptyEv')

  @overload(int)
  def keyAt(self, i: int) -> str:
    """
    Calls Qt's 'QString QJsonObject::keyAt(qsizetype i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#keyAt

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QJsonObject::keyAt(qsizetype i) const
    return self.uglySide.call('ritual_ZNK11QJsonObject5keyAtEx', i)

  @overload(int)
  def valueAt(self, i: int) -> QJsonValue:
    """
    Calls Qt's 'QJsonValue QJsonObject::valueAt(qsizetype i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#valueAt

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  QJsonValue QJsonObject::valueAt(qsizetype i) const
    address = self.uglySide.call('ritual_ZNK11QJsonObject7valueAtEx', i)
    from . import QJsonValue
    return QJsonValue._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, QJsonValue)
  def setValueAt(self, i: int, val: QJsonValue) -> None:
    """
    Calls Qt's 'void QJsonObject::setValueAt(qsizetype i, const QJsonValue
    &val)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#setValueAt

    Parameters
    ----------

    i : int
      Passed on as it is.

    val : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.
    """
    #  void QJsonObject::setValueAt(qsizetype i, const QJsonValue &val)
    self.uglySide.call(
        'ritual_ZN11QJsonObject10setValueAtExRK10QJsonValue',
        i, self._valueOf(val),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QJsonObject:
    """
    Gives a new QJsonObject made by Qt's copy constructor: a C++ QJsonObject
    of its own, which Python owns, holding what this one holds.
    """
    return QJsonObject(self)

  def __deepcopy__(self, memo: dict) -> QJsonObject:
    """As '__copy__': C++ copies a QJsonObject whole."""
    return QJsonObject(self)

  def __iter__(self) -> Iterator[str]:
    """
    Gives the keys, in the order Qt keeps them, as 'keys' gives them. Qt
    goes through a QJsonObject by 'keyValueBegin()' and 'keyValueEnd()',
    whose iterators have no cute class: this stands in for them; 'value'
    reads the value of each key.
    """
    yield from self.keys()

  @overload(str)
  def __getitem__(self, key: str) -> QJsonValue:
    """
    Calls Qt's 'QJsonValue QJsonObject::operator[](const QString &key)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#operator[]

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  QJsonValue QJsonObject::operator[](const QString &key) const
    address = self.uglySide.call('ritual_ZNK11QJsonObjectixERK7QString', key)
    from . import QJsonValue
    return QJsonValue._cuteOwning(address)

  @overload(QLatin1String)
  def __getitem__(self, key: QLatin1String) -> QJsonValue:
    """
    Calls Qt's 'QJsonValue QJsonObject::operator[](QLatin1StringView key)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#operator[]

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  QJsonValue QJsonObject::operator[](QLatin1StringView key) const
    address = self.uglySide.call(
        'ritual_ZNK11QJsonObjectixE13QLatin1String', self._valueOf(key),
    )
    from . import QJsonValue
    return QJsonValue._cuteOwning(address)

  @overload(THIS)
  def __eq__(self, rhs: QJsonObject) -> bool:
    """
    Calls Qt's 'bool operator==(const QJsonObject &lhs, const QJsonObject
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#operator==

    Parameters
    ----------

    rhs : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  bool operator==(const QJsonObject &lhs, const QJsonObject &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK11QJsonObjectS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QJsonValue)
  def __eq__(self, rhs: QJsonValue) -> bool:
    """
    Calls Qt's 'bool operator==(const QJsonObject &lhs, const QJsonValue
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#operator==

    Parameters
    ----------

    rhs : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.
    """
    #  bool operator==(const QJsonObject &lhs, const QJsonValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK11QJsonObjectRK10QJsonValue',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QJsonValueConstRef)
  def __eq__(self, rhs: QJsonValueConstRef) -> bool:
    """
    Calls Qt's 'bool operator==(const QJsonObject &lhs, const
    QJsonValueConstRef &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#operator==

    Parameters
    ----------

    rhs : QJsonValueConstRef
      Passed on as a value: Qt reads the C++ QJsonValueConstRef, which stays
      Python's own.
    """
    #  bool operator==(const QJsonObject &lhs, const QJsonValueConstRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK11QJsonObjectRK18QJsonValueConstRef',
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
  def __ne__(self, rhs: QJsonObject) -> bool:
    """
    Calls Qt's 'bool operator!=(const QJsonObject &lhs, const QJsonObject
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#operator!=

    Parameters
    ----------

    rhs : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  bool operator!=(const QJsonObject &lhs, const QJsonObject &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK11QJsonObjectS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QJsonValue)
  def __ne__(self, rhs: QJsonValue) -> bool:
    """
    Calls Qt's 'bool operator!=(const QJsonObject &lhs, const QJsonValue
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#operator!=

    Parameters
    ----------

    rhs : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.
    """
    #  bool operator!=(const QJsonObject &lhs, const QJsonValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK11QJsonObjectRK10QJsonValue',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QJsonValueConstRef)
  def __ne__(self, rhs: QJsonValueConstRef) -> bool:
    """
    Calls Qt's 'bool operator!=(const QJsonObject &lhs, const
    QJsonValueConstRef &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#operator!=

    Parameters
    ----------

    rhs : QJsonValueConstRef
      Passed on as a value: Qt reads the C++ QJsonValueConstRef, which stays
      Python's own.
    """
    #  bool operator!=(const QJsonObject &lhs, const QJsonValueConstRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK11QJsonObjectRK18QJsonValueConstRef',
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

  @overload(QDebug)
  def __rlshift__(self, a0: QDebug) -> QDebug:
    """
    Calls Qt's 'QDebug operator<<(QDebug a0, const QJsonObject &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#operator<<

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
    #  QDebug operator<<(QDebug a0, const QJsonObject &a1)
    address = Rituals.callFrom(
        'QtCore', 'ritual_Zls6QDebugRK11QJsonObject',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QJsonObject::QJsonObject()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#QJsonObject
    """
    #  QJsonObject::QJsonObject()
    self._noteCreation(QJsonObject, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QJsonObjectC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QJsonObject) -> None:
    """
    Notes what was given, for Qt's 'QJsonObject::QJsonObject(const
    QJsonObject &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#QJsonObject

    Parameters
    ----------

    other : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  QJsonObject::QJsonObject(const QJsonObject &other)
    self._noteCreation(QJsonObject, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QJsonObjectC1ERKS_', self._valueOf(other),
    ))

  @overload(QCborContainerPrivate)
  @overload(NoneType)
  def __init__(self, object: Optional[QCborContainerPrivate]) -> None:
    """
    Notes what was given, for Qt's
    'QJsonObject::QJsonObject(QCborContainerPrivate *object)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#QJsonObject

    Parameters
    ----------

    object : Optional[QCborContainerPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QJsonObject::QJsonObject(QCborContainerPrivate *object)
    self._noteCreation(QJsonObject, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QJsonObjectC1EP21QCborContainerPrivate',
        self._addressOf(object),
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
  def swap(self, other: QJsonObject) -> None:
    """
    Calls Qt's 'void QJsonObject::swap(QJsonObject &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#swap

    Parameters
    ----------

    other : QJsonObject
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QJsonObject::swap(QJsonObject &other)
    self.uglySide.call(
        'ritual_ZN11QJsonObject4swapERS_', self._addressOf(other),
    )

  @overload(str)
  def remove(self, key: str) -> None:
    """
    Calls Qt's 'void QJsonObject::remove(const QString &key)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#remove

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QJsonObject::remove(const QString &key)
    self.uglySide.call('ritual_ZN11QJsonObject6removeERK7QString', key)

  @overload(QLatin1String)
  def remove(self, key: QLatin1String) -> None:
    """
    Calls Qt's 'void QJsonObject::remove(QLatin1StringView key)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#remove

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  void QJsonObject::remove(QLatin1StringView key)
    self.uglySide.call(
        'ritual_ZN11QJsonObject6removeE13QLatin1String', self._valueOf(key),
    )

  @overload(str)
  def take(self, key: str) -> QJsonValue:
    """
    Calls Qt's 'QJsonValue QJsonObject::take(const QString &key)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#take

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  QJsonValue QJsonObject::take(const QString &key)
    address = self.uglySide.call(
        'ritual_ZN11QJsonObject4takeERK7QString', key,
    )
    from . import QJsonValue
    return QJsonValue._cuteOwning(address)

  @overload(QLatin1String)
  def take(self, key: QLatin1String) -> QJsonValue:
    """
    Calls Qt's 'QJsonValue QJsonObject::take(QLatin1StringView key)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#take

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  QJsonValue QJsonObject::take(QLatin1StringView key)
    address = self.uglySide.call(
        'ritual_ZN11QJsonObject4takeE13QLatin1String', self._valueOf(key),
    )
    from . import QJsonValue
    return QJsonValue._cuteOwning(address)

  def begin(self) -> iterator:
    """
    Calls Qt's 'iterator QJsonObject::begin()'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#begin

    Returns
    -------

    iterator
      A new cute QJsonObject::iterator around the copy Qt gave back. Python
      owns it.
    """
    #  iterator QJsonObject::begin()
    address = self.uglySide.call('ritual_ZN11QJsonObject5beginEv')
    return QJsonObject.iterator._cuteOwning(address)

  def end(self) -> iterator:
    """
    Calls Qt's 'iterator QJsonObject::end()'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#end

    Returns
    -------

    iterator
      A new cute QJsonObject::iterator around the copy Qt gave back. Python
      owns it.
    """
    #  iterator QJsonObject::end()
    address = self.uglySide.call('ritual_ZN11QJsonObject3endEv')
    return QJsonObject.iterator._cuteOwning(address)

  @overload(iterator)
  def erase(self, it: iterator) -> iterator:
    """
    Calls Qt's 'iterator QJsonObject::erase(iterator it)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#erase

    Parameters
    ----------

    it : iterator
      Passed on as a value: Qt reads the C++ QJsonObject::iterator, which
      stays Python's own.

    Returns
    -------

    iterator
      A new cute QJsonObject::iterator around the copy Qt gave back. Python
      owns it.
    """
    #  iterator QJsonObject::erase(iterator it)
    address = self.uglySide.call(
        'ritual_ZN11QJsonObject5eraseENS_8iteratorE', self._valueOf(it),
    )
    return QJsonObject.iterator._cuteOwning(address)

  @overload(str)
  def find(self, key: str) -> iterator:
    """
    Calls Qt's 'iterator QJsonObject::find(const QString &key)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#find

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    iterator
      A new cute QJsonObject::iterator around the copy Qt gave back. Python
      owns it.
    """
    #  iterator QJsonObject::find(const QString &key)
    address = self.uglySide.call(
        'ritual_ZN11QJsonObject4findERK7QString', key,
    )
    return QJsonObject.iterator._cuteOwning(address)

  @overload(QLatin1String)
  def find(self, key: QLatin1String) -> iterator:
    """
    Calls Qt's 'iterator QJsonObject::find(QLatin1StringView key)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#find

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    iterator
      A new cute QJsonObject::iterator around the copy Qt gave back. Python
      owns it.
    """
    #  iterator QJsonObject::find(QLatin1StringView key)
    address = self.uglySide.call(
        'ritual_ZN11QJsonObject4findE13QLatin1String', self._valueOf(key),
    )
    return QJsonObject.iterator._cuteOwning(address)

  @overload(str, QJsonValue)
  def insert(self, key: str, value: QJsonValue) -> iterator:
    """
    Calls Qt's 'iterator QJsonObject::insert(const QString &key, const
    QJsonValue &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#insert

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    value : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.

    Returns
    -------

    iterator
      A new cute QJsonObject::iterator around the copy Qt gave back. Python
      owns it.
    """
    #  iterator QJsonObject::insert(const QString &key, const QJsonValue
    #      &value)
    address = self.uglySide.call(
        'ritual_ZN11QJsonObject6insertERK7QStringRK10QJsonValue',
        key, self._valueOf(value),
    )
    return QJsonObject.iterator._cuteOwning(address)

  @overload(QLatin1String, QJsonValue)
  def insert(self, key: QLatin1String, value: QJsonValue) -> iterator:
    """
    Calls Qt's 'iterator QJsonObject::insert(QLatin1StringView key, const
    QJsonValue &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#insert

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    value : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.

    Returns
    -------

    iterator
      A new cute QJsonObject::iterator around the copy Qt gave back. Python
      owns it.
    """
    #  iterator QJsonObject::insert(QLatin1StringView key, const QJsonValue
    #      &value)
    address = self.uglySide.call(
        'ritual_ZN11QJsonObject6insertE13QLatin1StringRK10QJsonValue',
        self._valueOf(key), self._valueOf(value),
    )
    return QJsonObject.iterator._cuteOwning(address)

  @overload()
  @overload(int)
  def detach(self, reserve: int = 0) -> bool:
    """
    Calls Qt's 'bool QJsonObject::detach(qsizetype reserve)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#detach

    Parameters
    ----------

    reserve : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  bool QJsonObject::detach(qsizetype reserve)
    return self.uglySide.call('ritual_ZN11QJsonObject6detachEx', reserve)

  @overload(int)
  def removeAt(self, i: int) -> None:
    """
    Calls Qt's 'void QJsonObject::removeAt(qsizetype i)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#removeAt

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  void QJsonObject::removeAt(qsizetype i)
    self.uglySide.call('ritual_ZN11QJsonObject8removeAtEx', i)

  @staticmethod
  def asKeyValueRange(*__, **_) -> Never:
    """
    - Qt's 'QtPrivate::QKeyValueRange<QJsonObject &>
      QJsonObject::asKeyValueRange()': gives a range of C++,
      'QtPrivate::QKeyValueRange<QJsonObject &>', which has no cute class:
      Python goes through the keys with a for loop over x and reads each
      value with x.value(key).
    - Qt's 'QtPrivate::QKeyValueRange<const QJsonObject &>
      QJsonObject::asKeyValueRange() const': gives a range of C++,
      'QtPrivate::QKeyValueRange<const QJsonObject &>', which has no cute
      class: Python goes through the keys with a for loop over x and reads
      each value with x.value(key).
    """
    raise NotImplementedError(
        "'QJsonObject.asKeyValueRange' has no cute function yet. Qt's "
        "'QtPrivate::QKeyValueRange<QJsonObject &> "
        "QJsonObject::asKeyValueRange()': gives a range of C++, "
        "'QtPrivate::QKeyValueRange<QJsonObject &>', which has no cute "
        "class: Python goes through the keys with a for loop over x and "
        "reads each value with x.value(key). Qt's "
        "'QtPrivate::QKeyValueRange<const QJsonObject &> "
        "QJsonObject::asKeyValueRange() const': gives a range of C++, "
        "'QtPrivate::QKeyValueRange<const QJsonObject &>', which has no "
        "cute class: Python goes through the keys with a for loop over x "
        "and reads each value with x.value(key).")

  @overload(str)
  def atImpl(self, key: str) -> QJsonValueRef:
    """
    Gives a reference to the value of a key, as Qt's template
    'QJsonValueRef QJsonObject::atImpl<T>(T key)' does: where the object
    has no such key, the key is put in first, with a null value. It is
    the inner step of Qt's 'operator[]' on an object that may be changed,
    which Python has no other function for. The type is that of the key
    given, as C++ takes it: a str goes as Qt's 'QStringView' and a
    QLatin1String as itself, the two types Qt writes the template for.
    Written by hand: the template is private and Qt writes it in its own
    source alone, where no ritual can call it, so the function of Qt that
    does nothing but hand its key to it is called, 'operator[](QStringView
    key)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#atImpl

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call, which Qt
      reads as a 'QStringView'.

    Returns
    -------

    QJsonValueRef
      A new cute QJsonValueRef around the copy Qt gave back. Python owns
      it. It reads the value where it is in this object, by the place the
      key has now, and holds this object, so the C++ QJsonObject lives as
      long as it is held.
    """
    #  QJsonValueRef QJsonObject::atImpl<QStringView>(QStringView key), by
    #      QJsonValueRef QJsonObject::operator[](QStringView key)
    address = self.uglySide.call(
        'ritual_ZN11QJsonObjectixE11QStringView', key,
    )
    from . import QJsonValueRef
    return self._cuteHolding(QJsonValueRef, address)

  @overload(QLatin1String)
  def atImpl(self, key: QLatin1String) -> QJsonValueRef:
    """
    As 'atImpl' with a str, for a key that is a QLatin1String: Qt's
    template 'QJsonValueRef QJsonObject::atImpl<T>(T key)' with
    'QLatin1StringView' as 'T', by Qt's 'operator[](QLatin1StringView
    key)'. Written by hand.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#atImpl

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    QJsonValueRef
      A new cute QJsonValueRef around the copy Qt gave back, holding this
      object, as for a str. Python owns it.
    """
    #  QJsonValueRef QJsonObject::atImpl<QLatin1StringView>(
    #      QLatin1StringView key), by QJsonValueRef
    #      QJsonObject::operator[](QLatin1StringView key)
    address = self.uglySide.call(
        'ritual_ZN11QJsonObjectixE13QLatin1String', self._valueOf(key),
    )
    from . import QJsonValueRef
    return self._cuteHolding(QJsonValueRef, address)

  @overload(str)
  def constFindImpl(self, key: str) -> const_iterator:
    """
    Gives an iterator that changes nothing at a key, or 'constEnd()' where
    the object has no such key, as Qt's template 'const_iterator
    QJsonObject::constFindImpl<T>(T key) const' does: the inner step of
    Qt's own 'constFind'. The type is that of the key given, as C++ takes
    it: a str goes as Qt's 'QStringView' and a QLatin1String as itself,
    the two types Qt writes the template for. Written by hand: the
    template is private and Qt writes it in its own source alone, where
    no ritual can call it, so the function of Qt that does nothing but
    hand its key to it is called, 'constFind(QStringView key)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#constFindImpl

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call, which Qt
      reads as a 'QStringView'.

    Returns
    -------

    const_iterator
      A new cute QJsonObject::const_iterator around the copy Qt gave back.
      Python owns it. It holds this object, so the C++ QJsonObject it
      points into lives as long as it is held.
    """
    #  const_iterator QJsonObject::constFindImpl<QStringView>(QStringView
    #      key) const, by const_iterator QJsonObject::constFind(QStringView
    #      key) const
    address = self.uglySide.call(
        'ritual_ZNK11QJsonObject9constFindE11QStringView', key,
    )
    return self._cuteHolding(QJsonObject.const_iterator, address)

  @overload(QLatin1String)
  def constFindImpl(self, key: QLatin1String) -> const_iterator:
    """
    As 'constFindImpl' with a str, for a key that is a QLatin1String: Qt's
    template 'const_iterator QJsonObject::constFindImpl<T>(T key) const'
    with 'QLatin1StringView' as 'T', by Qt's 'constFind(QLatin1StringView
    key)'. Written by hand.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#constFindImpl

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    const_iterator
      A new cute QJsonObject::const_iterator around the copy Qt gave back,
      holding this object, as for a str. Python owns it.
    """
    #  const_iterator QJsonObject::constFindImpl<QLatin1StringView>(
    #      QLatin1StringView key) const, by const_iterator
    #      QJsonObject::constFind(QLatin1StringView key) const
    address = self.uglySide.call(
        'ritual_ZNK11QJsonObject9constFindE13QLatin1String',
        self._valueOf(key),
    )
    return self._cuteHolding(QJsonObject.const_iterator, address)

  @staticmethod
  def constKeyValueBegin(*__, **_) -> Never:
    """
    Qt's 'const_key_value_iterator QJsonObject::constKeyValueBegin() const':
    gives an iterator of C++, 'QJsonObject::const_key_value_iterator', which
    has no cute class: Python goes through the keys with a for loop over x
    and reads each value with x.value(key).
    """
    raise NotImplementedError(
        "'QJsonObject.constKeyValueBegin' has no cute function yet. Qt's "
        "'const_key_value_iterator QJsonObject::constKeyValueBegin() "
        "const': gives an iterator of C++, "
        "'QJsonObject::const_key_value_iterator', which has no cute class: "
        "Python goes through the keys with a for loop over x and reads each "
        "value with x.value(key).")

  @staticmethod
  def constKeyValueEnd(*__, **_) -> Never:
    """
    Qt's 'const_key_value_iterator QJsonObject::constKeyValueEnd() const':
    gives an iterator of C++, 'QJsonObject::const_key_value_iterator', which
    has no cute class: Python goes through the keys with a for loop over x
    and reads each value with x.value(key).
    """
    raise NotImplementedError(
        "'QJsonObject.constKeyValueEnd' has no cute function yet. Qt's "
        "'const_key_value_iterator QJsonObject::constKeyValueEnd() const': "
        "gives an iterator of C++, 'QJsonObject::const_key_value_iterator', "
        "which has no cute class: Python goes through the keys with a for "
        "loop over x and reads each value with x.value(key).")

  @overload(str)
  def containsImpl(self, key: str) -> bool:
    """
    Says whether the object has a key, as Qt's template 'bool
    QJsonObject::containsImpl<T>(T key) const' does: the inner step of
    Qt's own 'contains'. The type is that of the key given, as C++ takes
    it: a str goes as Qt's 'QStringView' and a QLatin1String as itself,
    the two types Qt writes the template for. Written by hand: the
    template is private and Qt writes it in its own source alone, where
    no ritual can call it, so the function of Qt that does nothing but
    hand its key to it is called, 'contains(QStringView key)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#containsImpl

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call, which Qt
      reads as a 'QStringView'.
    """
    #  bool QJsonObject::containsImpl<QStringView>(QStringView key) const,
    #      by bool QJsonObject::contains(QStringView key) const
    return self.uglySide.call(
        'ritual_ZNK11QJsonObject8containsE11QStringView', key,
    )

  @overload(QLatin1String)
  def containsImpl(self, key: QLatin1String) -> bool:
    """
    As 'containsImpl' with a str, for a key that is a QLatin1String: Qt's
    template 'bool QJsonObject::containsImpl<T>(T key) const' with
    'QLatin1StringView' as 'T', by Qt's 'contains(QLatin1StringView
    key)'. Written by hand.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#containsImpl

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  bool QJsonObject::containsImpl<QLatin1StringView>(QLatin1StringView
    #      key) const, by bool QJsonObject::contains(QLatin1StringView key)
    #      const
    return self.uglySide.call(
        'ritual_ZNK11QJsonObject8containsE13QLatin1String',
        self._valueOf(key),
    )

  @overload(str)
  def findImpl(self, key: str) -> iterator:
    """
    Gives an iterator at a key, or 'end()' where the object has no such
    key, as Qt's template 'iterator QJsonObject::findImpl<T>(T key)'
    does: the inner step of Qt's own 'find'. The type is that of the key
    given, as C++ takes it: a str goes as Qt's 'QStringView' and a
    QLatin1String as itself, the two types Qt writes the template for.
    Written by hand: the template is private and Qt writes it in its own
    source alone, where no ritual can call it, so the function of Qt that
    does nothing but hand its key to it is called, 'find(QStringView
    key)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#findImpl

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call, which Qt
      reads as a 'QStringView'.

    Returns
    -------

    iterator
      A new cute QJsonObject::iterator around the copy Qt gave back.
      Python owns it. It holds this object, so the C++ QJsonObject it
      points into lives as long as it is held.
    """
    #  iterator QJsonObject::findImpl<QStringView>(QStringView key), by
    #      iterator QJsonObject::find(QStringView key)
    address = self.uglySide.call(
        'ritual_ZN11QJsonObject4findE11QStringView', key,
    )
    return self._cuteHolding(QJsonObject.iterator, address)

  @overload(QLatin1String)
  def findImpl(self, key: QLatin1String) -> iterator:
    """
    As 'findImpl' with a str, for a key that is a QLatin1String: Qt's
    template 'iterator QJsonObject::findImpl<T>(T key)' with
    'QLatin1StringView' as 'T', by Qt's 'find(QLatin1StringView key)'.
    Written by hand.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#findImpl

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    iterator
      A new cute QJsonObject::iterator around the copy Qt gave back,
      holding this object, as for a str. Python owns it.
    """
    #  iterator QJsonObject::findImpl<QLatin1StringView>(QLatin1StringView
    #      key), by iterator QJsonObject::find(QLatin1StringView key)
    address = self.uglySide.call(
        'ritual_ZN11QJsonObject4findE13QLatin1String', self._valueOf(key),
    )
    return self._cuteHolding(QJsonObject.iterator, address)

  @overload(int, str, QJsonValue, bool)
  def insertAt(
      self,
      i: int,
      key: str,
      val: QJsonValue,
      exists: bool,
  ) -> iterator:
    """
    Puts a key and its value at a place Qt is told, as Qt's template
    'iterator QJsonObject::insertAt<T>(qsizetype i, T key, const QJsonValue
    &val, bool exists)' does: the last step of Qt's own 'insert', which
    finds the place first. The type is that of the key given, as C++
    takes it: a str goes as Qt's 'QStringView', as 'insert' hands it its
    own, and a QLatin1String as itself. Written by hand: a ritual written
    by hand runs Qt's template.

    Qt keeps the keys and the values of the object in one row, a key and
    then its value, the keys in order: the key of 'keyAt(n)' is at the
    place 2 n. With 'exists', the value after the key at 'i' is replaced
    and 'key' is not looked at; without, 'key' and 'val' are put in
    before what is at 'i'. As in C++, nothing checks that 'i' is where
    the key belongs by the order: 'value', 'contains' and 'find' may miss
    a key put elsewhere. The value is kept as it is, an undefined one
    too, where 'insert' removes the key.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#insertAt

    Parameters
    ----------

    i : int
      The place of the key in Qt's row: an even number, 0 to twice
      'size()' for a new key, and less than twice 'size()' for one that
      exists.

    key : str
      Passed on as it is: a QString is made of it for the call.

    val : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.

    exists : bool
      Whether the key is at 'i' already.

    Returns
    -------

    iterator
      A new cute QJsonObject::iterator at the key, around the copy Qt gave
      back. Python owns it.

    Raises
    ------

    IndexError
      'i' is no place of a key in this object: below 0 or past the row,
      where C++ would write outside the object, or odd, where it would
      part a key from its value. Nothing reaches C++ then.
    """
    #  iterator QJsonObject::insertAt<QStringView>(qsizetype i, QStringView
    #      key, const QJsonValue &val, bool exists)
    self._checkInsertPlace(i, exists)
    address = self.uglySide.call(
        'ritual_cute_json_object_insert_at',
        i, key, self._valueOf(val), exists,
    )
    return QJsonObject.iterator._cuteOwning(address)

  @overload(int, QLatin1String, QJsonValue, bool)
  def insertAt(
      self,
      i: int,
      key: QLatin1String,
      val: QJsonValue,
      exists: bool,
  ) -> iterator:
    """
    As 'insertAt' with a str, for a key that is a QLatin1String: Qt's
    template 'iterator QJsonObject::insertAt<T>(qsizetype i, T key, const
    QJsonValue &val, bool exists)' with 'QLatin1StringView' as 'T'.
    Written by hand.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#insertAt

    Parameters
    ----------

    i : int
      The place of the key in Qt's row, as for a str.

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    val : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.

    exists : bool
      Whether the key is at 'i' already.

    Returns
    -------

    iterator
      A new cute QJsonObject::iterator at the key, around the copy Qt gave
      back. Python owns it.

    Raises
    ------

    IndexError
      'i' is no place of a key in this object. Nothing reaches C++ then.
    """
    #  iterator QJsonObject::insertAt<QLatin1StringView>(qsizetype i,
    #      QLatin1StringView key, const QJsonValue &val, bool exists)
    self._checkInsertPlace(i, exists)
    address = self.uglySide.call(
        'ritual_cute_json_object_insert_at_latin1',
        i, self._valueOf(key), self._valueOf(val), exists,
    )
    return QJsonObject.iterator._cuteOwning(address)

  def _checkInsertPlace(self, i: int, exists: bool) -> None:
    """Refuses a place 'insertAt' cannot write at: Qt's row holds twice
    'size()' entries, a key at each even place. A key that exists is at
    one of them; a new one may also come after the last. Written by
    hand, for 'insertAt'.

    Raises
    ------

    IndexError
      'i' is odd, below 0 or past the row."""
    entries = 2 * self.size()
    most = entries - 2 if exists else entries
    if i % 2 == 0 and 0 <= i <= most:
      return
    if exists:
      infoSpec = """QJsonObject.insertAt: %d is no place of a key that
      exists: the object has %d keys, at the even places below %d."""
    else:
      infoSpec = """QJsonObject.insertAt: %d is no place for a new key:
      the object has %d keys, and a key goes at an even place from 0 to
      %d."""
    info = infoSpec % (i, entries // 2, entries)
    raise IndexError(' '.join(info.split()))

  def _cuteHolding(self, cls: type, address: int) -> Any:
    """Gives a new cute object of 'cls' around a copy Qt gave back that
    points into this object, an iterator or a QJsonValueRef, holding
    this object: C++ keeps the address of the C++ QJsonObject in it, so
    the QJsonObject has to live as long as it is held. Python owns the
    copy. Written by hand, for the functions named '...Impl'."""
    made = cls._cuteOwning(address)
    made.__held_inside__ = self
    return made

  @overload(str, QJsonValue)
  def insertImpl(self, key: str, value: QJsonValue) -> iterator:
    """
    Puts a key and its value into the object, as Qt's template 'iterator
    QJsonObject::insertImpl<T>(T key, const QJsonValue &value)' does: the
    inner step of Qt's own 'insert'. The value of a key that is there is
    replaced; an undefined value removes the key instead. Qt finds the
    place of the key and hands on to 'insertAt'. The type is that of the
    key given, as C++ takes it: a str goes as Qt's 'QStringView' and a
    QLatin1String as itself, the two types Qt writes the template for.
    Written by hand: the template is private and Qt writes it in its own
    source alone, where no ritual can call it, so the function of Qt that
    does nothing but hand its arguments to it is called,
    'insert(QStringView key, const QJsonValue &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#insertImpl

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call, which Qt
      reads as a 'QStringView'.

    value : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.

    Returns
    -------

    iterator
      A new cute QJsonObject::iterator at the key, or 'end()' after an
      undefined value, around the copy Qt gave back. Python owns it. It
      holds this object, so the C++ QJsonObject it points into lives as
      long as it is held.
    """
    #  iterator QJsonObject::insertImpl<QStringView>(QStringView key, const
    #      QJsonValue &value), by iterator QJsonObject::insert(QStringView
    #      key, const QJsonValue &value)
    address = self.uglySide.call(
        'ritual_ZN11QJsonObject6insertE11QStringViewRK10QJsonValue',
        key, self._valueOf(value),
    )
    return self._cuteHolding(QJsonObject.iterator, address)

  @overload(QLatin1String, QJsonValue)
  def insertImpl(self, key: QLatin1String, value: QJsonValue) -> iterator:
    """
    As 'insertImpl' with a str, for a key that is a QLatin1String: Qt's
    template 'iterator QJsonObject::insertImpl<T>(T key, const QJsonValue
    &value)' with 'QLatin1StringView' as 'T', by Qt's
    'insert(QLatin1StringView key, const QJsonValue &value)'. Written by
    hand.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#insertImpl

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    value : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.

    Returns
    -------

    iterator
      A new cute QJsonObject::iterator around the copy Qt gave back,
      holding this object, as for a str. Python owns it.
    """
    #  iterator QJsonObject::insertImpl<QLatin1StringView>(
    #      QLatin1StringView key, const QJsonValue &value), by iterator
    #      QJsonObject::insert(QLatin1StringView key, const QJsonValue
    #      &value)
    address = self.uglySide.call(
        'ritual_ZN11QJsonObject6insertE13QLatin1StringRK10QJsonValue',
        self._valueOf(key), self._valueOf(value),
    )
    return self._cuteHolding(QJsonObject.iterator, address)

  @staticmethod
  def keyValueBegin(*__, **_) -> Never:
    """
    - Qt's 'key_value_iterator QJsonObject::keyValueBegin()': gives an
      iterator of C++, 'QJsonObject::key_value_iterator', which has no cute
      class: Python goes through the keys with a for loop over x and reads
      each value with x.value(key).
    - Qt's 'const_key_value_iterator QJsonObject::keyValueBegin() const':
      gives an iterator of C++, 'QJsonObject::const_key_value_iterator',
      which has no cute class: Python goes through the keys with a for loop
      over x and reads each value with x.value(key).
    """
    raise NotImplementedError(
        "'QJsonObject.keyValueBegin' has no cute function yet. Qt's "
        "'key_value_iterator QJsonObject::keyValueBegin()': gives an "
        "iterator of C++, 'QJsonObject::key_value_iterator', which has no "
        "cute class: Python goes through the keys with a for loop over x "
        "and reads each value with x.value(key). Qt's "
        "'const_key_value_iterator QJsonObject::keyValueBegin() const': "
        "gives an iterator of C++, 'QJsonObject::const_key_value_iterator', "
        "which has no cute class: Python goes through the keys with a for "
        "loop over x and reads each value with x.value(key).")

  @staticmethod
  def keyValueEnd(*__, **_) -> Never:
    """
    - Qt's 'key_value_iterator QJsonObject::keyValueEnd()': gives an iterator
      of C++, 'QJsonObject::key_value_iterator', which has no cute class:
      Python goes through the keys with a for loop over x and reads each
      value with x.value(key).
    - Qt's 'const_key_value_iterator QJsonObject::keyValueEnd() const': gives
      an iterator of C++, 'QJsonObject::const_key_value_iterator', which has
      no cute class: Python goes through the keys with a for loop over x and
      reads each value with x.value(key).
    """
    raise NotImplementedError(
        "'QJsonObject.keyValueEnd' has no cute function yet. Qt's "
        "'key_value_iterator QJsonObject::keyValueEnd()': gives an iterator "
        "of C++, 'QJsonObject::key_value_iterator', which has no cute "
        "class: Python goes through the keys with a for loop over x and "
        "reads each value with x.value(key). Qt's 'const_key_value_iterator "
        "QJsonObject::keyValueEnd() const': gives an iterator of C++, "
        "'QJsonObject::const_key_value_iterator', which has no cute class: "
        "Python goes through the keys with a for loop over x and reads each "
        "value with x.value(key).")

  @overload(str)
  def removeImpl(self, key: str) -> None:
    """
    Removes a key and its value from the object, and does nothing where
    the object has no such key, as Qt's template 'void
    QJsonObject::removeImpl<T>(T key)' does: the inner step of Qt's own
    'remove'. The type is that of the key given, as C++ takes it: a str
    goes as Qt's 'QStringView' and a QLatin1String as itself, the two
    types Qt writes the template for. Written by hand: the template is
    private and Qt writes it in its own source alone, where no ritual can
    call it, so the function of Qt that does nothing but hand its key to
    it is called, 'remove(QStringView key)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#removeImpl

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call, which Qt
      reads as a 'QStringView'.
    """
    #  void QJsonObject::removeImpl<QStringView>(QStringView key), by void
    #      QJsonObject::remove(QStringView key)
    self.uglySide.call('ritual_ZN11QJsonObject6removeE11QStringView', key)

  @overload(QLatin1String)
  def removeImpl(self, key: QLatin1String) -> None:
    """
    As 'removeImpl' with a str, for a key that is a QLatin1String: Qt's
    template 'void QJsonObject::removeImpl<T>(T key)' with
    'QLatin1StringView' as 'T', by Qt's 'remove(QLatin1StringView key)'.
    Written by hand.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#removeImpl

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  void QJsonObject::removeImpl<QLatin1StringView>(QLatin1StringView
    #      key), by void QJsonObject::remove(QLatin1StringView key)
    self.uglySide.call(
        'ritual_ZN11QJsonObject6removeE13QLatin1String', self._valueOf(key),
    )

  @overload(str)
  def takeImpl(self, key: str) -> QJsonValue:
    """
    Removes a key from the object and gives its value, an undefined one
    where the object has no such key, as Qt's template 'QJsonValue
    QJsonObject::takeImpl<T>(T key)' does: the inner step of Qt's own
    'take'. The type is that of the key given, as C++ takes it: a str
    goes as Qt's 'QStringView' and a QLatin1String as itself, the two
    types Qt writes the template for. Written by hand: the template is
    private and Qt writes it in its own source alone, where no ritual can
    call it, so the function of Qt that does nothing but hand its key to
    it is called, 'take(QStringView key)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#takeImpl

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call, which Qt
      reads as a 'QStringView'.

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  QJsonValue QJsonObject::takeImpl<QStringView>(QStringView key), by
    #      QJsonValue QJsonObject::take(QStringView key)
    address = self.uglySide.call(
        'ritual_ZN11QJsonObject4takeE11QStringView', key,
    )
    from . import QJsonValue
    return QJsonValue._cuteOwning(address)

  @overload(QLatin1String)
  def takeImpl(self, key: QLatin1String) -> QJsonValue:
    """
    As 'takeImpl' with a str, for a key that is a QLatin1String: Qt's
    template 'QJsonValue QJsonObject::takeImpl<T>(T key)' with
    'QLatin1StringView' as 'T', by Qt's 'take(QLatin1StringView key)'.
    Written by hand.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#takeImpl

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  QJsonValue QJsonObject::takeImpl<QLatin1StringView>(
    #      QLatin1StringView key), by QJsonValue
    #      QJsonObject::take(QLatin1StringView key)
    address = self.uglySide.call(
        'ritual_ZN11QJsonObject4takeE13QLatin1String', self._valueOf(key),
    )
    from . import QJsonValue
    return QJsonValue._cuteOwning(address)

  @overload(str)
  def valueImpl(self, key: str) -> QJsonValue:
    """
    Gives the value of a key, an undefined one where the object has no
    such key, as Qt's template 'QJsonValue QJsonObject::valueImpl<T>(T
    key) const' does: the inner step of Qt's own 'value'. The type is
    that of the key given, as C++ takes it: a str goes as Qt's
    'QStringView' and a QLatin1String as itself, the two types Qt writes
    the template for. Written by hand: the template is private and Qt
    writes it in its own source alone, where no ritual can call it, so
    the function of Qt that does nothing but hand its key to it is
    called, 'value(QStringView key)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#valueImpl

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call, which Qt
      reads as a 'QStringView'.

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  QJsonValue QJsonObject::valueImpl<QStringView>(QStringView key)
    #      const, by QJsonValue QJsonObject::value(QStringView key) const
    address = self.uglySide.call(
        'ritual_ZNK11QJsonObject5valueE11QStringView', key,
    )
    from . import QJsonValue
    return QJsonValue._cuteOwning(address)

  @overload(QLatin1String)
  def valueImpl(self, key: QLatin1String) -> QJsonValue:
    """
    As 'valueImpl' with a str, for a key that is a QLatin1String: Qt's
    template 'QJsonValue QJsonObject::valueImpl<T>(T key) const' with
    'QLatin1StringView' as 'T', by Qt's 'value(QLatin1StringView key)'.
    Written by hand.

    Qt's own words: https://doc.qt.io/qt-6/qjsonobject.html#valueImpl

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  QJsonValue QJsonObject::valueImpl<QLatin1StringView>(
    #      QLatin1StringView key) const, by QJsonValue
    #      QJsonObject::value(QLatin1StringView key) const
    address = self.uglySide.call(
        'ritual_ZNK11QJsonObject5valueE13QLatin1String', self._valueOf(key),
    )
    from . import QJsonValue
    return QJsonValue._cuteOwning(address)


#  Qt's 'QMap<QString, QJsonObject>', which 'QMap[str, QJsonObject]' gives.
#  It is completed here, in the file of the class whose rituals it has.
QMap.createSpecialization(
    str, QJsonObject, 'value',
    make='ritual_map_make_QMap_QString_QJsonObject',
    put='ritual_map_put_QMap_QString_QJsonObject',
    size='ritual_map_size_QMap_QString_QJsonObject',
    key='ritual_map_key_QMap_QString_QJsonObject',
    value='ritual_map_value_QMap_QString_QJsonObject',
    has='ritual_map_has_QMap_QString_QJsonObject',
    get='ritual_map_get_QMap_QString_QJsonObject',
    drop='ritual_map_drop_QMap_QString_QJsonObject',
)


#  Qt's 'QHash<int, QJsonObject>', which 'QHash[int, QJsonObject]' gives. It
#  is completed here, in the file of the class whose rituals it has.
QHash.createSpecialization(
    int, QJsonObject, 'value',
    make='ritual_map_make_QHash_int_QJsonObject',
    put='ritual_map_put_QHash_int_QJsonObject',
    size='ritual_map_size_QHash_int_QJsonObject',
    key='ritual_map_key_QHash_int_QJsonObject',
    value='ritual_map_value_QHash_int_QJsonObject',
    has='ritual_map_has_QHash_int_QJsonObject',
    get='ritual_map_get_QHash_int_QJsonObject',
    drop='ritual_map_drop_QHash_int_QJsonObject',
)
