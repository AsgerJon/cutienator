"""
QScxmlExecutableContent::StateTable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QScxmlExecutableContent::StateTable to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class StateTable(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScxmlExecutableContent::StateTable: a plain Python
  object standing in front of one C++ QScxmlExecutableContent::StateTable.

  C++ hands a QScxmlExecutableContent::StateTable around as a copy, so every
  C++ QScxmlExecutableContent::StateTable behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QScxmlExecutableContent::StateTable that has a
  ritual and that Python can call so far, 3 names in all: 'state',
  'transition', 'array'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QScxmlExecutableContent::StateTable
  that Python can read are attributes, 12 in all: 'version', 'name',
  'childStates', 'initialTransition', 'initialSetup', 'maxServiceId',
  'stateOffset', 'stateCount', 'transitionOffset', 'transitionCount',
  'arrayOffset', 'arraySize'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScxmlExecutableContent::StateTable::~StateTable()': the
    destructor: Python removes its C++ QScxmlExecutableContent::StateTable by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QScxmlExecutableContent::StateTable is created at the first use,
    not by 'QScxmlExecutableContent::StateTable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScxmlExecutableContent::StateTable back gives a copy
    the ritual made for Python, in a new cute
    QScxmlExecutableContent::StateTable.
  """

  #  The classes Qt writes inside QScxmlExecutableContent::StateTable, each a
  #  class in here as in C++.

  class Array(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QScxmlExecutableContent::StateTable::Array: a plain
    Python object standing in front of one C++
    QScxmlExecutableContent::StateTable::Array.

    C++ hands a QScxmlExecutableContent::StateTable::Array around as a copy,
    so every C++ QScxmlExecutableContent::StateTable::Array behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QScxmlExecutableContent::StateTable::Array that
    has a ritual and that Python can call so far, 5 names in all: 'size',
    'isValid', '__getitem__', 'begin', 'end'. It can be made from Python, in
    2 ways; see '__init__'. The data members of Qt's
    QScxmlExecutableContent::StateTable::Array that Python can read are
    attributes, 1 in all: 'start'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QScxmlExecutableContent::StateTable::Array::~Array()': the
      destructor: Python removes its C++
      QScxmlExecutableContent::StateTable::Array by it, and has no other use
      for it.
    - Qt's 'writes the data member const int *
      QScxmlExecutableContent::StateTable::Array::start': a data member of a
      type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QScxmlExecutableContent::StateTable::Array is created at the
      first use, not by 'QScxmlExecutableContent::StateTable::Array(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QScxmlExecutableContent::StateTable::Array back
      gives a copy the ritual made for Python, in a new cute
      QScxmlExecutableContent::StateTable::Array.
    """

    #  The classes Qt writes inside
    #  QScxmlExecutableContent::StateTable::Array, each a class in here as in
    #  C++.

    class const_iterator(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's
      QScxmlExecutableContent::StateTable::Array::const_iterator: a plain
      Python object standing in front of one C++
      QScxmlExecutableContent::StateTable::Array::const_iterator.

      C++ hands a QScxmlExecutableContent::StateTable::Array::const_iterator
      around as a copy, so every C++
      QScxmlExecutableContent::StateTable::Array::const_iterator behind a
      cute one is Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      Every function of Qt's
      QScxmlExecutableContent::StateTable::Array::const_iterator that has a
      ritual and that Python can call so far, 2 names in all: '__eq__',
      '__ne__'. It can be made from Python, in 1 way; see '__init__'. The
      data members of Qt's
      QScxmlExecutableContent::StateTable::Array::const_iterator that Python
      can read are attributes, 1 in all: 'pos'; see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QScxmlExecutableContent::StateTable::Array::const_iterator::
        const_iterator(const Array &a, int pos)': names a class it is written
        two deep inside.
      - Qt's 'const_iterator
        &QScxmlExecutableContent::StateTable::Array::const_iterator::
        operator++()': an operator Python has no name for.
      - Qt's 'int
        QScxmlExecutableContent::StateTable::Array::const_iterator::
        operator*() const': an operator Python has no name for.
      - Qt's 'QScxmlExecutableContent::StateTable::Array::const_iterator::
        ~const_iterator()': the destructor: Python removes its C++
        QScxmlExecutableContent::StateTable::Array::const_iterator by it, and
        has no other use for it.
      - Qt's 'reads the data member const Array &
        QScxmlExecutableContent::StateTable::Array::const_iterator::a': gives
        a class it is written two deep inside.

      What to expect
      --------------

      - The C++ QScxmlExecutableContent::StateTable::Array::const_iterator is
        created at the first use, not by
        'QScxmlExecutableContent::StateTable::Array::const_iterator(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a
        QScxmlExecutableContent::StateTable::Array::const_iterator back gives
        a copy the ritual made for Python, in a new cute
        QScxmlExecutableContent::StateTable::Array::const_iterator.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QScxmlExecutableContent::StateTable::Array::const_iterator'

      #  Qt's
      #  '~QScxmlExecutableContent::StateTable::Array::const_iterator()'.
      #  Naming it makes this a value class: Python owns every C++
      #  QScxmlExecutableContent::StateTable::Array::const_iterator behind a
      #  cute one, and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN23QScxmlExecutableContent10StateTable5Array14const_iteratorD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QScxmlExecutableContent::StateTable::Array::const_iterator, each
      #  read and written by rituals of its own. A member that is a value of
      #  a class is read in place: what reading it gives stands for the
      #  member itself, so a change made through it changes this object, as
      #  in C++. One that cannot be changed has no function writing it, and
      #  writing it is refused.
      pos = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @pos.GET
      def _getPos(self) -> int:
        """
        Reads Qt's data member 'int
        QScxmlExecutableContent::StateTable::Array::const_iterator::pos'.
        """
        #  reads the data member int
        #      QScxmlExecutableContent::StateTable::Array::const_iterator::
        #      pos
        return self.uglySide.call(
            'ritual_get_23QScxmlExecutableContent10StateTable5Array14const_'
            'iterator3pos',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @pos.SET
      def _setPos(self, value: int) -> None:
        """
        Writes Qt's data member 'int
        QScxmlExecutableContent::StateTable::Array::const_iterator::pos'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('pos', value, int)
        #  writes the data member int
        #      QScxmlExecutableContent::StateTable::Array::const_iterator::
        #      pos
        self.uglySide.call(
            'ritual_set_23QScxmlExecutableContent10StateTable5Array14const_'
            'iterator3pos',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> const_iterator:
        """
        Gives a new
        QScxmlExecutableContent::StateTable::Array::const_iterator made by
        Qt's copy constructor: a C++
        QScxmlExecutableContent::StateTable::Array::const_iterator of its
        own, which Python owns, holding what this one holds.
        """
        return StateTable.Array.const_iterator(self)

      def __deepcopy__(self, memo: dict) -> const_iterator:
        """As '__copy__': C++ copies a QScxmlExecutableContent::StateTable::Array::const_iterator whole."""
        return StateTable.Array.const_iterator(self)

      @overload(THIS)
      def __eq__(self, other: StateTable.Array.const_iterator) -> bool:
        """
        Calls Qt's 'bool
        QScxmlExecutableContent::StateTable::Array::const_iterator::
        operator==(const const_iterator &other) const'.

        Qt's own words:
        https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable-array-const_iterator.html

        Parameters
        ----------

        other : StateTable.Array.const_iterator
          Passed on as a value: Qt reads the C++
          QScxmlExecutableContent::StateTable::Array::const_iterator, which
          stays Python's own.
        """
        #  bool QScxmlExecutableContent::StateTable::Array::const_iterator::
        #      operator==(const const_iterator &other) const
        return self.uglySide.call(
            'ritual_ZNK23QScxmlExecutableContent10StateTable5Array14const_i'
            'teratoreqERKS2_',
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
      def __ne__(self, other: StateTable.Array.const_iterator) -> bool:
        """
        Calls Qt's 'bool
        QScxmlExecutableContent::StateTable::Array::const_iterator::
        operator!=(const StateTable::Array::const_iterator &other)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable-array-const_iterator.html

        Parameters
        ----------

        other : StateTable.Array.const_iterator
          Passed on as a value: Qt reads the C++
          QScxmlExecutableContent::StateTable::Array::const_iterator, which
          stays Python's own.
        """
        #  bool QScxmlExecutableContent::StateTable::Array::const_iterator::
        #      operator!=(const StateTable::Array::const_iterator &other)
        return self.uglySide.call(
            'ritual_ZN23QScxmlExecutableContent10StateTable5Array14const_it'
            'eratorneERKS2_',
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

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload(THIS)
      def __init__(self, other: StateTable.Array.const_iterator) -> None:
        """
        Notes what was given, for Qt's
        'QScxmlExecutableContent::StateTable::Array::const_iterator::
        const_iterator(const
        QScxmlExecutableContent::StateTable::Array::const_iterator &other)',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable-array-const_iterator.html

        Parameters
        ----------

        other : StateTable.Array.const_iterator
          Passed on as a value: Qt reads the C++
          QScxmlExecutableContent::StateTable::Array::const_iterator, which
          stays Python's own.
        """
        #  QScxmlExecutableContent::StateTable::Array::const_iterator::
        #      const_iterator(const
        #      QScxmlExecutableContent::StateTable::Array::const_iterator
        #      &other)
        self._noteCreation(
            StateTable.Array.const_iterator, lambda: Rituals.callFrom(
                'QtScxml',
                'ritual_ZN23QScxmlExecutableContent10StateTable5Array14cons'
                't_iteratorC1ERKS2_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QScxmlExecutableContent::StateTable::Array'

    #  Qt's '~QScxmlExecutableContent::StateTable::Array()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QScxmlExecutableContent::StateTable::Array behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN23QScxmlExecutableContent10StateTable5ArrayD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QScxmlExecutableContent::StateTable::Array,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    start = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @start.GET
    def _getStart(self) -> Optional[int]:
      """
      Reads Qt's data member 'const int *
      QScxmlExecutableContent::StateTable::Array::start'.
      """
      #  reads the data member const int *
      #      QScxmlExecutableContent::StateTable::Array::start
      return self.uglySide.call(
          'ritual_get_23QScxmlExecutableContent10StateTable5Array5start',
      )

    def size(self) -> int:
      """
      Calls Qt's 'int QScxmlExecutableContent::StateTable::Array::size()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable-array.html
      """
      #  int QScxmlExecutableContent::StateTable::Array::size() const
      return self.uglySide.call(
          'ritual_ZNK23QScxmlExecutableContent10StateTable5Array4sizeEv',
      )

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QScxmlExecutableContent::StateTable::Array::isValid()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable-array.html
      """
      #  bool QScxmlExecutableContent::StateTable::Array::isValid() const
      return self.uglySide.call(
          'ritual_ZNK23QScxmlExecutableContent10StateTable5Array7isValidEv',
      )

    def begin(self) -> const_iterator:
      """
      Calls Qt's 'const_iterator
      QScxmlExecutableContent::StateTable::Array::begin() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable-array.html

      Returns
      -------

      const_iterator
        A new cute QScxmlExecutableContent::StateTable::Array::const_iterator
        around the copy Qt gave back. Python owns it.
      """
      #  const_iterator QScxmlExecutableContent::StateTable::Array::begin()
      #      const
      address = self.uglySide.call(
          'ritual_ZNK23QScxmlExecutableContent10StateTable5Array5beginEv',
      )
      return QScxmlExecutableContent.StateTable.Array.const_iterator._cuteOwning(address)

    def end(self) -> const_iterator:
      """
      Calls Qt's 'const_iterator
      QScxmlExecutableContent::StateTable::Array::end() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable-array.html

      Returns
      -------

      const_iterator
        A new cute QScxmlExecutableContent::StateTable::Array::const_iterator
        around the copy Qt gave back. Python owns it.
      """
      #  const_iterator QScxmlExecutableContent::StateTable::Array::end()
      #      const
      address = self.uglySide.call(
          'ritual_ZNK23QScxmlExecutableContent10StateTable5Array3endEv',
      )
      return QScxmlExecutableContent.StateTable.Array.const_iterator._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Array:
      """
      Gives a new QScxmlExecutableContent::StateTable::Array made by Qt's
      copy constructor: a C++ QScxmlExecutableContent::StateTable::Array of
      its own, which Python owns, holding what this one holds.
      """
      return StateTable.Array(self)

    def __deepcopy__(self, memo: dict) -> Array:
      """As '__copy__': C++ copies a QScxmlExecutableContent::StateTable::Array whole."""
      return StateTable.Array(self)

    @overload(int)
    def __getitem__(self, idx: int) -> int:
      """
      Calls Qt's 'int
      QScxmlExecutableContent::StateTable::Array::operator[](int idx) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable-array.html

      Parameters
      ----------

      idx : int
        Passed on as it is.
      """
      #  int QScxmlExecutableContent::StateTable::Array::operator[](int idx)
      #      const
      return self.uglySide.call(
          'ritual_ZNK23QScxmlExecutableContent10StateTable5ArrayixEi', idx,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: StateTable.Array) -> None:
      """
      Notes what was given, for Qt's
      'QScxmlExecutableContent::StateTable::Array::Array(const
      QScxmlExecutableContent::StateTable::Array &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable-array.html

      Parameters
      ----------

      other : StateTable.Array
        Passed on as a value: Qt reads the C++
        QScxmlExecutableContent::StateTable::Array, which stays Python's own.
      """
      #  QScxmlExecutableContent::StateTable::Array::Array(const
      #      QScxmlExecutableContent::StateTable::Array &other)
      self._noteCreation(StateTable.Array, lambda: Rituals.callFrom(
          'QtScxml',
          'ritual_ZN23QScxmlExecutableContent10StateTable5ArrayC1ERKS1_',
          self._valueOf(other),
      ))

    @overload(object)
    def __init__(self, start: object) -> None:
      """
      Notes what was given, for Qt's
      'QScxmlExecutableContent::StateTable::Array::Array(const int *start)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable-array.html

      Parameters
      ----------

      start : object
        Memory Qt reads: any object with the buffer protocol, as bytes, a
        bytearray, a memoryview or an array.array. Qt is handed where it
        begins and reads as much as it needs, as in C++. A list or tuple of
        numbers is made into numbers as C has them for the call. An int is
        taken as an address and passed on as it is, and None as no address.
      """
      #  QScxmlExecutableContent::StateTable::Array::Array(const int *start)
      start = self._memoryOf(start, ctypes.c_int, False)
      self._noteCreation(StateTable.Array, lambda: Rituals.callFrom(
          'QtScxml',
          'ritual_ZN23QScxmlExecutableContent10StateTable5ArrayC1EPKi',
          start[0],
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

  class State(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QScxmlExecutableContent::StateTable::State: a plain
    Python object standing in front of one C++
    QScxmlExecutableContent::StateTable::State.

    C++ hands a QScxmlExecutableContent::StateTable::State around as a copy,
    so every C++ QScxmlExecutableContent::StateTable::State behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QScxmlExecutableContent::StateTable::State that
    has a ritual and that Python can call so far, 5 names in all: 'isAtomic',
    'isCompound', 'parentIsScxmlElement', 'isHistoryState', 'isParallel'. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QScxmlExecutableContent::StateTable::State that Python can read are
    attributes, 10 in all: 'name', 'parent', 'initialTransition',
    'initInstructions', 'entryInstructions', 'exitInstructions', 'doneData',
    'childStates', 'transitions', 'serviceFactoryIds'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QScxmlExecutableContent::StateTable::State::~State()': the
      destructor: Python removes its C++
      QScxmlExecutableContent::StateTable::State by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QScxmlExecutableContent::StateTable::State is created at the
      first use, not by 'QScxmlExecutableContent::StateTable::State(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QScxmlExecutableContent::StateTable::State back
      gives a copy the ritual made for Python, in a new cute
      QScxmlExecutableContent::StateTable::State.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QScxmlExecutableContent::StateTable::State'

    #  Qt's '~QScxmlExecutableContent::StateTable::State()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QScxmlExecutableContent::StateTable::State behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN23QScxmlExecutableContent10StateTable5StateD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QScxmlExecutableContent::StateTable::State,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    name = Field()
    parent = Field()
    initialTransition = Field()
    initInstructions = Field()
    entryInstructions = Field()
    exitInstructions = Field()
    doneData = Field()
    childStates = Field()
    transitions = Field()
    serviceFactoryIds = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> int:
      """
      Reads Qt's data member 'int
      QScxmlExecutableContent::StateTable::State::name'.
      """
      #  reads the data member int
      #      QScxmlExecutableContent::StateTable::State::name
      return self.uglySide.call(
          'ritual_get_23QScxmlExecutableContent10StateTable5State4name',
      )

    @parent.GET
    def _getParent(self) -> int:
      """
      Reads Qt's data member 'int
      QScxmlExecutableContent::StateTable::State::parent'.
      """
      #  reads the data member int
      #      QScxmlExecutableContent::StateTable::State::parent
      return self.uglySide.call(
          'ritual_get_23QScxmlExecutableContent10StateTable5State6parent',
      )

    @initialTransition.GET
    def _getInitialTransition(self) -> int:
      """
      Reads Qt's data member 'int
      QScxmlExecutableContent::StateTable::State::initialTransition'.
      """
      #  reads the data member int
      #      QScxmlExecutableContent::StateTable::State::initialTransition
      return self.uglySide.call(
          'ritual_get_23QScxmlExecutableContent10StateTable5State17initialT'
          'ransition',
      )

    @initInstructions.GET
    def _getInitInstructions(self) -> int:
      """
      Reads Qt's data member 'int
      QScxmlExecutableContent::StateTable::State::initInstructions'.
      """
      #  reads the data member int
      #      QScxmlExecutableContent::StateTable::State::initInstructions
      return self.uglySide.call(
          'ritual_get_23QScxmlExecutableContent10StateTable5State16initInst'
          'ructions',
      )

    @entryInstructions.GET
    def _getEntryInstructions(self) -> int:
      """
      Reads Qt's data member 'int
      QScxmlExecutableContent::StateTable::State::entryInstructions'.
      """
      #  reads the data member int
      #      QScxmlExecutableContent::StateTable::State::entryInstructions
      return self.uglySide.call(
          'ritual_get_23QScxmlExecutableContent10StateTable5State17entryIns'
          'tructions',
      )

    @exitInstructions.GET
    def _getExitInstructions(self) -> int:
      """
      Reads Qt's data member 'int
      QScxmlExecutableContent::StateTable::State::exitInstructions'.
      """
      #  reads the data member int
      #      QScxmlExecutableContent::StateTable::State::exitInstructions
      return self.uglySide.call(
          'ritual_get_23QScxmlExecutableContent10StateTable5State16exitInst'
          'ructions',
      )

    @doneData.GET
    def _getDoneData(self) -> int:
      """
      Reads Qt's data member 'int
      QScxmlExecutableContent::StateTable::State::doneData'.
      """
      #  reads the data member int
      #      QScxmlExecutableContent::StateTable::State::doneData
      return self.uglySide.call(
          'ritual_get_23QScxmlExecutableContent10StateTable5State8doneData',
      )

    @childStates.GET
    def _getChildStates(self) -> int:
      """
      Reads Qt's data member 'int
      QScxmlExecutableContent::StateTable::State::childStates'.
      """
      #  reads the data member int
      #      QScxmlExecutableContent::StateTable::State::childStates
      return self.uglySide.call(
          'ritual_get_23QScxmlExecutableContent10StateTable5State11childSta'
          'tes',
      )

    @transitions.GET
    def _getTransitions(self) -> int:
      """
      Reads Qt's data member 'int
      QScxmlExecutableContent::StateTable::State::transitions'.
      """
      #  reads the data member int
      #      QScxmlExecutableContent::StateTable::State::transitions
      return self.uglySide.call(
          'ritual_get_23QScxmlExecutableContent10StateTable5State11transiti'
          'ons',
      )

    @serviceFactoryIds.GET
    def _getServiceFactoryIds(self) -> int:
      """
      Reads Qt's data member 'int
      QScxmlExecutableContent::StateTable::State::serviceFactoryIds'.
      """
      #  reads the data member int
      #      QScxmlExecutableContent::StateTable::State::serviceFactoryIds
      return self.uglySide.call(
          'ritual_get_23QScxmlExecutableContent10StateTable5State17serviceF'
          'actoryIds',
      )

    def isAtomic(self) -> bool:
      """
      Calls Qt's 'bool QScxmlExecutableContent::StateTable::State::isAtomic()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable-state.html
      """
      #  bool QScxmlExecutableContent::StateTable::State::isAtomic() const
      return self.uglySide.call(
          'ritual_ZNK23QScxmlExecutableContent10StateTable5State8isAtomicEv',
      )

    def isCompound(self) -> bool:
      """
      Calls Qt's 'bool
      QScxmlExecutableContent::StateTable::State::isCompound() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable-state.html
      """
      #  bool QScxmlExecutableContent::StateTable::State::isCompound() const
      return self.uglySide.call(
          'ritual_ZNK23QScxmlExecutableContent10StateTable5State10isCompoun'
          'dEv',
      )

    def parentIsScxmlElement(self) -> bool:
      """
      Calls Qt's 'bool
      QScxmlExecutableContent::StateTable::State::parentIsScxmlElement()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable-state.html
      """
      #  bool QScxmlExecutableContent::StateTable::State::
      #      parentIsScxmlElement() const
      return self.uglySide.call(
          'ritual_ZNK23QScxmlExecutableContent10StateTable5State20parentIsS'
          'cxmlElementEv',
      )

    def isHistoryState(self) -> bool:
      """
      Calls Qt's 'bool
      QScxmlExecutableContent::StateTable::State::isHistoryState() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable-state.html
      """
      #  bool QScxmlExecutableContent::StateTable::State::isHistoryState()
      #      const
      return self.uglySide.call(
          'ritual_ZNK23QScxmlExecutableContent10StateTable5State14isHistory'
          'StateEv',
      )

    def isParallel(self) -> bool:
      """
      Calls Qt's 'bool
      QScxmlExecutableContent::StateTable::State::isParallel() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable-state.html
      """
      #  bool QScxmlExecutableContent::StateTable::State::isParallel() const
      return self.uglySide.call(
          'ritual_ZNK23QScxmlExecutableContent10StateTable5State10isParalle'
          'lEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QScxmlExecutableContent::StateTable::State::name'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('name', value, int)
      #  writes the data member int
      #      QScxmlExecutableContent::StateTable::State::name
      self.uglySide.call(
          'ritual_set_23QScxmlExecutableContent10StateTable5State4name',
          value,
      )

    @parent.SET
    def _setParent(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QScxmlExecutableContent::StateTable::State::parent'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('parent', value, int)
      #  writes the data member int
      #      QScxmlExecutableContent::StateTable::State::parent
      self.uglySide.call(
          'ritual_set_23QScxmlExecutableContent10StateTable5State6parent',
          value,
      )

    @initialTransition.SET
    def _setInitialTransition(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QScxmlExecutableContent::StateTable::State::initialTransition'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('initialTransition', value, int)
      #  writes the data member int
      #      QScxmlExecutableContent::StateTable::State::initialTransition
      self.uglySide.call(
          'ritual_set_23QScxmlExecutableContent10StateTable5State17initialT'
          'ransition',
          value,
      )

    @initInstructions.SET
    def _setInitInstructions(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QScxmlExecutableContent::StateTable::State::initInstructions'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('initInstructions', value, int)
      #  writes the data member int
      #      QScxmlExecutableContent::StateTable::State::initInstructions
      self.uglySide.call(
          'ritual_set_23QScxmlExecutableContent10StateTable5State16initInst'
          'ructions',
          value,
      )

    @entryInstructions.SET
    def _setEntryInstructions(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QScxmlExecutableContent::StateTable::State::entryInstructions'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('entryInstructions', value, int)
      #  writes the data member int
      #      QScxmlExecutableContent::StateTable::State::entryInstructions
      self.uglySide.call(
          'ritual_set_23QScxmlExecutableContent10StateTable5State17entryIns'
          'tructions',
          value,
      )

    @exitInstructions.SET
    def _setExitInstructions(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QScxmlExecutableContent::StateTable::State::exitInstructions'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('exitInstructions', value, int)
      #  writes the data member int
      #      QScxmlExecutableContent::StateTable::State::exitInstructions
      self.uglySide.call(
          'ritual_set_23QScxmlExecutableContent10StateTable5State16exitInst'
          'ructions',
          value,
      )

    @doneData.SET
    def _setDoneData(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QScxmlExecutableContent::StateTable::State::doneData'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('doneData', value, int)
      #  writes the data member int
      #      QScxmlExecutableContent::StateTable::State::doneData
      self.uglySide.call(
          'ritual_set_23QScxmlExecutableContent10StateTable5State8doneData',
          value,
      )

    @childStates.SET
    def _setChildStates(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QScxmlExecutableContent::StateTable::State::childStates'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('childStates', value, int)
      #  writes the data member int
      #      QScxmlExecutableContent::StateTable::State::childStates
      self.uglySide.call(
          'ritual_set_23QScxmlExecutableContent10StateTable5State11childSta'
          'tes',
          value,
      )

    @transitions.SET
    def _setTransitions(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QScxmlExecutableContent::StateTable::State::transitions'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('transitions', value, int)
      #  writes the data member int
      #      QScxmlExecutableContent::StateTable::State::transitions
      self.uglySide.call(
          'ritual_set_23QScxmlExecutableContent10StateTable5State11transiti'
          'ons',
          value,
      )

    @serviceFactoryIds.SET
    def _setServiceFactoryIds(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QScxmlExecutableContent::StateTable::State::serviceFactoryIds'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('serviceFactoryIds', value, int)
      #  writes the data member int
      #      QScxmlExecutableContent::StateTable::State::serviceFactoryIds
      self.uglySide.call(
          'ritual_set_23QScxmlExecutableContent10StateTable5State17serviceF'
          'actoryIds',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> State:
      """
      Gives a new QScxmlExecutableContent::StateTable::State made by Qt's
      copy constructor: a C++ QScxmlExecutableContent::StateTable::State of
      its own, which Python owns, holding what this one holds.
      """
      return StateTable.State(self)

    def __deepcopy__(self, memo: dict) -> State:
      """As '__copy__': C++ copies a QScxmlExecutableContent::StateTable::State whole."""
      return StateTable.State(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QScxmlExecutableContent::StateTable::State::State()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable-state.html
      """
      #  QScxmlExecutableContent::StateTable::State::State()
      self._noteCreation(StateTable.State, lambda: Rituals.callFrom(
          'QtScxml',
          'ritual_ZN23QScxmlExecutableContent10StateTable5StateC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: StateTable.State) -> None:
      """
      Notes what was given, for Qt's
      'QScxmlExecutableContent::StateTable::State::State(const
      QScxmlExecutableContent::StateTable::State &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable-state.html

      Parameters
      ----------

      other : StateTable.State
        Passed on as a value: Qt reads the C++
        QScxmlExecutableContent::StateTable::State, which stays Python's own.
      """
      #  QScxmlExecutableContent::StateTable::State::State(const
      #      QScxmlExecutableContent::StateTable::State &other)
      self._noteCreation(StateTable.State, lambda: Rituals.callFrom(
          'QtScxml',
          'ritual_ZN23QScxmlExecutableContent10StateTable5StateC1ERKS1_',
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

  class Transition(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QScxmlExecutableContent::StateTable::Transition: a
    plain Python object standing in front of one C++
    QScxmlExecutableContent::StateTable::Transition.

    C++ hands a QScxmlExecutableContent::StateTable::Transition around as a
    copy, so every C++ QScxmlExecutableContent::StateTable::Transition behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QScxmlExecutableContent::StateTable::Transition yet.
    It can be made from Python, in 2 ways; see '__init__'. The data members
    of Qt's QScxmlExecutableContent::StateTable::Transition that Python can
    read are attributes, 5 in all: 'events', 'condition', 'source',
    'targets', 'transitionInstructions'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QScxmlExecutableContent::StateTable::Transition::~Transition()':
      the destructor: Python removes its C++
      QScxmlExecutableContent::StateTable::Transition by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QScxmlExecutableContent::StateTable::Transition is created at
      the first use, not by
      'QScxmlExecutableContent::StateTable::Transition(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QScxmlExecutableContent::StateTable::Transition
      back gives a copy the ritual made for Python, in a new cute
      QScxmlExecutableContent::StateTable::Transition.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QScxmlExecutableContent::StateTable::Transition'

    #  Qt's '~QScxmlExecutableContent::StateTable::Transition()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QScxmlExecutableContent::StateTable::Transition behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN23QScxmlExecutableContent10StateTable10TransitionD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QScxmlExecutableContent::StateTable::Transition, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    events = Field()
    condition = Field()
    source = Field()
    targets = Field()
    transitionInstructions = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @events.GET
    def _getEvents(self) -> int:
      """
      Reads Qt's data member 'int
      QScxmlExecutableContent::StateTable::Transition::events'.
      """
      #  reads the data member int
      #      QScxmlExecutableContent::StateTable::Transition::events
      return self.uglySide.call(
          'ritual_get_23QScxmlExecutableContent10StateTable10Transition6eve'
          'nts',
      )

    @condition.GET
    def _getCondition(self) -> int:
      """
      Reads Qt's data member 'int
      QScxmlExecutableContent::StateTable::Transition::condition'.
      """
      #  reads the data member int
      #      QScxmlExecutableContent::StateTable::Transition::condition
      return self.uglySide.call(
          'ritual_get_23QScxmlExecutableContent10StateTable10Transition9con'
          'dition',
      )

    @source.GET
    def _getSource(self) -> int:
      """
      Reads Qt's data member 'int
      QScxmlExecutableContent::StateTable::Transition::source'.
      """
      #  reads the data member int
      #      QScxmlExecutableContent::StateTable::Transition::source
      return self.uglySide.call(
          'ritual_get_23QScxmlExecutableContent10StateTable10Transition6sou'
          'rce',
      )

    @targets.GET
    def _getTargets(self) -> int:
      """
      Reads Qt's data member 'int
      QScxmlExecutableContent::StateTable::Transition::targets'.
      """
      #  reads the data member int
      #      QScxmlExecutableContent::StateTable::Transition::targets
      return self.uglySide.call(
          'ritual_get_23QScxmlExecutableContent10StateTable10Transition7tar'
          'gets',
      )

    @transitionInstructions.GET
    def _getTransitionInstructions(self) -> int:
      """
      Reads Qt's data member 'int
      QScxmlExecutableContent::StateTable::Transition::transitionInstructions'.
      """
      #  reads the data member int
      #      QScxmlExecutableContent::StateTable::Transition::
      #      transitionInstructions
      return self.uglySide.call(
          'ritual_get_23QScxmlExecutableContent10StateTable10Transition22tr'
          'ansitionInstructions',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @events.SET
    def _setEvents(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QScxmlExecutableContent::StateTable::Transition::events'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('events', value, int)
      #  writes the data member int
      #      QScxmlExecutableContent::StateTable::Transition::events
      self.uglySide.call(
          'ritual_set_23QScxmlExecutableContent10StateTable10Transition6eve'
          'nts',
          value,
      )

    @condition.SET
    def _setCondition(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QScxmlExecutableContent::StateTable::Transition::condition'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('condition', value, int)
      #  writes the data member int
      #      QScxmlExecutableContent::StateTable::Transition::condition
      self.uglySide.call(
          'ritual_set_23QScxmlExecutableContent10StateTable10Transition9con'
          'dition',
          value,
      )

    @source.SET
    def _setSource(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QScxmlExecutableContent::StateTable::Transition::source'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('source', value, int)
      #  writes the data member int
      #      QScxmlExecutableContent::StateTable::Transition::source
      self.uglySide.call(
          'ritual_set_23QScxmlExecutableContent10StateTable10Transition6sou'
          'rce',
          value,
      )

    @targets.SET
    def _setTargets(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QScxmlExecutableContent::StateTable::Transition::targets'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('targets', value, int)
      #  writes the data member int
      #      QScxmlExecutableContent::StateTable::Transition::targets
      self.uglySide.call(
          'ritual_set_23QScxmlExecutableContent10StateTable10Transition7tar'
          'gets',
          value,
      )

    @transitionInstructions.SET
    def _setTransitionInstructions(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QScxmlExecutableContent::StateTable::Transition::transitionInstructions'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('transitionInstructions', value, int)
      #  writes the data member int
      #      QScxmlExecutableContent::StateTable::Transition::
      #      transitionInstructions
      self.uglySide.call(
          'ritual_set_23QScxmlExecutableContent10StateTable10Transition22tr'
          'ansitionInstructions',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Transition:
      """
      Gives a new QScxmlExecutableContent::StateTable::Transition made by
      Qt's copy constructor: a C++
      QScxmlExecutableContent::StateTable::Transition of its own, which
      Python owns, holding what this one holds.
      """
      return StateTable.Transition(self)

    def __deepcopy__(self, memo: dict) -> Transition:
      """As '__copy__': C++ copies a QScxmlExecutableContent::StateTable::Transition whole."""
      return StateTable.Transition(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QScxmlExecutableContent::StateTable::Transition::Transition()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable-transition.html
      """
      #  QScxmlExecutableContent::StateTable::Transition::Transition()
      self._noteCreation(StateTable.Transition, lambda: Rituals.callFrom(
          'QtScxml',
          'ritual_ZN23QScxmlExecutableContent10StateTable10TransitionC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: StateTable.Transition) -> None:
      """
      Notes what was given, for Qt's
      'QScxmlExecutableContent::StateTable::Transition::Transition(const
      QScxmlExecutableContent::StateTable::Transition &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable-transition.html

      Parameters
      ----------

      other : StateTable.Transition
        Passed on as a value: Qt reads the C++
        QScxmlExecutableContent::StateTable::Transition, which stays Python's
        own.
      """
      #  QScxmlExecutableContent::StateTable::Transition::Transition(const
      #      QScxmlExecutableContent::StateTable::Transition &other)
      self._noteCreation(StateTable.Transition, lambda: Rituals.callFrom(
          'QtScxml',
          'ritual_ZN23QScxmlExecutableContent10StateTable10TransitionC1ERKS'
          '1_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlExecutableContent::StateTable'

  #  Qt's '~QScxmlExecutableContent::StateTable()'. Naming it makes this a
  #  value class: Python owns every C++ QScxmlExecutableContent::StateTable
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QScxmlExecutableContent10StateTableD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScxmlExecutableContent::StateTable, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  version = Field()
  name = Field()
  childStates = Field()
  initialTransition = Field()
  initialSetup = Field()
  maxServiceId = Field()
  stateOffset = Field()
  stateCount = Field()
  transitionOffset = Field()
  transitionCount = Field()
  arrayOffset = Field()
  arraySize = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @version.GET
  def _getVersion(self) -> int:
    """
    Reads Qt's data member 'int
    QScxmlExecutableContent::StateTable::version'.
    """
    #  reads the data member int QScxmlExecutableContent::StateTable::version
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent10StateTable7version',
    )

  @name.GET
  def _getName(self) -> int:
    """
    Reads Qt's data member 'int QScxmlExecutableContent::StateTable::name'.
    """
    #  reads the data member int QScxmlExecutableContent::StateTable::name
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent10StateTable4name',
    )

  @childStates.GET
  def _getChildStates(self) -> int:
    """
    Reads Qt's data member 'int
    QScxmlExecutableContent::StateTable::childStates'.
    """
    #  reads the data member int
    #      QScxmlExecutableContent::StateTable::childStates
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent10StateTable11childStates',
    )

  @initialTransition.GET
  def _getInitialTransition(self) -> int:
    """
    Reads Qt's data member 'int
    QScxmlExecutableContent::StateTable::initialTransition'.
    """
    #  reads the data member int
    #      QScxmlExecutableContent::StateTable::initialTransition
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent10StateTable17initialTransitio'
        'n',
    )

  @initialSetup.GET
  def _getInitialSetup(self) -> int:
    """
    Reads Qt's data member 'int
    QScxmlExecutableContent::StateTable::initialSetup'.
    """
    #  reads the data member int
    #      QScxmlExecutableContent::StateTable::initialSetup
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent10StateTable12initialSetup',
    )

  @maxServiceId.GET
  def _getMaxServiceId(self) -> int:
    """
    Reads Qt's data member 'int
    QScxmlExecutableContent::StateTable::maxServiceId'.
    """
    #  reads the data member int
    #      QScxmlExecutableContent::StateTable::maxServiceId
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent10StateTable12maxServiceId',
    )

  @stateOffset.GET
  def _getStateOffset(self) -> int:
    """
    Reads Qt's data member 'int
    QScxmlExecutableContent::StateTable::stateOffset'.
    """
    #  reads the data member int
    #      QScxmlExecutableContent::StateTable::stateOffset
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent10StateTable11stateOffset',
    )

  @stateCount.GET
  def _getStateCount(self) -> int:
    """
    Reads Qt's data member 'int
    QScxmlExecutableContent::StateTable::stateCount'.
    """
    #  reads the data member int
    #      QScxmlExecutableContent::StateTable::stateCount
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent10StateTable10stateCount',
    )

  @transitionOffset.GET
  def _getTransitionOffset(self) -> int:
    """
    Reads Qt's data member 'int
    QScxmlExecutableContent::StateTable::transitionOffset'.
    """
    #  reads the data member int
    #      QScxmlExecutableContent::StateTable::transitionOffset
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent10StateTable16transitionOffset',
    )

  @transitionCount.GET
  def _getTransitionCount(self) -> int:
    """
    Reads Qt's data member 'int
    QScxmlExecutableContent::StateTable::transitionCount'.
    """
    #  reads the data member int
    #      QScxmlExecutableContent::StateTable::transitionCount
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent10StateTable15transitionCount',
    )

  @arrayOffset.GET
  def _getArrayOffset(self) -> int:
    """
    Reads Qt's data member 'int
    QScxmlExecutableContent::StateTable::arrayOffset'.
    """
    #  reads the data member int
    #      QScxmlExecutableContent::StateTable::arrayOffset
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent10StateTable11arrayOffset',
    )

  @arraySize.GET
  def _getArraySize(self) -> int:
    """
    Reads Qt's data member 'int
    QScxmlExecutableContent::StateTable::arraySize'.
    """
    #  reads the data member int
    #      QScxmlExecutableContent::StateTable::arraySize
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent10StateTable9arraySize',
    )

  @overload(int)
  def state(self, idx: int) -> State:
    """
    Calls Qt's 'const State &QScxmlExecutableContent::StateTable::state(int
    idx) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable.html#state

    Parameters
    ----------

    idx : int
      Passed on as it is.

    Returns
    -------

    State
      A new cute QScxmlExecutableContent::StateTable::State around the copy
      Qt gave back. Python owns it.
    """
    #  const State &QScxmlExecutableContent::StateTable::state(int idx) const
    address = self.uglySide.call(
        'ritual_ZNK23QScxmlExecutableContent10StateTable5stateEi', idx,
    )
    return QScxmlExecutableContent.StateTable.State._cuteOwning(address)

  @overload(int)
  def transition(self, idx: int) -> Transition:
    """
    Calls Qt's 'const Transition
    &QScxmlExecutableContent::StateTable::transition(int idx) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable.html#transition

    Parameters
    ----------

    idx : int
      Passed on as it is.

    Returns
    -------

    Transition
      A new cute QScxmlExecutableContent::StateTable::Transition around the
      copy Qt gave back. Python owns it.
    """
    #  const Transition &QScxmlExecutableContent::StateTable::transition(int
    #      idx) const
    address = self.uglySide.call(
        'ritual_ZNK23QScxmlExecutableContent10StateTable10transitionEi', idx,
    )
    return QScxmlExecutableContent.StateTable.Transition._cuteOwning(address)

  @overload(int)
  def array(self, idx: int) -> Array:
    """
    Calls Qt's 'const Array QScxmlExecutableContent::StateTable::array(int
    idx) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable.html#array

    Parameters
    ----------

    idx : int
      Passed on as it is.

    Returns
    -------

    Array
      A new cute QScxmlExecutableContent::StateTable::Array around the copy
      Qt gave back. Python owns it.
    """
    #  const Array QScxmlExecutableContent::StateTable::array(int idx) const
    address = self.uglySide.call(
        'ritual_ZNK23QScxmlExecutableContent10StateTable5arrayEi', idx,
    )
    return QScxmlExecutableContent.StateTable.Array._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @version.SET
  def _setVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QScxmlExecutableContent::StateTable::version'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('version', value, int)
    #  writes the data member int
    #      QScxmlExecutableContent::StateTable::version
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent10StateTable7version', value,
    )

  @name.SET
  def _setName(self, value: int) -> None:
    """
    Writes Qt's data member 'int QScxmlExecutableContent::StateTable::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('name', value, int)
    #  writes the data member int QScxmlExecutableContent::StateTable::name
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent10StateTable4name', value,
    )

  @childStates.SET
  def _setChildStates(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QScxmlExecutableContent::StateTable::childStates'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('childStates', value, int)
    #  writes the data member int
    #      QScxmlExecutableContent::StateTable::childStates
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent10StateTable11childStates',
        value,
    )

  @initialTransition.SET
  def _setInitialTransition(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QScxmlExecutableContent::StateTable::initialTransition'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('initialTransition', value, int)
    #  writes the data member int
    #      QScxmlExecutableContent::StateTable::initialTransition
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent10StateTable17initialTransitio'
        'n',
        value,
    )

  @initialSetup.SET
  def _setInitialSetup(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QScxmlExecutableContent::StateTable::initialSetup'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('initialSetup', value, int)
    #  writes the data member int
    #      QScxmlExecutableContent::StateTable::initialSetup
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent10StateTable12initialSetup',
        value,
    )

  @maxServiceId.SET
  def _setMaxServiceId(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QScxmlExecutableContent::StateTable::maxServiceId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxServiceId', value, int)
    #  writes the data member int
    #      QScxmlExecutableContent::StateTable::maxServiceId
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent10StateTable12maxServiceId',
        value,
    )

  @stateOffset.SET
  def _setStateOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QScxmlExecutableContent::StateTable::stateOffset'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('stateOffset', value, int)
    #  writes the data member int
    #      QScxmlExecutableContent::StateTable::stateOffset
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent10StateTable11stateOffset',
        value,
    )

  @stateCount.SET
  def _setStateCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QScxmlExecutableContent::StateTable::stateCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('stateCount', value, int)
    #  writes the data member int
    #      QScxmlExecutableContent::StateTable::stateCount
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent10StateTable10stateCount',
        value,
    )

  @transitionOffset.SET
  def _setTransitionOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QScxmlExecutableContent::StateTable::transitionOffset'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('transitionOffset', value, int)
    #  writes the data member int
    #      QScxmlExecutableContent::StateTable::transitionOffset
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent10StateTable16transitionOffset',
        value,
    )

  @transitionCount.SET
  def _setTransitionCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QScxmlExecutableContent::StateTable::transitionCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('transitionCount', value, int)
    #  writes the data member int
    #      QScxmlExecutableContent::StateTable::transitionCount
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent10StateTable15transitionCount',
        value,
    )

  @arrayOffset.SET
  def _setArrayOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QScxmlExecutableContent::StateTable::arrayOffset'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('arrayOffset', value, int)
    #  writes the data member int
    #      QScxmlExecutableContent::StateTable::arrayOffset
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent10StateTable11arrayOffset',
        value,
    )

  @arraySize.SET
  def _setArraySize(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QScxmlExecutableContent::StateTable::arraySize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('arraySize', value, int)
    #  writes the data member int
    #      QScxmlExecutableContent::StateTable::arraySize
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent10StateTable9arraySize', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> StateTable:
    """
    Gives a new QScxmlExecutableContent::StateTable made by Qt's copy
    constructor: a C++ QScxmlExecutableContent::StateTable of its own, which
    Python owns, holding what this one holds.
    """
    return StateTable(self)

  def __deepcopy__(self, memo: dict) -> StateTable:
    """As '__copy__': C++ copies a QScxmlExecutableContent::StateTable whole."""
    return StateTable(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlExecutableContent::StateTable::StateTable()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable.html#StateTable
    """
    #  QScxmlExecutableContent::StateTable::StateTable()
    self._noteCreation(StateTable, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN23QScxmlExecutableContent10StateTableC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: StateTable) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlExecutableContent::StateTable::StateTable(const
    QScxmlExecutableContent::StateTable &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-statetable.html#StateTable

    Parameters
    ----------

    other : StateTable
      Passed on as a value: Qt reads the C++
      QScxmlExecutableContent::StateTable, which stays Python's own.
    """
    #  QScxmlExecutableContent::StateTable::StateTable(const
    #      QScxmlExecutableContent::StateTable &other)
    self._noteCreation(StateTable, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN23QScxmlExecutableContent10StateTableC1ERKS0_',
        self._valueOf(other),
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
