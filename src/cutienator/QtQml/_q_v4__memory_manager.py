"""
QV4::MemoryManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4mm_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QV4::MemoryManager to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class MemoryManager(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::MemoryManager: a plain Python object standing in
  front of one C++ QV4::MemoryManager.

  What exists
  -----------

  Every function of Qt's QV4::MemoryManager that has a ritual and that Python
  can call so far, 23 names in all: 'align', 'runGC', 'tryForceGCCompletion',
  'runFullGC', 'dumpStats', 'getRegularItemsMem', 'getAllocatedMem',
  'getLargeItemsMem', 'changeUnmanagedHeapSizeUsage',
  'updateUnmanagedHeapSizeGCLimit', 'registerWeakMap', 'registerWeakSet',
  'onEventLoop', 'setGCTimeLimit', 'markStack', 'allocString', 'allocData',
  'allocObjectWithMemberData', 'collectFromJSStack', 'sweep',
  'cleanupDeletedQObjectWrappersInSweep', 'isAboveUnmanagedHeapLimit',
  'shouldRunGC'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QV4::MemoryManager that Python can read are
  attributes, 18 in all: 'engine', 'blockAllocator', 'icAllocator',
  'hugeItemAllocator', 'm_persistentValues', 'm_weakValues',
  'm_pendingFreedObjectWrapperValue', 'weakMaps', 'weakSets',
  'm_recordedObjects', 'unmanagedHeapSize', 'unmanagedHeapSizeGCLimit',
  'usedSlotsAfterLastFullSweep', 'gcBlocked', 'aggressiveGC',
  'crossValidateIncrementalGC', 'allocationCount', 'lastAllocRequestedSlots';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::MemoryManager::~MemoryManager()': the destructor: Python never
    removes a C++ QV4::MemoryManager.
  - Qt's 'std::vector<QObject *>
    QV4::MemoryManager::findObjectsForCompilationUnits(std::
    vector<QQmlRefPointer<CompiledData::CompilationUnit>> &&units)': takes a
    type Python has no way to hand over yet.

  What has no ritual
  ------------------

  18 of the 44 functions Qt declares: 15 a template; 2 forbidden; 1 leans on
  'QV4.

  What to expect
  --------------

  - The C++ QV4::MemoryManager is created at the first use, not by
    'QV4::MemoryManager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::MemoryManager.
  - Each name of Qt's QV4::MemoryManager that has no cute function yet,
    'alloc', 'allocIC', 'allocManaged', 'allocObject', 'allocWithStringData',
    'allocate', 'allocateObject', 'findObjectsForCompilationUnits', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QV4::MemoryManager, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Blockness(CuteNum):
    """
    The enum 'QV4::MemoryManager::Blockness' of Qt, with the 3 names Qt gives
    in it.
    """

    Unblocked = Kee[int](0)
    NormalBlocked = Kee[int](1)
    InCriticalSection = Kee[int](2)

  #  The classes Qt writes inside QV4::MemoryManager, each a class in here as
  #  in C++.

  class CollectorStatistics(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::MemoryManager::CollectorStatistics: a plain
    Python object standing in front of one C++
    QV4::MemoryManager::CollectorStatistics.

    C++ hands a QV4::MemoryManager::CollectorStatistics around as a copy, so
    every C++ QV4::MemoryManager::CollectorStatistics behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::MemoryManager::CollectorStatistics that has a
    ritual and that Python can call so far, 1 name in all: 'step'. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QV4::MemoryManager::CollectorStatistics that Python can read are
    attributes, 6 in all: 'gcTime', 'oldUnmanagedSize', 'regularItemsBefore',
    'largeItemsBefore', 'oldChunks', 'triggeredByUnmanagedHeap'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::MemoryManager::CollectorStatistics::~CollectorStatistics()':
      the destructor: Python removes its C++
      QV4::MemoryManager::CollectorStatistics by it, and has no other use for
      it.

    What has no ritual
    ------------------

    2 of the 6 functions Qt declares: 2 Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file.

    What to expect
    --------------

    - The C++ QV4::MemoryManager::CollectorStatistics is created at the first
      use, not by 'QV4::MemoryManager::CollectorStatistics(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::MemoryManager::CollectorStatistics back gives
      a copy the ritual made for Python, in a new cute
      QV4::MemoryManager::CollectorStatistics.
    - Each name of Qt's QV4::MemoryManager::CollectorStatistics that has no
      cute function yet, 'end', 'start', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      MemoryManager = WAIT['QV4.MemoryManager']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::MemoryManager::CollectorStatistics'

    #  Qt's '~QV4::MemoryManager::CollectorStatistics()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QV4::MemoryManager::CollectorStatistics behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN3QV413MemoryManager19CollectorStatisticsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::MemoryManager::CollectorStatistics, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    gcTime = Field()
    oldUnmanagedSize = Field()
    regularItemsBefore = Field()
    largeItemsBefore = Field()
    oldChunks = Field()
    triggeredByUnmanagedHeap = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @gcTime.GET
    def _getGcTime(self) -> int:
      """
      Reads Qt's data member 'qint64
      QV4::MemoryManager::CollectorStatistics::gcTime'.
      """
      #  reads the data member qint64
      #      QV4::MemoryManager::CollectorStatistics::gcTime
      return self.uglySide.call(
          'ritual_get_3QV413MemoryManager19CollectorStatistics6gcTime',
      )

    @oldUnmanagedSize.GET
    def _getOldUnmanagedSize(self) -> int:
      """
      Reads Qt's data member 'size_t
      QV4::MemoryManager::CollectorStatistics::oldUnmanagedSize'.
      """
      #  reads the data member size_t
      #      QV4::MemoryManager::CollectorStatistics::oldUnmanagedSize
      return self.uglySide.call(
          'ritual_get_3QV413MemoryManager19CollectorStatistics16oldUnmanage'
          'dSize',
      )

    @regularItemsBefore.GET
    def _getRegularItemsBefore(self) -> int:
      """
      Reads Qt's data member 'size_t
      QV4::MemoryManager::CollectorStatistics::regularItemsBefore'.
      """
      #  reads the data member size_t
      #      QV4::MemoryManager::CollectorStatistics::regularItemsBefore
      return self.uglySide.call(
          'ritual_get_3QV413MemoryManager19CollectorStatistics18regularItem'
          'sBefore',
      )

    @largeItemsBefore.GET
    def _getLargeItemsBefore(self) -> int:
      """
      Reads Qt's data member 'size_t
      QV4::MemoryManager::CollectorStatistics::largeItemsBefore'.
      """
      #  reads the data member size_t
      #      QV4::MemoryManager::CollectorStatistics::largeItemsBefore
      return self.uglySide.call(
          'ritual_get_3QV413MemoryManager19CollectorStatistics16largeItemsB'
          'efore',
      )

    @oldChunks.GET
    def _getOldChunks(self) -> int:
      """
      Reads Qt's data member 'size_t
      QV4::MemoryManager::CollectorStatistics::oldChunks'.
      """
      #  reads the data member size_t
      #      QV4::MemoryManager::CollectorStatistics::oldChunks
      return self.uglySide.call(
          'ritual_get_3QV413MemoryManager19CollectorStatistics9oldChunks',
      )

    @triggeredByUnmanagedHeap.GET
    def _getTriggeredByUnmanagedHeap(self) -> bool:
      """
      Reads Qt's data member 'bool
      QV4::MemoryManager::CollectorStatistics::triggeredByUnmanagedHeap'.
      """
      #  reads the data member bool QV4::MemoryManager::CollectorStatistics::
      #      triggeredByUnmanagedHeap
      return self.uglySide.call(
          'ritual_get_3QV413MemoryManager19CollectorStatistics24triggeredBy'
          'UnmanagedHeap',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @gcTime.SET
    def _setGcTime(self, value: int) -> None:
      """
      Writes Qt's data member 'qint64
      QV4::MemoryManager::CollectorStatistics::gcTime'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('gcTime', value, int)
      #  writes the data member qint64
      #      QV4::MemoryManager::CollectorStatistics::gcTime
      self.uglySide.call(
          'ritual_set_3QV413MemoryManager19CollectorStatistics6gcTime',
          value,
      )

    @oldUnmanagedSize.SET
    def _setOldUnmanagedSize(self, value: int) -> None:
      """
      Writes Qt's data member 'size_t
      QV4::MemoryManager::CollectorStatistics::oldUnmanagedSize'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('oldUnmanagedSize', value, int)
      #  writes the data member size_t
      #      QV4::MemoryManager::CollectorStatistics::oldUnmanagedSize
      self.uglySide.call(
          'ritual_set_3QV413MemoryManager19CollectorStatistics16oldUnmanage'
          'dSize',
          value,
      )

    @regularItemsBefore.SET
    def _setRegularItemsBefore(self, value: int) -> None:
      """
      Writes Qt's data member 'size_t
      QV4::MemoryManager::CollectorStatistics::regularItemsBefore'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('regularItemsBefore', value, int)
      #  writes the data member size_t
      #      QV4::MemoryManager::CollectorStatistics::regularItemsBefore
      self.uglySide.call(
          'ritual_set_3QV413MemoryManager19CollectorStatistics18regularItem'
          'sBefore',
          value,
      )

    @largeItemsBefore.SET
    def _setLargeItemsBefore(self, value: int) -> None:
      """
      Writes Qt's data member 'size_t
      QV4::MemoryManager::CollectorStatistics::largeItemsBefore'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('largeItemsBefore', value, int)
      #  writes the data member size_t
      #      QV4::MemoryManager::CollectorStatistics::largeItemsBefore
      self.uglySide.call(
          'ritual_set_3QV413MemoryManager19CollectorStatistics16largeItemsB'
          'efore',
          value,
      )

    @oldChunks.SET
    def _setOldChunks(self, value: int) -> None:
      """
      Writes Qt's data member 'size_t
      QV4::MemoryManager::CollectorStatistics::oldChunks'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('oldChunks', value, int)
      #  writes the data member size_t
      #      QV4::MemoryManager::CollectorStatistics::oldChunks
      self.uglySide.call(
          'ritual_set_3QV413MemoryManager19CollectorStatistics9oldChunks',
          value,
      )

    @triggeredByUnmanagedHeap.SET
    def _setTriggeredByUnmanagedHeap(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QV4::MemoryManager::CollectorStatistics::triggeredByUnmanagedHeap'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('triggeredByUnmanagedHeap', value, bool)
      #  writes the data member bool
      #      QV4::MemoryManager::CollectorStatistics::
      #      triggeredByUnmanagedHeap
      self.uglySide.call(
          'ritual_set_3QV413MemoryManager19CollectorStatistics24triggeredBy'
          'UnmanagedHeap',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> CollectorStatistics:
      """
      Gives a new QV4::MemoryManager::CollectorStatistics made by Qt's copy
      constructor: a C++ QV4::MemoryManager::CollectorStatistics of its own,
      which Python owns, holding what this one holds.
      """
      return MemoryManager.CollectorStatistics(self)

    def __deepcopy__(self, memo: dict) -> CollectorStatistics:
      """As '__copy__': C++ copies a QV4::MemoryManager::CollectorStatistics whole."""
      return MemoryManager.CollectorStatistics(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::MemoryManager::CollectorStatistics::CollectorStatistics()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-memorymanager-collectorstatistics.html
      """
      #  QV4::MemoryManager::CollectorStatistics::CollectorStatistics()
      self._noteCreation(
          MemoryManager.CollectorStatistics, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV413MemoryManager19CollectorStatisticsC1Ev'))

    @overload(THIS)
    def __init__(self, other: MemoryManager.CollectorStatistics) -> None:
      """
      Notes what was given, for Qt's
      'QV4::MemoryManager::CollectorStatistics::CollectorStatistics(const
      QV4::MemoryManager::CollectorStatistics &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-memorymanager-collectorstatistics.html

      Parameters
      ----------

      other : MemoryManager.CollectorStatistics
        Passed on as a value: Qt reads the C++
        QV4::MemoryManager::CollectorStatistics, which stays Python's own.
      """
      #  QV4::MemoryManager::CollectorStatistics::CollectorStatistics(const
      #      QV4::MemoryManager::CollectorStatistics &other)
      self._noteCreation(
          MemoryManager.CollectorStatistics, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV413MemoryManager19CollectorStatisticsC1ERKS1_',
              self._valueOf(other)))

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

    @overload(MemoryManager)
    @overload(NoneType)
    def step(self, mm: Optional[MemoryManager]) -> None:
      """
      Calls Qt's 'void
      QV4::MemoryManager::CollectorStatistics::step(MemoryManager *mm)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-memorymanager-collectorstatistics.html#step

      Parameters
      ----------

      mm : Optional[MemoryManager]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QV4::MemoryManager::CollectorStatistics::step(MemoryManager
      #      *mm)
      self.uglySide.call(
          'ritual_ZN3QV413MemoryManager19CollectorStatistics4stepEPS0_',
          self._addressOf(mm),
      )

    @staticmethod
    def end(*__, **_) -> Never:
      """
      Qt's 'void QV4::MemoryManager::CollectorStatistics::end(MemoryManager
      *mm)': Qt's library has no name for it, and its code in Qt's source
      does not compile apart from its file: use of undeclared identifier
      'lcGcAllocatorStats'.
      """
      raise NotImplementedError(
          "'QV4.MemoryManager.CollectorStatistics.end' has no cute function "
          "yet. Qt's 'void "
          "QV4::MemoryManager::CollectorStatistics::end(MemoryManager "
          "*mm)': Qt's library has no name for it, and its code in Qt's "
          "source does not compile apart from its file: use of undeclared "
          "identifier 'lcGcAllocatorStats'.")

    @staticmethod
    def start(*__, **_) -> Never:
      """
      Qt's 'void QV4::MemoryManager::CollectorStatistics::start(MemoryManager
      *mm)': Qt's library has no name for it, and its code in Qt's source
      does not compile apart from its file: use of undeclared identifier
      'lcGcAllocatorStats'.
      """
      raise NotImplementedError(
          "'QV4.MemoryManager.CollectorStatistics.start' has no cute "
          "function yet. Qt's 'void "
          "QV4::MemoryManager::CollectorStatistics::start(MemoryManager "
          "*mm)': Qt's library has no name for it, and its code in Qt's "
          "source does not compile apart from its file: use of undeclared "
          "identifier 'lcGcAllocatorStats'.")

  class ObjectsForCompilationUnit(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::MemoryManager::ObjectsForCompilationUnit: a
    plain Python object standing in front of one C++
    QV4::MemoryManager::ObjectsForCompilationUnit.

    C++ hands a QV4::MemoryManager::ObjectsForCompilationUnit around as a
    copy, so every C++ QV4::MemoryManager::ObjectsForCompilationUnit behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QV4::MemoryManager::ObjectsForCompilationUnit yet. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::MemoryManager::ObjectsForCompilationUnit::
      ~ObjectsForCompilationUnit()': the destructor: Python removes its C++
      QV4::MemoryManager::ObjectsForCompilationUnit by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QV4::MemoryManager::ObjectsForCompilationUnit is created at the
      first use, not by 'QV4::MemoryManager::ObjectsForCompilationUnit(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::MemoryManager::ObjectsForCompilationUnit back
      gives a copy the ritual made for Python, in a new cute
      QV4::MemoryManager::ObjectsForCompilationUnit.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::MemoryManager::ObjectsForCompilationUnit'

    #  Qt's '~QV4::MemoryManager::ObjectsForCompilationUnit()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QV4::MemoryManager::ObjectsForCompilationUnit behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN3QV413MemoryManager25ObjectsForCompilationUnitD1Ev')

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

    def __copy__(self) -> ObjectsForCompilationUnit:
      """
      Gives a new QV4::MemoryManager::ObjectsForCompilationUnit made by Qt's
      copy constructor: a C++ QV4::MemoryManager::ObjectsForCompilationUnit
      of its own, which Python owns, holding what this one holds.
      """
      return MemoryManager.ObjectsForCompilationUnit(self)

    def __deepcopy__(self, memo: dict) -> ObjectsForCompilationUnit:
      """As '__copy__': C++ copies a QV4::MemoryManager::ObjectsForCompilationUnit whole."""
      return MemoryManager.ObjectsForCompilationUnit(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::MemoryManager::ObjectsForCompilationUnit::
      ObjectsForCompilationUnit()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-memorymanager-objectsforcompilationunit.html
      """
      #  QV4::MemoryManager::ObjectsForCompilationUnit::
      #      ObjectsForCompilationUnit()
      self._noteCreation(
          MemoryManager.ObjectsForCompilationUnit, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV413MemoryManager25ObjectsForCompilationUnitC1Ev'))

    @overload(THIS)
    def __init__(
        self,
        other: MemoryManager.ObjectsForCompilationUnit,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QV4::MemoryManager::ObjectsForCompilationUnit::
      ObjectsForCompilationUnit(const
      QV4::MemoryManager::ObjectsForCompilationUnit &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-memorymanager-objectsforcompilationunit.html

      Parameters
      ----------

      other : MemoryManager.ObjectsForCompilationUnit
        Passed on as a value: Qt reads the C++
        QV4::MemoryManager::ObjectsForCompilationUnit, which stays Python's
        own.
      """
      #  QV4::MemoryManager::ObjectsForCompilationUnit::
      #      ObjectsForCompilationUnit(const
      #      QV4::MemoryManager::ObjectsForCompilationUnit &other)
      self._noteCreation(
          MemoryManager.ObjectsForCompilationUnit, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV413MemoryManager25ObjectsForCompilationUnitC1ERK'
              'S1_', self._valueOf(other)))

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

  class Statistics(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::MemoryManager::Statistics: a plain Python
    object standing in front of one C++ QV4::MemoryManager::Statistics.

    C++ hands a QV4::MemoryManager::Statistics around as a copy, so every C++
    QV4::MemoryManager::Statistics behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QV4::MemoryManager::Statistics yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QV4::MemoryManager::Statistics that Python can read are attributes, 3 in
    all: 'maxAllocatedMem', 'maxUsedBeforeGC', 'maxUsedAfterGC'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::MemoryManager::Statistics::~Statistics()': the destructor:
      Python removes its C++ QV4::MemoryManager::Statistics by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::MemoryManager::Statistics is created at the first use, not
      by 'QV4::MemoryManager::Statistics(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::MemoryManager::Statistics back gives a copy
      the ritual made for Python, in a new cute
      QV4::MemoryManager::Statistics.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::MemoryManager::Statistics'

    #  Qt's '~QV4::MemoryManager::Statistics()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::MemoryManager::Statistics behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV413MemoryManager10StatisticsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::MemoryManager::Statistics, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    maxAllocatedMem = Field()
    maxUsedBeforeGC = Field()
    maxUsedAfterGC = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @maxAllocatedMem.GET
    def _getMaxAllocatedMem(self) -> int:
      """
      Reads Qt's data member 'size_t
      QV4::MemoryManager::Statistics::maxAllocatedMem'.
      """
      #  reads the data member size_t
      #      QV4::MemoryManager::Statistics::maxAllocatedMem
      return self.uglySide.call(
          'ritual_get_3QV413MemoryManager10Statistics15maxAllocatedMem',
      )

    @maxUsedBeforeGC.GET
    def _getMaxUsedBeforeGC(self) -> int:
      """
      Reads Qt's data member 'size_t
      QV4::MemoryManager::Statistics::maxUsedBeforeGC'.
      """
      #  reads the data member size_t
      #      QV4::MemoryManager::Statistics::maxUsedBeforeGC
      return self.uglySide.call(
          'ritual_get_3QV413MemoryManager10Statistics15maxUsedBeforeGC',
      )

    @maxUsedAfterGC.GET
    def _getMaxUsedAfterGC(self) -> int:
      """
      Reads Qt's data member 'size_t
      QV4::MemoryManager::Statistics::maxUsedAfterGC'.
      """
      #  reads the data member size_t
      #      QV4::MemoryManager::Statistics::maxUsedAfterGC
      return self.uglySide.call(
          'ritual_get_3QV413MemoryManager10Statistics14maxUsedAfterGC',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @maxAllocatedMem.SET
    def _setMaxAllocatedMem(self, value: int) -> None:
      """
      Writes Qt's data member 'size_t
      QV4::MemoryManager::Statistics::maxAllocatedMem'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('maxAllocatedMem', value, int)
      #  writes the data member size_t
      #      QV4::MemoryManager::Statistics::maxAllocatedMem
      self.uglySide.call(
          'ritual_set_3QV413MemoryManager10Statistics15maxAllocatedMem',
          value,
      )

    @maxUsedBeforeGC.SET
    def _setMaxUsedBeforeGC(self, value: int) -> None:
      """
      Writes Qt's data member 'size_t
      QV4::MemoryManager::Statistics::maxUsedBeforeGC'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('maxUsedBeforeGC', value, int)
      #  writes the data member size_t
      #      QV4::MemoryManager::Statistics::maxUsedBeforeGC
      self.uglySide.call(
          'ritual_set_3QV413MemoryManager10Statistics15maxUsedBeforeGC',
          value,
      )

    @maxUsedAfterGC.SET
    def _setMaxUsedAfterGC(self, value: int) -> None:
      """
      Writes Qt's data member 'size_t
      QV4::MemoryManager::Statistics::maxUsedAfterGC'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('maxUsedAfterGC', value, int)
      #  writes the data member size_t
      #      QV4::MemoryManager::Statistics::maxUsedAfterGC
      self.uglySide.call(
          'ritual_set_3QV413MemoryManager10Statistics14maxUsedAfterGC',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Statistics:
      """
      Gives a new QV4::MemoryManager::Statistics made by Qt's copy
      constructor: a C++ QV4::MemoryManager::Statistics of its own, which
      Python owns, holding what this one holds.
      """
      return MemoryManager.Statistics(self)

    def __deepcopy__(self, memo: dict) -> Statistics:
      """As '__copy__': C++ copies a QV4::MemoryManager::Statistics whole."""
      return MemoryManager.Statistics(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::MemoryManager::Statistics::Statistics()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-memorymanager-statistics.html#Statistics
      """
      #  QV4::MemoryManager::Statistics::Statistics()
      self._noteCreation(MemoryManager.Statistics, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV413MemoryManager10StatisticsC1Ev'))

    @overload(THIS)
    def __init__(self, other: MemoryManager.Statistics) -> None:
      """
      Notes what was given, for Qt's
      'QV4::MemoryManager::Statistics::Statistics(const
      QV4::MemoryManager::Statistics &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-memorymanager-statistics.html#Statistics

      Parameters
      ----------

      other : MemoryManager.Statistics
        Passed on as a value: Qt reads the C++
        QV4::MemoryManager::Statistics, which stays Python's own.
      """
      #  QV4::MemoryManager::Statistics::Statistics(const
      #      QV4::MemoryManager::Statistics &other)
      self._noteCreation(MemoryManager.Statistics, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV413MemoryManager10StatisticsC1ERKS1_',
          self._valueOf(other)))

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
  @overload(int)
  def align(size: int) -> int:
    """
    Calls Qt's 'std::size_t QV4::MemoryManager::align(std::size_t size)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-memorymanager.html#align

    Parameters
    ----------

    size : int
      Passed on as it is.
    """
    #  std::size_t QV4::MemoryManager::align(std::size_t size)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV413MemoryManager5alignEm', size)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::MemoryManager'

  #  What C++ makes a QV4::MemoryManager of, unasked, where a
  #  QV4::MemoryManager is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QV4::MemoryManager is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QV4.ExecutionEngine',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::MemoryManager, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  engine = Field()
  blockAllocator = Field()
  icAllocator = Field()
  hugeItemAllocator = Field()
  m_persistentValues = Field()
  m_weakValues = Field()
  m_pendingFreedObjectWrapperValue = Field()
  weakMaps = Field()
  weakSets = Field()
  m_recordedObjects = Field()
  unmanagedHeapSize = Field()
  unmanagedHeapSizeGCLimit = Field()
  usedSlotsAfterLastFullSweep = Field()
  gcBlocked = Field()
  aggressiveGC = Field()
  crossValidateIncrementalGC = Field()
  allocationCount = Field()
  lastAllocRequestedSlots = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.GET
  def _getEngine(self) -> Optional[QV4.ExecutionEngine]:
    """
    Reads Qt's data member 'QV4::ExecutionEngine *
    QV4::MemoryManager::engine'.
    """
    #  reads the data member QV4::ExecutionEngine *
    #      QV4::MemoryManager::engine
    address = self.uglySide.call('ritual_get_3QV413MemoryManager6engine')
    return QV4.ExecutionEngine._cuteAt(address)

  @blockAllocator.GET
  def _getBlockAllocator(self) -> QV4.BlockAllocator:
    """
    Reads Qt's data member 'QV4::BlockAllocator
    QV4::MemoryManager::blockAllocator' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QV4::MemoryManager. It keeps this object alive while it is held.
    """
    #  reads the data member BlockAllocator
    #      QV4::MemoryManager::blockAllocator
    address = self.uglySide.call(
        'ritual_get_3QV413MemoryManager14blockAllocator',
    )
    return QV4.BlockAllocator._cuteInside(address, self)

  @icAllocator.GET
  def _getIcAllocator(self) -> QV4.BlockAllocator:
    """
    Reads Qt's data member 'QV4::BlockAllocator
    QV4::MemoryManager::icAllocator' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QV4::MemoryManager. It keeps this object alive while it is held.
    """
    #  reads the data member BlockAllocator QV4::MemoryManager::icAllocator
    address = self.uglySide.call(
        'ritual_get_3QV413MemoryManager11icAllocator',
    )
    return QV4.BlockAllocator._cuteInside(address, self)

  @hugeItemAllocator.GET
  def _getHugeItemAllocator(self) -> QV4.HugeItemAllocator:
    """
    Reads Qt's data member 'QV4::HugeItemAllocator
    QV4::MemoryManager::hugeItemAllocator' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QV4::MemoryManager. It keeps this object alive while it is held.
    """
    #  reads the data member HugeItemAllocator
    #      QV4::MemoryManager::hugeItemAllocator
    address = self.uglySide.call(
        'ritual_get_3QV413MemoryManager17hugeItemAllocator',
    )
    return QV4.HugeItemAllocator._cuteInside(address, self)

  @m_persistentValues.GET
  def _getM_persistentValues(self) -> Optional[QV4.PersistentValueStorage]:
    """
    Reads Qt's data member 'QV4::PersistentValueStorage *
    QV4::MemoryManager::m_persistentValues'.
    """
    #  reads the data member PersistentValueStorage *
    #      QV4::MemoryManager::m_persistentValues
    address = self.uglySide.call(
        'ritual_get_3QV413MemoryManager18m_persistentValues',
    )
    return QV4.PersistentValueStorage._cuteAt(address)

  @m_weakValues.GET
  def _getM_weakValues(self) -> Optional[QV4.PersistentValueStorage]:
    """
    Reads Qt's data member 'QV4::PersistentValueStorage *
    QV4::MemoryManager::m_weakValues'.
    """
    #  reads the data member PersistentValueStorage *
    #      QV4::MemoryManager::m_weakValues
    address = self.uglySide.call(
        'ritual_get_3QV413MemoryManager12m_weakValues',
    )
    return QV4.PersistentValueStorage._cuteAt(address)

  @m_pendingFreedObjectWrapperValue.GET
  def _getM_pendingFreedObjectWrapperValue(self) -> QList[QV4.Value]:
    """
    Reads Qt's data member 'QList<QV4::Value *>
    QV4::MemoryManager::m_pendingFreedObjectWrapperValue' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QV4::MemoryManager. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Value *>
    #      QV4::MemoryManager::m_pendingFreedObjectWrapperValue
    address = self.uglySide.call(
        'ritual_get_3QV413MemoryManager32m_pendingFreedObjectWrapperValue',
    )
    return QList[QV4.Value]._cuteInside(address, self)

  @weakMaps.GET
  def _getWeakMaps(self) -> Optional[QV4.Heap.MapObject]:
    """
    Reads Qt's data member 'QV4::Heap::MapObject *
    QV4::MemoryManager::weakMaps'.
    """
    #  reads the data member Heap::MapObject * QV4::MemoryManager::weakMaps
    address = self.uglySide.call('ritual_get_3QV413MemoryManager8weakMaps')
    return QV4.Heap.MapObject._cuteAt(address)

  @weakSets.GET
  def _getWeakSets(self) -> Optional[QV4.Heap.SetObject]:
    """
    Reads Qt's data member 'QV4::Heap::SetObject *
    QV4::MemoryManager::weakSets'.
    """
    #  reads the data member Heap::SetObject * QV4::MemoryManager::weakSets
    address = self.uglySide.call('ritual_get_3QV413MemoryManager8weakSets')
    return QV4.Heap.SetObject._cuteAt(address)

  @m_recordedObjects.GET
  def _getM_recordedObjects(self) -> Optional[ObjectsForCompilationUnit]:
    """
    Reads Qt's data member 'QV4::MemoryManager::ObjectsForCompilationUnit *
    QV4::MemoryManager::m_recordedObjects'.
    """
    #  reads the data member ObjectsForCompilationUnit *
    #      QV4::MemoryManager::m_recordedObjects
    address = self.uglySide.call(
        'ritual_get_3QV413MemoryManager17m_recordedObjects',
    )
    return QV4.MemoryManager.ObjectsForCompilationUnit._cuteAt(address)

  @unmanagedHeapSize.GET
  def _getUnmanagedHeapSize(self) -> int:
    """
    Reads Qt's data member 'std::size_t
    QV4::MemoryManager::unmanagedHeapSize'.
    """
    #  reads the data member std::size_t
    #      QV4::MemoryManager::unmanagedHeapSize
    return self.uglySide.call(
        'ritual_get_3QV413MemoryManager17unmanagedHeapSize',
    )

  @unmanagedHeapSizeGCLimit.GET
  def _getUnmanagedHeapSizeGCLimit(self) -> int:
    """
    Reads Qt's data member 'std::size_t
    QV4::MemoryManager::unmanagedHeapSizeGCLimit'.
    """
    #  reads the data member std::size_t
    #      QV4::MemoryManager::unmanagedHeapSizeGCLimit
    return self.uglySide.call(
        'ritual_get_3QV413MemoryManager24unmanagedHeapSizeGCLimit',
    )

  @usedSlotsAfterLastFullSweep.GET
  def _getUsedSlotsAfterLastFullSweep(self) -> int:
    """
    Reads Qt's data member 'std::size_t
    QV4::MemoryManager::usedSlotsAfterLastFullSweep'.
    """
    #  reads the data member std::size_t
    #      QV4::MemoryManager::usedSlotsAfterLastFullSweep
    return self.uglySide.call(
        'ritual_get_3QV413MemoryManager27usedSlotsAfterLastFullSweep',
    )

  @gcBlocked.GET
  def _getGcBlocked(self) -> Blockness:
    """
    Reads Qt's data member 'QV4::MemoryManager::Blockness
    QV4::MemoryManager::gcBlocked'.
    """
    #  reads the data member Blockness QV4::MemoryManager::gcBlocked
    return MemoryManager.Blockness(self.uglySide.call(
        'ritual_get_3QV413MemoryManager9gcBlocked',
    ))

  @aggressiveGC.GET
  def _getAggressiveGC(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::MemoryManager::aggressiveGC'.
    """
    #  reads the data member bool QV4::MemoryManager::aggressiveGC
    return self.uglySide.call('ritual_get_3QV413MemoryManager12aggressiveGC')

  @crossValidateIncrementalGC.GET
  def _getCrossValidateIncrementalGC(self) -> bool:
    """
    Reads Qt's data member 'bool
    QV4::MemoryManager::crossValidateIncrementalGC'.
    """
    #  reads the data member bool
    #      QV4::MemoryManager::crossValidateIncrementalGC
    return self.uglySide.call(
        'ritual_get_3QV413MemoryManager26crossValidateIncrementalGC',
    )

  @allocationCount.GET
  def _getAllocationCount(self) -> int:
    """
    Reads Qt's data member 'int QV4::MemoryManager::allocationCount'.
    """
    #  reads the data member int QV4::MemoryManager::allocationCount
    return self.uglySide.call(
        'ritual_get_3QV413MemoryManager15allocationCount',
    )

  @lastAllocRequestedSlots.GET
  def _getLastAllocRequestedSlots(self) -> int:
    """
    Reads Qt's data member 'size_t
    QV4::MemoryManager::lastAllocRequestedSlots'.
    """
    #  reads the data member size_t
    #      QV4::MemoryManager::lastAllocRequestedSlots
    return self.uglySide.call(
        'ritual_get_3QV413MemoryManager23lastAllocRequestedSlots',
    )

  def getRegularItemsMem(self) -> int:
    """
    Calls Qt's 'size_t QV4::MemoryManager::getRegularItemsMem() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-memorymanager.html#getRegularItemsMem
    """
    #  size_t QV4::MemoryManager::getRegularItemsMem() const
    return self.uglySide.call(
        'ritual_ZNK3QV413MemoryManager18getRegularItemsMemEv',
    )

  def getAllocatedMem(self) -> int:
    """
    Calls Qt's 'size_t QV4::MemoryManager::getAllocatedMem() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-memorymanager.html#getAllocatedMem
    """
    #  size_t QV4::MemoryManager::getAllocatedMem() const
    return self.uglySide.call(
        'ritual_ZNK3QV413MemoryManager15getAllocatedMemEv',
    )

  def getLargeItemsMem(self) -> int:
    """
    Calls Qt's 'size_t QV4::MemoryManager::getLargeItemsMem() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-memorymanager.html#getLargeItemsMem
    """
    #  size_t QV4::MemoryManager::getLargeItemsMem() const
    return self.uglySide.call(
        'ritual_ZNK3QV413MemoryManager16getLargeItemsMemEv',
    )

  def shouldRunGC(self) -> bool:
    """
    Calls Qt's 'bool QV4::MemoryManager::shouldRunGC() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-memorymanager.html#shouldRunGC
    """
    #  bool QV4::MemoryManager::shouldRunGC() const
    return self.uglySide.call('ritual_ZNK3QV413MemoryManager11shouldRunGCEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.SET
  def _setEngine(self, value: QV4.ExecutionEngine) -> None:
    """
    Writes Qt's data member 'QV4::ExecutionEngine *
    QV4::MemoryManager::engine'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.ExecutionEngine, NoneType)):
      raise TypeException('engine', value, QV4.ExecutionEngine, NoneType)
    #  writes the data member QV4::ExecutionEngine *
    #      QV4::MemoryManager::engine
    self.uglySide.call(
        'ritual_set_3QV413MemoryManager6engine', self._addressOf(value),
    )

  @blockAllocator.SET
  def _setBlockAllocator(self, value: QV4.BlockAllocator) -> None:
    """
    Writes Qt's data member 'QV4::BlockAllocator
    QV4::MemoryManager::blockAllocator'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.BlockAllocator):
      raise TypeException('blockAllocator', value, QV4.BlockAllocator)
    #  writes the data member BlockAllocator
    #      QV4::MemoryManager::blockAllocator
    self.uglySide.call(
        'ritual_set_3QV413MemoryManager14blockAllocator',
        self._valueOf(value),
    )

  @icAllocator.SET
  def _setIcAllocator(self, value: QV4.BlockAllocator) -> None:
    """
    Writes Qt's data member 'QV4::BlockAllocator
    QV4::MemoryManager::icAllocator'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QV4.BlockAllocator):
      raise TypeException('icAllocator', value, QV4.BlockAllocator)
    #  writes the data member BlockAllocator QV4::MemoryManager::icAllocator
    self.uglySide.call(
        'ritual_set_3QV413MemoryManager11icAllocator', self._valueOf(value),
    )

  @hugeItemAllocator.SET
  def _setHugeItemAllocator(self, value: QV4.HugeItemAllocator) -> None:
    """
    Writes Qt's data member 'QV4::HugeItemAllocator
    QV4::MemoryManager::hugeItemAllocator'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.HugeItemAllocator):
      raise TypeException('hugeItemAllocator', value, QV4.HugeItemAllocator)
    #  writes the data member HugeItemAllocator
    #      QV4::MemoryManager::hugeItemAllocator
    self.uglySide.call(
        'ritual_set_3QV413MemoryManager17hugeItemAllocator',
        self._valueOf(value),
    )

  @m_persistentValues.SET
  def _setM_persistentValues(
      self,
      value: QV4.PersistentValueStorage,
  ) -> None:
    """
    Writes Qt's data member 'QV4::PersistentValueStorage *
    QV4::MemoryManager::m_persistentValues'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.PersistentValueStorage, NoneType)):
      raise TypeException(
          'm_persistentValues', value, QV4.PersistentValueStorage, NoneType)
    #  writes the data member PersistentValueStorage *
    #      QV4::MemoryManager::m_persistentValues
    self.uglySide.call(
        'ritual_set_3QV413MemoryManager18m_persistentValues',
        self._addressOf(value),
    )

  @m_weakValues.SET
  def _setM_weakValues(self, value: QV4.PersistentValueStorage) -> None:
    """
    Writes Qt's data member 'QV4::PersistentValueStorage *
    QV4::MemoryManager::m_weakValues'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.PersistentValueStorage, NoneType)):
      raise TypeException(
          'm_weakValues', value, QV4.PersistentValueStorage, NoneType)
    #  writes the data member PersistentValueStorage *
    #      QV4::MemoryManager::m_weakValues
    self.uglySide.call(
        'ritual_set_3QV413MemoryManager12m_weakValues',
        self._addressOf(value),
    )

  @m_pendingFreedObjectWrapperValue.SET
  def _setM_pendingFreedObjectWrapperValue(
      self,
      value: QList[QV4.Value],
  ) -> None:
    """
    Writes Qt's data member 'QList<QV4::Value *>
    QV4::MemoryManager::m_pendingFreedObjectWrapperValue'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QV4.Value](value)
    if not isinstance(value, QList[QV4.Value]):
      raise TypeException(
          'm_pendingFreedObjectWrapperValue', value, QList[QV4.Value])
    #  writes the data member QList<Value *>
    #      QV4::MemoryManager::m_pendingFreedObjectWrapperValue
    self.uglySide.call(
        'ritual_set_3QV413MemoryManager32m_pendingFreedObjectWrapperValue',
        self._valueOf(value),
    )

  @weakMaps.SET
  def _setWeakMaps(self, value: QV4.Heap.MapObject) -> None:
    """
    Writes Qt's data member 'QV4::Heap::MapObject *
    QV4::MemoryManager::weakMaps'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Heap.MapObject, NoneType)):
      raise TypeException('weakMaps', value, QV4.Heap.MapObject, NoneType)
    #  writes the data member Heap::MapObject * QV4::MemoryManager::weakMaps
    self.uglySide.call(
        'ritual_set_3QV413MemoryManager8weakMaps', self._addressOf(value),
    )

  @weakSets.SET
  def _setWeakSets(self, value: QV4.Heap.SetObject) -> None:
    """
    Writes Qt's data member 'QV4::Heap::SetObject *
    QV4::MemoryManager::weakSets'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Heap.SetObject, NoneType)):
      raise TypeException('weakSets', value, QV4.Heap.SetObject, NoneType)
    #  writes the data member Heap::SetObject * QV4::MemoryManager::weakSets
    self.uglySide.call(
        'ritual_set_3QV413MemoryManager8weakSets', self._addressOf(value),
    )

  @m_recordedObjects.SET
  def _setM_recordedObjects(self, value: ObjectsForCompilationUnit) -> None:
    """
    Writes Qt's data member 'QV4::MemoryManager::ObjectsForCompilationUnit *
    QV4::MemoryManager::m_recordedObjects'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.MemoryManager.ObjectsForCompilationUnit, NoneType)):
      raise TypeException(
          'm_recordedObjects', value, QV4.MemoryManager.ObjectsForCompilationUnit, NoneType)
    #  writes the data member ObjectsForCompilationUnit *
    #      QV4::MemoryManager::m_recordedObjects
    self.uglySide.call(
        'ritual_set_3QV413MemoryManager17m_recordedObjects',
        self._addressOf(value),
    )

  @unmanagedHeapSize.SET
  def _setUnmanagedHeapSize(self, value: int) -> None:
    """
    Writes Qt's data member 'std::size_t
    QV4::MemoryManager::unmanagedHeapSize'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('unmanagedHeapSize', value, int)
    #  writes the data member std::size_t
    #      QV4::MemoryManager::unmanagedHeapSize
    self.uglySide.call(
        'ritual_set_3QV413MemoryManager17unmanagedHeapSize', value,
    )

  @unmanagedHeapSizeGCLimit.SET
  def _setUnmanagedHeapSizeGCLimit(self, value: int) -> None:
    """
    Writes Qt's data member 'std::size_t
    QV4::MemoryManager::unmanagedHeapSizeGCLimit'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('unmanagedHeapSizeGCLimit', value, int)
    #  writes the data member std::size_t
    #      QV4::MemoryManager::unmanagedHeapSizeGCLimit
    self.uglySide.call(
        'ritual_set_3QV413MemoryManager24unmanagedHeapSizeGCLimit', value,
    )

  @usedSlotsAfterLastFullSweep.SET
  def _setUsedSlotsAfterLastFullSweep(self, value: int) -> None:
    """
    Writes Qt's data member 'std::size_t
    QV4::MemoryManager::usedSlotsAfterLastFullSweep'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('usedSlotsAfterLastFullSweep', value, int)
    #  writes the data member std::size_t
    #      QV4::MemoryManager::usedSlotsAfterLastFullSweep
    self.uglySide.call(
        'ritual_set_3QV413MemoryManager27usedSlotsAfterLastFullSweep', value,
    )

  @gcBlocked.SET
  def _setGcBlocked(self, value: Blockness) -> None:
    """
    Writes Qt's data member 'QV4::MemoryManager::Blockness
    QV4::MemoryManager::gcBlocked'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, MemoryManager.Blockness):
      raise TypeException('gcBlocked', value, MemoryManager.Blockness)
    #  writes the data member Blockness QV4::MemoryManager::gcBlocked
    self.uglySide.call(
        'ritual_set_3QV413MemoryManager9gcBlocked', value.value,
    )

  @aggressiveGC.SET
  def _setAggressiveGC(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QV4::MemoryManager::aggressiveGC'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('aggressiveGC', value, bool)
    #  writes the data member bool QV4::MemoryManager::aggressiveGC
    self.uglySide.call('ritual_set_3QV413MemoryManager12aggressiveGC', value)

  @crossValidateIncrementalGC.SET
  def _setCrossValidateIncrementalGC(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QV4::MemoryManager::crossValidateIncrementalGC'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('crossValidateIncrementalGC', value, bool)
    #  writes the data member bool
    #      QV4::MemoryManager::crossValidateIncrementalGC
    self.uglySide.call(
        'ritual_set_3QV413MemoryManager26crossValidateIncrementalGC', value,
    )

  @allocationCount.SET
  def _setAllocationCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::MemoryManager::allocationCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('allocationCount', value, int)
    #  writes the data member int QV4::MemoryManager::allocationCount
    self.uglySide.call(
        'ritual_set_3QV413MemoryManager15allocationCount', value,
    )

  @lastAllocRequestedSlots.SET
  def _setLastAllocRequestedSlots(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t
    QV4::MemoryManager::lastAllocRequestedSlots'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastAllocRequestedSlots', value, int)
    #  writes the data member size_t
    #      QV4::MemoryManager::lastAllocRequestedSlots
    self.uglySide.call(
        'ritual_set_3QV413MemoryManager23lastAllocRequestedSlots', value,
    )

  @overload(int)
  def setGCTimeLimit(self, timeMs: int) -> None:
    """
    Calls Qt's 'void QV4::MemoryManager::setGCTimeLimit(int timeMs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-memorymanager.html#setGCTimeLimit

    Parameters
    ----------

    timeMs : int
      Passed on as it is.
    """
    #  void QV4::MemoryManager::setGCTimeLimit(int timeMs)
    self.uglySide.call(
        'ritual_ZN3QV413MemoryManager14setGCTimeLimitEi', timeMs,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QV4.ExecutionEngine'])
  @overload(NoneType)
  def __init__(self, engine: Optional[QV4.ExecutionEngine]) -> None:
    """
    Notes what was given, for Qt's
    'QV4::MemoryManager::MemoryManager(ExecutionEngine *engine)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-memorymanager.html#MemoryManager

    Parameters
    ----------

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QV4::MemoryManager::MemoryManager(ExecutionEngine *engine)
    self._noteCreation(MemoryManager, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV413MemoryManagerC1EPNS_15ExecutionEngineE',
        self._addressOf(engine)))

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

  def runGC(self) -> None:
    """
    Calls Qt's 'void QV4::MemoryManager::runGC()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-memorymanager.html#runGC
    """
    #  void QV4::MemoryManager::runGC()
    self.uglySide.call('ritual_ZN3QV413MemoryManager5runGCEv')

  def tryForceGCCompletion(self) -> bool:
    """
    Calls Qt's 'bool QV4::MemoryManager::tryForceGCCompletion()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-memorymanager.html#tryForceGCCompletion
    """
    #  bool QV4::MemoryManager::tryForceGCCompletion()
    return self.uglySide.call(
        'ritual_ZN3QV413MemoryManager20tryForceGCCompletionEv',
    )

  def runFullGC(self) -> None:
    """
    Calls Qt's 'void QV4::MemoryManager::runFullGC()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-memorymanager.html#runFullGC
    """
    #  void QV4::MemoryManager::runFullGC()
    self.uglySide.call('ritual_ZN3QV413MemoryManager9runFullGCEv')

  def dumpStats(self) -> None:
    """
    Calls Qt's 'void QV4::MemoryManager::dumpStats() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-memorymanager.html#dumpStats
    """
    #  void QV4::MemoryManager::dumpStats() const
    self.uglySide.call('ritual_ZNK3QV413MemoryManager9dumpStatsEv')

  @overload(int)
  def changeUnmanagedHeapSizeUsage(self, delta: int) -> None:
    """
    Calls Qt's 'void
    QV4::MemoryManager::changeUnmanagedHeapSizeUsage(qptrdiff delta)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-memorymanager.html

    Parameters
    ----------

    delta : int
      Passed on as it is.
    """
    #  void QV4::MemoryManager::changeUnmanagedHeapSizeUsage(qptrdiff delta)
    self.uglySide.call(
        'ritual_ZN3QV413MemoryManager28changeUnmanagedHeapSizeUsageEx',
        delta,
    )

  def updateUnmanagedHeapSizeGCLimit(self) -> None:
    """
    Calls Qt's 'void QV4::MemoryManager::updateUnmanagedHeapSizeGCLimit()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-memorymanager.html
    """
    #  void QV4::MemoryManager::updateUnmanagedHeapSizeGCLimit()
    self.uglySide.call(
        'ritual_ZN3QV413MemoryManager30updateUnmanagedHeapSizeGCLimitEv',
    )

  @overload(WAIT['QV4.Heap.MapObject'])
  @overload(NoneType)
  def registerWeakMap(self, map: Optional[QV4.Heap.MapObject]) -> None:
    """
    Calls Qt's 'void QV4::MemoryManager::registerWeakMap(Heap::MapObject
    *map)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-memorymanager.html#registerWeakMap

    Parameters
    ----------

    map : Optional[QV4.Heap.MapObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::MemoryManager::registerWeakMap(Heap::MapObject *map)
    self.uglySide.call(
        'ritual_ZN3QV413MemoryManager15registerWeakMapEPNS_4Heap9MapObjectE',
        self._addressOf(map),
    )

  @overload(WAIT['QV4.Heap.SetObject'])
  @overload(NoneType)
  def registerWeakSet(self, set: Optional[QV4.Heap.SetObject]) -> None:
    """
    Calls Qt's 'void QV4::MemoryManager::registerWeakSet(Heap::SetObject
    *set)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-memorymanager.html#registerWeakSet

    Parameters
    ----------

    set : Optional[QV4.Heap.SetObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::MemoryManager::registerWeakSet(Heap::SetObject *set)
    self.uglySide.call(
        'ritual_ZN3QV413MemoryManager15registerWeakSetEPNS_4Heap9SetObjectE',
        self._addressOf(set),
    )

  def onEventLoop(self) -> None:
    """
    Calls Qt's 'void QV4::MemoryManager::onEventLoop()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-memorymanager.html#onEventLoop
    """
    #  void QV4::MemoryManager::onEventLoop()
    self.uglySide.call('ritual_ZN3QV413MemoryManager11onEventLoopEv')

  def markStack(self) -> Optional[QV4.MarkStack]:
    """
    Calls Qt's 'MarkStack *QV4::MemoryManager::markStack()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-memorymanager.html#markStack

    Returns
    -------

    Optional[QV4.MarkStack]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  MarkStack *QV4::MemoryManager::markStack()
    address = self.uglySide.call('ritual_ZN3QV413MemoryManager9markStackEv')
    return QV4.MarkStack._cuteAt(address)

  @overload(int)
  def allocString(self, unmanagedSize: int) -> Optional[QV4.Heap.Base]:
    """
    Calls Qt's 'Heap::Base *QV4::MemoryManager::allocString(std::size_t
    unmanagedSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-memorymanager.html#allocString

    Parameters
    ----------

    unmanagedSize : int
      Passed on as it is.

    Returns
    -------

    Optional[QV4.Heap.Base]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Heap::Base *QV4::MemoryManager::allocString(std::size_t unmanagedSize)
    address = self.uglySide.call(
        'ritual_ZN3QV413MemoryManager11allocStringEm', unmanagedSize,
    )
    return QV4.Heap.Base._cuteAt(address)

  @overload(int)
  def allocData(self, size: int) -> Optional[QV4.Heap.Base]:
    """
    Calls Qt's 'Heap::Base *QV4::MemoryManager::allocData(std::size_t size)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-memorymanager.html#allocData

    Parameters
    ----------

    size : int
      Passed on as it is.

    Returns
    -------

    Optional[QV4.Heap.Base]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Heap::Base *QV4::MemoryManager::allocData(std::size_t size)
    address = self.uglySide.call(
        'ritual_ZN3QV413MemoryManager9allocDataEm', size,
    )
    return QV4.Heap.Base._cuteAt(address)

  @overload(QList[WAIT['QV4.VTable']])
  def allocObjectWithMemberData(
      self,
      vtable: QList[QV4.VTable],
  ) -> Optional[QV4.Heap.Object]:
    """
    Calls Qt's 'Heap::Object
    *QV4::MemoryManager::allocObjectWithMemberData(const QList<QV4::VTable>
    &vtable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-memorymanager.html#allocObjectWithMemberData

    Parameters
    ----------

    vtable : QList[QV4.VTable]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[QV4.Heap.Object]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Heap::Object *QV4::MemoryManager::allocObjectWithMemberData(const
    #      QList<QV4::VTable> &vtable)
    address = self.uglySide.call(
        'ritual_listed_ZN3QV413MemoryManager25allocObjectWithMemberDataEPKN'
        'S_6VTableEj',
        self._valueOf(vtable),
    )
    return QV4.Heap.Object._cuteAt(address)

  @overload(WAIT['QV4.MarkStack'])
  @overload(NoneType)
  def collectFromJSStack(self, markStack: Optional[QV4.MarkStack]) -> None:
    """
    Calls Qt's 'void QV4::MemoryManager::collectFromJSStack(MarkStack
    *markStack) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-memorymanager.html#collectFromJSStack

    Parameters
    ----------

    markStack : Optional[QV4.MarkStack]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::MemoryManager::collectFromJSStack(MarkStack *markStack)
    #      const
    self.uglySide.call(
        'ritual_ZNK3QV413MemoryManager18collectFromJSStackEPNS_9MarkStackE',
        self._addressOf(markStack),
    )

  @overload()
  @overload(bool)
  def sweep(self, lastSweep: bool = False) -> None:
    """
    Calls Qt's 'void QV4::MemoryManager::sweep(bool lastSweep)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-memorymanager.html#sweep

    Parameters
    ----------

    lastSweep : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QV4::MemoryManager::sweep(bool lastSweep)
    self.uglySide.call('ritual_ZN3QV413MemoryManager5sweepEb', lastSweep)

  def cleanupDeletedQObjectWrappersInSweep(self) -> None:
    """
    Calls Qt's 'void
    QV4::MemoryManager::cleanupDeletedQObjectWrappersInSweep()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-memorymanager.html
    """
    #  void QV4::MemoryManager::cleanupDeletedQObjectWrappersInSweep()
    self.uglySide.call(
        'ritual_ZN3QV413MemoryManager36cleanupDeletedQObjectWrappersInSweep'
        'Ev',
    )

  def isAboveUnmanagedHeapLimit(self) -> bool:
    """
    Calls Qt's 'bool QV4::MemoryManager::isAboveUnmanagedHeapLimit()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-memorymanager.html#isAboveUnmanagedHeapLimit
    """
    #  bool QV4::MemoryManager::isAboveUnmanagedHeapLimit()
    return self.uglySide.call(
        'ritual_ZN3QV413MemoryManager25isAboveUnmanagedHeapLimitEv',
    )

  @staticmethod
  def alloc(*__, **_) -> Never:
    """
    Qt's 'QV4::MemoryManager::alloc': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QV4.MemoryManager.alloc' has no cute function yet. Qt's "
        "'QV4::MemoryManager::alloc': a template: a pattern and no single "
        "function.")

  @staticmethod
  def allocIC(*__, **_) -> Never:
    """
    Qt's 'QV4::MemoryManager::allocIC': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QV4.MemoryManager.allocIC' has no cute function yet. Qt's "
        "'QV4::MemoryManager::allocIC': a template: a pattern and no single "
        "function.")

  @staticmethod
  def allocManaged(*__, **_) -> Never:
    """
    Qt's 'QV4::MemoryManager::allocManaged': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QV4.MemoryManager.allocManaged' has no cute function yet. Qt's "
        "'QV4::MemoryManager::allocManaged': a template: a pattern and no "
        "single function.")

  @staticmethod
  def allocObject(*__, **_) -> Never:
    """
    Qt's 'QV4::MemoryManager::allocObject': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QV4.MemoryManager.allocObject' has no cute function yet. Qt's "
        "'QV4::MemoryManager::allocObject': a template: a pattern and no "
        "single function.")

  @staticmethod
  def allocWithStringData(*__, **_) -> Never:
    """
    Qt's 'QV4::MemoryManager::allocWithStringData': a template: a pattern and
    no single function.
    """
    raise NotImplementedError(
        "'QV4.MemoryManager.allocWithStringData' has no cute function yet. "
        "Qt's 'QV4::MemoryManager::allocWithStringData': a template: a "
        "pattern and no single function.")

  @staticmethod
  def allocate(*__, **_) -> Never:
    """
    - Qt's 'QV4::MemoryManager::allocate': a template: a pattern and no
      single function.
    - Qt's 'HeapItem *QV4::MemoryManager::allocate(BlockAllocator *allocator,
      std::size_t size)': leans on 'QV4::BlockAllocator::allocate(unsigned
      long, bool)', which Qt's source does not mark for use from outside Qt
      and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.MemoryManager.allocate' has no cute function yet. Qt's "
        "'QV4::MemoryManager::allocate': a template: a pattern and no "
        "single function. Qt's 'HeapItem "
        "*QV4::MemoryManager::allocate(BlockAllocator *allocator, "
        "std::size_t size)': leans on "
        "'QV4::BlockAllocator::allocate(unsigned long, bool)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def allocateObject(*__, **_) -> Never:
    """
    Qt's 'QV4::MemoryManager::allocateObject': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QV4.MemoryManager.allocateObject' has no cute function yet. Qt's "
        "'QV4::MemoryManager::allocateObject': a template: a pattern and no "
        "single function.")

  @staticmethod
  def findObjectsForCompilationUnits(*__, **_) -> Never:
    """
    Qt's 'std::vector<QObject *>
    QV4::MemoryManager::findObjectsForCompilationUnits(std::
    vector<QQmlRefPointer<CompiledData::CompilationUnit>> &&units)': takes a
    type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QV4.MemoryManager.findObjectsForCompilationUnits' has no cute "
        "function yet. Qt's 'std::vector<QObject *> "
        "QV4::MemoryManager::findObjectsForCompilationUnits(std::vector<QQml"
        "RefPointer<CompiledData::CompilationUnit>> &&units)': takes a type "
        "Python has no way to hand over yet.")
