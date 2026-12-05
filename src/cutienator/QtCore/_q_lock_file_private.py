"""
QLockFilePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qlockfile_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QLockFilePrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QLockFile

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QByteArray

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QLockFilePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QLockFilePrivate: a plain Python object standing in
  front of one C++ QLockFilePrivate.

  C++ hands a QLockFilePrivate around as a copy, so every C++
  QLockFilePrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QLockFilePrivate that has a ritual and that Python
  can call so far, 3 names in all: 'lockFileContents', 'processNameByPid',
  'getLockFileHandle'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's QLockFilePrivate that Python can read are
  attributes, 5 in all: 'fileName', 'fileHandle', 'staleLockTime',
  'lockError', 'isLocked'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLockFilePrivate::~QLockFilePrivate()': the destructor: Python
    removes its C++ QLockFilePrivate by it, and has no other use for it.
  - Qt's 'writes the data member std::chrono::milliseconds
    QLockFilePrivate::staleLockTime': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  6 of the 12 functions Qt declares: 4 cannot be called and cannot be called
  through the meta-object and cannot be copied; 2 leans on 'QLockFilePrivate.

  What to expect
  --------------

  - The C++ QLockFilePrivate is created at the first use, not by
    'QLockFilePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QLockFilePrivate back gives a copy the ritual made
    for Python, in a new cute QLockFilePrivate.
  - Each name of Qt's QLockFilePrivate that has no cute function yet,
    'getLockInfo_helper', 'isApparentlyStale', 'isProcessRunning',
    'openNewFileDescriptor', 'removeStaleLock', 'tryLock_sys', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QLockFilePrivate, each a class in here as
  #  in C++.

  class LockFileInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QLockFilePrivate::LockFileInfo: a plain Python
    object standing in front of one C++ QLockFilePrivate::LockFileInfo.

    C++ hands a QLockFilePrivate::LockFileInfo around as a copy, so every C++
    QLockFilePrivate::LockFileInfo behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QLockFilePrivate::LockFileInfo yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QLockFilePrivate::LockFileInfo that Python can read are attributes, 5 in
    all: 'pid', 'appname', 'hostname', 'hostid', 'bootid'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QLockFilePrivate::LockFileInfo::~LockFileInfo()': the destructor:
      Python removes its C++ QLockFilePrivate::LockFileInfo by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QLockFilePrivate::LockFileInfo is created at the first use, not
      by 'QLockFilePrivate::LockFileInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QLockFilePrivate::LockFileInfo back gives a copy
      the ritual made for Python, in a new cute
      QLockFilePrivate::LockFileInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QLockFilePrivate::LockFileInfo'

    #  Qt's '~QLockFilePrivate::LockFileInfo()'. Naming it makes this a value
    #  class: Python owns every C++ QLockFilePrivate::LockFileInfo behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QLockFilePrivate12LockFileInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QLockFilePrivate::LockFileInfo, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    pid = Field()
    appname = Field()
    hostname = Field()
    hostid = Field()
    bootid = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @pid.GET
    def _getPid(self) -> int:
      """
      Reads Qt's data member 'qint64 QLockFilePrivate::LockFileInfo::pid'.
      """
      #  reads the data member qint64 QLockFilePrivate::LockFileInfo::pid
      return self.uglySide.call(
          'ritual_get_16QLockFilePrivate12LockFileInfo3pid',
      )

    @appname.GET
    def _getAppname(self) -> str:
      """
      Reads Qt's data member 'QString
      QLockFilePrivate::LockFileInfo::appname'.
      """
      #  reads the data member QString
      #      QLockFilePrivate::LockFileInfo::appname
      return self.uglySide.call(
          'ritual_get_16QLockFilePrivate12LockFileInfo7appname',
      )

    @hostname.GET
    def _getHostname(self) -> str:
      """
      Reads Qt's data member 'QString
      QLockFilePrivate::LockFileInfo::hostname'.
      """
      #  reads the data member QString
      #      QLockFilePrivate::LockFileInfo::hostname
      return self.uglySide.call(
          'ritual_get_16QLockFilePrivate12LockFileInfo8hostname',
      )

    @hostid.GET
    def _getHostid(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QLockFilePrivate::LockFileInfo::hostid' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QLockFilePrivate::LockFileInfo. It keeps this object alive while it is
      held.
      """
      #  reads the data member QByteArray
      #      QLockFilePrivate::LockFileInfo::hostid
      address = self.uglySide.call(
          'ritual_get_16QLockFilePrivate12LockFileInfo6hostid',
      )
      from . import QByteArray
      return QByteArray._cuteInside(address, self)

    @bootid.GET
    def _getBootid(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QLockFilePrivate::LockFileInfo::bootid' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QLockFilePrivate::LockFileInfo. It keeps this object alive while it is
      held.
      """
      #  reads the data member QByteArray
      #      QLockFilePrivate::LockFileInfo::bootid
      address = self.uglySide.call(
          'ritual_get_16QLockFilePrivate12LockFileInfo6bootid',
      )
      from . import QByteArray
      return QByteArray._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @pid.SET
    def _setPid(self, value: int) -> None:
      """
      Writes Qt's data member 'qint64 QLockFilePrivate::LockFileInfo::pid'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('pid', value, int)
      #  writes the data member qint64 QLockFilePrivate::LockFileInfo::pid
      self.uglySide.call(
          'ritual_set_16QLockFilePrivate12LockFileInfo3pid', value,
      )

    @appname.SET
    def _setAppname(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QLockFilePrivate::LockFileInfo::appname'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('appname', value, str)
      #  writes the data member QString
      #      QLockFilePrivate::LockFileInfo::appname
      self.uglySide.call(
          'ritual_set_16QLockFilePrivate12LockFileInfo7appname', value,
      )

    @hostname.SET
    def _setHostname(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QLockFilePrivate::LockFileInfo::hostname'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('hostname', value, str)
      #  writes the data member QString
      #      QLockFilePrivate::LockFileInfo::hostname
      self.uglySide.call(
          'ritual_set_16QLockFilePrivate12LockFileInfo8hostname', value,
      )

    @hostid.SET
    def _setHostid(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QLockFilePrivate::LockFileInfo::hostid'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('hostid', value, QByteArray)
      #  writes the data member QByteArray
      #      QLockFilePrivate::LockFileInfo::hostid
      self.uglySide.call(
          'ritual_set_16QLockFilePrivate12LockFileInfo6hostid',
          self._valueOf(value),
      )

    @bootid.SET
    def _setBootid(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QLockFilePrivate::LockFileInfo::bootid'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('bootid', value, QByteArray)
      #  writes the data member QByteArray
      #      QLockFilePrivate::LockFileInfo::bootid
      self.uglySide.call(
          'ritual_set_16QLockFilePrivate12LockFileInfo6bootid',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> LockFileInfo:
      """
      Gives a new QLockFilePrivate::LockFileInfo made by Qt's copy
      constructor: a C++ QLockFilePrivate::LockFileInfo of its own, which
      Python owns, holding what this one holds.
      """
      return QLockFilePrivate.LockFileInfo(self)

    def __deepcopy__(self, memo: dict) -> LockFileInfo:
      """As '__copy__': C++ copies a QLockFilePrivate::LockFileInfo whole."""
      return QLockFilePrivate.LockFileInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QLockFilePrivate::LockFileInfo::LockFileInfo()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlockfileprivate-lockfileinfo.html#LockFileInfo
      """
      #  QLockFilePrivate::LockFileInfo::LockFileInfo()
      self._noteCreation(
          QLockFilePrivate.LockFileInfo, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN16QLockFilePrivate12LockFileInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QLockFilePrivate.LockFileInfo) -> None:
      """
      Notes what was given, for Qt's
      'QLockFilePrivate::LockFileInfo::LockFileInfo(const
      QLockFilePrivate::LockFileInfo &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlockfileprivate-lockfileinfo.html#LockFileInfo

      Parameters
      ----------

      other : QLockFilePrivate.LockFileInfo
        Passed on as a value: Qt reads the C++
        QLockFilePrivate::LockFileInfo, which stays Python's own.
      """
      #  QLockFilePrivate::LockFileInfo::LockFileInfo(const
      #      QLockFilePrivate::LockFileInfo &other)
      self._noteCreation(
          QLockFilePrivate.LockFileInfo, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN16QLockFilePrivate12LockFileInfoC1ERKS0_',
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
  @overload(int)
  def processNameByPid(pid: int) -> str:
    """
    Calls Qt's 'QString QLockFilePrivate::processNameByPid(qint64 pid)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlockfileprivate.html#processNameByPid

    Parameters
    ----------

    pid : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QLockFilePrivate::processNameByPid(qint64 pid)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN16QLockFilePrivate16processNameByPidEx', pid,
    )

  @staticmethod
  @overload(QLockFile)
  @overload(NoneType)
  def getLockFileHandle(f: Optional[QLockFile]) -> int:
    """
    Calls Qt's 'int QLockFilePrivate::getLockFileHandle(QLockFile *f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlockfileprivate.html#getLockFileHandle

    Parameters
    ----------

    f : Optional[QLockFile]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QLockFilePrivate::getLockFileHandle(QLockFile *f)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QLockFilePrivate17getLockFileHandleEP9QLockFile',
        CuteMixin._addressOf(f),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLockFilePrivate'

  #  Qt's '~QLockFilePrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QLockFilePrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QLockFilePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLockFilePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  fileName = Field()
  fileHandle = Field()
  staleLockTime = Field()
  lockError = Field()
  isLocked = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileName.GET
  def _getFileName(self) -> str:
    """
    Reads Qt's data member 'QString QLockFilePrivate::fileName'.
    """
    #  reads the data member QString QLockFilePrivate::fileName
    return self.uglySide.call('ritual_get_16QLockFilePrivate8fileName')

  @fileHandle.GET
  def _getFileHandle(self) -> int:
    """
    Reads Qt's data member 'int QLockFilePrivate::fileHandle'.
    """
    #  reads the data member int QLockFilePrivate::fileHandle
    return self.uglySide.call('ritual_get_16QLockFilePrivate10fileHandle')

  @staleLockTime.GET
  def _getStaleLockTime(self) -> int:
    """
    Reads Qt's data member 'std::chrono::milliseconds
    QLockFilePrivate::staleLockTime'.
    """
    #  reads the data member std::chrono::milliseconds
    #      QLockFilePrivate::staleLockTime
    return self.uglySide.call('ritual_get_16QLockFilePrivate13staleLockTime')

  @lockError.GET
  def _getLockError(self) -> QLockFile.LockError:
    """
    Reads Qt's data member 'QLockFile::LockError
    QLockFilePrivate::lockError'.
    """
    #  reads the data member QLockFile::LockError QLockFilePrivate::lockError
    return QLockFile.LockError(self.uglySide.call(
        'ritual_get_16QLockFilePrivate9lockError',
    ))

  @isLocked.GET
  def _getIsLocked(self) -> bool:
    """
    Reads Qt's data member 'bool QLockFilePrivate::isLocked'.
    """
    #  reads the data member bool QLockFilePrivate::isLocked
    return self.uglySide.call('ritual_get_16QLockFilePrivate8isLocked')

  def lockFileContents(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QLockFilePrivate::lockFileContents() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlockfileprivate.html#lockFileContents

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QLockFilePrivate::lockFileContents() const
    address = self.uglySide.call(
        'ritual_ZNK16QLockFilePrivate16lockFileContentsEv',
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileName.SET
  def _setFileName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QLockFilePrivate::fileName'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('fileName', value, str)
    #  writes the data member QString QLockFilePrivate::fileName
    self.uglySide.call('ritual_set_16QLockFilePrivate8fileName', value)

  @fileHandle.SET
  def _setFileHandle(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLockFilePrivate::fileHandle'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fileHandle', value, int)
    #  writes the data member int QLockFilePrivate::fileHandle
    self.uglySide.call('ritual_set_16QLockFilePrivate10fileHandle', value)

  @lockError.SET
  def _setLockError(self, value: QLockFile.LockError) -> None:
    """
    Writes Qt's data member 'QLockFile::LockError
    QLockFilePrivate::lockError'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QLockFile.LockError):
      raise TypeException('lockError', value, QLockFile.LockError)
    #  writes the data member QLockFile::LockError
    #      QLockFilePrivate::lockError
    self.uglySide.call(
        'ritual_set_16QLockFilePrivate9lockError', value.value,
    )

  @isLocked.SET
  def _setIsLocked(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLockFilePrivate::isLocked'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isLocked', value, bool)
    #  writes the data member bool QLockFilePrivate::isLocked
    self.uglySide.call('ritual_set_16QLockFilePrivate8isLocked', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLockFilePrivate:
    """
    Gives a new QLockFilePrivate made by Qt's copy constructor: a C++
    QLockFilePrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QLockFilePrivate(self)

  def __deepcopy__(self, memo: dict) -> QLockFilePrivate:
    """As '__copy__': C++ copies a QLockFilePrivate whole."""
    return QLockFilePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def __init__(self, fn: str) -> None:
    """
    Notes what was given, for Qt's 'QLockFilePrivate::QLockFilePrivate(const
    QString &fn)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlockfileprivate.html#QLockFilePrivate

    Parameters
    ----------

    fn : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QLockFilePrivate::QLockFilePrivate(const QString &fn)
    self._noteCreation(QLockFilePrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QLockFilePrivateC1ERK7QString', fn,
    ))

  @overload(THIS)
  def __init__(self, other: QLockFilePrivate) -> None:
    """
    Notes what was given, for Qt's 'QLockFilePrivate::QLockFilePrivate(const
    QLockFilePrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlockfileprivate.html#QLockFilePrivate

    Parameters
    ----------

    other : QLockFilePrivate
      Passed on as a value: Qt reads the C++ QLockFilePrivate, which stays
      Python's own.
    """
    #  QLockFilePrivate::QLockFilePrivate(const QLockFilePrivate &other)
    self._noteCreation(QLockFilePrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QLockFilePrivateC1ERKS_', self._valueOf(other),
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
  def getLockInfo_helper(*__, **_) -> Never:
    """
    Qt's 'bool QLockFilePrivate::getLockInfo_helper(const QString &fileName,
    LockFileInfo *info)': leans on
    'QLockFilePrivate::openNewFileDescriptor(QString const&)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QLockFilePrivate.getLockInfo_helper' has no cute function yet. "
        "Qt's 'bool QLockFilePrivate::getLockInfo_helper(const QString "
        "&fileName, LockFileInfo *info)': leans on "
        "'QLockFilePrivate::openNewFileDescriptor(QString const&)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def isApparentlyStale(*__, **_) -> Never:
    """
    Qt's 'bool QLockFilePrivate::isApparentlyStale() const': leans on
    'QLockFilePrivate::isProcessRunning(long long, QString const&)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QLockFilePrivate.isApparentlyStale' has no cute function yet. "
        "Qt's 'bool QLockFilePrivate::isApparentlyStale() const': leans on "
        "'QLockFilePrivate::isProcessRunning(long long, QString const&)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def isProcessRunning(*__, **_) -> Never:
    """
    Qt's 'bool QLockFilePrivate::isProcessRunning(qint64 pid, const QString
    &appname)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'QLockFilePrivate.isProcessRunning' has no cute function yet. Qt's "
        "'bool QLockFilePrivate::isProcessRunning(qint64 pid, const QString "
        "&appname)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def openNewFileDescriptor(*__, **_) -> Never:
    """
    Qt's 'int QLockFilePrivate::openNewFileDescriptor(const QString
    &fileName)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QLockFilePrivate.openNewFileDescriptor' has no cute function yet. "
        "Qt's 'int QLockFilePrivate::openNewFileDescriptor(const QString "
        "&fileName)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def removeStaleLock(*__, **_) -> Never:
    """
    Qt's 'bool QLockFilePrivate::removeStaleLock()': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QLockFilePrivate.removeStaleLock' has no cute function yet. Qt's "
        "'bool QLockFilePrivate::removeStaleLock()': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def tryLock_sys(*__, **_) -> Never:
    """
    Qt's 'QLockFile::LockError QLockFilePrivate::tryLock_sys()': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QLockFilePrivate.tryLock_sys' has no cute function yet. Qt's "
        "'QLockFile::LockError QLockFilePrivate::tryLock_sys()': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")
