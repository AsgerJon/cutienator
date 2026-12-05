"""
QV4::GCStateMachine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4mm_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QV4::GCStateMachine to be private: it declares the class in a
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class GCStateMachine(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::GCStateMachine: a plain Python object standing
  in front of one C++ QV4::GCStateMachine.

  What exists
  -----------

  Every function of Qt's QV4::GCStateMachine that has a ritual and that
  Python can call so far, 5 names in all: 'step', 'inProgress', 'reset',
  'transition', 'handleTimeout'. None can be made from Python: one comes out
  of a function of another class that gives one back. The data members of
  Qt's QV4::GCStateMachine that Python can read are attributes, 5 in all:
  'state', 'timeLimit', 'deadline', 'mm', 'collectTimings'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member std::chrono::microseconds
    QV4::GCStateMachine::timeLimit': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  6 of the 11 functions Qt declares: 3 not a gap; 2 leans on 'QV4; 1 Qt's
  library has no name for it, and its code in Qt's source does not compile
  apart from its file.

  What to expect
  --------------

  - The C++ QV4::GCStateMachine is created at the first use, not by
    'QV4::GCStateMachine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::GCStateMachine.
  - Each name of Qt's QV4::GCStateMachine that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QV4::GCStateMachine, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class GCState(CuteNum):
    """
    The enum 'QV4::GCStateMachine::GCState' of Qt, with the 18 names Qt gives
    in it.
    """

    MarkStart = Kee[int](0)
    MarkGlobalObject = Kee[int](1)
    MarkJSStack = Kee[int](2)
    InitMarkPersistentValues = Kee[int](3)
    MarkPersistentValues = Kee[int](4)
    InitMarkWeakValues = Kee[int](5)
    MarkWeakValues = Kee[int](6)
    MarkDrain = Kee[int](7)
    MarkReady = Kee[int](8)
    InitCallDestroyObjects = Kee[int](9)
    CrossValidateIncrementalMarkPhase = Kee[int](10)
    CallDestroyObjects = Kee[int](11)
    FreeWeakMaps = Kee[int](12)
    FreeWeakSets = Kee[int](13)
    HandleQObjectWrappers = Kee[int](14)
    DoSweep = Kee[int](15)
    Invalid = Kee[int](16)
    Count = Kee[int](17)

  #  The classes Qt writes inside QV4::GCStateMachine, each a class in here
  #  as in C++.

  class GCStateInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::GCStateMachine::GCStateInfo: a plain Python
    object standing in front of one C++ QV4::GCStateMachine::GCStateInfo.

    C++ hands a QV4::GCStateMachine::GCStateInfo around as a copy, so every
    C++ QV4::GCStateMachine::GCStateInfo behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QV4::GCStateMachine::GCStateInfo yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QV4::GCStateMachine::GCStateInfo that Python can read are attributes, 2
    in all: 'execute', 'breakAfter'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::GCStateMachine::GCStateInfo::~GCStateInfo()': the
      destructor: Python removes its C++ QV4::GCStateMachine::GCStateInfo by
      it, and has no other use for it.
    - Qt's 'writes the data member GCState (*)(GCStateMachine *, ExtraData &)
      QV4::GCStateMachine::GCStateInfo::execute': a data member of a type
      Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QV4::GCStateMachine::GCStateInfo is created at the first use,
      not by 'QV4::GCStateMachine::GCStateInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::GCStateMachine::GCStateInfo back gives a copy
      the ritual made for Python, in a new cute
      QV4::GCStateMachine::GCStateInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::GCStateMachine::GCStateInfo'

    #  Qt's '~QV4::GCStateMachine::GCStateInfo()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::GCStateMachine::GCStateInfo
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV414GCStateMachine11GCStateInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::GCStateMachine::GCStateInfo, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    execute = Field()
    breakAfter = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @execute.GET
    def _getExecute(self) -> Optional[int]:
      """
      Reads Qt's data member 'QV4::GCStateMachine::GCState
      (*)(QV4::GCStateMachine *, QV4::GCStateMachine::GCStateInfo::ExtraData
      &) QV4::GCStateMachine::GCStateInfo::execute'.
      """
      #  reads the data member GCState (*)(GCStateMachine *, ExtraData &)
      #      QV4::GCStateMachine::GCStateInfo::execute
      return self.uglySide.call(
          'ritual_get_3QV414GCStateMachine11GCStateInfo7execute',
      )

    @breakAfter.GET
    def _getBreakAfter(self) -> bool:
      """
      Reads Qt's data member 'bool
      QV4::GCStateMachine::GCStateInfo::breakAfter'.
      """
      #  reads the data member bool
      #      QV4::GCStateMachine::GCStateInfo::breakAfter
      return self.uglySide.call(
          'ritual_get_3QV414GCStateMachine11GCStateInfo10breakAfter',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @breakAfter.SET
    def _setBreakAfter(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QV4::GCStateMachine::GCStateInfo::breakAfter'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('breakAfter', value, bool)
      #  writes the data member bool
      #      QV4::GCStateMachine::GCStateInfo::breakAfter
      self.uglySide.call(
          'ritual_set_3QV414GCStateMachine11GCStateInfo10breakAfter', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GCStateInfo:
      """
      Gives a new QV4::GCStateMachine::GCStateInfo made by Qt's copy
      constructor: a C++ QV4::GCStateMachine::GCStateInfo of its own, which
      Python owns, holding what this one holds.
      """
      return GCStateMachine.GCStateInfo(self)

    def __deepcopy__(self, memo: dict) -> GCStateInfo:
      """As '__copy__': C++ copies a QV4::GCStateMachine::GCStateInfo whole."""
      return GCStateMachine.GCStateInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::GCStateMachine::GCStateInfo::GCStateInfo()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-gcstatemachine-gcstateinfo.html#GCStateInfo
      """
      #  QV4::GCStateMachine::GCStateInfo::GCStateInfo()
      self._noteCreation(
          GCStateMachine.GCStateInfo, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV414GCStateMachine11GCStateInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: GCStateMachine.GCStateInfo) -> None:
      """
      Notes what was given, for Qt's
      'QV4::GCStateMachine::GCStateInfo::GCStateInfo(const
      QV4::GCStateMachine::GCStateInfo &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-gcstatemachine-gcstateinfo.html#GCStateInfo

      Parameters
      ----------

      other : GCStateMachine.GCStateInfo
        Passed on as a value: Qt reads the C++
        QV4::GCStateMachine::GCStateInfo, which stays Python's own.
      """
      #  QV4::GCStateMachine::GCStateInfo::GCStateInfo(const
      #      QV4::GCStateMachine::GCStateInfo &other)
      self._noteCreation(
          GCStateMachine.GCStateInfo, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV414GCStateMachine11GCStateInfoC1ERKS1_',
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

  class StepTiming(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::GCStateMachine::StepTiming: a plain Python
    object standing in front of one C++ QV4::GCStateMachine::StepTiming.

    C++ hands a QV4::GCStateMachine::StepTiming around as a copy, so every
    C++ QV4::GCStateMachine::StepTiming behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QV4::GCStateMachine::StepTiming yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QV4::GCStateMachine::StepTiming that Python can read are attributes, 2 in
    all: 'rolling_sum', 'count'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::GCStateMachine::StepTiming::~StepTiming()': the destructor:
      Python removes its C++ QV4::GCStateMachine::StepTiming by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QV4::GCStateMachine::StepTiming is created at the first use,
      not by 'QV4::GCStateMachine::StepTiming(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::GCStateMachine::StepTiming back gives a copy
      the ritual made for Python, in a new cute
      QV4::GCStateMachine::StepTiming.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::GCStateMachine::StepTiming'

    #  Qt's '~QV4::GCStateMachine::StepTiming()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::GCStateMachine::StepTiming
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV414GCStateMachine10StepTimingD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::GCStateMachine::StepTiming, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    rolling_sum = Field()
    count = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @rolling_sum.GET
    def _getRolling_sum(self) -> int:
      """
      Reads Qt's data member 'qint64
      QV4::GCStateMachine::StepTiming::rolling_sum'.
      """
      #  reads the data member qint64
      #      QV4::GCStateMachine::StepTiming::rolling_sum
      return self.uglySide.call(
          'ritual_get_3QV414GCStateMachine10StepTiming11rolling_sum',
      )

    @count.GET
    def _getCount(self) -> int:
      """
      Reads Qt's data member 'qint64 QV4::GCStateMachine::StepTiming::count'.
      """
      #  reads the data member qint64 QV4::GCStateMachine::StepTiming::count
      return self.uglySide.call(
          'ritual_get_3QV414GCStateMachine10StepTiming5count',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @rolling_sum.SET
    def _setRolling_sum(self, value: int) -> None:
      """
      Writes Qt's data member 'qint64
      QV4::GCStateMachine::StepTiming::rolling_sum'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('rolling_sum', value, int)
      #  writes the data member qint64
      #      QV4::GCStateMachine::StepTiming::rolling_sum
      self.uglySide.call(
          'ritual_set_3QV414GCStateMachine10StepTiming11rolling_sum', value,
      )

    @count.SET
    def _setCount(self, value: int) -> None:
      """
      Writes Qt's data member 'qint64
      QV4::GCStateMachine::StepTiming::count'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('count', value, int)
      #  writes the data member qint64 QV4::GCStateMachine::StepTiming::count
      self.uglySide.call(
          'ritual_set_3QV414GCStateMachine10StepTiming5count', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> StepTiming:
      """
      Gives a new QV4::GCStateMachine::StepTiming made by Qt's copy
      constructor: a C++ QV4::GCStateMachine::StepTiming of its own, which
      Python owns, holding what this one holds.
      """
      return GCStateMachine.StepTiming(self)

    def __deepcopy__(self, memo: dict) -> StepTiming:
      """As '__copy__': C++ copies a QV4::GCStateMachine::StepTiming whole."""
      return GCStateMachine.StepTiming(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::GCStateMachine::StepTiming::StepTiming()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-gcstatemachine-steptiming.html#StepTiming
      """
      #  QV4::GCStateMachine::StepTiming::StepTiming()
      self._noteCreation(GCStateMachine.StepTiming, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV414GCStateMachine10StepTimingC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: GCStateMachine.StepTiming) -> None:
      """
      Notes what was given, for Qt's
      'QV4::GCStateMachine::StepTiming::StepTiming(const
      QV4::GCStateMachine::StepTiming &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-gcstatemachine-steptiming.html#StepTiming

      Parameters
      ----------

      other : GCStateMachine.StepTiming
        Passed on as a value: Qt reads the C++
        QV4::GCStateMachine::StepTiming, which stays Python's own.
      """
      #  QV4::GCStateMachine::StepTiming::StepTiming(const
      #      QV4::GCStateMachine::StepTiming &other)
      self._noteCreation(GCStateMachine.StepTiming, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV414GCStateMachine10StepTimingC1ERKS1_',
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
  __qt_class__ = 'QV4::GCStateMachine'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::GCStateMachine, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  state = Field()
  timeLimit = Field()
  deadline = Field()
  mm = Field()
  collectTimings = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @state.GET
  def _getState(self) -> GCState:
    """
    Reads Qt's data member 'QV4::GCStateMachine::GCState
    QV4::GCStateMachine::state'.
    """
    #  reads the data member GCState QV4::GCStateMachine::state
    return GCStateMachine.GCState(self.uglySide.call(
        'ritual_get_3QV414GCStateMachine5state',
    ))

  @timeLimit.GET
  def _getTimeLimit(self) -> int:
    """
    Reads Qt's data member 'std::chrono::microseconds
    QV4::GCStateMachine::timeLimit'.
    """
    #  reads the data member std::chrono::microseconds
    #      QV4::GCStateMachine::timeLimit
    return self.uglySide.call('ritual_get_3QV414GCStateMachine9timeLimit')

  @deadline.GET
  def _getDeadline(self) -> QDeadlineTimer:
    """
    Reads Qt's data member 'QDeadlineTimer QV4::GCStateMachine::deadline' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QV4::GCStateMachine. It keeps this object alive
    while it is held.
    """
    #  reads the data member QDeadlineTimer QV4::GCStateMachine::deadline
    address = self.uglySide.call('ritual_get_3QV414GCStateMachine8deadline')
    from ..QtCore import QDeadlineTimer
    return QDeadlineTimer._cuteInside(address, self)

  @mm.GET
  def _getMm(self) -> Optional[QV4.MemoryManager]:
    """
    Reads Qt's data member 'QV4::MemoryManager * QV4::GCStateMachine::mm'.
    """
    #  reads the data member MemoryManager * QV4::GCStateMachine::mm
    address = self.uglySide.call('ritual_get_3QV414GCStateMachine2mm')
    return QV4.MemoryManager._cuteAt(address)

  @collectTimings.GET
  def _getCollectTimings(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::GCStateMachine::collectTimings'.
    """
    #  reads the data member bool QV4::GCStateMachine::collectTimings
    return self.uglySide.call(
        'ritual_get_3QV414GCStateMachine14collectTimings',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @state.SET
  def _setState(self, value: GCState) -> None:
    """
    Writes Qt's data member 'QV4::GCStateMachine::GCState
    QV4::GCStateMachine::state'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, GCStateMachine.GCState):
      raise TypeException('state', value, GCStateMachine.GCState)
    #  writes the data member GCState QV4::GCStateMachine::state
    self.uglySide.call('ritual_set_3QV414GCStateMachine5state', value.value)

  @deadline.SET
  def _setDeadline(self, value: QDeadlineTimer) -> None:
    """
    Writes Qt's data member 'QDeadlineTimer QV4::GCStateMachine::deadline'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QDeadlineTimer
    if not isinstance(value, QDeadlineTimer):
      raise TypeException('deadline', value, QDeadlineTimer)
    #  writes the data member QDeadlineTimer QV4::GCStateMachine::deadline
    self.uglySide.call(
        'ritual_set_3QV414GCStateMachine8deadline', self._valueOf(value),
    )

  @mm.SET
  def _setMm(self, value: QV4.MemoryManager) -> None:
    """
    Writes Qt's data member 'QV4::MemoryManager * QV4::GCStateMachine::mm'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.MemoryManager, NoneType)):
      raise TypeException('mm', value, QV4.MemoryManager, NoneType)
    #  writes the data member MemoryManager * QV4::GCStateMachine::mm
    self.uglySide.call(
        'ritual_set_3QV414GCStateMachine2mm', self._addressOf(value),
    )

  @collectTimings.SET
  def _setCollectTimings(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QV4::GCStateMachine::collectTimings'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('collectTimings', value, bool)
    #  writes the data member bool QV4::GCStateMachine::collectTimings
    self.uglySide.call(
        'ritual_set_3QV414GCStateMachine14collectTimings', value,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'QV4::GCStateMachine::GCStateMachine()': Qt's library has no name
      for it, and its code in Qt's source does not compile apart from its
      file: use of undeclared identifier 'lcGcStepExecution'.
    - Qt's 'QV4::GCStateMachine::GCStateMachine(const QV4::GCStateMachine
      &other)': leans on
      'QV4::PersistentValueStorage::Iterator::Iterator(QV4::
      PersistentValueStorage::Iterator const&)', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.GCStateMachine.__init__' has no cute function yet. Qt's "
        "'QV4::GCStateMachine::GCStateMachine()': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier 'lcGcStepExecution'. Qt's "
        "'QV4::GCStateMachine::GCStateMachine(const QV4::GCStateMachine "
        "&other)': leans on "
        "'QV4::PersistentValueStorage::Iterator::Iterator(QV4::PersistentVal"
        "ueStorage::Iterator const&)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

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

  def step(self) -> None:
    """
    Calls Qt's 'void QV4::GCStateMachine::step()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-gcstatemachine.html#step
    """
    #  void QV4::GCStateMachine::step()
    self.uglySide.call('ritual_ZN3QV414GCStateMachine4stepEv')

  def inProgress(self) -> bool:
    """
    Calls Qt's 'bool QV4::GCStateMachine::inProgress()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-gcstatemachine.html#inProgress
    """
    #  bool QV4::GCStateMachine::inProgress()
    return self.uglySide.call('ritual_ZN3QV414GCStateMachine10inProgressEv')

  def reset(self) -> None:
    """
    Calls Qt's 'void QV4::GCStateMachine::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-gcstatemachine.html#reset
    """
    #  void QV4::GCStateMachine::reset()
    self.uglySide.call('ritual_ZN3QV414GCStateMachine5resetEv')

  def transition(self) -> None:
    """
    Calls Qt's 'void QV4::GCStateMachine::transition()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-gcstatemachine.html#transition
    """
    #  void QV4::GCStateMachine::transition()
    self.uglySide.call('ritual_ZN3QV414GCStateMachine10transitionEv')

  @overload(GCState)
  def handleTimeout(self, state: GCState) -> None:
    """
    Calls Qt's 'void QV4::GCStateMachine::handleTimeout(GCState state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-gcstatemachine.html#handleTimeout

    Parameters
    ----------

    state : GCState
      Passed on as its number.
    """
    #  void QV4::GCStateMachine::handleTimeout(GCState state)
    self.uglySide.call(
        'ritual_ZN3QV414GCStateMachine13handleTimeoutENS0_7GCStateE',
        state.value,
    )
