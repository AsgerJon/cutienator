"""
QDirEntryInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qdirentryinfo_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDirEntryInfo to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QAbstractFileEngineIterator, QFileInfo
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractFileEngineIterator = WAIT['QAbstractFileEngineIterator']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDirEntryInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDirEntryInfo: a plain Python object standing in
  front of one C++ QDirEntryInfo.

  C++ hands a QDirEntryInfo around as a copy, so every C++ QDirEntryInfo
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDirEntryInfo that has a ritual and that Python can
  call so far, 6 names in all: 'fileName', 'baseName', 'completeBaseName',
  'suffix', 'completeSuffix', 'filePath'. It can be made from Python, in 3
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDirEntryInfo::QDirEntryInfo(QFileSystemEntry &&e,
    QFileSystemMetaData &&md)': takes a type Python has no way to hand over
    yet.
  - Qt's 'QDirEntryInfo::QDirEntryInfo(QFileInfo &&info)': takes a type
    Python has no way to hand over yet.
  - Qt's 'QDirEntryInfo::~QDirEntryInfo()': the destructor: Python removes
    its C++ QDirEntryInfo by it, and has no other use for it.

  What has no ritual
  ------------------

  19 of the 31 functions Qt declares: 16 leans on 'QFileSystemEngine; 3 a
  template.

  What to expect
  --------------

  - The C++ QDirEntryInfo is created at the first use, not by
    'QDirEntryInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDirEntryInfo back gives a copy the ritual made for
    Python, in a new cute QDirEntryInfo.
  - Each name of Qt's QDirEntryInfo that has no cute function yet,
    'absoluteFilePath', 'absolutePath', 'bundleName', 'canonicalFilePath',
    'exists', 'fileInfo', 'fileTime', 'isDir', 'isExecutable', 'isFile',
    'isHidden', 'isReadable', 'isSymLink', 'isSymbolicLink', 'isWritable',
    'query', 'size', 'visit', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QDirEntryInfo, each a class in here as in
  #  C++.

  class Iterator(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDirEntryInfo::Iterator: a plain Python object
    standing in front of one C++ QDirEntryInfo::Iterator.

    C++ hands a QDirEntryInfo::Iterator around as a copy, so every C++
    QDirEntryInfo::Iterator behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QDirEntryInfo::Iterator that has a ritual and that
    Python can call so far, 1 name in all: 'ensureFileInfo'. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QDirEntryInfo::Iterator that Python can read are attributes, 2 in all:
    'iterator', 'fileInfo'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDirEntryInfo::Iterator::~Iterator()': the destructor: Python
      removes its C++ QDirEntryInfo::Iterator by it, and has no other use for
      it.
    - Qt's 'writes the data member std::optional<QFileInfo>
      QDirEntryInfo::Iterator::fileInfo': a data member of a type Python has
      no way to hand over yet.

    What to expect
    --------------

    - The C++ QDirEntryInfo::Iterator is created at the first use, not by
      'QDirEntryInfo::Iterator(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDirEntryInfo::Iterator back gives a copy the
      ritual made for Python, in a new cute QDirEntryInfo::Iterator.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDirEntryInfo::Iterator'

    #  Qt's '~QDirEntryInfo::Iterator()'. Naming it makes this a value class:
    #  Python owns every C++ QDirEntryInfo::Iterator behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QDirEntryInfo8IteratorD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDirEntryInfo::Iterator, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    iterator = Field()
    fileInfo = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @iterator.GET
    def _getIterator(self) -> Optional[QAbstractFileEngineIterator]:
      """
      Reads Qt's data member 'const QAbstractFileEngineIterator *
      QDirEntryInfo::Iterator::iterator'.
      """
      #  reads the data member const QAbstractFileEngineIterator *
      #      QDirEntryInfo::Iterator::iterator
      address = self.uglySide.call(
          'ritual_get_13QDirEntryInfo8Iterator8iterator',
      )
      from . import QAbstractFileEngineIterator
      return QAbstractFileEngineIterator._cuteAt(address)

    @fileInfo.GET
    def _getFileInfo(self) -> Optional[QFileInfo]:
      """
      Reads Qt's data member 'std::optional<QFileInfo>
      QDirEntryInfo::Iterator::fileInfo'.
      """
      #  reads the data member std::optional<QFileInfo>
      #      QDirEntryInfo::Iterator::fileInfo
      address = self.uglySide.call(
          'ritual_get_13QDirEntryInfo8Iterator8fileInfo',
      )
      if address is None:
        return None
      from . import QFileInfo
      return QFileInfo._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @iterator.SET
    def _setIterator(self, value: QAbstractFileEngineIterator) -> None:
      """
      Writes Qt's data member 'const QAbstractFileEngineIterator *
      QDirEntryInfo::Iterator::iterator'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from . import QAbstractFileEngineIterator
      if not isinstance(value, (QAbstractFileEngineIterator, NoneType)):
        raise TypeException(
            'iterator', value, QAbstractFileEngineIterator, NoneType)
      #  writes the data member const QAbstractFileEngineIterator *
      #      QDirEntryInfo::Iterator::iterator
      self.uglySide.call(
          'ritual_set_13QDirEntryInfo8Iterator8iterator',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Iterator:
      """
      Gives a new QDirEntryInfo::Iterator made by Qt's copy constructor: a
      C++ QDirEntryInfo::Iterator of its own, which Python owns, holding what
      this one holds.
      """
      return QDirEntryInfo.Iterator(self)

    def __deepcopy__(self, memo: dict) -> Iterator:
      """As '__copy__': C++ copies a QDirEntryInfo::Iterator whole."""
      return QDirEntryInfo.Iterator(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QDirEntryInfo::Iterator::Iterator()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirentryinfo-iterator.html#Iterator
      """
      #  QDirEntryInfo::Iterator::Iterator()
      self._noteCreation(QDirEntryInfo.Iterator, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN13QDirEntryInfo8IteratorC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QDirEntryInfo.Iterator) -> None:
      """
      Notes what was given, for Qt's 'QDirEntryInfo::Iterator::Iterator(const
      QDirEntryInfo::Iterator &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirentryinfo-iterator.html#Iterator

      Parameters
      ----------

      other : QDirEntryInfo.Iterator
        Passed on as a value: Qt reads the C++ QDirEntryInfo::Iterator, which
        stays Python's own.
      """
      #  QDirEntryInfo::Iterator::Iterator(const QDirEntryInfo::Iterator
      #      &other)
      self._noteCreation(QDirEntryInfo.Iterator, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN13QDirEntryInfo8IteratorC1ERKS0_',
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

    def ensureFileInfo(self) -> QFileInfo:
      """
      Calls Qt's 'const QFileInfo
      &QDirEntryInfo::Iterator::ensureFileInfo()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdirentryinfo-iterator.html#ensureFileInfo

      Returns
      -------

      QFileInfo
        A new cute QFileInfo around the copy Qt gave back. Python owns it.
      """
      #  const QFileInfo &QDirEntryInfo::Iterator::ensureFileInfo()
      address = self.uglySide.call(
          'ritual_ZN13QDirEntryInfo8Iterator14ensureFileInfoEv',
      )
      from . import QFileInfo
      return QFileInfo._cuteOwning(address)

  class Native(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDirEntryInfo::Native: a plain Python object
    standing in front of one C++ QDirEntryInfo::Native.

    C++ hands a QDirEntryInfo::Native around as a copy, so every C++
    QDirEntryInfo::Native behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QDirEntryInfo::Native yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QDirEntryInfo::Native that Python can read are attributes, 2 in all:
    'entry', 'metaData'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDirEntryInfo::Native::~Native()': the destructor: Python removes
      its C++ QDirEntryInfo::Native by it, and has no other use for it.

    What has no ritual
    ------------------

    1 of the 4 functions Qt declares: 1 leans on 'QFileSystemEngine.

    What to expect
    --------------

    - The C++ QDirEntryInfo::Native is created at the first use, not by
      'QDirEntryInfo::Native(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDirEntryInfo::Native back gives a copy the ritual
      made for Python, in a new cute QDirEntryInfo::Native.
    - Each name of Qt's QDirEntryInfo::Native that has no cute function yet,
      'ensureFilled', holds a function that raises 'NotImplementedError', and
      its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDirEntryInfo::Native'

    #  Qt's '~QDirEntryInfo::Native()'. Naming it makes this a value class:
    #  Python owns every C++ QDirEntryInfo::Native behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QDirEntryInfo6NativeD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDirEntryInfo::Native, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    entry = Field()
    metaData = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @entry.GET
    def _getEntry(self) -> QFileSystemEntry:
      """
      Reads Qt's data member 'QFileSystemEntry QDirEntryInfo::Native::entry'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QDirEntryInfo::Native. It keeps this object
      alive while it is held.
      """
      #  reads the data member QFileSystemEntry QDirEntryInfo::Native::entry
      address = self.uglySide.call('ritual_get_13QDirEntryInfo6Native5entry')
      from . import QFileSystemEntry
      return QFileSystemEntry._cuteInside(address, self)

    @metaData.GET
    def _getMetaData(self) -> QFileSystemMetaData:
      """
      Reads Qt's data member 'QFileSystemMetaData
      QDirEntryInfo::Native::metaData' in place: what it gives stands for the
      member itself, and a change made through it changes this
      QDirEntryInfo::Native. It keeps this object alive while it is held.
      """
      #  reads the data member QFileSystemMetaData
      #      QDirEntryInfo::Native::metaData
      address = self.uglySide.call(
          'ritual_get_13QDirEntryInfo6Native8metaData',
      )
      from . import QFileSystemMetaData
      return QFileSystemMetaData._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @entry.SET
    def _setEntry(self, value: QFileSystemEntry) -> None:
      """
      Writes Qt's data member 'QFileSystemEntry
      QDirEntryInfo::Native::entry'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      from . import QFileSystemEntry
      if not isinstance(value, QFileSystemEntry):
        raise TypeException('entry', value, QFileSystemEntry)
      #  writes the data member QFileSystemEntry QDirEntryInfo::Native::entry
      self.uglySide.call(
          'ritual_set_13QDirEntryInfo6Native5entry', self._valueOf(value),
      )

    @metaData.SET
    def _setMetaData(self, value: QFileSystemMetaData) -> None:
      """
      Writes Qt's data member 'QFileSystemMetaData
      QDirEntryInfo::Native::metaData'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      from . import QFileSystemMetaData
      if not isinstance(value, QFileSystemMetaData):
        raise TypeException('metaData', value, QFileSystemMetaData)
      #  writes the data member QFileSystemMetaData
      #      QDirEntryInfo::Native::metaData
      self.uglySide.call(
          'ritual_set_13QDirEntryInfo6Native8metaData', self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Native:
      """
      Gives a new QDirEntryInfo::Native made by Qt's copy constructor: a C++
      QDirEntryInfo::Native of its own, which Python owns, holding what this
      one holds.
      """
      return QDirEntryInfo.Native(self)

    def __deepcopy__(self, memo: dict) -> Native:
      """As '__copy__': C++ copies a QDirEntryInfo::Native whole."""
      return QDirEntryInfo.Native(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QDirEntryInfo::Native::Native()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qdirentryinfo-native.html#Native
      """
      #  QDirEntryInfo::Native::Native()
      self._noteCreation(QDirEntryInfo.Native, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN13QDirEntryInfo6NativeC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QDirEntryInfo.Native) -> None:
      """
      Notes what was given, for Qt's 'QDirEntryInfo::Native::Native(const
      QDirEntryInfo::Native &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qdirentryinfo-native.html#Native

      Parameters
      ----------

      other : QDirEntryInfo.Native
        Passed on as a value: Qt reads the C++ QDirEntryInfo::Native, which
        stays Python's own.
      """
      #  QDirEntryInfo::Native::Native(const QDirEntryInfo::Native &other)
      self._noteCreation(QDirEntryInfo.Native, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN13QDirEntryInfo6NativeC1ERKS0_',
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

    @staticmethod
    def ensureFilled(*__, **_) -> Never:
      """
      Qt's 'const QFileSystemMetaData
      &QDirEntryInfo::Native::ensureFilled(QFileSystemMetaData::MetaDataFlag
      what)': leans on 'QFileSystemEngine::fillMetaData(QFileSystemEntry
      const&, QFileSystemMetaData&,
      QFlags<QFileSystemMetaData::MetaDataFlag>)', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
      """
      raise NotImplementedError(
          "'QDirEntryInfo.Native.ensureFilled' has no cute function yet. "
          "Qt's 'const QFileSystemMetaData "
          "&QDirEntryInfo::Native::ensureFilled(QFileSystemMetaData::MetaDat"
          "aFlag what)': leans on "
          "'QFileSystemEngine::fillMetaData(QFileSystemEntry const&, "
          "QFileSystemMetaData&, "
          "QFlags<QFileSystemMetaData::MetaDataFlag>)', which Qt's source "
          "does not mark for use from outside Qt and has no code for that "
          "could be taken.")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDirEntryInfo'

  #  Qt's '~QDirEntryInfo()'. Naming it makes this a value class: Python owns
  #  every C++ QDirEntryInfo behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QDirEntryInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDirEntryInfo:
    """
    Gives a new QDirEntryInfo made by Qt's copy constructor: a C++
    QDirEntryInfo of its own, which Python owns, holding what this one holds.
    """
    return QDirEntryInfo(self)

  def __deepcopy__(self, memo: dict) -> QDirEntryInfo:
    """As '__copy__': C++ copies a QDirEntryInfo whole."""
    return QDirEntryInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDirEntryInfo::QDirEntryInfo()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdirentryinfo.html#QDirEntryInfo
    """
    #  QDirEntryInfo::QDirEntryInfo()
    self._noteCreation(QDirEntryInfo, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QDirEntryInfoC1Ev',
    ))

  @overload(QAbstractFileEngineIterator)
  @overload(NoneType)
  def __init__(
      self,
      iterator: Optional[QAbstractFileEngineIterator],
  ) -> None:
    """
    Notes what was given, for Qt's 'QDirEntryInfo::QDirEntryInfo(const
    QAbstractFileEngineIterator *iterator)', which is called at the first
    use.

    Qt's own words: https://doc.qt.io/qt-6/qdirentryinfo.html#QDirEntryInfo

    Parameters
    ----------

    iterator : Optional[QAbstractFileEngineIterator]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QDirEntryInfo::QDirEntryInfo(const QAbstractFileEngineIterator
    #      *iterator)
    self._noteCreation(QDirEntryInfo, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN13QDirEntryInfoC1EPK27QAbstractFileEngineIterator',
        self._addressOf(iterator),
    ))

  @overload(THIS)
  def __init__(self, other: QDirEntryInfo) -> None:
    """
    Notes what was given, for Qt's 'QDirEntryInfo::QDirEntryInfo(const
    QDirEntryInfo &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdirentryinfo.html#QDirEntryInfo

    Parameters
    ----------

    other : QDirEntryInfo
      Passed on as a value: Qt reads the C++ QDirEntryInfo, which stays
      Python's own.
    """
    #  QDirEntryInfo::QDirEntryInfo(const QDirEntryInfo &other)
    self._noteCreation(QDirEntryInfo, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QDirEntryInfoC1ERKS_', self._valueOf(other),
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

  def fileName(self) -> str:
    """
    Calls Qt's 'QString QDirEntryInfo::fileName()'.

    Qt's own words: https://doc.qt.io/qt-6/qdirentryinfo.html#fileName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDirEntryInfo::fileName()
    return self.uglySide.call('ritual_ZN13QDirEntryInfo8fileNameEv')

  def baseName(self) -> str:
    """
    Calls Qt's 'QString QDirEntryInfo::baseName()'.

    Qt's own words: https://doc.qt.io/qt-6/qdirentryinfo.html#baseName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDirEntryInfo::baseName()
    return self.uglySide.call('ritual_ZN13QDirEntryInfo8baseNameEv')

  def completeBaseName(self) -> str:
    """
    Calls Qt's 'QString QDirEntryInfo::completeBaseName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdirentryinfo.html#completeBaseName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDirEntryInfo::completeBaseName()
    return self.uglySide.call('ritual_ZN13QDirEntryInfo16completeBaseNameEv')

  def suffix(self) -> str:
    """
    Calls Qt's 'QString QDirEntryInfo::suffix()'.

    Qt's own words: https://doc.qt.io/qt-6/qdirentryinfo.html#suffix

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDirEntryInfo::suffix()
    return self.uglySide.call('ritual_ZN13QDirEntryInfo6suffixEv')

  def completeSuffix(self) -> str:
    """
    Calls Qt's 'QString QDirEntryInfo::completeSuffix()'.

    Qt's own words: https://doc.qt.io/qt-6/qdirentryinfo.html#completeSuffix

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDirEntryInfo::completeSuffix()
    return self.uglySide.call('ritual_ZN13QDirEntryInfo14completeSuffixEv')

  def filePath(self) -> str:
    """
    Calls Qt's 'QString QDirEntryInfo::filePath()'.

    Qt's own words: https://doc.qt.io/qt-6/qdirentryinfo.html#filePath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDirEntryInfo::filePath()
    return self.uglySide.call('ritual_ZN13QDirEntryInfo8filePathEv')

  @staticmethod
  def absoluteFilePath(*__, **_) -> Never:
    """
    Qt's 'QString QDirEntryInfo::absoluteFilePath()': leans on
    'QFileSystemEngine::fillMetaData(QFileSystemEntry const&,
    QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QDirEntryInfo.absoluteFilePath' has no cute function yet. Qt's "
        "'QString QDirEntryInfo::absoluteFilePath()': leans on "
        "'QFileSystemEngine::fillMetaData(QFileSystemEntry const&, "
        "QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def absolutePath(*__, **_) -> Never:
    """
    Qt's 'QString QDirEntryInfo::absolutePath()': leans on
    'QFileSystemEngine::fillMetaData(QFileSystemEntry const&,
    QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QDirEntryInfo.absolutePath' has no cute function yet. Qt's "
        "'QString QDirEntryInfo::absolutePath()': leans on "
        "'QFileSystemEngine::fillMetaData(QFileSystemEntry const&, "
        "QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def bundleName(*__, **_) -> Never:
    """
    Qt's 'QString QDirEntryInfo::bundleName()': leans on
    'QFileSystemEngine::fillMetaData(QFileSystemEntry const&,
    QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QDirEntryInfo.bundleName' has no cute function yet. Qt's 'QString "
        "QDirEntryInfo::bundleName()': leans on "
        "'QFileSystemEngine::fillMetaData(QFileSystemEntry const&, "
        "QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def canonicalFilePath(*__, **_) -> Never:
    """
    Qt's 'QString QDirEntryInfo::canonicalFilePath()': leans on
    'QFileSystemEngine::fillMetaData(QFileSystemEntry const&,
    QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QDirEntryInfo.canonicalFilePath' has no cute function yet. Qt's "
        "'QString QDirEntryInfo::canonicalFilePath()': leans on "
        "'QFileSystemEngine::fillMetaData(QFileSystemEntry const&, "
        "QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def exists(*__, **_) -> Never:
    """
    Qt's 'bool QDirEntryInfo::exists()': leans on
    'QFileSystemEngine::fillMetaData(QFileSystemEntry const&,
    QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QDirEntryInfo.exists' has no cute function yet. Qt's 'bool "
        "QDirEntryInfo::exists()': leans on "
        "'QFileSystemEngine::fillMetaData(QFileSystemEntry const&, "
        "QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def fileInfo(*__, **_) -> Never:
    """
    Qt's 'const QFileInfo &QDirEntryInfo::fileInfo()': leans on
    'QFileSystemEngine::fillMetaData(QFileSystemEntry const&,
    QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QDirEntryInfo.fileInfo' has no cute function yet. Qt's 'const "
        "QFileInfo &QDirEntryInfo::fileInfo()': leans on "
        "'QFileSystemEngine::fillMetaData(QFileSystemEntry const&, "
        "QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def fileTime(*__, **_) -> Never:
    """
    Qt's 'QDateTime QDirEntryInfo::fileTime(QFile::FileTime type, const
    QTimeZone &tz)': leans on
    'QFileSystemEngine::fillMetaData(QFileSystemEntry const&,
    QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QDirEntryInfo.fileTime' has no cute function yet. Qt's 'QDateTime "
        "QDirEntryInfo::fileTime(QFile::FileTime type, const QTimeZone "
        "&tz)': leans on 'QFileSystemEngine::fillMetaData(QFileSystemEntry "
        "const&, QFileSystemMetaData&, "
        "QFlags<QFileSystemMetaData::MetaDataFlag>)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def isDir(*__, **_) -> Never:
    """
    Qt's 'bool QDirEntryInfo::isDir()': leans on
    'QFileSystemEngine::fillMetaData(QFileSystemEntry const&,
    QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QDirEntryInfo.isDir' has no cute function yet. Qt's 'bool "
        "QDirEntryInfo::isDir()': leans on "
        "'QFileSystemEngine::fillMetaData(QFileSystemEntry const&, "
        "QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def isExecutable(*__, **_) -> Never:
    """
    Qt's 'bool QDirEntryInfo::isExecutable()': leans on
    'QFileSystemEngine::fillMetaData(QFileSystemEntry const&,
    QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QDirEntryInfo.isExecutable' has no cute function yet. Qt's 'bool "
        "QDirEntryInfo::isExecutable()': leans on "
        "'QFileSystemEngine::fillMetaData(QFileSystemEntry const&, "
        "QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def isFile(*__, **_) -> Never:
    """
    Qt's 'bool QDirEntryInfo::isFile()': leans on
    'QFileSystemEngine::fillMetaData(QFileSystemEntry const&,
    QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QDirEntryInfo.isFile' has no cute function yet. Qt's 'bool "
        "QDirEntryInfo::isFile()': leans on "
        "'QFileSystemEngine::fillMetaData(QFileSystemEntry const&, "
        "QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def isHidden(*__, **_) -> Never:
    """
    Qt's 'bool QDirEntryInfo::isHidden()': leans on
    'QFileSystemEngine::fillMetaData(QFileSystemEntry const&,
    QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QDirEntryInfo.isHidden' has no cute function yet. Qt's 'bool "
        "QDirEntryInfo::isHidden()': leans on "
        "'QFileSystemEngine::fillMetaData(QFileSystemEntry const&, "
        "QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def isReadable(*__, **_) -> Never:
    """
    Qt's 'bool QDirEntryInfo::isReadable()': leans on
    'QFileSystemEngine::fillMetaData(QFileSystemEntry const&,
    QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QDirEntryInfo.isReadable' has no cute function yet. Qt's 'bool "
        "QDirEntryInfo::isReadable()': leans on "
        "'QFileSystemEngine::fillMetaData(QFileSystemEntry const&, "
        "QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def isSymLink(*__, **_) -> Never:
    """
    Qt's 'bool QDirEntryInfo::isSymLink()': leans on
    'QFileSystemEngine::fillMetaData(QFileSystemEntry const&,
    QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QDirEntryInfo.isSymLink' has no cute function yet. Qt's 'bool "
        "QDirEntryInfo::isSymLink()': leans on "
        "'QFileSystemEngine::fillMetaData(QFileSystemEntry const&, "
        "QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def isSymbolicLink(*__, **_) -> Never:
    """
    Qt's 'bool QDirEntryInfo::isSymbolicLink()': leans on
    'QFileSystemEngine::fillMetaData(QFileSystemEntry const&,
    QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QDirEntryInfo.isSymbolicLink' has no cute function yet. Qt's "
        "'bool QDirEntryInfo::isSymbolicLink()': leans on "
        "'QFileSystemEngine::fillMetaData(QFileSystemEntry const&, "
        "QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def isWritable(*__, **_) -> Never:
    """
    Qt's 'bool QDirEntryInfo::isWritable()': leans on
    'QFileSystemEngine::fillMetaData(QFileSystemEntry const&,
    QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QDirEntryInfo.isWritable' has no cute function yet. Qt's 'bool "
        "QDirEntryInfo::isWritable()': leans on "
        "'QFileSystemEngine::fillMetaData(QFileSystemEntry const&, "
        "QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def query(*__, **_) -> Never:
    """
    Qt's 'QDirEntryInfo::query': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QDirEntryInfo.query' has no cute function yet. Qt's "
        "'QDirEntryInfo::query': a template: a pattern and no single "
        "function.")

  @staticmethod
  def size(*__, **_) -> Never:
    """
    Qt's 'qint64 QDirEntryInfo::size()': leans on
    'QFileSystemEngine::fillMetaData(QFileSystemEntry const&,
    QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QDirEntryInfo.size' has no cute function yet. Qt's 'qint64 "
        "QDirEntryInfo::size()': leans on "
        "'QFileSystemEngine::fillMetaData(QFileSystemEntry const&, "
        "QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def visit(*__, **_) -> Never:
    """
    Qt's 'QDirEntryInfo::visit': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QDirEntryInfo.visit' has no cute function yet. Qt's "
        "'QDirEntryInfo::visit': a template: a pattern and no single "
        "function.")
