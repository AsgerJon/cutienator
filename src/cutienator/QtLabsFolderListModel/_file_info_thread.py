"""
FileInfoThread binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLabsFolderListModel/6.12.0/QtLabsFolderListModel/private/fileinfothread_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means FileInfoThread to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..QtCore import QDir, QList, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from . import FileProperty
  from ..QtCore import QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  FileProperty = WAIT['FileProperty']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class FileInfoThread(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's FileInfoThread: a plain Python object standing in
  front of one C++ FileInfoThread.

  What exists
  -----------

  Every function of Qt's FileInfoThread that has a ritual and that Python can
  call so far, 7 names in all: 'metaObject', 'clear', 'removePath',
  'dirChanged', 'updateFile', 'run', 'findChangeRange'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's FileInfoThread that Python can read are
  attributes, 17 in all: 'scanPending', 'watcher', 'currentFileList',
  'sortFlags', 'currentPath', 'rootPath', 'nameFilters', 'needUpdate',
  'showFiles', 'showDirs', 'showDirsFirst', 'showDotAndDotDot', 'showDot',
  'showDotDot', 'showHidden', 'showOnlyReadable', 'caseSensitive'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *FileInfoThread::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int FileInfoThread::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'FileInfoThread::~FileInfoThread()': the destructor: Python never
    removes a C++ FileInfoThread.
  - Qt's 'reads the data member UpdateTypes FileInfoThread::updateTypes':
    gives the enum 'FileInfoThread::UpdateType', whose class cannot be named
    here.

  What has no ritual
  ------------------

  26 of the 36 functions Qt declares: 15 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 4 the
  compiler refuses its ritual as it would be written here; 3 leans on
  'FileInfoThread; 2 not a gap; 2 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ FileInfoThread is created at the first use, not by
    'FileInfoThread(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ FileInfoThread.
  - Qt tells when it has removed the C++ FileInfoThread. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's FileInfoThread that has no cute function yet,
    '__init__', 'directoryChanged', 'directoryUpdated', 'getFileInfos',
    'initiateScan', 'runOnce', 'setCaseSensitive', 'setNameFilters',
    'setPath', 'setRootPath', 'setShowDirs', 'setShowDirsFirst',
    'setShowDot', 'setShowDotAndDotDot', 'setShowDotDot', 'setShowFiles',
    'setShowHidden', 'setShowOnlyReadable', 'setSortFlags', 'sortFinished',
    'statusChanged', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'FileInfoThread'
  #  The signals Qt declares in FileInfoThread, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'directoryChanged', 'directoryUpdated', 'sortFinished',
      'statusChanged',
  )

  #  A C++ FileInfoThread Python makes is of a C++ class of ours, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_FileInfoThread'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's FileInfoThread, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  scanPending = Field()
  watcher = Field()
  currentFileList = Field()
  sortFlags = Field()
  currentPath = Field()
  rootPath = Field()
  nameFilters = Field()
  needUpdate = Field()
  showFiles = Field()
  showDirs = Field()
  showDirsFirst = Field()
  showDotAndDotDot = Field()
  showDot = Field()
  showDotDot = Field()
  showHidden = Field()
  showOnlyReadable = Field()
  caseSensitive = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @scanPending.GET
  def _getScanPending(self) -> bool:
    """
    Reads Qt's data member 'bool FileInfoThread::scanPending'.
    """
    #  reads the data member bool FileInfoThread::scanPending
    return self.uglySide.call('ritual_get_14FileInfoThread11scanPending')

  @watcher.GET
  def _getWatcher(self) -> Optional[QFileSystemWatcher]:
    """
    Reads Qt's data member 'QFileSystemWatcher * FileInfoThread::watcher'.
    """
    #  reads the data member QFileSystemWatcher * FileInfoThread::watcher
    address = self.uglySide.call('ritual_get_14FileInfoThread7watcher')
    from ..QtCore import QFileSystemWatcher
    return QFileSystemWatcher._cuteAt(address)

  @currentFileList.GET
  def _getCurrentFileList(self) -> QList[FileProperty]:
    """
    Reads Qt's data member 'QList<FileProperty>
    FileInfoThread::currentFileList' in place: what it gives stands for the
    member itself, and a change made through it changes this FileInfoThread.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<FileProperty>
    #      FileInfoThread::currentFileList
    address = self.uglySide.call(
        'ritual_get_14FileInfoThread15currentFileList',
    )
    from . import FileProperty
    return QList[FileProperty]._cuteInside(address, self)

  @sortFlags.GET
  def _getSortFlags(self) -> QDir.SortFlags:
    """
    Reads Qt's data member 'QDir::SortFlags FileInfoThread::sortFlags'.
    """
    #  reads the data member QDir::SortFlags FileInfoThread::sortFlags
    return QDir.SortFlags(self.uglySide.call(
        'ritual_get_14FileInfoThread9sortFlags',
    ))

  @currentPath.GET
  def _getCurrentPath(self) -> str:
    """
    Reads Qt's data member 'QString FileInfoThread::currentPath'.
    """
    #  reads the data member QString FileInfoThread::currentPath
    return self.uglySide.call('ritual_get_14FileInfoThread11currentPath')

  @rootPath.GET
  def _getRootPath(self) -> str:
    """
    Reads Qt's data member 'QString FileInfoThread::rootPath'.
    """
    #  reads the data member QString FileInfoThread::rootPath
    return self.uglySide.call('ritual_get_14FileInfoThread8rootPath')

  @nameFilters.GET
  def _getNameFilters(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList FileInfoThread::nameFilters' in
    place: what it gives stands for the member itself, and a change made
    through it changes this FileInfoThread. It keeps this object alive while
    it is held.
    """
    #  reads the data member QStringList FileInfoThread::nameFilters
    address = self.uglySide.call('ritual_get_14FileInfoThread11nameFilters')
    return QStringList._cuteInside(address, self)

  @needUpdate.GET
  def _getNeedUpdate(self) -> bool:
    """
    Reads Qt's data member 'bool FileInfoThread::needUpdate'.
    """
    #  reads the data member bool FileInfoThread::needUpdate
    return self.uglySide.call('ritual_get_14FileInfoThread10needUpdate')

  @showFiles.GET
  def _getShowFiles(self) -> bool:
    """
    Reads Qt's data member 'bool FileInfoThread::showFiles'.
    """
    #  reads the data member bool FileInfoThread::showFiles
    return self.uglySide.call('ritual_get_14FileInfoThread9showFiles')

  @showDirs.GET
  def _getShowDirs(self) -> bool:
    """
    Reads Qt's data member 'bool FileInfoThread::showDirs'.
    """
    #  reads the data member bool FileInfoThread::showDirs
    return self.uglySide.call('ritual_get_14FileInfoThread8showDirs')

  @showDirsFirst.GET
  def _getShowDirsFirst(self) -> bool:
    """
    Reads Qt's data member 'bool FileInfoThread::showDirsFirst'.
    """
    #  reads the data member bool FileInfoThread::showDirsFirst
    return self.uglySide.call('ritual_get_14FileInfoThread13showDirsFirst')

  @showDotAndDotDot.GET
  def _getShowDotAndDotDot(self) -> bool:
    """
    Reads Qt's data member 'bool FileInfoThread::showDotAndDotDot'.
    """
    #  reads the data member bool FileInfoThread::showDotAndDotDot
    return self.uglySide.call(
        'ritual_get_14FileInfoThread16showDotAndDotDot',
    )

  @showDot.GET
  def _getShowDot(self) -> bool:
    """
    Reads Qt's data member 'bool FileInfoThread::showDot'.
    """
    #  reads the data member bool FileInfoThread::showDot
    return self.uglySide.call('ritual_get_14FileInfoThread7showDot')

  @showDotDot.GET
  def _getShowDotDot(self) -> bool:
    """
    Reads Qt's data member 'bool FileInfoThread::showDotDot'.
    """
    #  reads the data member bool FileInfoThread::showDotDot
    return self.uglySide.call('ritual_get_14FileInfoThread10showDotDot')

  @showHidden.GET
  def _getShowHidden(self) -> bool:
    """
    Reads Qt's data member 'bool FileInfoThread::showHidden'.
    """
    #  reads the data member bool FileInfoThread::showHidden
    return self.uglySide.call('ritual_get_14FileInfoThread10showHidden')

  @showOnlyReadable.GET
  def _getShowOnlyReadable(self) -> bool:
    """
    Reads Qt's data member 'bool FileInfoThread::showOnlyReadable'.
    """
    #  reads the data member bool FileInfoThread::showOnlyReadable
    return self.uglySide.call(
        'ritual_get_14FileInfoThread16showOnlyReadable',
    )

  @caseSensitive.GET
  def _getCaseSensitive(self) -> bool:
    """
    Reads Qt's data member 'bool FileInfoThread::caseSensitive'.
    """
    #  reads the data member bool FileInfoThread::caseSensitive
    return self.uglySide.call('ritual_get_14FileInfoThread13caseSensitive')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *FileInfoThread::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/fileinfothread.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *FileInfoThread::metaObject() const
    address = self.uglySide.call('ritual_ZNK14FileInfoThread10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @scanPending.SET
  def _setScanPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool FileInfoThread::scanPending'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('scanPending', value, bool)
    #  writes the data member bool FileInfoThread::scanPending
    self.uglySide.call('ritual_set_14FileInfoThread11scanPending', value)

  @watcher.SET
  def _setWatcher(self, value: QFileSystemWatcher) -> None:
    """
    Writes Qt's data member 'QFileSystemWatcher * FileInfoThread::watcher'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QFileSystemWatcher
    if not isinstance(value, (QFileSystemWatcher, NoneType)):
      raise TypeException('watcher', value, QFileSystemWatcher, NoneType)
    #  writes the data member QFileSystemWatcher * FileInfoThread::watcher
    self.uglySide.call(
        'ritual_set_14FileInfoThread7watcher', self._addressOf(value),
    )

  @currentFileList.SET
  def _setCurrentFileList(self, value: QList[FileProperty]) -> None:
    """
    Writes Qt's data member 'QList<FileProperty>
    FileInfoThread::currentFileList'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import FileProperty
    if isinstance(value, (list, tuple)):
      value = QList[FileProperty](value)
    if not isinstance(value, QList[FileProperty]):
      raise TypeException('currentFileList', value, QList[FileProperty])
    #  writes the data member QList<FileProperty>
    #      FileInfoThread::currentFileList
    self.uglySide.call(
        'ritual_set_14FileInfoThread15currentFileList', self._valueOf(value),
    )

  @sortFlags.SET
  def _setSortFlags(self, value: QDir.SortFlags) -> None:
    """
    Writes Qt's data member 'QDir::SortFlags FileInfoThread::sortFlags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QDir.SortFlags):
      raise TypeException('sortFlags', value, QDir.SortFlags)
    #  writes the data member QDir::SortFlags FileInfoThread::sortFlags
    self.uglySide.call('ritual_set_14FileInfoThread9sortFlags', value.value)

  @currentPath.SET
  def _setCurrentPath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString FileInfoThread::currentPath'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('currentPath', value, str)
    #  writes the data member QString FileInfoThread::currentPath
    self.uglySide.call('ritual_set_14FileInfoThread11currentPath', value)

  @rootPath.SET
  def _setRootPath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString FileInfoThread::rootPath'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('rootPath', value, str)
    #  writes the data member QString FileInfoThread::rootPath
    self.uglySide.call('ritual_set_14FileInfoThread8rootPath', value)

  @nameFilters.SET
  def _setNameFilters(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList FileInfoThread::nameFilters'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('nameFilters', value, QStringList)
    #  writes the data member QStringList FileInfoThread::nameFilters
    self.uglySide.call(
        'ritual_set_14FileInfoThread11nameFilters', self._valueOf(value),
    )

  @needUpdate.SET
  def _setNeedUpdate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool FileInfoThread::needUpdate'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('needUpdate', value, bool)
    #  writes the data member bool FileInfoThread::needUpdate
    self.uglySide.call('ritual_set_14FileInfoThread10needUpdate', value)

  @showFiles.SET
  def _setShowFiles(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool FileInfoThread::showFiles'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('showFiles', value, bool)
    #  writes the data member bool FileInfoThread::showFiles
    self.uglySide.call('ritual_set_14FileInfoThread9showFiles', value)

  @showDirs.SET
  def _setShowDirs(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool FileInfoThread::showDirs'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('showDirs', value, bool)
    #  writes the data member bool FileInfoThread::showDirs
    self.uglySide.call('ritual_set_14FileInfoThread8showDirs', value)

  @showDirsFirst.SET
  def _setShowDirsFirst(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool FileInfoThread::showDirsFirst'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('showDirsFirst', value, bool)
    #  writes the data member bool FileInfoThread::showDirsFirst
    self.uglySide.call('ritual_set_14FileInfoThread13showDirsFirst', value)

  @showDotAndDotDot.SET
  def _setShowDotAndDotDot(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool FileInfoThread::showDotAndDotDot'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('showDotAndDotDot', value, bool)
    #  writes the data member bool FileInfoThread::showDotAndDotDot
    self.uglySide.call(
        'ritual_set_14FileInfoThread16showDotAndDotDot', value,
    )

  @showDot.SET
  def _setShowDot(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool FileInfoThread::showDot'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('showDot', value, bool)
    #  writes the data member bool FileInfoThread::showDot
    self.uglySide.call('ritual_set_14FileInfoThread7showDot', value)

  @showDotDot.SET
  def _setShowDotDot(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool FileInfoThread::showDotDot'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('showDotDot', value, bool)
    #  writes the data member bool FileInfoThread::showDotDot
    self.uglySide.call('ritual_set_14FileInfoThread10showDotDot', value)

  @showHidden.SET
  def _setShowHidden(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool FileInfoThread::showHidden'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('showHidden', value, bool)
    #  writes the data member bool FileInfoThread::showHidden
    self.uglySide.call('ritual_set_14FileInfoThread10showHidden', value)

  @showOnlyReadable.SET
  def _setShowOnlyReadable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool FileInfoThread::showOnlyReadable'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('showOnlyReadable', value, bool)
    #  writes the data member bool FileInfoThread::showOnlyReadable
    self.uglySide.call(
        'ritual_set_14FileInfoThread16showOnlyReadable', value,
    )

  @caseSensitive.SET
  def _setCaseSensitive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool FileInfoThread::caseSensitive'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('caseSensitive', value, bool)
    #  writes the data member bool FileInfoThread::caseSensitive
    self.uglySide.call('ritual_set_14FileInfoThread13caseSensitive', value)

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
    Qt's 'FileInfoThread::FileInfoThread(QObject *parent)': leans on
    'FileInfoThread::qt_metacall(QMetaObject::Call, int, void**)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'FileInfoThread.__init__' has no cute function yet. Qt's "
        "'FileInfoThread::FileInfoThread(QObject *parent)': leans on "
        "'FileInfoThread::qt_metacall(QMetaObject::Call, int, void**)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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

  def clear(self) -> None:
    """
    Calls Qt's 'void FileInfoThread::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/fileinfothread.html#clear
    """
    #  void FileInfoThread::clear()
    self.uglySide.call('ritual_ZN14FileInfoThread5clearEv')

  @overload(str)
  def removePath(self, path: str) -> None:
    """
    Calls Qt's 'void FileInfoThread::removePath(const QString &path)'.

    Qt's own words: https://doc.qt.io/qt-6/fileinfothread.html#removePath

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void FileInfoThread::removePath(const QString &path)
    self.uglySide.call(
        'ritual_ZN14FileInfoThread10removePathERK7QString', path,
    )

  @overload(str)
  def dirChanged(self, directoryPath: str) -> None:
    """
    Calls Qt's 'void FileInfoThread::dirChanged(const QString
    &directoryPath)'.

    Qt's own words: https://doc.qt.io/qt-6/fileinfothread.html#dirChanged

    Parameters
    ----------

    directoryPath : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void FileInfoThread::dirChanged(const QString &directoryPath)
    self.uglySide.call(
        'ritual_ZN14FileInfoThread10dirChangedERK7QString', directoryPath,
    )

  @overload(str)
  def updateFile(self, path: str) -> None:
    """
    Calls Qt's 'void FileInfoThread::updateFile(const QString &path)'.

    Qt's own words: https://doc.qt.io/qt-6/fileinfothread.html#updateFile

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void FileInfoThread::updateFile(const QString &path)
    self.uglySide.call(
        'ritual_ZN14FileInfoThread10updateFileERK7QString', path,
    )

  def run(self) -> None:
    """
    Calls Qt's 'void FileInfoThread::run()'.

    Qt's own words: https://doc.qt.io/qt-6/fileinfothread.html#run
    """
    #  void FileInfoThread::run()
    self.uglySide.call('ritual_ZN14FileInfoThread3runEv')

  @overload(QList[FileProperty], int, int)
  def findChangeRange(
      self,
      list: QList[FileProperty],
      fromIndex: int,
      toIndex: int,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'void FileInfoThread::findChangeRange(const
    QList<FileProperty> &list, int &fromIndex, int &toIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/fileinfothread.html#findChangeRange

    Parameters
    ----------

    list : QList[FileProperty]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    fromIndex : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    toIndex : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[int, int]
      What Qt left in 'fromIndex' and 'toIndex', in that order.
    """
    #  void FileInfoThread::findChangeRange(const QList<FileProperty> &list,
    #      int &fromIndex, int &toIndex)
    fromIndex = ctypes.c_int(fromIndex)
    toIndex = ctypes.c_int(toIndex)
    self.uglySide.call(
        'ritual_ZN14FileInfoThread15findChangeRangeERK5QListI12FileProperty'
        'ERiS5_',
        self._valueOf(list), ctypes.addressof(fromIndex),
        ctypes.addressof(toIndex),
    )
    return fromIndex.value, toIndex.value

  @staticmethod
  def directoryChanged(*__, **_) -> Never:
    """
    Qt's 'void FileInfoThread::directoryChanged(const QString &directory,
    const QList<FileProperty> &list) const': the compiler refuses its ritual
    as it would be written here: static_cast from 'const FileInfoThread *' to
    'QObject *', which are not related by inheritance, is not allowed.
    """
    raise NotImplementedError(
        "'FileInfoThread.directoryChanged' has no cute function yet. Qt's "
        "'void FileInfoThread::directoryChanged(const QString &directory, "
        "const QList<FileProperty> &list) const': the compiler refuses its "
        "ritual as it would be written here: static_cast from 'const "
        "FileInfoThread *' to 'QObject *', which are not related by "
        "inheritance, is not allowed.")

  @staticmethod
  def directoryUpdated(*__, **_) -> Never:
    """
    Qt's 'void FileInfoThread::directoryUpdated(const QString &directory,
    const QList<FileProperty> &list, int fromIndex, int toIndex) const': the
    compiler refuses its ritual as it would be written here: static_cast from
    'const FileInfoThread *' to 'QObject *', which are not related by
    inheritance, is not allowed.
    """
    raise NotImplementedError(
        "'FileInfoThread.directoryUpdated' has no cute function yet. Qt's "
        "'void FileInfoThread::directoryUpdated(const QString &directory, "
        "const QList<FileProperty> &list, int fromIndex, int toIndex) "
        "const': the compiler refuses its ritual as it would be written "
        "here: static_cast from 'const FileInfoThread *' to 'QObject *', "
        "which are not related by inheritance, is not allowed.")

  @staticmethod
  def getFileInfos(*__, **_) -> Never:
    """
    Qt's 'void FileInfoThread::getFileInfos(const QString &path)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: unknown type name 'lcFileInfoThread'; did you mean
    'FileInfoThread'?.
    """
    raise NotImplementedError(
        "'FileInfoThread.getFileInfos' has no cute function yet. Qt's 'void "
        "FileInfoThread::getFileInfos(const QString &path)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: unknown type name 'lcFileInfoThread'; did you "
        "mean 'FileInfoThread'?.")

  @staticmethod
  def initiateScan(*__, **_) -> Never:
    """
    Qt's 'void FileInfoThread::initiateScan()': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file:
    unknown type name 'lcFileInfoThread'; did you mean 'FileInfoThread'?.
    """
    raise NotImplementedError(
        "'FileInfoThread.initiateScan' has no cute function yet. Qt's 'void "
        "FileInfoThread::initiateScan()': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "unknown type name 'lcFileInfoThread'; did you mean "
        "'FileInfoThread'?.")

  @staticmethod
  def runOnce(*__, **_) -> Never:
    """
    Qt's 'void FileInfoThread::runOnce()': leans on
    'FileInfoThread::statusChanged(QQuickFolderListModel::Status) const',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'FileInfoThread.runOnce' has no cute function yet. Qt's 'void "
        "FileInfoThread::runOnce()': leans on "
        "'FileInfoThread::statusChanged(QQuickFolderListModel::Status) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def setCaseSensitive(*__, **_) -> Never:
    """
    Qt's 'void FileInfoThread::setCaseSensitive(bool on)': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: unknown type name 'lcFileInfoThread'; did you mean
    'FileInfoThread'?.
    """
    raise NotImplementedError(
        "'FileInfoThread.setCaseSensitive' has no cute function yet. Qt's "
        "'void FileInfoThread::setCaseSensitive(bool on)': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: unknown type name 'lcFileInfoThread'; did you mean "
        "'FileInfoThread'?.")

  @staticmethod
  def setNameFilters(*__, **_) -> Never:
    """
    Qt's 'void FileInfoThread::setNameFilters(const QStringList
    &nameFilters)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: unknown type name
    'lcFileInfoThread'; did you mean 'FileInfoThread'?.
    """
    raise NotImplementedError(
        "'FileInfoThread.setNameFilters' has no cute function yet. Qt's "
        "'void FileInfoThread::setNameFilters(const QStringList "
        "&nameFilters)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: unknown type "
        "name 'lcFileInfoThread'; did you mean 'FileInfoThread'?.")

  @staticmethod
  def setPath(*__, **_) -> Never:
    """
    Qt's 'void FileInfoThread::setPath(const QString &path)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: unknown type name 'lcFileInfoThread'; did you mean
    'FileInfoThread'?.
    """
    raise NotImplementedError(
        "'FileInfoThread.setPath' has no cute function yet. Qt's 'void "
        "FileInfoThread::setPath(const QString &path)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: unknown type name 'lcFileInfoThread'; did you mean "
        "'FileInfoThread'?.")

  @staticmethod
  def setRootPath(*__, **_) -> Never:
    """
    Qt's 'void FileInfoThread::setRootPath(const QString &path)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: unknown type name 'lcFileInfoThread'; did you mean
    'FileInfoThread'?.
    """
    raise NotImplementedError(
        "'FileInfoThread.setRootPath' has no cute function yet. Qt's 'void "
        "FileInfoThread::setRootPath(const QString &path)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: unknown type name 'lcFileInfoThread'; did you "
        "mean 'FileInfoThread'?.")

  @staticmethod
  def setShowDirs(*__, **_) -> Never:
    """
    Qt's 'void FileInfoThread::setShowDirs(bool showFolders)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: unknown type name 'lcFileInfoThread'; did you mean
    'FileInfoThread'?.
    """
    raise NotImplementedError(
        "'FileInfoThread.setShowDirs' has no cute function yet. Qt's 'void "
        "FileInfoThread::setShowDirs(bool showFolders)': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: unknown type name 'lcFileInfoThread'; did you mean "
        "'FileInfoThread'?.")

  @staticmethod
  def setShowDirsFirst(*__, **_) -> Never:
    """
    Qt's 'void FileInfoThread::setShowDirsFirst(bool show)': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: unknown type name 'lcFileInfoThread'; did you mean
    'FileInfoThread'?.
    """
    raise NotImplementedError(
        "'FileInfoThread.setShowDirsFirst' has no cute function yet. Qt's "
        "'void FileInfoThread::setShowDirsFirst(bool show)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: unknown type name 'lcFileInfoThread'; did you "
        "mean 'FileInfoThread'?.")

  @staticmethod
  def setShowDot(*__, **_) -> Never:
    """
    Qt's 'void FileInfoThread::setShowDot(bool on)': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    unknown type name 'lcFileInfoThread'; did you mean 'FileInfoThread'?.
    """
    raise NotImplementedError(
        "'FileInfoThread.setShowDot' has no cute function yet. Qt's 'void "
        "FileInfoThread::setShowDot(bool on)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: unknown type name 'lcFileInfoThread'; did you mean "
        "'FileInfoThread'?.")

  @staticmethod
  def setShowDotAndDotDot(*__, **_) -> Never:
    """
    Qt's 'void FileInfoThread::setShowDotAndDotDot(bool on)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: unknown type name 'lcFileInfoThread'; did you mean
    'FileInfoThread'?.
    """
    raise NotImplementedError(
        "'FileInfoThread.setShowDotAndDotDot' has no cute function yet. "
        "Qt's 'void FileInfoThread::setShowDotAndDotDot(bool on)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: unknown type name 'lcFileInfoThread'; "
        "did you mean 'FileInfoThread'?.")

  @staticmethod
  def setShowDotDot(*__, **_) -> Never:
    """
    Qt's 'void FileInfoThread::setShowDotDot(bool on)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: unknown type name 'lcFileInfoThread'; did you mean
    'FileInfoThread'?.
    """
    raise NotImplementedError(
        "'FileInfoThread.setShowDotDot' has no cute function yet. Qt's "
        "'void FileInfoThread::setShowDotDot(bool on)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: unknown type name 'lcFileInfoThread'; did you mean "
        "'FileInfoThread'?.")

  @staticmethod
  def setShowFiles(*__, **_) -> Never:
    """
    Qt's 'void FileInfoThread::setShowFiles(bool show)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: unknown type name 'lcFileInfoThread'; did you mean
    'FileInfoThread'?.
    """
    raise NotImplementedError(
        "'FileInfoThread.setShowFiles' has no cute function yet. Qt's 'void "
        "FileInfoThread::setShowFiles(bool show)': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: unknown type name 'lcFileInfoThread'; did you mean "
        "'FileInfoThread'?.")

  @staticmethod
  def setShowHidden(*__, **_) -> Never:
    """
    Qt's 'void FileInfoThread::setShowHidden(bool on)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: unknown type name 'lcFileInfoThread'; did you mean
    'FileInfoThread'?.
    """
    raise NotImplementedError(
        "'FileInfoThread.setShowHidden' has no cute function yet. Qt's "
        "'void FileInfoThread::setShowHidden(bool on)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: unknown type name 'lcFileInfoThread'; did you mean "
        "'FileInfoThread'?.")

  @staticmethod
  def setShowOnlyReadable(*__, **_) -> Never:
    """
    Qt's 'void FileInfoThread::setShowOnlyReadable(bool on)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: unknown type name 'lcFileInfoThread'; did you mean
    'FileInfoThread'?.
    """
    raise NotImplementedError(
        "'FileInfoThread.setShowOnlyReadable' has no cute function yet. "
        "Qt's 'void FileInfoThread::setShowOnlyReadable(bool on)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: unknown type name 'lcFileInfoThread'; "
        "did you mean 'FileInfoThread'?.")

  @staticmethod
  def setSortFlags(*__, **_) -> Never:
    """
    Qt's 'void FileInfoThread::setSortFlags(QDir::SortFlags flags)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: unknown type name 'lcFileInfoThread'; did you mean
    'FileInfoThread'?.
    """
    raise NotImplementedError(
        "'FileInfoThread.setSortFlags' has no cute function yet. Qt's 'void "
        "FileInfoThread::setSortFlags(QDir::SortFlags flags)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: unknown type name 'lcFileInfoThread'; did you "
        "mean 'FileInfoThread'?.")

  @staticmethod
  def sortFinished(*__, **_) -> Never:
    """
    Qt's 'void FileInfoThread::sortFinished(const QList<FileProperty> &list)
    const': the compiler refuses its ritual as it would be written here:
    static_cast from 'const FileInfoThread *' to 'QObject *', which are not
    related by inheritance, is not allowed.
    """
    raise NotImplementedError(
        "'FileInfoThread.sortFinished' has no cute function yet. Qt's 'void "
        "FileInfoThread::sortFinished(const QList<FileProperty> &list) "
        "const': the compiler refuses its ritual as it would be written "
        "here: static_cast from 'const FileInfoThread *' to 'QObject *', "
        "which are not related by inheritance, is not allowed.")

  @staticmethod
  def statusChanged(*__, **_) -> Never:
    """
    Qt's 'void FileInfoThread::statusChanged(QQuickFolderListModel::Status
    status) const': the compiler refuses its ritual as it would be written
    here: static_cast from 'const FileInfoThread *' to 'QObject *', which are
    not related by inheritance, is not allowed.
    """
    raise NotImplementedError(
        "'FileInfoThread.statusChanged' has no cute function yet. Qt's "
        "'void FileInfoThread::statusChanged(QQuickFolderListModel::Status "
        "status) const': the compiler refuses its ritual as it would be "
        "written here: static_cast from 'const FileInfoThread *' to "
        "'QObject *', which are not related by inheritance, is not allowed.")
