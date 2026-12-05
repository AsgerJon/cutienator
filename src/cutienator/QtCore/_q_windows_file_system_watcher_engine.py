"""
QWindowsFileSystemWatcherEngine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qfilesystemwatcher_win_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QWindowsFileSystemWatcherEngine to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QFileDevice, QFileSystemWatcherEngine, QList, QObject
from . import QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QFileInfo, QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWindowsFileSystemWatcherEngine(QFileSystemWatcherEngine):
  """
  The cute side of Qt's QWindowsFileSystemWatcherEngine: a plain Python
  object standing in front of one C++ QWindowsFileSystemWatcherEngine.

  It is built on the cute 'QFileSystemWatcherEngine', as Qt's
  QWindowsFileSystemWatcherEngine is built on Qt's QFileSystemWatcherEngine,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWindowsFileSystemWatcherEngine that has a ritual
  and that Python can call so far, 7 names in all: 'metaObject', 'tr',
  'addPaths', 'removePaths', 'driveLockForRemoval',
  'driveLockForRemovalFailed', 'driveRemoved'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's
  QWindowsFileSystemWatcherEngine that Python can read are attributes, 2 in
  all: 'threads', 'm_driveListener'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWindowsFileSystemWatcherEngine::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int QWindowsFileSystemWatcherEngine::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's
    'QWindowsFileSystemWatcherEngine::~QWindowsFileSystemWatcherEngine()':
    the destructor: Python never removes a C++
    QWindowsFileSystemWatcherEngine.
  - Qt's 'writes the data member QWindowsRemovableDriveListener *
    QWindowsFileSystemWatcherEngine::m_driveListener': a data member of a
    type Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QWindowsFileSystemWatcherEngine is created at the first use, not
    by 'QWindowsFileSystemWatcherEngine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWindowsFileSystemWatcherEngine.
  - Qt tells when it has removed the C++ QWindowsFileSystemWatcherEngine.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  """

  #  The classes Qt writes inside QWindowsFileSystemWatcherEngine, each a
  #  class in here as in C++.

  class Handle(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowsFileSystemWatcherEngine::Handle: a plain
    Python object standing in front of one C++
    QWindowsFileSystemWatcherEngine::Handle.

    C++ hands a QWindowsFileSystemWatcherEngine::Handle around as a copy, so
    every C++ QWindowsFileSystemWatcherEngine::Handle behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowsFileSystemWatcherEngine::Handle yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QWindowsFileSystemWatcherEngine::Handle that Python can read are
    attributes, 2 in all: 'handle', 'flags'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowsFileSystemWatcherEngine::Handle::~Handle()': the
      destructor: Python removes its C++
      QWindowsFileSystemWatcherEngine::Handle by it, and has no other use for
      it.
    - Qt's 'writes the data member Qt::HANDLE
      QWindowsFileSystemWatcherEngine::Handle::handle': a data member of a
      type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QWindowsFileSystemWatcherEngine::Handle is created at the first
      use, not by 'QWindowsFileSystemWatcherEngine::Handle(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowsFileSystemWatcherEngine::Handle back gives
      a copy the ritual made for Python, in a new cute
      QWindowsFileSystemWatcherEngine::Handle.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowsFileSystemWatcherEngine::Handle'

    #  Qt's '~QWindowsFileSystemWatcherEngine::Handle()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QWindowsFileSystemWatcherEngine::Handle behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN31QWindowsFileSystemWatcherEngine6HandleD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QWindowsFileSystemWatcherEngine::Handle, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    handle = Field()
    flags = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @handle.GET
    def _getHandle(self) -> Optional[int]:
      """
      Reads Qt's data member 'Qt::HANDLE
      QWindowsFileSystemWatcherEngine::Handle::handle'.
      """
      #  reads the data member Qt::HANDLE
      #      QWindowsFileSystemWatcherEngine::Handle::handle
      return self.uglySide.call(
          'ritual_get_31QWindowsFileSystemWatcherEngine6Handle6handle',
      )

    @flags.GET
    def _getFlags(self) -> int:
      """
      Reads Qt's data member 'uint
      QWindowsFileSystemWatcherEngine::Handle::flags'.
      """
      #  reads the data member uint
      #      QWindowsFileSystemWatcherEngine::Handle::flags
      return self.uglySide.call(
          'ritual_get_31QWindowsFileSystemWatcherEngine6Handle5flags',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @flags.SET
    def _setFlags(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QWindowsFileSystemWatcherEngine::Handle::flags'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('flags', value, int)
      #  writes the data member uint
      #      QWindowsFileSystemWatcherEngine::Handle::flags
      self.uglySide.call(
          'ritual_set_31QWindowsFileSystemWatcherEngine6Handle5flags', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Handle:
      """
      Gives a new QWindowsFileSystemWatcherEngine::Handle made by Qt's copy
      constructor: a C++ QWindowsFileSystemWatcherEngine::Handle of its own,
      which Python owns, holding what this one holds.
      """
      return QWindowsFileSystemWatcherEngine.Handle(self)

    def __deepcopy__(self, memo: dict) -> Handle:
      """As '__copy__': C++ copies a QWindowsFileSystemWatcherEngine::Handle whole."""
      return QWindowsFileSystemWatcherEngine.Handle(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QWindowsFileSystemWatcherEngine::Handle::Handle()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsfilesystemwatcherengine-handle.html
      """
      #  QWindowsFileSystemWatcherEngine::Handle::Handle()
      self._noteCreation(
          QWindowsFileSystemWatcherEngine.Handle, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN31QWindowsFileSystemWatcherEngine6HandleC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowsFileSystemWatcherEngine.Handle,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowsFileSystemWatcherEngine::Handle::Handle(const
      QWindowsFileSystemWatcherEngine::Handle &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsfilesystemwatcherengine-handle.html

      Parameters
      ----------

      other : QWindowsFileSystemWatcherEngine.Handle
        Passed on as a value: Qt reads the C++
        QWindowsFileSystemWatcherEngine::Handle, which stays Python's own.
      """
      #  QWindowsFileSystemWatcherEngine::Handle::Handle(const
      #      QWindowsFileSystemWatcherEngine::Handle &other)
      self._noteCreation(
          QWindowsFileSystemWatcherEngine.Handle, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN31QWindowsFileSystemWatcherEngine6HandleC1ERKS0_',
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

  class PathInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowsFileSystemWatcherEngine::PathInfo: a plain
    Python object standing in front of one C++
    QWindowsFileSystemWatcherEngine::PathInfo.

    C++ hands a QWindowsFileSystemWatcherEngine::PathInfo around as a copy,
    so every C++ QWindowsFileSystemWatcherEngine::PathInfo behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QWindowsFileSystemWatcherEngine::PathInfo that has
    a ritual and that Python can call so far, 1 name in all: '__ne__'. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QWindowsFileSystemWatcherEngine::PathInfo that Python can read are
    attributes, 7 in all: 'absolutePath', 'path', 'isDir', 'ownerId',
    'groupId', 'permissions', 'lastModified'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'PathInfo
      &QWindowsFileSystemWatcherEngine::PathInfo::operator=(const QFileInfo
      &fileInfo)': assignment: Python binds a name and has no operator for
      it.
    - Qt's 'QWindowsFileSystemWatcherEngine::PathInfo::~PathInfo()': the
      destructor: Python removes its C++
      QWindowsFileSystemWatcherEngine::PathInfo by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QWindowsFileSystemWatcherEngine::PathInfo is created at the
      first use, not by 'QWindowsFileSystemWatcherEngine::PathInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowsFileSystemWatcherEngine::PathInfo back
      gives a copy the ritual made for Python, in a new cute
      QWindowsFileSystemWatcherEngine::PathInfo.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QFileInfo = WAIT['QFileInfo']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowsFileSystemWatcherEngine::PathInfo'

    #  Qt's '~QWindowsFileSystemWatcherEngine::PathInfo()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QWindowsFileSystemWatcherEngine::PathInfo behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN31QWindowsFileSystemWatcherEngine8PathInfoD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QWindowsFileSystemWatcherEngine::PathInfo,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    absolutePath = Field()
    path = Field()
    isDir = Field()
    ownerId = Field()
    groupId = Field()
    permissions = Field()
    lastModified = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @absolutePath.GET
    def _getAbsolutePath(self) -> str:
      """
      Reads Qt's data member 'QString
      QWindowsFileSystemWatcherEngine::PathInfo::absolutePath'.
      """
      #  reads the data member QString
      #      QWindowsFileSystemWatcherEngine::PathInfo::absolutePath
      return self.uglySide.call(
          'ritual_get_31QWindowsFileSystemWatcherEngine8PathInfo12absoluteP'
          'ath',
      )

    @path.GET
    def _getPath(self) -> str:
      """
      Reads Qt's data member 'QString
      QWindowsFileSystemWatcherEngine::PathInfo::path'.
      """
      #  reads the data member QString
      #      QWindowsFileSystemWatcherEngine::PathInfo::path
      return self.uglySide.call(
          'ritual_get_31QWindowsFileSystemWatcherEngine8PathInfo4path',
      )

    @isDir.GET
    def _getIsDir(self) -> bool:
      """
      Reads Qt's data member 'bool
      QWindowsFileSystemWatcherEngine::PathInfo::isDir'.
      """
      #  reads the data member bool
      #      QWindowsFileSystemWatcherEngine::PathInfo::isDir
      return self.uglySide.call(
          'ritual_get_31QWindowsFileSystemWatcherEngine8PathInfo5isDir',
      )

    @ownerId.GET
    def _getOwnerId(self) -> int:
      """
      Reads Qt's data member 'uint
      QWindowsFileSystemWatcherEngine::PathInfo::ownerId'.
      """
      #  reads the data member uint
      #      QWindowsFileSystemWatcherEngine::PathInfo::ownerId
      return self.uglySide.call(
          'ritual_get_31QWindowsFileSystemWatcherEngine8PathInfo7ownerId',
      )

    @groupId.GET
    def _getGroupId(self) -> int:
      """
      Reads Qt's data member 'uint
      QWindowsFileSystemWatcherEngine::PathInfo::groupId'.
      """
      #  reads the data member uint
      #      QWindowsFileSystemWatcherEngine::PathInfo::groupId
      return self.uglySide.call(
          'ritual_get_31QWindowsFileSystemWatcherEngine8PathInfo7groupId',
      )

    @permissions.GET
    def _getPermissions(self) -> QFileDevice.Permissions:
      """
      Reads Qt's data member 'QFile::Permissions
      QWindowsFileSystemWatcherEngine::PathInfo::permissions'.
      """
      #  reads the data member QFile::Permissions
      #      QWindowsFileSystemWatcherEngine::PathInfo::permissions
      return QFileDevice.Permissions(self.uglySide.call(
          'ritual_get_31QWindowsFileSystemWatcherEngine8PathInfo11permissio'
          'ns',
      ))

    @lastModified.GET
    def _getLastModified(self) -> QDateTime:
      """
      Reads Qt's data member 'QDateTime
      QWindowsFileSystemWatcherEngine::PathInfo::lastModified' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QWindowsFileSystemWatcherEngine::PathInfo. It keeps this
      object alive while it is held.
      """
      #  reads the data member QDateTime
      #      QWindowsFileSystemWatcherEngine::PathInfo::lastModified
      address = self.uglySide.call(
          'ritual_get_31QWindowsFileSystemWatcherEngine8PathInfo12lastModif'
          'ied',
      )
      from . import QDateTime
      return QDateTime._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @absolutePath.SET
    def _setAbsolutePath(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QWindowsFileSystemWatcherEngine::PathInfo::absolutePath'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('absolutePath', value, str)
      #  writes the data member QString
      #      QWindowsFileSystemWatcherEngine::PathInfo::absolutePath
      self.uglySide.call(
          'ritual_set_31QWindowsFileSystemWatcherEngine8PathInfo12absoluteP'
          'ath',
          value,
      )

    @path.SET
    def _setPath(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QWindowsFileSystemWatcherEngine::PathInfo::path'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('path', value, str)
      #  writes the data member QString
      #      QWindowsFileSystemWatcherEngine::PathInfo::path
      self.uglySide.call(
          'ritual_set_31QWindowsFileSystemWatcherEngine8PathInfo4path',
          value,
      )

    @isDir.SET
    def _setIsDir(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QWindowsFileSystemWatcherEngine::PathInfo::isDir'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isDir', value, bool)
      #  writes the data member bool
      #      QWindowsFileSystemWatcherEngine::PathInfo::isDir
      self.uglySide.call(
          'ritual_set_31QWindowsFileSystemWatcherEngine8PathInfo5isDir',
          value,
      )

    @ownerId.SET
    def _setOwnerId(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QWindowsFileSystemWatcherEngine::PathInfo::ownerId'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('ownerId', value, int)
      #  writes the data member uint
      #      QWindowsFileSystemWatcherEngine::PathInfo::ownerId
      self.uglySide.call(
          'ritual_set_31QWindowsFileSystemWatcherEngine8PathInfo7ownerId',
          value,
      )

    @groupId.SET
    def _setGroupId(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QWindowsFileSystemWatcherEngine::PathInfo::groupId'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('groupId', value, int)
      #  writes the data member uint
      #      QWindowsFileSystemWatcherEngine::PathInfo::groupId
      self.uglySide.call(
          'ritual_set_31QWindowsFileSystemWatcherEngine8PathInfo7groupId',
          value,
      )

    @permissions.SET
    def _setPermissions(self, value: QFileDevice.Permissions) -> None:
      """
      Writes Qt's data member 'QFile::Permissions
      QWindowsFileSystemWatcherEngine::PathInfo::permissions'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QFileDevice.Permissions):
        raise TypeException('permissions', value, QFileDevice.Permissions)
      #  writes the data member QFile::Permissions
      #      QWindowsFileSystemWatcherEngine::PathInfo::permissions
      self.uglySide.call(
          'ritual_set_31QWindowsFileSystemWatcherEngine8PathInfo11permissio'
          'ns',
          value.value,
      )

    @lastModified.SET
    def _setLastModified(self, value: QDateTime) -> None:
      """
      Writes Qt's data member 'QDateTime
      QWindowsFileSystemWatcherEngine::PathInfo::lastModified'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from . import QDateTime
      if not isinstance(value, QDateTime):
        raise TypeException('lastModified', value, QDateTime)
      #  writes the data member QDateTime
      #      QWindowsFileSystemWatcherEngine::PathInfo::lastModified
      self.uglySide.call(
          'ritual_set_31QWindowsFileSystemWatcherEngine8PathInfo12lastModif'
          'ied',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PathInfo:
      """
      Gives a new QWindowsFileSystemWatcherEngine::PathInfo made by Qt's copy
      constructor: a C++ QWindowsFileSystemWatcherEngine::PathInfo of its
      own, which Python owns, holding what this one holds.
      """
      return QWindowsFileSystemWatcherEngine.PathInfo(self)

    def __deepcopy__(self, memo: dict) -> PathInfo:
      """As '__copy__': C++ copies a QWindowsFileSystemWatcherEngine::PathInfo whole."""
      return QWindowsFileSystemWatcherEngine.PathInfo(self)

    @overload(QFileInfo)
    def __ne__(self, fileInfo: QFileInfo) -> bool:
      """
      Calls Qt's 'bool
      QWindowsFileSystemWatcherEngine::PathInfo::operator!=(const QFileInfo
      &fileInfo) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsfilesystemwatcherengine-pathinfo.html

      Parameters
      ----------

      fileInfo : QFileInfo
        Passed on as a value: Qt reads the C++ QFileInfo, which stays
        Python's own.
      """
      #  bool QWindowsFileSystemWatcherEngine::PathInfo::operator!=(const
      #      QFileInfo &fileInfo) const
      return self.uglySide.call(
          'ritual_ZNK31QWindowsFileSystemWatcherEngine8PathInfoneERK9QFileI'
          'nfo',
          self._valueOf(fileInfo),
      )

    @overload.fallback
    def __ne__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QWindowsFileSystemWatcherEngine::PathInfo::PathInfo()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsfilesystemwatcherengine-pathinfo.html
      """
      #  QWindowsFileSystemWatcherEngine::PathInfo::PathInfo()
      self._noteCreation(
          QWindowsFileSystemWatcherEngine.PathInfo, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN31QWindowsFileSystemWatcherEngine8PathInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowsFileSystemWatcherEngine.PathInfo,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowsFileSystemWatcherEngine::PathInfo::PathInfo(const
      QWindowsFileSystemWatcherEngine::PathInfo &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsfilesystemwatcherengine-pathinfo.html

      Parameters
      ----------

      other : QWindowsFileSystemWatcherEngine.PathInfo
        Passed on as a value: Qt reads the C++
        QWindowsFileSystemWatcherEngine::PathInfo, which stays Python's own.
      """
      #  QWindowsFileSystemWatcherEngine::PathInfo::PathInfo(const
      #      QWindowsFileSystemWatcherEngine::PathInfo &other)
      self._noteCreation(
          QWindowsFileSystemWatcherEngine.PathInfo, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN31QWindowsFileSystemWatcherEngine8PathInfoC1ERKS0_',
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
    Calls Qt's 'QString QWindowsFileSystemWatcherEngine::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsfilesystemwatcherengine.html#tr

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
    #  QString QWindowsFileSystemWatcherEngine::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN31QWindowsFileSystemWatcherEngine2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWindowsFileSystemWatcherEngine'
  #  The signals Qt declares in QWindowsFileSystemWatcherEngine, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'driveLockForRemoval', 'driveLockForRemovalFailed', 'driveRemoved',
  )

  #  A C++ QWindowsFileSystemWatcherEngine Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWindowsFileSystemWatcherEngine'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWindowsFileSystemWatcherEngine, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  threads = Field()
  m_driveListener = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @threads.GET
  def _getThreads(self) -> QList[QWindowsFileSystemWatcherEngineThread]:
    """
    Reads Qt's data member 'QList<QWindowsFileSystemWatcherEngineThread *>
    QWindowsFileSystemWatcherEngine::threads' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QWindowsFileSystemWatcherEngine. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QWindowsFileSystemWatcherEngineThread *>
    #      QWindowsFileSystemWatcherEngine::threads
    address = self.uglySide.call(
        'ritual_get_31QWindowsFileSystemWatcherEngine7threads',
    )
    from . import QWindowsFileSystemWatcherEngineThread
    return QList[QWindowsFileSystemWatcherEngineThread]._cuteInside(address, self)

  @m_driveListener.GET
  def _getM_driveListener(self) -> Optional[int]:
    """
    Reads Qt's data member 'QWindowsRemovableDriveListener *
    QWindowsFileSystemWatcherEngine::m_driveListener'.
    """
    #  reads the data member QWindowsRemovableDriveListener *
    #      QWindowsFileSystemWatcherEngine::m_driveListener
    return self.uglySide.call(
        'ritual_get_31QWindowsFileSystemWatcherEngine15m_driveListener',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QWindowsFileSystemWatcherEngine::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsfilesystemwatcherengine.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWindowsFileSystemWatcherEngine::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK31QWindowsFileSystemWatcherEngine10metaObjectEv',
    )
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @threads.SET
  def _setThreads(
      self,
      value: QList[QWindowsFileSystemWatcherEngineThread],
  ) -> None:
    """
    Writes Qt's data member 'QList<QWindowsFileSystemWatcherEngineThread *>
    QWindowsFileSystemWatcherEngine::threads'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QWindowsFileSystemWatcherEngineThread
    if isinstance(value, (list, tuple)):
      value = QList[QWindowsFileSystemWatcherEngineThread](value)
    if not isinstance(value, QList[QWindowsFileSystemWatcherEngineThread]):
      raise TypeException(
          'threads', value, QList[QWindowsFileSystemWatcherEngineThread])
    #  writes the data member QList<QWindowsFileSystemWatcherEngineThread *>
    #      QWindowsFileSystemWatcherEngine::threads
    self.uglySide.call(
        'ritual_set_31QWindowsFileSystemWatcherEngine7threads',
        self._valueOf(value),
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

  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject]) -> None:
    """
    Notes what was given, for Qt's
    'QWindowsFileSystemWatcherEngine::QWindowsFileSystemWatcherEngine(QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsfilesystemwatcherengine.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QWindowsFileSystemWatcherEngine::QWindowsFileSystemWatcherEngine(
    #      QObject *parent)
    self._noteCreation(
        QWindowsFileSystemWatcherEngine, lambda: Rituals.callFrom(
            'QtCore',
            'ritual_ZN31QWindowsFileSystemWatcherEngineC1EP7QObject',
            self._addressOf(parent, 'QObject'),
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

  @overload(QStringList, int, int)
  @overload(QStringList, int, NoneType)
  @overload(QStringList, NoneType, int)
  @overload(QStringList, NoneType, NoneType)
  def addPaths(
      self,
      paths: QStringList,
      files: Optional[int],
      directories: Optional[int],
  ) -> QStringList:
    """
    Calls Qt's 'QStringList QWindowsFileSystemWatcherEngine::addPaths(const
    QStringList &paths, QStringList *files, QStringList *directories)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsfilesystemwatcherengine.html#addPaths

    Parameters
    ----------

    paths : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    files : Optional[int]
      The address of a 'QStringList', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    directories : Optional[int]
      The address of a 'QStringList', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QWindowsFileSystemWatcherEngine::addPaths(const
    #      QStringList &paths, QStringList *files, QStringList *directories)
    ritual = (
        'ritual_ZN31QWindowsFileSystemWatcherEngine8addPathsERK5QListI7QStr'
        'ingEPS2_S5_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN31QWindowsFileSystemWatcherEngine8addPathsERK5QList'
          'I7QStringEPS2_S5_')
    address = self.uglySide.call(
        ritual, self._valueOf(paths), files, directories,
    )
    return QStringList._cuteOwning(address)

  @overload(QStringList, int, int)
  @overload(QStringList, int, NoneType)
  @overload(QStringList, NoneType, int)
  @overload(QStringList, NoneType, NoneType)
  def removePaths(
      self,
      paths: QStringList,
      files: Optional[int],
      directories: Optional[int],
  ) -> QStringList:
    """
    Calls Qt's 'QStringList
    QWindowsFileSystemWatcherEngine::removePaths(const QStringList &paths,
    QStringList *files, QStringList *directories)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsfilesystemwatcherengine.html#removePaths

    Parameters
    ----------

    paths : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    files : Optional[int]
      The address of a 'QStringList', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    directories : Optional[int]
      The address of a 'QStringList', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QWindowsFileSystemWatcherEngine::removePaths(const
    #      QStringList &paths, QStringList *files, QStringList *directories)
    ritual = (
        'ritual_ZN31QWindowsFileSystemWatcherEngine11removePathsERK5QListI7'
        'QStringEPS2_S5_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN31QWindowsFileSystemWatcherEngine11removePathsERK5Q'
          'ListI7QStringEPS2_S5_')
    address = self.uglySide.call(
        ritual, self._valueOf(paths), files, directories,
    )
    return QStringList._cuteOwning(address)

  @overload(str)
  def driveLockForRemoval(self, a0: str) -> None:
    """
    Calls Qt's 'void
    QWindowsFileSystemWatcherEngine::driveLockForRemoval(const QString &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsfilesystemwatcherengine.html

    Parameters
    ----------

    a0 : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWindowsFileSystemWatcherEngine::driveLockForRemoval(const
    #      QString &a0)
    self.uglySide.call(
        'ritual_ZN31QWindowsFileSystemWatcherEngine19driveLockForRemovalERK'
        '7QString',
        a0,
    )

  @overload(str)
  def driveLockForRemovalFailed(self, a0: str) -> None:
    """
    Calls Qt's 'void
    QWindowsFileSystemWatcherEngine::driveLockForRemovalFailed(const QString
    &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsfilesystemwatcherengine.html

    Parameters
    ----------

    a0 : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWindowsFileSystemWatcherEngine::driveLockForRemovalFailed(const
    #      QString &a0)
    self.uglySide.call(
        'ritual_ZN31QWindowsFileSystemWatcherEngine25driveLockForRemovalFai'
        'ledERK7QString',
        a0,
    )

  @overload(str)
  def driveRemoved(self, a0: str) -> None:
    """
    Calls Qt's 'void QWindowsFileSystemWatcherEngine::driveRemoved(const
    QString &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsfilesystemwatcherengine.html#driveRemoved

    Parameters
    ----------

    a0 : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWindowsFileSystemWatcherEngine::driveRemoved(const QString &a0)
    self.uglySide.call(
        'ritual_ZN31QWindowsFileSystemWatcherEngine12driveRemovedERK7QStrin'
        'g',
        a0,
    )
