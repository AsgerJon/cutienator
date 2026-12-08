"""
QReadWriteLockPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qreadwritelock_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QReadWriteLockPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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

  from . import QDeadlineTimer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDeadlineTimer = WAIT['QDeadlineTimer']


class QReadWriteLockPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QReadWriteLockPrivate: a plain Python object standing
  in front of one C++ QReadWriteLockPrivate.

  What exists
  -----------

  Every function of Qt's QReadWriteLockPrivate that has a ritual and that
  Python can call so far, 5 names in all: 'unlock', 'recursiveLockForWrite',
  'recursiveLockForRead', 'recursiveUnlock', 'describeState'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QReadWriteLockPrivate that Python can read are attributes, 7 in all:
  'readerCount', 'writerCount', 'waitingReaders', 'waitingWriters',
  'recursive', 'id', 'currentWriter'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'bool
    QReadWriteLockPrivate::lockForWrite(std::unique_lock<std::mutex> &lock,
    QDeadlineTimer timeout)': names 'std::unique_lock<std::mutex>', which has
    no cute class yet.
  - Qt's 'bool
    QReadWriteLockPrivate::lockForRead(std::unique_lock<std::mutex> &lock,
    QDeadlineTimer timeout)': names 'std::unique_lock<std::mutex>', which has
    no cute class yet.
  - Qt's 'writes the data member Qt::HANDLE
    QReadWriteLockPrivate::currentWriter': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  3 of the 11 functions Qt declares: 2 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 a template.

  What to expect
  --------------

  - The C++ QReadWriteLockPrivate is created at the first use, not by
    'QReadWriteLockPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QReadWriteLockPrivate.
  - Each name of Qt's QReadWriteLockPrivate that has no cute function yet,
    'allocate', 'lockForRead', 'lockForWrite', 'release',
    'waitConditionWait', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The classes Qt writes inside QReadWriteLockPrivate, each a class in here
  #  as in C++.

  class Reader(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QReadWriteLockPrivate::Reader: a plain Python
    object standing in front of one C++ QReadWriteLockPrivate::Reader.

    C++ hands a QReadWriteLockPrivate::Reader around as a copy, so every C++
    QReadWriteLockPrivate::Reader behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QReadWriteLockPrivate::Reader yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QReadWriteLockPrivate::Reader that Python can read are attributes, 2 in
    all: 'handle', 'recursionLevel'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QReadWriteLockPrivate::Reader::~Reader()': the destructor: Python
      removes its C++ QReadWriteLockPrivate::Reader by it, and has no other
      use for it.
    - Qt's 'writes the data member Qt::HANDLE
      QReadWriteLockPrivate::Reader::handle': a data member of a type Python
      has no way to hand over yet.

    What to expect
    --------------

    - The C++ QReadWriteLockPrivate::Reader is created at the first use, not
      by 'QReadWriteLockPrivate::Reader(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QReadWriteLockPrivate::Reader back gives a copy the
      ritual made for Python, in a new cute QReadWriteLockPrivate::Reader.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QReadWriteLockPrivate::Reader'

    #  Qt's '~QReadWriteLockPrivate::Reader()'. Naming it makes this a value
    #  class: Python owns every C++ QReadWriteLockPrivate::Reader behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN21QReadWriteLockPrivate6ReaderD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QReadWriteLockPrivate::Reader, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    handle = Field()
    recursionLevel = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @handle.GET
    def _getHandle(self) -> Optional[int]:
      """
      Reads Qt's data member 'Qt::HANDLE
      QReadWriteLockPrivate::Reader::handle'.
      """
      #  reads the data member Qt::HANDLE
      #      QReadWriteLockPrivate::Reader::handle
      return self.uglySide.call(
          'ritual_get_21QReadWriteLockPrivate6Reader6handle',
      )

    @recursionLevel.GET
    def _getRecursionLevel(self) -> int:
      """
      Reads Qt's data member 'int
      QReadWriteLockPrivate::Reader::recursionLevel'.
      """
      #  reads the data member int
      #      QReadWriteLockPrivate::Reader::recursionLevel
      return self.uglySide.call(
          'ritual_get_21QReadWriteLockPrivate6Reader14recursionLevel',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @recursionLevel.SET
    def _setRecursionLevel(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QReadWriteLockPrivate::Reader::recursionLevel'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('recursionLevel', value, int)
      #  writes the data member int
      #      QReadWriteLockPrivate::Reader::recursionLevel
      self.uglySide.call(
          'ritual_set_21QReadWriteLockPrivate6Reader14recursionLevel', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Reader:
      """
      Gives a new QReadWriteLockPrivate::Reader made by Qt's copy
      constructor: a C++ QReadWriteLockPrivate::Reader of its own, which
      Python owns, holding what this one holds.
      """
      return QReadWriteLockPrivate.Reader(self)

    def __deepcopy__(self, memo: dict) -> Reader:
      """As '__copy__': C++ copies a QReadWriteLockPrivate::Reader whole."""
      return QReadWriteLockPrivate.Reader(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QReadWriteLockPrivate::Reader::Reader()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qreadwritelockprivate-reader.html#Reader
      """
      #  QReadWriteLockPrivate::Reader::Reader()
      self._noteCreation(
          QReadWriteLockPrivate.Reader, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN21QReadWriteLockPrivate6ReaderC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QReadWriteLockPrivate.Reader) -> None:
      """
      Notes what was given, for Qt's
      'QReadWriteLockPrivate::Reader::Reader(const
      QReadWriteLockPrivate::Reader &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qreadwritelockprivate-reader.html#Reader

      Parameters
      ----------

      other : QReadWriteLockPrivate.Reader
        Passed on as a value: Qt reads the C++ QReadWriteLockPrivate::Reader,
        which stays Python's own.
      """
      #  QReadWriteLockPrivate::Reader::Reader(const
      #      QReadWriteLockPrivate::Reader &other)
      self._noteCreation(
          QReadWriteLockPrivate.Reader, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN21QReadWriteLockPrivate6ReaderC1ERKS0_',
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

  @staticmethod
  @overload(object)
  def describeState(dd: object) -> int:
    """
    Calls Qt's 'quintptr QReadWriteLockPrivate::describeState(void *dd)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qreadwritelockprivate.html#describeState

    Parameters
    ----------

    dd : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  quintptr QReadWriteLockPrivate::describeState(void *dd)
    dd = CuteMixin._memoryOf(dd, None, True)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN21QReadWriteLockPrivate13describeStateEPv',
        dd[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QReadWriteLockPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QReadWriteLockPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  readerCount = Field()
  writerCount = Field()
  waitingReaders = Field()
  waitingWriters = Field()
  recursive = Field()
  id = Field()
  currentWriter = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @readerCount.GET
  def _getReaderCount(self) -> int:
    """
    Reads Qt's data member 'int QReadWriteLockPrivate::readerCount'.
    """
    #  reads the data member int QReadWriteLockPrivate::readerCount
    return self.uglySide.call(
        'ritual_get_21QReadWriteLockPrivate11readerCount',
    )

  @writerCount.GET
  def _getWriterCount(self) -> int:
    """
    Reads Qt's data member 'int QReadWriteLockPrivate::writerCount'.
    """
    #  reads the data member int QReadWriteLockPrivate::writerCount
    return self.uglySide.call(
        'ritual_get_21QReadWriteLockPrivate11writerCount',
    )

  @waitingReaders.GET
  def _getWaitingReaders(self) -> int:
    """
    Reads Qt's data member 'int QReadWriteLockPrivate::waitingReaders'.
    """
    #  reads the data member int QReadWriteLockPrivate::waitingReaders
    return self.uglySide.call(
        'ritual_get_21QReadWriteLockPrivate14waitingReaders',
    )

  @waitingWriters.GET
  def _getWaitingWriters(self) -> int:
    """
    Reads Qt's data member 'int QReadWriteLockPrivate::waitingWriters'.
    """
    #  reads the data member int QReadWriteLockPrivate::waitingWriters
    return self.uglySide.call(
        'ritual_get_21QReadWriteLockPrivate14waitingWriters',
    )

  @recursive.GET
  def _getRecursive(self) -> bool:
    """
    Reads Qt's data member 'bool QReadWriteLockPrivate::recursive'.
    """
    #  reads the data member const bool QReadWriteLockPrivate::recursive
    return self.uglySide.call('ritual_get_21QReadWriteLockPrivate9recursive')

  @id.GET
  def _getId(self) -> int:
    """
    Reads Qt's data member 'int QReadWriteLockPrivate::id'.
    """
    #  reads the data member int QReadWriteLockPrivate::id
    return self.uglySide.call('ritual_get_21QReadWriteLockPrivate2id')

  @currentWriter.GET
  def _getCurrentWriter(self) -> Optional[int]:
    """
    Reads Qt's data member 'Qt::HANDLE QReadWriteLockPrivate::currentWriter'.
    """
    #  reads the data member Qt::HANDLE QReadWriteLockPrivate::currentWriter
    return self.uglySide.call(
        'ritual_get_21QReadWriteLockPrivate13currentWriter',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @readerCount.SET
  def _setReaderCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QReadWriteLockPrivate::readerCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('readerCount', value, int)
    #  writes the data member int QReadWriteLockPrivate::readerCount
    self.uglySide.call(
        'ritual_set_21QReadWriteLockPrivate11readerCount', value,
    )

  @writerCount.SET
  def _setWriterCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QReadWriteLockPrivate::writerCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('writerCount', value, int)
    #  writes the data member int QReadWriteLockPrivate::writerCount
    self.uglySide.call(
        'ritual_set_21QReadWriteLockPrivate11writerCount', value,
    )

  @waitingReaders.SET
  def _setWaitingReaders(self, value: int) -> None:
    """
    Writes Qt's data member 'int QReadWriteLockPrivate::waitingReaders'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('waitingReaders', value, int)
    #  writes the data member int QReadWriteLockPrivate::waitingReaders
    self.uglySide.call(
        'ritual_set_21QReadWriteLockPrivate14waitingReaders', value,
    )

  @waitingWriters.SET
  def _setWaitingWriters(self, value: int) -> None:
    """
    Writes Qt's data member 'int QReadWriteLockPrivate::waitingWriters'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('waitingWriters', value, int)
    #  writes the data member int QReadWriteLockPrivate::waitingWriters
    self.uglySide.call(
        'ritual_set_21QReadWriteLockPrivate14waitingWriters', value,
    )

  @id.SET
  def _setId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QReadWriteLockPrivate::id'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('id', value, int)
    #  writes the data member int QReadWriteLockPrivate::id
    self.uglySide.call('ritual_set_21QReadWriteLockPrivate2id', value)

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
  @overload(bool)
  def __init__(self, isRecursive: bool = False) -> None:
    """
    Notes what was given, for Qt's
    'QReadWriteLockPrivate::QReadWriteLockPrivate(bool isRecursive)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qreadwritelockprivate.html#QReadWriteLockPrivate

    Parameters
    ----------

    isRecursive : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  QReadWriteLockPrivate::QReadWriteLockPrivate(bool isRecursive)
    self._noteCreation(QReadWriteLockPrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN21QReadWriteLockPrivateC1Eb', isRecursive,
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

  def unlock(self) -> None:
    """
    Calls Qt's 'void QReadWriteLockPrivate::unlock()'.

    Qt's own words: https://doc.qt.io/qt-6/qreadwritelockprivate.html#unlock
    """
    #  void QReadWriteLockPrivate::unlock()
    self.uglySide.call('ritual_ZN21QReadWriteLockPrivate6unlockEv')

  @overload(QDeadlineTimer)
  def recursiveLockForWrite(self, timeout: QDeadlineTimer) -> bool:
    """
    Calls Qt's 'bool
    QReadWriteLockPrivate::recursiveLockForWrite(QDeadlineTimer timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qreadwritelockprivate.html#recursiveLockForWrite

    Parameters
    ----------

    timeout : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.
    """
    #  bool QReadWriteLockPrivate::recursiveLockForWrite(QDeadlineTimer
    #      timeout)
    return self.uglySide.call(
        'ritual_ZN21QReadWriteLockPrivate21recursiveLockForWriteE14QDeadlin'
        'eTimer',
        self._valueOf(timeout),
    )

  @overload(QDeadlineTimer)
  def recursiveLockForRead(self, timeout: QDeadlineTimer) -> bool:
    """
    Calls Qt's 'bool
    QReadWriteLockPrivate::recursiveLockForRead(QDeadlineTimer timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qreadwritelockprivate.html#recursiveLockForRead

    Parameters
    ----------

    timeout : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.
    """
    #  bool QReadWriteLockPrivate::recursiveLockForRead(QDeadlineTimer
    #      timeout)
    return self.uglySide.call(
        'ritual_ZN21QReadWriteLockPrivate20recursiveLockForReadE14QDeadline'
        'Timer',
        self._valueOf(timeout),
    )

  def recursiveUnlock(self) -> None:
    """
    Calls Qt's 'void QReadWriteLockPrivate::recursiveUnlock()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qreadwritelockprivate.html#recursiveUnlock
    """
    #  void QReadWriteLockPrivate::recursiveUnlock()
    self.uglySide.call('ritual_ZN21QReadWriteLockPrivate15recursiveUnlockEv')

  @staticmethod
  def allocate(*__, **_) -> Never:
    """
    Qt's 'QReadWriteLockPrivate *QReadWriteLockPrivate::allocate()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'qrwl_freelist'.
    """
    raise NotImplementedError(
        "'QReadWriteLockPrivate.allocate' has no cute function yet. Qt's "
        "'QReadWriteLockPrivate *QReadWriteLockPrivate::allocate()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'qrwl_freelist'.")

  @staticmethod
  def lockForRead(*__, **_) -> Never:
    """
    Qt's 'bool
    QReadWriteLockPrivate::lockForRead(std::unique_lock<std::mutex> &lock,
    QDeadlineTimer timeout)': names 'std::unique_lock<std::mutex>', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QReadWriteLockPrivate.lockForRead' has no cute function yet. Qt's "
        "'bool "
        "QReadWriteLockPrivate::lockForRead(std::unique_lock<std::mutex> "
        "&lock, QDeadlineTimer timeout)': names "
        "'std::unique_lock<std::mutex>', which has no cute class yet.")

  @staticmethod
  def lockForWrite(*__, **_) -> Never:
    """
    Qt's 'bool
    QReadWriteLockPrivate::lockForWrite(std::unique_lock<std::mutex> &lock,
    QDeadlineTimer timeout)': names 'std::unique_lock<std::mutex>', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QReadWriteLockPrivate.lockForWrite' has no cute function yet. "
        "Qt's 'bool "
        "QReadWriteLockPrivate::lockForWrite(std::unique_lock<std::mutex> "
        "&lock, QDeadlineTimer timeout)': names "
        "'std::unique_lock<std::mutex>', which has no cute class yet.")

  @staticmethod
  def release(*__, **_) -> Never:
    """
    Qt's 'void QReadWriteLockPrivate::release()': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier 'qrwl_freelist'.
    """
    raise NotImplementedError(
        "'QReadWriteLockPrivate.release' has no cute function yet. Qt's "
        "'void QReadWriteLockPrivate::release()': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier 'qrwl_freelist'.")

  @staticmethod
  def waitConditionWait(*__, **_) -> Never:
    """
    Qt's 'QReadWriteLockPrivate::waitConditionWait': a template: a pattern
    and no single function.
    """
    raise NotImplementedError(
        "'QReadWriteLockPrivate.waitConditionWait' has no cute function "
        "yet. Qt's 'QReadWriteLockPrivate::waitConditionWait': a template: "
        "a pattern and no single function.")
