"""
QFileInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qfileinfo.h, Qt 6.12.0. Changes made here are lost, save
#  'permissions', 'fileTime', written by hand on 2026-12-17, and '__init__',
#  'setFile', 'filesystemFilePath', 'filesystemAbsoluteFilePath',
#  'filesystemCanonicalFilePath', 'filesystemPath', 'filesystemAbsolutePath',
#  'filesystemCanonicalPath', 'filesystemSymLinkTarget',
#  'filesystemReadSymLink', 'filesystemJunctionTarget', written by hand on
#  2026-12-17, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
import os
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QFileDevice, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from pathlib import Path
  from typing import Optional, Union

  from . import QDateTime, QDir, QTimeZone
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDir = WAIT['QDir']
  QTimeZone = WAIT['QTimeZone']


class QFileInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFileInfo: a plain Python object standing in front of
  one C++ QFileInfo.

  C++ hands a QFileInfo around as a copy, so every C++ QFileInfo behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QFileInfo that has a ritual and that Python can call
  so far, 65 names in all: 'swap', 'setFile', 'exists', 'refresh',
  'filePath', 'absoluteFilePath', 'canonicalFilePath', 'filesystemFilePath',
  'filesystemAbsoluteFilePath', 'filesystemCanonicalFilePath', 'fileName',
  'baseName', 'completeBaseName', 'suffix', 'bundleName', 'completeSuffix',
  'path', 'absolutePath', 'canonicalPath', 'filesystemPath',
  'filesystemAbsolutePath', 'filesystemCanonicalPath', 'dir', 'absoluteDir',
  'isReadable', 'isWritable', 'isExecutable', 'isHidden', 'isNativePath',
  'isRelative', 'isAbsolute', 'makeAbsolute', 'isFile', 'isDir', 'isSymLink',
  'isSymbolicLink', 'isOther', 'isShortcut', 'isAlias', 'isJunction',
  'isRoot', 'isBundle', 'symLinkTarget', 'readSymLink', 'junctionTarget',
  'filesystemSymLinkTarget', 'filesystemReadSymLink',
  'filesystemJunctionTarget', 'owner', 'ownerId', 'group', 'groupId',
  'permission', 'permissions', 'size', 'birthTime', 'metadataChangeTime',
  'lastModified', 'lastRead', 'fileTime', 'caching', 'setCaching', 'stat',
  '__eq__', '__ne__'. It can be made from Python, in 5 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFileInfo::QFileInfo(QFileInfo &&other)': takes a type Python has
    no way to hand over yet.
  - Qt's 'QFileInfo::~QFileInfo()': the destructor: Python removes its C++
    QFileInfo by it, and has no other use for it.
  - Qt's 'QFileInfo &QFileInfo::operator=(const QFileInfo &fileinfo)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QFileInfo &QFileInfo::operator=(QFileInfo &&other)': assignment:
    Python binds a name and has no operator for it.

  What has no ritual
  ------------------

  6 of the 88 functions Qt declares: 3 not a gap; 3 a template.

  What to expect
  --------------

  - The C++ QFileInfo is created by 'QFileInfo(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QFileInfo back gives a copy the ritual made for
    Python, in a new cute QFileInfo.
  - Qt's QFileInfo has static functions beside functions of the object at
    'exists'. Through an object, as in C++, a call only a static function
    takes is handed to it, through the class.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFileInfo'

  #  Qt's '~QFileInfo()'. Naming it makes this a value class: Python owns
  #  every C++ QFileInfo behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QFileInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def exists(self) -> bool:
    """
    Calls Qt's 'bool QFileInfo::exists() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#exists
    """
    #  bool QFileInfo::exists() const
    return self.uglySide.call('ritual_ZNK9QFileInfo6existsEv')

  @staticmethod
  @overload(str)
  def exists(file: str) -> bool:
    """
    Calls Qt's 'bool QFileInfo::exists(const QString &file)'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#exists

    Parameters
    ----------

    file : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QFileInfo::exists(const QString &file)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QFileInfo6existsERK7QString', file,
    )

  @overload(str)
  def exists(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QFileInfo.exists(...)', which calls
    Qt's 'static bool QFileInfo::exists(const QString &file)'.
    """
    return QFileInfo.exists(*args, **kwargs)

  def filePath(self) -> str:
    """
    Calls Qt's 'QString QFileInfo::filePath() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#filePath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileInfo::filePath() const
    return self.uglySide.call('ritual_ZNK9QFileInfo8filePathEv')

  def absoluteFilePath(self) -> str:
    """
    Calls Qt's 'QString QFileInfo::absoluteFilePath() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#absoluteFilePath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileInfo::absoluteFilePath() const
    return self.uglySide.call('ritual_ZNK9QFileInfo16absoluteFilePathEv')

  def canonicalFilePath(self) -> str:
    """
    Calls Qt's 'QString QFileInfo::canonicalFilePath() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#canonicalFilePath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileInfo::canonicalFilePath() const
    return self.uglySide.call('ritual_ZNK9QFileInfo17canonicalFilePathEv')

  def filesystemFilePath(self) -> Optional[Path]:
    """
    Calls Qt's 'std::filesystem::path QFileInfo::filesystemFilePath() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#filesystemFilePath

    Returns
    -------

    Optional[Path]
      The path Qt gave back. None where it is empty: 'Path()' is the folder
      a program runs in.
    """
    #  std::filesystem::path QFileInfo::filesystemFilePath() const
    return self._pathOf(self.uglySide.call(
        'ritual_ZNK9QFileInfo18filesystemFilePathB5cxx11Ev',
    ))

  def filesystemAbsoluteFilePath(self) -> Optional[Path]:
    """
    Calls Qt's 'std::filesystem::path QFileInfo::filesystemAbsoluteFilePath()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfo.html#filesystemAbsoluteFilePath

    Returns
    -------

    Optional[Path]
      The path Qt gave back. None where it is empty: 'Path()' is the folder
      a program runs in.
    """
    #  std::filesystem::path QFileInfo::filesystemAbsoluteFilePath() const
    return self._pathOf(self.uglySide.call(
        'ritual_ZNK9QFileInfo26filesystemAbsoluteFilePathB5cxx11Ev',
    ))

  def filesystemCanonicalFilePath(self) -> Optional[Path]:
    """
    Calls Qt's 'std::filesystem::path
    QFileInfo::filesystemCanonicalFilePath() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfo.html#filesystemCanonicalFilePath

    Returns
    -------

    Optional[Path]
      The path Qt gave back. None where it is empty: 'Path()' is the folder
      a program runs in.
    """
    #  std::filesystem::path QFileInfo::filesystemCanonicalFilePath() const
    return self._pathOf(self.uglySide.call(
        'ritual_ZNK9QFileInfo27filesystemCanonicalFilePathB5cxx11Ev',
    ))

  def fileName(self) -> str:
    """
    Calls Qt's 'QString QFileInfo::fileName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#fileName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileInfo::fileName() const
    return self.uglySide.call('ritual_ZNK9QFileInfo8fileNameEv')

  def baseName(self) -> str:
    """
    Calls Qt's 'QString QFileInfo::baseName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#baseName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileInfo::baseName() const
    return self.uglySide.call('ritual_ZNK9QFileInfo8baseNameEv')

  def completeBaseName(self) -> str:
    """
    Calls Qt's 'QString QFileInfo::completeBaseName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#completeBaseName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileInfo::completeBaseName() const
    return self.uglySide.call('ritual_ZNK9QFileInfo16completeBaseNameEv')

  def suffix(self) -> str:
    """
    Calls Qt's 'QString QFileInfo::suffix() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#suffix

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileInfo::suffix() const
    return self.uglySide.call('ritual_ZNK9QFileInfo6suffixEv')

  def bundleName(self) -> str:
    """
    Calls Qt's 'QString QFileInfo::bundleName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#bundleName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileInfo::bundleName() const
    return self.uglySide.call('ritual_ZNK9QFileInfo10bundleNameEv')

  def completeSuffix(self) -> str:
    """
    Calls Qt's 'QString QFileInfo::completeSuffix() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#completeSuffix

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileInfo::completeSuffix() const
    return self.uglySide.call('ritual_ZNK9QFileInfo14completeSuffixEv')

  def path(self) -> str:
    """
    Calls Qt's 'QString QFileInfo::path() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#path

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileInfo::path() const
    return self.uglySide.call('ritual_ZNK9QFileInfo4pathEv')

  def absolutePath(self) -> str:
    """
    Calls Qt's 'QString QFileInfo::absolutePath() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#absolutePath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileInfo::absolutePath() const
    return self.uglySide.call('ritual_ZNK9QFileInfo12absolutePathEv')

  def canonicalPath(self) -> str:
    """
    Calls Qt's 'QString QFileInfo::canonicalPath() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#canonicalPath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileInfo::canonicalPath() const
    return self.uglySide.call('ritual_ZNK9QFileInfo13canonicalPathEv')

  def filesystemPath(self) -> Optional[Path]:
    """
    Calls Qt's 'std::filesystem::path QFileInfo::filesystemPath() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#filesystemPath

    Returns
    -------

    Optional[Path]
      The path Qt gave back. None where it is empty: 'Path()' is the folder
      a program runs in.
    """
    #  std::filesystem::path QFileInfo::filesystemPath() const
    return self._pathOf(self.uglySide.call(
        'ritual_ZNK9QFileInfo14filesystemPathB5cxx11Ev',
    ))

  def filesystemAbsolutePath(self) -> Optional[Path]:
    """
    Calls Qt's 'std::filesystem::path QFileInfo::filesystemAbsolutePath()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfo.html#filesystemAbsolutePath

    Returns
    -------

    Optional[Path]
      The path Qt gave back. None where it is empty: 'Path()' is the folder
      a program runs in.
    """
    #  std::filesystem::path QFileInfo::filesystemAbsolutePath() const
    return self._pathOf(self.uglySide.call(
        'ritual_ZNK9QFileInfo22filesystemAbsolutePathB5cxx11Ev',
    ))

  def filesystemCanonicalPath(self) -> Optional[Path]:
    """
    Calls Qt's 'std::filesystem::path QFileInfo::filesystemCanonicalPath()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfo.html#filesystemCanonicalPath

    Returns
    -------

    Optional[Path]
      The path Qt gave back. None where it is empty: 'Path()' is the folder
      a program runs in.
    """
    #  std::filesystem::path QFileInfo::filesystemCanonicalPath() const
    return self._pathOf(self.uglySide.call(
        'ritual_ZNK9QFileInfo23filesystemCanonicalPathB5cxx11Ev',
    ))

  def dir(self) -> QDir:
    """
    Calls Qt's 'QDir QFileInfo::dir() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#dir

    Returns
    -------

    QDir
      A new cute QDir around the copy Qt gave back. Python owns it.
    """
    #  QDir QFileInfo::dir() const
    address = self.uglySide.call('ritual_ZNK9QFileInfo3dirEv')
    from . import QDir
    return QDir._cuteOwning(address)

  def absoluteDir(self) -> QDir:
    """
    Calls Qt's 'QDir QFileInfo::absoluteDir() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#absoluteDir

    Returns
    -------

    QDir
      A new cute QDir around the copy Qt gave back. Python owns it.
    """
    #  QDir QFileInfo::absoluteDir() const
    address = self.uglySide.call('ritual_ZNK9QFileInfo11absoluteDirEv')
    from . import QDir
    return QDir._cuteOwning(address)

  def isReadable(self) -> bool:
    """
    Calls Qt's 'bool QFileInfo::isReadable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#isReadable
    """
    #  bool QFileInfo::isReadable() const
    return self.uglySide.call('ritual_ZNK9QFileInfo10isReadableEv')

  def isWritable(self) -> bool:
    """
    Calls Qt's 'bool QFileInfo::isWritable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#isWritable
    """
    #  bool QFileInfo::isWritable() const
    return self.uglySide.call('ritual_ZNK9QFileInfo10isWritableEv')

  def isExecutable(self) -> bool:
    """
    Calls Qt's 'bool QFileInfo::isExecutable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#isExecutable
    """
    #  bool QFileInfo::isExecutable() const
    return self.uglySide.call('ritual_ZNK9QFileInfo12isExecutableEv')

  def isHidden(self) -> bool:
    """
    Calls Qt's 'bool QFileInfo::isHidden() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#isHidden
    """
    #  bool QFileInfo::isHidden() const
    return self.uglySide.call('ritual_ZNK9QFileInfo8isHiddenEv')

  def isNativePath(self) -> bool:
    """
    Calls Qt's 'bool QFileInfo::isNativePath() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#isNativePath
    """
    #  bool QFileInfo::isNativePath() const
    return self.uglySide.call('ritual_ZNK9QFileInfo12isNativePathEv')

  def isRelative(self) -> bool:
    """
    Calls Qt's 'bool QFileInfo::isRelative() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#isRelative
    """
    #  bool QFileInfo::isRelative() const
    return self.uglySide.call('ritual_ZNK9QFileInfo10isRelativeEv')

  def isAbsolute(self) -> bool:
    """
    Calls Qt's 'bool QFileInfo::isAbsolute() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#isAbsolute
    """
    #  bool QFileInfo::isAbsolute() const
    return self.uglySide.call('ritual_ZNK9QFileInfo10isAbsoluteEv')

  def isFile(self) -> bool:
    """
    Calls Qt's 'bool QFileInfo::isFile() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#isFile
    """
    #  bool QFileInfo::isFile() const
    return self.uglySide.call('ritual_ZNK9QFileInfo6isFileEv')

  def isDir(self) -> bool:
    """
    Calls Qt's 'bool QFileInfo::isDir() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#isDir
    """
    #  bool QFileInfo::isDir() const
    return self.uglySide.call('ritual_ZNK9QFileInfo5isDirEv')

  def isSymLink(self) -> bool:
    """
    Calls Qt's 'bool QFileInfo::isSymLink() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#isSymLink
    """
    #  bool QFileInfo::isSymLink() const
    return self.uglySide.call('ritual_ZNK9QFileInfo9isSymLinkEv')

  def isSymbolicLink(self) -> bool:
    """
    Calls Qt's 'bool QFileInfo::isSymbolicLink() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#isSymbolicLink
    """
    #  bool QFileInfo::isSymbolicLink() const
    return self.uglySide.call('ritual_ZNK9QFileInfo14isSymbolicLinkEv')

  def isOther(self) -> bool:
    """
    Calls Qt's 'bool QFileInfo::isOther() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#isOther
    """
    #  bool QFileInfo::isOther() const
    return self.uglySide.call('ritual_ZNK9QFileInfo7isOtherEv')

  def isShortcut(self) -> bool:
    """
    Calls Qt's 'bool QFileInfo::isShortcut() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#isShortcut
    """
    #  bool QFileInfo::isShortcut() const
    return self.uglySide.call('ritual_ZNK9QFileInfo10isShortcutEv')

  def isAlias(self) -> bool:
    """
    Calls Qt's 'bool QFileInfo::isAlias() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#isAlias
    """
    #  bool QFileInfo::isAlias() const
    return self.uglySide.call('ritual_ZNK9QFileInfo7isAliasEv')

  def isJunction(self) -> bool:
    """
    Calls Qt's 'bool QFileInfo::isJunction() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#isJunction
    """
    #  bool QFileInfo::isJunction() const
    return self.uglySide.call('ritual_ZNK9QFileInfo10isJunctionEv')

  def isRoot(self) -> bool:
    """
    Calls Qt's 'bool QFileInfo::isRoot() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#isRoot
    """
    #  bool QFileInfo::isRoot() const
    return self.uglySide.call('ritual_ZNK9QFileInfo6isRootEv')

  def isBundle(self) -> bool:
    """
    Calls Qt's 'bool QFileInfo::isBundle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#isBundle
    """
    #  bool QFileInfo::isBundle() const
    return self.uglySide.call('ritual_ZNK9QFileInfo8isBundleEv')

  def symLinkTarget(self) -> str:
    """
    Calls Qt's 'QString QFileInfo::symLinkTarget() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#symLinkTarget

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileInfo::symLinkTarget() const
    return self.uglySide.call('ritual_ZNK9QFileInfo13symLinkTargetEv')

  def readSymLink(self) -> str:
    """
    Calls Qt's 'QString QFileInfo::readSymLink() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#readSymLink

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileInfo::readSymLink() const
    return self.uglySide.call('ritual_ZNK9QFileInfo11readSymLinkEv')

  def junctionTarget(self) -> str:
    """
    Calls Qt's 'QString QFileInfo::junctionTarget() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#junctionTarget

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileInfo::junctionTarget() const
    return self.uglySide.call('ritual_ZNK9QFileInfo14junctionTargetEv')

  def filesystemSymLinkTarget(self) -> Optional[Path]:
    """
    Calls Qt's 'std::filesystem::path QFileInfo::filesystemSymLinkTarget()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfo.html#filesystemSymLinkTarget

    Returns
    -------

    Optional[Path]
      The path Qt gave back. None where it is empty: 'Path()' is the folder
      a program runs in.
    """
    #  std::filesystem::path QFileInfo::filesystemSymLinkTarget() const
    return self._pathOf(self.uglySide.call(
        'ritual_ZNK9QFileInfo23filesystemSymLinkTargetB5cxx11Ev',
    ))

  def filesystemReadSymLink(self) -> Optional[Path]:
    """
    Calls Qt's 'std::filesystem::path QFileInfo::filesystemReadSymLink()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfo.html#filesystemReadSymLink

    Returns
    -------

    Optional[Path]
      The path Qt gave back. None where it is empty: 'Path()' is the folder
      a program runs in.
    """
    #  std::filesystem::path QFileInfo::filesystemReadSymLink() const
    return self._pathOf(self.uglySide.call(
        'ritual_ZNK9QFileInfo21filesystemReadSymLinkB5cxx11Ev',
    ))

  def filesystemJunctionTarget(self) -> Optional[Path]:
    """
    Calls Qt's 'std::filesystem::path QFileInfo::filesystemJunctionTarget()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfo.html#filesystemJunctionTarget

    Returns
    -------

    Optional[Path]
      The path Qt gave back. None where it is empty: 'Path()' is the folder
      a program runs in.
    """
    #  std::filesystem::path QFileInfo::filesystemJunctionTarget() const
    return self._pathOf(self.uglySide.call(
        'ritual_ZNK9QFileInfo24filesystemJunctionTargetB5cxx11Ev',
    ))

  def owner(self) -> str:
    """
    Calls Qt's 'QString QFileInfo::owner() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#owner

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileInfo::owner() const
    return self.uglySide.call('ritual_ZNK9QFileInfo5ownerEv')

  def ownerId(self) -> int:
    """
    Calls Qt's 'uint QFileInfo::ownerId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#ownerId
    """
    #  uint QFileInfo::ownerId() const
    return self.uglySide.call('ritual_ZNK9QFileInfo7ownerIdEv')

  def group(self) -> str:
    """
    Calls Qt's 'QString QFileInfo::group() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#group

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileInfo::group() const
    return self.uglySide.call('ritual_ZNK9QFileInfo5groupEv')

  def groupId(self) -> int:
    """
    Calls Qt's 'uint QFileInfo::groupId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#groupId
    """
    #  uint QFileInfo::groupId() const
    return self.uglySide.call('ritual_ZNK9QFileInfo7groupIdEv')

  @overload(QFileDevice.Permissions)
  def permission(self, permissions: QFileDevice.Permissions) -> bool:
    """
    Calls Qt's 'bool QFileInfo::permission(QFile::Permissions permissions)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#permission

    Parameters
    ----------

    permissions : QFileDevice.Permissions
      Passed on as its number.
    """
    #  bool QFileInfo::permission(QFile::Permissions permissions) const
    return self.uglySide.call(
        'ritual_ZNK9QFileInfo10permissionE6QFlagsIN11QFileDevice10Permissio'
        'nEE',
        permissions.value,
    )

  def permissions(self) -> QFileDevice.Permissions:
    """
    Calls Qt's 'QFile::Permissions QFileInfo::permissions() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#permissions

    Returns
    -------

    QFileDevice.Permissions
      The value standing for the combination Qt gave back.
    """
    #  QFile::Permissions QFileInfo::permissions() const
    address = self.uglySide.call('ritual_ZNK9QFileInfo11permissionsEv')
    return QFileDevice.Permissions(self._takeNumber(
        address, ctypes.c_int, 'QtCore',
        'ritual_drop_QFileInfo__QFile_Permissions',
    ))

  def size(self) -> int:
    """
    Calls Qt's 'qint64 QFileInfo::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#size
    """
    #  qint64 QFileInfo::size() const
    return self.uglySide.call('ritual_ZNK9QFileInfo4sizeEv')

  @overload()
  def birthTime(self) -> QDateTime:
    """
    Calls Qt's 'QDateTime QFileInfo::birthTime() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#birthTime

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QFileInfo::birthTime() const
    address = self.uglySide.call('ritual_ZNK9QFileInfo9birthTimeEv')
    from . import QDateTime
    return QDateTime._cuteOwning(address)

  @overload(QTimeZone)
  def birthTime(self, tz: QTimeZone) -> QDateTime:
    """
    Calls Qt's 'QDateTime QFileInfo::birthTime(const QTimeZone &tz) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#birthTime

    Parameters
    ----------

    tz : QTimeZone
      Passed on as a value: Qt reads the C++ QTimeZone, which stays Python's
      own.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QFileInfo::birthTime(const QTimeZone &tz) const
    address = self.uglySide.call(
        'ritual_ZNK9QFileInfo9birthTimeERK9QTimeZone', self._valueOf(tz),
    )
    from . import QDateTime
    return QDateTime._cuteOwning(address)

  @overload()
  def metadataChangeTime(self) -> QDateTime:
    """
    Calls Qt's 'QDateTime QFileInfo::metadataChangeTime() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#metadataChangeTime

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QFileInfo::metadataChangeTime() const
    address = self.uglySide.call(
        'ritual_ZNK9QFileInfo18metadataChangeTimeEv',
    )
    from . import QDateTime
    return QDateTime._cuteOwning(address)

  @overload(QTimeZone)
  def metadataChangeTime(self, tz: QTimeZone) -> QDateTime:
    """
    Calls Qt's 'QDateTime QFileInfo::metadataChangeTime(const QTimeZone &tz)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#metadataChangeTime

    Parameters
    ----------

    tz : QTimeZone
      Passed on as a value: Qt reads the C++ QTimeZone, which stays Python's
      own.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QFileInfo::metadataChangeTime(const QTimeZone &tz) const
    address = self.uglySide.call(
        'ritual_ZNK9QFileInfo18metadataChangeTimeERK9QTimeZone',
        self._valueOf(tz),
    )
    from . import QDateTime
    return QDateTime._cuteOwning(address)

  @overload()
  def lastModified(self) -> QDateTime:
    """
    Calls Qt's 'QDateTime QFileInfo::lastModified() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#lastModified

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QFileInfo::lastModified() const
    address = self.uglySide.call('ritual_ZNK9QFileInfo12lastModifiedEv')
    from . import QDateTime
    return QDateTime._cuteOwning(address)

  @overload(QTimeZone)
  def lastModified(self, tz: QTimeZone) -> QDateTime:
    """
    Calls Qt's 'QDateTime QFileInfo::lastModified(const QTimeZone &tz)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#lastModified

    Parameters
    ----------

    tz : QTimeZone
      Passed on as a value: Qt reads the C++ QTimeZone, which stays Python's
      own.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QFileInfo::lastModified(const QTimeZone &tz) const
    address = self.uglySide.call(
        'ritual_ZNK9QFileInfo12lastModifiedERK9QTimeZone', self._valueOf(tz),
    )
    from . import QDateTime
    return QDateTime._cuteOwning(address)

  @overload()
  def lastRead(self) -> QDateTime:
    """
    Calls Qt's 'QDateTime QFileInfo::lastRead() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#lastRead

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QFileInfo::lastRead() const
    address = self.uglySide.call('ritual_ZNK9QFileInfo8lastReadEv')
    from . import QDateTime
    return QDateTime._cuteOwning(address)

  @overload(QTimeZone)
  def lastRead(self, tz: QTimeZone) -> QDateTime:
    """
    Calls Qt's 'QDateTime QFileInfo::lastRead(const QTimeZone &tz) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#lastRead

    Parameters
    ----------

    tz : QTimeZone
      Passed on as a value: Qt reads the C++ QTimeZone, which stays Python's
      own.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QFileInfo::lastRead(const QTimeZone &tz) const
    address = self.uglySide.call(
        'ritual_ZNK9QFileInfo8lastReadERK9QTimeZone', self._valueOf(tz),
    )
    from . import QDateTime
    return QDateTime._cuteOwning(address)

  @overload(QFileDevice.FileTime)
  def fileTime(self, time: QFileDevice.FileTime) -> QDateTime:
    """
    Calls Qt's 'QDateTime QFileInfo::fileTime(QFile::FileTime time) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#fileTime

    Parameters
    ----------

    time : QFileDevice.FileTime
      Passed on as its number.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QFileInfo::fileTime(QFile::FileTime time) const
    held = self._memoryOf([time.value], ctypes.c_int)
    address = self.uglySide.call(
        'ritual_ZNK9QFileInfo8fileTimeEN11QFileDevice8FileTimeE', held[0],
    )
    from . import QDateTime
    return QDateTime._cuteOwning(address)

  @overload(QFileDevice.FileTime, QTimeZone)
  def fileTime(self, time: QFileDevice.FileTime, tz: QTimeZone) -> QDateTime:
    """
    Calls Qt's 'QDateTime QFileInfo::fileTime(QFile::FileTime time, const
    QTimeZone &tz) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#fileTime

    Parameters
    ----------

    time : QFileDevice.FileTime
      Passed on as its number.

    tz : QTimeZone
      Passed on as a value: Qt reads the C++ QTimeZone, which stays Python's
      own.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QFileInfo::fileTime(QFile::FileTime time, const QTimeZone
    #      &tz) const
    held = self._memoryOf([time.value], ctypes.c_int)
    address = self.uglySide.call(
        'ritual_ZNK9QFileInfo8fileTimeEN11QFileDevice8FileTimeERK9QTimeZone',
        held[0], self._valueOf(tz),
    )
    from . import QDateTime
    return QDateTime._cuteOwning(address)

  def caching(self) -> bool:
    """
    Calls Qt's 'bool QFileInfo::caching() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#caching
    """
    #  bool QFileInfo::caching() const
    return self.uglySide.call('ritual_ZNK9QFileInfo7cachingEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  @overload(os.PathLike)
  def setFile(self, file: Union[str, os.PathLike]) -> None:
    """
    Calls Qt's 'void QFileInfo::setFile(const QString &file)'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#setFile

    Parameters
    ----------

    file : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.
    """
    #  void QFileInfo::setFile(const QString &file)
    file = os.fsdecode(file)
    self.uglySide.call('ritual_ZN9QFileInfo7setFileERK7QString', file)

  @overload(QFileDevice)
  def setFile(self, file: QFileDevice) -> None:
    """
    Calls Qt's 'void QFileInfo::setFile(const QFileDevice &file)'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#setFile

    Parameters
    ----------

    file : QFileDevice
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QFileInfo::setFile(const QFileDevice &file)
    self.uglySide.call(
        'ritual_ZN9QFileInfo7setFileERK11QFileDevice', self._addressOf(file),
    )

  @overload(QDir, str)
  @overload(QDir, os.PathLike)
  def setFile(self, dir: QDir, file: Union[str, os.PathLike]) -> None:
    """
    Calls Qt's 'void QFileInfo::setFile(const QDir &dir, const QString
    &file)'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#setFile

    Parameters
    ----------

    dir : QDir
      Passed on as a value: Qt reads the C++ QDir, which stays Python's own.

    file : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.
    """
    #  void QFileInfo::setFile(const QDir &dir, const QString &file)
    file = os.fsdecode(file)
    self.uglySide.call(
        'ritual_ZN9QFileInfo7setFileERK4QDirRK7QString',
        self._valueOf(dir), file,
    )

  @overload(bool)
  def setCaching(self, on: bool) -> None:
    """
    Calls Qt's 'void QFileInfo::setCaching(bool on)'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#setCaching

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QFileInfo::setCaching(bool on)
    self.uglySide.call('ritual_ZN9QFileInfo10setCachingEb', on)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QFileInfo:
    """
    Gives a new QFileInfo made by Qt's copy constructor: a C++ QFileInfo of
    its own, which Python owns, holding what this one holds.
    """
    return QFileInfo(self)

  def __deepcopy__(self, memo: dict) -> QFileInfo:
    """As '__copy__': C++ copies a QFileInfo whole."""
    return QFileInfo(self)

  @overload(THIS)
  def __eq__(self, rhs: QFileInfo) -> bool:
    """
    Calls Qt's 'bool operator==(const QFileInfo &lhs, const QFileInfo &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#operator==

    Parameters
    ----------

    rhs : QFileInfo
      Passed on as a value: Qt reads the C++ QFileInfo, which stays Python's
      own.
    """
    #  bool operator==(const QFileInfo &lhs, const QFileInfo &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK9QFileInfoS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QFileInfo) -> bool:
    """
    Calls Qt's 'bool operator!=(const QFileInfo &lhs, const QFileInfo &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#operator!=

    Parameters
    ----------

    rhs : QFileInfo
      Passed on as a value: Qt reads the C++ QFileInfo, which stays Python's
      own.
    """
    #  bool operator!=(const QFileInfo &lhs, const QFileInfo &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK9QFileInfoS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QFileInfo::QFileInfo()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#QFileInfo
    """
    #  QFileInfo::QFileInfo()
    self._noteCreation(QFileInfo, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QFileInfoC1Ev',
    ))

  @overload(str)
  @overload(os.PathLike)
  def __init__(self, file: Union[str, os.PathLike]) -> None:
    """
    Notes what was given, for Qt's 'QFileInfo::QFileInfo(const QString
    &file)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#QFileInfo

    Parameters
    ----------

    file : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.
    """
    #  QFileInfo::QFileInfo(const QString &file)
    file = os.fsdecode(file)
    self._noteCreation(QFileInfo, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QFileInfoC1ERK7QString', file,
    ))

  @overload(QFileDevice)
  def __init__(self, file: QFileDevice) -> None:
    """
    Calls Qt's 'QFileInfo::QFileInfo(const QFileDevice &file)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#QFileInfo

    Parameters
    ----------

    file : QFileDevice
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object. Qt reads it in the
      constructor alone: it is not kept.
    """
    #  QFileInfo::QFileInfo(const QFileDevice &file)
    self._noteCreation(QFileInfo, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QFileInfoC1ERK11QFileDevice',
        self._lentAddressOf(file),
    ))
    self._getUglySide()

  @overload(QDir, str)
  @overload(QDir, os.PathLike)
  def __init__(self, dir: QDir, file: Union[str, os.PathLike]) -> None:
    """
    Calls Qt's 'QFileInfo::QFileInfo(const QDir &dir, const QString &file)'
    at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#QFileInfo

    Parameters
    ----------

    dir : QDir
      Passed on as a value: Qt reads the C++ QDir, which stays Python's own.

    file : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.
    """
    #  QFileInfo::QFileInfo(const QDir &dir, const QString &file)
    file = os.fsdecode(file)
    self._noteCreation(QFileInfo, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QFileInfoC1ERK4QDirRK7QString',
        self._valueOf(dir), file,
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, fileinfo: QFileInfo) -> None:
    """
    Calls Qt's 'QFileInfo::QFileInfo(const QFileInfo &fileinfo)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#QFileInfo

    Parameters
    ----------

    fileinfo : QFileInfo
      Passed on as a value: Qt reads the C++ QFileInfo, which stays Python's
      own.
    """
    #  QFileInfo::QFileInfo(const QFileInfo &fileinfo)
    self._noteCreation(QFileInfo, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QFileInfoC1ERKS_', self._valueOf(fileinfo),
    ))
    self._getUglySide()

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

  @overload(THIS)
  def swap(self, other: QFileInfo) -> None:
    """
    Calls Qt's 'void QFileInfo::swap(QFileInfo &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#swap

    Parameters
    ----------

    other : QFileInfo
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QFileInfo::swap(QFileInfo &other)
    self.uglySide.call(
        'ritual_ZN9QFileInfo4swapERS_', self._addressOf(other),
    )

  def refresh(self) -> None:
    """
    Calls Qt's 'void QFileInfo::refresh()'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#refresh
    """
    #  void QFileInfo::refresh()
    self.uglySide.call('ritual_ZN9QFileInfo7refreshEv')

  def makeAbsolute(self) -> bool:
    """
    Calls Qt's 'bool QFileInfo::makeAbsolute()'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#makeAbsolute
    """
    #  bool QFileInfo::makeAbsolute()
    return self.uglySide.call('ritual_ZN9QFileInfo12makeAbsoluteEv')

  def stat(self) -> None:
    """
    Calls Qt's 'void QFileInfo::stat()'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfo.html#stat
    """
    #  void QFileInfo::stat()
    self.uglySide.call('ritual_ZN9QFileInfo4statEv')


#  Qt's 'QList<QFileInfo>': the list of QFileInfo, which 'QList[QFileInfo]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QFileInfo. Qt has a name of its own for it.
QFileInfoList = QList.createSpecialization(
    QFileInfo, 'value',
    name='QFileInfoList',
    make='ritual_list_make_QFileInfo',
    add='ritual_list_add_QFileInfo',
    size='ritual_list_size_QFileInfo',
    at='ritual_list_at_QFileInfo',
    drop='ritual_list_drop_QFileInfo',
)
