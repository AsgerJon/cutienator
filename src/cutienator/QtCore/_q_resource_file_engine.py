"""
QResourceFileEngine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qresource_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QResourceFileEngine to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from . import QAbstractFileEngine, QDirListing, QFileDevice, QIODeviceBase
from . import QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QAbstractFileEngineIterator, QDateTime

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QResourceFileEngine(QAbstractFileEngine):
  """
  The cute side of Qt's QResourceFileEngine: a plain Python object standing
  in front of one C++ QResourceFileEngine.

  It is built on the cute 'QAbstractFileEngine', as Qt's QResourceFileEngine
  is built on Qt's QAbstractFileEngine, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QResourceFileEngine that has a ritual and that
  Python can call so far, 18 names in all: 'd_func', 'setFileName', 'open',
  'close', 'flush', 'size', 'pos', 'atEnd', 'seek', 'read', 'caseSensitive',
  'fileFlags', 'fileName', 'ownerId', 'fileTime', 'beginEntryList',
  'extension', 'supportsExtension'. None can be made from Python: one comes
  out of a function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QResourceFileEnginePrivate *QResourceFileEngine::d_func()
    const': takes in Python what 'QResourceFileEnginePrivate
    *QResourceFileEngine::d_func()' takes.
  - Qt's 'QResourceFileEngine::~QResourceFileEngine()': the destructor:
    Python never removes a C++ QResourceFileEngine.

  What has no ritual
  ------------------

  1 of the 21 functions Qt declares: 1 leans on 'QResourceFileEnginePrivate.

  What to expect
  --------------

  - The C++ QResourceFileEngine is created at the first use, not by
    'QResourceFileEngine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QResourceFileEngine.
  - Each name of Qt's QResourceFileEngine that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QResourceFileEngine'

  #  A C++ QResourceFileEngine Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QResourceFileEngine'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def size(self) -> int:
    """
    Calls Qt's 'qint64 QResourceFileEngine::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qresourcefileengine.html#size
    """
    #  qint64 QResourceFileEngine::size() const
    ritual = 'ritual_ZNK19QResourceFileEngine4sizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QResourceFileEngine4sizeEv'
    return self.uglySide.call(ritual)

  def pos(self) -> int:
    """
    Calls Qt's 'qint64 QResourceFileEngine::pos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qresourcefileengine.html#pos
    """
    #  qint64 QResourceFileEngine::pos() const
    ritual = 'ritual_ZNK19QResourceFileEngine3posEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QResourceFileEngine3posEv'
    return self.uglySide.call(ritual)

  def atEnd(self) -> bool:
    """
    Calls Qt's 'bool QResourceFileEngine::atEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qresourcefileengine.html#atEnd
    """
    #  bool QResourceFileEngine::atEnd() const
    ritual = 'ritual_ZNK19QResourceFileEngine5atEndEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QResourceFileEngine5atEndEv'
    return self.uglySide.call(ritual)

  def caseSensitive(self) -> bool:
    """
    Calls Qt's 'bool QResourceFileEngine::caseSensitive() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qresourcefileengine.html#caseSensitive
    """
    #  bool QResourceFileEngine::caseSensitive() const
    ritual = 'ritual_ZNK19QResourceFileEngine13caseSensitiveEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QResourceFileEngine13caseSensitiveEv'
    return self.uglySide.call(ritual)

  @overload(QAbstractFileEngine.FileFlags)
  def fileFlags(
      self,
      type: QAbstractFileEngine.FileFlags,
  ) -> QAbstractFileEngine.FileFlags:
    """
    Calls Qt's 'FileFlags QResourceFileEngine::fileFlags(FileFlags type)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qresourcefileengine.html#fileFlags

    Parameters
    ----------

    type : QAbstractFileEngine.FileFlags
      Passed on as its number.

    Returns
    -------

    QAbstractFileEngine.FileFlags
      The value standing for the combination Qt gave back.
    """
    #  FileFlags QResourceFileEngine::fileFlags(FileFlags type) const
    ritual = (
        'ritual_ZNK19QResourceFileEngine9fileFlagsE6QFlagsIN19QAbstractFile'
        'Engine8FileFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK19QResourceFileEngine9fileFlagsE6QFlagsIN19QAbstra'
          'ctFileEngine8FileFlagEE')
    return QAbstractFileEngine.FileFlags(self.uglySide.call(
        ritual, type.value,
    ))

  @overload(QAbstractFileEngine.FileName)
  def fileName(self, file: QAbstractFileEngine.FileName) -> str:
    """
    Calls Qt's 'QString
    QResourceFileEngine::fileName(QAbstractFileEngine::FileName file) const'.

    Qt's own words: https://doc.qt.io/qt-6/qresourcefileengine.html#fileName

    Parameters
    ----------

    file : QAbstractFileEngine.FileName
      Passed on as its number.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QResourceFileEngine::fileName(QAbstractFileEngine::FileName
    #      file) const
    ritual = (
        'ritual_ZNK19QResourceFileEngine8fileNameEN19QAbstractFileEngine8Fi'
        'leNameE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK19QResourceFileEngine8fileNameEN19QAbstractFileEng'
          'ine8FileNameE')
    return self.uglySide.call(ritual, file.value)

  @overload(QAbstractFileEngine.FileOwner)
  def ownerId(self, a0: QAbstractFileEngine.FileOwner) -> int:
    """
    Calls Qt's 'uint QResourceFileEngine::ownerId(FileOwner a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qresourcefileengine.html#ownerId

    Parameters
    ----------

    a0 : QAbstractFileEngine.FileOwner
      Passed on as its number.
    """
    #  uint QResourceFileEngine::ownerId(FileOwner a0) const
    ritual = (
        'ritual_ZNK19QResourceFileEngine7ownerIdEN19QAbstractFileEngine9Fil'
        'eOwnerE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK19QResourceFileEngine7ownerIdEN19QAbstractFileEngi'
          'ne9FileOwnerE')
    return self.uglySide.call(ritual, a0.value)

  @overload(QFileDevice.FileTime)
  def fileTime(self, time: QFileDevice.FileTime) -> QDateTime:
    """
    Calls Qt's 'QDateTime QResourceFileEngine::fileTime(QFile::FileTime time)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qresourcefileengine.html#fileTime

    Parameters
    ----------

    time : QFileDevice.FileTime
      Passed on as its number.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QResourceFileEngine::fileTime(QFile::FileTime time) const
    ritual = (
        'ritual_ZNK19QResourceFileEngine8fileTimeEN11QFileDevice8FileTimeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK19QResourceFileEngine8fileTimeEN11QFileDevice8File'
          'TimeE')
    address = self.uglySide.call(ritual, time.value)
    from . import QDateTime
    return QDateTime._cuteOwning(address)

  @overload(QAbstractFileEngine.Extension)
  def supportsExtension(
      self,
      extension: QAbstractFileEngine.Extension,
  ) -> bool:
    """
    Calls Qt's 'bool QResourceFileEngine::supportsExtension(Extension
    extension) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qresourcefileengine.html#supportsExtension

    Parameters
    ----------

    extension : QAbstractFileEngine.Extension
      Passed on as its number.
    """
    #  bool QResourceFileEngine::supportsExtension(Extension extension) const
    ritual = (
        'ritual_ZNK19QResourceFileEngine17supportsExtensionEN19QAbstractFil'
        'eEngine9ExtensionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK19QResourceFileEngine17supportsExtensionEN19QAbstr'
          'actFileEngine9ExtensionE')
    return self.uglySide.call(ritual, extension.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setFileName(self, file: str) -> None:
    """
    Calls Qt's 'void QResourceFileEngine::setFileName(const QString &file)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qresourcefileengine.html#setFileName

    Parameters
    ----------

    file : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QResourceFileEngine::setFileName(const QString &file)
    ritual = 'ritual_ZN19QResourceFileEngine11setFileNameERK7QString'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QResourceFileEngine11setFileNameERK7QString'
    self.uglySide.call(ritual, file)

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
    Qt's 'QResourceFileEngine::QResourceFileEngine(const QString &path)':
    leans on 'QResourceFileEnginePrivate::unmapUncompressed_sys()', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QResourceFileEngine.__init__' has no cute function yet. Qt's "
        "'QResourceFileEngine::QResourceFileEngine(const QString &path)': "
        "leans on 'QResourceFileEnginePrivate::unmapUncompressed_sys()', "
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

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QResourceFileEnginePrivate *QResourceFileEngine::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qresourcefileengine.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QResourceFileEnginePrivate *', as a
      number; None when Qt gave back no address.
    """
    #  QResourceFileEnginePrivate *QResourceFileEngine::d_func()
    return self.uglySide.call('ritual_ZN19QResourceFileEngine6d_funcEv')

  @overload(QIODeviceBase.OpenMode, QFileDevice.Permissions)
  @overload(QIODeviceBase.OpenMode, NoneType)
  def open(
      self,
      flags: QIODeviceBase.OpenMode,
      permissions: Optional[QFileDevice.Permissions],
  ) -> bool:
    """
    Calls Qt's 'bool QResourceFileEngine::open(QIODevice::OpenMode flags,
    std::optional<QFile::Permissions> permissions)'.

    Qt's own words: https://doc.qt.io/qt-6/qresourcefileengine.html#open

    Parameters
    ----------

    flags : QIODeviceBase.OpenMode
      Passed on as its number.

    permissions : Optional[QFileDevice.Permissions]
      Passed on as its number. None is passed on as no value.
    """
    #  bool QResourceFileEngine::open(QIODevice::OpenMode flags,
    #      std::optional<QFile::Permissions> permissions)
    permissions = self._memoryOf(
        None if permissions is None else [permissions.value], ctypes.c_longlong)
    return self.uglySide.call(
        'ritual_ZN19QResourceFileEngine4openE6QFlagsIN13QIODeviceBase12Open'
        'ModeFlagEESt8optionalIS0_IN11QFileDevice10PermissionEEE',
        flags.value, permissions[0],
    )

  def close(self) -> bool:
    """
    Calls Qt's 'bool QResourceFileEngine::close()'.

    Qt's own words: https://doc.qt.io/qt-6/qresourcefileengine.html#close
    """
    #  bool QResourceFileEngine::close()
    ritual = 'ritual_ZN19QResourceFileEngine5closeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QResourceFileEngine5closeEv'
    return self.uglySide.call(ritual)

  def flush(self) -> bool:
    """
    Calls Qt's 'bool QResourceFileEngine::flush()'.

    Qt's own words: https://doc.qt.io/qt-6/qresourcefileengine.html#flush
    """
    #  bool QResourceFileEngine::flush()
    ritual = 'ritual_ZN19QResourceFileEngine5flushEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QResourceFileEngine5flushEv'
    return self.uglySide.call(ritual)

  @overload(int)
  def seek(self, pos: int) -> bool:
    """
    Calls Qt's 'bool QResourceFileEngine::seek(qint64 a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qresourcefileengine.html#seek

    Parameters
    ----------

    pos : int
      Passed on as it is.
    """
    #  bool QResourceFileEngine::seek(qint64 a0)
    ritual = 'ritual_ZN19QResourceFileEngine4seekEx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QResourceFileEngine4seekEx'
    return self.uglySide.call(ritual, pos)

  @overload(object, int)
  def read(self, data: object, maxlen: int) -> int:
    """
    Calls Qt's 'qint64 QResourceFileEngine::read(char *data, qint64 maxlen)'.

    Qt's own words: https://doc.qt.io/qt-6/qresourcefileengine.html#read

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    maxlen : int
      Passed on as it is.
    """
    #  qint64 QResourceFileEngine::read(char *data, qint64 maxlen)
    data = self._memoryOf(data, ctypes.c_char, True)
    ritual = 'ritual_ZN19QResourceFileEngine4readEPcx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QResourceFileEngine4readEPcx'
    return self.uglySide.call(ritual, data[0], maxlen)

  @overload(str, QDirListing.IteratorFlags, QStringList)
  def beginEntryList(
      self,
      path: str,
      filters: QDirListing.IteratorFlags,
      filterNames: QStringList,
  ) -> Optional[QAbstractFileEngineIterator]:
    """
    Calls Qt's 'IteratorUniquePtr QResourceFileEngine::beginEntryList(const
    QString &path, QDirListing::IteratorFlags filters, const QStringList
    &filterNames)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qresourcefileengine.html#beginEntryList

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    filters : QDirListing.IteratorFlags
      Passed on as its number.

    filterNames : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[QAbstractFileEngineIterator]
      The object Qt gave out of its
      std::unique_ptr<QAbstractFileEngineIterator>, which Python owns from
      here on; None when there was none.
    """
    #  IteratorUniquePtr QResourceFileEngine::beginEntryList(const QString
    #      &path, QDirListing::IteratorFlags filters, const QStringList
    #      &filterNames)
    address = self.uglySide.call(
        'ritual_ZN19QResourceFileEngine14beginEntryListERK7QString6QFlagsIN'
        '11QDirListing12IteratorFlagEERK5QListIS0_E',
        path, filters.value, self._valueOf(filterNames),
    )
    from . import QAbstractFileEngineIterator
    return QAbstractFileEngineIterator._cuteTaken(address)

  @overload(QAbstractFileEngine.Extension)
  @overload(
      QAbstractFileEngine.Extension, QAbstractFileEngine.ExtensionOption,
  )
  @overload(QAbstractFileEngine.Extension, NoneType)
  @overload(
      QAbstractFileEngine.Extension, QAbstractFileEngine.ExtensionOption,
      QAbstractFileEngine.ExtensionReturn,
  )
  @overload(
      QAbstractFileEngine.Extension, QAbstractFileEngine.ExtensionOption,
      NoneType,
  )
  @overload(
      QAbstractFileEngine.Extension, NoneType,
      QAbstractFileEngine.ExtensionReturn,
  )
  @overload(QAbstractFileEngine.Extension, NoneType, NoneType)
  def extension(
      self,
      extension: QAbstractFileEngine.Extension,
      option: Optional[QAbstractFileEngine.ExtensionOption] = None,
      output: Optional[QAbstractFileEngine.ExtensionReturn] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QResourceFileEngine::extension(Extension extension,
    const ExtensionOption *option, ExtensionReturn *output)'.

    Qt's own words: https://doc.qt.io/qt-6/qresourcefileengine.html#extension

    Parameters
    ----------

    extension : QAbstractFileEngine.Extension
      Passed on as its number.

    option : Optional[QAbstractFileEngine.ExtensionOption]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    output : Optional[QAbstractFileEngine.ExtensionReturn]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  bool QResourceFileEngine::extension(Extension extension, const
    #      ExtensionOption *option, ExtensionReturn *output)
    return self.uglySide.call(
        'ritual_ZN19QResourceFileEngine9extensionEN19QAbstractFileEngine9Ex'
        'tensionEPKNS0_15ExtensionOptionEPNS0_15ExtensionReturnE',
        extension.value, self._addressOf(option), self._addressOf(output),
    )
