"""
QDirListing binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qdirlisting.h, Qt 6.12.0. Changes made here are lost, save 'begin',
#  'cbegin', 'constBegin', written by hand on 2026-12-05 (each iterator
#  holding the listing since 2026-12-12) and kept by hand, and
#  'const_iterator.__delete_ritual__', the ritual removing a
#  const_iterator, with 'const_iterator.__doc__', its docstring, which tells
#  of it, also by hand, and '__iter__' and 'const_iterator.__iter__',
#  written by hand on 2026-12-12, and '__delete_ritual__', 'swap' and
#  'DirEntry.__init__', written by hand on 2026-12-12 so that Python
#  removes the C++ QDirListing it made, and kept by hand, and
#  'DirEntry.__doc__', which says since 2026-12-14 that an entry holds its
#  listing, also by hand, and 'DirEntry._needListing', which each function of
#  a DirEntry that reads asks since 2026-12-23, also by hand, and
#  'DirEntry._passOn', 'DirEntry._hasListing', 'DirEntry.__own_info__',
#  which each of these asks first, '_passCurrent' and '__current_entry__',
#  written by hand on 2026-12-24, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Taken out by hand on 2026-12-12:
#  'const_iterator.atEnd', 'DirEntry.dirListPtr' and
#  'DirEntry._getDirListPtr', Qt's private members, on rituals no ritual
#  file holds.
from __future__ import annotations

import ctypes
import weakref
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from . import QFileDevice, QStringList
#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Iterator, Never, Optional

  from . import QDateTime, QFileInfo, QTimeZone


class QDirListing(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDirListing: a plain Python object standing in front
  of one C++ QDirListing.

  What exists
  -----------

  Every function of Qt's QDirListing that has a ritual and that Python can
  call so far, 10 names in all: 'swap', 'iteratorPath', 'iteratorFlags',
  'nameFilters', 'begin', 'cbegin', 'end', 'cend', 'constBegin', 'constEnd';
  and '__iter__', written by hand. It can be made from Python, in 2 ways;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDirListing::QDirListing(QDirListing &&other)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QDirListing &QDirListing::operator=(QDirListing &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QDirListing::~QDirListing()': the destructor: Python removes its
    C++ QDirListing by it, and has no other use for it.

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
  - A C++ QDirListing Python made is Python's own: it is removed, by the
    ritual named in '__delete_ritual__', when the cute object goes, and
    with it the directories it holds open. Every iterator 'begin()' and
    the like give, and every entry a walk gives, holds the listing, so it
    goes only after them: an entry read after the walk reads what the
    listing stands at then, and ends no program. Written by hand on
    2026-12-12. After 'swap', Python removes neither of the two: each
    stands in for the other's iterators and entries.
  - 'for entry in listing' walks the entries as C++'s range-for over a
    QDirListing does, by the const_iterator 'begin()' gives; see
    'const_iterator.__iter__'. Written by hand: Qt walks by 'begin()' and
    'end()', and Python by '__iter__'.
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
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDirListing::DirEntry::~DirEntry()': the destructor: Python
      removes its C++ QDirListing::DirEntry by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QDirListing::DirEntry is created by
      'QDirListing::DirEntry(...)' at once where it is handed a cute object,
      a list, a map or memory, which Qt reads as it is then, as C++ does;
      else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDirListing::DirEntry back gives a copy the ritual
      made for Python, in a new cute QDirListing::DirEntry.
    - A QDirListing::DirEntry that a walk of a QDirListing gives, and a
      copy made of one, holds that QDirListing: the C++ entry reads what
      the listing keeps, so the listing lives as long as the entry does.
      Once the walk has gone on, the entry stays the file it was.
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
    #  The file this entry was, since its listing has gone on to the next
    #  one; see '_passOn'.
    __own_info__ = None  # type: Optional[QFileInfo]

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def _passOn(self) -> None:
      """
      The listing is about to go on: this entry stays the file it is. The one
      in C++ reads whatever its listing stands at, so that each of
      'list(QDirListing(path))' told of the same file. Written by hand on
      2026-12-24 (the ledger's P282).
      """
      if self.__own_info__ is None:
        self.__own_info__ = QDirListing.DirEntry.fileInfo(self)

    def _hasListing(self) -> bool:
      """Whether it is of a listing. Written by hand on 2026-12-24 (the
      ledger's P282)."""
      place = self.uglySide.getAddress()
      #  The one thing in a DirEntry is the address of its listing.
      return bool(ctypes.c_void_p.from_address(place).value)

    def _needListing(self) -> None:
      """
      Refuses to read an entry of no listing: Qt reads through nothing.
      Written by hand on 2026-12-23 (the ledger's P247).

      Raises
      ------

      RuntimeError
        A program made it, as 'QDirListing.DirEntry()'.
      """
      if not self._hasListing():
        info = """This QDirListing.DirEntry is of no listing: 'for entry in
        QDirListing(path)' gives those that are."""
        raise RuntimeError(' '.join(info.split()))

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
      if self.__own_info__ is not None:
        return self.__own_info__.fileName()
      self._needListing()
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
      if self.__own_info__ is not None:
        return self.__own_info__.baseName()
      self._needListing()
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
      if self.__own_info__ is not None:
        return self.__own_info__.completeBaseName()
      self._needListing()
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
      if self.__own_info__ is not None:
        return self.__own_info__.suffix()
      self._needListing()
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
      if self.__own_info__ is not None:
        return self.__own_info__.bundleName()
      self._needListing()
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
      if self.__own_info__ is not None:
        return self.__own_info__.completeSuffix()
      self._needListing()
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
      if self.__own_info__ is not None:
        return self.__own_info__.filePath()
      self._needListing()
      return self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry8filePathEv',
      )

    def isDir(self) -> bool:
      """
      Calls Qt's 'bool QDirListing::DirEntry::isDir() const'.

      Qt's own words: https://doc.qt.io/qt-6/qdirlisting-direntry.html#isDir
      """
      #  bool QDirListing::DirEntry::isDir() const
      if self.__own_info__ is not None:
        return self.__own_info__.isDir()
      self._needListing()
      return self.uglySide.call('ritual_ZNK11QDirListing8DirEntry5isDirEv')

    def isFile(self) -> bool:
      """
      Calls Qt's 'bool QDirListing::DirEntry::isFile() const'.

      Qt's own words: https://doc.qt.io/qt-6/qdirlisting-direntry.html#isFile
      """
      #  bool QDirListing::DirEntry::isFile() const
      if self.__own_info__ is not None:
        return self.__own_info__.isFile()
      self._needListing()
      return self.uglySide.call('ritual_ZNK11QDirListing8DirEntry6isFileEv')

    def isSymLink(self) -> bool:
      """
      Calls Qt's 'bool QDirListing::DirEntry::isSymLink() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#isSymLink
      """
      #  bool QDirListing::DirEntry::isSymLink() const
      if self.__own_info__ is not None:
        return self.__own_info__.isSymLink()
      self._needListing()
      return self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry9isSymLinkEv',
      )

    def exists(self) -> bool:
      """
      Calls Qt's 'bool QDirListing::DirEntry::exists() const'.

      Qt's own words: https://doc.qt.io/qt-6/qdirlisting-direntry.html#exists
      """
      #  bool QDirListing::DirEntry::exists() const
      if self.__own_info__ is not None:
        return self.__own_info__.exists()
      self._needListing()
      return self.uglySide.call('ritual_ZNK11QDirListing8DirEntry6existsEv')

    def isHidden(self) -> bool:
      """
      Calls Qt's 'bool QDirListing::DirEntry::isHidden() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-direntry.html#isHidden
      """
      #  bool QDirListing::DirEntry::isHidden() const
      if self.__own_info__ is not None:
        return self.__own_info__.isHidden()
      self._needListing()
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
      if self.__own_info__ is not None:
        return self.__own_info__.isReadable()
      self._needListing()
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
      if self.__own_info__ is not None:
        return self.__own_info__.isWritable()
      self._needListing()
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
      if self.__own_info__ is not None:
        return self.__own_info__.isExecutable()
      self._needListing()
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
      from . import QFileInfo
      if self.__own_info__ is not None:
        return QFileInfo(self.__own_info__)
      self._needListing()
      address = self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry8fileInfoEv',
      )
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
      if self.__own_info__ is not None:
        return self.__own_info__.canonicalFilePath()
      self._needListing()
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
      if self.__own_info__ is not None:
        return self.__own_info__.absoluteFilePath()
      self._needListing()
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
      if self.__own_info__ is not None:
        return self.__own_info__.absolutePath()
      self._needListing()
      return self.uglySide.call(
          'ritual_ZNK11QDirListing8DirEntry12absolutePathEv',
      )

    def size(self) -> int:
      """
      Calls Qt's 'qint64 QDirListing::DirEntry::size() const'.

      Qt's own words: https://doc.qt.io/qt-6/qdirlisting-direntry.html#size
      """
      #  qint64 QDirListing::DirEntry::size() const
      if self.__own_info__ is not None:
        return self.__own_info__.size()
      self._needListing()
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
      if self.__own_info__ is not None:
        return self.__own_info__.birthTime(tz)
      self._needListing()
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
      if self.__own_info__ is not None:
        return self.__own_info__.metadataChangeTime(tz)
      self._needListing()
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
      if self.__own_info__ is not None:
        return self.__own_info__.lastModified(tz)
      self._needListing()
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
      if self.__own_info__ is not None:
        return self.__own_info__.lastRead(tz)
      self._needListing()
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
      if self.__own_info__ is not None:
        return self.__own_info__.fileTime(type, tz)
      self._needListing()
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
        stays Python's own. The copy holds the listing 'other' holds.
      """
      #  QDirListing::DirEntry::DirEntry(const QDirListing::DirEntry &other)
      self._noteCreation(QDirListing.DirEntry, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QDirListing8DirEntryC1ERKS0_',
          self._valueOf(other),
      ))
      #  Written by hand on 2026-12-12: the copy reads the listing 'other'
      #  reads, as long as it lives; see 'CuteMixin._standOn'.
      self._standOn(*(other.__stands_on__ or ()))
      #  And it stays the file 'other' is now, by hand on 2026-12-24 (the
      #  ledger's P282).
      if other.__own_info__ is not None or other._hasListing():
        self.__own_info__ = QDirListing.DirEntry.fileInfo(other)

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

    A C++ QDirListing::const_iterator behind a cute one is Python's own,
    made for it by a ritual: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QDirListing::const_iterator yet, but '__iter__',
    written by hand on Qt's 'operator->()', 'operator++()' and 'operator=='
    with a 'sentinel'. Qt's 'atEnd' is its private one, out of Qt's public
    API, taken out by hand on 2026-12-12; 'operator==' with a 'sentinel'
    says the same. It can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDirListing::const_iterator::const_iterator(const_iterator
      &&a0)': takes a type Python has no way to hand over yet.
    - Qt's 'const_iterator
      &QDirListing::const_iterator::operator=(const_iterator &&a0)':
      assignment: Python binds a name and has no operator for it.
    - Qt's 'pointer QDirListing::const_iterator::operator->() const',
      'const_iterator &QDirListing::const_iterator::operator++()' and 'void
      QDirListing::const_iterator::operator++(int a0)': the read and the
      step of the iterator, which Python has no operator for: '__iter__'
      reads and steps by them, written by hand. The second step is the
      first, which Qt's runs, and gives nothing.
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
    - Qt's 'QDirListing::const_iterator::~const_iterator()': the
      destructor: Python removes its C++ QDirListing::const_iterator by it,
      and has no other use for it.

    What has no ritual
    ------------------

    4 of the 15 functions Qt declares: 1 not a gap, 'atEnd', which Qt
    declares private (Qt's public API alone, 2026-12-08); 2 forbidden; 1
    the compiler refuses its ritual as it would be written here.

    What to expect
    --------------

    - The C++ QDirListing::const_iterator is created at the first use, not by
      'QDirListing::const_iterator(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDirListing::const_iterator back gives one the
      ritual made for Python, in a new cute QDirListing::const_iterator.
    - 'for entry in it' gives each entry from the one the iterator stands
      at to the last, and steps the iterator on as it goes; see
      '__iter__'. Written by hand.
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

    #  Qt's '~QDirListing::const_iterator()'. Naming it makes Python own
    #  every C++ QDirListing::const_iterator behind a cute one, and remove
    #  it by this ritual. Written by hand: C++ can only move one, never
    #  copy it, so ClassGenerator took it for no value.
    __delete_ritual__ = 'ritual_ZN11QDirListing14const_iteratorD1Ev'

    def __iter__(self) -> Iterator[QDirListing.DirEntry]:
      """
      Gives each entry of the listing, from the one this iterator stands
      at to the last, and steps this iterator on as it goes: Python's way
      of what C++ writes as 'for (; it != listing.end(); ++it)', as 'for
      entry in listing.begin()'. Written by hand, on Qt's rituals of the
      iterator: 'operator==' with a 'sentinel' says when it stands at the
      end, 'operator->()' gives the entry where it stands, which Qt's copy
      constructor of DirEntry copies for Python, and 'operator++()' steps
      it, after the body of the loop ran with that entry, as in C++. A
      loop left with 'break' leaves the iterator at the entry it broke at.

      In the body of the loop each entry reads what the listing stands at,
      as in C++. An entry of C++ goes on reading that after the next step,
      which is another file by then; here one that is kept, as in
      'sorted(QDirListing(path), key=...)', stays the file it was (by hand
      on 2026-12-24, the ledger's P282). Each entry holds the listing this
      iterator holds, which so lives at least as long.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirlisting-const_iterator.html

      Returns
      -------

      Iterator[QDirListing.DirEntry]
        Each entry, a new cute QDirListing::DirEntry around a copy Python
        owns, holding the listing.
      """
      end = QDirListing.sentinel()
      listing = (self.__stands_on__ or (None,))[0]
      while not Rituals.callFrom(
          'QtCore',
          'ritual_ZeqRKN11QDirListing14const_iteratorENS_8sentinelE',
          self._valueOf(self), self._valueOf(end),
      ):
        #  pointer QDirListing::const_iterator::operator->() const
        inside = self.uglySide.call(
            'ritual_ZNK11QDirListing14const_iteratorptEv',
        )
        #  QDirListing::DirEntry::DirEntry(const QDirListing::DirEntry
        #      &other)
        address = Rituals.callFrom(
            'QtCore', 'ritual_ZN11QDirListing8DirEntryC1ERKS0_', inside,
        )
        entry = QDirListing.DirEntry._cuteOwning(address)
        #  The entry reads the listing as long as it lives.
        entry._standOn(*(self.__stands_on__ or ()))
        if listing is not None:
          listing.__current_entry__ = weakref.ref(entry)
        yield entry
        entry._passOn()
        #  const_iterator &QDirListing::const_iterator::operator++()
        self.uglySide.call('ritual_ZN11QDirListing14const_iteratorppEv')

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

    - The C++ QDirListing::sentinel is created by
      'QDirListing::sentinel(...)' at once where it is handed a cute object,
      a list, a map or memory, which Qt reads as it is then, as C++ does;
      else at the first use.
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
      Calls Qt's 'QDirListing::sentinel::sentinel(const QDirListing::sentinel
      &other)' at once, as C++ does: Qt reads what it is handed as it is now.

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
      self._getUglySide()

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
  __qt_class__ = 'QDirListing'

  #  Qt's '~QDirListing()'. Naming it makes Python own every C++
  #  QDirListing behind a cute one, which is one Python made, and remove it
  #  by this ritual, after every iterator and entry standing on it. Written
  #  by hand on 2026-12-12: C++ can only move one, never copy it, so
  #  ClassGenerator took it for no value.
  __delete_ritual__ = 'ritual_ZN11QDirListingD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  def __iter__(self) -> Iterator[QDirListing.DirEntry]:
    """
    Gives each entry of the listing in turn, as C++'s 'for (const auto
    &entry : listing)' walks it from 'begin()' to 'end()': 'for entry in
    QDirListing(path)'. Written by hand: it walks the const_iterator
    'begin()' gives; see 'const_iterator.__iter__'. An entry that is kept
    stays the file it was. As with Qt's 'begin()', each walk starts the
    listing anew.

    Qt's own words: https://doc.qt.io/qt-6/qdirlisting.html#begin

    Returns
    -------

    Iterator[QDirListing.DirEntry]
      Each entry, a new cute QDirListing::DirEntry around a copy Python
      owns.
    """
    return iter(self.begin())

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
    Calls Qt's 'QDirListing::QDirListing(const QString &path, const
    QStringList &nameFilters, IteratorFlags flags)' at once, as C++ does: Qt
    reads what it is handed as it is now.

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
  def swap(self, other: QDirListing) -> None:
    """
    Calls Qt's 'void QDirListing::swap(QDirListing &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qdirlisting.html#swap

    Parameters
    ----------

    other : QDirListing
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object. After the swap Python
      removes neither listing: the iterators and entries of each read
      what the other holds now.
    """
    #  void QDirListing::swap(QDirListing &other)
    self.uglySide.call(
        'ritual_ZN11QDirListing4swapERS_', self._addressOf(other),
    )
    #  Written by hand on 2026-12-12: each listing now holds what the
    #  other's iterators and entries read, which hold the other, so Python
    #  removes neither; '_addressOf' let go of 'other' already.
    self.uglySide.disown()

  #  The entry a walk stands at, by a weak reference; see '_passCurrent'.
  __current_entry__ = None  # type: Any

  def _passCurrent(self) -> None:
    """
    A walk starts anew: the entry the last one was left at stays the file it
    is. Written by hand on 2026-12-24 (the ledger's P282).
    """
    entry = self.__current_entry__ and self.__current_entry__()
    if entry is not None:
      entry._passOn()

  def begin(self) -> const_iterator:
    """
    Calls Qt's 'const_iterator QDirListing::begin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdirlisting.html#begin

    Returns
    -------

    const_iterator
      A new cute QDirListing::const_iterator around the copy Qt gave back.
      Python owns it, and it holds this QDirListing.
    """
    #  const_iterator QDirListing::begin() const
    self._passCurrent()
    address = self.uglySide.call('ritual_ZNK11QDirListing5beginEv')
    iterator = QDirListing.const_iterator._cuteOwning(address)
    #  The iterator reads this QDirListing as long as it lives, by hand on
    #  2026-12-12.
    iterator._standOn(self)
    return iterator

  def cbegin(self) -> const_iterator:
    """
    Calls Qt's 'const_iterator QDirListing::cbegin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdirlisting.html#cbegin

    Returns
    -------

    const_iterator
      A new cute QDirListing::const_iterator around the copy Qt gave back.
      Python owns it, and it holds this QDirListing.
    """
    #  const_iterator QDirListing::cbegin() const
    self._passCurrent()
    address = self.uglySide.call('ritual_ZNK11QDirListing6cbeginEv')
    iterator = QDirListing.const_iterator._cuteOwning(address)
    #  The iterator reads this QDirListing as long as it lives, by hand on
    #  2026-12-12.
    iterator._standOn(self)
    return iterator

  def constBegin(self) -> const_iterator:
    """
    Calls Qt's 'const_iterator QDirListing::constBegin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdirlisting.html#constBegin

    Returns
    -------

    const_iterator
      A new cute QDirListing::const_iterator around the copy Qt gave back.
      Python owns it, and it holds this QDirListing.
    """
    #  const_iterator QDirListing::constBegin() const
    self._passCurrent()
    address = self.uglySide.call('ritual_ZNK11QDirListing10constBeginEv')
    iterator = QDirListing.const_iterator._cuteOwning(address)
    #  The iterator reads this QDirListing as long as it lives, by hand on
    #  2026-12-12.
    iterator._standOn(self)
    return iterator
