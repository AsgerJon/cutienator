"""
QFileDevice binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qfiledevice.h, Qt 6.12.0. Changes made here are lost, save 'map',
#  written by hand on 2026-12-06, and 'readData', 'readLineData', written by
#  hand on 2026-12-18, and 'readData', 'readLineData', 'writeData', written
#  by hand on 2026-12-22, and '_lookBeforeOpening', written by hand on
#  2026-12-22, and '_endMapped', 'map', 'unmap', 'close', written by hand on
#  2026-12-23, and 'map', written by hand on 2026-12-24, and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteFlags, CuteNum, LentMemory, WAIT
from ..occult import Rituals
from . import QIODevice, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QDateTime, QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDateTime = WAIT['QDateTime']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFileDevice(QIODevice):
  """
  The cute side of Qt's QFileDevice: a plain Python object standing in front
  of one C++ QFileDevice.

  It is built on the cute 'QIODevice', as Qt's QFileDevice is built on Qt's
  QIODevice, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QFileDevice that has a ritual and that Python can
  call so far, 23 names in all: 'metaObject', 'tr', 'error', 'unsetError',
  'close', 'isSequential', 'handle', 'fileName', 'pos', 'seek', 'atEnd',
  'flush', 'size', 'resize', 'permissions', 'setPermissions', 'unmap',
  'fileTime', 'setFileTime', 'readData', 'writeData', 'readLineData', 'map'.
  It can be made from Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QFileDevice::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QFileDevice::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QFileDevice::~QFileDevice()': the destructor: Python never removes
    a C++ QFileDevice.

  What has no ritual
  ------------------

  4 of the 35 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QFileDevice is created at the first use, not by
    'QFileDevice(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QFileDevice.
  - Qt tells when it has removed the C++ QFileDevice. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Qt's 'map', which gives the address of the memory a part of the file is
    mapped into, is written by hand, on the ritual written by hand on
    2026-11-25: 'file.map(offset, size)' gives a memoryview of the 'size'
    bytes, which can be written where Qt maps them for writing, and None
    where Qt gives no address. It holds the file, and is released before the
    memory is unmapped, by 'unmap' or as the file is closed.
  """

  #  The enums Qt writes inside QFileDevice, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class FileError(CuteNum):
    """
    The enum 'QFileDevice::FileError' of Qt, with the 15 names Qt gives in
    it.
    """

    NoError = Kee[int](0)
    ReadError = Kee[int](1)
    WriteError = Kee[int](2)
    FatalError = Kee[int](3)
    ResourceError = Kee[int](4)
    OpenError = Kee[int](5)
    AbortError = Kee[int](6)
    TimeOutError = Kee[int](7)
    UnspecifiedError = Kee[int](8)
    RemoveError = Kee[int](9)
    RenameError = Kee[int](10)
    PositionError = Kee[int](11)
    ResizeError = Kee[int](12)
    PermissionsError = Kee[int](13)
    CopyError = Kee[int](14)

  class FileHandleFlag(CuteFlags):
    """
    The flags enum 'QFileDevice::FileHandleFlag' of Qt, with the 2 names Qt
    gives in it. Qt names the type of its combinations
    'QFileDevice::FileHandleFlags'.
    """

    AutoCloseHandle = 0x1
    DontCloseHandle = 0x0

  FileHandleFlags = FileHandleFlag

  class FileTime(CuteNum):
    """
    The enum 'QFileDevice::FileTime' of Qt, with the 4 names Qt gives in it.
    """

    FileAccessTime = Kee[int](0)
    FileBirthTime = Kee[int](1)
    FileMetadataChangeTime = Kee[int](2)
    FileModificationTime = Kee[int](3)

  class MemoryMapFlag(CuteFlags):
    """
    The flags enum 'QFileDevice::MemoryMapFlag' of Qt, with the 2 names Qt
    gives in it. Qt names the type of its combinations
    'QFileDevice::MemoryMapFlags'.
    """

    NoOptions = 0x0
    MapPrivateOption = 0x1

  MemoryMapFlags = MemoryMapFlag

  class Permission(CuteFlags):
    """
    The flags enum 'QFileDevice::Permission' of Qt, with the 12 names Qt
    gives in it. Qt names the type of its combinations
    'QFileDevice::Permissions'.
    """

    ReadOwner = 0x4000
    WriteOwner = 0x2000
    ExeOwner = 0x1000
    ReadUser = 0x400
    WriteUser = 0x200
    ExeUser = 0x100
    ReadGroup = 0x40
    WriteGroup = 0x20
    ExeGroup = 0x10
    ReadOther = 0x4
    WriteOther = 0x2
    ExeOther = 0x1

  Permissions = Permission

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
    Calls Qt's 'QString QFileDevice::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#tr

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
    #  QString QFileDevice::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN11QFileDevice2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFileDevice'

  #  What C++ makes a QFileDevice of, unasked, where a QFileDevice is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QFileDevice is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('QFileDevicePrivate',)

  #  A C++ QFileDevice Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QFileDevice'

  #  The functions Qt calls itself that QFileDevice is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'fileName': (
          ('_ZNK11QFileDevice8fileNameEv',
           ('address', 'text', ''),
           ()),
      ),
      'resize': (
          ('_ZN11QFileDevice6resizeEx',
           ('bool', 'number', ''),
           (
               ('long long', 'number', ''),
           )),
      ),
      'permissions': (
          ('_ZNK11QFileDevice11permissionsEv',
           ('int', 'flags', 'QtCore:QFileDevice.Permission'),
           ()),
      ),
      'setPermissions': (
          ('_ZN11QFileDevice14setPermissionsE6QFlagsINS_10PermissionEE',
           ('bool', 'number', ''),
           (
               ('int', 'flags', 'QtCore:QFileDevice.Permission'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables
  #  Where the memory begins that 'map' gave views of and Qt has not
  #  unmapped, and whether '_endMapped' is told of the file being closed. By hand on
  #  2026-12-23 (the ledger's P226).
  __mapped_places__ = ()
  __closing_watched__ = False

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QFileDevice::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QFileDevice::metaObject() const
    address = self.uglySide.call('ritual_ZNK11QFileDevice10metaObjectEv')
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  def error(self) -> FileError:
    """
    Calls Qt's 'FileError QFileDevice::error() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#error

    Returns
    -------

    FileError
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'FileError(number)' gives.
    """
    #  FileError QFileDevice::error() const
    return QFileDevice.FileError(self.uglySide.call(
        'ritual_ZNK11QFileDevice5errorEv',
    ))

  def isSequential(self) -> bool:
    """
    Calls Qt's 'bool QFileDevice::isSequential() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#isSequential
    """
    #  bool QFileDevice::isSequential() const
    ritual = 'ritual_ZNK11QFileDevice12isSequentialEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFileDevice12isSequentialEv'
    return self.uglySide.call(ritual)

  def handle(self) -> int:
    """
    Calls Qt's 'int QFileDevice::handle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#handle
    """
    #  int QFileDevice::handle() const
    return self.uglySide.call('ritual_ZNK11QFileDevice6handleEv')

  def fileName(self) -> str:
    """
    Calls Qt's 'QString QFileDevice::fileName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#fileName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileDevice::fileName() const
    ritual = 'ritual_ZNK11QFileDevice8fileNameEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFileDevice8fileNameEv'
    return self.uglySide.call(ritual)

  def pos(self) -> int:
    """
    Calls Qt's 'qint64 QFileDevice::pos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#pos
    """
    #  qint64 QFileDevice::pos() const
    ritual = 'ritual_ZNK11QFileDevice3posEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFileDevice3posEv'
    return self.uglySide.call(ritual)

  def atEnd(self) -> bool:
    """
    Calls Qt's 'bool QFileDevice::atEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#atEnd
    """
    #  bool QFileDevice::atEnd() const
    ritual = 'ritual_ZNK11QFileDevice5atEndEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFileDevice5atEndEv'
    return self.uglySide.call(ritual)

  def size(self) -> int:
    """
    Calls Qt's 'qint64 QFileDevice::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#size
    """
    #  qint64 QFileDevice::size() const
    ritual = 'ritual_ZNK11QFileDevice4sizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFileDevice4sizeEv'
    return self.uglySide.call(ritual)

  def permissions(self) -> Permissions:
    """
    Calls Qt's 'Permissions QFileDevice::permissions() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#permissions

    Returns
    -------

    Permissions
      The value standing for the combination Qt gave back.
    """
    #  Permissions QFileDevice::permissions() const
    ritual = 'ritual_ZNK11QFileDevice11permissionsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFileDevice11permissionsEv'
    return QFileDevice.Permissions(self.uglySide.call(ritual))

  @overload(FileTime)
  def fileTime(self, time: FileTime) -> QDateTime:
    """
    Calls Qt's 'QDateTime QFileDevice::fileTime(QFileDevice::FileTime time)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#fileTime

    Parameters
    ----------

    time : FileTime
      Passed on as its number.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QFileDevice::fileTime(QFileDevice::FileTime time) const
    address = self.uglySide.call(
        'ritual_ZNK11QFileDevice8fileTimeENS_8FileTimeE', time.value,
    )
    from . import QDateTime
    return QDateTime._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Permissions)
  def setPermissions(self, permissionSpec: Permissions) -> bool:
    """
    Calls Qt's 'bool QFileDevice::setPermissions(Permissions
    permissionSpec)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#setPermissions

    Parameters
    ----------

    permissionSpec : Permissions
      Passed on as its number.
    """
    #  bool QFileDevice::setPermissions(Permissions permissionSpec)
    ritual = (
        'ritual_ZN11QFileDevice14setPermissionsE6QFlagsINS_10PermissionEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QFileDevice14setPermissionsE6QFlagsINS_10Permissi'
          'onEE')
    return self.uglySide.call(ritual, permissionSpec.value)

  @overload(QDateTime, FileTime)
  def setFileTime(self, newDate: QDateTime, fileTime: FileTime) -> bool:
    """
    Calls Qt's 'bool QFileDevice::setFileTime(const QDateTime &newDate,
    QFileDevice::FileTime fileTime)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#setFileTime

    Parameters
    ----------

    newDate : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    fileTime : FileTime
      Passed on as its number.
    """
    #  bool QFileDevice::setFileTime(const QDateTime &newDate,
    #      QFileDevice::FileTime fileTime)
    return self.uglySide.call(
        'ritual_ZN11QFileDevice11setFileTimeERK9QDateTimeNS_8FileTimeE',
        self._valueOf(newDate), fileTime.value,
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
  def __init__(self) -> None:
    """
    Calls Qt's 'QFileDevice::QFileDevice()' at once: Qt watches the object
    from then on.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#QFileDevice
    """
    #  QFileDevice::QFileDevice()
    self._noteCreation(QFileDevice, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QFileDeviceC1Ev',
    ))

  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject]) -> None:
    """
    Calls Qt's 'QFileDevice::QFileDevice(QObject *parent)' at once: Qt
    watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#QFileDevice

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QFileDevice::QFileDevice(QObject *parent)
    self._noteCreation(QFileDevice, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QFileDeviceC1EP7QObject',
        self._addressOf(parent),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _lookBeforeOpening(self, function: str) -> None:
    """
    Refuses 'QIODevice.open' and 'setOpenMode' on a closed file; see
    'QIODevice._lookBeforeOpening'. The file is opened by the 'open' of its
    own class, and every function of Qt goes on to it once the device says
    that it is open, 'close' as well. 'QIODevice.open' of a file C++ made is
    'open' of its own class there. By hand on 2026-12-22 (the ledger's P217).

    Raises
    ------

    ValueError
      The file is closed.
    """
    if QIODevice.isOpen(self):
      return
    if function == 'open' and not self.uglySide.isOurs():
      return
    infoSpec = """'QIODevice.%s' says that a device is open and opens
    nothing: this '%s' would have no file under it, and Qt would read through
    nothing. Call its own 'open' first."""
    info = infoSpec % (function, type(self).__name__)
    raise ValueError(' '.join(info.split()))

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

  def unsetError(self) -> None:
    """
    Calls Qt's 'void QFileDevice::unsetError()'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#unsetError
    """
    #  void QFileDevice::unsetError()
    self.uglySide.call('ritual_ZN11QFileDevice10unsetErrorEv')

  def close(self) -> None:
    """
    Calls Qt's 'void QFileDevice::close()'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#close
    """
    #  void QFileDevice::close()
    self._endMapped()
    ritual = 'ritual_ZN11QFileDevice5closeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QFileDevice5closeEv'
    self.uglySide.call(ritual)

  @overload(int)
  def seek(self, offset: int) -> bool:
    """
    Calls Qt's 'bool QFileDevice::seek(qint64 offset)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#seek

    Parameters
    ----------

    offset : int
      Passed on as it is.
    """
    #  bool QFileDevice::seek(qint64 offset)
    ritual = 'ritual_ZN11QFileDevice4seekEx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QFileDevice4seekEx'
    return self.uglySide.call(ritual, offset)

  def flush(self) -> bool:
    """
    Calls Qt's 'bool QFileDevice::flush()'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#flush
    """
    #  bool QFileDevice::flush()
    return self.uglySide.call('ritual_ZN11QFileDevice5flushEv')

  @overload(int)
  def resize(self, sz: int) -> bool:
    """
    Calls Qt's 'bool QFileDevice::resize(qint64 sz)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#resize

    Parameters
    ----------

    sz : int
      Passed on as it is.
    """
    #  bool QFileDevice::resize(qint64 sz)
    ritual = 'ritual_ZN11QFileDevice6resizeEx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QFileDevice6resizeEx'
    return self.uglySide.call(ritual, sz)

  @overload(object)
  def unmap(self, address: object) -> bool:
    """
    Calls Qt's 'bool QFileDevice::unmap(uchar *address)' with the memory of a
    view 'map' gave: 'file.unmap(view)'. The view is released first; see
    'LentMemory'. Written by hand on 2026-12-23 (the ledger's P226): it took
    nothing, and unmapped nothing.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#unmap

    Parameters
    ----------

    address : object
      The memoryview.

    Returns
    -------

    bool
      Whether the memory is unmapped. False for what 'map' of this file did
      not give, and 'error' says so then, as in Qt.

    Raises
    ------

    BufferError
      Something else of the program still reads the memory, as a piece of the
      view. It stays then.
    """
    #  bool QFileDevice::unmap(uchar *address)
    place = LentMemory.addressOf(address)
    if place not in self.__mapped_places__:
      #  Memory Qt did not map: it says so.
      other = ctypes.c_ubyte()
      return self.uglySide.call(
          'ritual_ZN11QFileDevice5unmapEPh', ctypes.addressof(other))
    LentMemory.end(place)
    self.__mapped_places__ = (*(
        one for one in self.__mapped_places__ if one != place),)
    return self.uglySide.call('ritual_ZN11QFileDevice5unmapEPh', place)

  @overload(object, int)
  def readData(self, data: object, maxlen: int) -> int:
    """
    Calls Qt's 'qint64 QFileDevice::readData(char *data, qint64 maxlen)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#readData

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'maxlen' bytes: Qt writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is refused
      with TypeError: Qt would write at whatever address it is. None is
      refused where 'maxlen' is above 0.

    maxlen : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds fewer bytes than the count says, which Qt writes up
      to, or None is given with a count above 0. Or the device is not open;
      see 'QIODevice._checkOpen'.
    """
    #  qint64 QFileDevice::readData(char *data, qint64 maxlen)
    self._checkOpen('QFileDevice::readData')
    data = self._memoryOf(data, ctypes.c_char, True)
    self._memoryHolds(
        data, maxlen, 1, 'QFileDevice::readData', address=False)
    ritual = 'ritual_ZN11QFileDevice8readDataEPcx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QFileDevice8readDataEPcx'
    return self.uglySide.call(ritual, data[0], maxlen)

  @overload(bytes)
  def writeData(self, data: bytes) -> int:
    """
    Calls Qt's 'qint64 QFileDevice::writeData(const char *data, qint64 len)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#writeData

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.

    Raises
    ------

    ValueError
      The device is not open for writing; see 'QIODevice._checkOpen'.
    """
    #  qint64 QFileDevice::writeData(const char *data, qint64 len)
    self._checkOpen('QFileDevice::writeData', 'writable')
    ritual = 'ritual_ZN11QFileDevice9writeDataEPKcx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QFileDevice9writeDataEPKcx'
    return self.uglySide.call(ritual, data, len(data))

  @overload(object, int)
  def readLineData(self, data: object, maxlen: int) -> int:
    """
    Calls Qt's 'qint64 QFileDevice::readLineData(char *data, qint64 maxlen)'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#readLineData

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'maxlen' bytes: Qt writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is refused
      with TypeError: Qt would write at whatever address it is. None is
      refused where 'maxlen' is above 0.

    maxlen : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds fewer bytes than the count says, which Qt writes up
      to, or None is given with a count above 0. Or the device is not open;
      see 'QIODevice._checkOpen'.
    """
    #  qint64 QFileDevice::readLineData(char *data, qint64 maxlen)
    self._checkOpen('QFileDevice::readLineData')
    data = self._memoryOf(data, ctypes.c_char, True)
    self._memoryHolds(
        data, maxlen, 1, 'QFileDevice::readLineData', address=False)
    ritual = 'ritual_ZN11QFileDevice12readLineDataEPcx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QFileDevice12readLineDataEPcx'
    return self.uglySide.call(ritual, data[0], maxlen)

  @overload(int, int)
  @overload(int, int, MemoryMapFlags)
  def map(
      self,
      offset: int,
      size: int,
      flags: QFileDevice.MemoryMapFlags = MemoryMapFlag.NoOptions,
  ) -> Optional[memoryview]:
    """
    Maps 'size' bytes of the file, from 'offset', into memory, as Qt's
    'uchar *QFileDevice::map(qint64 offset, qint64 size, MemoryMapFlags
    flags)': 'view = file.map(0, file.size())'. Written by hand, on the
    ritual of 2026-11-25: Qt gives the address of the first byte, and
    states how many there are, so Python gives a memoryview of them.

    Qt's own words: https://doc.qt.io/qt-6/qfiledevice.html#map

    Parameters
    ----------

    offset : int
      Where in the file the memory begins, in bytes.

    size : int
      How many bytes. Qt refuses no more than C++ does: a size of 0 or
      less gives None, and so does a part beyond the end of the file
      where the system refuses it. Where the system maps such a part, as
      Linux does, reading a page past the end of the file ends the whole
      program, as in C++.

    flags : QFileDevice.MemoryMapFlags
      Passed on as its number. May be left out, as in Qt: it is then
      QFileDevice.MemoryMapFlags.NoOptions. With 'MapPrivateOption' what
      is written in the memory is the memory's own and never reaches the
      file.

    Returns
    -------

    Optional[memoryview]
      A memoryview of the 'size' bytes, of the format 'B', each a number
      from 0 to 255, where Python reads, and writes, the memory itself: a
      change shows in the file, unless 'MapPrivateOption' was given. It can
      be written where the file is open for writing or 'MapPrivateOption'
      was given, as Qt maps it; else it is read only, as writing would end
      the whole program. It holds the cute file, and is released before the
      memory is unmapped, by 'unmap' or as the file is closed: using it then
      raises ValueError; see 'LentMemory' (since 2026-12-23, the ledger's
      P226: it ended the program).
      None where Qt gave no address, as for a file that is not open; then
      'error' says why.

    Raises
    ------

    OverflowError
      'offset' or 'size' is a number that no 'qint64' holds. Nothing
      reaches C++ then.
    """
    for name, number in (('offset', offset), ('size', size)):
      if not -2 ** 63 <= number <= 2 ** 63 - 1:
        infoSpec = """Qt's 'QFileDevice::map' takes '%s' as a 'qint64',
        from -2**63 to 2**63 - 1, not %d."""
        info = infoSpec % (name, number)
        raise OverflowError(' '.join(info.split()))
    #  uchar *QFileDevice::map(qint64 offset, qint64 size, MemoryMapFlags
    #      flags)
    address = self.uglySide.call(
        'ritual_ZN11QFileDevice3mapExx6QFlagsINS_13MemoryMapFlagEE',
        int(offset), int(size), flags.value,
    )
    if not address:
      return None
    #  Qt maps the memory so it can be written where the file is open for
    #  writing or a private map is asked for, else for reading only, on
    #  each system and for a file of Qt's resources too.
    private = flags.value & QFileDevice.MemoryMapFlag.MapPrivateOption.value
    writable = bool(private) or QFileDevice.isWritable(self)
    if not self.__closing_watched__:
      self.__closing_watched__ = True
      self.aboutToClose._connectForGood(self._endMapped)
    if address not in self.__mapped_places__:
      self.__mapped_places__ = (*self.__mapped_places__, address)
    return LentMemory.lend(self, address, int(size), writable)

  def _endMapped(self) -> None:
    """
    Releases the views 'map' gave, before Qt takes their memory away: as the
    file is closed, and once more as Qt tells that it closes it, by
    'aboutToClose', where the program does not call 'close'. Written by hand
    on 2026-12-23 (the ledger's P226).

    Raises
    ------

    BufferError
      A piece of one is still held; see 'LentMemory.end'.
    """
    while self.__mapped_places__:
      LentMemory.end(self.__mapped_places__[-1])
      self.__mapped_places__ = self.__mapped_places__[:-1]
