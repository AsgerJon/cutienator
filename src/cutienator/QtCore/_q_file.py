"""
QFile binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtCore/qfile.h,
#  Qt 6.12.0. Changes made here are lost, save 'copy', written by hand on
#  2026-12-17, and '__init__', 'setFileName', 'exists', 'remove',
#  'moveToTrash', 'rename', 'link', 'permissions', 'setPermissions',
#  'filesystemFileName', 'filesystemSymLinkTarget', written by hand on
#  2026-12-17, and 'remove', 'moveToTrash', 'rename', written by hand on
#  2026-12-23, and 'open' of a 'FILE', written by hand on 2026-12-26, and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
import os
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QFileDevice, QIODeviceBase, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from pathlib import Path
  from typing import Optional, Union

  from . import QByteArray, QMetaObject, QString
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QString = WAIT['QString']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFile(QFileDevice):
  """
  The cute side of Qt's QFile: a plain Python object standing in front of one
  C++ QFile.

  It is built on the cute 'QFileDevice', as Qt's QFile is built on Qt's
  QFileDevice, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QFile that has a ritual and that Python can call so
  far, 21 names in all: 'metaObject', 'tr', 'fileName', 'filesystemFileName',
  'setFileName', 'encodeName', 'decodeName', 'exists', 'symLinkTarget',
  'filesystemSymLinkTarget', 'remove', 'supportsMoveToTrash', 'moveToTrash',
  'rename', 'link', 'copy', 'open', 'size', 'resize', 'permissions',
  'setPermissions'. It can be made from Python, in 4 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QFile::qt_metacast(const char *a0)': one of Qt's own inner
    workings.
  - Qt's 'int QFile::qt_metacall(QMetaObject::Call a0, int a1, void **a2)':
    one of Qt's own inner workings.
  - Qt's 'QFile::~QFile()': the destructor: Python never removes a C++ QFile.

  What has no ritual
  ------------------

  22 of the 64 functions Qt declares: 15 a template; 5 not a gap; 2
  forbidden.

  What to expect
  --------------

  - The C++ QFile is created by 'QFile(...)' at once, as Qt watches it from
    then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QFile.
  - Qt tells when it has removed the C++ QFile. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Qt's QFile has static functions beside functions of the object at
    'exists', 'symLinkTarget', 'remove', 'moveToTrash', 'rename', 'link',
    'copy', 'resize', 'permissions', 'setPermissions'. Through an object, as
    in C++, a call only a static function takes is handed to it, through the
    class.
  """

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
    Calls Qt's 'QString QFile::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#tr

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
    #  QString QFile::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFile2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(str)
  def encodeName(fileName: str) -> QByteArray:
    """
    Calls Qt's 'QByteArray QFile::encodeName(const QString &fileName)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#encodeName

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QFile::encodeName(const QString &fileName)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFile10encodeNameERK7QString', fileName,
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(QByteArray)
  def decodeName(localFileName: QByteArray) -> str:
    """
    Calls Qt's 'QString QFile::decodeName(const QByteArray &localFileName)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#decodeName

    Parameters
    ----------

    localFileName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFile::decodeName(const QByteArray &localFileName)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFile10decodeNameERK10QByteArray',
        CuteMixin._valueOf(localFileName),
    )

  @staticmethod
  @overload(str)
  @overload(NoneType)
  def decodeName(localFileName: Optional[str]) -> str:
    """
    Calls Qt's 'QString QFile::decodeName(const char *localFileName)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#decodeName

    Parameters
    ----------

    localFileName : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFile::decodeName(const char *localFileName)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFile10decodeNameEPKc',
        CuteMixin._bytesOf(localFileName),
    )

  @staticmethod
  def supportsMoveToTrash() -> bool:
    """
    Calls Qt's 'bool QFile::supportsMoveToTrash()'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#supportsMoveToTrash
    """
    #  bool QFile::supportsMoveToTrash()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFile19supportsMoveToTrashEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFile'

  #  A C++ QFile Python makes is of a Cute++ class, in which Python can take
  #  functions over. This ritual hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QFile'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QFile::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QFile::metaObject() const
    address = self.uglySide.call('ritual_ZNK5QFile10metaObjectEv')
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  def fileName(self) -> str:
    """
    Calls Qt's 'QString QFile::fileName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#fileName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFile::fileName() const
    ritual = 'ritual_ZNK5QFile8fileNameEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK5QFile8fileNameEv'
    return self.uglySide.call(ritual)

  def filesystemFileName(self) -> Optional[Path]:
    """
    Calls Qt's 'std::filesystem::path QFile::filesystemFileName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#filesystemFileName

    Returns
    -------

    Optional[Path]
      The path Qt gave back. None where it is empty: 'Path()' is the folder
      a program runs in.
    """
    #  std::filesystem::path QFile::filesystemFileName() const
    return self._pathOf(self.uglySide.call(
        'ritual_ZNK5QFile18filesystemFileNameB5cxx11Ev',
    ))

  @overload()
  def exists(self) -> bool:
    """
    Calls Qt's 'bool QFile::exists() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#exists
    """
    #  bool QFile::exists() const
    return self.uglySide.call('ritual_ZNK5QFile6existsEv')

  @staticmethod
  @overload(str)
  @overload(os.PathLike)
  def exists(fileName: Union[str, os.PathLike]) -> bool:
    """
    Calls Qt's 'bool QFile::exists(const QString &fileName)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#exists

    Parameters
    ----------

    fileName : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.
    """
    #  bool QFile::exists(const QString &fileName)
    fileName = os.fsdecode(fileName)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFile6existsERK7QString', fileName,
    )

  @overload(str)
  @overload(os.PathLike)
  def exists(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QFile.exists(...)', which calls Qt's
    'static bool QFile::exists(const QString &fileName)'.
    """
    return QFile.exists(*args, **kwargs)

  @overload()
  def symLinkTarget(self) -> str:
    """
    Calls Qt's 'QString QFile::symLinkTarget() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#symLinkTarget

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFile::symLinkTarget() const
    return self.uglySide.call('ritual_ZNK5QFile13symLinkTargetEv')

  @staticmethod
  @overload(str)
  def symLinkTarget(fileName: str) -> str:
    """
    Calls Qt's 'QString QFile::symLinkTarget(const QString &fileName)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#symLinkTarget

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFile::symLinkTarget(const QString &fileName)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFile13symLinkTargetERK7QString', fileName,
    )

  @overload(str)
  def symLinkTarget(self, *args: object, **kwargs: object) -> str:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QFile.symLinkTarget(...)', which
    calls Qt's 'static QString QFile::symLinkTarget(const QString
    &fileName)'.
    """
    return QFile.symLinkTarget(*args, **kwargs)

  @overload()
  def filesystemSymLinkTarget(self) -> Optional[Path]:
    """
    Calls Qt's 'std::filesystem::path QFile::filesystemSymLinkTarget()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#filesystemSymLinkTarget

    Returns
    -------

    Optional[Path]
      The path Qt gave back. None where it is empty: 'Path()' is the folder
      a program runs in.
    """
    #  std::filesystem::path QFile::filesystemSymLinkTarget() const
    return self._pathOf(self.uglySide.call(
        'ritual_ZNK5QFile23filesystemSymLinkTargetB5cxx11Ev',
    ))

  @staticmethod
  @overload(str)
  @overload(os.PathLike)
  def filesystemSymLinkTarget(
      fileName: Union[str, os.PathLike],
  ) -> Optional[Path]:
    """
    Does what Qt's 'static std::filesystem::path
    QFile::filesystemSymLinkTarget(const std::filesystem::path &fileName)'
    does: asks for the target as a text and makes a path of it.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#filesystemSymLinkTarget

    Parameters
    ----------

    fileName : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.

    Returns
    -------

    Optional[Path]
      The path Qt gave back. None where it is empty: 'Path()' is the folder
      a program runs in.
    """
    #  std::filesystem::path QFile::filesystemSymLinkTarget(
    #      const std::filesystem::path &fileName)
    return CuteMixin._pathOf(QFile.symLinkTarget(os.fsdecode(fileName)))

  @overload(str)
  @overload(os.PathLike)
  def filesystemSymLinkTarget(
      self,
      *args: object,
      **kwargs: object,
  ) -> Optional[Path]:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QFile.filesystemSymLinkTarget(...)',
    which does what Qt's 'static std::filesystem::path
    QFile::filesystemSymLinkTarget(const std::filesystem::path &fileName)'
    does.
    """
    return QFile.filesystemSymLinkTarget(*args, **kwargs)

  def size(self) -> int:
    """
    Calls Qt's 'qint64 QFile::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#size
    """
    #  qint64 QFile::size() const
    ritual = 'ritual_ZNK5QFile4sizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK5QFile4sizeEv'
    return self.uglySide.call(ritual)

  @overload()
  def permissions(self) -> QFileDevice.Permissions:
    """
    Calls Qt's 'Permissions QFile::permissions() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#permissions

    Returns
    -------

    QFileDevice.Permissions
      The value standing for the combination Qt gave back.
    """
    #  Permissions QFile::permissions() const
    ritual = 'ritual_ZNK5QFile11permissionsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK5QFile11permissionsEv'
    return QFileDevice.Permissions(self.uglySide.call(ritual))

  @staticmethod
  @overload(str)
  @overload(os.PathLike)
  def permissions(
      filename: Union[str, os.PathLike],
  ) -> QFileDevice.Permissions:
    """
    Calls Qt's 'Permissions QFile::permissions(const QString &filename)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#permissions

    Parameters
    ----------

    filename : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.

    Returns
    -------

    QFileDevice.Permissions
      The value standing for the combination Qt gave back.
    """
    #  Permissions QFile::permissions(const QString &filename)
    filename = os.fsdecode(filename)
    return QFileDevice.Permissions(Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFile11permissionsERK7QString', filename,
    ))

  @overload(str)
  @overload(os.PathLike)
  def permissions(
      self,
      *args: object,
      **kwargs: object,
  ) -> QFileDevice.Permissions:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QFile.permissions(...)', which calls
    Qt's 'static Permissions QFile::permissions(const QString &filename)'.
    """
    return QFile.permissions(*args, **kwargs)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  @overload(os.PathLike)
  def setFileName(self, name: Union[str, os.PathLike]) -> None:
    """
    Calls Qt's 'void QFile::setFileName(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#setFileName

    Parameters
    ----------

    name : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.
    """
    #  void QFile::setFileName(const QString &name)
    name = os.fsdecode(name)
    self.uglySide.call('ritual_ZN5QFile11setFileNameERK7QString', name)

  @overload(QFileDevice.Permissions)
  def setPermissions(self, permissionSpec: QFileDevice.Permissions) -> bool:
    """
    Calls Qt's 'bool QFile::setPermissions(Permissions permissionSpec)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#setPermissions

    Parameters
    ----------

    permissionSpec : QFileDevice.Permissions
      Passed on as its number.
    """
    #  bool QFile::setPermissions(Permissions permissionSpec)
    ritual = (
        'ritual_ZN5QFile14setPermissionsE6QFlagsIN11QFileDevice10Permission'
        'EE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN5QFile14setPermissionsE6QFlagsIN11QFileDevice10Perm'
          'issionEE')
    return self.uglySide.call(ritual, permissionSpec.value)

  @staticmethod
  @overload(str, QFileDevice.Permissions)
  @overload(os.PathLike, QFileDevice.Permissions)
  def setPermissions(
      filename: Union[str, os.PathLike],
      permissionSpec: QFileDevice.Permissions,
  ) -> bool:
    """
    Calls Qt's 'bool QFile::setPermissions(const QString &filename,
    Permissions permissionSpec)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#setPermissions

    Parameters
    ----------

    filename : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.

    permissionSpec : QFileDevice.Permissions
      Passed on as its number.
    """
    #  bool QFile::setPermissions(const QString &filename, Permissions
    #      permissionSpec)
    filename = os.fsdecode(filename)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN5QFile14setPermissionsERK7QString6QFlagsIN11QFileDevice10'
        'PermissionEE',
        filename, permissionSpec.value,
    )

  @overload(str, QFileDevice.Permissions)
  @overload(os.PathLike, QFileDevice.Permissions)
  def setPermissions(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QFile.setPermissions(...)', which
    calls Qt's 'static bool QFile::setPermissions(const QString &filename,
    Permissions permissionSpec)'.
    """
    return QFile.setPermissions(*args, **kwargs)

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
    Calls Qt's 'QFile::QFile()' at once: Qt watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#QFile
    """
    #  QFile::QFile()
    self._noteCreation(QFile, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFileC1Ev',
    ))

  @overload(str)
  @overload(os.PathLike)
  def __init__(self, name: Union[str, os.PathLike]) -> None:
    """
    Calls Qt's 'QFile::QFile(const QString &name)' at once: Qt watches the
    object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#QFile

    Parameters
    ----------

    name : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.
    """
    #  QFile::QFile(const QString &name)
    name = os.fsdecode(name)
    self._noteCreation(QFile, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFileC1ERK7QString', name,
    ))

  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject]) -> None:
    """
    Calls Qt's 'QFile::QFile(QObject *parent)' at once: Qt watches the object
    from then on.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#QFile

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QFile::QFile(QObject *parent)
    self._noteCreation(QFile, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFileC1EP7QObject', self._addressOf(parent),
    ))

  @overload(str, QObject)
  @overload(str, NoneType)
  @overload(os.PathLike, QObject)
  @overload(os.PathLike, NoneType)
  def __init__(
      self,
      name: Union[str, os.PathLike],
      parent: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'QFile::QFile(const QString &name, QObject *parent)' at once:
    Qt watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#QFile

    Parameters
    ----------

    name : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QFile::QFile(const QString &name, QObject *parent)
    name = os.fsdecode(name)
    self._noteCreation(QFile, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFileC1ERK7QStringP7QObject',
        name, self._addressOf(parent),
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

  @overload()
  def remove(self) -> bool:
    """
    Calls Qt's 'bool QFile::remove()'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#remove
    """
    #  bool QFile::remove()
    self._endMapped()
    return self.uglySide.call('ritual_ZN5QFile6removeEv')

  @staticmethod
  @overload(str)
  @overload(os.PathLike)
  def remove(fileName: Union[str, os.PathLike]) -> bool:
    """
    Calls Qt's 'bool QFile::remove(const QString &fileName)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#remove

    Parameters
    ----------

    fileName : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.
    """
    #  bool QFile::remove(const QString &fileName)
    fileName = os.fsdecode(fileName)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFile6removeERK7QString', fileName,
    )

  @overload(str)
  @overload(os.PathLike)
  def remove(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QFile.remove(...)', which calls Qt's
    'static bool QFile::remove(const QString &fileName)'.
    """
    return QFile.remove(*args, **kwargs)

  @overload()
  def moveToTrash(self) -> bool:
    """
    Calls Qt's 'bool QFile::moveToTrash()'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#moveToTrash
    """
    #  bool QFile::moveToTrash()
    self._endMapped()
    return self.uglySide.call('ritual_ZN5QFile11moveToTrashEv')

  @staticmethod
  @overload(str)
  @overload(str, QString)
  @overload(str, NoneType)
  @overload(os.PathLike)
  @overload(os.PathLike, QString)
  @overload(os.PathLike, NoneType)
  def moveToTrash(
      fileName: Union[str, os.PathLike],
      pathInTrash: Optional[QString] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QFile::moveToTrash(const QString &fileName, QString
    *pathInTrash)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#moveToTrash

    Parameters
    ----------

    fileName : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.

    pathInTrash : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  bool QFile::moveToTrash(const QString &fileName, QString *pathInTrash)
    fileName = os.fsdecode(fileName)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFile11moveToTrashERK7QStringPS0_',
        fileName, CuteMixin._addressOf(pathInTrash),
    )

  @overload(str)
  @overload(str, QString)
  @overload(str, NoneType)
  @overload(os.PathLike)
  @overload(os.PathLike, QString)
  @overload(os.PathLike, NoneType)
  def moveToTrash(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QFile.moveToTrash(...)', which calls
    Qt's 'static bool QFile::moveToTrash(const QString &fileName, QString
    *pathInTrash)'.
    """
    return QFile.moveToTrash(*args, **kwargs)

  @overload(str)
  @overload(os.PathLike)
  def rename(self, newName: Union[str, os.PathLike]) -> bool:
    """
    Calls Qt's 'bool QFile::rename(const QString &newName)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#rename

    Parameters
    ----------

    newName : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.
    """
    #  bool QFile::rename(const QString &newName)
    newName = os.fsdecode(newName)
    self._endMapped()
    return self.uglySide.call('ritual_ZN5QFile6renameERK7QString', newName)

  @staticmethod
  @overload(str, str)
  @overload(str, os.PathLike)
  @overload(os.PathLike, str)
  @overload(os.PathLike, os.PathLike)
  def rename(
      oldName: Union[str, os.PathLike],
      newName: Union[str, os.PathLike],
  ) -> bool:
    """
    Calls Qt's 'bool QFile::rename(const QString &oldName, const QString
    &newName)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#rename

    Parameters
    ----------

    oldName : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.

    newName : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.
    """
    #  bool QFile::rename(const QString &oldName, const QString &newName)
    oldName = os.fsdecode(oldName)
    newName = os.fsdecode(newName)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFile6renameERK7QStringS2_', oldName, newName,
    )

  @overload(str, str)
  @overload(str, os.PathLike)
  @overload(os.PathLike, str)
  @overload(os.PathLike, os.PathLike)
  def rename(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QFile.rename(...)', which calls Qt's
    'static bool QFile::rename(const QString &oldName, const QString
    &newName)'.
    """
    return QFile.rename(*args, **kwargs)

  @overload(str)
  @overload(os.PathLike)
  def link(self, newName: Union[str, os.PathLike]) -> bool:
    """
    Calls Qt's 'bool QFile::link(const QString &newName)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#link

    Parameters
    ----------

    newName : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.
    """
    #  bool QFile::link(const QString &newName)
    newName = os.fsdecode(newName)
    return self.uglySide.call('ritual_ZN5QFile4linkERK7QString', newName)

  @staticmethod
  @overload(str, str)
  @overload(str, os.PathLike)
  @overload(os.PathLike, str)
  @overload(os.PathLike, os.PathLike)
  def link(
      fileName: Union[str, os.PathLike],
      newName: Union[str, os.PathLike],
  ) -> bool:
    """
    Calls Qt's 'bool QFile::link(const QString &fileName, const QString
    &newName)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#link

    Parameters
    ----------

    fileName : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.

    newName : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.
    """
    #  bool QFile::link(const QString &fileName, const QString &newName)
    fileName = os.fsdecode(fileName)
    newName = os.fsdecode(newName)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFile4linkERK7QStringS2_', fileName, newName,
    )

  @overload(str, str)
  @overload(str, os.PathLike)
  @overload(os.PathLike, str)
  @overload(os.PathLike, os.PathLike)
  def link(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QFile.link(...)', which calls Qt's
    'static bool QFile::link(const QString &fileName, const QString
    &newName)'.
    """
    return QFile.link(*args, **kwargs)

  @overload(str)
  @overload(str, QFileDevice.Permissions)
  @overload(str, NoneType)
  @overload(os.PathLike)
  @overload(os.PathLike, QFileDevice.Permissions)
  @overload(os.PathLike, NoneType)
  def copy(
      self,
      newName: Union[str, os.PathLike],
      perm: Optional[QFileDevice.Permissions] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QFile::copy(const QString &newName,
    std::optional<QFileDevice::Permissions> perm)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#copy

    Parameters
    ----------

    newName : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.

    perm : Optional[QFileDevice.Permissions]
      Passed on as its number. None is passed on as no value. May be left
      out, as in Qt: it is then None.
    """
    #  bool QFile::copy(const QString &newName,
    #      std::optional<QFileDevice::Permissions> perm)
    newName = os.fsdecode(newName)
    perm = self._memoryOf(
        None if perm is None else [perm.value], ctypes.c_longlong)
    return self.uglySide.call(
        'ritual_ZN5QFile4copyERK7QStringSt8optionalI6QFlagsIN11QFileDevice1'
        '0PermissionEEE',
        newName, perm[0],
    )

  @staticmethod
  @overload(str, str)
  @overload(str, str, QFileDevice.Permissions)
  @overload(str, str, NoneType)
  @overload(str, os.PathLike)
  @overload(str, os.PathLike, QFileDevice.Permissions)
  @overload(str, os.PathLike, NoneType)
  @overload(os.PathLike, str)
  @overload(os.PathLike, str, QFileDevice.Permissions)
  @overload(os.PathLike, str, NoneType)
  @overload(os.PathLike, os.PathLike)
  @overload(os.PathLike, os.PathLike, QFileDevice.Permissions)
  @overload(os.PathLike, os.PathLike, NoneType)
  def copy(
      fileName: Union[str, os.PathLike],
      newName: Union[str, os.PathLike],
      perm: Optional[QFileDevice.Permissions] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QFile::copy(const QString &fileName, const QString
    &newName, std::optional<QFileDevice::Permissions> perm)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#copy

    Parameters
    ----------

    fileName : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.

    newName : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.

    perm : Optional[QFileDevice.Permissions]
      Passed on as its number. None is passed on as no value. May be left
      out, as in Qt: it is then None.
    """
    #  bool QFile::copy(const QString &fileName, const QString &newName,
    #      std::optional<QFileDevice::Permissions> perm)
    fileName = os.fsdecode(fileName)
    newName = os.fsdecode(newName)
    perm = CuteMixin._memoryOf(
        None if perm is None else [perm.value], ctypes.c_longlong)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN5QFile4copyERK7QStringS2_St8optionalI6QFlagsIN11QFileDevi'
        'ce10PermissionEEE',
        fileName, newName, perm[0],
    )

  @overload(str, str)
  @overload(str, str, QFileDevice.Permissions)
  @overload(str, str, NoneType)
  @overload(str, os.PathLike)
  @overload(str, os.PathLike, QFileDevice.Permissions)
  @overload(str, os.PathLike, NoneType)
  @overload(os.PathLike, str)
  @overload(os.PathLike, str, QFileDevice.Permissions)
  @overload(os.PathLike, str, NoneType)
  @overload(os.PathLike, os.PathLike)
  @overload(os.PathLike, os.PathLike, QFileDevice.Permissions)
  @overload(os.PathLike, os.PathLike, NoneType)
  def copy(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QFile.copy(...)', which calls Qt's
    'static bool QFile::copy(const QString &fileName, const QString &newName,
    std::optional<QFileDevice::Permissions> perm)'.
    """
    return QFile.copy(*args, **kwargs)

  @overload(QIODeviceBase.OpenMode)
  def open(self, flags: QIODeviceBase.OpenMode) -> bool:
    """
    Calls Qt's 'bool QFile::open(OpenMode flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#open

    Parameters
    ----------

    flags : QIODeviceBase.OpenMode
      Passed on as its number.
    """
    #  bool QFile::open(OpenMode flags)
    ritual = 'ritual_ZN5QFile4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN5QFile4openE6QFlagsIN13QIODeviceBase12OpenModeFlagE'
          'E')
    return self.uglySide.call(ritual, flags.value)

  @overload(QIODeviceBase.OpenMode, QFileDevice.Permissions)
  def open(
      self,
      flags: QIODeviceBase.OpenMode,
      permissions: QFileDevice.Permissions,
  ) -> bool:
    """
    Calls Qt's 'bool QFile::open(OpenMode flags, Permissions permissions)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#open

    Parameters
    ----------

    flags : QIODeviceBase.OpenMode
      Passed on as its number.

    permissions : QFileDevice.Permissions
      Passed on as its number.
    """
    #  bool QFile::open(OpenMode flags, Permissions permissions)
    return self.uglySide.call(
        'ritual_ZN5QFile4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEES0_IN'
        '11QFileDevice10PermissionEE',
        flags.value, permissions.value,
    )

  @overload(int, QIODeviceBase.OpenMode)
  @overload(int, QIODeviceBase.OpenMode, QFileDevice.FileHandleFlags)
  def open(
      self,
      fd: int,
      ioFlags: QIODeviceBase.OpenMode,
      handleFlags: QFileDevice.FileHandleFlags = (
          QFileDevice.FileHandleFlags.DontCloseHandle),
  ) -> bool:
    """
    Calls Qt's 'bool QFile::open(int fd, OpenMode ioFlags, FileHandleFlags
    handleFlags)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#open

    Parameters
    ----------

    fd : int
      The number of an open file. One larger than any 'int' of C++ holds is
      the address of a 'FILE', as 'fopen' gives it by ctypes, and goes to the
      form that takes one.

    ioFlags : QIODeviceBase.OpenMode
      Passed on as its number.

    handleFlags : QFileDevice.FileHandleFlags
      Passed on as its number. May be left out, as in Qt: it is then
      QFileDevice.FileHandleFlags.DontCloseHandle.
    """
    #  bool QFile::open(int fd, OpenMode ioFlags, FileHandleFlags
    #      handleFlags)
    if fd > 0x7fffffff:
      return self.open(ctypes.c_void_p(fd), ioFlags, handleFlags)
    return self.uglySide.call(
        'ritual_ZN5QFile4openEi6QFlagsIN13QIODeviceBase12OpenModeFlagEES0_I'
        'N11QFileDevice14FileHandleFlagEE',
        fd, ioFlags.value, handleFlags.value,
    )

  @overload(ctypes.c_void_p, QIODeviceBase.OpenMode)
  @overload(
      ctypes.c_void_p, QIODeviceBase.OpenMode, QFileDevice.FileHandleFlags)
  @overload(NoneType, QIODeviceBase.OpenMode)
  @overload(NoneType, QIODeviceBase.OpenMode, QFileDevice.FileHandleFlags)
  def open(
      self,
      f: Optional[ctypes.c_void_p],
      ioFlags: QIODeviceBase.OpenMode,
      handleFlags: QFileDevice.FileHandleFlags = (
          QFileDevice.FileHandleFlags.DontCloseHandle),
  ) -> bool:
    """
    Calls Qt's 'bool QFile::open(FILE *f, OpenMode ioFlags, FileHandleFlags
    handleFlags)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#open

    Parameters
    ----------

    f : Optional[ctypes.c_void_p]
      The address of a 'FILE', which no cute class stands for: a
      'ctypes.c_void_p', or the int 'fopen' gives by ctypes, if it is larger
      than the number of an open file can be. None is passed on as no
      address. By hand on 2026-12-26 (the ledger's P385).

    ioFlags : QIODeviceBase.OpenMode
      Passed on as its number.

    handleFlags : QFileDevice.FileHandleFlags
      Passed on as its number. May be left out, as in Qt: it is then
      QFileDevice.FileHandleFlags.DontCloseHandle.
    """
    #  bool QFile::open(FILE *f, OpenMode ioFlags, FileHandleFlags
    #      handleFlags)
    return self.uglySide.call(
        'ritual_ZN5QFile4openEP8_IO_FILE6QFlagsIN13QIODeviceBase12OpenModeF'
        'lagEES2_IN11QFileDevice14FileHandleFlagEE',
        self._anAddress(f and f.value), ioFlags.value, handleFlags.value,
    )

  @overload(int)
  def resize(self, sz: int) -> bool:
    """
    Calls Qt's 'bool QFile::resize(qint64 sz)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#resize

    Parameters
    ----------

    sz : int
      Passed on as it is.
    """
    #  bool QFile::resize(qint64 sz)
    ritual = 'ritual_ZN5QFile6resizeEx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN5QFile6resizeEx'
    return self.uglySide.call(ritual, sz)

  @staticmethod
  @overload(str, int)
  def resize(filename: str, sz: int) -> bool:
    """
    Calls Qt's 'bool QFile::resize(const QString &filename, qint64 sz)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#resize

    Parameters
    ----------

    filename : str
      Passed on as it is: a QString is made of it for the call.

    sz : int
      Passed on as it is.
    """
    #  bool QFile::resize(const QString &filename, qint64 sz)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFile6resizeERK7QStringx', filename, sz,
    )

  @overload(str, int)
  def resize(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QFile.resize(...)', which calls Qt's
    'static bool QFile::resize(const QString &filename, qint64 sz)'.
    """
    return QFile.resize(*args, **kwargs)
