"""
QtBluezPeripheralApplication binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/bluezperipheralapplication_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QtBluezPeripheralApplication to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QMap, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QMetaObject
  from . import QBluetoothUuid, QLowEnergyServicePrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBluetoothUuid = WAIT['QBluetoothUuid']
  QByteArray = WAIT['QByteArray']
  QLowEnergyServicePrivate = WAIT['QLowEnergyServicePrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QtBluezPeripheralApplication(QObject):
  """
  The cute side of Qt's QtBluezPeripheralApplication: a plain Python object
  standing in front of one C++ QtBluezPeripheralApplication.

  It is built on the cute 'QObject', as Qt's QtBluezPeripheralApplication is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QtBluezPeripheralApplication that has a ritual and
  that Python can call so far, 9 names in all: 'metaObject',
  'registrationNeeded', 'errorOccurred', 'registered',
  'remoteDeviceAccessEvent', 'characteristicValueUpdatedByRemote',
  'descriptorValueUpdatedByRemote', 'handleForCharacteristic',
  'handleForDescriptor'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QtBluezPeripheralApplication that Python can read are attributes, 7 in all:
  'm_services', 'm_characteristics', 'm_descriptors', 'm_objectPath',
  'm_objectManager', 'm_gattManager', 'm_applicationRegistered'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QtBluezPeripheralApplication::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QtBluezPeripheralApplication::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QtBluezPeripheralApplication::~QtBluezPeripheralApplication()': the
    destructor: Python never removes a C++ QtBluezPeripheralApplication.
  - Qt's 'ManagedObjectList
    QtBluezPeripheralApplication::GetManagedObjects()': gives a type Python
    has no way to take yet.

  What has no ritual
  ------------------

  12 of the 25 functions Qt declares: 6 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 2 not a gap;
  2 leans on 'QtBluezPeripheralApplication; 2 leans on
  'QtBluezPeripheralGattObject.

  What to expect
  --------------

  - The C++ QtBluezPeripheralApplication is created at the first use, not by
    'QtBluezPeripheralApplication(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtBluezPeripheralApplication.
  - Qt tells when it has removed the C++ QtBluezPeripheralApplication. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QtBluezPeripheralApplication that has no cute function
    yet, 'GetManagedObjects', '__init__', 'addService',
    'localCharacteristicWrite', 'localDescriptorWrite',
    'registerApplication', 'registerServices', 'reset',
    'unregisterApplication', 'unregisterServices', holds a function that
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
  __qt_class__ = 'QtBluezPeripheralApplication'
  #  The signals Qt declares in QtBluezPeripheralApplication, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'errorOccurred', 'registered', 'remoteDeviceAccessEvent',
      'characteristicValueUpdatedByRemote', 'descriptorValueUpdatedByRemote',
  )

  #  A C++ QtBluezPeripheralApplication Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QtBluezPeripheralApplication'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtBluezPeripheralApplication, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_services = Field()
  m_characteristics = Field()
  m_descriptors = Field()
  m_objectPath = Field()
  m_objectManager = Field()
  m_gattManager = Field()
  m_applicationRegistered = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_services.GET
  def _getM_services(self) -> QMap['quint16', QtBluezPeripheralService]:
    """
    Reads Qt's data member 'QMap<QLowEnergyHandle, QtBluezPeripheralService
    *> QtBluezPeripheralApplication::m_services' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QtBluezPeripheralApplication. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMap<QLowEnergyHandle, QtBluezPeripheralService
    #      *> QtBluezPeripheralApplication::m_services
    address = self.uglySide.call(
        'ritual_get_28QtBluezPeripheralApplication10m_services',
    )
    from . import QtBluezPeripheralService
    return QMap['quint16', QtBluezPeripheralService]._cuteInside(address, self)

  @m_characteristics.GET
  def _getM_characteristics(
      self,
  ) -> QMap['quint16', QtBluezPeripheralCharacteristic]:
    """
    Reads Qt's data member 'QMap<QLowEnergyHandle,
    QtBluezPeripheralCharacteristic *>
    QtBluezPeripheralApplication::m_characteristics' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QtBluezPeripheralApplication. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMap<QLowEnergyHandle,
    #      QtBluezPeripheralCharacteristic *>
    #      QtBluezPeripheralApplication::m_characteristics
    address = self.uglySide.call(
        'ritual_get_28QtBluezPeripheralApplication17m_characteristics',
    )
    from . import QtBluezPeripheralCharacteristic
    return QMap['quint16', QtBluezPeripheralCharacteristic]._cuteInside(address, self)

  @m_descriptors.GET
  def _getM_descriptors(
      self,
  ) -> QMap['quint16', QtBluezPeripheralDescriptor]:
    """
    Reads Qt's data member 'QMap<QLowEnergyHandle,
    QtBluezPeripheralDescriptor *>
    QtBluezPeripheralApplication::m_descriptors' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QtBluezPeripheralApplication. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMap<QLowEnergyHandle,
    #      QtBluezPeripheralDescriptor *>
    #      QtBluezPeripheralApplication::m_descriptors
    address = self.uglySide.call(
        'ritual_get_28QtBluezPeripheralApplication13m_descriptors',
    )
    from . import QtBluezPeripheralDescriptor
    return QMap['quint16', QtBluezPeripheralDescriptor]._cuteInside(address, self)

  @m_objectPath.GET
  def _getM_objectPath(self) -> str:
    """
    Reads Qt's data member 'QString
    QtBluezPeripheralApplication::m_objectPath'.
    """
    #  reads the data member QString
    #      QtBluezPeripheralApplication::m_objectPath
    return self.uglySide.call(
        'ritual_get_28QtBluezPeripheralApplication12m_objectPath',
    )

  @m_objectManager.GET
  def _getM_objectManager(
      self,
  ) -> Optional[QtBluetoothPrivate.OrgFreedesktopDBusObjectManagerAdaptor]:
    """
    Reads Qt's data member
    'QtBluetoothPrivate::OrgFreedesktopDBusObjectManagerAdaptor *
    QtBluezPeripheralApplication::m_objectManager'.
    """
    #  reads the data member
    #      QtBluetoothPrivate::OrgFreedesktopDBusObjectManagerAdaptor *
    #      QtBluezPeripheralApplication::m_objectManager
    address = self.uglySide.call(
        'ritual_get_28QtBluezPeripheralApplication15m_objectManager',
    )
    return QtBluetoothPrivate.OrgFreedesktopDBusObjectManagerAdaptor._cuteAt(address)

  @m_gattManager.GET
  def _getM_gattManager(
      self,
  ) -> Optional[QtBluetoothPrivate.OrgBluezGattManager1Interface]:
    """
    Reads Qt's data member 'QtBluetoothPrivate::OrgBluezGattManager1Interface
    * QtBluezPeripheralApplication::m_gattManager'.
    """
    #  reads the data member
    #      QtBluetoothPrivate::OrgBluezGattManager1Interface *
    #      QtBluezPeripheralApplication::m_gattManager
    address = self.uglySide.call(
        'ritual_get_28QtBluezPeripheralApplication13m_gattManager',
    )
    return QtBluetoothPrivate.OrgBluezGattManager1Interface._cuteAt(address)

  @m_applicationRegistered.GET
  def _getM_applicationRegistered(self) -> bool:
    """
    Reads Qt's data member 'bool
    QtBluezPeripheralApplication::m_applicationRegistered'.
    """
    #  reads the data member bool
    #      QtBluezPeripheralApplication::m_applicationRegistered
    return self.uglySide.call(
        'ritual_get_28QtBluezPeripheralApplication23m_applicationRegistered',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QtBluezPeripheralApplication::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheralapplication.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QtBluezPeripheralApplication::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK28QtBluezPeripheralApplication10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_services.SET
  def _setM_services(
      self,
      value: QMap['quint16', QtBluezPeripheralService],
  ) -> None:
    """
    Writes Qt's data member 'QMap<QLowEnergyHandle, QtBluezPeripheralService
    *> QtBluezPeripheralApplication::m_services'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QtBluezPeripheralService
    if isinstance(value, (list, tuple)):
      value = QMap['quint16', QtBluezPeripheralService](value)
    if not isinstance(value, QMap['quint16', QtBluezPeripheralService]):
      raise TypeException(
          'm_services', value, QMap['quint16', QtBluezPeripheralService])
    #  writes the data member QMap<QLowEnergyHandle, QtBluezPeripheralService
    #      *> QtBluezPeripheralApplication::m_services
    self.uglySide.call(
        'ritual_set_28QtBluezPeripheralApplication10m_services',
        self._valueOf(value),
    )

  @m_characteristics.SET
  def _setM_characteristics(
      self,
      value: QMap['quint16', QtBluezPeripheralCharacteristic],
  ) -> None:
    """
    Writes Qt's data member 'QMap<QLowEnergyHandle,
    QtBluezPeripheralCharacteristic *>
    QtBluezPeripheralApplication::m_characteristics'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QtBluezPeripheralCharacteristic
    if isinstance(value, (list, tuple)):
      value = QMap['quint16', QtBluezPeripheralCharacteristic](value)
    if not isinstance(value, QMap['quint16', QtBluezPeripheralCharacteristic]):
      raise TypeException(
          'm_characteristics', value, QMap['quint16', QtBluezPeripheralCharacteristic])
    #  writes the data member QMap<QLowEnergyHandle,
    #      QtBluezPeripheralCharacteristic *>
    #      QtBluezPeripheralApplication::m_characteristics
    self.uglySide.call(
        'ritual_set_28QtBluezPeripheralApplication17m_characteristics',
        self._valueOf(value),
    )

  @m_descriptors.SET
  def _setM_descriptors(
      self,
      value: QMap['quint16', QtBluezPeripheralDescriptor],
  ) -> None:
    """
    Writes Qt's data member 'QMap<QLowEnergyHandle,
    QtBluezPeripheralDescriptor *>
    QtBluezPeripheralApplication::m_descriptors'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QtBluezPeripheralDescriptor
    if isinstance(value, (list, tuple)):
      value = QMap['quint16', QtBluezPeripheralDescriptor](value)
    if not isinstance(value, QMap['quint16', QtBluezPeripheralDescriptor]):
      raise TypeException(
          'm_descriptors', value, QMap['quint16', QtBluezPeripheralDescriptor])
    #  writes the data member QMap<QLowEnergyHandle,
    #      QtBluezPeripheralDescriptor *>
    #      QtBluezPeripheralApplication::m_descriptors
    self.uglySide.call(
        'ritual_set_28QtBluezPeripheralApplication13m_descriptors',
        self._valueOf(value),
    )

  @m_objectPath.SET
  def _setM_objectPath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QtBluezPeripheralApplication::m_objectPath'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_objectPath', value, str)
    #  writes the data member QString
    #      QtBluezPeripheralApplication::m_objectPath
    self.uglySide.call(
        'ritual_set_28QtBluezPeripheralApplication12m_objectPath', value,
    )

  @m_objectManager.SET
  def _setM_objectManager(
      self,
      value: QtBluetoothPrivate.OrgFreedesktopDBusObjectManagerAdaptor,
  ) -> None:
    """
    Writes Qt's data member
    'QtBluetoothPrivate::OrgFreedesktopDBusObjectManagerAdaptor *
    QtBluezPeripheralApplication::m_objectManager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtBluetoothPrivate.OrgFreedesktopDBusObjectManagerAdaptor, NoneType)):
      raise TypeException(
          'm_objectManager', value, QtBluetoothPrivate.OrgFreedesktopDBusObjectManagerAdaptor, NoneType)
    #  writes the data member
    #      QtBluetoothPrivate::OrgFreedesktopDBusObjectManagerAdaptor *
    #      QtBluezPeripheralApplication::m_objectManager
    self.uglySide.call(
        'ritual_set_28QtBluezPeripheralApplication15m_objectManager',
        self._addressOf(value),
    )

  @m_gattManager.SET
  def _setM_gattManager(
      self,
      value: QtBluetoothPrivate.OrgBluezGattManager1Interface,
  ) -> None:
    """
    Writes Qt's data member
    'QtBluetoothPrivate::OrgBluezGattManager1Interface *
    QtBluezPeripheralApplication::m_gattManager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtBluetoothPrivate.OrgBluezGattManager1Interface, NoneType)):
      raise TypeException(
          'm_gattManager', value, QtBluetoothPrivate.OrgBluezGattManager1Interface, NoneType)
    #  writes the data member
    #      QtBluetoothPrivate::OrgBluezGattManager1Interface *
    #      QtBluezPeripheralApplication::m_gattManager
    self.uglySide.call(
        'ritual_set_28QtBluezPeripheralApplication13m_gattManager',
        self._addressOf(value),
    )

  @m_applicationRegistered.SET
  def _setM_applicationRegistered(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QtBluezPeripheralApplication::m_applicationRegistered'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_applicationRegistered', value, bool)
    #  writes the data member bool
    #      QtBluezPeripheralApplication::m_applicationRegistered
    self.uglySide.call(
        'ritual_set_28QtBluezPeripheralApplication23m_applicationRegistered',
        value,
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
    Qt's 'QtBluezPeripheralApplication::QtBluezPeripheralApplication(const
    QString &localAdapterPath, QObject *parent)': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    unknown type name 'OrgFreedesktopDBusObjectManagerAdaptor'; did you mean
    'QtBluetoothPrivate::OrgFreedesktopDBusObjectManagerAdaptor'?.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralApplication.__init__' has no cute function yet. "
        "Qt's "
        "'QtBluezPeripheralApplication::QtBluezPeripheralApplication(const "
        "QString &localAdapterPath, QObject *parent)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: unknown type name "
        "'OrgFreedesktopDBusObjectManagerAdaptor'; did you mean "
        "'QtBluetoothPrivate::OrgFreedesktopDBusObjectManagerAdaptor'?.")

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

  def registrationNeeded(self) -> bool:
    """
    Calls Qt's 'bool QtBluezPeripheralApplication::registrationNeeded()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheralapplication.html
    """
    #  bool QtBluezPeripheralApplication::registrationNeeded()
    return self.uglySide.call(
        'ritual_ZN28QtBluezPeripheralApplication18registrationNeededEv',
    )

  def errorOccurred(self) -> None:
    """
    Calls Qt's 'void QtBluezPeripheralApplication::errorOccurred()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheralapplication.html#errorOccurred
    """
    #  void QtBluezPeripheralApplication::errorOccurred()
    self.uglySide.call(
        'ritual_ZN28QtBluezPeripheralApplication13errorOccurredEv',
    )

  def registered(self) -> None:
    """
    Calls Qt's 'void QtBluezPeripheralApplication::registered()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheralapplication.html#registered
    """
    #  void QtBluezPeripheralApplication::registered()
    self.uglySide.call(
        'ritual_ZN28QtBluezPeripheralApplication10registeredEv',
    )

  @overload(str, int)
  def remoteDeviceAccessEvent(
      self,
      remoteDeviceObjectPath: str,
      mtu: int,
  ) -> None:
    """
    Calls Qt's 'void
    QtBluezPeripheralApplication::remoteDeviceAccessEvent(const QString
    &remoteDeviceObjectPath, quint16 mtu)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheralapplication.html

    Parameters
    ----------

    remoteDeviceObjectPath : str
      Passed on as it is: a QString is made of it for the call.

    mtu : int
      Passed on as it is.
    """
    #  void QtBluezPeripheralApplication::remoteDeviceAccessEvent(const
    #      QString &remoteDeviceObjectPath, quint16 mtu)
    self.uglySide.call(
        'ritual_ZN28QtBluezPeripheralApplication23remoteDeviceAccessEventER'
        'K7QStringt',
        remoteDeviceObjectPath, mtu,
    )

  @overload(int, QByteArray)
  def characteristicValueUpdatedByRemote(
      self,
      handle: int,
      value: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void
    QtBluezPeripheralApplication::characteristicValueUpdatedByRemote(
    QLowEnergyHandle handle, const QByteArray &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheralapplication.html

    Parameters
    ----------

    handle : int
      Passed on as it is.

    value : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QtBluezPeripheralApplication::characteristicValueUpdatedByRemote(
    #      QLowEnergyHandle handle, const QByteArray &value)
    self.uglySide.call(
        'ritual_ZN28QtBluezPeripheralApplication34characteristicValueUpdate'
        'dByRemoteEtRK10QByteArray',
        handle, self._valueOf(value),
    )

  @overload(int, int, QByteArray)
  def descriptorValueUpdatedByRemote(
      self,
      characteristicHandle: int,
      descriptorHandle: int,
      value: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void
    QtBluezPeripheralApplication::descriptorValueUpdatedByRemote(
    QLowEnergyHandle characteristicHandle, QLowEnergyHandle descriptorHandle,
    const QByteArray &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheralapplication.html

    Parameters
    ----------

    characteristicHandle : int
      Passed on as it is.

    descriptorHandle : int
      Passed on as it is.

    value : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QtBluezPeripheralApplication::descriptorValueUpdatedByRemote(
    #      QLowEnergyHandle characteristicHandle, QLowEnergyHandle
    #      descriptorHandle, const QByteArray &value)
    self.uglySide.call(
        'ritual_ZN28QtBluezPeripheralApplication30descriptorValueUpdatedByR'
        'emoteEttRK10QByteArray',
        characteristicHandle, descriptorHandle, self._valueOf(value),
    )

  @overload(QBluetoothUuid, QLowEnergyServicePrivate)
  @overload(QBluetoothUuid, NoneType)
  def handleForCharacteristic(
      self,
      uuid: QBluetoothUuid,
      service: Optional[QLowEnergyServicePrivate],
  ) -> int:
    """
    Calls Qt's 'QLowEnergyHandle
    QtBluezPeripheralApplication::handleForCharacteristic(QBluetoothUuid
    uuid, QSharedPointer<QLowEnergyServicePrivate> service)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheralapplication.html

    Parameters
    ----------

    uuid : QBluetoothUuid
      Passed on as a value: Qt reads the C++ QBluetoothUuid, which stays
      Python's own.

    service : Optional[QLowEnergyServicePrivate]
      Passed on as a QSharedPointer<QLowEnergyServicePrivate> Qt shares the
      object by: the one the object holds, or, for an object Python owned
      alone, a first one, which takes the object over. None is passed on as
      no object.
    """
    #  QLowEnergyHandle
    #      QtBluezPeripheralApplication::handleForCharacteristic(
    #      QBluetoothUuid uuid, QSharedPointer<QLowEnergyServicePrivate>
    #      service)
    return self.uglySide.call(
        'ritual_ZN28QtBluezPeripheralApplication23handleForCharacteristicE1'
        '4QBluetoothUuid14QSharedPointerI24QLowEnergyServicePrivateE',
        self._valueOf(uuid), self._sharedOf(service, 'QtBluetooth',
        'QtBluezPeripheralApplication__qsp_QLowEnergyServicePrivate'),
    )

  @overload(QBluetoothUuid, QLowEnergyServicePrivate, int)
  @overload(QBluetoothUuid, NoneType, int)
  def handleForDescriptor(
      self,
      uuid: QBluetoothUuid,
      service: Optional[QLowEnergyServicePrivate],
      characteristicHandle: int,
  ) -> int:
    """
    Calls Qt's 'QLowEnergyHandle
    QtBluezPeripheralApplication::handleForDescriptor(QBluetoothUuid uuid,
    QSharedPointer<QLowEnergyServicePrivate> service, QLowEnergyHandle
    characteristicHandle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheralapplication.html

    Parameters
    ----------

    uuid : QBluetoothUuid
      Passed on as a value: Qt reads the C++ QBluetoothUuid, which stays
      Python's own.

    service : Optional[QLowEnergyServicePrivate]
      Passed on as a QSharedPointer<QLowEnergyServicePrivate> Qt shares the
      object by: the one the object holds, or, for an object Python owned
      alone, a first one, which takes the object over. None is passed on as
      no object.

    characteristicHandle : int
      Passed on as it is.
    """
    #  QLowEnergyHandle
    #      QtBluezPeripheralApplication::handleForDescriptor(QBluetoothUuid
    #      uuid, QSharedPointer<QLowEnergyServicePrivate> service,
    #      QLowEnergyHandle characteristicHandle)
    return self.uglySide.call(
        'ritual_ZN28QtBluezPeripheralApplication19handleForDescriptorE14QBl'
        'uetoothUuid14QSharedPointerI24QLowEnergyServicePrivateEt',
        self._valueOf(uuid), self._sharedOf(service, 'QtBluetooth',
        'QtBluezPeripheralApplication__qsp_QLowEnergyServicePrivate'),
        characteristicHandle,
    )

  @staticmethod
  def GetManagedObjects(*__, **_) -> Never:
    """
    Qt's 'ManagedObjectList
    QtBluezPeripheralApplication::GetManagedObjects()': gives a type Python
    has no way to take yet.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralApplication.GetManagedObjects' has no cute "
        "function yet. Qt's 'ManagedObjectList "
        "QtBluezPeripheralApplication::GetManagedObjects()': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def addService(*__, **_) -> Never:
    """
    Qt's 'void QtBluezPeripheralApplication::addService(const
    QLowEnergyServiceData &serviceData,
    QSharedPointer<QLowEnergyServicePrivate> servicePrivate, QLowEnergyHandle
    serviceHandle)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralApplication.addService' has no cute function "
        "yet. Qt's 'void QtBluezPeripheralApplication::addService(const "
        "QLowEnergyServiceData &serviceData, "
        "QSharedPointer<QLowEnergyServicePrivate> servicePrivate, "
        "QLowEnergyHandle serviceHandle)': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "use of undeclared identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def localCharacteristicWrite(*__, **_) -> Never:
    """
    Qt's 'bool
    QtBluezPeripheralApplication::localCharacteristicWrite(QLowEnergyHandle
    handle, const QByteArray &value)': Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralApplication.localCharacteristicWrite' has no "
        "cute function yet. Qt's 'bool "
        "QtBluezPeripheralApplication::localCharacteristicWrite(QLowEnergyHa"
        "ndle handle, const QByteArray &value)': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def localDescriptorWrite(*__, **_) -> Never:
    """
    Qt's 'bool
    QtBluezPeripheralApplication::localDescriptorWrite(QLowEnergyHandle
    handle, const QByteArray &value)': Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralApplication.localDescriptorWrite' has no cute "
        "function yet. Qt's 'bool "
        "QtBluezPeripheralApplication::localDescriptorWrite(QLowEnergyHandle"
        " handle, const QByteArray &value)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: use of undeclared identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def registerApplication(*__, **_) -> Never:
    """
    Qt's 'void QtBluezPeripheralApplication::registerApplication()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralApplication.registerApplication' has no cute "
        "function yet. Qt's 'void "
        "QtBluezPeripheralApplication::registerApplication()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def registerServices(*__, **_) -> Never:
    """
    Qt's 'void QtBluezPeripheralApplication::registerServices()': leans on
    'QtBluezPeripheralGattObject::registerObject()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralApplication.registerServices' has no cute "
        "function yet. Qt's 'void "
        "QtBluezPeripheralApplication::registerServices()': leans on "
        "'QtBluezPeripheralGattObject::registerObject()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def reset(*__, **_) -> Never:
    """
    Qt's 'void QtBluezPeripheralApplication::reset()': leans on
    'QtBluezPeripheralApplication::unregisterApplication()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralApplication.reset' has no cute function yet. "
        "Qt's 'void QtBluezPeripheralApplication::reset()': leans on "
        "'QtBluezPeripheralApplication::unregisterApplication()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def unregisterApplication(*__, **_) -> Never:
    """
    Qt's 'void QtBluezPeripheralApplication::unregisterApplication()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralApplication.unregisterApplication' has no cute "
        "function yet. Qt's 'void "
        "QtBluezPeripheralApplication::unregisterApplication()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'QT_BT_BLUEZ'.")

  @staticmethod
  def unregisterServices(*__, **_) -> Never:
    """
    Qt's 'void QtBluezPeripheralApplication::unregisterServices()': leans on
    'QtBluezPeripheralGattObject::unregisterObject()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralApplication.unregisterServices' has no cute "
        "function yet. Qt's 'void "
        "QtBluezPeripheralApplication::unregisterServices()': leans on "
        "'QtBluezPeripheralGattObject::unregisterObject()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")
