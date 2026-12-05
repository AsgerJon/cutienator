"""
QVersionNumber binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qversionnumber.h, Qt 6.12.0. Changes made here are lost.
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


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
  call so far, 20 names in all: 'isNull', 'isNormalized', 'majorVersion',
  'minorVersion', 'microVersion', 'normalized', 'segments', 'segmentAt',
  'segmentCount', 'isPrefixOf', 'compare', 'commonPrefix', 'toString',
  'fromString', '__eq__', '__ne__', '__lt__', '__gt__', '__le__', '__ge__'.
  It can be made from Python, in 5 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVersionNumber::QVersionNumber(std::initializer_list<int> args)':
    takes a type Python has no way to hand over yet.
  - Qt's 'QVersionNumber::QVersionNumber(QSpan<const int> args)': takes a
    type Python has no way to hand over yet.
  - Qt's 'const_iterator QVersionNumber::begin() const': gives an iterator of
    C++, 'QVersionNumber::const_iterator', which has no cute class:
    '__iter__' goes through the elements where the class has 'at' and 'size'.
  - Qt's 'const_iterator QVersionNumber::end() const': gives an iterator of
    C++, 'QVersionNumber::const_iterator', which has no cute class:
    '__iter__' goes through the elements where the class has 'at' and 'size'.
  - Qt's 'const_iterator QVersionNumber::cbegin() const': gives an iterator
    of C++, 'QVersionNumber::const_iterator', which has no cute class:
    '__iter__' goes through the elements where the class has 'at' and 'size'.
  - Qt's 'const_iterator QVersionNumber::cend() const': gives an iterator of
    C++, 'QVersionNumber::const_iterator', which has no cute class:
    '__iter__' goes through the elements where the class has 'at' and 'size'.
  - Qt's 'const_reverse_iterator QVersionNumber::rbegin() const': gives an
    iterator of C++, 'QVersionNumber::const_reverse_iterator', which has no
    cute class: '__iter__' goes through the elements where the class has 'at'
    and 'size'.
  - Qt's 'const_reverse_iterator QVersionNumber::rend() const': gives an
    iterator of C++, 'QVersionNumber::const_reverse_iterator', which has no
    cute class: '__iter__' goes through the elements where the class has 'at'
    and 'size'.
  - Qt's 'const_reverse_iterator QVersionNumber::crbegin() const': gives an
    iterator of C++, 'QVersionNumber::const_reverse_iterator', which has no
    cute class: '__iter__' goes through the elements where the class has 'at'
    and 'size'.
  - Qt's 'const_reverse_iterator QVersionNumber::crend() const': gives an
    iterator of C++, 'QVersionNumber::const_reverse_iterator', which has no
    cute class: '__iter__' goes through the elements where the class has 'at'
    and 'size'.
  - Qt's 'const_iterator QVersionNumber::constBegin() const': gives an
    iterator of C++, 'QVersionNumber::const_iterator', which has no cute
    class: '__iter__' goes through the elements where the class has 'at' and
    'size'.
  - Qt's 'const_iterator QVersionNumber::constEnd() const': gives an iterator
    of C++, 'QVersionNumber::const_iterator', which has no cute class:
    '__iter__' goes through the elements where the class has 'at' and 'size'.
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
  - Each name of Qt's QVersionNumber that has no cute function yet, 'begin',
    'cbegin', 'cend', 'constBegin', 'constEnd', 'crbegin', 'crend', 'end',
    'rbegin', 'rend', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The classes Qt writes inside QVersionNumber, each a class in here as in
  #  C++.

  class It(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QVersionNumber::It: a plain Python object standing
    in front of one C++ QVersionNumber::It.

    C++ hands a QVersionNumber::It around as a copy, so every C++
    QVersionNumber::It behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QVersionNumber::It that has a ritual and that
    Python can call so far, 12 names in all: '__eq__', '__ne__', '__lt__',
    '__le__', '__gt__', '__ge__', '__iadd__', '__add__', '__radd__',
    '__isub__', '__sub__', '__getitem__'. It can be made from Python, in 3
    ways; see '__init__'. The data members of Qt's QVersionNumber::It that
    Python can read are attributes, 2 in all: 'v', 'i'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'reference QVersionNumber::It::operator*() const': an operator
      Python has no name for.
    - Qt's 'pointer QVersionNumber::It::operator->() const': an operator
      Python has no name for.
    - Qt's 'It &QVersionNumber::It::operator++()': an operator Python has no
      name for.
    - Qt's 'It QVersionNumber::It::operator++(int a0)': an operator Python
      has no name for.
    - Qt's 'It &QVersionNumber::It::operator--()': an operator Python has no
      name for.
    - Qt's 'It QVersionNumber::It::operator--(int a0)': an operator Python
      has no name for.
    - Qt's 'QVersionNumber::It::~It()': the destructor: Python removes its
      C++ QVersionNumber::It by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QVersionNumber::It is created at the first use, not by
      'QVersionNumber::It(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QVersionNumber::It back gives a copy the ritual
      made for Python, in a new cute QVersionNumber::It.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QVersionNumber = WAIT['QVersionNumber']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QVersionNumber::It'

    #  Qt's '~QVersionNumber::It()'. Naming it makes this a value class:
    #  Python owns every C++ QVersionNumber::It behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14QVersionNumber2ItD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QVersionNumber::It, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    v = Field()
    i = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @v.GET
    def _getV(self) -> Optional[QVersionNumber]:
      """
      Reads Qt's data member 'const QVersionNumber * QVersionNumber::It::v'.
      """
      #  reads the data member const QVersionNumber * QVersionNumber::It::v
      address = self.uglySide.call('ritual_get_14QVersionNumber2It1v')
      return QVersionNumber._cuteAt(address)

    @i.GET
    def _getI(self) -> int:
      """
      Reads Qt's data member 'qsizetype QVersionNumber::It::i'.
      """
      #  reads the data member qsizetype QVersionNumber::It::i
      return self.uglySide.call('ritual_get_14QVersionNumber2It1i')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @v.SET
    def _setV(self, value: QVersionNumber) -> None:
      """
      Writes Qt's data member 'const QVersionNumber * QVersionNumber::It::v'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QVersionNumber, NoneType)):
        raise TypeException('v', value, QVersionNumber, NoneType)
      #  writes the data member const QVersionNumber * QVersionNumber::It::v
      self.uglySide.call(
          'ritual_set_14QVersionNumber2It1v', self._addressOf(value),
      )

    @i.SET
    def _setI(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype QVersionNumber::It::i'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('i', value, int)
      #  writes the data member qsizetype QVersionNumber::It::i
      self.uglySide.call('ritual_set_14QVersionNumber2It1i', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> It:
      """
      Gives a new QVersionNumber::It made by Qt's copy constructor: a C++
      QVersionNumber::It of its own, which Python owns, holding what this one
      holds.
      """
      return QVersionNumber.It(self)

    def __deepcopy__(self, memo: dict) -> It:
      """As '__copy__': C++ copies a QVersionNumber::It whole."""
      return QVersionNumber.It(self)

    @overload(THIS)
    def __eq__(self, rhs: QVersionNumber.It) -> bool:
      """
      Calls Qt's 'bool operator==(It lhs, It rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qversionnumber-it.html#operator==

      Parameters
      ----------

      rhs : QVersionNumber.It
        Passed on as a value: Qt reads the C++ QVersionNumber::It, which
        stays Python's own.
      """
      #  bool operator==(It lhs, It rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZeqN14QVersionNumber2ItES0_',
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
    def __ne__(self, rhs: QVersionNumber.It) -> bool:
      """
      Calls Qt's 'bool operator!=(It lhs, It rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qversionnumber-it.html#operator!=

      Parameters
      ----------

      rhs : QVersionNumber.It
        Passed on as a value: Qt reads the C++ QVersionNumber::It, which
        stays Python's own.
      """
      #  bool operator!=(It lhs, It rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZneN14QVersionNumber2ItES0_',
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
    def __lt__(self, rhs: QVersionNumber.It) -> bool:
      """
      Calls Qt's 'bool operator<(It lhs, It rhs)'.

      Qt's own words: https://doc.qt.io/qt-6/qversionnumber-it.html#operator<

      Parameters
      ----------

      rhs : QVersionNumber.It
        Passed on as a value: Qt reads the C++ QVersionNumber::It, which
        stays Python's own.
      """
      #  bool operator<(It lhs, It rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZltN14QVersionNumber2ItES0_',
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
    def __le__(self, rhs: QVersionNumber.It) -> bool:
      """
      Calls Qt's 'bool operator<=(It lhs, It rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qversionnumber-it.html#operator<=

      Parameters
      ----------

      rhs : QVersionNumber.It
        Passed on as a value: Qt reads the C++ QVersionNumber::It, which
        stays Python's own.
      """
      #  bool operator<=(It lhs, It rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZleN14QVersionNumber2ItES0_',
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
    def __gt__(self, rhs: QVersionNumber.It) -> bool:
      """
      Calls Qt's 'bool operator>(It lhs, It rhs)'.

      Qt's own words: https://doc.qt.io/qt-6/qversionnumber-it.html#operator>

      Parameters
      ----------

      rhs : QVersionNumber.It
        Passed on as a value: Qt reads the C++ QVersionNumber::It, which
        stays Python's own.
      """
      #  bool operator>(It lhs, It rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZgtN14QVersionNumber2ItES0_',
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
    def __ge__(self, rhs: QVersionNumber.It) -> bool:
      """
      Calls Qt's 'bool operator>=(It lhs, It rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qversionnumber-it.html#operator>=

      Parameters
      ----------

      rhs : QVersionNumber.It
        Passed on as a value: Qt reads the C++ QVersionNumber::It, which
        stays Python's own.
      """
      #  bool operator>=(It lhs, It rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZgeN14QVersionNumber2ItES0_',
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

    @overload(int)
    def __iadd__(self, n: int) -> QVersionNumber.It:
      """
      Calls Qt's 'It &QVersionNumber::It::operator+=(difference_type n)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qversionnumber-it.html#operator+=

      Parameters
      ----------

      n : int
        Passed on as it is.
      """
      #  It &QVersionNumber::It::operator+=(difference_type n)
      self.uglySide.call('ritual_ZN14QVersionNumber2ItpLEx', n)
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
    def __add__(self, n: int) -> QVersionNumber.It:
      """
      Calls Qt's 'It operator+(It it, difference_type n)'.

      Qt's own words: https://doc.qt.io/qt-6/qversionnumber-it.html#operator+

      Parameters
      ----------

      n : int
        Passed on as it is.

      Returns
      -------

      QVersionNumber.It
        A new cute QVersionNumber::It around the copy Qt gave back. Python
        owns it.
      """
      #  It operator+(It it, difference_type n)
      address = Rituals.callFrom(
          'QtCore', 'ritual_ZplN14QVersionNumber2ItEx',
          CuteMixin._valueOf(self), n,
      )
      return QVersionNumber.It._cuteOwning(address)

    @overload.fallback
    def __add__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __radd__(self, n: int) -> QVersionNumber.It:
      """
      Calls Qt's 'It operator+(difference_type n, It it)'.

      Qt's own words: https://doc.qt.io/qt-6/qversionnumber-it.html#operator+

      Parameters
      ----------

      n : int
        Passed on as it is.

      Returns
      -------

      QVersionNumber.It
        A new cute QVersionNumber::It around the copy Qt gave back. Python
        owns it.
      """
      #  It operator+(difference_type n, It it)
      address = Rituals.callFrom(
          'QtCore', 'ritual_ZplxN14QVersionNumber2ItE',
          n, CuteMixin._valueOf(self),
      )
      return QVersionNumber.It._cuteOwning(address)

    @overload.fallback
    def __radd__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __isub__(self, n: int) -> QVersionNumber.It:
      """
      Calls Qt's 'It &QVersionNumber::It::operator-=(difference_type n)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qversionnumber-it.html#operator-=

      Parameters
      ----------

      n : int
        Passed on as it is.
      """
      #  It &QVersionNumber::It::operator-=(difference_type n)
      self.uglySide.call('ritual_ZN14QVersionNumber2ItmIEx', n)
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
    def __sub__(self, n: int) -> QVersionNumber.It:
      """
      Calls Qt's 'It operator-(It it, difference_type n)'.

      Qt's own words: https://doc.qt.io/qt-6/qversionnumber-it.html#operator-

      Parameters
      ----------

      n : int
        Passed on as it is.

      Returns
      -------

      QVersionNumber.It
        A new cute QVersionNumber::It around the copy Qt gave back. Python
        owns it.
      """
      #  It operator-(It it, difference_type n)
      address = Rituals.callFrom(
          'QtCore', 'ritual_ZmiN14QVersionNumber2ItEx',
          CuteMixin._valueOf(self), n,
      )
      return QVersionNumber.It._cuteOwning(address)

    @overload(THIS)
    def __sub__(self, rhs: QVersionNumber.It) -> int:
      """
      Calls Qt's 'difference_type operator-(It lhs, It rhs)'.

      Qt's own words: https://doc.qt.io/qt-6/qversionnumber-it.html#operator-

      Parameters
      ----------

      rhs : QVersionNumber.It
        Passed on as a value: Qt reads the C++ QVersionNumber::It, which
        stays Python's own.
      """
      #  difference_type operator-(It lhs, It rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZmiN14QVersionNumber2ItES0_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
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
    def __getitem__(self, n: int) -> int:
      """
      Calls Qt's 'reference QVersionNumber::It::operator[](difference_type n)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qversionnumber-it.html#operator[]

      Parameters
      ----------

      n : int
        Passed on as it is.
      """
      #  reference QVersionNumber::It::operator[](difference_type n) const
      return self.uglySide.call('ritual_ZNK14QVersionNumber2ItixEx', n)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QVersionNumber, int)
    @overload(NoneType, int)
    def __init__(self, vn: Optional[QVersionNumber], idx: int) -> None:
      """
      Notes what was given, for Qt's 'QVersionNumber::It::It(const
      QVersionNumber *vn, qsizetype idx)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qversionnumber-it.html#It

      Parameters
      ----------

      vn : Optional[QVersionNumber]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      idx : int
        Passed on as it is.
      """
      #  QVersionNumber::It::It(const QVersionNumber *vn, qsizetype idx)
      self._noteCreation(QVersionNumber.It, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN14QVersionNumber2ItC1EPKS_x',
          self._addressOf(vn), idx,
      ))

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QVersionNumber::It::It()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qversionnumber-it.html#It
      """
      #  QVersionNumber::It::It()
      self._noteCreation(QVersionNumber.It, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN14QVersionNumber2ItC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QVersionNumber.It) -> None:
      """
      Notes what was given, for Qt's 'QVersionNumber::It::It(const
      QVersionNumber::It &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qversionnumber-it.html#It

      Parameters
      ----------

      other : QVersionNumber.It
        Passed on as a value: Qt reads the C++ QVersionNumber::It, which
        stays Python's own.
      """
      #  QVersionNumber::It::It(const QVersionNumber::It &other)
      self._noteCreation(QVersionNumber.It, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN14QVersionNumber2ItC1ERKS0_',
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

  class SegmentStorage(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QVersionNumber::SegmentStorage: a plain Python
    object standing in front of one C++ QVersionNumber::SegmentStorage.

    C++ hands a QVersionNumber::SegmentStorage around as a copy, so every C++
    QVersionNumber::SegmentStorage behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QVersionNumber::SegmentStorage that has a ritual
    and that Python can call so far, 11 names in all: 'setListData', 'swap',
    'isUsingPointer', 'size', 'setInlineSize', 'resize', 'at', 'setSegments',
    'dataFitsInline', 'setInlineData', 'setVector'. It can be made from
    Python, in 4 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'SegmentStorage &QVersionNumber::SegmentStorage::operator=(const
      SegmentStorage &other)': assignment: Python binds a name and has no
      operator for it.
    - Qt's 'QVersionNumber::SegmentStorage::SegmentStorage(SegmentStorage
      &&other)': takes a type Python has no way to hand over yet.
    - Qt's 'SegmentStorage
      &QVersionNumber::SegmentStorage::operator=(SegmentStorage &&other)':
      assignment: Python binds a name and has no operator for it.
    - Qt's 'QVersionNumber::SegmentStorage::SegmentStorage(QList<int>
      &&seg)': takes a type Python has no way to hand over yet.
    - Qt's 'void QVersionNumber::SegmentStorage::setListData(QList<int>
      &&seg)': takes a type Python has no way to hand over yet.
    - Qt's 'QVersionNumber::SegmentStorage::SegmentStorage(QSpan<const int>
      args)': takes a type Python has no way to hand over yet.
    - Qt's 'QVersionNumber::SegmentStorage::~SegmentStorage()': the
      destructor: Python removes its C++ QVersionNumber::SegmentStorage by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QVersionNumber::SegmentStorage is created at the first use, not
      by 'QVersionNumber::SegmentStorage(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QVersionNumber::SegmentStorage back gives a copy
      the ritual made for Python, in a new cute
      QVersionNumber::SegmentStorage.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(object, int)
    def dataFitsInline(data: object, len: int) -> bool:
      """
      Calls Qt's 'bool QVersionNumber::SegmentStorage::dataFitsInline(const
      int *data, qsizetype len)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qversionnumber-segmentstorage.html

      Parameters
      ----------

      data : object
        Memory Qt reads: any object with the buffer protocol, as bytes, a
        bytearray, a memoryview or an array.array. Qt is handed where it
        begins and reads as much as it needs, as in C++. A list or tuple of
        numbers is made into numbers as C has them for the call. An int is
        taken as an address and passed on as it is, and None as no address.

      len : int
        Passed on as it is.
      """
      #  bool QVersionNumber::SegmentStorage::dataFitsInline(const int *data,
      #      qsizetype len)
      data = CuteMixin._memoryOf(data, ctypes.c_int, False)
      return Rituals.callFrom(
          'QtCore',
          'ritual_ZN14QVersionNumber14SegmentStorage14dataFitsInlineEPKix',
          data[0], len,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QVersionNumber::SegmentStorage'

    #  Qt's '~QVersionNumber::SegmentStorage()'. Naming it makes this a value
    #  class: Python owns every C++ QVersionNumber::SegmentStorage behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14QVersionNumber14SegmentStorageD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def isUsingPointer(self) -> bool:
      """
      Calls Qt's 'bool QVersionNumber::SegmentStorage::isUsingPointer()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qversionnumber-segmentstorage.html
      """
      #  bool QVersionNumber::SegmentStorage::isUsingPointer() const
      return self.uglySide.call(
          'ritual_ZNK14QVersionNumber14SegmentStorage14isUsingPointerEv',
      )

    def size(self) -> int:
      """
      Calls Qt's 'qsizetype QVersionNumber::SegmentStorage::size() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qversionnumber-segmentstorage.html#size
      """
      #  qsizetype QVersionNumber::SegmentStorage::size() const
      return self.uglySide.call(
          'ritual_ZNK14QVersionNumber14SegmentStorage4sizeEv',
      )

    @overload(int)
    def at(self, index: int) -> int:
      """
      Calls Qt's 'int QVersionNumber::SegmentStorage::at(qsizetype index)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qversionnumber-segmentstorage.html#at

      Parameters
      ----------

      index : int
        Passed on as it is.
      """
      #  int QVersionNumber::SegmentStorage::at(qsizetype index) const
      return self.uglySide.call(
          'ritual_ZNK14QVersionNumber14SegmentStorage2atEx', index,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QList[int])
    def setListData(self, seg: QList[int]) -> None:
      """
      Calls Qt's 'void QVersionNumber::SegmentStorage::setListData(const
      QList<int> &seg)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qversionnumber-segmentstorage.html#setListData

      Parameters
      ----------

      seg : QList[int]
        Passed on as a list of Qt: Qt reads the C++ list, which stays
        Python's own. A list or tuple of Python is made into one first, and
        refused when an element does not fit.
      """
      #  void QVersionNumber::SegmentStorage::setListData(const QList<int>
      #      &seg)
      self.uglySide.call(
          'ritual_ZN14QVersionNumber14SegmentStorage11setListDataERK5QListI'
          'iE',
          self._valueOf(seg),
      )

    @overload(object, object)
    def setListData(self, first: object, last: object) -> None:
      """
      Calls Qt's 'void QVersionNumber::SegmentStorage::setListData(const int
      *first, const int *last)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qversionnumber-segmentstorage.html#setListData

      Parameters
      ----------

      first : object
        Memory Qt reads: any object with the buffer protocol, as bytes, a
        bytearray, a memoryview or an array.array. Qt is handed where it
        begins and reads as much as it needs, as in C++. A list or tuple of
        numbers is made into numbers as C has them for the call. An int is
        taken as an address and passed on as it is, and None as no address.

      last : object
        Memory Qt reads: any object with the buffer protocol, as bytes, a
        bytearray, a memoryview or an array.array. Qt is handed where it
        begins and reads as much as it needs, as in C++. A list or tuple of
        numbers is made into numbers as C has them for the call. An int is
        taken as an address and passed on as it is, and None as no address.
      """
      #  void QVersionNumber::SegmentStorage::setListData(const int *first,
      #      const int *last)
      first = self._memoryOf(first, ctypes.c_int, False)
      last = self._memoryOf(last, ctypes.c_int, False)
      self.uglySide.call(
          'ritual_ZN14QVersionNumber14SegmentStorage11setListDataEPKiS2_',
          first[0], last[0],
      )

    @overload(int)
    def setInlineSize(self, len: int) -> None:
      """
      Calls Qt's 'void
      QVersionNumber::SegmentStorage::setInlineSize(qsizetype len)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qversionnumber-segmentstorage.html#setInlineSize

      Parameters
      ----------

      len : int
        Passed on as it is.
      """
      #  void QVersionNumber::SegmentStorage::setInlineSize(qsizetype len)
      self.uglySide.call(
          'ritual_ZN14QVersionNumber14SegmentStorage13setInlineSizeEx', len,
      )

    @overload(int, int)
    @overload(int, int, int)
    @overload(int, int, int, int)
    def setSegments(
        self,
        len: int,
        maj: int,
        min: int = 0,
        mic: int = 0,
    ) -> None:
      """
      Calls Qt's 'void QVersionNumber::SegmentStorage::setSegments(int len,
      int maj, int min, int mic)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qversionnumber-segmentstorage.html#setSegments

      Parameters
      ----------

      len : int
        Passed on as it is.

      maj : int
        Passed on as it is.

      min : int
        Passed on as it is. May be left out, as in Qt: it is then 0.

      mic : int
        Passed on as it is. May be left out, as in Qt: it is then 0.
      """
      #  void QVersionNumber::SegmentStorage::setSegments(int len, int maj,
      #      int min, int mic)
      self.uglySide.call(
          'ritual_ZN14QVersionNumber14SegmentStorage11setSegmentsEiiii',
          len, maj, min, mic,
      )

    @overload(object, int)
    def setInlineData(self, data: object, len: int) -> None:
      """
      Calls Qt's 'void QVersionNumber::SegmentStorage::setInlineData(const
      int *data, qsizetype len)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qversionnumber-segmentstorage.html#setInlineData

      Parameters
      ----------

      data : object
        Memory Qt reads: any object with the buffer protocol, as bytes, a
        bytearray, a memoryview or an array.array. Qt is handed where it
        begins and reads as much as it needs, as in C++. A list or tuple of
        numbers is made into numbers as C has them for the call. An int is
        taken as an address and passed on as it is, and None as no address.

      len : int
        Passed on as it is.
      """
      #  void QVersionNumber::SegmentStorage::setInlineData(const int *data,
      #      qsizetype len)
      data = self._memoryOf(data, ctypes.c_int, False)
      self.uglySide.call(
          'ritual_ZN14QVersionNumber14SegmentStorage13setInlineDataEPKix',
          data[0], len,
      )

    @overload(int, int, int, int)
    def setVector(self, len: int, maj: int, min: int, mic: int) -> None:
      """
      Calls Qt's 'void QVersionNumber::SegmentStorage::setVector(int len, int
      maj, int min, int mic)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qversionnumber-segmentstorage.html#setVector

      Parameters
      ----------

      len : int
        Passed on as it is.

      maj : int
        Passed on as it is.

      min : int
        Passed on as it is.

      mic : int
        Passed on as it is.
      """
      #  void QVersionNumber::SegmentStorage::setVector(int len, int maj, int
      #      min, int mic)
      self.uglySide.call(
          'ritual_ZN14QVersionNumber14SegmentStorage9setVectorEiiii',
          len, maj, min, mic,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SegmentStorage:
      """
      Gives a new QVersionNumber::SegmentStorage made by Qt's copy
      constructor: a C++ QVersionNumber::SegmentStorage of its own, which
      Python owns, holding what this one holds.
      """
      return QVersionNumber.SegmentStorage(self)

    def __deepcopy__(self, memo: dict) -> SegmentStorage:
      """As '__copy__': C++ copies a QVersionNumber::SegmentStorage whole."""
      return QVersionNumber.SegmentStorage(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QVersionNumber::SegmentStorage::SegmentStorage()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qversionnumber-segmentstorage.html
      """
      #  QVersionNumber::SegmentStorage::SegmentStorage()
      self._noteCreation(
          QVersionNumber.SegmentStorage, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN14QVersionNumber14SegmentStorageC1Ev',
          ))

    @overload(QList[int])
    def __init__(self, seg: QList[int]) -> None:
      """
      Notes what was given, for Qt's
      'QVersionNumber::SegmentStorage::SegmentStorage(const QList<int>
      &seg)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qversionnumber-segmentstorage.html

      Parameters
      ----------

      seg : QList[int]
        Passed on as a list of Qt: Qt reads the C++ list, which stays
        Python's own. A list or tuple of Python is made into one first, and
        refused when an element does not fit.
      """
      #  QVersionNumber::SegmentStorage::SegmentStorage(const QList<int>
      #      &seg)
      self._noteCreation(
          QVersionNumber.SegmentStorage, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN14QVersionNumber14SegmentStorageC1ERK5QListIiE',
              self._valueOf(seg),
          ))

    @overload(THIS)
    def __init__(self, other: QVersionNumber.SegmentStorage) -> None:
      """
      Notes what was given, for Qt's
      'QVersionNumber::SegmentStorage::SegmentStorage(const SegmentStorage
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qversionnumber-segmentstorage.html

      Parameters
      ----------

      other : QVersionNumber.SegmentStorage
        Passed on as a value: Qt reads the C++
        QVersionNumber::SegmentStorage, which stays Python's own.
      """
      #  QVersionNumber::SegmentStorage::SegmentStorage(const SegmentStorage
      #      &other)
      self._noteCreation(
          QVersionNumber.SegmentStorage, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN14QVersionNumber14SegmentStorageC1ERKS0_',
              self._valueOf(other),
          ))

    @overload(object, object)
    def __init__(self, first: object, last: object) -> None:
      """
      Notes what was given, for Qt's
      'QVersionNumber::SegmentStorage::SegmentStorage(const int *first, const
      int *last)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qversionnumber-segmentstorage.html

      Parameters
      ----------

      first : object
        Memory Qt reads: any object with the buffer protocol, as bytes, a
        bytearray, a memoryview or an array.array. Qt is handed where it
        begins and reads as much as it needs, as in C++. A list or tuple of
        numbers is made into numbers as C has them for the call. An int is
        taken as an address and passed on as it is, and None as no address.

      last : object
        Memory Qt reads: any object with the buffer protocol, as bytes, a
        bytearray, a memoryview or an array.array. Qt is handed where it
        begins and reads as much as it needs, as in C++. A list or tuple of
        numbers is made into numbers as C has them for the call. An int is
        taken as an address and passed on as it is, and None as no address.
      """
      #  QVersionNumber::SegmentStorage::SegmentStorage(const int *first,
      #      const int *last)
      first = self._memoryOf(first, ctypes.c_int, False)
      last = self._memoryOf(last, ctypes.c_int, False)
      self._noteCreation(
          QVersionNumber.SegmentStorage, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN14QVersionNumber14SegmentStorageC1EPKiS2_',
              first[0], last[0],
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

    @overload(THIS)
    def swap(self, other: QVersionNumber.SegmentStorage) -> None:
      """
      Calls Qt's 'void QVersionNumber::SegmentStorage::swap(SegmentStorage
      &other)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qversionnumber-segmentstorage.html#swap

      Parameters
      ----------

      other : QVersionNumber.SegmentStorage
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.
      """
      #  void QVersionNumber::SegmentStorage::swap(SegmentStorage &other)
      self.uglySide.call(
          'ritual_ZN14QVersionNumber14SegmentStorage4swapERS0_',
          self._addressOf(other),
      )

    @overload(int)
    def resize(self, len: int) -> None:
      """
      Calls Qt's 'void QVersionNumber::SegmentStorage::resize(qsizetype
      len)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qversionnumber-segmentstorage.html#resize

      Parameters
      ----------

      len : int
        Passed on as it is.
      """
      #  void QVersionNumber::SegmentStorage::resize(qsizetype len)
      self.uglySide.call(
          'ritual_ZN14QVersionNumber14SegmentStorage6resizeEx', len,
      )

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

  @staticmethod
  def begin(*__, **_) -> Never:
    """
    Qt's 'const_iterator QVersionNumber::begin() const': gives an iterator of
    C++, 'QVersionNumber::const_iterator', which has no cute class:
    '__iter__' goes through the elements where the class has 'at' and 'size'.
    """
    raise NotImplementedError(
        "'QVersionNumber.begin' has no cute function yet. Qt's "
        "'const_iterator QVersionNumber::begin() const': gives an iterator "
        "of C++, 'QVersionNumber::const_iterator', which has no cute class: "
        "'__iter__' goes through the elements where the class has 'at' and "
        "'size'.")

  @staticmethod
  def cbegin(*__, **_) -> Never:
    """
    Qt's 'const_iterator QVersionNumber::cbegin() const': gives an iterator
    of C++, 'QVersionNumber::const_iterator', which has no cute class:
    '__iter__' goes through the elements where the class has 'at' and 'size'.
    """
    raise NotImplementedError(
        "'QVersionNumber.cbegin' has no cute function yet. Qt's "
        "'const_iterator QVersionNumber::cbegin() const': gives an iterator "
        "of C++, 'QVersionNumber::const_iterator', which has no cute class: "
        "'__iter__' goes through the elements where the class has 'at' and "
        "'size'.")

  @staticmethod
  def cend(*__, **_) -> Never:
    """
    Qt's 'const_iterator QVersionNumber::cend() const': gives an iterator of
    C++, 'QVersionNumber::const_iterator', which has no cute class:
    '__iter__' goes through the elements where the class has 'at' and 'size'.
    """
    raise NotImplementedError(
        "'QVersionNumber.cend' has no cute function yet. Qt's "
        "'const_iterator QVersionNumber::cend() const': gives an iterator "
        "of C++, 'QVersionNumber::const_iterator', which has no cute class: "
        "'__iter__' goes through the elements where the class has 'at' and "
        "'size'.")

  @staticmethod
  def constBegin(*__, **_) -> Never:
    """
    Qt's 'const_iterator QVersionNumber::constBegin() const': gives an
    iterator of C++, 'QVersionNumber::const_iterator', which has no cute
    class: '__iter__' goes through the elements where the class has 'at' and
    'size'.
    """
    raise NotImplementedError(
        "'QVersionNumber.constBegin' has no cute function yet. Qt's "
        "'const_iterator QVersionNumber::constBegin() const': gives an "
        "iterator of C++, 'QVersionNumber::const_iterator', which has no "
        "cute class: '__iter__' goes through the elements where the class "
        "has 'at' and 'size'.")

  @staticmethod
  def constEnd(*__, **_) -> Never:
    """
    Qt's 'const_iterator QVersionNumber::constEnd() const': gives an iterator
    of C++, 'QVersionNumber::const_iterator', which has no cute class:
    '__iter__' goes through the elements where the class has 'at' and 'size'.
    """
    raise NotImplementedError(
        "'QVersionNumber.constEnd' has no cute function yet. Qt's "
        "'const_iterator QVersionNumber::constEnd() const': gives an "
        "iterator of C++, 'QVersionNumber::const_iterator', which has no "
        "cute class: '__iter__' goes through the elements where the class "
        "has 'at' and 'size'.")

  @staticmethod
  def crbegin(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QVersionNumber::crbegin() const': gives an
    iterator of C++, 'QVersionNumber::const_reverse_iterator', which has no
    cute class: '__iter__' goes through the elements where the class has 'at'
    and 'size'.
    """
    raise NotImplementedError(
        "'QVersionNumber.crbegin' has no cute function yet. Qt's "
        "'const_reverse_iterator QVersionNumber::crbegin() const': gives an "
        "iterator of C++, 'QVersionNumber::const_reverse_iterator', which "
        "has no cute class: '__iter__' goes through the elements where the "
        "class has 'at' and 'size'.")

  @staticmethod
  def crend(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QVersionNumber::crend() const': gives an
    iterator of C++, 'QVersionNumber::const_reverse_iterator', which has no
    cute class: '__iter__' goes through the elements where the class has 'at'
    and 'size'.
    """
    raise NotImplementedError(
        "'QVersionNumber.crend' has no cute function yet. Qt's "
        "'const_reverse_iterator QVersionNumber::crend() const': gives an "
        "iterator of C++, 'QVersionNumber::const_reverse_iterator', which "
        "has no cute class: '__iter__' goes through the elements where the "
        "class has 'at' and 'size'.")

  @staticmethod
  def end(*__, **_) -> Never:
    """
    Qt's 'const_iterator QVersionNumber::end() const': gives an iterator of
    C++, 'QVersionNumber::const_iterator', which has no cute class:
    '__iter__' goes through the elements where the class has 'at' and 'size'.
    """
    raise NotImplementedError(
        "'QVersionNumber.end' has no cute function yet. Qt's "
        "'const_iterator QVersionNumber::end() const': gives an iterator of "
        "C++, 'QVersionNumber::const_iterator', which has no cute class: "
        "'__iter__' goes through the elements where the class has 'at' and "
        "'size'.")

  @staticmethod
  def rbegin(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QVersionNumber::rbegin() const': gives an
    iterator of C++, 'QVersionNumber::const_reverse_iterator', which has no
    cute class: '__iter__' goes through the elements where the class has 'at'
    and 'size'.
    """
    raise NotImplementedError(
        "'QVersionNumber.rbegin' has no cute function yet. Qt's "
        "'const_reverse_iterator QVersionNumber::rbegin() const': gives an "
        "iterator of C++, 'QVersionNumber::const_reverse_iterator', which "
        "has no cute class: '__iter__' goes through the elements where the "
        "class has 'at' and 'size'.")

  @staticmethod
  def rend(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QVersionNumber::rend() const': gives an
    iterator of C++, 'QVersionNumber::const_reverse_iterator', which has no
    cute class: '__iter__' goes through the elements where the class has 'at'
    and 'size'.
    """
    raise NotImplementedError(
        "'QVersionNumber.rend' has no cute function yet. Qt's "
        "'const_reverse_iterator QVersionNumber::rend() const': gives an "
        "iterator of C++, 'QVersionNumber::const_reverse_iterator', which "
        "has no cute class: '__iter__' goes through the elements where the "
        "class has 'at' and 'size'.")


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
