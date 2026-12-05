"""
QFSFileEnginePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qfsfileengine_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QFSFileEnginePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QAbstractFileEnginePrivate, QIODeviceBase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QAbstractFileEngine, QFSFileEngine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractFileEngine = WAIT['QAbstractFileEngine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFSFileEnginePrivate(QAbstractFileEnginePrivate):
  """
  The cute side of Qt's QFSFileEnginePrivate: a plain Python object standing
  in front of one C++ QFSFileEnginePrivate.

  It is built on the cute 'QAbstractFileEnginePrivate', as Qt's
  QFSFileEnginePrivate is built on Qt's QAbstractFileEnginePrivate, and has
  everything that class has.

  C++ hands a QFSFileEnginePrivate around as a copy, so every C++
  QFSFileEnginePrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QFSFileEnginePrivate that has a ritual and that
  Python can call so far, 11 names in all: 'q_func', 'openFh', 'openFd',
  'closeFdFh', 'flushFh', 'posFdFh', 'seekFdFh', 'readLineFdFh',
  'openModeCanCreate', 'openModeToOpenFlags', 'init'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QFSFileEnginePrivate that Python can read are attributes, 12 in all:
  'fileEntry', 'openMode', 'metaData', 'fh', 'fd', 'lastIOCommand',
  'lastFlushFailed', 'closeFileHandle', 'is_sequential', 'tried_stat',
  'need_lstat', 'is_link'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QFSFileEngine *QFSFileEnginePrivate::q_func() const': takes
    in Python what 'QFSFileEngine *QFSFileEnginePrivate::q_func()' takes.
  - Qt's 'QFSFileEnginePrivate::~QFSFileEnginePrivate()': the destructor:
    Python removes its C++ QFSFileEnginePrivate by it, and has no other use
    for it.
  - Qt's 'writes the data member FILE * QFSFileEnginePrivate::fh': a data
    member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  23 of the 38 functions Qt declares: 16 cannot be called and cannot be
  called through the meta-object and cannot be copied; 3 leans on
  'QFSFileEnginePrivate; 2 Qt's library has no name for it, and its code in
  Qt's source does not compile apart from its file; 1 leans on
  'QFileSystemEngine; 1 leans on 'QFileSystemMetaData.

  What to expect
  --------------

  - The C++ QFSFileEnginePrivate is created at the first use, not by
    'QFSFileEnginePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QFSFileEnginePrivate back gives a copy the ritual
    made for Python, in a new cute QFSFileEnginePrivate.
  - Each name of Qt's QFSFileEnginePrivate that has no cute function yet,
    'doStat', 'getPermissions', 'isSequentialFdFh', 'isSymlink', 'map',
    'nativeClose', 'nativeFlush', 'nativeHandle', 'nativeIsSequential',
    'nativeOpen', 'nativeOpenImpl', 'nativePos', 'nativeRead',
    'nativeReadLine', 'nativeSeek', 'nativeSize', 'nativeSyncToDisk',
    'nativeWrite', 'readFdFh', 'sizeFdFh', 'unmap', 'unmapAll', 'writeFdFh',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  #  The enums Qt writes inside QFSFileEnginePrivate, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class LastIOCommand(CuteNum):
    """
    The enum 'QFSFileEnginePrivate::LastIOCommand' of Qt, with the 3 names Qt
    gives in it.
    """

    IOFlushCommand = Kee[int](0)
    IOReadCommand = Kee[int](1)
    IOWriteCommand = Kee[int](2)

  #  The classes Qt writes inside QFSFileEnginePrivate, each a class in here
  #  as in C++.

  class StartAndLength(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QFSFileEnginePrivate::StartAndLength: a plain
    Python object standing in front of one C++
    QFSFileEnginePrivate::StartAndLength.

    C++ hands a QFSFileEnginePrivate::StartAndLength around as a copy, so
    every C++ QFSFileEnginePrivate::StartAndLength behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QFSFileEnginePrivate::StartAndLength yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QFSFileEnginePrivate::StartAndLength that Python can read are attributes,
    2 in all: 'start', 'length'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QFSFileEnginePrivate::StartAndLength::~StartAndLength()': the
      destructor: Python removes its C++ QFSFileEnginePrivate::StartAndLength
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QFSFileEnginePrivate::StartAndLength is created at the first
      use, not by 'QFSFileEnginePrivate::StartAndLength(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QFSFileEnginePrivate::StartAndLength back gives a
      copy the ritual made for Python, in a new cute
      QFSFileEnginePrivate::StartAndLength.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QFSFileEnginePrivate::StartAndLength'

    #  Qt's '~QFSFileEnginePrivate::StartAndLength()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QFSFileEnginePrivate::StartAndLength behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN20QFSFileEnginePrivate14StartAndLengthD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QFSFileEnginePrivate::StartAndLength, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    start = Field()
    length = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @start.GET
    def _getStart(self) -> int:
      """
      Reads Qt's data member 'int
      QFSFileEnginePrivate::StartAndLength::start'.
      """
      #  reads the data member int
      #      QFSFileEnginePrivate::StartAndLength::start
      return self.uglySide.call(
          'ritual_get_20QFSFileEnginePrivate14StartAndLength5start',
      )

    @length.GET
    def _getLength(self) -> int:
      """
      Reads Qt's data member 'size_t
      QFSFileEnginePrivate::StartAndLength::length'.
      """
      #  reads the data member size_t
      #      QFSFileEnginePrivate::StartAndLength::length
      return self.uglySide.call(
          'ritual_get_20QFSFileEnginePrivate14StartAndLength6length',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @start.SET
    def _setStart(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QFSFileEnginePrivate::StartAndLength::start'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('start', value, int)
      #  writes the data member int
      #      QFSFileEnginePrivate::StartAndLength::start
      self.uglySide.call(
          'ritual_set_20QFSFileEnginePrivate14StartAndLength5start', value,
      )

    @length.SET
    def _setLength(self, value: int) -> None:
      """
      Writes Qt's data member 'size_t
      QFSFileEnginePrivate::StartAndLength::length'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('length', value, int)
      #  writes the data member size_t
      #      QFSFileEnginePrivate::StartAndLength::length
      self.uglySide.call(
          'ritual_set_20QFSFileEnginePrivate14StartAndLength6length', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> StartAndLength:
      """
      Gives a new QFSFileEnginePrivate::StartAndLength made by Qt's copy
      constructor: a C++ QFSFileEnginePrivate::StartAndLength of its own,
      which Python owns, holding what this one holds.
      """
      return QFSFileEnginePrivate.StartAndLength(self)

    def __deepcopy__(self, memo: dict) -> StartAndLength:
      """As '__copy__': C++ copies a QFSFileEnginePrivate::StartAndLength whole."""
      return QFSFileEnginePrivate.StartAndLength(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QFSFileEnginePrivate::StartAndLength::StartAndLength()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfsfileengineprivate-startandlength.html
      """
      #  QFSFileEnginePrivate::StartAndLength::StartAndLength()
      self._noteCreation(
          QFSFileEnginePrivate.StartAndLength, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN20QFSFileEnginePrivate14StartAndLengthC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QFSFileEnginePrivate.StartAndLength) -> None:
      """
      Notes what was given, for Qt's
      'QFSFileEnginePrivate::StartAndLength::StartAndLength(const
      QFSFileEnginePrivate::StartAndLength &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfsfileengineprivate-startandlength.html

      Parameters
      ----------

      other : QFSFileEnginePrivate.StartAndLength
        Passed on as a value: Qt reads the C++
        QFSFileEnginePrivate::StartAndLength, which stays Python's own.
      """
      #  QFSFileEnginePrivate::StartAndLength::StartAndLength(const
      #      QFSFileEnginePrivate::StartAndLength &other)
      self._noteCreation(
          QFSFileEnginePrivate.StartAndLength, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN20QFSFileEnginePrivate14StartAndLengthC1ERKS0_',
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
  @overload(QIODeviceBase.OpenMode)
  def openModeCanCreate(openMode: QIODeviceBase.OpenMode) -> bool:
    """
    Calls Qt's 'bool
    QFSFileEnginePrivate::openModeCanCreate(QIODevice::OpenMode openMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfsfileengineprivate.html#openModeCanCreate

    Parameters
    ----------

    openMode : QIODeviceBase.OpenMode
      Passed on as its number.
    """
    #  bool QFSFileEnginePrivate::openModeCanCreate(QIODevice::OpenMode
    #      openMode)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN20QFSFileEnginePrivate17openModeCanCreateE6QFlagsIN13QIOD'
        'eviceBase12OpenModeFlagEE',
        openMode.value,
    )

  @staticmethod
  @overload(QIODeviceBase.OpenMode)
  def openModeToOpenFlags(mode: QIODeviceBase.OpenMode) -> int:
    """
    Calls Qt's 'int
    QFSFileEnginePrivate::openModeToOpenFlags(QIODevice::OpenMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfsfileengineprivate.html#openModeToOpenFlags

    Parameters
    ----------

    mode : QIODeviceBase.OpenMode
      Passed on as its number.
    """
    #  int QFSFileEnginePrivate::openModeToOpenFlags(QIODevice::OpenMode
    #      mode)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN20QFSFileEnginePrivate19openModeToOpenFlagsE6QFlagsIN13QI'
        'ODeviceBase12OpenModeFlagEE',
        mode.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFSFileEnginePrivate'

  #  What C++ makes a QFSFileEnginePrivate of, unasked, where a
  #  QFSFileEnginePrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QFSFileEnginePrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QAbstractFileEngine',)

  #  Qt's '~QFSFileEnginePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QFSFileEnginePrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QFSFileEnginePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFSFileEnginePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  fileEntry = Field()
  openMode = Field()
  metaData = Field()
  fh = Field()
  fd = Field()
  lastIOCommand = Field()
  lastFlushFailed = Field()
  closeFileHandle = Field()
  is_sequential = Field()
  tried_stat = Field()
  need_lstat = Field()
  is_link = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileEntry.GET
  def _getFileEntry(self) -> QFileSystemEntry:
    """
    Reads Qt's data member 'QFileSystemEntry QFSFileEnginePrivate::fileEntry'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QFSFileEnginePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QFileSystemEntry QFSFileEnginePrivate::fileEntry
    address = self.uglySide.call(
        'ritual_get_20QFSFileEnginePrivate9fileEntry',
    )
    from . import QFileSystemEntry
    return QFileSystemEntry._cuteInside(address, self)

  @openMode.GET
  def _getOpenMode(self) -> QIODeviceBase.OpenMode:
    """
    Reads Qt's data member 'QIODevice::OpenMode
    QFSFileEnginePrivate::openMode'.
    """
    #  reads the data member QIODevice::OpenMode
    #      QFSFileEnginePrivate::openMode
    return QIODeviceBase.OpenMode(self.uglySide.call(
        'ritual_get_20QFSFileEnginePrivate8openMode',
    ))

  @metaData.GET
  def _getMetaData(self) -> QFileSystemMetaData:
    """
    Reads Qt's data member 'QFileSystemMetaData
    QFSFileEnginePrivate::metaData' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QFSFileEnginePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QFileSystemMetaData
    #      QFSFileEnginePrivate::metaData
    address = self.uglySide.call(
        'ritual_get_20QFSFileEnginePrivate8metaData',
    )
    from . import QFileSystemMetaData
    return QFileSystemMetaData._cuteInside(address, self)

  @fh.GET
  def _getFh(self) -> Optional[int]:
    """
    Reads Qt's data member 'FILE * QFSFileEnginePrivate::fh'.
    """
    #  reads the data member FILE * QFSFileEnginePrivate::fh
    return self.uglySide.call('ritual_get_20QFSFileEnginePrivate2fh')

  @fd.GET
  def _getFd(self) -> int:
    """
    Reads Qt's data member 'int QFSFileEnginePrivate::fd'.
    """
    #  reads the data member int QFSFileEnginePrivate::fd
    return self.uglySide.call('ritual_get_20QFSFileEnginePrivate2fd')

  @lastIOCommand.GET
  def _getLastIOCommand(self) -> LastIOCommand:
    """
    Reads Qt's data member 'QFSFileEnginePrivate::LastIOCommand
    QFSFileEnginePrivate::lastIOCommand'.
    """
    #  reads the data member LastIOCommand
    #      QFSFileEnginePrivate::lastIOCommand
    return QFSFileEnginePrivate.LastIOCommand(self.uglySide.call(
        'ritual_get_20QFSFileEnginePrivate13lastIOCommand',
    ))

  @lastFlushFailed.GET
  def _getLastFlushFailed(self) -> bool:
    """
    Reads Qt's data member 'bool QFSFileEnginePrivate::lastFlushFailed'.
    """
    #  reads the data member bool QFSFileEnginePrivate::lastFlushFailed
    return self.uglySide.call(
        'ritual_get_20QFSFileEnginePrivate15lastFlushFailed',
    )

  @closeFileHandle.GET
  def _getCloseFileHandle(self) -> bool:
    """
    Reads Qt's data member 'bool QFSFileEnginePrivate::closeFileHandle'.
    """
    #  reads the data member bool QFSFileEnginePrivate::closeFileHandle
    return self.uglySide.call(
        'ritual_get_20QFSFileEnginePrivate15closeFileHandle',
    )

  @is_sequential.GET
  def _getIs_sequential(self) -> int:
    """
    Reads Qt's data member 'uint QFSFileEnginePrivate::is_sequential'.
    """
    #  reads the data member uint QFSFileEnginePrivate::is_sequential
    return self.uglySide.call(
        'ritual_get_20QFSFileEnginePrivate13is_sequential',
    )

  @tried_stat.GET
  def _getTried_stat(self) -> int:
    """
    Reads Qt's data member 'uint QFSFileEnginePrivate::tried_stat'.
    """
    #  reads the data member uint QFSFileEnginePrivate::tried_stat
    return self.uglySide.call(
        'ritual_get_20QFSFileEnginePrivate10tried_stat',
    )

  @need_lstat.GET
  def _getNeed_lstat(self) -> int:
    """
    Reads Qt's data member 'uint QFSFileEnginePrivate::need_lstat'.
    """
    #  reads the data member uint QFSFileEnginePrivate::need_lstat
    return self.uglySide.call(
        'ritual_get_20QFSFileEnginePrivate10need_lstat',
    )

  @is_link.GET
  def _getIs_link(self) -> int:
    """
    Reads Qt's data member 'uint QFSFileEnginePrivate::is_link'.
    """
    #  reads the data member uint QFSFileEnginePrivate::is_link
    return self.uglySide.call('ritual_get_20QFSFileEnginePrivate7is_link')

  def posFdFh(self) -> int:
    """
    Calls Qt's 'qint64 QFSFileEnginePrivate::posFdFh() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfsfileengineprivate.html#posFdFh
    """
    #  qint64 QFSFileEnginePrivate::posFdFh() const
    return self.uglySide.call('ritual_ZNK20QFSFileEnginePrivate7posFdFhEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileEntry.SET
  def _setFileEntry(self, value: QFileSystemEntry) -> None:
    """
    Writes Qt's data member 'QFileSystemEntry
    QFSFileEnginePrivate::fileEntry'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QFileSystemEntry
    if not isinstance(value, QFileSystemEntry):
      raise TypeException('fileEntry', value, QFileSystemEntry)
    #  writes the data member QFileSystemEntry
    #      QFSFileEnginePrivate::fileEntry
    self.uglySide.call(
        'ritual_set_20QFSFileEnginePrivate9fileEntry', self._valueOf(value),
    )

  @openMode.SET
  def _setOpenMode(self, value: QIODeviceBase.OpenMode) -> None:
    """
    Writes Qt's data member 'QIODevice::OpenMode
    QFSFileEnginePrivate::openMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QIODeviceBase.OpenMode):
      raise TypeException('openMode', value, QIODeviceBase.OpenMode)
    #  writes the data member QIODevice::OpenMode
    #      QFSFileEnginePrivate::openMode
    self.uglySide.call(
        'ritual_set_20QFSFileEnginePrivate8openMode', value.value,
    )

  @metaData.SET
  def _setMetaData(self, value: QFileSystemMetaData) -> None:
    """
    Writes Qt's data member 'QFileSystemMetaData
    QFSFileEnginePrivate::metaData'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QFileSystemMetaData
    if not isinstance(value, QFileSystemMetaData):
      raise TypeException('metaData', value, QFileSystemMetaData)
    #  writes the data member QFileSystemMetaData
    #      QFSFileEnginePrivate::metaData
    self.uglySide.call(
        'ritual_set_20QFSFileEnginePrivate8metaData', self._valueOf(value),
    )

  @fd.SET
  def _setFd(self, value: int) -> None:
    """
    Writes Qt's data member 'int QFSFileEnginePrivate::fd'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fd', value, int)
    #  writes the data member int QFSFileEnginePrivate::fd
    self.uglySide.call('ritual_set_20QFSFileEnginePrivate2fd', value)

  @lastIOCommand.SET
  def _setLastIOCommand(self, value: LastIOCommand) -> None:
    """
    Writes Qt's data member 'QFSFileEnginePrivate::LastIOCommand
    QFSFileEnginePrivate::lastIOCommand'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QFSFileEnginePrivate.LastIOCommand):
      raise TypeException(
          'lastIOCommand', value, QFSFileEnginePrivate.LastIOCommand)
    #  writes the data member LastIOCommand
    #      QFSFileEnginePrivate::lastIOCommand
    self.uglySide.call(
        'ritual_set_20QFSFileEnginePrivate13lastIOCommand', value.value,
    )

  @lastFlushFailed.SET
  def _setLastFlushFailed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QFSFileEnginePrivate::lastFlushFailed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('lastFlushFailed', value, bool)
    #  writes the data member bool QFSFileEnginePrivate::lastFlushFailed
    self.uglySide.call(
        'ritual_set_20QFSFileEnginePrivate15lastFlushFailed', value,
    )

  @closeFileHandle.SET
  def _setCloseFileHandle(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QFSFileEnginePrivate::closeFileHandle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('closeFileHandle', value, bool)
    #  writes the data member bool QFSFileEnginePrivate::closeFileHandle
    self.uglySide.call(
        'ritual_set_20QFSFileEnginePrivate15closeFileHandle', value,
    )

  @is_sequential.SET
  def _setIs_sequential(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QFSFileEnginePrivate::is_sequential'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('is_sequential', value, int)
    #  writes the data member uint QFSFileEnginePrivate::is_sequential
    self.uglySide.call(
        'ritual_set_20QFSFileEnginePrivate13is_sequential', value,
    )

  @tried_stat.SET
  def _setTried_stat(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QFSFileEnginePrivate::tried_stat'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tried_stat', value, int)
    #  writes the data member uint QFSFileEnginePrivate::tried_stat
    self.uglySide.call(
        'ritual_set_20QFSFileEnginePrivate10tried_stat', value,
    )

  @need_lstat.SET
  def _setNeed_lstat(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QFSFileEnginePrivate::need_lstat'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('need_lstat', value, int)
    #  writes the data member uint QFSFileEnginePrivate::need_lstat
    self.uglySide.call(
        'ritual_set_20QFSFileEnginePrivate10need_lstat', value,
    )

  @is_link.SET
  def _setIs_link(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QFSFileEnginePrivate::is_link'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('is_link', value, int)
    #  writes the data member uint QFSFileEnginePrivate::is_link
    self.uglySide.call('ritual_set_20QFSFileEnginePrivate7is_link', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QFSFileEnginePrivate:
    """
    Gives a new QFSFileEnginePrivate made by Qt's copy constructor: a C++
    QFSFileEnginePrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QFSFileEnginePrivate(self)

  def __deepcopy__(self, memo: dict) -> QFSFileEnginePrivate:
    """As '__copy__': C++ copies a QFSFileEnginePrivate whole."""
    return QFSFileEnginePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QAbstractFileEngine)
  @overload(NoneType)
  def __init__(self, q: Optional[QAbstractFileEngine]) -> None:
    """
    Notes what was given, for Qt's
    'QFSFileEnginePrivate::QFSFileEnginePrivate(QAbstractFileEngine *q)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfsfileengineprivate.html#QFSFileEnginePrivate

    Parameters
    ----------

    q : Optional[QAbstractFileEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QFSFileEnginePrivate::QFSFileEnginePrivate(QAbstractFileEngine *q)
    self._noteCreation(QFSFileEnginePrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN20QFSFileEnginePrivateC1EP19QAbstractFileEngine',
        self._addressOf(q),
    ))

  @overload(THIS)
  def __init__(self, other: QFSFileEnginePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QFSFileEnginePrivate::QFSFileEnginePrivate(const QFSFileEnginePrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfsfileengineprivate.html#QFSFileEnginePrivate

    Parameters
    ----------

    other : QFSFileEnginePrivate
      Passed on as a value: Qt reads the C++ QFSFileEnginePrivate, which
      stays Python's own.
    """
    #  QFSFileEnginePrivate::QFSFileEnginePrivate(const QFSFileEnginePrivate
    #      &other)
    self._noteCreation(QFSFileEnginePrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN20QFSFileEnginePrivateC1ERKS_',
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

  def q_func(self) -> Optional[QFSFileEngine]:
    """
    Calls Qt's 'QFSFileEngine *QFSFileEnginePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qfsfileengineprivate.html#q_func

    Returns
    -------

    Optional[QFSFileEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFSFileEngine *QFSFileEnginePrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QFSFileEnginePrivate6q_funcEv')
    from . import QFSFileEngine
    return QFSFileEngine._cuteAt(address)

  @overload(QIODeviceBase.OpenMode, int)
  @overload(QIODeviceBase.OpenMode, NoneType)
  def openFh(self, flags: QIODeviceBase.OpenMode, fh: Optional[int]) -> bool:
    """
    Calls Qt's 'bool QFSFileEnginePrivate::openFh(QIODevice::OpenMode flags,
    FILE *fh)'.

    Qt's own words: https://doc.qt.io/qt-6/qfsfileengineprivate.html#openFh

    Parameters
    ----------

    flags : QIODeviceBase.OpenMode
      Passed on as its number.

    fh : Optional[int]
      The address of a 'FILE', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.
    """
    #  bool QFSFileEnginePrivate::openFh(QIODevice::OpenMode flags, FILE *fh)
    return self.uglySide.call(
        'ritual_ZN20QFSFileEnginePrivate6openFhE6QFlagsIN13QIODeviceBase12O'
        'penModeFlagEEP8_IO_FILE',
        flags.value, fh,
    )

  @overload(QIODeviceBase.OpenMode, int)
  def openFd(self, flags: QIODeviceBase.OpenMode, fd: int) -> bool:
    """
    Calls Qt's 'bool QFSFileEnginePrivate::openFd(QIODevice::OpenMode flags,
    int fd)'.

    Qt's own words: https://doc.qt.io/qt-6/qfsfileengineprivate.html#openFd

    Parameters
    ----------

    flags : QIODeviceBase.OpenMode
      Passed on as its number.

    fd : int
      Passed on as it is.
    """
    #  bool QFSFileEnginePrivate::openFd(QIODevice::OpenMode flags, int fd)
    return self.uglySide.call(
        'ritual_ZN20QFSFileEnginePrivate6openFdE6QFlagsIN13QIODeviceBase12O'
        'penModeFlagEEi',
        flags.value, fd,
    )

  def closeFdFh(self) -> bool:
    """
    Calls Qt's 'bool QFSFileEnginePrivate::closeFdFh()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfsfileengineprivate.html#closeFdFh
    """
    #  bool QFSFileEnginePrivate::closeFdFh()
    return self.uglySide.call('ritual_ZN20QFSFileEnginePrivate9closeFdFhEv')

  def flushFh(self) -> bool:
    """
    Calls Qt's 'bool QFSFileEnginePrivate::flushFh()'.

    Qt's own words: https://doc.qt.io/qt-6/qfsfileengineprivate.html#flushFh
    """
    #  bool QFSFileEnginePrivate::flushFh()
    return self.uglySide.call('ritual_ZN20QFSFileEnginePrivate7flushFhEv')

  @overload(int)
  def seekFdFh(self, pos: int) -> bool:
    """
    Calls Qt's 'bool QFSFileEnginePrivate::seekFdFh(qint64 a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qfsfileengineprivate.html#seekFdFh

    Parameters
    ----------

    pos : int
      Passed on as it is.
    """
    #  bool QFSFileEnginePrivate::seekFdFh(qint64 a0)
    return self.uglySide.call(
        'ritual_ZN20QFSFileEnginePrivate8seekFdFhEx', pos,
    )

  @overload(object, int)
  def readLineFdFh(self, data: object, maxlen: int) -> int:
    """
    Calls Qt's 'qint64 QFSFileEnginePrivate::readLineFdFh(char *data, qint64
    maxlen)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfsfileengineprivate.html#readLineFdFh

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    maxlen : int
      Passed on as it is.
    """
    #  qint64 QFSFileEnginePrivate::readLineFdFh(char *data, qint64 maxlen)
    data = self._memoryOf(data, ctypes.c_char, True)
    return self.uglySide.call(
        'ritual_ZN20QFSFileEnginePrivate12readLineFdFhEPcx', data[0], maxlen,
    )

  def init(self) -> None:
    """
    Calls Qt's 'void QFSFileEnginePrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qfsfileengineprivate.html#init
    """
    #  void QFSFileEnginePrivate::init()
    self.uglySide.call('ritual_ZN20QFSFileEnginePrivate4initEv')

  @staticmethod
  def doStat(*__, **_) -> Never:
    """
    Qt's 'bool
    QFSFileEnginePrivate::doStat(QFileSystemMetaData::MetaDataFlags flags)
    const': cannot be called and cannot be called through the meta-object and
    cannot be copied: no header file has its code, Qt's source does not mark
    it or its class for use from outside Qt or writes it 'inline' or nowhere,
    and it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QFSFileEnginePrivate.doStat' has no cute function yet. Qt's 'bool "
        "QFSFileEnginePrivate::doStat(QFileSystemMetaData::MetaDataFlags "
        "flags) const': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def getPermissions(*__, **_) -> Never:
    """
    Qt's 'QAbstractFileEngine::FileFlags
    QFSFileEnginePrivate::getPermissions(QAbstractFileEngine::FileFlags type)
    const': cannot be called and cannot be called through the meta-object and
    cannot be copied: no header file has its code, Qt's source does not mark
    it or its class for use from outside Qt or writes it 'inline' or nowhere,
    and it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QFSFileEnginePrivate.getPermissions' has no cute function yet. "
        "Qt's 'QAbstractFileEngine::FileFlags "
        "QFSFileEnginePrivate::getPermissions(QAbstractFileEngine::FileFlags"
        " type) const': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def isSequentialFdFh(*__, **_) -> Never:
    """
    Qt's 'bool QFSFileEnginePrivate::isSequentialFdFh() const': leans on
    'QFSFileEnginePrivate::doStat(QFlags<QFileSystemMetaData::MetaDataFlag>)
    const', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QFSFileEnginePrivate.isSequentialFdFh' has no cute function yet. "
        "Qt's 'bool QFSFileEnginePrivate::isSequentialFdFh() const': leans "
        "on "
        "'QFSFileEnginePrivate::doStat(QFlags<QFileSystemMetaData::MetaDataF"
        "lag>) const', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def isSymlink(*__, **_) -> Never:
    """
    Qt's 'bool QFSFileEnginePrivate::isSymlink() const': leans on
    'QFileSystemEngine::fillMetaData(QFileSystemEntry const&,
    QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QFSFileEnginePrivate.isSymlink' has no cute function yet. Qt's "
        "'bool QFSFileEnginePrivate::isSymlink() const': leans on "
        "'QFileSystemEngine::fillMetaData(QFileSystemEntry const&, "
        "QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def map(*__, **_) -> Never:
    """
    Qt's 'uchar *QFSFileEnginePrivate::map(qint64 offset, qint64 size,
    QFile::MemoryMapFlags flags)': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QFSFileEnginePrivate.map' has no cute function yet. Qt's 'uchar "
        "*QFSFileEnginePrivate::map(qint64 offset, qint64 size, "
        "QFile::MemoryMapFlags flags)': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def nativeClose(*__, **_) -> Never:
    """
    Qt's 'bool QFSFileEnginePrivate::nativeClose()': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QFSFileEnginePrivate.nativeClose' has no cute function yet. Qt's "
        "'bool QFSFileEnginePrivate::nativeClose()': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def nativeFlush(*__, **_) -> Never:
    """
    Qt's 'bool QFSFileEnginePrivate::nativeFlush()': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QFSFileEnginePrivate.nativeFlush' has no cute function yet. Qt's "
        "'bool QFSFileEnginePrivate::nativeFlush()': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def nativeHandle(*__, **_) -> Never:
    """
    Qt's 'int QFSFileEnginePrivate::nativeHandle() const': cannot be called
    and cannot be called through the meta-object and cannot be copied: no
    header file has its code, Qt's source does not mark it or its class for
    use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QFSFileEnginePrivate.nativeHandle' has no cute function yet. Qt's "
        "'int QFSFileEnginePrivate::nativeHandle() const': cannot be called "
        "and cannot be called through the meta-object and cannot be copied: "
        "no header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def nativeIsSequential(*__, **_) -> Never:
    """
    Qt's 'bool QFSFileEnginePrivate::nativeIsSequential() const': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QFSFileEnginePrivate.nativeIsSequential' has no cute function "
        "yet. Qt's 'bool QFSFileEnginePrivate::nativeIsSequential() const': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def nativeOpen(*__, **_) -> Never:
    """
    Qt's 'bool QFSFileEnginePrivate::nativeOpen(QIODevice::OpenMode openMode,
    std::optional<QFile::Permissions> permissions)': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QFSFileEnginePrivate.nativeOpen' has no cute function yet. Qt's "
        "'bool QFSFileEnginePrivate::nativeOpen(QIODevice::OpenMode "
        "openMode, std::optional<QFile::Permissions> permissions)': cannot "
        "be called and cannot be called through the meta-object and cannot "
        "be copied: no header file has its code, Qt's source does not mark "
        "it or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def nativeOpenImpl(*__, **_) -> Never:
    """
    Qt's 'bool QFSFileEnginePrivate::nativeOpenImpl(QIODevice::OpenMode
    openMode, mode_t mode)': leans on
    'QFileSystemMetaData::fillFromStatxBuf(statx const&)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QFSFileEnginePrivate.nativeOpenImpl' has no cute function yet. "
        "Qt's 'bool "
        "QFSFileEnginePrivate::nativeOpenImpl(QIODevice::OpenMode openMode, "
        "mode_t mode)': leans on "
        "'QFileSystemMetaData::fillFromStatxBuf(statx const&)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def nativePos(*__, **_) -> Never:
    """
    Qt's 'qint64 QFSFileEnginePrivate::nativePos() const': cannot be called
    and cannot be called through the meta-object and cannot be copied: no
    header file has its code, Qt's source does not mark it or its class for
    use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QFSFileEnginePrivate.nativePos' has no cute function yet. Qt's "
        "'qint64 QFSFileEnginePrivate::nativePos() const': cannot be called "
        "and cannot be called through the meta-object and cannot be copied: "
        "no header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def nativeRead(*__, **_) -> Never:
    """
    Qt's 'qint64 QFSFileEnginePrivate::nativeRead(char *data, qint64
    maxlen)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'QFSFileEnginePrivate.nativeRead' has no cute function yet. Qt's "
        "'qint64 QFSFileEnginePrivate::nativeRead(char *data, qint64 "
        "maxlen)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def nativeReadLine(*__, **_) -> Never:
    """
    Qt's 'qint64 QFSFileEnginePrivate::nativeReadLine(char *data, qint64
    maxlen)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'QFSFileEnginePrivate.nativeReadLine' has no cute function yet. "
        "Qt's 'qint64 QFSFileEnginePrivate::nativeReadLine(char *data, "
        "qint64 maxlen)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def nativeSeek(*__, **_) -> Never:
    """
    Qt's 'bool QFSFileEnginePrivate::nativeSeek(qint64 a0)': cannot be called
    and cannot be called through the meta-object and cannot be copied: no
    header file has its code, Qt's source does not mark it or its class for
    use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QFSFileEnginePrivate.nativeSeek' has no cute function yet. Qt's "
        "'bool QFSFileEnginePrivate::nativeSeek(qint64 a0)': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def nativeSize(*__, **_) -> Never:
    """
    Qt's 'qint64 QFSFileEnginePrivate::nativeSize() const': cannot be called
    and cannot be called through the meta-object and cannot be copied: no
    header file has its code, Qt's source does not mark it or its class for
    use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QFSFileEnginePrivate.nativeSize' has no cute function yet. Qt's "
        "'qint64 QFSFileEnginePrivate::nativeSize() const': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def nativeSyncToDisk(*__, **_) -> Never:
    """
    Qt's 'bool QFSFileEnginePrivate::nativeSyncToDisk()': cannot be called
    and cannot be called through the meta-object and cannot be copied: no
    header file has its code, Qt's source does not mark it or its class for
    use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QFSFileEnginePrivate.nativeSyncToDisk' has no cute function yet. "
        "Qt's 'bool QFSFileEnginePrivate::nativeSyncToDisk()': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def nativeWrite(*__, **_) -> Never:
    """
    Qt's 'qint64 QFSFileEnginePrivate::nativeWrite(const char *data, qint64
    len)': cannot be called and cannot be called through the meta-object and
    cannot be copied: no header file has its code, Qt's source does not mark
    it or its class for use from outside Qt or writes it 'inline' or nowhere,
    and it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QFSFileEnginePrivate.nativeWrite' has no cute function yet. Qt's "
        "'qint64 QFSFileEnginePrivate::nativeWrite(const char *data, qint64 "
        "len)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def readFdFh(*__, **_) -> Never:
    """
    Qt's 'qint64 QFSFileEnginePrivate::readFdFh(char *data, qint64 maxlen)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: unknown type name 'SignedIOType'.
    """
    raise NotImplementedError(
        "'QFSFileEnginePrivate.readFdFh' has no cute function yet. Qt's "
        "'qint64 QFSFileEnginePrivate::readFdFh(char *data, qint64 "
        "maxlen)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: unknown type name "
        "'SignedIOType'.")

  @staticmethod
  def sizeFdFh(*__, **_) -> Never:
    """
    Qt's 'qint64 QFSFileEnginePrivate::sizeFdFh() const': leans on
    'QFSFileEnginePrivate::doStat(QFlags<QFileSystemMetaData::MetaDataFlag>)
    const', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QFSFileEnginePrivate.sizeFdFh' has no cute function yet. Qt's "
        "'qint64 QFSFileEnginePrivate::sizeFdFh() const': leans on "
        "'QFSFileEnginePrivate::doStat(QFlags<QFileSystemMetaData::MetaDataF"
        "lag>) const', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def unmap(*__, **_) -> Never:
    """
    Qt's 'bool QFSFileEnginePrivate::unmap(uchar *ptr)': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QFSFileEnginePrivate.unmap' has no cute function yet. Qt's 'bool "
        "QFSFileEnginePrivate::unmap(uchar *ptr)': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def unmapAll(*__, **_) -> Never:
    """
    Qt's 'void QFSFileEnginePrivate::unmapAll()': leans on
    'QFSFileEnginePrivate::unmap(unsigned char*)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QFSFileEnginePrivate.unmapAll' has no cute function yet. Qt's "
        "'void QFSFileEnginePrivate::unmapAll()': leans on "
        "'QFSFileEnginePrivate::unmap(unsigned char*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def writeFdFh(*__, **_) -> Never:
    """
    Qt's 'qint64 QFSFileEnginePrivate::writeFdFh(const char *data, qint64
    len)': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: unknown type name 'SignedIOType'.
    """
    raise NotImplementedError(
        "'QFSFileEnginePrivate.writeFdFh' has no cute function yet. Qt's "
        "'qint64 QFSFileEnginePrivate::writeFdFh(const char *data, qint64 "
        "len)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: unknown type name "
        "'SignedIOType'.")
