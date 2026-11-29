"""
QtBluezPeripheralConnectionManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/bluezperipheralconnectionmanager_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtBluezPeripheralConnectionManager to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import QBluetoothAddress
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBluetoothAddress = WAIT['QBluetoothAddress']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QtBluezPeripheralConnectionManager(QObject):
  """
  The cute side of Qt's QtBluezPeripheralConnectionManager: a plain Python
  object standing in front of one C++ QtBluezPeripheralConnectionManager.

  It is built on the cute 'QObject', as Qt's
  QtBluezPeripheralConnectionManager is built on Qt's QObject, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QtBluezPeripheralConnectionManager that has a ritual
  and that Python can call so far, 6 names in all: 'metaObject', 'reset',
  'remoteDeviceAccessEvent', 'connectivityStateChanged',
  'remoteDeviceChanged', 'remoteDeviceDisconnected'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QtBluezPeripheralConnectionManager that Python can
  read are attributes, 3 in all: 'm_connected', 'm_hostAdapterPath',
  'm_localDevice'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QtBluezPeripheralConnectionManager::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int
    QtBluezPeripheralConnectionManager::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  5 of the 13 functions Qt declares: 2 not a gap; 2 leans on
  'QtBluezPeripheralConnectionManager; 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QtBluezPeripheralConnectionManager is created at the first use,
    not by 'QtBluezPeripheralConnectionManager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtBluezPeripheralConnectionManager.
  - Qt tells when it has removed the C++ QtBluezPeripheralConnectionManager.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QtBluezPeripheralConnectionManager that has no cute
    function yet, '__init__', 'disconnectDevices', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtBluezPeripheralConnectionManager'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtBluezPeripheralConnectionManager, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_connected = Field()
  m_hostAdapterPath = Field()
  m_localDevice = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_connected.GET
  def _getM_connected(self) -> bool:
    """
    Reads Qt's data member 'bool
    QtBluezPeripheralConnectionManager::m_connected'.
    """
    #  reads the data member bool
    #      QtBluezPeripheralConnectionManager::m_connected
    return self.uglySide.call(
        'ritual_get_34QtBluezPeripheralConnectionManager11m_connected',
    )

  @m_hostAdapterPath.GET
  def _getM_hostAdapterPath(self) -> str:
    """
    Reads Qt's data member 'QString
    QtBluezPeripheralConnectionManager::m_hostAdapterPath'.
    """
    #  reads the data member QString
    #      QtBluezPeripheralConnectionManager::m_hostAdapterPath
    return self.uglySide.call(
        'ritual_get_34QtBluezPeripheralConnectionManager17m_hostAdapterPath',
    )

  @m_localDevice.GET
  def _getM_localDevice(self) -> Optional[QBluetoothLocalDevice]:
    """
    Reads Qt's data member 'QBluetoothLocalDevice *
    QtBluezPeripheralConnectionManager::m_localDevice'.
    """
    #  reads the data member QBluetoothLocalDevice *
    #      QtBluezPeripheralConnectionManager::m_localDevice
    address = self.uglySide.call(
        'ritual_get_34QtBluezPeripheralConnectionManager13m_localDevice',
    )
    from . import QBluetoothLocalDevice
    return QBluetoothLocalDevice._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QtBluezPeripheralConnectionManager::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheralconnectionmanager.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QtBluezPeripheralConnectionManager::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK34QtBluezPeripheralConnectionManager10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_connected.SET
  def _setM_connected(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QtBluezPeripheralConnectionManager::m_connected'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_connected', value, bool)
    #  writes the data member bool
    #      QtBluezPeripheralConnectionManager::m_connected
    self.uglySide.call(
        'ritual_set_34QtBluezPeripheralConnectionManager11m_connected',
        value,
    )

  @m_hostAdapterPath.SET
  def _setM_hostAdapterPath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QtBluezPeripheralConnectionManager::m_hostAdapterPath'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_hostAdapterPath', value, str)
    #  writes the data member QString
    #      QtBluezPeripheralConnectionManager::m_hostAdapterPath
    self.uglySide.call(
        'ritual_set_34QtBluezPeripheralConnectionManager17m_hostAdapterPath',
        value,
    )

  @m_localDevice.SET
  def _setM_localDevice(self, value: QBluetoothLocalDevice) -> None:
    """
    Writes Qt's data member 'QBluetoothLocalDevice *
    QtBluezPeripheralConnectionManager::m_localDevice'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QBluetoothLocalDevice
    if not isinstance(value, (QBluetoothLocalDevice, NoneType)):
      raise TypeException(
          'm_localDevice', value, QBluetoothLocalDevice, NoneType)
    #  writes the data member QBluetoothLocalDevice *
    #      QtBluezPeripheralConnectionManager::m_localDevice
    self.uglySide.call(
        'ritual_set_34QtBluezPeripheralConnectionManager13m_localDevice',
        self._addressOf(value),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's
    'QtBluezPeripheralConnectionManager::QtBluezPeripheralConnectionManager(
    const QBluetoothAddress &localAddress, QObject *parent)': leans on
    'QtBluezPeripheralConnectionManager::staticMetaObject', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralConnectionManager.__init__' has no cute function "
        "yet. Qt's "
        "'QtBluezPeripheralConnectionManager::QtBluezPeripheralConnectionMan"
        "ager(const QBluetoothAddress &localAddress, QObject *parent)': "
        "leans on 'QtBluezPeripheralConnectionManager::staticMetaObject', "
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

  def reset(self) -> None:
    """
    Calls Qt's 'void QtBluezPeripheralConnectionManager::reset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheralconnectionmanager.html#reset
    """
    #  void QtBluezPeripheralConnectionManager::reset()
    self.uglySide.call(
        'ritual_ZN34QtBluezPeripheralConnectionManager5resetEv',
    )

  @overload(str, int)
  def remoteDeviceAccessEvent(
      self,
      remoteDeviceObjectPath: str,
      mtu: int,
  ) -> None:
    """
    Calls Qt's 'void
    QtBluezPeripheralConnectionManager::remoteDeviceAccessEvent(const QString
    &remoteDeviceObjectPath, quint16 mtu)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheralconnectionmanager.html

    Parameters
    ----------

    remoteDeviceObjectPath : str
      Passed on as it is: a QString is made of it for the call.

    mtu : int
      Passed on as it is.
    """
    #  void QtBluezPeripheralConnectionManager::remoteDeviceAccessEvent(const
    #      QString &remoteDeviceObjectPath, quint16 mtu)
    self.uglySide.call(
        'ritual_ZN34QtBluezPeripheralConnectionManager23remoteDeviceAccessE'
        'ventERK7QStringt',
        remoteDeviceObjectPath, mtu,
    )

  @overload(bool)
  def connectivityStateChanged(self, connected: bool) -> None:
    """
    Calls Qt's 'void
    QtBluezPeripheralConnectionManager::connectivityStateChanged(bool
    connected)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheralconnectionmanager.html

    Parameters
    ----------

    connected : bool
      Passed on as it is.
    """
    #  void QtBluezPeripheralConnectionManager::connectivityStateChanged(bool
    #      connected)
    self.uglySide.call(
        'ritual_ZN34QtBluezPeripheralConnectionManager24connectivityStateCh'
        'angedEb',
        connected,
    )

  @overload(QBluetoothAddress, str, int)
  def remoteDeviceChanged(
      self,
      address: QBluetoothAddress,
      name: str,
      mtu: int,
  ) -> None:
    """
    Calls Qt's 'void
    QtBluezPeripheralConnectionManager::remoteDeviceChanged(const
    QBluetoothAddress &address, const QString &name, quint16 mtu)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheralconnectionmanager.html

    Parameters
    ----------

    address : QBluetoothAddress
      Passed on as a value: Qt reads the C++ QBluetoothAddress, which stays
      Python's own.

    name : str
      Passed on as it is: a QString is made of it for the call.

    mtu : int
      Passed on as it is.
    """
    #  void QtBluezPeripheralConnectionManager::remoteDeviceChanged(const
    #      QBluetoothAddress &address, const QString &name, quint16 mtu)
    self.uglySide.call(
        'ritual_ZN34QtBluezPeripheralConnectionManager19remoteDeviceChanged'
        'ERK17QBluetoothAddressRK7QStringt',
        self._valueOf(address), name, mtu,
    )

  @overload(QBluetoothAddress)
  def remoteDeviceDisconnected(self, address: QBluetoothAddress) -> None:
    """
    Calls Qt's 'void
    QtBluezPeripheralConnectionManager::remoteDeviceDisconnected(const
    QBluetoothAddress &address)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheralconnectionmanager.html

    Parameters
    ----------

    address : QBluetoothAddress
      Passed on as a value: Qt reads the C++ QBluetoothAddress, which stays
      Python's own.
    """
    #  void
    #      QtBluezPeripheralConnectionManager::remoteDeviceDisconnected(const
    #      QBluetoothAddress &address)
    self.uglySide.call(
        'ritual_ZN34QtBluezPeripheralConnectionManager24remoteDeviceDisconn'
        'ectedERK17QBluetoothAddress',
        self._valueOf(address),
    )

  @staticmethod
  def disconnectDevices(*__, **_) -> Never:
    """
    Qt's 'void QtBluezPeripheralConnectionManager::disconnectDevices()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: unknown type name 'OrgBluezDevice1Interface'; did
    you mean 'QtBluetoothPrivate::OrgBluezDevice1Interface'?.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralConnectionManager.disconnectDevices' has no cute "
        "function yet. Qt's 'void "
        "QtBluezPeripheralConnectionManager::disconnectDevices()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: unknown type name "
        "'OrgBluezDevice1Interface'; did you mean "
        "'QtBluetoothPrivate::OrgBluezDevice1Interface'?.")
