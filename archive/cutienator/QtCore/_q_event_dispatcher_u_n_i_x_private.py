"""
QEventDispatcherUNIXPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qeventdispatcher_unix_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QEventDispatcherUNIXPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QAbstractEventDispatcherPrivate, QHash, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QEventDispatcherUNIX, QSocketNotifier
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSocketNotifier = WAIT['QSocketNotifier']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QEventDispatcherUNIXPrivate(QAbstractEventDispatcherPrivate):
  """
  The cute side of Qt's QEventDispatcherUNIXPrivate: a plain Python object
  standing in front of one C++ QEventDispatcherUNIXPrivate.

  It is built on the cute 'QAbstractEventDispatcherPrivate', as Qt's
  QEventDispatcherUNIXPrivate is built on Qt's
  QAbstractEventDispatcherPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QEventDispatcherUNIXPrivate that has a ritual and
  that Python can call so far, 5 names in all: 'q_func', 'activateTimers',
  'markPendingSocketNotifiers', 'activateSocketNotifiers',
  'setSocketNotifierPending'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QEventDispatcherUNIXPrivate that
  Python can read are attributes, 6 in all: 'threadPipe', 'socketNotifiers',
  'pendingNotifiers', 'timerList', 'interrupt',
  'wakeUpCalledDuringProcessEvents'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QEventDispatcherUNIX *QEventDispatcherUNIXPrivate::q_func()
    const': takes in Python what 'QEventDispatcherUNIX
    *QEventDispatcherUNIXPrivate::q_func()' takes.
  - Qt's 'QEventDispatcherUNIXPrivate::~QEventDispatcherUNIXPrivate()': the
    destructor: Python never removes a C++ QEventDispatcherUNIXPrivate.

  What to expect
  --------------

  - The C++ QEventDispatcherUNIXPrivate is created at the first use, not by
    'QEventDispatcherUNIXPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QEventDispatcherUNIXPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QEventDispatcherUNIXPrivate'

  #  A C++ QEventDispatcherUNIXPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QEventDispatcherUNIXPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QEventDispatcherUNIXPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  threadPipe = Field()
  socketNotifiers = Field()
  pendingNotifiers = Field()
  timerList = Field()
  interrupt = Field()
  wakeUpCalledDuringProcessEvents = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @threadPipe.GET
  def _getThreadPipe(self) -> QThreadPipe:
    """
    Reads Qt's data member 'QThreadPipe
    QEventDispatcherUNIXPrivate::threadPipe' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QEventDispatcherUNIXPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QThreadPipe
    #      QEventDispatcherUNIXPrivate::threadPipe
    address = self.uglySide.call(
        'ritual_get_27QEventDispatcherUNIXPrivate10threadPipe',
    )
    from . import QThreadPipe
    return QThreadPipe._cuteInside(address, self)

  @socketNotifiers.GET
  def _getSocketNotifiers(self) -> QHash[int, QSocketNotifierSetUNIX]:
    """
    Reads Qt's data member 'QHash<int, QSocketNotifierSetUNIX>
    QEventDispatcherUNIXPrivate::socketNotifiers' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QEventDispatcherUNIXPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<int, QSocketNotifierSetUNIX>
    #      QEventDispatcherUNIXPrivate::socketNotifiers
    address = self.uglySide.call(
        'ritual_get_27QEventDispatcherUNIXPrivate15socketNotifiers',
    )
    from . import QSocketNotifierSetUNIX
    return QHash[int, QSocketNotifierSetUNIX]._cuteInside(address, self)

  @pendingNotifiers.GET
  def _getPendingNotifiers(self) -> QList[QSocketNotifier]:
    """
    Reads Qt's data member 'QList<QSocketNotifier *>
    QEventDispatcherUNIXPrivate::pendingNotifiers' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QEventDispatcherUNIXPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSocketNotifier *>
    #      QEventDispatcherUNIXPrivate::pendingNotifiers
    address = self.uglySide.call(
        'ritual_get_27QEventDispatcherUNIXPrivate16pendingNotifiers',
    )
    from . import QSocketNotifier
    return QList[QSocketNotifier]._cuteInside(address, self)

  @timerList.GET
  def _getTimerList(self) -> QTimerInfoList:
    """
    Reads Qt's data member 'QTimerInfoList
    QEventDispatcherUNIXPrivate::timerList' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QEventDispatcherUNIXPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QTimerInfoList
    #      QEventDispatcherUNIXPrivate::timerList
    address = self.uglySide.call(
        'ritual_get_27QEventDispatcherUNIXPrivate9timerList',
    )
    from . import QTimerInfoList
    return QTimerInfoList._cuteInside(address, self)

  @interrupt.GET
  def _getInterrupt(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt
    QEventDispatcherUNIXPrivate::interrupt' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QEventDispatcherUNIXPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QAtomicInt
    #      QEventDispatcherUNIXPrivate::interrupt
    address = self.uglySide.call(
        'ritual_get_27QEventDispatcherUNIXPrivate9interrupt',
    )
    from . import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @wakeUpCalledDuringProcessEvents.GET
  def _getWakeUpCalledDuringProcessEvents(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt
    QEventDispatcherUNIXPrivate::wakeUpCalledDuringProcessEvents' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QEventDispatcherUNIXPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QAtomicInt
    #      QEventDispatcherUNIXPrivate::wakeUpCalledDuringProcessEvents
    address = self.uglySide.call(
        'ritual_get_27QEventDispatcherUNIXPrivate31wakeUpCalledDuringProces'
        'sEvents',
    )
    from . import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @threadPipe.SET
  def _setThreadPipe(self, value: QThreadPipe) -> None:
    """
    Writes Qt's data member 'QThreadPipe
    QEventDispatcherUNIXPrivate::threadPipe'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QThreadPipe
    if not isinstance(value, QThreadPipe):
      raise TypeException('threadPipe', value, QThreadPipe)
    #  writes the data member QThreadPipe
    #      QEventDispatcherUNIXPrivate::threadPipe
    self.uglySide.call(
        'ritual_set_27QEventDispatcherUNIXPrivate10threadPipe',
        self._valueOf(value),
    )

  @socketNotifiers.SET
  def _setSocketNotifiers(
      self,
      value: QHash[int, QSocketNotifierSetUNIX],
  ) -> None:
    """
    Writes Qt's data member 'QHash<int, QSocketNotifierSetUNIX>
    QEventDispatcherUNIXPrivate::socketNotifiers'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSocketNotifierSetUNIX
    if isinstance(value, (list, tuple)):
      value = QHash[int, QSocketNotifierSetUNIX](value)
    if not isinstance(value, QHash[int, QSocketNotifierSetUNIX]):
      raise TypeException(
          'socketNotifiers', value, QHash[int, QSocketNotifierSetUNIX])
    #  writes the data member QHash<int, QSocketNotifierSetUNIX>
    #      QEventDispatcherUNIXPrivate::socketNotifiers
    self.uglySide.call(
        'ritual_set_27QEventDispatcherUNIXPrivate15socketNotifiers',
        self._valueOf(value),
    )

  @pendingNotifiers.SET
  def _setPendingNotifiers(self, value: QList[QSocketNotifier]) -> None:
    """
    Writes Qt's data member 'QList<QSocketNotifier *>
    QEventDispatcherUNIXPrivate::pendingNotifiers'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSocketNotifier
    if isinstance(value, (list, tuple)):
      value = QList[QSocketNotifier](value)
    if not isinstance(value, QList[QSocketNotifier]):
      raise TypeException('pendingNotifiers', value, QList[QSocketNotifier])
    #  writes the data member QList<QSocketNotifier *>
    #      QEventDispatcherUNIXPrivate::pendingNotifiers
    self.uglySide.call(
        'ritual_set_27QEventDispatcherUNIXPrivate16pendingNotifiers',
        self._valueOf(value),
    )

  @timerList.SET
  def _setTimerList(self, value: QTimerInfoList) -> None:
    """
    Writes Qt's data member 'QTimerInfoList
    QEventDispatcherUNIXPrivate::timerList'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QTimerInfoList
    if not isinstance(value, QTimerInfoList):
      raise TypeException('timerList', value, QTimerInfoList)
    #  writes the data member QTimerInfoList
    #      QEventDispatcherUNIXPrivate::timerList
    self.uglySide.call(
        'ritual_set_27QEventDispatcherUNIXPrivate9timerList',
        self._valueOf(value),
    )

  @interrupt.SET
  def _setInterrupt(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt
    QEventDispatcherUNIXPrivate::interrupt'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('interrupt', value, QAtomicInt)
    #  writes the data member QAtomicInt
    #      QEventDispatcherUNIXPrivate::interrupt
    self.uglySide.call(
        'ritual_set_27QEventDispatcherUNIXPrivate9interrupt',
        self._valueOf(value),
    )

  @wakeUpCalledDuringProcessEvents.SET
  def _setWakeUpCalledDuringProcessEvents(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt
    QEventDispatcherUNIXPrivate::wakeUpCalledDuringProcessEvents'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException(
          'wakeUpCalledDuringProcessEvents', value, QAtomicInt)
    #  writes the data member QAtomicInt
    #      QEventDispatcherUNIXPrivate::wakeUpCalledDuringProcessEvents
    self.uglySide.call(
        'ritual_set_27QEventDispatcherUNIXPrivate31wakeUpCalledDuringProces'
        'sEvents',
        self._valueOf(value),
    )

  @overload(QSocketNotifier)
  @overload(NoneType)
  def setSocketNotifierPending(
      self,
      notifier: Optional[QSocketNotifier],
  ) -> None:
    """
    Calls Qt's 'void
    QEventDispatcherUNIXPrivate::setSocketNotifierPending(QSocketNotifier
    *notifier)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventdispatcherunixprivate.html

    Parameters
    ----------

    notifier : Optional[QSocketNotifier]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QEventDispatcherUNIXPrivate::setSocketNotifierPending(
    #      QSocketNotifier *notifier)
    self.uglySide.call(
        'ritual_ZN27QEventDispatcherUNIXPrivate24setSocketNotifierPendingEP'
        '15QSocketNotifier',
        self._addressOf(notifier),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QEventDispatcherUNIXPrivate::QEventDispatcherUNIXPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventdispatcherunixprivate.html
    """
    #  QEventDispatcherUNIXPrivate::QEventDispatcherUNIXPrivate()
    self._noteCreation(QEventDispatcherUNIXPrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN27QEventDispatcherUNIXPrivateC1Ev',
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

  def q_func(self) -> Optional[QEventDispatcherUNIX]:
    """
    Calls Qt's 'QEventDispatcherUNIX *QEventDispatcherUNIXPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventdispatcherunixprivate.html#q_func

    Returns
    -------

    Optional[QEventDispatcherUNIX]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QEventDispatcherUNIX *QEventDispatcherUNIXPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN27QEventDispatcherUNIXPrivate6q_funcEv',
    )
    from . import QEventDispatcherUNIX
    return QEventDispatcherUNIX._cuteAt(address)

  def activateTimers(self) -> int:
    """
    Calls Qt's 'int QEventDispatcherUNIXPrivate::activateTimers()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventdispatcherunixprivate.html#activateTimers
    """
    #  int QEventDispatcherUNIXPrivate::activateTimers()
    return self.uglySide.call(
        'ritual_ZN27QEventDispatcherUNIXPrivate14activateTimersEv',
    )

  def markPendingSocketNotifiers(self) -> None:
    """
    Calls Qt's 'void
    QEventDispatcherUNIXPrivate::markPendingSocketNotifiers()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventdispatcherunixprivate.html
    """
    #  void QEventDispatcherUNIXPrivate::markPendingSocketNotifiers()
    self.uglySide.call(
        'ritual_ZN27QEventDispatcherUNIXPrivate26markPendingSocketNotifiers'
        'Ev',
    )

  def activateSocketNotifiers(self) -> int:
    """
    Calls Qt's 'int QEventDispatcherUNIXPrivate::activateSocketNotifiers()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventdispatcherunixprivate.html
    """
    #  int QEventDispatcherUNIXPrivate::activateSocketNotifiers()
    return self.uglySide.call(
        'ritual_ZN27QEventDispatcherUNIXPrivate23activateSocketNotifiersEv',
    )
