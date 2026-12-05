"""
QPollingFileSystemWatcherEngine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qfilesystemwatcher_polling_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QPollingFileSystemWatcherEngine to be private: it declares the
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
from . import QFileDevice, QFileSystemWatcherEngine, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QFileInfo, QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPollingFileSystemWatcherEngine(QFileSystemWatcherEngine):
  """
  The cute side of Qt's QPollingFileSystemWatcherEngine: a plain Python
  object standing in front of one C++ QPollingFileSystemWatcherEngine.

  It is built on the cute 'QFileSystemWatcherEngine', as Qt's
  QPollingFileSystemWatcherEngine is built on Qt's QFileSystemWatcherEngine,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QPollingFileSystemWatcherEngine that has a ritual
  and that Python can call so far, 3 names in all: 'metaObject', 'addPaths',
  'removePaths'. None can be made from Python: one comes out of a function of
  another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QPollingFileSystemWatcherEngine::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int QPollingFileSystemWatcherEngine::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  5 of the 10 functions Qt declares: 2 not a gap; 1 leans on
  'QPollingFileSystemWatcherEngine; 1 leans on 'vtable for
  QFileSystemWatcherEngine', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken; 1 leans on
  'QFileSystemWatcherEngine.

  What to expect
  --------------

  - The C++ QPollingFileSystemWatcherEngine is created at the first use, not
    by 'QPollingFileSystemWatcherEngine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPollingFileSystemWatcherEngine.
  - Qt tells when it has removed the C++ QPollingFileSystemWatcherEngine.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QPollingFileSystemWatcherEngine that has no cute
    function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QPollingFileSystemWatcherEngine, each a
  #  class in here as in C++.

  class FileInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QPollingFileSystemWatcherEngine::FileInfo: a plain
    Python object standing in front of one C++
    QPollingFileSystemWatcherEngine::FileInfo.

    C++ hands a QPollingFileSystemWatcherEngine::FileInfo around as a copy,
    so every C++ QPollingFileSystemWatcherEngine::FileInfo behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QPollingFileSystemWatcherEngine::FileInfo that has
    a ritual and that Python can call so far, 2 names in all: 'dirEntryList',
    '__ne__'. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QPollingFileSystemWatcherEngine::FileInfo that Python can
    read are attributes, 5 in all: 'ownerId', 'groupId', 'permissions',
    'lastModified', 'entries'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'FileInfo
      &QPollingFileSystemWatcherEngine::FileInfo::operator=(const QFileInfo
      &fileInfo)': assignment: Python binds a name and has no operator for
      it.
    - Qt's 'QPollingFileSystemWatcherEngine::FileInfo::~FileInfo()': the
      destructor: Python removes its C++
      QPollingFileSystemWatcherEngine::FileInfo by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QPollingFileSystemWatcherEngine::FileInfo is created at the
      first use, not by 'QPollingFileSystemWatcherEngine::FileInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QPollingFileSystemWatcherEngine::FileInfo back
      gives a copy the ritual made for Python, in a new cute
      QPollingFileSystemWatcherEngine::FileInfo.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QFileInfo = WAIT['QFileInfo']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(QFileInfo)
    def dirEntryList(fileInfo: QFileInfo) -> QStringList:
      """
      Calls Qt's 'QStringList
      QPollingFileSystemWatcherEngine::FileInfo::dirEntryList(const QFileInfo
      &fileInfo)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qpollingfilesystemwatcherengine-fileinfo.html

      Parameters
      ----------

      fileInfo : QFileInfo
        Passed on as a value: Qt reads the C++ QFileInfo, which stays
        Python's own.

      Returns
      -------

      QStringList
        A new cute list around the copy Qt gave back. Python owns it.
      """
      #  QStringList
      #      QPollingFileSystemWatcherEngine::FileInfo::dirEntryList(const
      #      QFileInfo &fileInfo)
      address = Rituals.callFrom(
          'QtCore',
          'ritual_ZN31QPollingFileSystemWatcherEngine8FileInfo12dirEntryLis'
          'tERK9QFileInfo',
          CuteMixin._valueOf(fileInfo),
      )
      return QStringList._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QPollingFileSystemWatcherEngine::FileInfo'

    #  What C++ makes a QPollingFileSystemWatcherEngine::FileInfo of,
    #  unasked, where a QPollingFileSystemWatcherEngine::FileInfo is taken:
    #  the one argument of each constructor Qt does not declare 'explicit'. A
    #  call given one of these where a
    #  QPollingFileSystemWatcherEngine::FileInfo is taken makes one of it;
    #  see 'CuteSpace'.
    __implicit_from__ = ('QFileInfo',)

    #  Qt's '~QPollingFileSystemWatcherEngine::FileInfo()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QPollingFileSystemWatcherEngine::FileInfo behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN31QPollingFileSystemWatcherEngine8FileInfoD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QPollingFileSystemWatcherEngine::FileInfo,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    ownerId = Field()
    groupId = Field()
    permissions = Field()
    lastModified = Field()
    entries = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @ownerId.GET
    def _getOwnerId(self) -> int:
      """
      Reads Qt's data member 'uint
      QPollingFileSystemWatcherEngine::FileInfo::ownerId'.
      """
      #  reads the data member uint
      #      QPollingFileSystemWatcherEngine::FileInfo::ownerId
      return self.uglySide.call(
          'ritual_get_31QPollingFileSystemWatcherEngine8FileInfo7ownerId',
      )

    @groupId.GET
    def _getGroupId(self) -> int:
      """
      Reads Qt's data member 'uint
      QPollingFileSystemWatcherEngine::FileInfo::groupId'.
      """
      #  reads the data member uint
      #      QPollingFileSystemWatcherEngine::FileInfo::groupId
      return self.uglySide.call(
          'ritual_get_31QPollingFileSystemWatcherEngine8FileInfo7groupId',
      )

    @permissions.GET
    def _getPermissions(self) -> QFileDevice.Permissions:
      """
      Reads Qt's data member 'QFile::Permissions
      QPollingFileSystemWatcherEngine::FileInfo::permissions'.
      """
      #  reads the data member QFile::Permissions
      #      QPollingFileSystemWatcherEngine::FileInfo::permissions
      return QFileDevice.Permissions(self.uglySide.call(
          'ritual_get_31QPollingFileSystemWatcherEngine8FileInfo11permissio'
          'ns',
      ))

    @lastModified.GET
    def _getLastModified(self) -> QDateTime:
      """
      Reads Qt's data member 'QDateTime
      QPollingFileSystemWatcherEngine::FileInfo::lastModified' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QPollingFileSystemWatcherEngine::FileInfo. It keeps this
      object alive while it is held.
      """
      #  reads the data member QDateTime
      #      QPollingFileSystemWatcherEngine::FileInfo::lastModified
      address = self.uglySide.call(
          'ritual_get_31QPollingFileSystemWatcherEngine8FileInfo12lastModif'
          'ied',
      )
      from . import QDateTime
      return QDateTime._cuteInside(address, self)

    @entries.GET
    def _getEntries(self) -> QStringList:
      """
      Reads Qt's data member 'QStringList
      QPollingFileSystemWatcherEngine::FileInfo::entries' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QPollingFileSystemWatcherEngine::FileInfo. It keeps this
      object alive while it is held.
      """
      #  reads the data member QStringList
      #      QPollingFileSystemWatcherEngine::FileInfo::entries
      address = self.uglySide.call(
          'ritual_get_31QPollingFileSystemWatcherEngine8FileInfo7entries',
      )
      return QStringList._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @ownerId.SET
    def _setOwnerId(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QPollingFileSystemWatcherEngine::FileInfo::ownerId'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('ownerId', value, int)
      #  writes the data member uint
      #      QPollingFileSystemWatcherEngine::FileInfo::ownerId
      self.uglySide.call(
          'ritual_set_31QPollingFileSystemWatcherEngine8FileInfo7ownerId',
          value,
      )

    @groupId.SET
    def _setGroupId(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QPollingFileSystemWatcherEngine::FileInfo::groupId'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('groupId', value, int)
      #  writes the data member uint
      #      QPollingFileSystemWatcherEngine::FileInfo::groupId
      self.uglySide.call(
          'ritual_set_31QPollingFileSystemWatcherEngine8FileInfo7groupId',
          value,
      )

    @permissions.SET
    def _setPermissions(self, value: QFileDevice.Permissions) -> None:
      """
      Writes Qt's data member 'QFile::Permissions
      QPollingFileSystemWatcherEngine::FileInfo::permissions'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QFileDevice.Permissions):
        raise TypeException('permissions', value, QFileDevice.Permissions)
      #  writes the data member QFile::Permissions
      #      QPollingFileSystemWatcherEngine::FileInfo::permissions
      self.uglySide.call(
          'ritual_set_31QPollingFileSystemWatcherEngine8FileInfo11permissio'
          'ns',
          value.value,
      )

    @lastModified.SET
    def _setLastModified(self, value: QDateTime) -> None:
      """
      Writes Qt's data member 'QDateTime
      QPollingFileSystemWatcherEngine::FileInfo::lastModified'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from . import QDateTime
      if not isinstance(value, QDateTime):
        raise TypeException('lastModified', value, QDateTime)
      #  writes the data member QDateTime
      #      QPollingFileSystemWatcherEngine::FileInfo::lastModified
      self.uglySide.call(
          'ritual_set_31QPollingFileSystemWatcherEngine8FileInfo12lastModif'
          'ied',
          self._valueOf(value),
      )

    @entries.SET
    def _setEntries(self, value: QStringList) -> None:
      """
      Writes Qt's data member 'QStringList
      QPollingFileSystemWatcherEngine::FileInfo::entries'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QStringList(value)
      if not isinstance(value, QStringList):
        raise TypeException('entries', value, QStringList)
      #  writes the data member QStringList
      #      QPollingFileSystemWatcherEngine::FileInfo::entries
      self.uglySide.call(
          'ritual_set_31QPollingFileSystemWatcherEngine8FileInfo7entries',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> FileInfo:
      """
      Gives a new QPollingFileSystemWatcherEngine::FileInfo made by Qt's copy
      constructor: a C++ QPollingFileSystemWatcherEngine::FileInfo of its
      own, which Python owns, holding what this one holds.
      """
      return QPollingFileSystemWatcherEngine.FileInfo(self)

    def __deepcopy__(self, memo: dict) -> FileInfo:
      """As '__copy__': C++ copies a QPollingFileSystemWatcherEngine::FileInfo whole."""
      return QPollingFileSystemWatcherEngine.FileInfo(self)

    @overload(QFileInfo)
    def __ne__(self, fileInfo: QFileInfo) -> bool:
      """
      Calls Qt's 'bool
      QPollingFileSystemWatcherEngine::FileInfo::operator!=(const QFileInfo
      &fileInfo) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qpollingfilesystemwatcherengine-fileinfo.html

      Parameters
      ----------

      fileInfo : QFileInfo
        Passed on as a value: Qt reads the C++ QFileInfo, which stays
        Python's own.
      """
      #  bool QPollingFileSystemWatcherEngine::FileInfo::operator!=(const
      #      QFileInfo &fileInfo) const
      return self.uglySide.call(
          'ritual_ZNK31QPollingFileSystemWatcherEngine8FileInfoneERK9QFileI'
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

    @overload(QFileInfo)
    def __init__(self, fileInfo: QFileInfo) -> None:
      """
      Notes what was given, for Qt's
      'QPollingFileSystemWatcherEngine::FileInfo::FileInfo(const QFileInfo
      &fileInfo)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qpollingfilesystemwatcherengine-fileinfo.html

      Parameters
      ----------

      fileInfo : QFileInfo
        Passed on as a value: Qt reads the C++ QFileInfo, which stays
        Python's own.
      """
      #  QPollingFileSystemWatcherEngine::FileInfo::FileInfo(const QFileInfo
      #      &fileInfo)
      self._noteCreation(
          QPollingFileSystemWatcherEngine.FileInfo, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN31QPollingFileSystemWatcherEngine8FileInfoC1ERK9QFi'
              'leInfo',
              self._valueOf(fileInfo),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QPollingFileSystemWatcherEngine.FileInfo,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QPollingFileSystemWatcherEngine::FileInfo::FileInfo(const
      QPollingFileSystemWatcherEngine::FileInfo &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qpollingfilesystemwatcherengine-fileinfo.html

      Parameters
      ----------

      other : QPollingFileSystemWatcherEngine.FileInfo
        Passed on as a value: Qt reads the C++
        QPollingFileSystemWatcherEngine::FileInfo, which stays Python's own.
      """
      #  QPollingFileSystemWatcherEngine::FileInfo::FileInfo(const
      #      QPollingFileSystemWatcherEngine::FileInfo &other)
      self._noteCreation(
          QPollingFileSystemWatcherEngine.FileInfo, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN31QPollingFileSystemWatcherEngine8FileInfoC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPollingFileSystemWatcherEngine'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QPollingFileSystemWatcherEngine::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpollingfilesystemwatcherengine.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QPollingFileSystemWatcherEngine::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK31QPollingFileSystemWatcherEngine10metaObjectEv',
    )
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's
    'QPollingFileSystemWatcherEngine::QPollingFileSystemWatcherEngine(QObject
    *parent)': leans on 'vtable for QFileSystemWatcherEngine', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QPollingFileSystemWatcherEngine.__init__' has no cute function "
        "yet. Qt's "
        "'QPollingFileSystemWatcherEngine::QPollingFileSystemWatcherEngine(Q"
        "Object *parent)': leans on 'vtable for QFileSystemWatcherEngine', "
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
    Calls Qt's 'QStringList QPollingFileSystemWatcherEngine::addPaths(const
    QStringList &paths, QStringList *files, QStringList *directories)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpollingfilesystemwatcherengine.html#addPaths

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
    #  QStringList QPollingFileSystemWatcherEngine::addPaths(const
    #      QStringList &paths, QStringList *files, QStringList *directories)
    address = self.uglySide.call(
        'ritual_ZN31QPollingFileSystemWatcherEngine8addPathsERK5QListI7QStr'
        'ingEPS2_S5_',
        self._valueOf(paths), files, directories,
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
    QPollingFileSystemWatcherEngine::removePaths(const QStringList &paths,
    QStringList *files, QStringList *directories)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpollingfilesystemwatcherengine.html#removePaths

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
    #  QStringList QPollingFileSystemWatcherEngine::removePaths(const
    #      QStringList &paths, QStringList *files, QStringList *directories)
    ritual = (
        'ritual_ZN31QPollingFileSystemWatcherEngine11removePathsERK5QListI7'
        'QStringEPS2_S5_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN31QPollingFileSystemWatcherEngine11removePathsERK5Q'
          'ListI7QStringEPS2_S5_')
    address = self.uglySide.call(
        ritual, self._valueOf(paths), files, directories,
    )
    return QStringList._cuteOwning(address)
