"""
QQmlChangeSet binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmlchangeset_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlChangeSet to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlChangeSet(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlChangeSet: a plain Python object standing in
  front of one C++ QQmlChangeSet.

  C++ hands a QQmlChangeSet around as a copy, so every C++ QQmlChangeSet
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlChangeSet that has a ritual and that Python can
  call so far, 11 names in all: 'removes', 'inserts', 'changes', 'insert',
  'remove', 'move', 'change', 'apply', 'isEmpty', 'clear', 'difference'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QQmlChangeSet that Python can read are attributes, 4 in all:
  'm_removes', 'm_inserts', 'm_changes', 'm_difference'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQmlChangeSet::qt_qmlMarker_anonymous()': one of Qt's own
    inner workings.
  - Qt's 'QQmlChangeSet::~QQmlChangeSet()': the destructor: Python removes
    its C++ QQmlChangeSet by it, and has no other use for it.
  - Qt's 'QQmlChangeSet &QQmlChangeSet::operator=(const QQmlChangeSet
    &changeSet)': assignment: Python binds a name and has no operator for it.

  What has no ritual
  ------------------

  3 of the 25 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQmlChangeSet is created at the first use, not by
    'QQmlChangeSet(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlChangeSet back gives a copy the ritual made for
    Python, in a new cute QQmlChangeSet.
  """

  #  The enums Qt writes inside QQmlChangeSet, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQmlChangeSet::QmlIsAnonymous' of Qt, with the 1 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    yes = Kee[int](1)

  #  The classes Qt writes inside QQmlChangeSet, each a class in here as in
  #  C++.

  class Change(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlChangeSet::Change: a plain Python object
    standing in front of one C++ QQmlChangeSet::Change.

    C++ hands a QQmlChangeSet::Change around as a copy, so every C++
    QQmlChangeSet::Change behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QQmlChangeSet::Change that has a ritual and that
    Python can call so far, 3 names in all: 'isMove', 'start', 'end'. It can
    be made from Python, in 3 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'MoveKey QQmlChangeSet::Change::moveKey(int index) const': gives
      'QQmlChangeSet::MoveKey', which stands beside this class inside
      'QQmlChangeSet' and cannot be named from here.
    - Qt's 'QQmlChangeSet::Change::~Change()': the destructor: Python removes
      its C++ QQmlChangeSet::Change by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQmlChangeSet::Change is created at the first use, not by
      'QQmlChangeSet::Change(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlChangeSet::Change back gives a copy the ritual
      made for Python, in a new cute QQmlChangeSet::Change.
    - Each name of Qt's QQmlChangeSet::Change that has no cute function yet,
      'moveKey', holds a function that raises 'NotImplementedError', and its
      docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlChangeSet::Change'

    #  Qt's '~QQmlChangeSet::Change()'. Naming it makes this a value class:
    #  Python owns every C++ QQmlChangeSet::Change behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QQmlChangeSet6ChangeD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def isMove(self) -> bool:
      """
      Calls Qt's 'bool QQmlChangeSet::Change::isMove() const'.

      Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset-change.html#isMove
      """
      #  bool QQmlChangeSet::Change::isMove() const
      return self.uglySide.call('ritual_ZNK13QQmlChangeSet6Change6isMoveEv')

    def start(self) -> int:
      """
      Calls Qt's 'int QQmlChangeSet::Change::start() const'.

      Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset-change.html#start
      """
      #  int QQmlChangeSet::Change::start() const
      return self.uglySide.call('ritual_ZNK13QQmlChangeSet6Change5startEv')

    def end(self) -> int:
      """
      Calls Qt's 'int QQmlChangeSet::Change::end() const'.

      Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset-change.html#end
      """
      #  int QQmlChangeSet::Change::end() const
      return self.uglySide.call('ritual_ZNK13QQmlChangeSet6Change3endEv')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Change:
      """
      Gives a new QQmlChangeSet::Change made by Qt's copy constructor: a C++
      QQmlChangeSet::Change of its own, which Python owns, holding what this
      one holds.
      """
      return QQmlChangeSet.Change(self)

    def __deepcopy__(self, memo: dict) -> Change:
      """As '__copy__': C++ copies a QQmlChangeSet::Change whole."""
      return QQmlChangeSet.Change(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QQmlChangeSet::Change::Change()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset-change.html#Change
      """
      #  QQmlChangeSet::Change::Change()
      self._noteCreation(QQmlChangeSet.Change, lambda: Rituals.callFrom(
          'QtQmlModels', 'ritual_ZN13QQmlChangeSet6ChangeC1Ev',
      ))

    @overload(int, int)
    @overload(int, int, int)
    @overload(int, int, int, int)
    def __init__(
        self,
        index: int,
        count: int,
        moveId: int = -1,
        offset: int = 0,
    ) -> None:
      """
      Notes what was given, for Qt's 'QQmlChangeSet::Change::Change(int
      index, int count, int moveId, int offset)', which is called at the
      first use.

      Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset-change.html#Change

      Parameters
      ----------

      index : int
        Passed on as it is.

      count : int
        Passed on as it is.

      moveId : int
        Passed on as it is. May be left out, as in Qt: it is then -1.

      offset : int
        Passed on as it is. May be left out, as in Qt: it is then 0.
      """
      #  QQmlChangeSet::Change::Change(int index, int count, int moveId, int
      #      offset)
      self._noteCreation(QQmlChangeSet.Change, lambda: Rituals.callFrom(
          'QtQmlModels', 'ritual_ZN13QQmlChangeSet6ChangeC1Eiiii',
          index, count, moveId, offset,
      ))

    @overload(THIS)
    def __init__(self, other: QQmlChangeSet.Change) -> None:
      """
      Notes what was given, for Qt's 'QQmlChangeSet::Change::Change(const
      QQmlChangeSet::Change &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset-change.html#Change

      Parameters
      ----------

      other : QQmlChangeSet.Change
        Passed on as a value: Qt reads the C++ QQmlChangeSet::Change, which
        stays Python's own.
      """
      #  QQmlChangeSet::Change::Change(const QQmlChangeSet::Change &other)
      self._noteCreation(QQmlChangeSet.Change, lambda: Rituals.callFrom(
          'QtQmlModels', 'ritual_ZN13QQmlChangeSet6ChangeC1ERKS0_',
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
    def moveKey(*__, **_) -> Never:
      """
      Qt's 'MoveKey QQmlChangeSet::Change::moveKey(int index) const': gives
      'QQmlChangeSet::MoveKey', which stands beside this class inside
      'QQmlChangeSet' and cannot be named from here.
      """
      raise NotImplementedError(
          "'QQmlChangeSet.Change.moveKey' has no cute function yet. Qt's "
          "'MoveKey QQmlChangeSet::Change::moveKey(int index) const': gives "
          "'QQmlChangeSet::MoveKey', which stands beside this class inside "
          "'QQmlChangeSet' and cannot be named from here.")

  #  Qt's 'QList<QQmlChangeSet::Change>': the list of QQmlChangeSet::Change,
  #  which 'QList[Change]' gives. It is made here, so that there is one as
  #  soon as there can be a QQmlChangeSet::Change.
  QList.createSpecialization(
      Change, 'value',
      make='ritual_list_make_QQmlChangeSet__Change',
      add='ritual_list_add_QQmlChangeSet__Change',
      size='ritual_list_size_QQmlChangeSet__Change',
      at='ritual_list_at_QQmlChangeSet__Change',
      drop='ritual_list_drop_QQmlChangeSet__Change',
  )

  class ChangeData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlChangeSet::ChangeData: a plain Python object
    standing in front of one C++ QQmlChangeSet::ChangeData.

    C++ hands a QQmlChangeSet::ChangeData around as a copy, so every C++
    QQmlChangeSet::ChangeData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQmlChangeSet::ChangeData yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlChangeSet::ChangeData that Python can read are attributes, 4 in all:
    'index', 'count', 'moveId', 'offset'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlChangeSet::ChangeData::~ChangeData()': the destructor: Python
      removes its C++ QQmlChangeSet::ChangeData by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QQmlChangeSet::ChangeData is created at the first use, not by
      'QQmlChangeSet::ChangeData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlChangeSet::ChangeData back gives a copy the
      ritual made for Python, in a new cute QQmlChangeSet::ChangeData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlChangeSet::ChangeData'

    #  Qt's '~QQmlChangeSet::ChangeData()'. Naming it makes this a value
    #  class: Python owns every C++ QQmlChangeSet::ChangeData behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QQmlChangeSet10ChangeDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlChangeSet::ChangeData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    index = Field()
    count = Field()
    moveId = Field()
    offset = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @index.GET
    def _getIndex(self) -> int:
      """
      Reads Qt's data member 'int QQmlChangeSet::ChangeData::index'.
      """
      #  reads the data member int QQmlChangeSet::ChangeData::index
      return self.uglySide.call(
          'ritual_get_13QQmlChangeSet10ChangeData5index',
      )

    @count.GET
    def _getCount(self) -> int:
      """
      Reads Qt's data member 'int QQmlChangeSet::ChangeData::count'.
      """
      #  reads the data member int QQmlChangeSet::ChangeData::count
      return self.uglySide.call(
          'ritual_get_13QQmlChangeSet10ChangeData5count',
      )

    @moveId.GET
    def _getMoveId(self) -> int:
      """
      Reads Qt's data member 'int QQmlChangeSet::ChangeData::moveId'.
      """
      #  reads the data member int QQmlChangeSet::ChangeData::moveId
      return self.uglySide.call(
          'ritual_get_13QQmlChangeSet10ChangeData6moveId',
      )

    @offset.GET
    def _getOffset(self) -> int:
      """
      Reads Qt's data member 'int QQmlChangeSet::ChangeData::offset'.
      """
      #  reads the data member int QQmlChangeSet::ChangeData::offset
      return self.uglySide.call(
          'ritual_get_13QQmlChangeSet10ChangeData6offset',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @index.SET
    def _setIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int QQmlChangeSet::ChangeData::index'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('index', value, int)
      #  writes the data member int QQmlChangeSet::ChangeData::index
      self.uglySide.call(
          'ritual_set_13QQmlChangeSet10ChangeData5index', value,
      )

    @count.SET
    def _setCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int QQmlChangeSet::ChangeData::count'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('count', value, int)
      #  writes the data member int QQmlChangeSet::ChangeData::count
      self.uglySide.call(
          'ritual_set_13QQmlChangeSet10ChangeData5count', value,
      )

    @moveId.SET
    def _setMoveId(self, value: int) -> None:
      """
      Writes Qt's data member 'int QQmlChangeSet::ChangeData::moveId'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('moveId', value, int)
      #  writes the data member int QQmlChangeSet::ChangeData::moveId
      self.uglySide.call(
          'ritual_set_13QQmlChangeSet10ChangeData6moveId', value,
      )

    @offset.SET
    def _setOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'int QQmlChangeSet::ChangeData::offset'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('offset', value, int)
      #  writes the data member int QQmlChangeSet::ChangeData::offset
      self.uglySide.call(
          'ritual_set_13QQmlChangeSet10ChangeData6offset', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ChangeData:
      """
      Gives a new QQmlChangeSet::ChangeData made by Qt's copy constructor: a
      C++ QQmlChangeSet::ChangeData of its own, which Python owns, holding
      what this one holds.
      """
      return QQmlChangeSet.ChangeData(self)

    def __deepcopy__(self, memo: dict) -> ChangeData:
      """As '__copy__': C++ copies a QQmlChangeSet::ChangeData whole."""
      return QQmlChangeSet.ChangeData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlChangeSet::ChangeData::ChangeData()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlchangeset-changedata.html#ChangeData
      """
      #  QQmlChangeSet::ChangeData::ChangeData()
      self._noteCreation(QQmlChangeSet.ChangeData, lambda: Rituals.callFrom(
          'QtQmlModels', 'ritual_ZN13QQmlChangeSet10ChangeDataC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QQmlChangeSet.ChangeData) -> None:
      """
      Notes what was given, for Qt's
      'QQmlChangeSet::ChangeData::ChangeData(const QQmlChangeSet::ChangeData
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlchangeset-changedata.html#ChangeData

      Parameters
      ----------

      other : QQmlChangeSet.ChangeData
        Passed on as a value: Qt reads the C++ QQmlChangeSet::ChangeData,
        which stays Python's own.
      """
      #  QQmlChangeSet::ChangeData::ChangeData(const
      #      QQmlChangeSet::ChangeData &other)
      self._noteCreation(QQmlChangeSet.ChangeData, lambda: Rituals.callFrom(
          'QtQmlModels', 'ritual_ZN13QQmlChangeSet10ChangeDataC1ERKS0_',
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

  class MoveKey(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlChangeSet::MoveKey: a plain Python object
    standing in front of one C++ QQmlChangeSet::MoveKey.

    C++ hands a QQmlChangeSet::MoveKey around as a copy, so every C++
    QQmlChangeSet::MoveKey behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlChangeSet::MoveKey yet. It can be made from
    Python, in 3 ways; see '__init__'. The data members of Qt's
    QQmlChangeSet::MoveKey that Python can read are attributes, 2 in all:
    'moveId', 'offset'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlChangeSet::MoveKey::~MoveKey()': the destructor: Python
      removes its C++ QQmlChangeSet::MoveKey by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QQmlChangeSet::MoveKey is created at the first use, not by
      'QQmlChangeSet::MoveKey(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlChangeSet::MoveKey back gives a copy the ritual
      made for Python, in a new cute QQmlChangeSet::MoveKey.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlChangeSet::MoveKey'

    #  Qt's '~QQmlChangeSet::MoveKey()'. Naming it makes this a value class:
    #  Python owns every C++ QQmlChangeSet::MoveKey behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QQmlChangeSet7MoveKeyD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlChangeSet::MoveKey, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    moveId = Field()
    offset = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @moveId.GET
    def _getMoveId(self) -> int:
      """
      Reads Qt's data member 'int QQmlChangeSet::MoveKey::moveId'.
      """
      #  reads the data member int QQmlChangeSet::MoveKey::moveId
      return self.uglySide.call('ritual_get_13QQmlChangeSet7MoveKey6moveId')

    @offset.GET
    def _getOffset(self) -> int:
      """
      Reads Qt's data member 'int QQmlChangeSet::MoveKey::offset'.
      """
      #  reads the data member int QQmlChangeSet::MoveKey::offset
      return self.uglySide.call('ritual_get_13QQmlChangeSet7MoveKey6offset')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @moveId.SET
    def _setMoveId(self, value: int) -> None:
      """
      Writes Qt's data member 'int QQmlChangeSet::MoveKey::moveId'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('moveId', value, int)
      #  writes the data member int QQmlChangeSet::MoveKey::moveId
      self.uglySide.call('ritual_set_13QQmlChangeSet7MoveKey6moveId', value)

    @offset.SET
    def _setOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'int QQmlChangeSet::MoveKey::offset'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('offset', value, int)
      #  writes the data member int QQmlChangeSet::MoveKey::offset
      self.uglySide.call('ritual_set_13QQmlChangeSet7MoveKey6offset', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> MoveKey:
      """
      Gives a new QQmlChangeSet::MoveKey made by Qt's copy constructor: a C++
      QQmlChangeSet::MoveKey of its own, which Python owns, holding what this
      one holds.
      """
      return QQmlChangeSet.MoveKey(self)

    def __deepcopy__(self, memo: dict) -> MoveKey:
      """As '__copy__': C++ copies a QQmlChangeSet::MoveKey whole."""
      return QQmlChangeSet.MoveKey(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QQmlChangeSet::MoveKey::MoveKey()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlchangeset-movekey.html#MoveKey
      """
      #  QQmlChangeSet::MoveKey::MoveKey()
      self._noteCreation(QQmlChangeSet.MoveKey, lambda: Rituals.callFrom(
          'QtQmlModels', 'ritual_ZN13QQmlChangeSet7MoveKeyC1Ev',
      ))

    @overload(int, int)
    def __init__(self, moveId: int, offset: int) -> None:
      """
      Notes what was given, for Qt's 'QQmlChangeSet::MoveKey::MoveKey(int
      moveId, int offset)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlchangeset-movekey.html#MoveKey

      Parameters
      ----------

      moveId : int
        Passed on as it is.

      offset : int
        Passed on as it is.
      """
      #  QQmlChangeSet::MoveKey::MoveKey(int moveId, int offset)
      self._noteCreation(QQmlChangeSet.MoveKey, lambda: Rituals.callFrom(
          'QtQmlModels', 'ritual_ZN13QQmlChangeSet7MoveKeyC1Eii',
          moveId, offset,
      ))

    @overload(THIS)
    def __init__(self, other: QQmlChangeSet.MoveKey) -> None:
      """
      Notes what was given, for Qt's 'QQmlChangeSet::MoveKey::MoveKey(const
      QQmlChangeSet::MoveKey &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlchangeset-movekey.html#MoveKey

      Parameters
      ----------

      other : QQmlChangeSet.MoveKey
        Passed on as a value: Qt reads the C++ QQmlChangeSet::MoveKey, which
        stays Python's own.
      """
      #  QQmlChangeSet::MoveKey::MoveKey(const QQmlChangeSet::MoveKey &other)
      self._noteCreation(QQmlChangeSet.MoveKey, lambda: Rituals.callFrom(
          'QtQmlModels', 'ritual_ZN13QQmlChangeSet7MoveKeyC1ERKS0_',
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
  __qt_class__ = 'QQmlChangeSet'

  #  Qt's '~QQmlChangeSet()'. Naming it makes this a value class: Python owns
  #  every C++ QQmlChangeSet behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QQmlChangeSetD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlChangeSet, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_removes = Field()
  m_inserts = Field()
  m_changes = Field()
  m_difference = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_removes.GET
  def _getM_removes(self) -> QList[Change]:
    """
    Reads Qt's data member 'QList<QQmlChangeSet::Change>
    QQmlChangeSet::m_removes' in place: what it gives stands for the member
    itself, and a change made through it changes this QQmlChangeSet. It keeps
    this object alive while it is held.
    """
    #  reads the data member QList<Change> QQmlChangeSet::m_removes
    address = self.uglySide.call('ritual_get_13QQmlChangeSet9m_removes')
    return QList[QQmlChangeSet.Change]._cuteInside(address, self)

  @m_inserts.GET
  def _getM_inserts(self) -> QList[Change]:
    """
    Reads Qt's data member 'QList<QQmlChangeSet::Change>
    QQmlChangeSet::m_inserts' in place: what it gives stands for the member
    itself, and a change made through it changes this QQmlChangeSet. It keeps
    this object alive while it is held.
    """
    #  reads the data member QList<Change> QQmlChangeSet::m_inserts
    address = self.uglySide.call('ritual_get_13QQmlChangeSet9m_inserts')
    return QList[QQmlChangeSet.Change]._cuteInside(address, self)

  @m_changes.GET
  def _getM_changes(self) -> QList[Change]:
    """
    Reads Qt's data member 'QList<QQmlChangeSet::Change>
    QQmlChangeSet::m_changes' in place: what it gives stands for the member
    itself, and a change made through it changes this QQmlChangeSet. It keeps
    this object alive while it is held.
    """
    #  reads the data member QList<Change> QQmlChangeSet::m_changes
    address = self.uglySide.call('ritual_get_13QQmlChangeSet9m_changes')
    return QList[QQmlChangeSet.Change]._cuteInside(address, self)

  @m_difference.GET
  def _getM_difference(self) -> int:
    """
    Reads Qt's data member 'int QQmlChangeSet::m_difference'.
    """
    #  reads the data member int QQmlChangeSet::m_difference
    return self.uglySide.call('ritual_get_13QQmlChangeSet12m_difference')

  def removes(self) -> QList[Change]:
    """
    Calls Qt's 'const QList<Change> &QQmlChangeSet::removes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset.html#removes

    Returns
    -------

    QList[Change]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<Change> &QQmlChangeSet::removes() const
    address = self.uglySide.call('ritual_ZNK13QQmlChangeSet7removesEv')
    return QList[QQmlChangeSet.Change]._cuteOwning(address)

  def inserts(self) -> QList[Change]:
    """
    Calls Qt's 'const QList<Change> &QQmlChangeSet::inserts() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset.html#inserts

    Returns
    -------

    QList[Change]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<Change> &QQmlChangeSet::inserts() const
    address = self.uglySide.call('ritual_ZNK13QQmlChangeSet7insertsEv')
    return QList[QQmlChangeSet.Change]._cuteOwning(address)

  def changes(self) -> QList[Change]:
    """
    Calls Qt's 'const QList<Change> &QQmlChangeSet::changes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset.html#changes

    Returns
    -------

    QList[Change]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<Change> &QQmlChangeSet::changes() const
    address = self.uglySide.call('ritual_ZNK13QQmlChangeSet7changesEv')
    return QList[QQmlChangeSet.Change]._cuteOwning(address)

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QQmlChangeSet::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset.html#isEmpty
    """
    #  bool QQmlChangeSet::isEmpty() const
    return self.uglySide.call('ritual_ZNK13QQmlChangeSet7isEmptyEv')

  def difference(self) -> int:
    """
    Calls Qt's 'int QQmlChangeSet::difference() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset.html#difference
    """
    #  int QQmlChangeSet::difference() const
    return self.uglySide.call('ritual_ZNK13QQmlChangeSet10differenceEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_removes.SET
  def _setM_removes(self, value: QList[Change]) -> None:
    """
    Writes Qt's data member 'QList<QQmlChangeSet::Change>
    QQmlChangeSet::m_removes'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlChangeSet.Change](value)
    if not isinstance(value, QList[QQmlChangeSet.Change]):
      raise TypeException('m_removes', value, QList[QQmlChangeSet.Change])
    #  writes the data member QList<Change> QQmlChangeSet::m_removes
    self.uglySide.call(
        'ritual_set_13QQmlChangeSet9m_removes', self._valueOf(value),
    )

  @m_inserts.SET
  def _setM_inserts(self, value: QList[Change]) -> None:
    """
    Writes Qt's data member 'QList<QQmlChangeSet::Change>
    QQmlChangeSet::m_inserts'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlChangeSet.Change](value)
    if not isinstance(value, QList[QQmlChangeSet.Change]):
      raise TypeException('m_inserts', value, QList[QQmlChangeSet.Change])
    #  writes the data member QList<Change> QQmlChangeSet::m_inserts
    self.uglySide.call(
        'ritual_set_13QQmlChangeSet9m_inserts', self._valueOf(value),
    )

  @m_changes.SET
  def _setM_changes(self, value: QList[Change]) -> None:
    """
    Writes Qt's data member 'QList<QQmlChangeSet::Change>
    QQmlChangeSet::m_changes'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlChangeSet.Change](value)
    if not isinstance(value, QList[QQmlChangeSet.Change]):
      raise TypeException('m_changes', value, QList[QQmlChangeSet.Change])
    #  writes the data member QList<Change> QQmlChangeSet::m_changes
    self.uglySide.call(
        'ritual_set_13QQmlChangeSet9m_changes', self._valueOf(value),
    )

  @m_difference.SET
  def _setM_difference(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlChangeSet::m_difference'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_difference', value, int)
    #  writes the data member int QQmlChangeSet::m_difference
    self.uglySide.call('ritual_set_13QQmlChangeSet12m_difference', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlChangeSet:
    """
    Gives a new QQmlChangeSet made by Qt's copy constructor: a C++
    QQmlChangeSet of its own, which Python owns, holding what this one holds.
    """
    return QQmlChangeSet(self)

  def __deepcopy__(self, memo: dict) -> QQmlChangeSet:
    """As '__copy__': C++ copies a QQmlChangeSet whole."""
    return QQmlChangeSet(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlChangeSet::QQmlChangeSet()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset.html#QQmlChangeSet
    """
    #  QQmlChangeSet::QQmlChangeSet()
    self._noteCreation(QQmlChangeSet, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN13QQmlChangeSetC1Ev',
    ))

  @overload(THIS)
  def __init__(self, changeSet: QQmlChangeSet) -> None:
    """
    Notes what was given, for Qt's 'QQmlChangeSet::QQmlChangeSet(const
    QQmlChangeSet &changeSet)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset.html#QQmlChangeSet

    Parameters
    ----------

    changeSet : QQmlChangeSet
      Passed on as a value: Qt reads the C++ QQmlChangeSet, which stays
      Python's own.
    """
    #  QQmlChangeSet::QQmlChangeSet(const QQmlChangeSet &changeSet)
    self._noteCreation(QQmlChangeSet, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN13QQmlChangeSetC1ERKS_',
        self._valueOf(changeSet),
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

  @overload(int, int)
  def insert(self, index: int, count: int) -> None:
    """
    Calls Qt's 'void QQmlChangeSet::insert(int index, int count)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset.html#insert

    Parameters
    ----------

    index : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QQmlChangeSet::insert(int index, int count)
    self.uglySide.call('ritual_ZN13QQmlChangeSet6insertEii', index, count)

  @overload(QList[Change])
  def insert(self, inserts: QList[Change]) -> None:
    """
    Calls Qt's 'void QQmlChangeSet::insert(const QList<Change> &inserts)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset.html#insert

    Parameters
    ----------

    inserts : QList[Change]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQmlChangeSet::insert(const QList<Change> &inserts)
    self.uglySide.call(
        'ritual_ZN13QQmlChangeSet6insertERK5QListINS_6ChangeEE',
        self._valueOf(inserts),
    )

  @overload(int, int)
  def remove(self, index: int, count: int) -> None:
    """
    Calls Qt's 'void QQmlChangeSet::remove(int index, int count)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset.html#remove

    Parameters
    ----------

    index : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QQmlChangeSet::remove(int index, int count)
    self.uglySide.call('ritual_ZN13QQmlChangeSet6removeEii', index, count)

  @overload(QList[Change])
  @overload(QList[Change], int)
  @overload(QList[Change], NoneType)
  def remove(
      self,
      removes: QList[Change],
      inserts: Optional[int] = None,
  ) -> None:
    """
    Calls Qt's 'void QQmlChangeSet::remove(const QList<Change> &removes,
    QList<Change> *inserts)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset.html#remove

    Parameters
    ----------

    removes : QList[Change]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    inserts : Optional[int]
      The address of a 'QList<QQmlChangeSet::Change>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address. May be left out, as in Qt: it is then None.
    """
    #  void QQmlChangeSet::remove(const QList<Change> &removes, QList<Change>
    #      *inserts)
    self.uglySide.call(
        'ritual_ZN13QQmlChangeSet6removeERK5QListINS_6ChangeEEPS2_',
        self._valueOf(removes), inserts,
    )

  @overload(int, NoneType)
  @overload(NoneType, int)
  @overload(NoneType, NoneType)
  def remove(self, removes: Optional[int], inserts: Optional[int]) -> None:
    """
    Calls Qt's 'void QQmlChangeSet::remove(QList<Change> *removes,
    QList<Change> *inserts)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset.html#remove

    Parameters
    ----------

    removes : Optional[int]
      The address of a 'QList<QQmlChangeSet::Change>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    inserts : Optional[int]
      The address of a 'QList<QQmlChangeSet::Change>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQmlChangeSet::remove(QList<Change> *removes, QList<Change>
    #      *inserts)
    self.uglySide.call(
        'ritual_ZN13QQmlChangeSet6removeEP5QListINS_6ChangeEES3_',
        removes, inserts,
    )

  @overload(int, int, int, int)
  def move(self, from_: int, to: int, count: int, moveId: int) -> None:
    """
    Calls Qt's 'void QQmlChangeSet::move(int from, int to, int count, int
    moveId)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset.html#move

    Parameters
    ----------

    from_ : int
      Passed on as it is.

    to : int
      Passed on as it is.

    count : int
      Passed on as it is.

    moveId : int
      Passed on as it is.
    """
    #  void QQmlChangeSet::move(int from, int to, int count, int moveId)
    self.uglySide.call(
        'ritual_ZN13QQmlChangeSet4moveEiiii', from_, to, count, moveId,
    )

  @overload(QList[Change], QList[Change])
  def move(self, removes: QList[Change], inserts: QList[Change]) -> None:
    """
    Calls Qt's 'void QQmlChangeSet::move(const QList<Change> &removes, const
    QList<Change> &inserts)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset.html#move

    Parameters
    ----------

    removes : QList[Change]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    inserts : QList[Change]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQmlChangeSet::move(const QList<Change> &removes, const
    #      QList<Change> &inserts)
    self.uglySide.call(
        'ritual_ZN13QQmlChangeSet4moveERK5QListINS_6ChangeEES4_',
        self._valueOf(removes), self._valueOf(inserts),
    )

  @overload(int, int)
  def change(self, index: int, count: int) -> None:
    """
    Calls Qt's 'void QQmlChangeSet::change(int index, int count)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset.html#change

    Parameters
    ----------

    index : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QQmlChangeSet::change(int index, int count)
    self.uglySide.call('ritual_ZN13QQmlChangeSet6changeEii', index, count)

  @overload(QList[Change])
  def change(self, changes: QList[Change]) -> None:
    """
    Calls Qt's 'void QQmlChangeSet::change(const QList<Change> &changes)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset.html#change

    Parameters
    ----------

    changes : QList[Change]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQmlChangeSet::change(const QList<Change> &changes)
    self.uglySide.call(
        'ritual_ZN13QQmlChangeSet6changeERK5QListINS_6ChangeEE',
        self._valueOf(changes),
    )

  @overload(int)
  @overload(NoneType)
  def change(self, changes: Optional[int]) -> None:
    """
    Calls Qt's 'void QQmlChangeSet::change(QList<Change> *changes)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset.html#change

    Parameters
    ----------

    changes : Optional[int]
      The address of a 'QList<QQmlChangeSet::Change>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQmlChangeSet::change(QList<Change> *changes)
    self.uglySide.call(
        'ritual_ZN13QQmlChangeSet6changeEP5QListINS_6ChangeEE', changes,
    )

  @overload(THIS)
  def apply(self, changeSet: QQmlChangeSet) -> None:
    """
    Calls Qt's 'void QQmlChangeSet::apply(const QQmlChangeSet &changeSet)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset.html#apply

    Parameters
    ----------

    changeSet : QQmlChangeSet
      Passed on as a value: Qt reads the C++ QQmlChangeSet, which stays
      Python's own.
    """
    #  void QQmlChangeSet::apply(const QQmlChangeSet &changeSet)
    self.uglySide.call(
        'ritual_ZN13QQmlChangeSet5applyERKS_', self._valueOf(changeSet),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QQmlChangeSet::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlchangeset.html#clear
    """
    #  void QQmlChangeSet::clear()
    self.uglySide.call('ritual_ZN13QQmlChangeSet5clearEv')
