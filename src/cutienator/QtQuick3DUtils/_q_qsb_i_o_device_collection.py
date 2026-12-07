"""
QQsbIODeviceCollection binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qqsbcollection_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQsbIODeviceCollection to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QSet
from . import QQsbCollection

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QIODevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QIODevice = WAIT['QIODevice']


class QQsbIODeviceCollection(QQsbCollection):
  """
  The cute side of Qt's QQsbIODeviceCollection: a plain Python object
  standing in front of one C++ QQsbIODeviceCollection.

  It is built on the cute 'QQsbCollection', as Qt's QQsbIODeviceCollection is
  built on Qt's QQsbCollection, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQsbIODeviceCollection that has a ritual and that
  Python can call so far, 6 names in all: 'map', 'unmap', 'availableEntries',
  'addEntry', 'extractEntry', 'dumpInfo'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QQsbIODeviceCollection that
  Python can read are attributes, 4 in all: 'device', 'devOwner', 'version',
  'entries'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQsbIODeviceCollection::~QQsbIODeviceCollection()': the destructor:
    Python never removes a C++ QQsbIODeviceCollection.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QQsbIODeviceCollection is created at the first use, not by
    'QQsbIODeviceCollection(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQsbIODeviceCollection.
  - Qt's QQsbIODeviceCollection has static functions beside functions of the
    object at 'dumpInfo'. Through an object, as in C++, a call only a static
    function takes is handed to it, through the class.
  """

  #  The enums Qt writes inside QQsbIODeviceCollection, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class DeviceOwner(CuteNum, scoped=True):
    """
    The enum 'QQsbIODeviceCollection::DeviceOwner' of Qt, with the 2 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Self = Kee[int](0)
    Extern = Kee[int](1)

  class MapMode(CuteNum):
    """
    The enum 'QQsbIODeviceCollection::MapMode' of Qt, with the 2 names Qt
    gives in it.
    """

    Read = Kee[int](1)
    Write = Kee[int](10)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQsbIODeviceCollection'

  #  A C++ QQsbIODeviceCollection Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQsbIODeviceCollection'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQsbIODeviceCollection, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  device = Field()
  devOwner = Field()
  version = Field()
  entries = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @device.GET
  def _getDevice(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice & QQsbIODeviceCollection::device'.
    """
    #  reads the data member QIODevice & QQsbIODeviceCollection::device
    address = self.uglySide.call(
        'ritual_get_22QQsbIODeviceCollection6device',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @devOwner.GET
  def _getDevOwner(self) -> DeviceOwner:
    """
    Reads Qt's data member 'QQsbIODeviceCollection::DeviceOwner
    QQsbIODeviceCollection::devOwner'.
    """
    #  reads the data member DeviceOwner QQsbIODeviceCollection::devOwner
    return QQsbIODeviceCollection.DeviceOwner(self.uglySide.call(
        'ritual_get_22QQsbIODeviceCollection8devOwner',
    ))

  @version.GET
  def _getVersion(self) -> int:
    """
    Reads Qt's data member 'quint8 QQsbIODeviceCollection::version'.
    """
    #  reads the data member quint8 QQsbIODeviceCollection::version
    return self.uglySide.call('ritual_get_22QQsbIODeviceCollection7version')

  @entries.GET
  def _getEntries(self) -> QSet[QQsbCollection.Entry]:
    """
    Reads Qt's data member 'QQsbCollection::EntryMap
    QQsbIODeviceCollection::entries' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQsbIODeviceCollection. It keeps this object alive while it is held.
    """
    #  reads the data member EntryMap QQsbIODeviceCollection::entries
    address = self.uglySide.call(
        'ritual_get_22QQsbIODeviceCollection7entries',
    )
    return QSet[QQsbCollection.Entry]._cuteInside(address, self)

  def availableEntries(self) -> QSet[QQsbCollection.Entry]:
    """
    Calls Qt's 'EntryMap QQsbIODeviceCollection::availableEntries() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqsbiodevicecollection.html#availableEntries

    Returns
    -------

    QSet[QQsbCollection.Entry]
      A new cute set around the copy Qt gave back. Python owns it.
    """
    #  EntryMap QQsbIODeviceCollection::availableEntries() const
    ritual = 'ritual_ZNK22QQsbIODeviceCollection16availableEntriesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QQsbIODeviceCollection16availableEntriesEv'
    address = self.uglySide.call(ritual)
    return QSet[QQsbCollection.Entry]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @devOwner.SET
  def _setDevOwner(self, value: DeviceOwner) -> None:
    """
    Writes Qt's data member 'QQsbIODeviceCollection::DeviceOwner
    QQsbIODeviceCollection::devOwner'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQsbIODeviceCollection.DeviceOwner):
      raise TypeException(
          'devOwner', value, QQsbIODeviceCollection.DeviceOwner)
    #  writes the data member DeviceOwner QQsbIODeviceCollection::devOwner
    self.uglySide.call(
        'ritual_set_22QQsbIODeviceCollection8devOwner', value.value,
    )

  @version.SET
  def _setVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QQsbIODeviceCollection::version'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('version', value, int)
    #  writes the data member quint8 QQsbIODeviceCollection::version
    self.uglySide.call('ritual_set_22QQsbIODeviceCollection7version', value)

  @entries.SET
  def _setEntries(self, value: QSet[QQsbCollection.Entry]) -> None:
    """
    Writes Qt's data member 'QQsbCollection::EntryMap
    QQsbIODeviceCollection::entries'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[QQsbCollection.Entry](value)
    if not isinstance(value, QSet[QQsbCollection.Entry]):
      raise TypeException('entries', value, QSet[QQsbCollection.Entry])
    #  writes the data member EntryMap QQsbIODeviceCollection::entries
    self.uglySide.call(
        'ritual_set_22QQsbIODeviceCollection7entries', self._valueOf(value),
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

  @overload(str)
  def __init__(self, filePath: str) -> None:
    """
    Notes what was given, for Qt's
    'QQsbIODeviceCollection::QQsbIODeviceCollection(const QString
    &filePath)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqsbiodevicecollection.html#QQsbIODeviceCollection

    Parameters
    ----------

    filePath : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QQsbIODeviceCollection::QQsbIODeviceCollection(const QString
    #      &filePath)
    self._noteCreation(QQsbIODeviceCollection, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN22QQsbIODeviceCollectionC1ERK7QString',
        filePath,
    ))

  @overload(QIODevice)
  def __init__(self, dev: QIODevice) -> None:
    """
    Notes what was given, for Qt's
    'QQsbIODeviceCollection::QQsbIODeviceCollection(QIODevice &dev)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqsbiodevicecollection.html#QQsbIODeviceCollection

    Parameters
    ----------

    dev : QIODevice
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QQsbIODeviceCollection::QQsbIODeviceCollection(QIODevice &dev)
    self._noteCreation(QQsbIODeviceCollection, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN22QQsbIODeviceCollectionC1ER9QIODevice',
        self._addressOf(dev),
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

  @overload(MapMode)
  def map(self, mode: MapMode) -> bool:
    """
    Calls Qt's 'bool QQsbIODeviceCollection::map(MapMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qqsbiodevicecollection.html#map

    Parameters
    ----------

    mode : MapMode
      Passed on as its number.
    """
    #  bool QQsbIODeviceCollection::map(MapMode mode)
    return self.uglySide.call(
        'ritual_ZN22QQsbIODeviceCollection3mapENS_7MapModeE', mode.value,
    )

  def unmap(self) -> None:
    """
    Calls Qt's 'void QQsbIODeviceCollection::unmap()'.

    Qt's own words: https://doc.qt.io/qt-6/qqsbiodevicecollection.html#unmap
    """
    #  void QQsbIODeviceCollection::unmap()
    self.uglySide.call('ritual_ZN22QQsbIODeviceCollection5unmapEv')

  @overload(QByteArray, QQsbCollection.EntryDesc)
  def addEntry(
      self,
      key: QByteArray,
      entryDesc: QQsbCollection.EntryDesc,
  ) -> QQsbCollection.Entry:
    """
    Calls Qt's 'Entry QQsbIODeviceCollection::addEntry(const QByteArray &key,
    const EntryDesc &entryDesc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqsbiodevicecollection.html#addEntry

    Parameters
    ----------

    key : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    entryDesc : QQsbCollection.EntryDesc
      Passed on as a value: Qt reads the C++ QQsbCollection::EntryDesc, which
      stays Python's own.

    Returns
    -------

    QQsbCollection.Entry
      A new cute QQsbCollection::Entry around the copy Qt gave back. Python
      owns it.
    """
    #  Entry QQsbIODeviceCollection::addEntry(const QByteArray &key, const
    #      EntryDesc &entryDesc)
    ritual = (
        'ritual_ZN22QQsbIODeviceCollection8addEntryERK10QByteArrayRKN14QQsb'
        'Collection9EntryDescE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQsbIODeviceCollection8addEntryERK10QByteArrayRKN'
          '14QQsbCollection9EntryDescE')
    address = self.uglySide.call(
        ritual, self._valueOf(key), self._valueOf(entryDesc),
    )
    return QQsbCollection.Entry._cuteOwning(address)

  @overload(QQsbCollection.Entry, QQsbCollection.EntryDesc)
  def extractEntry(
      self,
      entry: QQsbCollection.Entry,
      entryDesc: QQsbCollection.EntryDesc,
  ) -> bool:
    """
    Calls Qt's 'bool QQsbIODeviceCollection::extractEntry(Entry entry,
    EntryDesc &entryDesc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqsbiodevicecollection.html#extractEntry

    Parameters
    ----------

    entry : QQsbCollection.Entry
      Passed on as a value: Qt reads the C++ QQsbCollection::Entry, which
      stays Python's own.

    entryDesc : QQsbCollection.EntryDesc
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QQsbIODeviceCollection::extractEntry(Entry entry, EntryDesc
    #      &entryDesc)
    ritual = (
        'ritual_ZN22QQsbIODeviceCollection12extractEntryEN14QQsbCollection5'
        'EntryERNS0_9EntryDescE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQsbIODeviceCollection12extractEntryEN14QQsbColle'
          'ction5EntryERNS0_9EntryDescE')
    return self.uglySide.call(
        ritual, self._valueOf(entry), self._addressOf(entryDesc),
    )

  @overload()
  def dumpInfo(self) -> None:
    """
    Calls Qt's 'void QQsbIODeviceCollection::dumpInfo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqsbiodevicecollection.html#dumpInfo
    """
    #  void QQsbIODeviceCollection::dumpInfo()
    self.uglySide.call('ritual_ZN22QQsbIODeviceCollection8dumpInfoEv')

  @staticmethod
  @overload(str)
  def dumpInfo(device: str) -> None:
    """
    Calls Qt's 'void QQsbIODeviceCollection::dumpInfo(const QString
    &device)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqsbiodevicecollection.html#dumpInfo

    Parameters
    ----------

    device : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQsbIODeviceCollection::dumpInfo(const QString &device)
    Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN22QQsbIODeviceCollection8dumpInfoERK7QString',
        device,
    )

  @staticmethod
  @overload(QIODevice)
  def dumpInfo(device: QIODevice) -> None:
    """
    Calls Qt's 'void QQsbIODeviceCollection::dumpInfo(QIODevice &device)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqsbiodevicecollection.html#dumpInfo

    Parameters
    ----------

    device : QIODevice
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQsbIODeviceCollection::dumpInfo(QIODevice &device)
    Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN22QQsbIODeviceCollection8dumpInfoER9QIODevice',
        CuteMixin._addressOf(device),
    )

  @overload(str)
  @overload(QIODevice)
  def dumpInfo(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QQsbIODeviceCollection.dumpInfo(...)', which calls one of:
    - Qt's 'static void QQsbIODeviceCollection::dumpInfo(const QString
      &device)'
    - Qt's 'static void QQsbIODeviceCollection::dumpInfo(QIODevice &device)'
    """
    return QQsbIODeviceCollection.dumpInfo(*args, **kwargs)
