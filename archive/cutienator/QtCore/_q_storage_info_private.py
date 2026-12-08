"""
QStorageInfoPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qstorageinfo_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QStorageInfoPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QSharedData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from . import QByteArray, QStorageInfo
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QStorageInfoPrivate(QSharedData):
  """
  The cute side of Qt's QStorageInfoPrivate: a plain Python object standing
  in front of one C++ QStorageInfoPrivate.

  It is built on the cute 'QSharedData', as Qt's QStorageInfoPrivate is built
  on Qt's QSharedData, and has everything that class has.

  C++ hands a QStorageInfoPrivate around as a copy, so every C++
  QStorageInfoPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QStorageInfoPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'root', 'shouldIncludeFs'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QStorageInfoPrivate that Python can read are attributes, 12 in all:
  'rootPath', 'device', 'subvolume', 'fileSystemType', 'name', 'bytesTotal',
  'bytesFree', 'bytesAvailable', 'blockSize', 'readOnly', 'ready', 'valid';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QStorageInfoPrivate::setFromMountInfo(MountInfo &&info)':
    takes a type Python has no way to hand over yet.
  - Qt's 'QStorageInfoPrivate::QStorageInfoPrivate(MountInfo &&info)': takes
    a type Python has no way to hand over yet.
  - Qt's 'QStorageInfoPrivate::~QStorageInfoPrivate()': the destructor:
    Python removes its C++ QStorageInfoPrivate by it, and has no other use
    for it.

  What has no ritual
  ------------------

  4 of the 11 functions Qt declares: 3 cannot be called and cannot be called
  through the meta-object and cannot be copied; 1 a template.

  What to expect
  --------------

  - The C++ QStorageInfoPrivate is created at the first use, not by
    'QStorageInfoPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStorageInfoPrivate back gives a copy the ritual made
    for Python, in a new cute QStorageInfoPrivate.
  - Each name of Qt's QStorageInfoPrivate that has no cute function yet,
    'doStat', 'isParentOf', 'mountedVolumes', 'retrieveVolumeInfo',
    'setFromMountInfo', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The classes Qt writes inside QStorageInfoPrivate, each a class in here
  #  as in C++.

  class MountInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QStorageInfoPrivate::MountInfo: a plain Python
    object standing in front of one C++ QStorageInfoPrivate::MountInfo.

    C++ hands a QStorageInfoPrivate::MountInfo around as a copy, so every C++
    QStorageInfoPrivate::MountInfo behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QStorageInfoPrivate::MountInfo yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QStorageInfoPrivate::MountInfo that Python can read are attributes, 6 in
    all: 'mountPoint', 'fsType', 'device', 'fsRoot', 'stDev', 'mntid'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QStorageInfoPrivate::MountInfo::~MountInfo()': the destructor:
      Python removes its C++ QStorageInfoPrivate::MountInfo by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QStorageInfoPrivate::MountInfo is created at the first use, not
      by 'QStorageInfoPrivate::MountInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QStorageInfoPrivate::MountInfo back gives a copy
      the ritual made for Python, in a new cute
      QStorageInfoPrivate::MountInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QStorageInfoPrivate::MountInfo'

    #  Qt's '~QStorageInfoPrivate::MountInfo()'. Naming it makes this a value
    #  class: Python owns every C++ QStorageInfoPrivate::MountInfo behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QStorageInfoPrivate9MountInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QStorageInfoPrivate::MountInfo, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    mountPoint = Field()
    fsType = Field()
    device = Field()
    fsRoot = Field()
    stDev = Field()
    mntid = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @mountPoint.GET
    def _getMountPoint(self) -> str:
      """
      Reads Qt's data member 'QString
      QStorageInfoPrivate::MountInfo::mountPoint'.
      """
      #  reads the data member QString
      #      QStorageInfoPrivate::MountInfo::mountPoint
      return self.uglySide.call(
          'ritual_get_19QStorageInfoPrivate9MountInfo10mountPoint',
      )

    @fsType.GET
    def _getFsType(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QStorageInfoPrivate::MountInfo::fsType' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QStorageInfoPrivate::MountInfo. It keeps this object alive while it is
      held.
      """
      #  reads the data member QByteArray
      #      QStorageInfoPrivate::MountInfo::fsType
      address = self.uglySide.call(
          'ritual_get_19QStorageInfoPrivate9MountInfo6fsType',
      )
      from . import QByteArray
      return QByteArray._cuteInside(address, self)

    @device.GET
    def _getDevice(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QStorageInfoPrivate::MountInfo::device' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QStorageInfoPrivate::MountInfo. It keeps this object alive while it is
      held.
      """
      #  reads the data member QByteArray
      #      QStorageInfoPrivate::MountInfo::device
      address = self.uglySide.call(
          'ritual_get_19QStorageInfoPrivate9MountInfo6device',
      )
      from . import QByteArray
      return QByteArray._cuteInside(address, self)

    @fsRoot.GET
    def _getFsRoot(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QStorageInfoPrivate::MountInfo::fsRoot' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QStorageInfoPrivate::MountInfo. It keeps this object alive while it is
      held.
      """
      #  reads the data member QByteArray
      #      QStorageInfoPrivate::MountInfo::fsRoot
      address = self.uglySide.call(
          'ritual_get_19QStorageInfoPrivate9MountInfo6fsRoot',
      )
      from . import QByteArray
      return QByteArray._cuteInside(address, self)

    @stDev.GET
    def _getStDev(self) -> int:
      """
      Reads Qt's data member 'dev_t QStorageInfoPrivate::MountInfo::stDev'.
      """
      #  reads the data member dev_t QStorageInfoPrivate::MountInfo::stDev
      return self.uglySide.call(
          'ritual_get_19QStorageInfoPrivate9MountInfo5stDev',
      )

    @mntid.GET
    def _getMntid(self) -> int:
      """
      Reads Qt's data member 'quint64 QStorageInfoPrivate::MountInfo::mntid'.
      """
      #  reads the data member quint64 QStorageInfoPrivate::MountInfo::mntid
      return self.uglySide.call(
          'ritual_get_19QStorageInfoPrivate9MountInfo5mntid',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @mountPoint.SET
    def _setMountPoint(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QStorageInfoPrivate::MountInfo::mountPoint'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('mountPoint', value, str)
      #  writes the data member QString
      #      QStorageInfoPrivate::MountInfo::mountPoint
      self.uglySide.call(
          'ritual_set_19QStorageInfoPrivate9MountInfo10mountPoint', value,
      )

    @fsType.SET
    def _setFsType(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QStorageInfoPrivate::MountInfo::fsType'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('fsType', value, QByteArray)
      #  writes the data member QByteArray
      #      QStorageInfoPrivate::MountInfo::fsType
      self.uglySide.call(
          'ritual_set_19QStorageInfoPrivate9MountInfo6fsType',
          self._valueOf(value),
      )

    @device.SET
    def _setDevice(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QStorageInfoPrivate::MountInfo::device'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('device', value, QByteArray)
      #  writes the data member QByteArray
      #      QStorageInfoPrivate::MountInfo::device
      self.uglySide.call(
          'ritual_set_19QStorageInfoPrivate9MountInfo6device',
          self._valueOf(value),
      )

    @fsRoot.SET
    def _setFsRoot(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QStorageInfoPrivate::MountInfo::fsRoot'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('fsRoot', value, QByteArray)
      #  writes the data member QByteArray
      #      QStorageInfoPrivate::MountInfo::fsRoot
      self.uglySide.call(
          'ritual_set_19QStorageInfoPrivate9MountInfo6fsRoot',
          self._valueOf(value),
      )

    @stDev.SET
    def _setStDev(self, value: int) -> None:
      """
      Writes Qt's data member 'dev_t QStorageInfoPrivate::MountInfo::stDev'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('stDev', value, int)
      #  writes the data member dev_t QStorageInfoPrivate::MountInfo::stDev
      self.uglySide.call(
          'ritual_set_19QStorageInfoPrivate9MountInfo5stDev', value,
      )

    @mntid.SET
    def _setMntid(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QStorageInfoPrivate::MountInfo::mntid'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('mntid', value, int)
      #  writes the data member quint64 QStorageInfoPrivate::MountInfo::mntid
      self.uglySide.call(
          'ritual_set_19QStorageInfoPrivate9MountInfo5mntid', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> MountInfo:
      """
      Gives a new QStorageInfoPrivate::MountInfo made by Qt's copy
      constructor: a C++ QStorageInfoPrivate::MountInfo of its own, which
      Python owns, holding what this one holds.
      """
      return QStorageInfoPrivate.MountInfo(self)

    def __deepcopy__(self, memo: dict) -> MountInfo:
      """As '__copy__': C++ copies a QStorageInfoPrivate::MountInfo whole."""
      return QStorageInfoPrivate.MountInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QStorageInfoPrivate::MountInfo::MountInfo()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qstorageinfoprivate-mountinfo.html#MountInfo
      """
      #  QStorageInfoPrivate::MountInfo::MountInfo()
      self._noteCreation(
          QStorageInfoPrivate.MountInfo, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN19QStorageInfoPrivate9MountInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QStorageInfoPrivate.MountInfo) -> None:
      """
      Notes what was given, for Qt's
      'QStorageInfoPrivate::MountInfo::MountInfo(const
      QStorageInfoPrivate::MountInfo &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qstorageinfoprivate-mountinfo.html#MountInfo

      Parameters
      ----------

      other : QStorageInfoPrivate.MountInfo
        Passed on as a value: Qt reads the C++
        QStorageInfoPrivate::MountInfo, which stays Python's own.
      """
      #  QStorageInfoPrivate::MountInfo::MountInfo(const
      #      QStorageInfoPrivate::MountInfo &other)
      self._noteCreation(
          QStorageInfoPrivate.MountInfo, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN19QStorageInfoPrivate9MountInfoC1ERKS0_',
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
  def root() -> QStorageInfo:
    """
    Calls Qt's 'QStorageInfo QStorageInfoPrivate::root()'.

    Qt's own words: https://doc.qt.io/qt-6/qstorageinfoprivate.html#root

    Returns
    -------

    QStorageInfo
      A new cute QStorageInfo around the copy Qt gave back. Python owns it.
    """
    #  QStorageInfo QStorageInfoPrivate::root()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN19QStorageInfoPrivate4rootEv',
    )
    from . import QStorageInfo
    return QStorageInfo._cuteOwning(address)

  @staticmethod
  @overload(str, QByteArray)
  def shouldIncludeFs(mountDir: str, fsType: QByteArray) -> bool:
    """
    Calls Qt's 'bool QStorageInfoPrivate::shouldIncludeFs(const QString
    &mountDir, const QByteArray &fsType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstorageinfoprivate.html#shouldIncludeFs

    Parameters
    ----------

    mountDir : str
      Passed on as it is: a QString is made of it for the call.

    fsType : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool QStorageInfoPrivate::shouldIncludeFs(const QString &mountDir,
    #      const QByteArray &fsType)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN19QStorageInfoPrivate15shouldIncludeFsERK7QStringRK10QByt'
        'eArray',
        mountDir, CuteMixin._valueOf(fsType),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStorageInfoPrivate'

  #  Qt's '~QStorageInfoPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QStorageInfoPrivate behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QStorageInfoPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStorageInfoPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  rootPath = Field()
  device = Field()
  subvolume = Field()
  fileSystemType = Field()
  name = Field()
  bytesTotal = Field()
  bytesFree = Field()
  bytesAvailable = Field()
  blockSize = Field()
  readOnly = Field()
  ready = Field()
  valid = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rootPath.GET
  def _getRootPath(self) -> str:
    """
    Reads Qt's data member 'QString QStorageInfoPrivate::rootPath'.
    """
    #  reads the data member QString QStorageInfoPrivate::rootPath
    return self.uglySide.call('ritual_get_19QStorageInfoPrivate8rootPath')

  @device.GET
  def _getDevice(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QStorageInfoPrivate::device' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QStorageInfoPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QStorageInfoPrivate::device
    address = self.uglySide.call('ritual_get_19QStorageInfoPrivate6device')
    from . import QByteArray
    return QByteArray._cuteInside(address, self)

  @subvolume.GET
  def _getSubvolume(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QStorageInfoPrivate::subvolume' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QStorageInfoPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QStorageInfoPrivate::subvolume
    address = self.uglySide.call(
        'ritual_get_19QStorageInfoPrivate9subvolume',
    )
    from . import QByteArray
    return QByteArray._cuteInside(address, self)

  @fileSystemType.GET
  def _getFileSystemType(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QStorageInfoPrivate::fileSystemType'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QStorageInfoPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QStorageInfoPrivate::fileSystemType
    address = self.uglySide.call(
        'ritual_get_19QStorageInfoPrivate14fileSystemType',
    )
    from . import QByteArray
    return QByteArray._cuteInside(address, self)

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QStorageInfoPrivate::name'.
    """
    #  reads the data member QString QStorageInfoPrivate::name
    return self.uglySide.call('ritual_get_19QStorageInfoPrivate4name')

  @bytesTotal.GET
  def _getBytesTotal(self) -> int:
    """
    Reads Qt's data member 'qint64 QStorageInfoPrivate::bytesTotal'.
    """
    #  reads the data member qint64 QStorageInfoPrivate::bytesTotal
    return self.uglySide.call('ritual_get_19QStorageInfoPrivate10bytesTotal')

  @bytesFree.GET
  def _getBytesFree(self) -> int:
    """
    Reads Qt's data member 'qint64 QStorageInfoPrivate::bytesFree'.
    """
    #  reads the data member qint64 QStorageInfoPrivate::bytesFree
    return self.uglySide.call('ritual_get_19QStorageInfoPrivate9bytesFree')

  @bytesAvailable.GET
  def _getBytesAvailable(self) -> int:
    """
    Reads Qt's data member 'qint64 QStorageInfoPrivate::bytesAvailable'.
    """
    #  reads the data member qint64 QStorageInfoPrivate::bytesAvailable
    return self.uglySide.call(
        'ritual_get_19QStorageInfoPrivate14bytesAvailable',
    )

  @blockSize.GET
  def _getBlockSize(self) -> int:
    """
    Reads Qt's data member 'int QStorageInfoPrivate::blockSize'.
    """
    #  reads the data member int QStorageInfoPrivate::blockSize
    return self.uglySide.call('ritual_get_19QStorageInfoPrivate9blockSize')

  @readOnly.GET
  def _getReadOnly(self) -> bool:
    """
    Reads Qt's data member 'bool QStorageInfoPrivate::readOnly'.
    """
    #  reads the data member bool QStorageInfoPrivate::readOnly
    return self.uglySide.call('ritual_get_19QStorageInfoPrivate8readOnly')

  @ready.GET
  def _getReady(self) -> bool:
    """
    Reads Qt's data member 'bool QStorageInfoPrivate::ready'.
    """
    #  reads the data member bool QStorageInfoPrivate::ready
    return self.uglySide.call('ritual_get_19QStorageInfoPrivate5ready')

  @valid.GET
  def _getValid(self) -> bool:
    """
    Reads Qt's data member 'bool QStorageInfoPrivate::valid'.
    """
    #  reads the data member bool QStorageInfoPrivate::valid
    return self.uglySide.call('ritual_get_19QStorageInfoPrivate5valid')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rootPath.SET
  def _setRootPath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QStorageInfoPrivate::rootPath'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('rootPath', value, str)
    #  writes the data member QString QStorageInfoPrivate::rootPath
    self.uglySide.call('ritual_set_19QStorageInfoPrivate8rootPath', value)

  @device.SET
  def _setDevice(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QStorageInfoPrivate::device'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('device', value, QByteArray)
    #  writes the data member QByteArray QStorageInfoPrivate::device
    self.uglySide.call(
        'ritual_set_19QStorageInfoPrivate6device', self._valueOf(value),
    )

  @subvolume.SET
  def _setSubvolume(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QStorageInfoPrivate::subvolume'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('subvolume', value, QByteArray)
    #  writes the data member QByteArray QStorageInfoPrivate::subvolume
    self.uglySide.call(
        'ritual_set_19QStorageInfoPrivate9subvolume', self._valueOf(value),
    )

  @fileSystemType.SET
  def _setFileSystemType(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QStorageInfoPrivate::fileSystemType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('fileSystemType', value, QByteArray)
    #  writes the data member QByteArray QStorageInfoPrivate::fileSystemType
    self.uglySide.call(
        'ritual_set_19QStorageInfoPrivate14fileSystemType',
        self._valueOf(value),
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QStorageInfoPrivate::name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QStorageInfoPrivate::name
    self.uglySide.call('ritual_set_19QStorageInfoPrivate4name', value)

  @bytesTotal.SET
  def _setBytesTotal(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QStorageInfoPrivate::bytesTotal'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bytesTotal', value, int)
    #  writes the data member qint64 QStorageInfoPrivate::bytesTotal
    self.uglySide.call('ritual_set_19QStorageInfoPrivate10bytesTotal', value)

  @bytesFree.SET
  def _setBytesFree(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QStorageInfoPrivate::bytesFree'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bytesFree', value, int)
    #  writes the data member qint64 QStorageInfoPrivate::bytesFree
    self.uglySide.call('ritual_set_19QStorageInfoPrivate9bytesFree', value)

  @bytesAvailable.SET
  def _setBytesAvailable(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QStorageInfoPrivate::bytesAvailable'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bytesAvailable', value, int)
    #  writes the data member qint64 QStorageInfoPrivate::bytesAvailable
    self.uglySide.call(
        'ritual_set_19QStorageInfoPrivate14bytesAvailable', value,
    )

  @blockSize.SET
  def _setBlockSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStorageInfoPrivate::blockSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('blockSize', value, int)
    #  writes the data member int QStorageInfoPrivate::blockSize
    self.uglySide.call('ritual_set_19QStorageInfoPrivate9blockSize', value)

  @readOnly.SET
  def _setReadOnly(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QStorageInfoPrivate::readOnly'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('readOnly', value, bool)
    #  writes the data member bool QStorageInfoPrivate::readOnly
    self.uglySide.call('ritual_set_19QStorageInfoPrivate8readOnly', value)

  @ready.SET
  def _setReady(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QStorageInfoPrivate::ready'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ready', value, bool)
    #  writes the data member bool QStorageInfoPrivate::ready
    self.uglySide.call('ritual_set_19QStorageInfoPrivate5ready', value)

  @valid.SET
  def _setValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QStorageInfoPrivate::valid'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('valid', value, bool)
    #  writes the data member bool QStorageInfoPrivate::valid
    self.uglySide.call('ritual_set_19QStorageInfoPrivate5valid', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStorageInfoPrivate:
    """
    Gives a new QStorageInfoPrivate made by Qt's copy constructor: a C++
    QStorageInfoPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QStorageInfoPrivate(self)

  def __deepcopy__(self, memo: dict) -> QStorageInfoPrivate:
    """As '__copy__': C++ copies a QStorageInfoPrivate whole."""
    return QStorageInfoPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QStorageInfoPrivate::QStorageInfoPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstorageinfoprivate.html#QStorageInfoPrivate
    """
    #  QStorageInfoPrivate::QStorageInfoPrivate()
    self._noteCreation(QStorageInfoPrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QStorageInfoPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStorageInfoPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QStorageInfoPrivate::QStorageInfoPrivate(const QStorageInfoPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstorageinfoprivate.html#QStorageInfoPrivate

    Parameters
    ----------

    other : QStorageInfoPrivate
      Passed on as a value: Qt reads the C++ QStorageInfoPrivate, which stays
      Python's own.
    """
    #  QStorageInfoPrivate::QStorageInfoPrivate(const QStorageInfoPrivate
    #      &other)
    self._noteCreation(QStorageInfoPrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QStorageInfoPrivateC1ERKS_',
        self._valueOf(other),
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

  @staticmethod
  def doStat(*__, **_) -> Never:
    """
    Qt's 'void QStorageInfoPrivate::doStat()': cannot be called and cannot be
    called through the meta-object and cannot be copied: no header file has
    its code, Qt's source does not mark it or its class for use from outside
    Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QStorageInfoPrivate.doStat' has no cute function yet. Qt's 'void "
        "QStorageInfoPrivate::doStat()': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def isParentOf(*__, **_) -> Never:
    """
    Qt's 'QStorageInfoPrivate::isParentOf': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QStorageInfoPrivate.isParentOf' has no cute function yet. Qt's "
        "'QStorageInfoPrivate::isParentOf': a template: a pattern and no "
        "single function.")

  @staticmethod
  def mountedVolumes(*__, **_) -> Never:
    """
    Qt's 'QList<QStorageInfo> QStorageInfoPrivate::mountedVolumes()': cannot
    be called and cannot be called through the meta-object and cannot be
    copied: no header file has its code, Qt's source does not mark it or its
    class for use from outside Qt or writes it 'inline' or nowhere, and it is
    no signal, slot or invokable function giving back nothing, of a class
    built on QObject, and Qt's source has no code for it that could be told
    from the rest.
    """
    raise NotImplementedError(
        "'QStorageInfoPrivate.mountedVolumes' has no cute function yet. "
        "Qt's 'QList<QStorageInfo> QStorageInfoPrivate::mountedVolumes()': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def retrieveVolumeInfo(*__, **_) -> Never:
    """
    Qt's 'void QStorageInfoPrivate::retrieveVolumeInfo()': cannot be called
    and cannot be called through the meta-object and cannot be copied: no
    header file has its code, Qt's source does not mark it or its class for
    use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QStorageInfoPrivate.retrieveVolumeInfo' has no cute function yet. "
        "Qt's 'void QStorageInfoPrivate::retrieveVolumeInfo()': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def setFromMountInfo(*__, **_) -> Never:
    """
    Qt's 'void QStorageInfoPrivate::setFromMountInfo(MountInfo &&info)':
    takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QStorageInfoPrivate.setFromMountInfo' has no cute function yet. "
        "Qt's 'void QStorageInfoPrivate::setFromMountInfo(MountInfo "
        "&&info)': takes a type Python has no way to hand over yet.")
