"""
QDirPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qdir_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QDirPrivate to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QDir, QDirListing, QList, QSharedData, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QChar, QFileInfo
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QChar = WAIT['QChar']
  QFileInfo = WAIT['QFileInfo']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDirPrivate(QSharedData):
  """
  The cute side of Qt's QDirPrivate: a plain Python object standing in front
  of one C++ QDirPrivate.

  It is built on the cute 'QSharedData', as Qt's QDirPrivate is built on Qt's
  QSharedData, and has everything that class has.

  C++ hands a QDirPrivate around as a copy, so every C++ QDirPrivate behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDirPrivate that has a ritual and that Python can
  call so far, 6 names in all: 'toDirListingFlags',
  'checkNonDirListingFlags', 'initFileLists', 'sortFileList',
  'getFilterSepChar', 'splitFilters'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QDirPrivate that Python can read
  are attributes, 4 in all: 'nameFilters', 'sort', 'filters', 'dirEntry'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDirPrivate::~QDirPrivate()': the destructor: Python removes its
    C++ QDirPrivate by it, and has no other use for it.

  What has no ritual
  ------------------

  5 of the 13 functions Qt declares: 3 leans on 'QFileSystemEntry; 2 leans on
  'QFileSystemEngine.

  What to expect
  --------------

  - The C++ QDirPrivate is created at the first use, not by
    'QDirPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDirPrivate back gives a copy the ritual made for
    Python, in a new cute QDirPrivate.
  - Each name of Qt's QDirPrivate that has no cute function yet,
    'clearCache', 'exists', 'resolveAbsoluteEntry', 'setPath', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QDirPrivate, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class MetaDataClearing(CuteNum):
    """
    The enum 'QDirPrivate::MetaDataClearing' of Qt, with the 2 names Qt gives
    in it.
    """

    KeepMetaData = Kee[int](0)
    IncludingMetaData = Kee[int](1)

  class PathNormalization(CuteFlags):
    """
    The flags enum 'QDirPrivate::PathNormalization' of Qt, with the 3 names
    Qt gives in it. Qt names the type of its combinations
    'QDirPrivate::PathNormalizations'.
    """

    DefaultNormalization = 0x0
    UrlNormalizationMode = 0x1
    RemotePath = 0x2

  PathNormalizations = PathNormalization

  #  The classes Qt writes inside QDirPrivate, each a class in here as in
  #  C++.

  class FileCache(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDirPrivate::FileCache: a plain Python object
    standing in front of one C++ QDirPrivate::FileCache.

    What exists
    -----------

    No function of Qt's QDirPrivate::FileCache yet. It can be made from
    Python, in 1 way; see '__init__'. The data members of Qt's
    QDirPrivate::FileCache that Python can read are attributes, 4 in all:
    'files', 'fileInfos', 'absoluteDirEntry', 'metaData'; see the section
    'NAMESPACE'.

    What to expect
    --------------

    - The C++ QDirPrivate::FileCache is created at the first use, not by
      'QDirPrivate::FileCache(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QDirPrivate::FileCache.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDirPrivate::FileCache'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDirPrivate::FileCache, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    files = Field()
    fileInfos = Field()
    absoluteDirEntry = Field()
    metaData = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @files.GET
    def _getFiles(self) -> QStringList:
      """
      Reads Qt's data member 'QStringList QDirPrivate::FileCache::files' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QDirPrivate::FileCache. It keeps this object
      alive while it is held.
      """
      #  reads the data member QStringList QDirPrivate::FileCache::files
      address = self.uglySide.call(
          'ritual_get_11QDirPrivate9FileCache5files',
      )
      return QStringList._cuteInside(address, self)

    @fileInfos.GET
    def _getFileInfos(self) -> QList[QFileInfo]:
      """
      Reads Qt's data member 'QFileInfoList
      QDirPrivate::FileCache::fileInfos' in place: what it gives stands for
      the member itself, and a change made through it changes this
      QDirPrivate::FileCache. It keeps this object alive while it is held.
      """
      #  reads the data member QFileInfoList
      #      QDirPrivate::FileCache::fileInfos
      address = self.uglySide.call(
          'ritual_get_11QDirPrivate9FileCache9fileInfos',
      )
      from . import QFileInfo
      return QList[QFileInfo]._cuteInside(address, self)

    @absoluteDirEntry.GET
    def _getAbsoluteDirEntry(self) -> QFileSystemEntry:
      """
      Reads Qt's data member 'QFileSystemEntry
      QDirPrivate::FileCache::absoluteDirEntry' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QDirPrivate::FileCache. It keeps this object alive while it is held.
      """
      #  reads the data member QFileSystemEntry
      #      QDirPrivate::FileCache::absoluteDirEntry
      address = self.uglySide.call(
          'ritual_get_11QDirPrivate9FileCache16absoluteDirEntry',
      )
      from . import QFileSystemEntry
      return QFileSystemEntry._cuteInside(address, self)

    @metaData.GET
    def _getMetaData(self) -> QFileSystemMetaData:
      """
      Reads Qt's data member 'QFileSystemMetaData
      QDirPrivate::FileCache::metaData' in place: what it gives stands for
      the member itself, and a change made through it changes this
      QDirPrivate::FileCache. It keeps this object alive while it is held.
      """
      #  reads the data member QFileSystemMetaData
      #      QDirPrivate::FileCache::metaData
      address = self.uglySide.call(
          'ritual_get_11QDirPrivate9FileCache8metaData',
      )
      from . import QFileSystemMetaData
      return QFileSystemMetaData._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @files.SET
    def _setFiles(self, value: QStringList) -> None:
      """
      Writes Qt's data member 'QStringList QDirPrivate::FileCache::files'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QStringList(value)
      if not isinstance(value, QStringList):
        raise TypeException('files', value, QStringList)
      #  writes the data member QStringList QDirPrivate::FileCache::files
      self.uglySide.call(
          'ritual_set_11QDirPrivate9FileCache5files', self._valueOf(value),
      )

    @fileInfos.SET
    def _setFileInfos(self, value: QList[QFileInfo]) -> None:
      """
      Writes Qt's data member 'QFileInfoList
      QDirPrivate::FileCache::fileInfos'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from . import QFileInfo
      if isinstance(value, (list, tuple)):
        value = QList[QFileInfo](value)
      if not isinstance(value, QList[QFileInfo]):
        raise TypeException('fileInfos', value, QList[QFileInfo])
      #  writes the data member QFileInfoList
      #      QDirPrivate::FileCache::fileInfos
      self.uglySide.call(
          'ritual_set_11QDirPrivate9FileCache9fileInfos',
          self._valueOf(value),
      )

    @absoluteDirEntry.SET
    def _setAbsoluteDirEntry(self, value: QFileSystemEntry) -> None:
      """
      Writes Qt's data member 'QFileSystemEntry
      QDirPrivate::FileCache::absoluteDirEntry'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QFileSystemEntry
      if not isinstance(value, QFileSystemEntry):
        raise TypeException('absoluteDirEntry', value, QFileSystemEntry)
      #  writes the data member QFileSystemEntry
      #      QDirPrivate::FileCache::absoluteDirEntry
      self.uglySide.call(
          'ritual_set_11QDirPrivate9FileCache16absoluteDirEntry',
          self._valueOf(value),
      )

    @metaData.SET
    def _setMetaData(self, value: QFileSystemMetaData) -> None:
      """
      Writes Qt's data member 'QFileSystemMetaData
      QDirPrivate::FileCache::metaData'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from . import QFileSystemMetaData
      if not isinstance(value, QFileSystemMetaData):
        raise TypeException('metaData', value, QFileSystemMetaData)
      #  writes the data member QFileSystemMetaData
      #      QDirPrivate::FileCache::metaData
      self.uglySide.call(
          'ritual_set_11QDirPrivate9FileCache8metaData',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QDirPrivate::FileCache::FileCache()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirprivate-filecache.html#FileCache
      """
      #  QDirPrivate::FileCache::FileCache()
      self._noteCreation(QDirPrivate.FileCache, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QDirPrivate9FileCacheC1Ev',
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
  @overload(QDir.Filters)
  def toDirListingFlags(filters: QDir.Filters) -> QDirListing.IteratorFlags:
    """
    Calls Qt's 'QDirListing::IteratorFlags
    QDirPrivate::toDirListingFlags(QDir::Filters filters)'.

    Qt's own words: https://doc.qt.io/qt-6/qdirprivate.html#toDirListingFlags

    Parameters
    ----------

    filters : QDir.Filters
      Passed on as its number.

    Returns
    -------

    QDirListing.IteratorFlags
      The value standing for the combination Qt gave back.
    """
    #  QDirListing::IteratorFlags
    #      QDirPrivate::toDirListingFlags(QDir::Filters filters)
    return QDirListing.IteratorFlags(Rituals.callFrom(
        'QtCore',
        'ritual_ZN11QDirPrivate17toDirListingFlagsE6QFlagsIN4QDir6FilterEE',
        filters.value,
    ))

  @staticmethod
  @overload(QDirListing.DirEntry, QDir.Filters)
  def checkNonDirListingFlags(
      dirEntry: QDirListing.DirEntry,
      filters: QDir.Filters,
  ) -> bool:
    """
    Calls Qt's 'bool QDirPrivate::checkNonDirListingFlags(const
    QDirListing::DirEntry &dirEntry, QDir::Filters filters)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdirprivate.html#checkNonDirListingFlags

    Parameters
    ----------

    dirEntry : QDirListing.DirEntry
      Passed on as a value: Qt reads the C++ QDirListing::DirEntry, which
      stays Python's own.

    filters : QDir.Filters
      Passed on as its number.
    """
    #  bool QDirPrivate::checkNonDirListingFlags(const QDirListing::DirEntry
    #      &dirEntry, QDir::Filters filters)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN11QDirPrivate23checkNonDirListingFlagsERKN11QDirListing8D'
        'irEntryE6QFlagsIN4QDir6FilterEE',
        CuteMixin._valueOf(dirEntry), filters.value,
    )

  @staticmethod
  @overload(QDir.SortFlags, QList[QFileInfo], int, int)
  @overload(QDir.SortFlags, QList[QFileInfo], int, NoneType)
  @overload(QDir.SortFlags, QList[QFileInfo], NoneType, int)
  @overload(QDir.SortFlags, QList[QFileInfo], NoneType, NoneType)
  def sortFileList(
      sort: QDir.SortFlags,
      l: QList[QFileInfo],
      names: Optional[int],
      infos: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QDirPrivate::sortFileList(QDir::SortFlags a0, const
    QFileInfoList &a1, QStringList *a2, QFileInfoList *a3)'.

    Qt's own words: https://doc.qt.io/qt-6/qdirprivate.html#sortFileList

    Parameters
    ----------

    sort : QDir.SortFlags
      Passed on as its number.

    l : QList[QFileInfo]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    names : Optional[int]
      The address of a 'QStringList', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    infos : Optional[int]
      The address of a 'QFileInfoList', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.
    """
    #  void QDirPrivate::sortFileList(QDir::SortFlags a0, const QFileInfoList
    #      &a1, QStringList *a2, QFileInfoList *a3)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN11QDirPrivate12sortFileListE6QFlagsIN4QDir8SortFlagEERK5Q'
        'ListI9QFileInfoEPS4_I7QStringEPS6_',
        sort.value, CuteMixin._valueOf(l), names, infos,
    )

  @staticmethod
  @overload(str)
  def getFilterSepChar(nameFilter: str) -> QChar:
    """
    Calls Qt's 'QChar QDirPrivate::getFilterSepChar(const QString
    &nameFilter)'.

    Qt's own words: https://doc.qt.io/qt-6/qdirprivate.html#getFilterSepChar

    Parameters
    ----------

    nameFilter : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QChar
      A new cute QChar around the copy Qt gave back. Python owns it.
    """
    #  QChar QDirPrivate::getFilterSepChar(const QString &nameFilter)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN11QDirPrivate16getFilterSepCharERK7QString',
        nameFilter,
    )
    from . import QChar
    return QChar._cuteOwning(address)

  @staticmethod
  @overload(str)
  @overload(str, QChar)
  def splitFilters(
      nameFilter: str,
      sep: Optional[QChar] = None,
  ) -> QStringList:
    """
    Calls Qt's 'QStringList QDirPrivate::splitFilters(const QString
    &nameFilter, QChar sep)'.

    Qt's own words: https://doc.qt.io/qt-6/qdirprivate.html#splitFilters

    Parameters
    ----------

    nameFilter : str
      Passed on as it is: a QString is made of it for the call.

    sep : Optional[QChar]
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
      May be left out, as in Qt: a new 'QChar()' is then passed on.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QDirPrivate::splitFilters(const QString &nameFilter, QChar
    #      sep)
    if sep is None:
      from . import QChar
      sep = QChar()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN11QDirPrivate12splitFiltersERK7QString5QChar',
        nameFilter, CuteMixin._valueOf(sep),
    )
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDirPrivate'

  #  Qt's '~QDirPrivate()'. Naming it makes this a value class: Python owns
  #  every C++ QDirPrivate behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QDirPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDirPrivate, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  nameFilters = Field()
  sort = Field()
  filters = Field()
  dirEntry = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nameFilters.GET
  def _getNameFilters(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QDirPrivate::nameFilters' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QDirPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList QDirPrivate::nameFilters
    address = self.uglySide.call('ritual_get_11QDirPrivate11nameFilters')
    return QStringList._cuteInside(address, self)

  @sort.GET
  def _getSort(self) -> QDir.SortFlags:
    """
    Reads Qt's data member 'QDir::SortFlags QDirPrivate::sort'.
    """
    #  reads the data member QDir::SortFlags QDirPrivate::sort
    return QDir.SortFlags(self.uglySide.call(
        'ritual_get_11QDirPrivate4sort',
    ))

  @filters.GET
  def _getFilters(self) -> QDir.Filters:
    """
    Reads Qt's data member 'QDir::Filters QDirPrivate::filters'.
    """
    #  reads the data member QDir::Filters QDirPrivate::filters
    return QDir.Filters(self.uglySide.call(
        'ritual_get_11QDirPrivate7filters',
    ))

  @dirEntry.GET
  def _getDirEntry(self) -> QFileSystemEntry:
    """
    Reads Qt's data member 'QFileSystemEntry QDirPrivate::dirEntry' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QDirPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QFileSystemEntry QDirPrivate::dirEntry
    address = self.uglySide.call('ritual_get_11QDirPrivate8dirEntry')
    from . import QFileSystemEntry
    return QFileSystemEntry._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nameFilters.SET
  def _setNameFilters(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QDirPrivate::nameFilters'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('nameFilters', value, QStringList)
    #  writes the data member QStringList QDirPrivate::nameFilters
    self.uglySide.call(
        'ritual_set_11QDirPrivate11nameFilters', self._valueOf(value),
    )

  @sort.SET
  def _setSort(self, value: QDir.SortFlags) -> None:
    """
    Writes Qt's data member 'QDir::SortFlags QDirPrivate::sort'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QDir.SortFlags):
      raise TypeException('sort', value, QDir.SortFlags)
    #  writes the data member QDir::SortFlags QDirPrivate::sort
    self.uglySide.call('ritual_set_11QDirPrivate4sort', value.value)

  @filters.SET
  def _setFilters(self, value: QDir.Filters) -> None:
    """
    Writes Qt's data member 'QDir::Filters QDirPrivate::filters'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QDir.Filters):
      raise TypeException('filters', value, QDir.Filters)
    #  writes the data member QDir::Filters QDirPrivate::filters
    self.uglySide.call('ritual_set_11QDirPrivate7filters', value.value)

  @dirEntry.SET
  def _setDirEntry(self, value: QFileSystemEntry) -> None:
    """
    Writes Qt's data member 'QFileSystemEntry QDirPrivate::dirEntry'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QFileSystemEntry
    if not isinstance(value, QFileSystemEntry):
      raise TypeException('dirEntry', value, QFileSystemEntry)
    #  writes the data member QFileSystemEntry QDirPrivate::dirEntry
    self.uglySide.call(
        'ritual_set_11QDirPrivate8dirEntry', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDirPrivate:
    """
    Gives a new QDirPrivate made by Qt's copy constructor: a C++ QDirPrivate
    of its own, which Python owns, holding what this one holds.
    """
    return QDirPrivate(self)

  def __deepcopy__(self, memo: dict) -> QDirPrivate:
    """As '__copy__': C++ copies a QDirPrivate whole."""
    return QDirPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, copy: QDirPrivate) -> None:
    """
    Notes what was given, for Qt's 'QDirPrivate::QDirPrivate(const
    QDirPrivate &copy)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdirprivate.html#QDirPrivate

    Parameters
    ----------

    copy : QDirPrivate
      Passed on as a value: Qt reads the C++ QDirPrivate, which stays
      Python's own.
    """
    #  QDirPrivate::QDirPrivate(const QDirPrivate &copy)
    self._noteCreation(QDirPrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QDirPrivateC1ERKS_', self._valueOf(copy),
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

  @overload(QDir)
  def initFileLists(self, dir: QDir) -> None:
    """
    Calls Qt's 'void QDirPrivate::initFileLists(const QDir &dir) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdirprivate.html#initFileLists

    Parameters
    ----------

    dir : QDir
      Passed on as a value: Qt reads the C++ QDir, which stays Python's own.
    """
    #  void QDirPrivate::initFileLists(const QDir &dir) const
    self.uglySide.call(
        'ritual_ZNK11QDirPrivate13initFileListsERK4QDir', self._valueOf(dir),
    )

  @staticmethod
  def clearCache(*__, **_) -> Never:
    """
    Qt's 'void QDirPrivate::clearCache(MetaDataClearing mode)': leans on
    'QFileSystemEngine::fillMetaData(QFileSystemEntry const&,
    QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QDirPrivate.clearCache' has no cute function yet. Qt's 'void "
        "QDirPrivate::clearCache(MetaDataClearing mode)': leans on "
        "'QFileSystemEngine::fillMetaData(QFileSystemEntry const&, "
        "QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def exists(*__, **_) -> Never:
    """
    Qt's 'bool QDirPrivate::exists() const': leans on
    'QFileSystemEngine::fillMetaData(QFileSystemEntry const&,
    QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QDirPrivate.exists' has no cute function yet. Qt's 'bool "
        "QDirPrivate::exists() const': leans on "
        "'QFileSystemEngine::fillMetaData(QFileSystemEntry const&, "
        "QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def resolveAbsoluteEntry(*__, **_) -> Never:
    """
    Qt's 'QString QDirPrivate::resolveAbsoluteEntry() const': leans on
    'QFileSystemEntry::QFileSystemEntry(QString const&,
    QFileSystemEntry::FromInternalPath)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDirPrivate.resolveAbsoluteEntry' has no cute function yet. Qt's "
        "'QString QDirPrivate::resolveAbsoluteEntry() const': leans on "
        "'QFileSystemEntry::QFileSystemEntry(QString const&, "
        "QFileSystemEntry::FromInternalPath)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def setPath(*__, **_) -> Never:
    """
    Qt's 'void QDirPrivate::setPath(const QString &path)': leans on
    'QFileSystemEntry::QFileSystemEntry(QString const&,
    QFileSystemEntry::FromInternalPath)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDirPrivate.setPath' has no cute function yet. Qt's 'void "
        "QDirPrivate::setPath(const QString &path)': leans on "
        "'QFileSystemEntry::QFileSystemEntry(QString const&, "
        "QFileSystemEntry::FromInternalPath)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")
