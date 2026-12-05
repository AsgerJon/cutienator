"""
QV4::ExecutableAllocator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4executableallocator_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QV4::ExecutableAllocator to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ExecutableAllocator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::ExecutableAllocator: a plain Python object
  standing in front of one C++ QV4::ExecutableAllocator.

  What exists
  -----------

  Every function of Qt's QV4::ExecutableAllocator that has a ritual and that
  Python can call so far, 3 names in all: 'freeAllocationCount',
  'chunkCount', 'chunkForAllocation'. It can be made from Python, in 1 way;
  see '__init__'.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 2 leans on 'QV4; 1 Qt's library has no
  name for it, and its code in Qt's source does not compile apart from its
  file.

  What to expect
  --------------

  - The C++ QV4::ExecutableAllocator is created at the first use, not by
    'QV4::ExecutableAllocator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::ExecutableAllocator.
  - Each name of Qt's QV4::ExecutableAllocator that has no cute function yet,
    'allocate', 'free', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The classes Qt writes inside QV4::ExecutableAllocator, each a class in
  #  here as in C++.

  class Allocation(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::ExecutableAllocator::Allocation: a plain
    Python object standing in front of one C++
    QV4::ExecutableAllocator::Allocation.

    C++ hands a QV4::ExecutableAllocator::Allocation around as a copy, so
    every C++ QV4::ExecutableAllocator::Allocation behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::ExecutableAllocator::Allocation that has a
    ritual and that Python can call so far, 8 names in all: 'memoryStart',
    'memorySize', 'exceptionHandlerStart', 'invalidate', 'isValid', 'split',
    'mergeNext', 'mergePrevious'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's QV4::ExecutableAllocator::Allocation
    that Python can read are attributes, 5 in all: 'addr', 'size', 'free',
    'next', 'prev'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::ExecutableAllocator::Allocation::~Allocation()': the
      destructor: Python removes its C++ QV4::ExecutableAllocator::Allocation
      by it, and has no other use for it.

    What has no ritual
    ------------------

    3 of the 14 functions Qt declares: 3 leans on 'QV4.

    What to expect
    --------------

    - The C++ QV4::ExecutableAllocator::Allocation is created at the first
      use, not by 'QV4::ExecutableAllocator::Allocation(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::ExecutableAllocator::Allocation back gives a
      copy the ritual made for Python, in a new cute
      QV4::ExecutableAllocator::Allocation.
    - Each name of Qt's QV4::ExecutableAllocator::Allocation that has no cute
      function yet, 'codeStart', 'deallocate', 'exceptionHandlerSize', holds
      a function that raises 'NotImplementedError', and its docstring says
      why.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      ExecutableAllocator = WAIT['QV4.ExecutableAllocator']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::ExecutableAllocator::Allocation'

    #  Qt's '~QV4::ExecutableAllocator::Allocation()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QV4::ExecutableAllocator::Allocation behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV419ExecutableAllocator10AllocationD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::ExecutableAllocator::Allocation, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    addr = Field()
    size = Field()
    free = Field()
    next = Field()
    prev = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @addr.GET
    def _getAddr(self) -> int:
      """
      Reads Qt's data member 'quintptr
      QV4::ExecutableAllocator::Allocation::addr'.
      """
      #  reads the data member quintptr
      #      QV4::ExecutableAllocator::Allocation::addr
      return self.uglySide.call(
          'ritual_get_3QV419ExecutableAllocator10Allocation4addr',
      )

    @size.GET
    def _getSize(self) -> int:
      """
      Reads Qt's data member 'uint
      QV4::ExecutableAllocator::Allocation::size'.
      """
      #  reads the data member uint
      #      QV4::ExecutableAllocator::Allocation::size
      return self.uglySide.call(
          'ritual_get_3QV419ExecutableAllocator10Allocation4size',
      )

    @free.GET
    def _getFree(self) -> int:
      """
      Reads Qt's data member 'uint
      QV4::ExecutableAllocator::Allocation::free'.
      """
      #  reads the data member uint
      #      QV4::ExecutableAllocator::Allocation::free
      return self.uglySide.call(
          'ritual_get_3QV419ExecutableAllocator10Allocation4free',
      )

    @next.GET
    def _getNext(self) -> Optional[ExecutableAllocator.Allocation]:
      """
      Reads Qt's data member 'QV4::ExecutableAllocator::Allocation *
      QV4::ExecutableAllocator::Allocation::next'.
      """
      #  reads the data member Allocation *
      #      QV4::ExecutableAllocator::Allocation::next
      address = self.uglySide.call(
          'ritual_get_3QV419ExecutableAllocator10Allocation4next',
      )
      return ExecutableAllocator.Allocation._cuteAt(address)

    @prev.GET
    def _getPrev(self) -> Optional[ExecutableAllocator.Allocation]:
      """
      Reads Qt's data member 'QV4::ExecutableAllocator::Allocation *
      QV4::ExecutableAllocator::Allocation::prev'.
      """
      #  reads the data member Allocation *
      #      QV4::ExecutableAllocator::Allocation::prev
      address = self.uglySide.call(
          'ritual_get_3QV419ExecutableAllocator10Allocation4prev',
      )
      return ExecutableAllocator.Allocation._cuteAt(address)

    def memoryStart(self) -> Optional[int]:
      """
      Calls Qt's 'void *QV4::ExecutableAllocator::Allocation::memoryStart()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-executableallocator-allocation.html

      Returns
      -------

      Optional[int]
        The address Qt gave back, a 'void *', as a number; None when Qt gave
        back no address.
      """
      #  void *QV4::ExecutableAllocator::Allocation::memoryStart() const
      return self.uglySide.call(
          'ritual_ZNK3QV419ExecutableAllocator10Allocation11memoryStartEv',
      )

    def memorySize(self) -> int:
      """
      Calls Qt's 'size_t QV4::ExecutableAllocator::Allocation::memorySize()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-executableallocator-allocation.html
      """
      #  size_t QV4::ExecutableAllocator::Allocation::memorySize() const
      return self.uglySide.call(
          'ritual_ZNK3QV419ExecutableAllocator10Allocation10memorySizeEv',
      )

    def exceptionHandlerStart(self) -> Optional[int]:
      """
      Calls Qt's 'void
      *QV4::ExecutableAllocator::Allocation::exceptionHandlerStart() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-executableallocator-allocation.html

      Returns
      -------

      Optional[int]
        The address Qt gave back, a 'void *', as a number; None when Qt gave
        back no address.
      """
      #  void *QV4::ExecutableAllocator::Allocation::exceptionHandlerStart()
      #      const
      return self.uglySide.call(
          'ritual_ZNK3QV419ExecutableAllocator10Allocation21exceptionHandle'
          'rStartEv',
      )

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QV4::ExecutableAllocator::Allocation::isValid()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-executableallocator-allocation.html#isValid
      """
      #  bool QV4::ExecutableAllocator::Allocation::isValid() const
      return self.uglySide.call(
          'ritual_ZNK3QV419ExecutableAllocator10Allocation7isValidEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @addr.SET
    def _setAddr(self, value: int) -> None:
      """
      Writes Qt's data member 'quintptr
      QV4::ExecutableAllocator::Allocation::addr'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('addr', value, int)
      #  writes the data member quintptr
      #      QV4::ExecutableAllocator::Allocation::addr
      self.uglySide.call(
          'ritual_set_3QV419ExecutableAllocator10Allocation4addr', value,
      )

    @size.SET
    def _setSize(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QV4::ExecutableAllocator::Allocation::size'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('size', value, int)
      #  writes the data member uint
      #      QV4::ExecutableAllocator::Allocation::size
      self.uglySide.call(
          'ritual_set_3QV419ExecutableAllocator10Allocation4size', value,
      )

    @free.SET
    def _setFree(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QV4::ExecutableAllocator::Allocation::free'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('free', value, int)
      #  writes the data member uint
      #      QV4::ExecutableAllocator::Allocation::free
      self.uglySide.call(
          'ritual_set_3QV419ExecutableAllocator10Allocation4free', value,
      )

    @next.SET
    def _setNext(self, value: ExecutableAllocator.Allocation) -> None:
      """
      Writes Qt's data member 'QV4::ExecutableAllocator::Allocation *
      QV4::ExecutableAllocator::Allocation::next'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (ExecutableAllocator.Allocation, NoneType)):
        raise TypeException(
            'next', value, ExecutableAllocator.Allocation, NoneType)
      #  writes the data member Allocation *
      #      QV4::ExecutableAllocator::Allocation::next
      self.uglySide.call(
          'ritual_set_3QV419ExecutableAllocator10Allocation4next',
          self._addressOf(value),
      )

    @prev.SET
    def _setPrev(self, value: ExecutableAllocator.Allocation) -> None:
      """
      Writes Qt's data member 'QV4::ExecutableAllocator::Allocation *
      QV4::ExecutableAllocator::Allocation::prev'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (ExecutableAllocator.Allocation, NoneType)):
        raise TypeException(
            'prev', value, ExecutableAllocator.Allocation, NoneType)
      #  writes the data member Allocation *
      #      QV4::ExecutableAllocator::Allocation::prev
      self.uglySide.call(
          'ritual_set_3QV419ExecutableAllocator10Allocation4prev',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Allocation:
      """
      Gives a new QV4::ExecutableAllocator::Allocation made by Qt's copy
      constructor: a C++ QV4::ExecutableAllocator::Allocation of its own,
      which Python owns, holding what this one holds.
      """
      return ExecutableAllocator.Allocation(self)

    def __deepcopy__(self, memo: dict) -> Allocation:
      """As '__copy__': C++ copies a QV4::ExecutableAllocator::Allocation whole."""
      return ExecutableAllocator.Allocation(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::ExecutableAllocator::Allocation::Allocation()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-executableallocator-allocation.html
      """
      #  QV4::ExecutableAllocator::Allocation::Allocation()
      self._noteCreation(
          ExecutableAllocator.Allocation, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV419ExecutableAllocator10AllocationC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: ExecutableAllocator.Allocation) -> None:
      """
      Notes what was given, for Qt's
      'QV4::ExecutableAllocator::Allocation::Allocation(const
      QV4::ExecutableAllocator::Allocation &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-executableallocator-allocation.html

      Parameters
      ----------

      other : ExecutableAllocator.Allocation
        Passed on as a value: Qt reads the C++
        QV4::ExecutableAllocator::Allocation, which stays Python's own.
      """
      #  QV4::ExecutableAllocator::Allocation::Allocation(const
      #      QV4::ExecutableAllocator::Allocation &other)
      self._noteCreation(
          ExecutableAllocator.Allocation, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV419ExecutableAllocator10AllocationC1ERKS1_',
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

    def invalidate(self) -> None:
      """
      Calls Qt's 'void QV4::ExecutableAllocator::Allocation::invalidate()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-executableallocator-allocation.html
      """
      #  void QV4::ExecutableAllocator::Allocation::invalidate()
      self.uglySide.call(
          'ritual_ZN3QV419ExecutableAllocator10Allocation10invalidateEv',
      )

    @overload(int)
    def split(
        self,
        dividingSize: int,
    ) -> Optional[ExecutableAllocator.Allocation]:
      """
      Calls Qt's 'Allocation
      *QV4::ExecutableAllocator::Allocation::split(size_t dividingSize)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-executableallocator-allocation.html#split

      Parameters
      ----------

      dividingSize : int
        Passed on as it is.

      Returns
      -------

      Optional[ExecutableAllocator.Allocation]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  Allocation *QV4::ExecutableAllocator::Allocation::split(size_t
      #      dividingSize)
      address = self.uglySide.call(
          'ritual_ZN3QV419ExecutableAllocator10Allocation5splitEm',
          dividingSize,
      )
      return ExecutableAllocator.Allocation._cuteAt(address)

    @overload(ExecutableAllocator)
    @overload(NoneType)
    def mergeNext(self, allocator: Optional[ExecutableAllocator]) -> bool:
      """
      Calls Qt's 'bool
      QV4::ExecutableAllocator::Allocation::mergeNext(ExecutableAllocator
      *allocator)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-executableallocator-allocation.html

      Parameters
      ----------

      allocator : Optional[ExecutableAllocator]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  bool QV4::ExecutableAllocator::Allocation::mergeNext(
      #      ExecutableAllocator *allocator)
      return self.uglySide.call(
          'ritual_ZN3QV419ExecutableAllocator10Allocation9mergeNextEPS0_',
          self._addressOf(allocator),
      )

    @overload(ExecutableAllocator)
    @overload(NoneType)
    def mergePrevious(
        self,
        allocator: Optional[ExecutableAllocator],
    ) -> bool:
      """
      Calls Qt's 'bool
      QV4::ExecutableAllocator::Allocation::mergePrevious(ExecutableAllocator
      *allocator)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-executableallocator-allocation.html

      Parameters
      ----------

      allocator : Optional[ExecutableAllocator]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  bool QV4::ExecutableAllocator::Allocation::mergePrevious(
      #      ExecutableAllocator *allocator)
      return self.uglySide.call(
          'ritual_ZN3QV419ExecutableAllocator10Allocation13mergePreviousEPS'
          '0_',
          self._addressOf(allocator),
      )

    @staticmethod
    def codeStart(*__, **_) -> Never:
      """
      Qt's 'void *QV4::ExecutableAllocator::Allocation::codeStart() const':
      leans on 'QV4::exceptionHandlerSize()', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
      """
      raise NotImplementedError(
          "'QV4.ExecutableAllocator.Allocation.codeStart' has no cute "
          "function yet. Qt's 'void "
          "*QV4::ExecutableAllocator::Allocation::codeStart() const': leans "
          "on 'QV4::exceptionHandlerSize()', which Qt's source does not "
          "mark for use from outside Qt and has no code for that could be "
          "taken.")

    @staticmethod
    def deallocate(*__, **_) -> Never:
      """
      Qt's 'void
      QV4::ExecutableAllocator::Allocation::deallocate(ExecutableAllocator
      *allocator)': leans on
      'QV4::ExecutableAllocator::ChunkOfPages::~ChunkOfPages()', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
      """
      raise NotImplementedError(
          "'QV4.ExecutableAllocator.Allocation.deallocate' has no cute "
          "function yet. Qt's 'void "
          "QV4::ExecutableAllocator::Allocation::deallocate(ExecutableAlloca"
          "tor *allocator)': leans on "
          "'QV4::ExecutableAllocator::ChunkOfPages::~ChunkOfPages()', which "
          "Qt's source does not mark for use from outside Qt and has no "
          "code for that could be taken.")

    @staticmethod
    def exceptionHandlerSize(*__, **_) -> Never:
      """
      Qt's 'size_t
      QV4::ExecutableAllocator::Allocation::exceptionHandlerSize() const':
      leans on 'QV4::exceptionHandlerSize()', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
      """
      raise NotImplementedError(
          "'QV4.ExecutableAllocator.Allocation.exceptionHandlerSize' has no "
          "cute function yet. Qt's 'size_t "
          "QV4::ExecutableAllocator::Allocation::exceptionHandlerSize() "
          "const': leans on 'QV4::exceptionHandlerSize()', which Qt's "
          "source does not mark for use from outside Qt and has no code for "
          "that could be taken.")

  class ChunkOfPages(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::ExecutableAllocator::ChunkOfPages: a plain
    Python object standing in front of one C++
    QV4::ExecutableAllocator::ChunkOfPages.

    What exists
    -----------

    No function of Qt's QV4::ExecutableAllocator::ChunkOfPages yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QV4::ExecutableAllocator::ChunkOfPages that Python can read are
    attributes, 1 in all: 'pages'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'bool QV4::ExecutableAllocator::ChunkOfPages::contains(Allocation
      *alloc) const': names 'QV4::ExecutableAllocator::Allocation', which
      stands beside this class inside 'QV4::ExecutableAllocator' and cannot
      be named from here.
    - Qt's 'writes the data member WTF::PageAllocation *
      QV4::ExecutableAllocator::ChunkOfPages::pages': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'reads the data member Allocation *
      QV4::ExecutableAllocator::ChunkOfPages::firstAllocation': gives
      'QV4::ExecutableAllocator::Allocation', which stands beside this class
      inside 'QV4::ExecutableAllocator' and cannot be named from here.

    What has no ritual
    ------------------

    1 of the 4 functions Qt declares: 1 Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file.

    What to expect
    --------------

    - The C++ QV4::ExecutableAllocator::ChunkOfPages is created at the first
      use, not by 'QV4::ExecutableAllocator::ChunkOfPages(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QV4::ExecutableAllocator::ChunkOfPages.
    - Each name of Qt's QV4::ExecutableAllocator::ChunkOfPages that has no
      cute function yet, 'contains', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::ExecutableAllocator::ChunkOfPages'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::ExecutableAllocator::ChunkOfPages, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    pages = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @pages.GET
    def _getPages(self) -> Optional[int]:
      """
      Reads Qt's data member 'WTF::PageAllocation *
      QV4::ExecutableAllocator::ChunkOfPages::pages'.
      """
      #  reads the data member WTF::PageAllocation *
      #      QV4::ExecutableAllocator::ChunkOfPages::pages
      return self.uglySide.call(
          'ritual_get_3QV419ExecutableAllocator12ChunkOfPages5pages',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::ExecutableAllocator::ChunkOfPages::ChunkOfPages()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-executableallocator-chunkofpages.html
      """
      #  QV4::ExecutableAllocator::ChunkOfPages::ChunkOfPages()
      self._noteCreation(
          ExecutableAllocator.ChunkOfPages, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV419ExecutableAllocator12ChunkOfPagesC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: ExecutableAllocator.ChunkOfPages) -> None:
      """
      Notes what was given, for Qt's
      'QV4::ExecutableAllocator::ChunkOfPages::ChunkOfPages(const
      QV4::ExecutableAllocator::ChunkOfPages &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-executableallocator-chunkofpages.html

      Parameters
      ----------

      other : ExecutableAllocator.ChunkOfPages
        Passed on as a value: Qt reads the C++
        QV4::ExecutableAllocator::ChunkOfPages, which stays Python's own.
      """
      #  QV4::ExecutableAllocator::ChunkOfPages::ChunkOfPages(const
      #      QV4::ExecutableAllocator::ChunkOfPages &other)
      self._noteCreation(
          ExecutableAllocator.ChunkOfPages, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV419ExecutableAllocator12ChunkOfPagesC1ERKS1_',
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

    @staticmethod
    def contains(*__, **_) -> Never:
      """
      Qt's 'bool QV4::ExecutableAllocator::ChunkOfPages::contains(Allocation
      *alloc) const': names 'QV4::ExecutableAllocator::Allocation', which
      stands beside this class inside 'QV4::ExecutableAllocator' and cannot
      be named from here.
      """
      raise NotImplementedError(
          "'QV4.ExecutableAllocator.ChunkOfPages.contains' has no cute "
          "function yet. Qt's 'bool "
          "QV4::ExecutableAllocator::ChunkOfPages::contains(Allocation "
          "*alloc) const': names 'QV4::ExecutableAllocator::Allocation', "
          "which stands beside this class inside 'QV4::ExecutableAllocator' "
          "and cannot be named from here.")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::ExecutableAllocator'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def freeAllocationCount(self) -> int:
    """
    Calls Qt's 'int QV4::ExecutableAllocator::freeAllocationCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executableallocator.html#freeAllocationCount
    """
    #  int QV4::ExecutableAllocator::freeAllocationCount() const
    return self.uglySide.call(
        'ritual_ZNK3QV419ExecutableAllocator19freeAllocationCountEv',
    )

  def chunkCount(self) -> int:
    """
    Calls Qt's 'int QV4::ExecutableAllocator::chunkCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executableallocator.html#chunkCount
    """
    #  int QV4::ExecutableAllocator::chunkCount() const
    return self.uglySide.call(
        'ritual_ZNK3QV419ExecutableAllocator10chunkCountEv',
    )

  @overload(Allocation)
  @overload(NoneType)
  def chunkForAllocation(
      self,
      allocation: Optional[Allocation],
  ) -> Optional[ChunkOfPages]:
    """
    Calls Qt's 'ChunkOfPages
    *QV4::ExecutableAllocator::chunkForAllocation(Allocation *allocation)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executableallocator.html#chunkForAllocation

    Parameters
    ----------

    allocation : Optional[Allocation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[ChunkOfPages]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ChunkOfPages *QV4::ExecutableAllocator::chunkForAllocation(Allocation
    #      *allocation) const
    address = self.uglySide.call(
        'ritual_ZNK3QV419ExecutableAllocator18chunkForAllocationEPNS0_10All'
        'ocationE',
        self._addressOf(allocation),
    )
    return QV4.ExecutableAllocator.ChunkOfPages._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::ExecutableAllocator::ExecutableAllocator()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executableallocator.html#ExecutableAllocator
    """
    #  QV4::ExecutableAllocator::ExecutableAllocator()
    self._noteCreation(ExecutableAllocator, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV419ExecutableAllocatorC1Ev',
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
  def allocate(*__, **_) -> Never:
    """
    Qt's 'Allocation *QV4::ExecutableAllocator::allocate(size_t size)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: no member named 'roundUpToMultipleOf' in namespace
    'WTF'.
    """
    raise NotImplementedError(
        "'QV4.ExecutableAllocator.allocate' has no cute function yet. Qt's "
        "'Allocation *QV4::ExecutableAllocator::allocate(size_t size)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: no member named "
        "'roundUpToMultipleOf' in namespace 'WTF'.")

  @staticmethod
  def free(*__, **_) -> Never:
    """
    Qt's 'void QV4::ExecutableAllocator::free(Allocation *allocation)': leans
    on 'QV4::ExecutableAllocator::ChunkOfPages::~ChunkOfPages()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QV4.ExecutableAllocator.free' has no cute function yet. Qt's "
        "'void QV4::ExecutableAllocator::free(Allocation *allocation)': "
        "leans on "
        "'QV4::ExecutableAllocator::ChunkOfPages::~ChunkOfPages()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")
