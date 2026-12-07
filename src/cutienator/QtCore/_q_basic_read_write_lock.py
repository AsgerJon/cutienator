"""
QBasicReadWriteLock binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qreadwritelock.h, Qt 6.12.0. Changes made here are lost, save
#  'fastTryLockForRead', 'fastTryLockForWrite', written by hand on
#  2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple, Union

  from . import QDeadlineTimer, QReadWriteLockPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDeadlineTimer = WAIT['QDeadlineTimer']
  QReadWriteLockPrivate = WAIT['QReadWriteLockPrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBasicReadWriteLock(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBasicReadWriteLock: a plain Python object standing
  in front of one C++ QBasicReadWriteLock.

  What exists
  -----------

  Every function of Qt's QBasicReadWriteLock that has a ritual and that
  Python can call so far, 19 names in all: 'lockForRead', 'tryLockForRead',
  'lockForWrite', 'tryLockForWrite', 'unlock', 'lock', 'lock_shared',
  'try_lock', 'try_lock_shared', 'unlock_shared', 'tryLockForReadInternal',
  'tryLockForWriteInternal', 'fastTryLockForRead', 'fastTryLockForWrite',
  'contendedTryLockForRead', 'contendedTryLockForWrite', 'contendedUnlock',
  'describeLockInternal', 'describeLockForTSan'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has no ritual
  ------------------

  2 of the 25 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QBasicReadWriteLock is created at the first use, not by
    'QBasicReadWriteLock(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QBasicReadWriteLock.
  - Qt's functions taking a reference to a pointer, 'fastTryLockForRead',
    'fastTryLockForWrite', are written by hand, on the rituals of
    2026-11-25: the state of the lock is a number, an address as the
    'dd' of 'contendedTryLockForRead' is, or None, and the state Qt
    writes back comes after the result, as 'locked, d =
    lock.fastTryLockForRead(None)'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(object)
  def describeLockInternal(dd: object) -> int:
    """
    Calls Qt's 'quintptr QBasicReadWriteLock::describeLockInternal(void
    *dd)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicreadwritelock.html#describeLockInternal

    Parameters
    ----------

    dd : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  quintptr QBasicReadWriteLock::describeLockInternal(void *dd)
    dd = CuteMixin._memoryOf(dd, None, True)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN19QBasicReadWriteLock20describeLockInternalEPv',
        dd[0],
    )

  @staticmethod
  @overload(QReadWriteLockPrivate)
  @overload(NoneType)
  @overload(QReadWriteLockPrivate, int)
  @overload(NoneType, int)
  def describeLockForTSan(
      d: Optional[QReadWriteLockPrivate],
      flags: int = 0,
  ) -> int:
    """
    Calls Qt's 'uint
    QBasicReadWriteLock::describeLockForTSan(QReadWriteLockPrivate *d, uint
    flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicreadwritelock.html#describeLockForTSan

    Parameters
    ----------

    d : Optional[QReadWriteLockPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  uint QBasicReadWriteLock::describeLockForTSan(QReadWriteLockPrivate
    #      *d, uint flags)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN19QBasicReadWriteLock19describeLockForTSanEP21QReadWriteL'
        'ockPrivatej',
        CuteMixin._addressOf(d), flags,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBasicReadWriteLock'

  #  What C++ makes a QBasicReadWriteLock of, unasked, where a
  #  QBasicReadWriteLock is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QBasicReadWriteLock is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QReadWriteLockPrivate',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    'QBasicReadWriteLock::QBasicReadWriteLock()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicreadwritelock.html#QBasicReadWriteLock
    """
    #  QBasicReadWriteLock::QBasicReadWriteLock()
    self._noteCreation(QBasicReadWriteLock, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QBasicReadWriteLockC1Ev',
    ))

  @overload(QReadWriteLockPrivate)
  @overload(NoneType)
  def __init__(self, d: Optional[QReadWriteLockPrivate]) -> None:
    """
    Notes what was given, for Qt's
    'QBasicReadWriteLock::QBasicReadWriteLock(QReadWriteLockPrivate *d)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicreadwritelock.html#QBasicReadWriteLock

    Parameters
    ----------

    d : Optional[QReadWriteLockPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QBasicReadWriteLock::QBasicReadWriteLock(QReadWriteLockPrivate *d)
    self._noteCreation(QBasicReadWriteLock, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN19QBasicReadWriteLockC1EP21QReadWriteLockPrivate',
        self._addressOf(d),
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

  def lockForRead(self) -> None:
    """
    Calls Qt's 'void QBasicReadWriteLock::lockForRead()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicreadwritelock.html#lockForRead
    """
    #  void QBasicReadWriteLock::lockForRead()
    self.uglySide.call('ritual_ZN19QBasicReadWriteLock11lockForReadEv')

  @overload()
  def tryLockForRead(self) -> bool:
    """
    Calls Qt's 'bool QBasicReadWriteLock::tryLockForRead()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicreadwritelock.html#tryLockForRead
    """
    #  bool QBasicReadWriteLock::tryLockForRead()
    return self.uglySide.call(
        'ritual_ZN19QBasicReadWriteLock14tryLockForReadEv',
    )

  @overload(QDeadlineTimer)
  def tryLockForRead(self, timeout: QDeadlineTimer) -> bool:
    """
    Calls Qt's 'bool QBasicReadWriteLock::tryLockForRead(QDeadlineTimer
    timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicreadwritelock.html#tryLockForRead

    Parameters
    ----------

    timeout : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.
    """
    #  bool QBasicReadWriteLock::tryLockForRead(QDeadlineTimer timeout)
    return self.uglySide.call(
        'ritual_ZN19QBasicReadWriteLock14tryLockForReadE14QDeadlineTimer',
        self._valueOf(timeout),
    )

  def lockForWrite(self) -> None:
    """
    Calls Qt's 'void QBasicReadWriteLock::lockForWrite()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicreadwritelock.html#lockForWrite
    """
    #  void QBasicReadWriteLock::lockForWrite()
    self.uglySide.call('ritual_ZN19QBasicReadWriteLock12lockForWriteEv')

  @overload()
  def tryLockForWrite(self) -> bool:
    """
    Calls Qt's 'bool QBasicReadWriteLock::tryLockForWrite()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicreadwritelock.html#tryLockForWrite
    """
    #  bool QBasicReadWriteLock::tryLockForWrite()
    return self.uglySide.call(
        'ritual_ZN19QBasicReadWriteLock15tryLockForWriteEv',
    )

  @overload(QDeadlineTimer)
  def tryLockForWrite(self, timeout: QDeadlineTimer) -> bool:
    """
    Calls Qt's 'bool QBasicReadWriteLock::tryLockForWrite(QDeadlineTimer
    timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicreadwritelock.html#tryLockForWrite

    Parameters
    ----------

    timeout : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.
    """
    #  bool QBasicReadWriteLock::tryLockForWrite(QDeadlineTimer timeout)
    return self.uglySide.call(
        'ritual_ZN19QBasicReadWriteLock15tryLockForWriteE14QDeadlineTimer',
        self._valueOf(timeout),
    )

  def unlock(self) -> None:
    """
    Calls Qt's 'void QBasicReadWriteLock::unlock()'.

    Qt's own words: https://doc.qt.io/qt-6/qbasicreadwritelock.html#unlock
    """
    #  void QBasicReadWriteLock::unlock()
    self.uglySide.call('ritual_ZN19QBasicReadWriteLock6unlockEv')

  def lock(self) -> None:
    """
    Calls Qt's 'void QBasicReadWriteLock::lock()'.

    Qt's own words: https://doc.qt.io/qt-6/qbasicreadwritelock.html#lock
    """
    #  void QBasicReadWriteLock::lock()
    self.uglySide.call('ritual_ZN19QBasicReadWriteLock4lockEv')

  def lock_shared(self) -> None:
    """
    Calls Qt's 'void QBasicReadWriteLock::lock_shared()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicreadwritelock.html#lock_shared
    """
    #  void QBasicReadWriteLock::lock_shared()
    self.uglySide.call('ritual_ZN19QBasicReadWriteLock11lock_sharedEv')

  def try_lock(self) -> bool:
    """
    Calls Qt's 'bool QBasicReadWriteLock::try_lock()'.

    Qt's own words: https://doc.qt.io/qt-6/qbasicreadwritelock.html#try_lock
    """
    #  bool QBasicReadWriteLock::try_lock()
    return self.uglySide.call('ritual_ZN19QBasicReadWriteLock8try_lockEv')

  def try_lock_shared(self) -> bool:
    """
    Calls Qt's 'bool QBasicReadWriteLock::try_lock_shared()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicreadwritelock.html#try_lock_shared
    """
    #  bool QBasicReadWriteLock::try_lock_shared()
    return self.uglySide.call(
        'ritual_ZN19QBasicReadWriteLock15try_lock_sharedEv',
    )

  def unlock_shared(self) -> None:
    """
    Calls Qt's 'void QBasicReadWriteLock::unlock_shared()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicreadwritelock.html#unlock_shared
    """
    #  void QBasicReadWriteLock::unlock_shared()
    self.uglySide.call('ritual_ZN19QBasicReadWriteLock13unlock_sharedEv')

  @overload(QDeadlineTimer, int)
  def tryLockForReadInternal(
      self,
      timeout: QDeadlineTimer,
      tsanFlags: int,
  ) -> bool:
    """
    Calls Qt's 'bool
    QBasicReadWriteLock::tryLockForReadInternal(QDeadlineTimer timeout,
    unsigned int tsanFlags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicreadwritelock.html#tryLockForReadInternal

    Parameters
    ----------

    timeout : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.

    tsanFlags : int
      Passed on as it is.
    """
    #  bool QBasicReadWriteLock::tryLockForReadInternal(QDeadlineTimer
    #      timeout, unsigned int tsanFlags)
    return self.uglySide.call(
        'ritual_ZN19QBasicReadWriteLock22tryLockForReadInternalE14QDeadline'
        'Timerj',
        self._valueOf(timeout), tsanFlags,
    )

  @overload(QDeadlineTimer, int)
  def tryLockForWriteInternal(
      self,
      timeout: QDeadlineTimer,
      tsanFlags: int,
  ) -> bool:
    """
    Calls Qt's 'bool
    QBasicReadWriteLock::tryLockForWriteInternal(QDeadlineTimer timeout,
    unsigned int tsanFlags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicreadwritelock.html#tryLockForWriteInternal

    Parameters
    ----------

    timeout : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.

    tsanFlags : int
      Passed on as it is.
    """
    #  bool QBasicReadWriteLock::tryLockForWriteInternal(QDeadlineTimer
    #      timeout, unsigned int tsanFlags)
    return self.uglySide.call(
        'ritual_ZN19QBasicReadWriteLock23tryLockForWriteInternalE14QDeadlin'
        'eTimerj',
        self._valueOf(timeout), tsanFlags,
    )

  @overload(QDeadlineTimer, object)
  def contendedTryLockForRead(
      self,
      timeout: QDeadlineTimer,
      dd: object,
  ) -> bool:
    """
    Calls Qt's 'bool
    QBasicReadWriteLock::contendedTryLockForRead(QDeadlineTimer timeout, void
    *dd)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicreadwritelock.html#contendedTryLockForRead

    Parameters
    ----------

    timeout : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.

    dd : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QBasicReadWriteLock::contendedTryLockForRead(QDeadlineTimer
    #      timeout, void *dd)
    dd = self._memoryOf(dd, None, True)
    return self.uglySide.call(
        'ritual_ZN19QBasicReadWriteLock23contendedTryLockForReadE14QDeadlin'
        'eTimerPv',
        self._valueOf(timeout), dd[0],
    )

  @overload(QDeadlineTimer, object)
  def contendedTryLockForWrite(
      self,
      timeout: QDeadlineTimer,
      dd: object,
  ) -> bool:
    """
    Calls Qt's 'bool
    QBasicReadWriteLock::contendedTryLockForWrite(QDeadlineTimer timeout,
    void *dd)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicreadwritelock.html#contendedTryLockForWrite

    Parameters
    ----------

    timeout : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.

    dd : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QBasicReadWriteLock::contendedTryLockForWrite(QDeadlineTimer
    #      timeout, void *dd)
    dd = self._memoryOf(dd, None, True)
    return self.uglySide.call(
        'ritual_ZN19QBasicReadWriteLock24contendedTryLockForWriteE14QDeadli'
        'neTimerPv',
        self._valueOf(timeout), dd[0],
    )

  @overload(object)
  def contendedUnlock(self, dd: object) -> None:
    """
    Calls Qt's 'void QBasicReadWriteLock::contendedUnlock(void *dd)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicreadwritelock.html#contendedUnlock

    Parameters
    ----------

    dd : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QBasicReadWriteLock::contendedUnlock(void *dd)
    dd = self._memoryOf(dd, None, True)
    self.uglySide.call(
        'ritual_ZN19QBasicReadWriteLock15contendedUnlockEPv', dd[0],
    )

  @overload(int)
  @overload(QReadWriteLockPrivate)
  @overload(NoneType)
  def fastTryLockForRead(
      self,
      d: Union[int, QReadWriteLockPrivate, None],
  ) -> Tuple[bool, Optional[int]]:
    """
    Tries once, without waiting, to lock for reading, as Qt's 'bool
    QBasicReadWriteLock::fastTryLockForRead(QReadWriteLockPrivate *&d)'
    does: 'locked, d = lock.fastTryLockForRead(None)'. Written by hand.

    'd' is the state of the lock as the caller last saw it, the word
    Qt keeps in 'd_ptr': None while the lock is free, a small number
    for a lock held without waiters (2 locked for writing, 1 for one
    reader and 0x10 more for each further reader), or the address of
    the QReadWriteLockPrivate Qt makes once threads wait. Qt locks where
    the lock still is in that state and a reader may join it; else it
    leaves the lock as it is and writes the state it found into 'd',
    which is given back after the result: the number to hand on to
    'contendedTryLockForRead', as Qt's own 'tryLockForReadInternal'
    does. A lock locked here is unlocked by 'unlock'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicreadwritelock.html#fastTryLockForRead

    Parameters
    ----------

    d : Union[int, QReadWriteLockPrivate, None]
      The state as the caller saw it: a number, a QReadWriteLockPrivate
      for its address, or None for a free lock (C++'s nullptr).

    Returns
    -------

    Tuple[bool, Optional[int]]
      Whether the lock is locked for reading now, and the state Qt left
      in 'd': as given where Qt locked, else the one it found, None for
      a free lock.

    Raises
    ------

    TypeError
      'd' is a bool, which C++ takes for no pointer. Nothing reaches C++
      then.

    OverflowError
      'd' is a number no address can be: below 0, or too large for an
      address of this machine. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    if isinstance(d, bool):
      #  worktoy takes a bool where an int goes; C++ takes none for a
      #  pointer.
      infoSpec = """Qt's 'QBasicReadWriteLock::fastTryLockForRead' takes
      the state of the lock as a number, a QReadWriteLockPrivate or None,
      and a bool is none of them."""
      raise TypeError(' '.join(infoSpec.split()))
    if isinstance(d, int):
      if d < 0 or d >> (8 * ctypes.sizeof(ctypes.c_void_p)):
        infoSpec = """Qt's 'QBasicReadWriteLock::fastTryLockForRead'
        takes the state of the lock as an address, and %d is none on
        this machine."""
        raise OverflowError(' '.join((infoSpec % d).split()))
      word = d or None
    else:
      word = CuteMixin._valueOf(d) if d is not None else None
    #  Qt's reference to a pointer is the address of a pointer Python
    #  holds for the call, and reads afterwards.
    cell = ctypes.c_void_p(word)
    locked = self.uglySide.call(
        'ritual_ZN19QBasicReadWriteLock18fastTryLockForReadERP21QReadWrit'
        'eLockPrivate',
        ctypes.addressof(cell),
    )
    return bool(locked), cell.value

  @overload(int)
  @overload(QReadWriteLockPrivate)
  @overload(NoneType)
  def fastTryLockForWrite(
      self,
      d: Union[int, QReadWriteLockPrivate, None],
  ) -> Tuple[bool, Optional[int]]:
    """
    Tries once, without waiting, to lock for writing, as Qt's 'bool
    QBasicReadWriteLock::fastTryLockForWrite(QReadWriteLockPrivate *&d)'
    does: 'locked, d = lock.fastTryLockForWrite(None)'. Written by hand.

    'd' is the state of the lock as the caller last saw it, the word
    Qt keeps in 'd_ptr', as for 'fastTryLockForRead'. Qt locks only a
    free lock, and only where 'd' says it is free (None); else it
    leaves the lock as it is, and where it tried, writes the state it
    found into 'd', which is given back after the result: the number
    to hand on to 'contendedTryLockForWrite', as Qt's own
    'tryLockForWriteInternal' does. A lock locked here is unlocked by
    'unlock'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicreadwritelock.html#fastTryLockForWrite

    Parameters
    ----------

    d : Union[int, QReadWriteLockPrivate, None]
      The state as the caller saw it: a number, a QReadWriteLockPrivate
      for its address, or None for a free lock (C++'s nullptr).

    Returns
    -------

    Tuple[bool, Optional[int]]
      Whether the lock is locked for writing now, and the state Qt left
      in 'd': as given where Qt locked or did not try, else the one it
      found, None for a free lock.

    Raises
    ------

    TypeError
      'd' is a bool, which C++ takes for no pointer. Nothing reaches C++
      then.

    OverflowError
      'd' is a number no address can be: below 0, or too large for an
      address of this machine. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    if isinstance(d, bool):
      #  worktoy takes a bool where an int goes; C++ takes none for a
      #  pointer.
      infoSpec = """Qt's 'QBasicReadWriteLock::fastTryLockForWrite' takes
      the state of the lock as a number, a QReadWriteLockPrivate or None,
      and a bool is none of them."""
      raise TypeError(' '.join(infoSpec.split()))
    if isinstance(d, int):
      if d < 0 or d >> (8 * ctypes.sizeof(ctypes.c_void_p)):
        infoSpec = """Qt's 'QBasicReadWriteLock::fastTryLockForWrite'
        takes the state of the lock as an address, and %d is none on
        this machine."""
        raise OverflowError(' '.join((infoSpec % d).split()))
      word = d or None
    else:
      word = CuteMixin._valueOf(d) if d is not None else None
    #  Qt's reference to a pointer is the address of a pointer Python
    #  holds for the call, and reads afterwards.
    cell = ctypes.c_void_p(word)
    locked = self.uglySide.call(
        'ritual_ZN19QBasicReadWriteLock19fastTryLockForWriteERP21QReadWri'
        'teLockPrivate',
        ctypes.addressof(cell),
    )
    return bool(locked), cell.value
