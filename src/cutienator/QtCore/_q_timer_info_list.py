"""
QTimerInfoList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qtimerinfo_unix_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QTimerInfoList to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import Qt, QAbstractEventDispatcher, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QObject, QTimerInfo
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QTimerInfo = WAIT['QTimerInfo']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTimerInfoList(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTimerInfoList: a plain Python object standing in
  front of one C++ QTimerInfoList.

  C++ hands a QTimerInfoList around as a copy, so every C++ QTimerInfoList
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTimerInfoList that has a ritual and that Python can
  call so far, 12 names in all: 'timerWait', 'timerInsert',
  'remainingDuration', 'registerTimer', 'unregisterTimer',
  'unregisterTimers', 'registeredTimers', 'activateTimers',
  'hasPendingTimers', 'clearTimers', 'isEmpty', 'size'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QTimerInfoList
  that Python can read are attributes, 2 in all: 'firstTimerInfo', 'timers';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QList<QTimerInfo *>::const_iterator
    QTimerInfoList::findTimerById(Qt::TimerId timerId) const': gives an
    iterator of C++, 'QList<QTimerInfo *>::const_iterator', which has no cute
    class: '__iter__' goes through the elements where the class has 'at' and
    'size'.
  - Qt's 'std::chrono::steady_clock::time_point
    QTimerInfoList::updateCurrentTime() const': gives a type Python has no
    way to take yet.
  - Qt's 'QTimerInfoList::~QTimerInfoList()': the destructor: Python removes
    its C++ QTimerInfoList by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QTimerInfoList is created at the first use, not by
    'QTimerInfoList(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTimerInfoList back gives a copy the ritual made for
    Python, in a new cute QTimerInfoList.
  - Each name of Qt's QTimerInfoList that has no cute function yet,
    'findTimerById', 'updateCurrentTime', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTimerInfoList'

  #  Qt's '~QTimerInfoList()'. Naming it makes this a value class: Python
  #  owns every C++ QTimerInfoList behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QTimerInfoListD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTimerInfoList, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  firstTimerInfo = Field()
  timers = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @firstTimerInfo.GET
  def _getFirstTimerInfo(self) -> Optional[QTimerInfo]:
    """
    Reads Qt's data member 'QTimerInfo * QTimerInfoList::firstTimerInfo'.
    """
    #  reads the data member QTimerInfo * QTimerInfoList::firstTimerInfo
    address = self.uglySide.call(
        'ritual_get_14QTimerInfoList14firstTimerInfo',
    )
    from . import QTimerInfo
    return QTimerInfo._cuteAt(address)

  @timers.GET
  def _getTimers(self) -> QList[QTimerInfo]:
    """
    Reads Qt's data member 'QList<QTimerInfo *> QTimerInfoList::timers' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QTimerInfoList. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QTimerInfo *> QTimerInfoList::timers
    address = self.uglySide.call('ritual_get_14QTimerInfoList6timers')
    from . import QTimerInfo
    return QList[QTimerInfo]._cuteInside(address, self)

  @overload(Qt.TimerId)
  def remainingDuration(self, timerId: Qt.TimerId) -> int:
    """
    Calls Qt's 'Duration QTimerInfoList::remainingDuration(Qt::TimerId
    timerId) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtimerinfolist.html#remainingDuration

    Parameters
    ----------

    timerId : Qt.TimerId
      Passed on as its number.

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'QTimerInfoList::Duration' says.
    """
    #  Duration QTimerInfoList::remainingDuration(Qt::TimerId timerId) const
    return self.uglySide.call(
        'ritual_ZNK14QTimerInfoList17remainingDurationEN2Qt7TimerIdE',
        timerId.value,
    )

  @overload(QObject)
  @overload(NoneType)
  def registeredTimers(
      self,
      object: Optional[QObject],
  ) -> QList[QAbstractEventDispatcher.TimerInfoV2]:
    """
    Calls Qt's 'QList<TimerInfo> QTimerInfoList::registeredTimers(QObject
    *object) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtimerinfolist.html#registeredTimers

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[QAbstractEventDispatcher.TimerInfoV2]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<TimerInfo> QTimerInfoList::registeredTimers(QObject *object)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK14QTimerInfoList16registeredTimersEP7QObject',
        self._addressOf(object, 'QObject'),
    )
    return QList[QAbstractEventDispatcher.TimerInfoV2]._cuteOwning(address)

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QTimerInfoList::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimerinfolist.html#isEmpty
    """
    #  bool QTimerInfoList::isEmpty() const
    return self.uglySide.call('ritual_ZNK14QTimerInfoList7isEmptyEv')

  def size(self) -> int:
    """
    Calls Qt's 'qsizetype QTimerInfoList::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimerinfolist.html#size
    """
    #  qsizetype QTimerInfoList::size() const
    return self.uglySide.call('ritual_ZNK14QTimerInfoList4sizeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @firstTimerInfo.SET
  def _setFirstTimerInfo(self, value: QTimerInfo) -> None:
    """
    Writes Qt's data member 'QTimerInfo * QTimerInfoList::firstTimerInfo'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTimerInfo
    if not isinstance(value, (QTimerInfo, NoneType)):
      raise TypeException('firstTimerInfo', value, QTimerInfo, NoneType)
    #  writes the data member QTimerInfo * QTimerInfoList::firstTimerInfo
    self.uglySide.call(
        'ritual_set_14QTimerInfoList14firstTimerInfo',
        self._addressOf(value),
    )

  @timers.SET
  def _setTimers(self, value: QList[QTimerInfo]) -> None:
    """
    Writes Qt's data member 'QList<QTimerInfo *> QTimerInfoList::timers'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTimerInfo
    if isinstance(value, (list, tuple)):
      value = QList[QTimerInfo](value)
    if not isinstance(value, QList[QTimerInfo]):
      raise TypeException('timers', value, QList[QTimerInfo])
    #  writes the data member QList<QTimerInfo *> QTimerInfoList::timers
    self.uglySide.call(
        'ritual_set_14QTimerInfoList6timers', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTimerInfoList:
    """
    Gives a new QTimerInfoList made by Qt's copy constructor: a C++
    QTimerInfoList of its own, which Python owns, holding what this one
    holds.
    """
    return QTimerInfoList(self)

  def __deepcopy__(self, memo: dict) -> QTimerInfoList:
    """As '__copy__': C++ copies a QTimerInfoList whole."""
    return QTimerInfoList(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QTimerInfoList::QTimerInfoList()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtimerinfolist.html#QTimerInfoList
    """
    #  QTimerInfoList::QTimerInfoList()
    self._noteCreation(QTimerInfoList, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QTimerInfoListC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTimerInfoList) -> None:
    """
    Notes what was given, for Qt's 'QTimerInfoList::QTimerInfoList(const
    QTimerInfoList &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtimerinfolist.html#QTimerInfoList

    Parameters
    ----------

    other : QTimerInfoList
      Passed on as a value: Qt reads the C++ QTimerInfoList, which stays
      Python's own.
    """
    #  QTimerInfoList::QTimerInfoList(const QTimerInfoList &other)
    self._noteCreation(QTimerInfoList, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QTimerInfoListC1ERKS_', self._valueOf(other),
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

  def timerWait(self) -> Optional[int]:
    """
    Calls Qt's 'std::optional<Duration> QTimerInfoList::timerWait()'.

    Qt's own words: https://doc.qt.io/qt-6/qtimerinfolist.html#timerWait

    Returns
    -------

    Optional[int]
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'QTimerInfoList::Duration' says. None where Qt gave back
      none.
    """
    #  std::optional<Duration> QTimerInfoList::timerWait()
    address = self.uglySide.call('ritual_ZN14QTimerInfoList9timerWaitEv')
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return found

  @overload(QTimerInfo)
  @overload(NoneType)
  def timerInsert(self, ti: Optional[QTimerInfo]) -> None:
    """
    Calls Qt's 'void QTimerInfoList::timerInsert(QTimerInfo *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimerinfolist.html#timerInsert

    Parameters
    ----------

    ti : Optional[QTimerInfo]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTimerInfoList::timerInsert(QTimerInfo *a0)
    self.uglySide.call(
        'ritual_ZN14QTimerInfoList11timerInsertEP10QTimerInfo',
        self._addressOf(ti),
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
    Calls Qt's 'void QTimerInfoList::registerTimer(Qt::TimerId timerId,
    Duration interval, Qt::TimerType timerType, QObject *object)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimerinfolist.html#registerTimer

    Parameters
    ----------

    timerId : Qt.TimerId
      Passed on as its number.

    interval : int
      A span of time, as the number of its steps, each step as long as Qt's
      'QTimerInfoList::Duration' says. Passed on as it is.

    timerType : Qt.TimerType
      Passed on as its number.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTimerInfoList::registerTimer(Qt::TimerId timerId, Duration
    #      interval, Qt::TimerType timerType, QObject *object)
    self.uglySide.call(
        'ritual_ZN14QTimerInfoList13registerTimerEN2Qt7TimerIdENSt6chrono8d'
        'urationIlSt5ratioILl1ELl1000000000EEEENS0_9TimerTypeEP7QObject',
        timerId.value, interval, timerType.value, self._addressOf(object,
        'QObject'),
    )

  @overload(Qt.TimerId)
  def unregisterTimer(self, timerId: Qt.TimerId) -> bool:
    """
    Calls Qt's 'bool QTimerInfoList::unregisterTimer(Qt::TimerId timerId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtimerinfolist.html#unregisterTimer

    Parameters
    ----------

    timerId : Qt.TimerId
      Passed on as its number.
    """
    #  bool QTimerInfoList::unregisterTimer(Qt::TimerId timerId)
    return self.uglySide.call(
        'ritual_ZN14QTimerInfoList15unregisterTimerEN2Qt7TimerIdE',
        timerId.value,
    )

  @overload(QObject)
  @overload(NoneType)
  def unregisterTimers(self, object: Optional[QObject]) -> bool:
    """
    Calls Qt's 'bool QTimerInfoList::unregisterTimers(QObject *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtimerinfolist.html#unregisterTimers

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QTimerInfoList::unregisterTimers(QObject *object)
    return self.uglySide.call(
        'ritual_ZN14QTimerInfoList16unregisterTimersEP7QObject',
        self._addressOf(object, 'QObject'),
    )

  def activateTimers(self) -> int:
    """
    Calls Qt's 'int QTimerInfoList::activateTimers()'.

    Qt's own words: https://doc.qt.io/qt-6/qtimerinfolist.html#activateTimers
    """
    #  int QTimerInfoList::activateTimers()
    return self.uglySide.call('ritual_ZN14QTimerInfoList14activateTimersEv')

  def hasPendingTimers(self) -> bool:
    """
    Calls Qt's 'bool QTimerInfoList::hasPendingTimers()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtimerinfolist.html#hasPendingTimers
    """
    #  bool QTimerInfoList::hasPendingTimers()
    return self.uglySide.call(
        'ritual_ZN14QTimerInfoList16hasPendingTimersEv',
    )

  def clearTimers(self) -> None:
    """
    Calls Qt's 'void QTimerInfoList::clearTimers()'.

    Qt's own words: https://doc.qt.io/qt-6/qtimerinfolist.html#clearTimers
    """
    #  void QTimerInfoList::clearTimers()
    self.uglySide.call('ritual_ZN14QTimerInfoList11clearTimersEv')

  @staticmethod
  def findTimerById(*__, **_) -> Never:
    """
    Qt's 'QList<QTimerInfo *>::const_iterator
    QTimerInfoList::findTimerById(Qt::TimerId timerId) const': gives an
    iterator of C++, 'QList<QTimerInfo *>::const_iterator', which has no cute
    class: '__iter__' goes through the elements where the class has 'at' and
    'size'.
    """
    raise NotImplementedError(
        "'QTimerInfoList.findTimerById' has no cute function yet. Qt's "
        "'QList<QTimerInfo *>::const_iterator "
        "QTimerInfoList::findTimerById(Qt::TimerId timerId) const': gives "
        "an iterator of C++, 'QList<QTimerInfo *>::const_iterator', which "
        "has no cute class: '__iter__' goes through the elements where the "
        "class has 'at' and 'size'.")

  @staticmethod
  def updateCurrentTime(*__, **_) -> Never:
    """
    Qt's 'std::chrono::steady_clock::time_point
    QTimerInfoList::updateCurrentTime() const': gives a type Python has no
    way to take yet.
    """
    raise NotImplementedError(
        "'QTimerInfoList.updateCurrentTime' has no cute function yet. Qt's "
        "'std::chrono::steady_clock::time_point "
        "QTimerInfoList::updateCurrentTime() const': gives a type Python "
        "has no way to take yet.")
