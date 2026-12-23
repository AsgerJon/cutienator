"""
QResource binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qresource.h, Qt 6.12.0. Changes made here are lost, save
#  'registerResource', 'unregisterResource', '_cuteRegistered', '_isWhole'
#  and '__doc__', written by hand on 2026-12-15, and 'uncompressedData',
#  written by hand on 2026-12-22, and 'data', written by hand on 2026-12-23,
#  and '_isWhole', '_isTreeWhole', written by hand on 2026-12-23, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QByteArray, QDateTime, QLocale
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QLocale = WAIT['QLocale']


class QResource(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QResource: a plain Python object standing in front of
  one C++ QResource.

  Nothing of Qt takes a QResource over once a program made it, so the C++
  QResource behind a cute one a program made is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes, and
  its destructor runs then, as it does in C++ at the end of a block. One
  handed to Qt by its address is Python's no more, and is never removed by
  Python.

  What exists
  -----------

  Every function of Qt's QResource that has a ritual and that Python can call
  so far, 17 names in all: 'setFileName', 'fileName', 'absoluteFilePath',
  'setLocale', 'locale', 'isValid', 'compressionAlgorithm', 'size', 'data',
  'uncompressedSize', 'uncompressedData', 'lastModified', 'registerResource',
  'unregisterResource', 'isDir', 'isFile', 'children'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QResource::~QResource()': the destructor: Python removes its C++
    QResource by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 23 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QResource is created by 'QResource(...)' at once, as C++ creates
    it: Qt reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes the C++ QResource a program made when its cute object
    goes, unless Qt was handed its address. One Qt made and handed out is
    Qt's, and stays.
  - Qt reads a resource file registered from memory where it is, and copies
    nothing. Memory of Python is kept for it until the same object is handed
    to 'unregisterResource' and that gives True, so the program needs to keep
    nothing.
  """

  #  The enums Qt writes inside QResource, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Compression(CuteNum):
    """
    The enum 'QResource::Compression' of Qt, with the 3 names Qt gives in it.
    """

    NoCompression = Kee[int](0)
    ZlibCompression = Kee[int](1)
    ZstdCompression = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(str, str)
  def registerResource(
      rccFilename: str,
      resourceRoot: Optional[str] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QResource::registerResource(const QString &rccFilename,
    const QString &resourceRoot)'.

    Qt's own words: https://doc.qt.io/qt-6/qresource.html#registerResource

    Parameters
    ----------

    rccFilename : str
      Passed on as it is: a QString is made of it for the call.

    resourceRoot : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.
    """
    #  bool QResource::registerResource(const QString &rccFilename, const
    #      QString &resourceRoot)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QResource16registerResourceERK7QStringS2_',
        rccFilename, resourceRoot,
    )

  @staticmethod
  @overload(object)
  @overload(object, str)
  def registerResource(
      rccData: object,
      resourceRoot: Optional[str] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QResource::registerResource(const uchar *rccData, const
    QString &resourceRoot)'.

    Qt's own words: https://doc.qt.io/qt-6/qresource.html#registerResource

    Parameters
    ----------

    rccData : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is. Memory of Python is kept for Qt until
      the same object is handed to 'unregisterResource'.

    resourceRoot : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    Returns
    -------

    bool
      Whether Qt found resources there. False, as for a file, where memory of
      Python is shorter than the resource file that begins in it says.

    Raises
    ------

    ValueError
      'rccData' is None or the address 0.
    """
    #  bool QResource::registerResource(const uchar *rccData, const QString
    #      &resourceRoot)
    address, memory = CuteMixin._memoryOf(rccData, ctypes.c_ubyte, False)
    if not address:
      info = """No memory was handed over to read resources from: Qt reads
      there without looking, which ends the program."""
      raise ValueError(' '.join(info.split()))
    if memory is not None and not QResource._isWhole(memory):
      return False
    isRegistered = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QResource16registerResourceEPKhRK7QString',
        address, resourceRoot,
    )
    if isRegistered and memory is not None:
      QResource._cuteRegistered().append((rccData, address, memory))
    return isRegistered

  @staticmethod
  @overload(str)
  @overload(str, str)
  def unregisterResource(
      rccFilename: str,
      resourceRoot: Optional[str] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QResource::unregisterResource(const QString
    &rccFilename, const QString &resourceRoot)'.

    Qt's own words: https://doc.qt.io/qt-6/qresource.html#unregisterResource

    Parameters
    ----------

    rccFilename : str
      Passed on as it is: a QString is made of it for the call.

    resourceRoot : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.
    """
    #  bool QResource::unregisterResource(const QString &rccFilename, const
    #      QString &resourceRoot)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QResource18unregisterResourceERK7QStringS2_',
        rccFilename, resourceRoot,
    )

  @staticmethod
  @overload(object)
  @overload(object, str)
  def unregisterResource(
      rccData: object,
      resourceRoot: Optional[str] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QResource::unregisterResource(const uchar *rccData,
    const QString &resourceRoot)'.

    Qt's own words: https://doc.qt.io/qt-6/qresource.html#unregisterResource

    Parameters
    ----------

    rccData : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address. Qt finds the
      resources by where they are, so it has to be the very object handed to
      'registerResource'. Where something still reads the resources, as a
      QFile that is open, Qt gives False, and the memory stays kept.

    resourceRoot : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.
    """
    #  bool QResource::unregisterResource(const uchar *rccData, const QString
    #      &resourceRoot)
    registered = QResource._cuteRegistered()
    entries = [entry for entry in registered if entry[0] is rccData]
    if entries:
      address = entries[-1][1]
    else:
      address = CuteMixin._memoryOf(rccData, ctypes.c_ubyte, False)[0]
    isGone = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QResource18unregisterResourceEPKhRK7QString',
        address, resourceRoot,
    )
    if isGone and entries:
      #  By what it is, never by '==', which two resource files may be.
      for index, entry in enumerate(registered):
        if entry is entries[-1]:
          del registered[index]
          break
    return isGone

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QResource'

  #  What C++ makes a QResource of, unasked, where a QResource is taken: the
  #  one argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QResource is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('str',)

  #  Qt's '~QResource()'. C++ cannot copy the class, and nothing of Qt takes
  #  one over, so Python owns the C++ QResource behind a cute one a program
  #  made, and removes it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN9QResourceD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def fileName(self) -> str:
    """
    Calls Qt's 'QString QResource::fileName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qresource.html#fileName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QResource::fileName() const
    return self.uglySide.call('ritual_ZNK9QResource8fileNameEv')

  def absoluteFilePath(self) -> str:
    """
    Calls Qt's 'QString QResource::absoluteFilePath() const'.

    Qt's own words: https://doc.qt.io/qt-6/qresource.html#absoluteFilePath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QResource::absoluteFilePath() const
    return self.uglySide.call('ritual_ZNK9QResource16absoluteFilePathEv')

  def locale(self) -> QLocale:
    """
    Calls Qt's 'QLocale QResource::locale() const'.

    Qt's own words: https://doc.qt.io/qt-6/qresource.html#locale

    Returns
    -------

    QLocale
      A new cute QLocale around the copy Qt gave back. Python owns it.
    """
    #  QLocale QResource::locale() const
    address = self.uglySide.call('ritual_ZNK9QResource6localeEv')
    from . import QLocale
    return QLocale._cuteOwning(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QResource::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qresource.html#isValid
    """
    #  bool QResource::isValid() const
    return self.uglySide.call('ritual_ZNK9QResource7isValidEv')

  def compressionAlgorithm(self) -> Compression:
    """
    Calls Qt's 'Compression QResource::compressionAlgorithm() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qresource.html#compressionAlgorithm

    Returns
    -------

    Compression
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Compression(number)'
      gives.
    """
    #  Compression QResource::compressionAlgorithm() const
    return QResource.Compression(self.uglySide.call(
        'ritual_ZNK9QResource20compressionAlgorithmEv',
    ))

  def size(self) -> int:
    """
    Calls Qt's 'qint64 QResource::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qresource.html#size
    """
    #  qint64 QResource::size() const
    return self.uglySide.call('ritual_ZNK9QResource4sizeEv')

  def data(self) -> Optional[bytes]:
    """
    Calls Qt's 'const uchar *QResource::data() const', and gives the 'size()'
    bytes there, as the resource holds them: compressed where
    'compressionAlgorithm' says so, see 'uncompressedData'. Written by hand
    on 2026-12-23 (the ledger's P226): it gave their address, a number.

    Qt's own words: https://doc.qt.io/qt-6/qresource.html#data

    Returns
    -------

    Optional[bytes]
      The bytes; None for a resource that is not there, or is a directory.
    """
    #  const uchar *QResource::data() const
    address = self.uglySide.call('ritual_ZNK9QResource4dataEv')
    if not address:
      return None
    return ctypes.string_at(address, QResource.size(self))

  def uncompressedSize(self) -> int:
    """
    Calls Qt's 'qint64 QResource::uncompressedSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qresource.html#uncompressedSize
    """
    #  qint64 QResource::uncompressedSize() const
    return self.uglySide.call('ritual_ZNK9QResource16uncompressedSizeEv')

  def uncompressedData(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QResource::uncompressedData() const'.

    Qt's own words: https://doc.qt.io/qt-6/qresource.html#uncompressedData

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it. Of
      a resource that is not compressed, Qt's array reads the bytes where the
      resource is, which goes as it is unregistered: this one has its own, by
      Qt's 'detach'. Written by hand on 2026-12-22.

    Raises
    ------

    MemoryError
      The system has no room for the bytes: C++ would end the program.
    """
    #  QByteArray QResource::uncompressedData() const
    self._roomFor(QResource.uncompressedSize(self), 1,
                  'QResource::uncompressedData')
    address = self.uglySide.call('ritual_ZNK9QResource16uncompressedDataEv')
    from . import QByteArray
    made = QByteArray._cuteOwning(address)
    if not made.isNull():
      made.detach()
    return made

  def lastModified(self) -> QDateTime:
    """
    Calls Qt's 'QDateTime QResource::lastModified() const'.

    Qt's own words: https://doc.qt.io/qt-6/qresource.html#lastModified

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QResource::lastModified() const
    address = self.uglySide.call('ritual_ZNK9QResource12lastModifiedEv')
    from . import QDateTime
    return QDateTime._cuteOwning(address)

  def isDir(self) -> bool:
    """
    Calls Qt's 'bool QResource::isDir() const'.

    Qt's own words: https://doc.qt.io/qt-6/qresource.html#isDir
    """
    #  bool QResource::isDir() const
    return self.uglySide.call('ritual_ZNK9QResource5isDirEv')

  def isFile(self) -> bool:
    """
    Calls Qt's 'bool QResource::isFile() const'.

    Qt's own words: https://doc.qt.io/qt-6/qresource.html#isFile
    """
    #  bool QResource::isFile() const
    return self.uglySide.call('ritual_ZNK9QResource6isFileEv')

  def children(self) -> QStringList:
    """
    Calls Qt's 'QStringList QResource::children() const'.

    Qt's own words: https://doc.qt.io/qt-6/qresource.html#children

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QResource::children() const
    address = self.uglySide.call('ritual_ZNK9QResource8childrenEv')
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setFileName(self, file: str) -> None:
    """
    Calls Qt's 'void QResource::setFileName(const QString &file)'.

    Qt's own words: https://doc.qt.io/qt-6/qresource.html#setFileName

    Parameters
    ----------

    file : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QResource::setFileName(const QString &file)
    self.uglySide.call('ritual_ZN9QResource11setFileNameERK7QString', file)

  @overload(QLocale)
  def setLocale(self, locale: QLocale) -> None:
    """
    Calls Qt's 'void QResource::setLocale(const QLocale &locale)'.

    Qt's own words: https://doc.qt.io/qt-6/qresource.html#setLocale

    Parameters
    ----------

    locale : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.
    """
    #  void QResource::setLocale(const QLocale &locale)
    self.uglySide.call(
        'ritual_ZN9QResource9setLocaleERK7QLocale', self._valueOf(locale),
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

  @overload()
  @overload(str)
  @overload(str, QLocale)
  def __init__(
      self,
      file: Optional[str] = None,
      locale: Optional[QLocale] = None,
  ) -> None:
    """
    Calls Qt's 'QResource::QResource(const QString &file, const QLocale
    &locale)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qresource.html#QResource

    Parameters
    ----------

    file : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    locale : Optional[QLocale]
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own. May be left out, as in Qt: a new 'QLocale()' is then passed on.
    """
    #  QResource::QResource(const QString &file, const QLocale &locale)
    if locale is None:
      from . import QLocale
      locale = QLocale()
    self._noteCreation(QResource, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QResourceC1ERK7QStringRK7QLocale',
        file, self._valueOf(locale),
    ))
    self._getUglySide()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _cuteRegistered() -> list:
    """
    Gives the memory of Python Qt has resources in, kept by the module, as Qt
    keeps where it begins alone: for each time it was registered, the object
    the program handed over, where its memory begins, and what keeps that.
    """
    return globals().setdefault('__registered_memory__', [])

  @staticmethod
  def _isWhole(memory: object) -> bool:
    """
    Says whether memory of Python is as long as the resource file that begins
    in it says. Qt asks so of a file, and cannot of memory, whose length it
    is not told: it would read past the end.

    Parameters
    ----------

    memory : object
      What '_memoryOf' made of the object: bytes, or an array of 'ctypes'.
    """
    size = len(memory)
    head = bytes(memory[:24])
    if size < 20 or head[:4] != b'qres':
      return False
    numbers = [
        int.from_bytes(head[i:i + 4], 'big', signed=True)
        for i in range(4, 20, 4)
    ]
    version, *offsets = numbers
    if version > 2 and size < 24:
      return False
    return all(0 <= offset < size for offset in offsets) and (
        QResource._isTreeWhole(bytes(memory), version, *offsets))

  @staticmethod
  def _isTreeWhole(
      memory: bytes, version: int, tree: int, data: int, name: int) -> bool:
    """
    Says whether every folder and file of a resource file has its name and
    what is in it inside of the file. Qt follows the numbers of the tree
    without a look. Written by hand on 2026-12-23 (the ledger's P230).

    Parameters
    ----------

    memory : bytes
      The resource file.

    version : int
      Its version: from 2 on each entry of the tree has a time too.

    tree : int
      Where the tree begins, each entry of 14 or 22 bytes.

    data : int
      Where what is in the files begins, each part behind its length.

    name : int
      Where the names begin, each behind its length and its hash.
    """
    size, step = len(memory), 14 if version < 2 else 22

    def numberAt(place: int, width: int) -> int:
      """Gives the number at a place that is inside."""
      return int.from_bytes(memory[place:place + width], 'big')

    waiting, seen = [0], set()
    while waiting:
      entry = waiting.pop()
      place = tree + entry * step
      if entry in seen or place + step > size:
        return False
      seen.add(entry)
      if entry:
        named = name + numberAt(place, 4)
        if named + 6 > size or named + 6 + 2 * numberAt(named, 2) > size:
          return False
      if numberAt(place + 4, 2) & 2:
        count, first = numberAt(place + 6, 4), numberAt(place + 10, 4)
        if tree + (first + count) * step > size:
          return False
        waiting.extend(range(first, first + count))
        continue
      held = data + numberAt(place + 10, 4)
      if held + 4 > size or held + 4 + numberAt(held, 4) > size:
        return False
    return True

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
