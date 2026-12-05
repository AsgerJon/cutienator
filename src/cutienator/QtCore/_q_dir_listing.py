"""
QDirListing binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qdirlisting.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from . import QFileDevice, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QDateTime, QFileInfo, QTimeZone

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDirListing(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDirListing: a plain Python object standing in front
  of one C++ QDirListing.

  What exists
  -----------

  Every function of Qt's QDirListing that has a ritual and that Python can
  call so far, 8 names in all: 'swap', 'iteratorPath', 'iteratorFlags',
  'nameFilters', 'end', 'cend', 'constEnd', 'next'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QDirListing
  that Python can read are attributes, 1 in all: 'd'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDirListing::QDirListing(QDirListing &&other)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QDirListing &QDirListing::operator=(QDirListing &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QDirListing::~QDirListing()': the destructor: Python never removes
    a C++ QDirListing.
  - Qt's 'const_iterator QDirListing::begin() const': gives an iterator of
    C++, 'QDirListing::const_iterator', which has no cute class: '__iter__'
    goes through the elements where the class has 'at' and 'size'.
  - Qt's 'const_iterator QDirListing::cbegin() const': gives an iterator of
    C++, 'QDirListing::const_iterator', which has no cute class: '__iter__'
    goes through the elements where the class has 'at' and 'size'.
  - Qt's 'const_iterator QDirListing::constBegin() const': gives an iterator
    of C++, 'QDirListing::const_iterator', which has no cute class:
    '__iter__' goes through the elements where the class has 'at' and 'size'.
  - Qt's 'writes the data member QDirListingPrivate * QDirListing::d': a data
    member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  5 of the 21 functions Qt declares: 3 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QDirListing is created at the first use, not by
    'QDirListing(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDirListing.
  - Each name of Qt's QDirListing that has no cute function yet, 'begin',
    'cbegin', 'constBegin', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QDirListing, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class IteratorFlag(CuteFlags, scoped=True):
    """
    The flags enum 'QDirListing::IteratorFlag' of Qt, with the 15 names Qt
    gives in it. Qt names the type of its combinations
    'QDirListing::IteratorFlags'. C++ keeps these names inside the enum, so
    the class that holds the enum does not have them.
    """

    Default = 0x0
    ExcludeFiles = 0x4
    ExcludeDirs = 0x8
    ExcludeSpecial = 0x10
    ExcludeOther = 0x10
    ResolveSymlinks = 0x20
    FilesOnly = 0x18
    DirsOnly = 0x14
    IncludeHidden = 0x40
    IncludeDotAndDotDot = 0x80
    CaseSensitive = 0x100
    Recursive = 0x400
    FollowDirSymlinks = 0x800
    IncludeBrokenSymlinks = 0x1000
    NoNameFiltersForDirs = 0x40000

  IteratorFlags = IteratorFlag

  #  The classes Qt writes inside QDirListing, each a class in here as in
  #  C++.

  class DirEntry(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDirListing::DirEntry: a plain Python object
    standing in front of one C++ QDirListing::DirEntry.

    C++ hands a QDirListing::DirEntry around as a copy, so every C++
    QDirListing::DirEntry behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QDirListing::DirEntry that has a ritual and that
    Python can call so far, 25 names in all: 'fileName', 'baseName',
    'completeBaseName', 'suffix', 'bundleName', 'completeSuffix', 'filePath',
    'isDir', 'isFile', 'isSymLink', 'exists', 'isHidden', 'isReadable',
    'isWritable', 'isExecutable', 'fileInfo', 'canonicalFilePath',
    'absoluteFilePath', 'absolutePath', 'size', 'birthTime',
    'metadataChangeTime', 'lastModified', 'lastRead', 'fileTime'. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QDirListing::DirEntry that Python can read are attributes, 1 in all:
    'dirListPtr'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDirListing::DirEntry::~DirEntry()': the destructor: Python
      removes its C++ QDirListing::DirEntry by it, and has no other use for
      it.
    - Qt's 'writes the data member QDirListingPrivate *
      QDirListing::DirEntry::dirListPtr': a data member of a type Python has
      no way to hand over yet.

    What to expect
    --------------

    - The C++ QDirListing::DirEntry is created at the first use, not by
      'QDirListing::DirEntry(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDirListing::DirEntry back gives a copy the ritual
      made for Python, in a new cute QDirListing::DirEntry.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QTimeZone = WAIT['QTimeZone']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDirListing::DirEntry'

    #  Qt's '~QDirListing::DirEntry()'. Naming it makes this a value class:
    #  Python owns every C++ QDirListing::DirEntry behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QDirListing8DirEntryD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDirListing::DirEntry, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    dirListPtr = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @dirListPtr.GET
    def _getDirListPtr(self) -> Optional[int]:
      """
      Reads Qt's data member 'QDirListingPrivate *
      QDirListing::DirEntry::dirListPtr'.
      """
      #  reads the data member QDirListingPrivate *
      #      QDirListing::DirEntry::dirListPtr
      return self.uglySide.call(
          'ritual_get_11QDirListing8DirEntry10dirListPtr',
      )

    def fileName(self) -> str:
      """
      Calls Qt's 'QString QDirListing::DirEntry::fileName() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#fileName

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QDirListing::DirEntry::fileName() const
      return self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry8fileNameEv',
      )

    def baseName(self) -> str:
      """
      Calls Qt's 'QString QDirListing::DirEntry::baseName() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#baseName

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QDirListing::DirEntry::baseName() const
      return self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry8baseNameEv',
      )

    def completeBaseName(self) -> str:
      """
      Calls Qt's 'QString QDirListing::DirEntry::completeBaseName() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#completeBaseName

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QDirListing::DirEntry::completeBaseName() const
      return self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry16completeBaseNameEv',
      )

    def suffix(self) -> str:
      """
      Calls Qt's 'QString QDirListing::DirEntry::suffix() const'.

      Qt's own words: https://doc.qt.io/qt-6/qdirlisting-direntry.html#suffix

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QDirListing::DirEntry::suffix() const
      return self.uglySide.call('ritual_ZNK11QDirListing8DirEntry6suffixEv')

    def bundleName(self) -> str:
      """
      Calls Qt's 'QString QDirListing::DirEntry::bundleName() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#bundleName

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QDirListing::DirEntry::bundleName() const
      return self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry10bundleNameEv',
      )

    def completeSuffix(self) -> str:
      """
      Calls Qt's 'QString QDirListing::DirEntry::completeSuffix() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#completeSuffix

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QDirListing::DirEntry::completeSuffix() const
      return self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry14completeSuffixEv',
      )

    def filePath(self) -> str:
      """
      Calls Qt's 'QString QDirListing::DirEntry::filePath() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#filePath

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QDirListing::DirEntry::filePath() const
      return self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry8filePathEv',
      )

    def isDir(self) -> bool:
      """
      Calls Qt's 'bool QDirListing::DirEntry::isDir() const'.

      Qt's own words: https://doc.qt.io/qt-6/qdirlisting-direntry.html#isDir
      """
      #  bool QDirListing::DirEntry::isDir() const
      return self.uglySide.call('ritual_ZNK11QDirListing8DirEntry5isDirEv')

    def isFile(self) -> bool:
      """
      Calls Qt's 'bool QDirListing::DirEntry::isFile() const'.

      Qt's own words: https://doc.qt.io/qt-6/qdirlisting-direntry.html#isFile
      """
      #  bool QDirListing::DirEntry::isFile() const
      return self.uglySide.call('ritual_ZNK11QDirListing8DirEntry6isFileEv')

    def isSymLink(self) -> bool:
      """
      Calls Qt's 'bool QDirListing::DirEntry::isSymLink() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#isSymLink
      """
      #  bool QDirListing::DirEntry::isSymLink() const
      return self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry9isSymLinkEv',
      )

    def exists(self) -> bool:
      """
      Calls Qt's 'bool QDirListing::DirEntry::exists() const'.

      Qt's own words: https://doc.qt.io/qt-6/qdirlisting-direntry.html#exists
      """
      #  bool QDirListing::DirEntry::exists() const
      return self.uglySide.call('ritual_ZNK11QDirListing8DirEntry6existsEv')

    def isHidden(self) -> bool:
      """
      Calls Qt's 'bool QDirListing::DirEntry::isHidden() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#isHidden
      """
      #  bool QDirListing::DirEntry::isHidden() const
      return self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry8isHiddenEv',
      )

    def isReadable(self) -> bool:
      """
      Calls Qt's 'bool QDirListing::DirEntry::isReadable() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#isReadable
      """
      #  bool QDirListing::DirEntry::isReadable() const
      return self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry10isReadableEv',
      )

    def isWritable(self) -> bool:
      """
      Calls Qt's 'bool QDirListing::DirEntry::isWritable() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#isWritable
      """
      #  bool QDirListing::DirEntry::isWritable() const
      return self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry10isWritableEv',
      )

    def isExecutable(self) -> bool:
      """
      Calls Qt's 'bool QDirListing::DirEntry::isExecutable() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#isExecutable
      """
      #  bool QDirListing::DirEntry::isExecutable() const
      return self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry12isExecutableEv',
      )

    def fileInfo(self) -> QFileInfo:
      """
      Calls Qt's 'QFileInfo QDirListing::DirEntry::fileInfo() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#fileInfo

      Returns
      -------

      QFileInfo
        A new cute QFileInfo around the copy Qt gave back. Python owns it.
      """
      #  QFileInfo QDirListing::DirEntry::fileInfo() const
      address = self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry8fileInfoEv',
      )
      from . import QFileInfo
      return QFileInfo._cuteOwning(address)

    def canonicalFilePath(self) -> str:
      """
      Calls Qt's 'QString QDirListing::DirEntry::canonicalFilePath() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#canonicalFilePath

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QDirListing::DirEntry::canonicalFilePath() const
      return self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry17canonicalFilePathEv',
      )

    def absoluteFilePath(self) -> str:
      """
      Calls Qt's 'QString QDirListing::DirEntry::absoluteFilePath() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#absoluteFilePath

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QDirListing::DirEntry::absoluteFilePath() const
      return self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry16absoluteFilePathEv',
      )

    def absolutePath(self) -> str:
      """
      Calls Qt's 'QString QDirListing::DirEntry::absolutePath() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#absolutePath

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QDirListing::DirEntry::absolutePath() const
      return self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry12absolutePathEv',
      )

    def size(self) -> int:
      """
      Calls Qt's 'qint64 QDirListing::DirEntry::size() const'.

      Qt's own words: https://doc.qt.io/qt-6/qdirlisting-direntry.html#size
      """
      #  qint64 QDirListing::DirEntry::size() const
      return self.uglySide.call('ritual_ZNK11QDirListing8DirEntry4sizeEv')

    @overload(QTimeZone)
    def birthTime(self, tz: QTimeZone) -> QDateTime:
      """
      Calls Qt's 'QDateTime QDirListing::DirEntry::birthTime(const QTimeZone
      &tz) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#birthTime

      Parameters
      ----------

      tz : QTimeZone
        Passed on as a value: Qt reads the C++ QTimeZone, which stays
        Python's own.

      Returns
      -------

      QDateTime
        A new cute QDateTime around the copy Qt gave back. Python owns it.
      """
      #  QDateTime QDirListing::DirEntry::birthTime(const QTimeZone &tz)
      #      const
      address = self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry9birthTimeERK9QTimeZone',
          self._valueOf(tz),
      )
      from . import QDateTime
      return QDateTime._cuteOwning(address)

    @overload(QTimeZone)
    def metadataChangeTime(self, tz: QTimeZone) -> QDateTime:
      """
      Calls Qt's 'QDateTime QDirListing::DirEntry::metadataChangeTime(const
      QTimeZone &tz) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#metadataChangeTime

      Parameters
      ----------

      tz : QTimeZone
        Passed on as a value: Qt reads the C++ QTimeZone, which stays
        Python's own.

      Returns
      -------

      QDateTime
        A new cute QDateTime around the copy Qt gave back. Python owns it.
      """
      #  QDateTime QDirListing::DirEntry::metadataChangeTime(const QTimeZone
      #      &tz) const
      address = self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry18metadataChangeTimeERK9QTimeZon'
          'e',
          self._valueOf(tz),
      )
      from . import QDateTime
      return QDateTime._cuteOwning(address)

    @overload(QTimeZone)
    def lastModified(self, tz: QTimeZone) -> QDateTime:
      """
      Calls Qt's 'QDateTime QDirListing::DirEntry::lastModified(const
      QTimeZone &tz) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#lastModified

      Parameters
      ----------

      tz : QTimeZone
        Passed on as a value: Qt reads the C++ QTimeZone, which stays
        Python's own.

      Returns
      -------

      QDateTime
        A new cute QDateTime around the copy Qt gave back. Python owns it.
      """
      #  QDateTime QDirListing::DirEntry::lastModified(const QTimeZone &tz)
      #      const
      address = self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry12lastModifiedERK9QTimeZone',
          self._valueOf(tz),
      )
      from . import QDateTime
      return QDateTime._cuteOwning(address)

    @overload(QTimeZone)
    def lastRead(self, tz: QTimeZone) -> QDateTime:
      """
      Calls Qt's 'QDateTime QDirListing::DirEntry::lastRead(const QTimeZone
      &tz) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#lastRead

      Parameters
      ----------

      tz : QTimeZone
        Passed on as a value: Qt reads the C++ QTimeZone, which stays
        Python's own.

      Returns
      -------

      QDateTime
        A new cute QDateTime around the copy Qt gave back. Python owns it.
      """
      #  QDateTime QDirListing::DirEntry::lastRead(const QTimeZone &tz) const
      address = self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry8lastReadERK9QTimeZone',
          self._valueOf(tz),
      )
      from . import QDateTime
      return QDateTime._cuteOwning(address)

    @overload(QFileDevice.FileTime, QTimeZone)
    def fileTime(
        self,
        type: QFileDevice.FileTime,
        tz: QTimeZone,
    ) -> QDateTime:
      """
      Calls Qt's 'QDateTime
      QDirListing::DirEntry::fileTime(QFileDevice::FileTime type, const
      QTimeZone &tz) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#fileTime

      Parameters
      ----------

      type : QFileDevice.FileTime
        Passed on as its number.

      tz : QTimeZone
        Passed on as a value: Qt reads the C++ QTimeZone, which stays
        Python's own.

      Returns
      -------

      QDateTime
        A new cute QDateTime around the copy Qt gave back. Python owns it.
      """
      #  QDateTime QDirListing::DirEntry::fileTime(QFileDevice::FileTime
      #      type, const QTimeZone &tz) const
      address = self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry8fileTimeEN11QFileDevice8FileTim'
          'eERK9QTimeZone',
          type.value, self._valueOf(tz),
      )
      from . import QDateTime
      return QDateTime._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DirEntry:
      """
      Gives a new QDirListing::DirEntry made by Qt's copy constructor: a C++
      QDirListing::DirEntry of its own, which Python owns, holding what this
      one holds.
      """
      return QDirListing.DirEntry(self)

    def __deepcopy__(self, memo: dict) -> DirEntry:
      """As '__copy__': C++ copies a QDirListing::DirEntry whole."""
      return QDirListing.DirEntry(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QDirListing::DirEntry::DirEntry()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#DirEntry
      """
      #  QDirListing::DirEntry::DirEntry()
      self._noteCreation(QDirListing.DirEntry, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QDirListing8DirEntryC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QDirListing.DirEntry) -> None:
      """
      Notes what was given, for Qt's 'QDirListing::DirEntry::DirEntry(const
      QDirListing::DirEntry &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#DirEntry

      Parameters
      ----------

      other : QDirListing.DirEntry
        Passed on as a value: Qt reads the C++ QDirListing::DirEntry, which
        stays Python's own.
      """
      #  QDirListing::DirEntry::DirEntry(const QDirListing::DirEntry &other)
      self._noteCreation(QDirListing.DirEntry, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QDirListing8DirEntryC1ERKS0_',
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

  class const_iterator(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDirListing::const_iterator: a plain Python object
    standing in front of one C++ QDirListing::const_iterator.

    What exists
    -----------

    Every function of Qt's QDirListing::const_iterator that has a ritual and
    that Python can call so far, 1 name in all: 'atEnd'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDirListing::const_iterator::const_iterator(const_iterator
      &&a0)': takes a type Python has no way to hand over yet.
    - Qt's 'const_iterator
      &QDirListing::const_iterator::operator=(const_iterator &&a0)':
      assignment: Python binds a name and has no operator for it.
    - Qt's 'pointer QDirListing::const_iterator::operator->() const': an
      operator Python has no name for.
    - Qt's 'const_iterator &QDirListing::const_iterator::operator++()': an
      operator Python has no name for.
    - Qt's 'void QDirListing::const_iterator::operator++(int a0)': an
      operator Python has no name for.
    - Qt's 'bool operator==(const const_iterator &lhs, sentinel a1)': an
      operator between other classes, written inside this one.
    - Qt's 'bool operator!=(const const_iterator &lhs, sentinel a1)': an
      operator between other classes, written inside this one.
    - Qt's 'bool operator==(sentinel a0, const const_iterator &rhs)': an
      operator between other classes, written inside this one.
    - Qt's 'bool operator!=(sentinel a0, const const_iterator &rhs)': an
      operator between other classes, written inside this one.
    - Qt's 'reads the data member DirEntry
      QDirListing::const_iterator::dirEntry': names 'QDirListing::DirEntry',
      which stands beside this class inside 'QDirListing' and cannot be named
      from here.

    What has no ritual
    ------------------

    3 of the 15 functions Qt declares: 2 forbidden; 1 the compiler refuses
    its ritual as it would be written here.

    What to expect
    --------------

    - The C++ QDirListing::const_iterator is created at the first use, not by
      'QDirListing::const_iterator(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QDirListing::const_iterator.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDirListing::const_iterator'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def atEnd(self) -> bool:
      """
      Calls Qt's 'bool QDirListing::const_iterator::atEnd() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-const_iterator.html#atEnd
      """
      #  bool QDirListing::const_iterator::atEnd() const
      return self.uglySide.call(
          'ritual_ZNK11QDirListing14const_iterator5atEndEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
      Notes what was given, for Qt's
      'QDirListing::const_iterator::const_iterator()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-const_iterator.html#const_iterator
      """
      #  QDirListing::const_iterator::const_iterator()
      self._noteCreation(
          QDirListing.const_iterator, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN11QDirListing14const_iteratorC1Ev',
          ))

    @overload(int)
    @overload(NoneType)
    def __init__(self, dp: Optional[int]) -> None:
      """
      Notes what was given, for Qt's
      'QDirListing::const_iterator::const_iterator(QDirListingPrivate *dp)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-const_iterator.html#const_iterator

      Parameters
      ----------

      dp : Optional[int]
        The address of a 'QDirListingPrivate', which no cute class stands
        for, as a number: an int, passed on as it is. None is passed on as no
        address.
      """
      #  QDirListing::const_iterator::const_iterator(QDirListingPrivate *dp)
      self._noteCreation(
          QDirListing.const_iterator, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN11QDirListing14const_iteratorC1EP18QDirListingPriva'
              'te',
              dp,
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

  class sentinel(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDirListing::sentinel: a plain Python object
    standing in front of one C++ QDirListing::sentinel.

    C++ hands a QDirListing::sentinel around as a copy, so every C++
    QDirListing::sentinel behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QDirListing::sentinel that has a ritual and that
    Python can call so far, 2 names in all: '__eq__', '__ne__'. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDirListing::sentinel::~sentinel()': the destructor: Python
      removes its C++ QDirListing::sentinel by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QDirListing::sentinel is created at the first use, not by
      'QDirListing::sentinel(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDirListing::sentinel back gives a copy the ritual
      made for Python, in a new cute QDirListing::sentinel.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDirListing::sentinel'

    #  Qt's '~QDirListing::sentinel()'. Naming it makes this a value class:
    #  Python owns every C++ QDirListing::sentinel behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QDirListing8sentinelD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> sentinel:
      """
      Gives a new QDirListing::sentinel made by Qt's copy constructor: a C++
      QDirListing::sentinel of its own, which Python owns, holding what this
      one holds.
      """
      return QDirListing.sentinel(self)

    def __deepcopy__(self, memo: dict) -> sentinel:
      """As '__copy__': C++ copies a QDirListing::sentinel whole."""
      return QDirListing.sentinel(self)

    @overload(THIS)
    def __eq__(self, a1: QDirListing.sentinel) -> bool:
      """
      Calls Qt's 'bool operator==(sentinel a0, sentinel a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-sentinel.html#operator==

      Parameters
      ----------

      a1 : QDirListing.sentinel
        Passed on as a value: Qt reads the C++ QDirListing::sentinel, which
        stays Python's own.
      """
      #  bool operator==(sentinel a0, sentinel a1)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZeqN11QDirListing8sentinelES0_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(a1),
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
    def __ne__(self, a1: QDirListing.sentinel) -> bool:
      """
      Calls Qt's 'bool operator!=(sentinel a0, sentinel a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-sentinel.html#operator!=

      Parameters
      ----------

      a1 : QDirListing.sentinel
        Passed on as a value: Qt reads the C++ QDirListing::sentinel, which
        stays Python's own.
      """
      #  bool operator!=(sentinel a0, sentinel a1)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZneN11QDirListing8sentinelES0_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(a1),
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
      Notes what was given, for Qt's 'QDirListing::sentinel::sentinel()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-sentinel.html#sentinel
      """
      #  QDirListing::sentinel::sentinel()
      self._noteCreation(QDirListing.sentinel, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QDirListing8sentinelC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QDirListing.sentinel) -> None:
      """
      Notes what was given, for Qt's 'QDirListing::sentinel::sentinel(const
      QDirListing::sentinel &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-sentinel.html#sentinel

      Parameters
      ----------

      other : QDirListing.sentinel
        Passed on as a value: Qt reads the C++ QDirListing::sentinel, which
        stays Python's own.
      """
      #  QDirListing::sentinel::sentinel(const QDirListing::sentinel &other)
      self._noteCreation(QDirListing.sentinel, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QDirListing8sentinelC1ERKS0_',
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
  @overload(DirEntry)
  def next(dirEntry: DirEntry) -> DirEntry:
    """
    Calls Qt's 'DirEntry QDirListing::next(DirEntry a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qdirlisting.html#next

    Parameters
    ----------

    dirEntry : DirEntry
      Passed on as a value: Qt reads the C++ QDirListing::DirEntry, which
      stays Python's own.

    Returns
    -------

    DirEntry
      A new cute QDirListing::DirEntry around the copy Qt gave back. Python
      owns it.
    """
    #  DirEntry QDirListing::next(DirEntry a0)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN11QDirListing4nextENS_8DirEntryE',
        CuteMixin._valueOf(dirEntry),
    )
    return QDirListing.DirEntry._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDirListing'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDirListing, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QDirListingPrivate * QDirListing::d'.
    """
    #  reads the data member QDirListingPrivate * QDirListing::d
    return self.uglySide.call('ritual_get_11QDirListing1d')

  def iteratorPath(self) -> str:
    """
    Calls Qt's 'QString QDirListing::iteratorPath() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdirlisting.html#iteratorPath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDirListing::iteratorPath() const
    return self.uglySide.call('ritual_ZNK11QDirListing12iteratorPathEv')

  def iteratorFlags(self) -> IteratorFlags:
    """
    Calls Qt's 'IteratorFlags QDirListing::iteratorFlags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdirlisting.html#iteratorFlags

    Returns
    -------

    IteratorFlags
      The value standing for the combination Qt gave back.
    """
    #  IteratorFlags QDirListing::iteratorFlags() const
    return QDirListing.IteratorFlags(self.uglySide.call(
        'ritual_ZNK11QDirListing13iteratorFlagsEv',
    ))

  def nameFilters(self) -> QStringList:
    """
    Calls Qt's 'QStringList QDirListing::nameFilters() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdirlisting.html#nameFilters

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QDirListing::nameFilters() const
    address = self.uglySide.call('ritual_ZNK11QDirListing11nameFiltersEv')
    return QStringList._cuteOwning(address)

  def end(self) -> sentinel:
    """
    Calls Qt's 'sentinel QDirListing::end() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdirlisting.html#end

    Returns
    -------

    sentinel
      A new cute QDirListing::sentinel around the copy Qt gave back. Python
      owns it.
    """
    #  sentinel QDirListing::end() const
    address = self.uglySide.call('ritual_ZNK11QDirListing3endEv')
    return QDirListing.sentinel._cuteOwning(address)

  def cend(self) -> sentinel:
    """
    Calls Qt's 'sentinel QDirListing::cend() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdirlisting.html#cend

    Returns
    -------

    sentinel
      A new cute QDirListing::sentinel around the copy Qt gave back. Python
      owns it.
    """
    #  sentinel QDirListing::cend() const
    address = self.uglySide.call('ritual_ZNK11QDirListing4cendEv')
    return QDirListing.sentinel._cuteOwning(address)

  def constEnd(self) -> sentinel:
    """
    Calls Qt's 'sentinel QDirListing::constEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdirlisting.html#constEnd

    Returns
    -------

    sentinel
      A new cute QDirListing::sentinel around the copy Qt gave back. Python
      owns it.
    """
    #  sentinel QDirListing::constEnd() const
    address = self.uglySide.call('ritual_ZNK11QDirListing8constEndEv')
    return QDirListing.sentinel._cuteOwning(address)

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

  @overload(str)
  @overload(str, IteratorFlags)
  def __init__(
      self,
      path: str,
      flags: IteratorFlags = IteratorFlags.Default,
  ) -> None:
    """
    Notes what was given, for Qt's 'QDirListing::QDirListing(const QString
    &path, IteratorFlags flags)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdirlisting.html#QDirListing

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    flags : IteratorFlags
      Passed on as its number. May be left out, as in Qt: it is then
      IteratorFlags.Default.
    """
    #  QDirListing::QDirListing(const QString &path, IteratorFlags flags)
    self._noteCreation(QDirListing, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN11QDirListingC1ERK7QString6QFlagsINS_12IteratorFlagEE',
        path, flags.value,
    ))

  @overload(str, QStringList)
  @overload(str, QStringList, IteratorFlags)
  def __init__(
      self,
      path: str,
      nameFilters: QStringList,
      flags: IteratorFlags = IteratorFlags.Default,
  ) -> None:
    """
    Notes what was given, for Qt's 'QDirListing::QDirListing(const QString
    &path, const QStringList &nameFilters, IteratorFlags flags)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdirlisting.html#QDirListing

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    nameFilters : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    flags : IteratorFlags
      Passed on as its number. May be left out, as in Qt: it is then
      IteratorFlags.Default.
    """
    #  QDirListing::QDirListing(const QString &path, const QStringList
    #      &nameFilters, IteratorFlags flags)
    self._noteCreation(QDirListing, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN11QDirListingC1ERK7QStringRK5QListIS0_E6QFlagsINS_12Itera'
        'torFlagEE',
        path, self._valueOf(nameFilters), flags.value,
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

  @overload(THIS)
  def swap(self, other: QDirListing) -> None:
    """
    Calls Qt's 'void QDirListing::swap(QDirListing &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qdirlisting.html#swap

    Parameters
    ----------

    other : QDirListing
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QDirListing::swap(QDirListing &other)
    self.uglySide.call(
        'ritual_ZN11QDirListing4swapERS_', self._addressOf(other),
    )

  @staticmethod
  def begin(*__, **_) -> Never:
    """
    Qt's 'const_iterator QDirListing::begin() const': gives an iterator of
    C++, 'QDirListing::const_iterator', which has no cute class: '__iter__'
    goes through the elements where the class has 'at' and 'size'.
    """
    raise NotImplementedError(
        "'QDirListing.begin' has no cute function yet. Qt's 'const_iterator "
        "QDirListing::begin() const': gives an iterator of C++, "
        "'QDirListing::const_iterator', which has no cute class: '__iter__' "
        "goes through the elements where the class has 'at' and 'size'.")

  @staticmethod
  def cbegin(*__, **_) -> Never:
    """
    Qt's 'const_iterator QDirListing::cbegin() const': gives an iterator of
    C++, 'QDirListing::const_iterator', which has no cute class: '__iter__'
    goes through the elements where the class has 'at' and 'size'.
    """
    raise NotImplementedError(
        "'QDirListing.cbegin' has no cute function yet. Qt's "
        "'const_iterator QDirListing::cbegin() const': gives an iterator of "
        "C++, 'QDirListing::const_iterator', which has no cute class: "
        "'__iter__' goes through the elements where the class has 'at' and "
        "'size'.")

  @staticmethod
  def constBegin(*__, **_) -> Never:
    """
    Qt's 'const_iterator QDirListing::constBegin() const': gives an iterator
    of C++, 'QDirListing::const_iterator', which has no cute class:
    '__iter__' goes through the elements where the class has 'at' and 'size'.
    """
    raise NotImplementedError(
        "'QDirListing.constBegin' has no cute function yet. Qt's "
        "'const_iterator QDirListing::constBegin() const': gives an "
        "iterator of C++, 'QDirListing::const_iterator', which has no cute "
        "class: '__iter__' goes through the elements where the class has "
        "'at' and 'size'.")
