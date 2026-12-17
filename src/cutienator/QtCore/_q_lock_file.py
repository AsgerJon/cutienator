"""
QLockFile binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qlockfile.h, Qt 6.12.0. Changes made here are lost, save 'tryLock',
#  written by hand on 2026-12-17 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from . import QString
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QString = WAIT['QString']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QLockFile(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QLockFile: a plain Python object standing in front of
  one C++ QLockFile.

  Nothing of Qt takes a QLockFile over once a program made it, so the C++
  QLockFile behind a cute one a program made is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes, and
  its destructor runs then, as it does in C++ at the end of a block. One
  handed to Qt by its address is Python's no more, and is never removed by
  Python.

  What exists
  -----------

  Every function of Qt's QLockFile that has a ritual and that Python can call
  so far, 11 names in all: 'fileName', 'lock', 'tryLock', 'unlock',
  'setStaleLockTime', 'staleLockTime', 'staleLockTimeAsDuration', 'isLocked',
  'getLockInfo', 'removeStaleLockFile', 'error'. It can be made from Python,
  in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLockFile::~QLockFile()': the destructor: Python removes its C++
    QLockFile by it, and has no other use for it.
  - Qt's 'bool QLockFile::tryLock(std::chrono::milliseconds timeout)': takes
    in Python what 'bool QLockFile::tryLock(int timeout)' takes.
  - Qt's 'void QLockFile::setStaleLockTime(std::chrono::milliseconds value)':
    takes in Python what 'void QLockFile::setStaleLockTime(int a0)' takes.

  What has no ritual
  ------------------

  4 of the 19 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QLockFile is created at the first use, not by 'QLockFile(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes the C++ QLockFile a program made when its cute object
    goes, unless Qt was handed its address. One Qt made and handed out is
    Qt's, and stays.
  """

  #  The enums Qt writes inside QLockFile, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class LockError(CuteNum):
    """
    The enum 'QLockFile::LockError' of Qt, with the 4 names Qt gives in it.
    """

    NoError = Kee[int](0)
    LockFailedError = Kee[int](1)
    PermissionError = Kee[int](2)
    UnknownError = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLockFile'

  #  Qt's '~QLockFile()'. C++ cannot copy the class, and nothing of Qt takes
  #  one over, so Python owns the C++ QLockFile behind a cute one a program
  #  made, and removes it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN9QLockFileD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def fileName(self) -> str:
    """
    Calls Qt's 'QString QLockFile::fileName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlockfile.html#fileName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QLockFile::fileName() const
    return self.uglySide.call('ritual_ZNK9QLockFile8fileNameEv')

  def staleLockTime(self) -> int:
    """
    Calls Qt's 'int QLockFile::staleLockTime() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlockfile.html#staleLockTime
    """
    #  int QLockFile::staleLockTime() const
    return self.uglySide.call('ritual_ZNK9QLockFile13staleLockTimeEv')

  def staleLockTimeAsDuration(self) -> int:
    """
    Calls Qt's 'std::chrono::milliseconds
    QLockFile::staleLockTimeAsDuration() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlockfile.html#staleLockTimeAsDuration

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'std::chrono::milliseconds' says.
    """
    #  std::chrono::milliseconds QLockFile::staleLockTimeAsDuration() const
    return self.uglySide.call(
        'ritual_ZNK9QLockFile23staleLockTimeAsDurationEv',
    )

  def isLocked(self) -> bool:
    """
    Calls Qt's 'bool QLockFile::isLocked() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlockfile.html#isLocked
    """
    #  bool QLockFile::isLocked() const
    return self.uglySide.call('ritual_ZNK9QLockFile8isLockedEv')

  @overload(QString, QString)
  @overload(QString, NoneType)
  @overload(NoneType, QString)
  @overload(NoneType, NoneType)
  def getLockInfo(
      self,
      hostname: Optional[QString],
      appname: Optional[QString],
  ) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool QLockFile::getLockInfo(qint64 *pid, QString *hostname,
    QString *appname) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlockfile.html#getLockInfo

    Parameters
    ----------

    hostname : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    appname : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'pid'.
    """
    #  bool QLockFile::getLockInfo(qint64 *pid, QString *hostname, QString
    #      *appname) const
    pid = ctypes.c_longlong()
    given = self.uglySide.call(
        'ritual_ZNK9QLockFile11getLockInfoEPxP7QStringS2_',
        ctypes.addressof(pid), self._addressOf(hostname),
        self._addressOf(appname),
    )
    return given, pid.value

  def error(self) -> LockError:
    """
    Calls Qt's 'LockError QLockFile::error() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlockfile.html#error

    Returns
    -------

    LockError
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'LockError(number)' gives.
    """
    #  LockError QLockFile::error() const
    return QLockFile.LockError(self.uglySide.call(
        'ritual_ZNK9QLockFile5errorEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setStaleLockTime(self, staleLockTime: int) -> None:
    """
    Calls Qt's 'void QLockFile::setStaleLockTime(int a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qlockfile.html#setStaleLockTime

    Parameters
    ----------

    staleLockTime : int
      Passed on as it is.
    """
    #  void QLockFile::setStaleLockTime(int a0)
    self.uglySide.call(
        'ritual_ZN9QLockFile16setStaleLockTimeEi', staleLockTime,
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

  @overload(str)
  def __init__(self, fileName: str) -> None:
    """
    Notes what was given, for Qt's 'QLockFile::QLockFile(const QString
    &fileName)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlockfile.html#QLockFile

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QLockFile::QLockFile(const QString &fileName)
    self._noteCreation(QLockFile, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QLockFileC1ERK7QString', fileName,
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

  def lock(self) -> bool:
    """
    Calls Qt's 'bool QLockFile::lock()'.

    Qt's own words: https://doc.qt.io/qt-6/qlockfile.html#lock
    """
    #  bool QLockFile::lock()
    return self.uglySide.call('ritual_ZN9QLockFile4lockEv')

  @overload()
  @overload(int)
  def tryLock(self, timeout: int = 0) -> bool:
    """
    Calls Qt's 'bool QLockFile::tryLock(int timeout)'.

    Qt's own words: https://doc.qt.io/qt-6/qlockfile.html#tryLock

    Parameters
    ----------

    timeout : int
      Passed on as it is. May be left out, as in Qt: it is then 0: it does
      not wait.
    """
    #  bool QLockFile::tryLock(int timeout)
    return self.uglySide.call('ritual_ZN9QLockFile7tryLockEi', timeout)

  def unlock(self) -> None:
    """
    Calls Qt's 'void QLockFile::unlock()'.

    Qt's own words: https://doc.qt.io/qt-6/qlockfile.html#unlock
    """
    #  void QLockFile::unlock()
    self.uglySide.call('ritual_ZN9QLockFile6unlockEv')

  def removeStaleLockFile(self) -> bool:
    """
    Calls Qt's 'bool QLockFile::removeStaleLockFile()'.

    Qt's own words: https://doc.qt.io/qt-6/qlockfile.html#removeStaleLockFile
    """
    #  bool QLockFile::removeStaleLockFile()
    return self.uglySide.call('ritual_ZN9QLockFile19removeStaleLockFileEv')
