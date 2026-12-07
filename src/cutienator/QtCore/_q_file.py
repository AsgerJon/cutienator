"""
QFile binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtCore/qfile.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QFileDevice, QIODeviceBase, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QByteArray, QFilePrivate, QMetaObject, QString
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QFilePrivate = WAIT['QFilePrivate']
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
  far, 22 names in all: 'metaObject', 'tr', 'd_func', 'fileName',
  'filesystemFileName', 'setFileName', 'encodeName', 'decodeName', 'exists',
  'symLinkTarget', 'filesystemSymLinkTarget', 'remove',
  'supportsMoveToTrash', 'moveToTrash', 'rename', 'link', 'copy', 'open',
  'size', 'resize', 'permissions', 'setPermissions'. It can be made from
  Python, in 5 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QFile::qt_metacast(const char *a0)': one of Qt's own inner
    workings.
  - Qt's 'int QFile::qt_metacall(QMetaObject::Call a0, int a1, void **a2)':
    one of Qt's own inner workings.
  - Qt's 'const QFilePrivate *QFile::d_func() const': takes in Python what
    'QFilePrivate *QFile::d_func()' takes.
  - Qt's 'QFile::~QFile()': the destructor: Python never removes a C++ QFile.

  What has no ritual
  ------------------

  19 of the 64 functions Qt declares: 15 a template; 2 not a gap; 2
  forbidden.

  What to expect
  --------------

  - The C++ QFile is created at the first use, not by 'QFile(...)'.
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

  #  What C++ makes a QFile of, unasked, where a QFile is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QFile is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QFilePrivate',)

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

  def filesystemFileName(self) -> str:
    """
    Calls Qt's 'std::filesystem::path QFile::filesystemFileName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#filesystemFileName

    Returns
    -------

    str
      The path Qt gave back, as its text.
    """
    #  std::filesystem::path QFile::filesystemFileName() const
    return self.uglySide.call(
        'ritual_ZNK5QFile18filesystemFileNameB5cxx11Ev',
    )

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
  def exists(fileName: str) -> bool:
    """
    Calls Qt's 'bool QFile::exists(const QString &fileName)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#exists

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QFile::exists(const QString &fileName)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFile6existsERK7QString', fileName,
    )

  @overload(str)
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

  def filesystemSymLinkTarget(self) -> str:
    """
    Calls Qt's 'std::filesystem::path QFile::filesystemSymLinkTarget()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#filesystemSymLinkTarget

    Returns
    -------

    str
      The path Qt gave back, as its text.
    """
    #  std::filesystem::path QFile::filesystemSymLinkTarget() const
    return self.uglySide.call(
        'ritual_ZNK5QFile23filesystemSymLinkTargetB5cxx11Ev',
    )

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
  def permissions(filename: str) -> QFileDevice.Permissions:
    """
    Calls Qt's 'Permissions QFile::permissions(const QString &filename)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#permissions

    Parameters
    ----------

    filename : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QFileDevice.Permissions
      The value standing for the combination Qt gave back.
    """
    #  Permissions QFile::permissions(const QString &filename)
    return QFileDevice.Permissions(Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFile11permissionsERK7QString', filename,
    ))

  @overload(str)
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
  def setFileName(self, name: str) -> None:
    """
    Calls Qt's 'void QFile::setFileName(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#setFileName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFile::setFileName(const QString &name)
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
  def setPermissions(
      filename: str,
      permissionSpec: QFileDevice.Permissions,
  ) -> bool:
    """
    Calls Qt's 'bool QFile::setPermissions(const QString &filename,
    Permissions permissionSpec)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#setPermissions

    Parameters
    ----------

    filename : str
      Passed on as it is: a QString is made of it for the call.

    permissionSpec : QFileDevice.Permissions
      Passed on as its number.
    """
    #  bool QFile::setPermissions(const QString &filename, Permissions
    #      permissionSpec)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN5QFile14setPermissionsERK7QString6QFlagsIN11QFileDevice10'
        'PermissionEE',
        filename, permissionSpec.value,
    )

  @overload(str, QFileDevice.Permissions)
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
    Notes what was given, for Qt's 'QFile::QFile()', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#QFile
    """
    #  QFile::QFile()
    self._noteCreation(QFile, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFileC1Ev',
    ))

  @overload(str)
  def __init__(self, name: str) -> None:
    """
    Notes what was given, for Qt's 'QFile::QFile(const QString &name)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#QFile

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QFile::QFile(const QString &name)
    self._noteCreation(QFile, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFileC1ERK7QString', name,
    ))

  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject]) -> None:
    """
    Notes what was given, for Qt's 'QFile::QFile(QObject *parent)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#QFile

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QFile::QFile(QObject *parent)
    self._noteCreation(QFile, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFileC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(str, QObject)
  @overload(str, NoneType)
  def __init__(self, name: str, parent: Optional[QObject]) -> None:
    """
    Notes what was given, for Qt's 'QFile::QFile(const QString &name, QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#QFile

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QFile::QFile(const QString &name, QObject *parent)
    self._noteCreation(QFile, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFileC1ERK7QStringP7QObject',
        name, self._addressOf(parent, 'QObject'),
    ))

  @overload(QFilePrivate)
  @overload(QFilePrivate, QObject)
  @overload(QFilePrivate, NoneType)
  def __init__(
      self,
      dd: QFilePrivate,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QFile::QFile(QFilePrivate &dd, QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#QFile

    Parameters
    ----------

    dd : QFilePrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QFile::QFile(QFilePrivate &dd, QObject *parent)
    self._noteCreation(QFile, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFileC1ER12QFilePrivateP7QObject',
        self._addressOf(dd), self._addressOf(parent, 'QObject'),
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

  def d_func(self) -> Optional[QFilePrivate]:
    """
    Calls Qt's 'QFilePrivate *QFile::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#d_func

    Returns
    -------

    Optional[QFilePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFilePrivate *QFile::d_func()
    address = self.uglySide.call('ritual_ZN5QFile6d_funcEv')
    from . import QFilePrivate
    return QFilePrivate._cuteAt(address)

  @overload()
  def remove(self) -> bool:
    """
    Calls Qt's 'bool QFile::remove()'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#remove
    """
    #  bool QFile::remove()
    return self.uglySide.call('ritual_ZN5QFile6removeEv')

  @staticmethod
  @overload(str)
  def remove(fileName: str) -> bool:
    """
    Calls Qt's 'bool QFile::remove(const QString &fileName)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#remove

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QFile::remove(const QString &fileName)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFile6removeERK7QString', fileName,
    )

  @overload(str)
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
    return self.uglySide.call('ritual_ZN5QFile11moveToTrashEv')

  @staticmethod
  @overload(str)
  @overload(str, QString)
  @overload(str, NoneType)
  def moveToTrash(
      fileName: str,
      pathInTrash: Optional[QString] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QFile::moveToTrash(const QString &fileName, QString
    *pathInTrash)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#moveToTrash

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    pathInTrash : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  bool QFile::moveToTrash(const QString &fileName, QString *pathInTrash)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFile11moveToTrashERK7QStringPS0_',
        fileName, CuteMixin._addressOf(pathInTrash),
    )

  @overload(str)
  @overload(str, QString)
  @overload(str, NoneType)
  def moveToTrash(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QFile.moveToTrash(...)', which calls
    Qt's 'static bool QFile::moveToTrash(const QString &fileName, QString
    *pathInTrash)'.
    """
    return QFile.moveToTrash(*args, **kwargs)

  @overload(str)
  def rename(self, newName: str) -> bool:
    """
    Calls Qt's 'bool QFile::rename(const QString &newName)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#rename

    Parameters
    ----------

    newName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QFile::rename(const QString &newName)
    return self.uglySide.call('ritual_ZN5QFile6renameERK7QString', newName)

  @staticmethod
  @overload(str, str)
  def rename(oldName: str, newName: str) -> bool:
    """
    Calls Qt's 'bool QFile::rename(const QString &oldName, const QString
    &newName)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#rename

    Parameters
    ----------

    oldName : str
      Passed on as it is: a QString is made of it for the call.

    newName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QFile::rename(const QString &oldName, const QString &newName)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFile6renameERK7QStringS2_', oldName, newName,
    )

  @overload(str, str)
  def rename(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QFile.rename(...)', which calls Qt's
    'static bool QFile::rename(const QString &oldName, const QString
    &newName)'.
    """
    return QFile.rename(*args, **kwargs)

  @overload(str)
  def link(self, newName: str) -> bool:
    """
    Calls Qt's 'bool QFile::link(const QString &newName)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#link

    Parameters
    ----------

    newName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QFile::link(const QString &newName)
    return self.uglySide.call('ritual_ZN5QFile4linkERK7QString', newName)

  @staticmethod
  @overload(str, str)
  def link(fileName: str, newName: str) -> bool:
    """
    Calls Qt's 'bool QFile::link(const QString &fileName, const QString
    &newName)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#link

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    newName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QFile::link(const QString &fileName, const QString &newName)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFile4linkERK7QStringS2_', fileName, newName,
    )

  @overload(str, str)
  def link(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QFile.link(...)', which calls Qt's
    'static bool QFile::link(const QString &fileName, const QString
    &newName)'.
    """
    return QFile.link(*args, **kwargs)

  @overload(str, QFileDevice.Permissions)
  @overload(str, NoneType)
  def copy(
      self,
      newName: str,
      perm: Optional[QFileDevice.Permissions],
  ) -> bool:
    """
    Calls Qt's 'bool QFile::copy(const QString &newName,
    std::optional<QFileDevice::Permissions> perm)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#copy

    Parameters
    ----------

    newName : str
      Passed on as it is: a QString is made of it for the call.

    perm : Optional[QFileDevice.Permissions]
      Passed on as its number. None is passed on as no value.
    """
    #  bool QFile::copy(const QString &newName,
    #      std::optional<QFileDevice::Permissions> perm)
    perm = self._memoryOf(
        None if perm is None else [perm.value], ctypes.c_longlong)
    return self.uglySide.call(
        'ritual_ZN5QFile4copyERK7QStringSt8optionalI6QFlagsIN11QFileDevice1'
        '0PermissionEEE',
        newName, perm[0],
    )

  @staticmethod
  @overload(str, str, QFileDevice.Permissions)
  @overload(str, str, NoneType)
  def copy(
      fileName: str,
      newName: str,
      perm: Optional[QFileDevice.Permissions],
  ) -> bool:
    """
    Calls Qt's 'bool QFile::copy(const QString &fileName, const QString
    &newName, std::optional<QFileDevice::Permissions> perm)'.

    Qt's own words: https://doc.qt.io/qt-6/qfile.html#copy

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    newName : str
      Passed on as it is: a QString is made of it for the call.

    perm : Optional[QFileDevice.Permissions]
      Passed on as its number. None is passed on as no value.
    """
    #  bool QFile::copy(const QString &fileName, const QString &newName,
    #      std::optional<QFileDevice::Permissions> perm)
    perm = CuteMixin._memoryOf(
        None if perm is None else [perm.value], ctypes.c_longlong)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN5QFile4copyERK7QStringS2_St8optionalI6QFlagsIN11QFileDevi'
        'ce10PermissionEEE',
        fileName, newName, perm[0],
    )

  @overload(str, str, QFileDevice.Permissions)
  @overload(str, str, NoneType)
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
      Passed on as it is.

    ioFlags : QIODeviceBase.OpenMode
      Passed on as its number.

    handleFlags : QFileDevice.FileHandleFlags
      Passed on as its number. May be left out, as in Qt: it is then
      QFileDevice.FileHandleFlags.DontCloseHandle.
    """
    #  bool QFile::open(int fd, OpenMode ioFlags, FileHandleFlags
    #      handleFlags)
    return self.uglySide.call(
        'ritual_ZN5QFile4openEi6QFlagsIN13QIODeviceBase12OpenModeFlagEES0_I'
        'N11QFileDevice14FileHandleFlagEE',
        fd, ioFlags.value, handleFlags.value,
    )

  @overload(NoneType, QIODeviceBase.OpenMode)
  @overload(NoneType, QIODeviceBase.OpenMode, QFileDevice.FileHandleFlags)
  def open(
      self,
      f: Optional[int],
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

    f : Optional[int]
      The address of a 'FILE', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.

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
        f, ioFlags.value, handleFlags.value,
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
