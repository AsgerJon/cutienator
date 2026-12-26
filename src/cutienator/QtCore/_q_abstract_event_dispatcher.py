"""
QAbstractEventDispatcher binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qabstracteventdispatcher.h, Qt 6.12.0. Changes made here are lost,
#  save 'instance', written by hand on 2026-12-16, and '_neededBy', written
#  by hand on 2026-12-24, and '_setInterval' of TimerInfoV2 on 2026-12-26
#  (the ledger's P351), and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import Qt, QEventLoop, QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from . import QAbstractNativeEventFilter, QByteArray, QMetaObject
  from . import QSocketNotifier, QThread
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractNativeEventFilter = WAIT['QAbstractNativeEventFilter']
  QByteArray = WAIT['QByteArray']
  QSocketNotifier = WAIT['QSocketNotifier']
  QThread = WAIT['QThread']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractEventDispatcher(QObject):
  """
  The cute side of Qt's QAbstractEventDispatcher: a plain Python object
  standing in front of one C++ QAbstractEventDispatcher.

  It is built on the cute 'QObject', as Qt's QAbstractEventDispatcher is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractEventDispatcher that has a ritual and that
  Python can call so far, 21 names in all: 'metaObject', 'tr', 'instance',
  'processEvents', 'registerSocketNotifier', 'unregisterSocketNotifier',
  'registerTimer', 'unregisterTimer', 'unregisterTimers', 'registeredTimers',
  'remainingTime', 'timersForObject', 'wakeUp', 'interrupt', 'startingUp',
  'closingDown', 'installNativeEventFilter', 'removeNativeEventFilter',
  'filterNativeEvent', 'aboutToBlock', 'awake'. It can be made from Python,
  in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAbstractEventDispatcher::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QAbstractEventDispatcher::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QAbstractEventDispatcher::~QAbstractEventDispatcher()': the
    destructor: Python never removes a C++ QAbstractEventDispatcher.
  - Qt's 'int QAbstractEventDispatcher::registerTimer(qint64 interval,
    Qt::TimerType timerType, QObject *object)': takes in Python what
    'Qt::TimerId QAbstractEventDispatcher::registerTimer(Duration interval,
    Qt::TimerType timerType, QObject *object)' takes.

  What has no ritual
  ------------------

  5 of the 35 functions Qt declares: 5 not a gap.

  What to expect
  --------------

  - The C++ QAbstractEventDispatcher is created by
    'QAbstractEventDispatcher(...)' at once, as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractEventDispatcher.
  - Qt tells when it has removed the C++ QAbstractEventDispatcher. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The classes Qt writes inside QAbstractEventDispatcher, each a class in
  #  here as in C++.

  class TimerInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QAbstractEventDispatcher::TimerInfo: a plain Python
    object standing in front of one C++ QAbstractEventDispatcher::TimerInfo.

    C++ hands a QAbstractEventDispatcher::TimerInfo around as a copy, so
    every C++ QAbstractEventDispatcher::TimerInfo behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QAbstractEventDispatcher::TimerInfo yet. It can be
    made from Python, in 3 ways; see '__init__'. The data members of Qt's
    QAbstractEventDispatcher::TimerInfo that Python can read are attributes,
    3 in all: 'timerId', 'interval', 'timerType'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QAbstractEventDispatcher::TimerInfo::~TimerInfo()': the
      destructor: Python removes its C++ QAbstractEventDispatcher::TimerInfo
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QAbstractEventDispatcher::TimerInfo is created by
      'QAbstractEventDispatcher::TimerInfo(...)' at once where it is handed a
      cute object, a list, a map or memory, which Qt reads as it is then, as
      C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QAbstractEventDispatcher::TimerInfo back gives a
      copy the ritual made for Python, in a new cute
      QAbstractEventDispatcher::TimerInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QAbstractEventDispatcher::TimerInfo'

    #  Qt's '~QAbstractEventDispatcher::TimerInfo()'. Naming it makes this a
    #  value class: Python owns every C++ QAbstractEventDispatcher::TimerInfo
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN24QAbstractEventDispatcher9TimerInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QAbstractEventDispatcher::TimerInfo, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    timerId = Field()
    interval = Field()
    timerType = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @timerId.GET
    def _getTimerId(self) -> int:
      """
      Reads Qt's data member 'int
      QAbstractEventDispatcher::TimerInfo::timerId'.
      """
      #  reads the data member int
      #      QAbstractEventDispatcher::TimerInfo::timerId
      return self.uglySide.call(
          'ritual_get_24QAbstractEventDispatcher9TimerInfo7timerId',
      )

    @interval.GET
    def _getInterval(self) -> int:
      """
      Reads Qt's data member 'int
      QAbstractEventDispatcher::TimerInfo::interval'.
      """
      #  reads the data member int
      #      QAbstractEventDispatcher::TimerInfo::interval
      return self.uglySide.call(
          'ritual_get_24QAbstractEventDispatcher9TimerInfo8interval',
      )

    @timerType.GET
    def _getTimerType(self) -> Qt.TimerType:
      """
      Reads Qt's data member 'Qt::TimerType
      QAbstractEventDispatcher::TimerInfo::timerType'.
      """
      #  reads the data member Qt::TimerType
      #      QAbstractEventDispatcher::TimerInfo::timerType
      return Qt.TimerType(self.uglySide.call(
          'ritual_get_24QAbstractEventDispatcher9TimerInfo9timerType',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @timerId.SET
    def _setTimerId(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QAbstractEventDispatcher::TimerInfo::timerId'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('timerId', value, int)
      #  writes the data member int
      #      QAbstractEventDispatcher::TimerInfo::timerId
      self.uglySide.call(
          'ritual_set_24QAbstractEventDispatcher9TimerInfo7timerId', value,
      )

    @interval.SET
    def _setInterval(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QAbstractEventDispatcher::TimerInfo::interval'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('interval', value, int)
      #  writes the data member int
      #      QAbstractEventDispatcher::TimerInfo::interval
      self.uglySide.call(
          'ritual_set_24QAbstractEventDispatcher9TimerInfo8interval', value,
      )

    @timerType.SET
    def _setTimerType(self, value: Qt.TimerType) -> None:
      """
      Writes Qt's data member 'Qt::TimerType
      QAbstractEventDispatcher::TimerInfo::timerType'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.TimerType):
        raise TypeException('timerType', value, Qt.TimerType)
      #  writes the data member Qt::TimerType
      #      QAbstractEventDispatcher::TimerInfo::timerType
      self.uglySide.call(
          'ritual_set_24QAbstractEventDispatcher9TimerInfo9timerType',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TimerInfo:
      """
      Gives a new QAbstractEventDispatcher::TimerInfo made by Qt's copy
      constructor: a C++ QAbstractEventDispatcher::TimerInfo of its own,
      which Python owns, holding what this one holds.
      """
      return QAbstractEventDispatcher.TimerInfo(self)

    def __deepcopy__(self, memo: dict) -> TimerInfo:
      """As '__copy__': C++ copies a QAbstractEventDispatcher::TimerInfo whole."""
      return QAbstractEventDispatcher.TimerInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QAbstractEventDispatcher::TimerInfo::TimerInfo()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qabstracteventdispatcher-timerinfo.html
      """
      #  QAbstractEventDispatcher::TimerInfo::TimerInfo()
      self._noteCreation(
          QAbstractEventDispatcher.TimerInfo, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN24QAbstractEventDispatcher9TimerInfoC1Ev',
          ))

    @overload(int, int, Qt.TimerType)
    def __init__(self, id: int, i: int, t: Qt.TimerType) -> None:
      """
      Notes what was given, for Qt's
      'QAbstractEventDispatcher::TimerInfo::TimerInfo(int id, int i,
      Qt::TimerType t)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qabstracteventdispatcher-timerinfo.html

      Parameters
      ----------

      id : int
        Passed on as it is.

      i : int
        Passed on as it is.

      t : Qt.TimerType
        Passed on as its number.
      """
      #  QAbstractEventDispatcher::TimerInfo::TimerInfo(int id, int i,
      #      Qt::TimerType t)
      self._noteCreation(
          QAbstractEventDispatcher.TimerInfo, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN24QAbstractEventDispatcher9TimerInfoC1EiiN2Qt9Timer'
              'TypeE',
              id, i, t.value,
          ))

    @overload(THIS)
    def __init__(self, other: QAbstractEventDispatcher.TimerInfo) -> None:
      """
      Calls Qt's 'QAbstractEventDispatcher::TimerInfo::TimerInfo(const
      QAbstractEventDispatcher::TimerInfo &other)' at once, as C++ does: Qt
      reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qabstracteventdispatcher-timerinfo.html

      Parameters
      ----------

      other : QAbstractEventDispatcher.TimerInfo
        Passed on as a value: Qt reads the C++
        QAbstractEventDispatcher::TimerInfo, which stays Python's own.
      """
      #  QAbstractEventDispatcher::TimerInfo::TimerInfo(const
      #      QAbstractEventDispatcher::TimerInfo &other)
      self._noteCreation(
          QAbstractEventDispatcher.TimerInfo, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN24QAbstractEventDispatcher9TimerInfoC1ERKS0_',
              self._valueOf(other),
          ))
      self._getUglySide()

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

  #  Qt's 'QList<QAbstractEventDispatcher::TimerInfo>': the list of
  #  QAbstractEventDispatcher::TimerInfo, which 'QList[TimerInfo]' gives. It
  #  is made here, so that there is one as soon as there can be a
  #  QAbstractEventDispatcher::TimerInfo.
  QList.createSpecialization(
      TimerInfo, 'value',
      make='ritual_list_make_QAbstractEventDispatcher__TimerInfo',
      add='ritual_list_add_QAbstractEventDispatcher__TimerInfo',
      size='ritual_list_size_QAbstractEventDispatcher__TimerInfo',
      at='ritual_list_at_QAbstractEventDispatcher__TimerInfo',
      drop='ritual_list_drop_QAbstractEventDispatcher__TimerInfo',
  )

  class TimerInfoV2(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QAbstractEventDispatcher::TimerInfoV2: a plain
    Python object standing in front of one C++
    QAbstractEventDispatcher::TimerInfoV2.

    C++ hands a QAbstractEventDispatcher::TimerInfoV2 around as a copy, so
    every C++ QAbstractEventDispatcher::TimerInfoV2 behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QAbstractEventDispatcher::TimerInfoV2 yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QAbstractEventDispatcher::TimerInfoV2 that Python can read are
    attributes, 3 in all: 'interval', 'timerId', 'timerType'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QAbstractEventDispatcher::TimerInfoV2::~TimerInfoV2()': the
      destructor: Python removes its C++
      QAbstractEventDispatcher::TimerInfoV2 by it, and has no other use for
      it.
    - Qt's 'writes the data member Duration
      QAbstractEventDispatcher::TimerInfoV2::interval': a data member of a
      type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QAbstractEventDispatcher::TimerInfoV2 is created by
      'QAbstractEventDispatcher::TimerInfoV2(...)' at once where it is handed
      a cute object, a list, a map or memory, which Qt reads as it is then,
      as C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QAbstractEventDispatcher::TimerInfoV2 back gives a
      copy the ritual made for Python, in a new cute
      QAbstractEventDispatcher::TimerInfoV2.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QAbstractEventDispatcher::TimerInfoV2'

    #  Qt's '~QAbstractEventDispatcher::TimerInfoV2()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QAbstractEventDispatcher::TimerInfoV2 behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN24QAbstractEventDispatcher11TimerInfoV2D1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QAbstractEventDispatcher::TimerInfoV2, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    interval = Field()
    timerId = Field()
    timerType = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @interval.GET
    def _getInterval(self) -> int:
      """
      Reads Qt's data member 'QAbstractEventDispatcher::Duration
      QAbstractEventDispatcher::TimerInfoV2::interval'.
      """
      #  reads the data member Duration
      #      QAbstractEventDispatcher::TimerInfoV2::interval
      return self.uglySide.call(
          'ritual_get_24QAbstractEventDispatcher11TimerInfoV28interval',
      )

    @timerId.GET
    def _getTimerId(self) -> Qt.TimerId:
      """
      Reads Qt's data member 'Qt::TimerId
      QAbstractEventDispatcher::TimerInfoV2::timerId'.
      """
      #  reads the data member Qt::TimerId
      #      QAbstractEventDispatcher::TimerInfoV2::timerId
      return Qt.TimerId(self.uglySide.call(
          'ritual_get_24QAbstractEventDispatcher11TimerInfoV27timerId',
      ))

    @timerType.GET
    def _getTimerType(self) -> Qt.TimerType:
      """
      Reads Qt's data member 'Qt::TimerType
      QAbstractEventDispatcher::TimerInfoV2::timerType'.
      """
      #  reads the data member Qt::TimerType
      #      QAbstractEventDispatcher::TimerInfoV2::timerType
      return Qt.TimerType(self.uglySide.call(
          'ritual_get_24QAbstractEventDispatcher11TimerInfoV29timerType',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @interval.SET
    def _setInterval(self, value: int) -> None:
      """
      Writes Qt's data member 'QAbstractEventDispatcher::Duration
      QAbstractEventDispatcher::TimerInfoV2::interval', in nanoseconds.
      Anything but a number is refused with 'TypeException'. Written by hand
      on 2026-12-26 (the ledger's P351).
      """
      if not isinstance(value, int) or isinstance(value, bool):
        raise TypeException('interval', value, int)
      #  writes the data member Duration
      #      QAbstractEventDispatcher::TimerInfoV2::interval
      self.uglySide.call(
          'ritual_set_24QAbstractEventDispatcher11TimerInfoV28interval',
          value,
      )

    @timerId.SET
    def _setTimerId(self, value: Qt.TimerId) -> None:
      """
      Writes Qt's data member 'Qt::TimerId
      QAbstractEventDispatcher::TimerInfoV2::timerId'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.TimerId):
        raise TypeException('timerId', value, Qt.TimerId)
      #  writes the data member Qt::TimerId
      #      QAbstractEventDispatcher::TimerInfoV2::timerId
      self.uglySide.call(
          'ritual_set_24QAbstractEventDispatcher11TimerInfoV27timerId',
          value.value,
      )

    @timerType.SET
    def _setTimerType(self, value: Qt.TimerType) -> None:
      """
      Writes Qt's data member 'Qt::TimerType
      QAbstractEventDispatcher::TimerInfoV2::timerType'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.TimerType):
        raise TypeException('timerType', value, Qt.TimerType)
      #  writes the data member Qt::TimerType
      #      QAbstractEventDispatcher::TimerInfoV2::timerType
      self.uglySide.call(
          'ritual_set_24QAbstractEventDispatcher11TimerInfoV29timerType',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TimerInfoV2:
      """
      Gives a new QAbstractEventDispatcher::TimerInfoV2 made by Qt's copy
      constructor: a C++ QAbstractEventDispatcher::TimerInfoV2 of its own,
      which Python owns, holding what this one holds.
      """
      return QAbstractEventDispatcher.TimerInfoV2(self)

    def __deepcopy__(self, memo: dict) -> TimerInfoV2:
      """As '__copy__': C++ copies a QAbstractEventDispatcher::TimerInfoV2 whole."""
      return QAbstractEventDispatcher.TimerInfoV2(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QAbstractEventDispatcher::TimerInfoV2::TimerInfoV2()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qabstracteventdispatcher-timerinfov2.html
      """
      #  QAbstractEventDispatcher::TimerInfoV2::TimerInfoV2()
      self._noteCreation(
          QAbstractEventDispatcher.TimerInfoV2, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN24QAbstractEventDispatcher11TimerInfoV2C1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QAbstractEventDispatcher.TimerInfoV2) -> None:
      """
      Calls Qt's 'QAbstractEventDispatcher::TimerInfoV2::TimerInfoV2(const
      QAbstractEventDispatcher::TimerInfoV2 &other)' at once, as C++ does: Qt
      reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qabstracteventdispatcher-timerinfov2.html

      Parameters
      ----------

      other : QAbstractEventDispatcher.TimerInfoV2
        Passed on as a value: Qt reads the C++
        QAbstractEventDispatcher::TimerInfoV2, which stays Python's own.
      """
      #  QAbstractEventDispatcher::TimerInfoV2::TimerInfoV2(const
      #      QAbstractEventDispatcher::TimerInfoV2 &other)
      self._noteCreation(
          QAbstractEventDispatcher.TimerInfoV2, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN24QAbstractEventDispatcher11TimerInfoV2C1ERKS0_',
              self._valueOf(other),
          ))
      self._getUglySide()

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

  #  Qt's 'QList<QAbstractEventDispatcher::TimerInfoV2>': the list of
  #  QAbstractEventDispatcher::TimerInfoV2, which 'QList[TimerInfoV2]' gives.
  #  It is made here, so that there is one as soon as there can be a
  #  QAbstractEventDispatcher::TimerInfoV2.
  QList.createSpecialization(
      TimerInfoV2, 'value',
      make='ritual_list_make_QAbstractEventDispatcher__TimerInfoV2',
      add='ritual_list_add_QAbstractEventDispatcher__TimerInfoV2',
      size='ritual_list_size_QAbstractEventDispatcher__TimerInfoV2',
      at='ritual_list_at_QAbstractEventDispatcher__TimerInfoV2',
      drop='ritual_list_drop_QAbstractEventDispatcher__TimerInfoV2',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QAbstractEventDispatcher::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstracteventdispatcher.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractEventDispatcher::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN24QAbstractEventDispatcher2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload()
  @overload(QThread)
  @overload(NoneType)
  def instance(
      thread: Optional[QThread] = None,
  ) -> Optional[QAbstractEventDispatcher]:
    """
    Calls Qt's 'QAbstractEventDispatcher
    *QAbstractEventDispatcher::instance(QThread *thread)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html#instance

    Parameters
    ----------

    thread : Optional[QThread]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QAbstractEventDispatcher]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractEventDispatcher *QAbstractEventDispatcher::instance(QThread
    #      *thread)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN24QAbstractEventDispatcher8instanceEP7QThread',
        CuteMixin._lentAddressOf(thread),
    )
    return QAbstractEventDispatcher._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractEventDispatcher'
  #  The signals Qt declares in QAbstractEventDispatcher, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('aboutToBlock', 'awake')

  #  A C++ QAbstractEventDispatcher Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractEventDispatcher'

  #  The functions Qt calls itself that QAbstractEventDispatcher is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'processEvents': (
          ('_ZN24QAbstractEventDispatcher13processEventsE6QFlagsIN10QEventL'
           'oop17ProcessEventsFlagEE',
           ('bool', 'number', ''),
           (
               ('int', 'flags', 'QtCore:QEventLoop.ProcessEventsFlag'),
           )),
      ),
      'registerSocketNotifier': (
          ('_ZN24QAbstractEventDispatcher22registerSocketNotifierEP15QSocke'
           'tNotifier',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QSocketNotifier'),
           )),
      ),
      'unregisterSocketNotifier': (
          ('_ZN24QAbstractEventDispatcher24unregisterSocketNotifierEP15QSoc'
           'ketNotifier',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QSocketNotifier'),
           )),
      ),
      'registerTimer': (
          ('_ZN24QAbstractEventDispatcher13registerTimerEixN2Qt9TimerTypeEP'
           '7QObject',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('long long', 'number', ''),
               ('int', 'enum', 'QtCore:Qt.TimerType'),
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'unregisterTimer': (
          ('_ZN24QAbstractEventDispatcher15unregisterTimerEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'unregisterTimers': (
          ('_ZN24QAbstractEventDispatcher16unregisterTimersEP7QObject',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'registeredTimers': (
          ('_ZNK24QAbstractEventDispatcher16registeredTimersEP7QObject',
           ('address', 'list',
            'QList|QtCore:QAbstractEventDispatcher.TimerInfo'),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'remainingTime': (
          ('_ZN24QAbstractEventDispatcher13remainingTimeEi',
           ('int', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'wakeUp': (
          ('_ZN24QAbstractEventDispatcher6wakeUpEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'interrupt': (
          ('_ZN24QAbstractEventDispatcher9interruptEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'startingUp': (
          ('_ZN24QAbstractEventDispatcher10startingUpEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'closingDown': (
          ('_ZN24QAbstractEventDispatcher11closingDownEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QAbstractEventDispatcher::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAbstractEventDispatcher::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK24QAbstractEventDispatcher10metaObjectEv',
    )
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QObject)
  @overload(NoneType)
  @AbstractCute
  def registeredTimers(self, object: Optional[QObject]) -> QList[TimerInfo]:
    """
    Qt's 'QList<TimerInfo> QAbstractEventDispatcher::registeredTimers(QObject
    *object) const', an abstract method: a class built on
    QAbstractEventDispatcher writes it, and Qt calls what it wrote. No object
    is made of a class that leaves it unwritten; see 'AbstractCute'. Called
    on an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html#registeredTimers

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[TimerInfo]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractEventDispatcher, as 'super().registeredTimers(object)': Qt has
      no 'registeredTimers' of its own to run.
    """
    #  QList<TimerInfo> QAbstractEventDispatcher::registeredTimers(QObject
    #      *object) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractEventDispatcher has no
      'registeredTimers' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK24QAbstractEventDispatcher16registeredTimersEP7QObject',
        self._addressOf(object),
    )
    return QList[QAbstractEventDispatcher.TimerInfo]._cuteOwning(address)

  @overload(QObject)
  @overload(NoneType)
  def timersForObject(self, object: Optional[QObject]) -> QList[TimerInfoV2]:
    """
    Calls Qt's 'QList<TimerInfoV2>
    QAbstractEventDispatcher::timersForObject(QObject *object) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html#timersForObject

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[TimerInfoV2]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<TimerInfoV2> QAbstractEventDispatcher::timersForObject(QObject
    #      *object) const
    address = self.uglySide.call(
        'ritual_ZNK24QAbstractEventDispatcher15timersForObjectEP7QObject',
        self._addressOf(object),
    )
    return QList[QAbstractEventDispatcher.TimerInfoV2]._cuteOwning(address)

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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'QAbstractEventDispatcher::QAbstractEventDispatcher(QObject
    *parent)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QAbstractEventDispatcher::QAbstractEventDispatcher(QObject *parent)
    self._noteCreation(QAbstractEventDispatcher, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN24QAbstractEventDispatcherC1EP7QObject',
        self._addressOf(parent),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _neededBy(self) -> Optional[str]:
    """The thread it works for goes on asking it, and removes it. Written by
    hand on 2026-12-24 (the ledger's P272); see 'CuteMixin._neededBy'."""
    thread = QObject.thread(self)
    if QAbstractEventDispatcher.instance(thread) is self:
      return 'its thread'
    return super()._neededBy()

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

  @overload(QEventLoop.ProcessEventsFlags)
  @AbstractCute
  def processEvents(self, flags: QEventLoop.ProcessEventsFlags) -> bool:
    """
    Qt's 'bool
    QAbstractEventDispatcher::processEvents(QEventLoop::ProcessEventsFlags
    flags)', an abstract method: a class built on QAbstractEventDispatcher
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html#processEvents

    Parameters
    ----------

    flags : QEventLoop.ProcessEventsFlags
      Passed on as its number.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractEventDispatcher, as 'super().processEvents(flags)': Qt has no
      'processEvents' of its own to run.
    """
    #  bool QAbstractEventDispatcher::processEvents(QEventLoop::
    #      ProcessEventsFlags flags)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractEventDispatcher has no 'processEvents'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN24QAbstractEventDispatcher13processEventsE6QFlagsIN10QEve'
        'ntLoop17ProcessEventsFlagEE',
        flags.value,
    )

  @overload(QSocketNotifier)
  @overload(NoneType)
  @AbstractCute
  def registerSocketNotifier(
      self,
      notifier: Optional[QSocketNotifier],
  ) -> None:
    """
    Qt's 'void
    QAbstractEventDispatcher::registerSocketNotifier(QSocketNotifier
    *notifier)', an abstract method: a class built on
    QAbstractEventDispatcher writes it, and Qt calls what it wrote. No object
    is made of a class that leaves it unwritten; see 'AbstractCute'. Called
    on an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html

    Parameters
    ----------

    notifier : Optional[QSocketNotifier]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractEventDispatcher, as
      'super().registerSocketNotifier(notifier)': Qt has no
      'registerSocketNotifier' of its own to run.
    """
    #  void QAbstractEventDispatcher::registerSocketNotifier(QSocketNotifier
    #      *notifier)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractEventDispatcher has no
      'registerSocketNotifier' of its own: it is an abstract method, which
      '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN24QAbstractEventDispatcher22registerSocketNotifierEP15QSo'
        'cketNotifier',
        self._addressOf(notifier),
    )

  @overload(QSocketNotifier)
  @overload(NoneType)
  @AbstractCute
  def unregisterSocketNotifier(
      self,
      notifier: Optional[QSocketNotifier],
  ) -> None:
    """
    Qt's 'void
    QAbstractEventDispatcher::unregisterSocketNotifier(QSocketNotifier
    *notifier)', an abstract method: a class built on
    QAbstractEventDispatcher writes it, and Qt calls what it wrote. No object
    is made of a class that leaves it unwritten; see 'AbstractCute'. Called
    on an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html

    Parameters
    ----------

    notifier : Optional[QSocketNotifier]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractEventDispatcher, as
      'super().unregisterSocketNotifier(notifier)': Qt has no
      'unregisterSocketNotifier' of its own to run.
    """
    #  void
    #      QAbstractEventDispatcher::unregisterSocketNotifier(QSocketNotifier
    #      *notifier)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractEventDispatcher has no
      'unregisterSocketNotifier' of its own: it is an abstract method,
      which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN24QAbstractEventDispatcher24unregisterSocketNotifierEP15Q'
        'SocketNotifier',
        self._addressOf(notifier),
    )

  @overload(int, Qt.TimerType, QObject)
  @overload(int, Qt.TimerType, NoneType)
  def registerTimer(
      self,
      interval: int,
      timerType: Qt.TimerType,
      object: Optional[QObject],
  ) -> Qt.TimerId:
    """
    Calls Qt's 'Qt::TimerId QAbstractEventDispatcher::registerTimer(Duration
    interval, Qt::TimerType timerType, QObject *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html#registerTimer

    Parameters
    ----------

    interval : int
      A span of time, as the number of its steps, each step as long as Qt's
      'QAbstractEventDispatcher::Duration' says. Passed on as it is.

    timerType : Qt.TimerType
      Passed on as its number.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Qt.TimerId
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.TimerId(number)'
      gives.
    """
    #  Qt::TimerId QAbstractEventDispatcher::registerTimer(Duration interval,
    #      Qt::TimerType timerType, QObject *object)
    return Qt.TimerId(self.uglySide.call(
        'ritual_ZN24QAbstractEventDispatcher13registerTimerENSt6chrono8dura'
        'tionIlSt5ratioILl1ELl1000000000EEEEN2Qt9TimerTypeEP7QObject',
        interval, timerType.value, self._addressOf(object),
    ))

  @overload(int, int, Qt.TimerType, QObject)
  @overload(int, int, Qt.TimerType, NoneType)
  @AbstractCute
  def registerTimer(
      self,
      timerId: int,
      interval: int,
      timerType: Qt.TimerType,
      object: Optional[QObject],
  ) -> None:
    """
    Qt's 'void QAbstractEventDispatcher::registerTimer(int timerId, qint64
    interval, Qt::TimerType timerType, QObject *object)', an abstract method:
    a class built on QAbstractEventDispatcher writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html#registerTimer

    Parameters
    ----------

    timerId : int
      Passed on as it is.

    interval : int
      Passed on as it is.

    timerType : Qt.TimerType
      Passed on as its number.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractEventDispatcher, as 'super().registerTimer(timerId, interval,
      timerType, object)': Qt has no 'registerTimer' of its own to run.
    """
    #  void QAbstractEventDispatcher::registerTimer(int timerId, qint64
    #      interval, Qt::TimerType timerType, QObject *object)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractEventDispatcher has no 'registerTimer'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN24QAbstractEventDispatcher13registerTimerEixN2Qt9TimerTyp'
        'eEP7QObject',
        timerId, interval, timerType.value, self._addressOf(object),
    )

  @overload(Qt.TimerId, int, Qt.TimerType, QObject)
  @overload(Qt.TimerId, int, Qt.TimerType, NoneType)
  def registerTimer(
      self,
      timerId: Qt.TimerId,
      interval: int,
      timerType: Qt.TimerType,
      object: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void QAbstractEventDispatcher::registerTimer(Qt::TimerId
    timerId, Duration interval, Qt::TimerType timerType, QObject *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html#registerTimer

    Parameters
    ----------

    timerId : Qt.TimerId
      Passed on as its number.

    interval : int
      A span of time, as the number of its steps, each step as long as Qt's
      'QAbstractEventDispatcher::Duration' says. Passed on as it is.

    timerType : Qt.TimerType
      Passed on as its number.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractEventDispatcher::registerTimer(Qt::TimerId timerId,
    #      Duration interval, Qt::TimerType timerType, QObject *object)
    self.uglySide.call(
        'ritual_ZN24QAbstractEventDispatcher13registerTimerEN2Qt7TimerIdENS'
        't6chrono8durationIlSt5ratioILl1ELl1000000000EEEENS0_9TimerTypeEP7Q'
        'Object',
        timerId.value, interval, timerType.value, self._addressOf(object),
    )

  @overload(int)
  @AbstractCute
  def unregisterTimer(self, timerId: int) -> bool:
    """
    Qt's 'bool QAbstractEventDispatcher::unregisterTimer(int timerId)', an
    abstract method: a class built on QAbstractEventDispatcher writes it, and
    Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html#unregisterTimer

    Parameters
    ----------

    timerId : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractEventDispatcher, as 'super().unregisterTimer(timerId)': Qt has
      no 'unregisterTimer' of its own to run.
    """
    #  bool QAbstractEventDispatcher::unregisterTimer(int timerId)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractEventDispatcher has no 'unregisterTimer'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN24QAbstractEventDispatcher15unregisterTimerEi', timerId,
    )

  @overload(Qt.TimerId)
  def unregisterTimer(self, timerId: Qt.TimerId) -> bool:
    """
    Calls Qt's 'bool QAbstractEventDispatcher::unregisterTimer(Qt::TimerId
    timerId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html#unregisterTimer

    Parameters
    ----------

    timerId : Qt.TimerId
      Passed on as its number.
    """
    #  bool QAbstractEventDispatcher::unregisterTimer(Qt::TimerId timerId)
    return self.uglySide.call(
        'ritual_ZN24QAbstractEventDispatcher15unregisterTimerEN2Qt7TimerIdE',
        timerId.value,
    )

  @overload(QObject)
  @overload(NoneType)
  @AbstractCute
  def unregisterTimers(self, object: Optional[QObject]) -> bool:
    """
    Qt's 'bool QAbstractEventDispatcher::unregisterTimers(QObject *object)',
    an abstract method: a class built on QAbstractEventDispatcher writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html#unregisterTimers

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractEventDispatcher, as 'super().unregisterTimers(object)': Qt has
      no 'unregisterTimers' of its own to run.
    """
    #  bool QAbstractEventDispatcher::unregisterTimers(QObject *object)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractEventDispatcher has no
      'unregisterTimers' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN24QAbstractEventDispatcher16unregisterTimersEP7QObject',
        self._addressOf(object),
    )

  @overload(int)
  @AbstractCute
  def remainingTime(self, timerId: int) -> int:
    """
    Qt's 'int QAbstractEventDispatcher::remainingTime(int timerId)', an
    abstract method: a class built on QAbstractEventDispatcher writes it, and
    Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html#remainingTime

    Parameters
    ----------

    timerId : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractEventDispatcher, as 'super().remainingTime(timerId)': Qt has
      no 'remainingTime' of its own to run.
    """
    #  int QAbstractEventDispatcher::remainingTime(int timerId)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractEventDispatcher has no 'remainingTime'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN24QAbstractEventDispatcher13remainingTimeEi', timerId,
    )

  @overload(Qt.TimerId)
  def remainingTime(self, timerId: Qt.TimerId) -> int:
    """
    Calls Qt's 'Duration QAbstractEventDispatcher::remainingTime(Qt::TimerId
    timerId) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html#remainingTime

    Parameters
    ----------

    timerId : Qt.TimerId
      Passed on as its number.

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'QAbstractEventDispatcher::Duration' says.
    """
    #  Duration QAbstractEventDispatcher::remainingTime(Qt::TimerId timerId)
    #      const
    return self.uglySide.call(
        'ritual_ZNK24QAbstractEventDispatcher13remainingTimeEN2Qt7TimerIdE',
        timerId.value,
    )

  @AbstractCute
  def wakeUp(self) -> None:
    """
    Qt's 'void QAbstractEventDispatcher::wakeUp()', an abstract method: a
    class built on QAbstractEventDispatcher writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html#wakeUp

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractEventDispatcher, as 'super().wakeUp()': Qt has no 'wakeUp' of
      its own to run.
    """
    #  void QAbstractEventDispatcher::wakeUp()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractEventDispatcher has no 'wakeUp' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call('ritual_ZN24QAbstractEventDispatcher6wakeUpEv')

  @AbstractCute
  def interrupt(self) -> None:
    """
    Qt's 'void QAbstractEventDispatcher::interrupt()', an abstract method: a
    class built on QAbstractEventDispatcher writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html#interrupt

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractEventDispatcher, as 'super().interrupt()': Qt has no
      'interrupt' of its own to run.
    """
    #  void QAbstractEventDispatcher::interrupt()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractEventDispatcher has no 'interrupt' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call('ritual_ZN24QAbstractEventDispatcher9interruptEv')

  def startingUp(self) -> None:
    """
    Calls Qt's 'void QAbstractEventDispatcher::startingUp()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html#startingUp
    """
    #  void QAbstractEventDispatcher::startingUp()
    ritual = 'ritual_ZN24QAbstractEventDispatcher10startingUpEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QAbstractEventDispatcher10startingUpEv'
    self.uglySide.call(ritual)

  def closingDown(self) -> None:
    """
    Calls Qt's 'void QAbstractEventDispatcher::closingDown()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html#closingDown
    """
    #  void QAbstractEventDispatcher::closingDown()
    ritual = 'ritual_ZN24QAbstractEventDispatcher11closingDownEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QAbstractEventDispatcher11closingDownEv'
    self.uglySide.call(ritual)

  @overload(QAbstractNativeEventFilter)
  @overload(NoneType)
  def installNativeEventFilter(
      self,
      filterObj: Optional[QAbstractNativeEventFilter],
  ) -> None:
    """
    Calls Qt's 'void QAbstractEventDispatcher::installNativeEventFilter(
    QAbstractNativeEventFilter *filterObj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html

    Parameters
    ----------

    filterObj : Optional[QAbstractNativeEventFilter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractEventDispatcher::installNativeEventFilter(
    #      QAbstractNativeEventFilter *filterObj)
    self.uglySide.call(
        'ritual_ZN24QAbstractEventDispatcher24installNativeEventFilterEP26Q'
        'AbstractNativeEventFilter',
        self._addressOf(filterObj),
    )

  @overload(QAbstractNativeEventFilter)
  @overload(NoneType)
  def removeNativeEventFilter(
      self,
      filterObj: Optional[QAbstractNativeEventFilter],
  ) -> None:
    """
    Calls Qt's 'void QAbstractEventDispatcher::removeNativeEventFilter(
    QAbstractNativeEventFilter *filterObj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html

    Parameters
    ----------

    filterObj : Optional[QAbstractNativeEventFilter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractEventDispatcher::removeNativeEventFilter(
    #      QAbstractNativeEventFilter *filterObj)
    self.uglySide.call(
        'ritual_ZN24QAbstractEventDispatcher23removeNativeEventFilterEP26QA'
        'bstractNativeEventFilter',
        self._addressOf(filterObj),
    )

  @overload(QByteArray, object)
  def filterNativeEvent(
      self,
      eventType: QByteArray,
      message: object,
  ) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool QAbstractEventDispatcher::filterNativeEvent(const
    QByteArray &eventType, void *message, qintptr *result)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html#filterNativeEvent

    Parameters
    ----------

    eventType : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    message : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'result'.
    """
    #  bool QAbstractEventDispatcher::filterNativeEvent(const QByteArray
    #      &eventType, void *message, qintptr *result)
    message = self._memoryOf(message, None, True)
    result = ctypes.c_longlong()
    given = self.uglySide.call(
        'ritual_ZN24QAbstractEventDispatcher17filterNativeEventERK10QByteAr'
        'rayPvPx',
        self._valueOf(eventType), message[0], ctypes.addressof(result),
    )
    return given, result.value

  def aboutToBlock(self) -> None:
    """
    Calls Qt's 'void QAbstractEventDispatcher::aboutToBlock()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html#aboutToBlock
    """
    #  void QAbstractEventDispatcher::aboutToBlock()
    self.uglySide.call('ritual_ZN24QAbstractEventDispatcher12aboutToBlockEv')

  def awake(self) -> None:
    """
    Calls Qt's 'void QAbstractEventDispatcher::awake()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracteventdispatcher.html#awake
    """
    #  void QAbstractEventDispatcher::awake()
    self.uglySide.call('ritual_ZN24QAbstractEventDispatcher5awakeEv')
