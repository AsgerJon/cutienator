"""
QFileInfoPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qfileinfo_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QFileInfoPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QAbstractFileEngine, QFileDevice, QSharedData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QDateTime, QFileInfo, QFileSystemEntry, QFileSystemMetaData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFileInfo = WAIT['QFileInfo']
  QFileSystemEntry = WAIT['QFileSystemEntry']
  QFileSystemMetaData = WAIT['QFileSystemMetaData']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFileInfoPrivate(QSharedData):
  """
  The cute side of Qt's QFileInfoPrivate: a plain Python object standing in
  front of one C++ QFileInfoPrivate.

  It is built on the cute 'QSharedData', as Qt's QFileInfoPrivate is built on
  Qt's QSharedData, and has everything that class has.

  C++ hands a QFileInfoPrivate around as a copy, so every C++
  QFileInfoPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QFileInfoPrivate that has a ritual and that Python
  can call so far, 7 names in all: 'get', 'clearFlags', 'clear',
  'getFileFlags', 'getFileTime', 'getCachedFlag', 'setCachedFlag'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QFileInfoPrivate that Python can read are attributes, 7 in all:
  'fileEntry', 'metaData', 'cachedFlags', 'isDefaultConstructed',
  'cache_enabled', 'fileFlags', 'fileSize'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFileInfoPrivate::~QFileInfoPrivate()': the destructor: Python
    removes its C++ QFileInfoPrivate by it, and has no other use for it.

  What has no ritual
  ------------------

  7 of the 17 functions Qt declares: 5 leans on 'QFileSystemEngine; 2 a
  template.

  What to expect
  --------------

  - The C++ QFileInfoPrivate is created at the first use, not by
    'QFileInfoPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QFileInfoPrivate back gives a copy the ritual made
    for Python, in a new cute QFileInfoPrivate.
  - Each name of Qt's QFileInfoPrivate that has no cute function yet,
    'checkAttribute', 'getFileName', 'getFileOwner', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QFileInfo)
  @overload(NoneType)
  def get(fi: Optional[QFileInfo]) -> Optional[QFileInfoPrivate]:
    """
    Calls Qt's 'QFileInfoPrivate *QFileInfoPrivate::get(QFileInfo *fi)'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfoprivate.html#get

    Parameters
    ----------

    fi : Optional[QFileInfo]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QFileInfoPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFileInfoPrivate *QFileInfoPrivate::get(QFileInfo *fi)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN16QFileInfoPrivate3getEP9QFileInfo',
        CuteMixin._addressOf(fi),
    )
    return QFileInfoPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFileInfoPrivate'

  #  Qt's '~QFileInfoPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QFileInfoPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QFileInfoPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFileInfoPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  fileEntry = Field()
  metaData = Field()
  cachedFlags = Field()
  isDefaultConstructed = Field()
  cache_enabled = Field()
  fileFlags = Field()
  fileSize = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileEntry.GET
  def _getFileEntry(self) -> QFileSystemEntry:
    """
    Reads Qt's data member 'QFileSystemEntry QFileInfoPrivate::fileEntry' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QFileInfoPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QFileSystemEntry QFileInfoPrivate::fileEntry
    address = self.uglySide.call('ritual_get_16QFileInfoPrivate9fileEntry')
    from . import QFileSystemEntry
    return QFileSystemEntry._cuteInside(address, self)

  @metaData.GET
  def _getMetaData(self) -> QFileSystemMetaData:
    """
    Reads Qt's data member 'QFileSystemMetaData QFileInfoPrivate::metaData'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QFileInfoPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QFileSystemMetaData QFileInfoPrivate::metaData
    address = self.uglySide.call('ritual_get_16QFileInfoPrivate8metaData')
    from . import QFileSystemMetaData
    return QFileSystemMetaData._cuteInside(address, self)

  @cachedFlags.GET
  def _getCachedFlags(self) -> int:
    """
    Reads Qt's data member 'uint QFileInfoPrivate::cachedFlags'.
    """
    #  reads the data member uint QFileInfoPrivate::cachedFlags
    return self.uglySide.call('ritual_get_16QFileInfoPrivate11cachedFlags')

  @isDefaultConstructed.GET
  def _getIsDefaultConstructed(self) -> bool:
    """
    Reads Qt's data member 'bool QFileInfoPrivate::isDefaultConstructed'.
    """
    #  reads the data member const bool
    #      QFileInfoPrivate::isDefaultConstructed
    return self.uglySide.call(
        'ritual_get_16QFileInfoPrivate20isDefaultConstructed',
    )

  @cache_enabled.GET
  def _getCache_enabled(self) -> bool:
    """
    Reads Qt's data member 'bool QFileInfoPrivate::cache_enabled'.
    """
    #  reads the data member bool QFileInfoPrivate::cache_enabled
    return self.uglySide.call('ritual_get_16QFileInfoPrivate13cache_enabled')

  @fileFlags.GET
  def _getFileFlags(self) -> int:
    """
    Reads Qt's data member 'uint QFileInfoPrivate::fileFlags'.
    """
    #  reads the data member uint QFileInfoPrivate::fileFlags
    return self.uglySide.call('ritual_get_16QFileInfoPrivate9fileFlags')

  @fileSize.GET
  def _getFileSize(self) -> int:
    """
    Reads Qt's data member 'qint64 QFileInfoPrivate::fileSize'.
    """
    #  reads the data member qint64 QFileInfoPrivate::fileSize
    return self.uglySide.call('ritual_get_16QFileInfoPrivate8fileSize')

  @overload(QAbstractFileEngine.FileFlags)
  def getFileFlags(self, request: QAbstractFileEngine.FileFlags) -> int:
    """
    Calls Qt's 'uint
    QFileInfoPrivate::getFileFlags(QAbstractFileEngine::FileFlags a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfoprivate.html#getFileFlags

    Parameters
    ----------

    request : QAbstractFileEngine.FileFlags
      Passed on as its number.
    """
    #  uint QFileInfoPrivate::getFileFlags(QAbstractFileEngine::FileFlags a0)
    #      const
    return self.uglySide.call(
        'ritual_ZNK16QFileInfoPrivate12getFileFlagsE6QFlagsIN19QAbstractFil'
        'eEngine8FileFlagEE',
        request.value,
    )

  @overload(QFileDevice.FileTime)
  def getFileTime(
      self,
      request: QFileDevice.FileTime,
  ) -> Optional[QDateTime]:
    """
    Calls Qt's 'QDateTime &QFileInfoPrivate::getFileTime(QFile::FileTime a0)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfoprivate.html#getFileTime

    Parameters
    ----------

    request : QFileDevice.FileTime
      Passed on as its number.

    Returns
    -------

    Optional[QDateTime]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDateTime &QFileInfoPrivate::getFileTime(QFile::FileTime a0) const
    address = self.uglySide.call(
        'ritual_ZNK16QFileInfoPrivate11getFileTimeEN11QFileDevice8FileTimeE',
        request.value,
    )
    from . import QDateTime
    return QDateTime._cuteAt(address)

  @overload(int)
  def getCachedFlag(self, c: int) -> bool:
    """
    Calls Qt's 'bool QFileInfoPrivate::getCachedFlag(uint c) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfoprivate.html#getCachedFlag

    Parameters
    ----------

    c : int
      Passed on as it is.
    """
    #  bool QFileInfoPrivate::getCachedFlag(uint c) const
    return self.uglySide.call(
        'ritual_ZNK16QFileInfoPrivate13getCachedFlagEj', c,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileEntry.SET
  def _setFileEntry(self, value: QFileSystemEntry) -> None:
    """
    Writes Qt's data member 'QFileSystemEntry QFileInfoPrivate::fileEntry'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QFileSystemEntry
    if not isinstance(value, QFileSystemEntry):
      raise TypeException('fileEntry', value, QFileSystemEntry)
    #  writes the data member QFileSystemEntry QFileInfoPrivate::fileEntry
    self.uglySide.call(
        'ritual_set_16QFileInfoPrivate9fileEntry', self._valueOf(value),
    )

  @metaData.SET
  def _setMetaData(self, value: QFileSystemMetaData) -> None:
    """
    Writes Qt's data member 'QFileSystemMetaData QFileInfoPrivate::metaData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QFileSystemMetaData
    if not isinstance(value, QFileSystemMetaData):
      raise TypeException('metaData', value, QFileSystemMetaData)
    #  writes the data member QFileSystemMetaData QFileInfoPrivate::metaData
    self.uglySide.call(
        'ritual_set_16QFileInfoPrivate8metaData', self._valueOf(value),
    )

  @cachedFlags.SET
  def _setCachedFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QFileInfoPrivate::cachedFlags'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('cachedFlags', value, int)
    #  writes the data member uint QFileInfoPrivate::cachedFlags
    self.uglySide.call('ritual_set_16QFileInfoPrivate11cachedFlags', value)

  @cache_enabled.SET
  def _setCache_enabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QFileInfoPrivate::cache_enabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cache_enabled', value, bool)
    #  writes the data member bool QFileInfoPrivate::cache_enabled
    self.uglySide.call('ritual_set_16QFileInfoPrivate13cache_enabled', value)

  @fileFlags.SET
  def _setFileFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QFileInfoPrivate::fileFlags'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fileFlags', value, int)
    #  writes the data member uint QFileInfoPrivate::fileFlags
    self.uglySide.call('ritual_set_16QFileInfoPrivate9fileFlags', value)

  @fileSize.SET
  def _setFileSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QFileInfoPrivate::fileSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fileSize', value, int)
    #  writes the data member qint64 QFileInfoPrivate::fileSize
    self.uglySide.call('ritual_set_16QFileInfoPrivate8fileSize', value)

  @overload(int)
  def setCachedFlag(self, c: int) -> None:
    """
    Calls Qt's 'void QFileInfoPrivate::setCachedFlag(uint c) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfoprivate.html#setCachedFlag

    Parameters
    ----------

    c : int
      Passed on as it is.
    """
    #  void QFileInfoPrivate::setCachedFlag(uint c) const
    self.uglySide.call('ritual_ZNK16QFileInfoPrivate13setCachedFlagEj', c)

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
    Notes what was given, for Qt's 'QFileInfoPrivate::QFileInfoPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfoprivate.html#QFileInfoPrivate
    """
    #  QFileInfoPrivate::QFileInfoPrivate()
    self._noteCreation(QFileInfoPrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QFileInfoPrivateC1Ev',
    ))

  @overload(QFileSystemEntry, QFileSystemMetaData, QAbstractFileEngine)
  @overload(QFileSystemEntry, QFileSystemMetaData, NoneType)
  def __init__(
      self,
      file: QFileSystemEntry,
      data: QFileSystemMetaData,
      engine: Optional[QAbstractFileEngine],
  ) -> None:
    """
    Notes what was given, for Qt's 'QFileInfoPrivate::QFileInfoPrivate(const
    QFileSystemEntry &file, const QFileSystemMetaData &data,
    std::unique_ptr<QAbstractFileEngine> engine)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfoprivate.html#QFileInfoPrivate

    Parameters
    ----------

    file : QFileSystemEntry
      Passed on as a value: Qt reads the C++ QFileSystemEntry, which stays
      Python's own.

    data : QFileSystemMetaData
      Passed on as a value: Qt reads the C++ QFileSystemMetaData, which stays
      Python's own.

    engine : Optional[QAbstractFileEngine]
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QAbstractFileEngine> of C++; Python must have owned it
      alone. None is passed on as no object.
    """
    #  QFileInfoPrivate::QFileInfoPrivate(const QFileSystemEntry &file, const
    #      QFileSystemMetaData &data, std::unique_ptr<QAbstractFileEngine>
    #      engine)
    self._noteCreation(QFileInfoPrivate, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QFileInfoPrivateC1ERK16QFileSystemEntryRK19QFileSystemM'
        'etaDataSt10unique_ptrI19QAbstractFileEngineSt14default_deleteIS7_E'
        'E',
        self._valueOf(file), self._valueOf(data), self._addressOf(engine),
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

  def clearFlags(self) -> None:
    """
    Calls Qt's 'void QFileInfoPrivate::clearFlags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfoprivate.html#clearFlags
    """
    #  void QFileInfoPrivate::clearFlags() const
    self.uglySide.call('ritual_ZNK16QFileInfoPrivate10clearFlagsEv')

  def clear(self) -> None:
    """
    Calls Qt's 'void QFileInfoPrivate::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfoprivate.html#clear
    """
    #  void QFileInfoPrivate::clear()
    self.uglySide.call('ritual_ZN16QFileInfoPrivate5clearEv')

  @staticmethod
  def checkAttribute(*__, **_) -> Never:
    """
    Qt's 'QFileInfoPrivate::checkAttribute': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QFileInfoPrivate.checkAttribute' has no cute function yet. Qt's "
        "'QFileInfoPrivate::checkAttribute': a template: a pattern and no "
        "single function.")

  @staticmethod
  def getFileName(*__, **_) -> Never:
    """
    Qt's 'QString QFileInfoPrivate::getFileName(QAbstractFileEngine::FileName
    a0) const': leans on 'QFileSystemEngine::absoluteName(QFileSystemEntry
    const&)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QFileInfoPrivate.getFileName' has no cute function yet. Qt's "
        "'QString "
        "QFileInfoPrivate::getFileName(QAbstractFileEngine::FileName a0) "
        "const': leans on 'QFileSystemEngine::absoluteName(QFileSystemEntry "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def getFileOwner(*__, **_) -> Never:
    """
    Qt's 'QString
    QFileInfoPrivate::getFileOwner(QAbstractFileEngine::FileOwner own)
    const': leans on 'QFileSystemEngine::fillMetaData(QFileSystemEntry
    const&, QFileSystemMetaData&,
    QFlags<QFileSystemMetaData::MetaDataFlag>)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QFileInfoPrivate.getFileOwner' has no cute function yet. Qt's "
        "'QString "
        "QFileInfoPrivate::getFileOwner(QAbstractFileEngine::FileOwner own) "
        "const': leans on 'QFileSystemEngine::fillMetaData(QFileSystemEntry "
        "const&, QFileSystemMetaData&, "
        "QFlags<QFileSystemMetaData::MetaDataFlag>)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")
