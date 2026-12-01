"""
QtBluezPeripheralGattObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/bluezperipheralobjects_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QtBluezPeripheralGattObject to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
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

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QtBluezPeripheralGattObject(QObject):
  """
  The cute side of Qt's QtBluezPeripheralGattObject: a plain Python object
  standing in front of one C++ QtBluezPeripheralGattObject.

  It is built on the cute 'QObject', as Qt's QtBluezPeripheralGattObject is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QtBluezPeripheralGattObject that has a ritual and
  that Python can call so far, 2 names in all: 'metaObject',
  'remoteDeviceAccessEvent'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QtBluezPeripheralGattObject that Python can read are attributes, 5 in all:
  'objectPath', 'uuid', 'handle', 'propertiesAdaptor', 'm_registered'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QtBluezPeripheralGattObject::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QtBluezPeripheralGattObject::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QtBluezPeripheralGattObject::~QtBluezPeripheralGattObject()': the
    destructor: Python never removes a C++ QtBluezPeripheralGattObject.
  - Qt's 'InterfaceList QtBluezPeripheralGattObject::properties() const':
    gives a type Python has no way to take yet.

  What has no ritual
  ------------------

  7 of the 13 functions Qt declares: 2 not a gap; 2 Qt's library has no name
  for it, and its code in Qt's source does not compile apart from its file; 2
  leans on 'QtBluezPeripheralGattObject; 1 the class is abstract, so C++
  cannot make one, and the C++ class of ours does not fill in every function
  it leaves open.

  What to expect
  --------------

  - The C++ QtBluezPeripheralGattObject is created at the first use, not by
    'QtBluezPeripheralGattObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtBluezPeripheralGattObject.
  - Qt tells when it has removed the C++ QtBluezPeripheralGattObject. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QtBluezPeripheralGattObject that has no cute function
    yet, '__init__', 'accessEvent', 'properties', 'registerObject',
    'unregisterObject', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtBluezPeripheralGattObject'
  #  The signals Qt declares in QtBluezPeripheralGattObject, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('remoteDeviceAccessEvent',)

  #  A C++ QtBluezPeripheralGattObject Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QtBluezPeripheralGattObject'

  #  The functions Qt calls itself that QtBluezPeripheralGattObject is the
  #  first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'properties': (
          'InterfaceList QtBluezPeripheralGattObject::properties() const',
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtBluezPeripheralGattObject, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  objectPath = Field()
  uuid = Field()
  handle = Field()
  propertiesAdaptor = Field()
  m_registered = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @objectPath.GET
  def _getObjectPath(self) -> str:
    """
    Reads Qt's data member 'QString QtBluezPeripheralGattObject::objectPath'.
    """
    #  reads the data member QString QtBluezPeripheralGattObject::objectPath
    return self.uglySide.call(
        'ritual_get_27QtBluezPeripheralGattObject10objectPath',
    )

  @uuid.GET
  def _getUuid(self) -> str:
    """
    Reads Qt's data member 'QString QtBluezPeripheralGattObject::uuid'.
    """
    #  reads the data member QString QtBluezPeripheralGattObject::uuid
    return self.uglySide.call(
        'ritual_get_27QtBluezPeripheralGattObject4uuid',
    )

  @handle.GET
  def _getHandle(self) -> int:
    """
    Reads Qt's data member 'QLowEnergyHandle
    QtBluezPeripheralGattObject::handle'.
    """
    #  reads the data member QLowEnergyHandle
    #      QtBluezPeripheralGattObject::handle
    return self.uglySide.call(
        'ritual_get_27QtBluezPeripheralGattObject6handle',
    )

  @propertiesAdaptor.GET
  def _getPropertiesAdaptor(
      self,
  ) -> Optional[QtBluetoothPrivate.OrgFreedesktopDBusPropertiesAdaptor]:
    """
    Reads Qt's data member
    'QtBluetoothPrivate::OrgFreedesktopDBusPropertiesAdaptor *
    QtBluezPeripheralGattObject::propertiesAdaptor'.
    """
    #  reads the data member
    #      QtBluetoothPrivate::OrgFreedesktopDBusPropertiesAdaptor *
    #      QtBluezPeripheralGattObject::propertiesAdaptor
    address = self.uglySide.call(
        'ritual_get_27QtBluezPeripheralGattObject17propertiesAdaptor',
    )
    return QtBluetoothPrivate.OrgFreedesktopDBusPropertiesAdaptor._cuteAt(address)

  @m_registered.GET
  def _getM_registered(self) -> bool:
    """
    Reads Qt's data member 'bool QtBluezPeripheralGattObject::m_registered'.
    """
    #  reads the data member bool QtBluezPeripheralGattObject::m_registered
    return self.uglySide.call(
        'ritual_get_27QtBluezPeripheralGattObject12m_registered',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QtBluezPeripheralGattObject::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheralgattobject.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QtBluezPeripheralGattObject::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK27QtBluezPeripheralGattObject10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @objectPath.SET
  def _setObjectPath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QtBluezPeripheralGattObject::objectPath'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('objectPath', value, str)
    #  writes the data member QString QtBluezPeripheralGattObject::objectPath
    self.uglySide.call(
        'ritual_set_27QtBluezPeripheralGattObject10objectPath', value,
    )

  @uuid.SET
  def _setUuid(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QtBluezPeripheralGattObject::uuid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('uuid', value, str)
    #  writes the data member QString QtBluezPeripheralGattObject::uuid
    self.uglySide.call(
        'ritual_set_27QtBluezPeripheralGattObject4uuid', value,
    )

  @handle.SET
  def _setHandle(self, value: int) -> None:
    """
    Writes Qt's data member 'QLowEnergyHandle
    QtBluezPeripheralGattObject::handle'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('handle', value, int)
    #  writes the data member QLowEnergyHandle
    #      QtBluezPeripheralGattObject::handle
    self.uglySide.call(
        'ritual_set_27QtBluezPeripheralGattObject6handle', value,
    )

  @propertiesAdaptor.SET
  def _setPropertiesAdaptor(
      self,
      value: QtBluetoothPrivate.OrgFreedesktopDBusPropertiesAdaptor,
  ) -> None:
    """
    Writes Qt's data member
    'QtBluetoothPrivate::OrgFreedesktopDBusPropertiesAdaptor *
    QtBluezPeripheralGattObject::propertiesAdaptor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtBluetoothPrivate.OrgFreedesktopDBusPropertiesAdaptor, NoneType)):
      raise TypeException(
          'propertiesAdaptor', value, QtBluetoothPrivate.OrgFreedesktopDBusPropertiesAdaptor, NoneType)
    #  writes the data member
    #      QtBluetoothPrivate::OrgFreedesktopDBusPropertiesAdaptor *
    #      QtBluezPeripheralGattObject::propertiesAdaptor
    self.uglySide.call(
        'ritual_set_27QtBluezPeripheralGattObject17propertiesAdaptor',
        self._addressOf(value),
    )

  @m_registered.SET
  def _setM_registered(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QtBluezPeripheralGattObject::m_registered'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_registered', value, bool)
    #  writes the data member bool QtBluezPeripheralGattObject::m_registered
    self.uglySide.call(
        'ritual_set_27QtBluezPeripheralGattObject12m_registered', value,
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
    Qt's 'QtBluezPeripheralGattObject::QtBluezPeripheralGattObject(const
    QString &objectPath, const QString &uuid, QLowEnergyHandle handle,
    QObject *parent)': the class is abstract, so C++ cannot make one, and the
    C++ class of ours does not fill in every function it leaves open.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralGattObject.__init__' has no cute function yet. "
        "Qt's "
        "'QtBluezPeripheralGattObject::QtBluezPeripheralGattObject(const "
        "QString &objectPath, const QString &uuid, QLowEnergyHandle handle, "
        "QObject *parent)': the class is abstract, so C++ cannot make one, "
        "and the C++ class of ours does not fill in every function it "
        "leaves open.")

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

  @overload(str, int)
  def remoteDeviceAccessEvent(
      self,
      remoteDeviceObjectPath: str,
      mtu: int,
  ) -> None:
    """
    Calls Qt's 'void
    QtBluezPeripheralGattObject::remoteDeviceAccessEvent(const QString
    &remoteDeviceObjectPath, quint16 mtu)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheralgattobject.html

    Parameters
    ----------

    remoteDeviceObjectPath : str
      Passed on as it is: a QString is made of it for the call.

    mtu : int
      Passed on as it is.
    """
    #  void QtBluezPeripheralGattObject::remoteDeviceAccessEvent(const
    #      QString &remoteDeviceObjectPath, quint16 mtu)
    self.uglySide.call(
        'ritual_ZN27QtBluezPeripheralGattObject23remoteDeviceAccessEventERK'
        '7QStringt',
        remoteDeviceObjectPath, mtu,
    )

  @staticmethod
  def accessEvent(*__, **_) -> Never:
    """
    Qt's 'void QtBluezPeripheralGattObject::accessEvent(const QVariantMap
    &options)': leans on
    'QtBluezPeripheralGattObject::remoteDeviceAccessEvent(QString const&,
    unsigned short)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralGattObject.accessEvent' has no cute function "
        "yet. Qt's 'void QtBluezPeripheralGattObject::accessEvent(const "
        "QVariantMap &options)': leans on "
        "'QtBluezPeripheralGattObject::remoteDeviceAccessEvent(QString "
        "const&, unsigned short)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def properties(*__, **_) -> Never:
    """
    Qt's 'InterfaceList QtBluezPeripheralGattObject::properties() const':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralGattObject.properties' has no cute function yet. "
        "Qt's 'InterfaceList QtBluezPeripheralGattObject::properties() "
        "const': gives a type Python has no way to take yet.")

  @staticmethod
  def registerObject(*__, **_) -> Never:
    """
    Qt's 'bool QtBluezPeripheralGattObject::registerObject()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralGattObject.registerObject' has no cute function "
        "yet. Qt's 'bool QtBluezPeripheralGattObject::registerObject()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'QT_BT_BLUEZ'.")

  @staticmethod
  def unregisterObject(*__, **_) -> Never:
    """
    Qt's 'void QtBluezPeripheralGattObject::unregisterObject()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralGattObject.unregisterObject' has no cute "
        "function yet. Qt's 'void "
        "QtBluezPeripheralGattObject::unregisterObject()': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'QT_BT_BLUEZ'.")
