"""
QtBluezPeripheralService binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/bluezperipheralobjects_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QtBluezPeripheralService to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QList, QMap
from . import QtBluezPeripheralGattObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QtBluezPeripheralService(QtBluezPeripheralGattObject):
  """
  The cute side of Qt's QtBluezPeripheralService: a plain Python object
  standing in front of one C++ QtBluezPeripheralService.

  It is built on the cute 'QtBluezPeripheralGattObject', as Qt's
  QtBluezPeripheralService is built on Qt's QtBluezPeripheralGattObject, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QtBluezPeripheralService that has a ritual and that
  Python can call so far, 1 name in all: 'metaObject'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QtBluezPeripheralService that Python can read are
  attributes, 3 in all: 'm_isPrimary', 'm_adaptor', 'm_includedServices'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QtBluezPeripheralService::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QtBluezPeripheralService::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'InterfaceList QtBluezPeripheralService::properties() const': gives
    a type Python has no way to take yet.

  What has no ritual
  ------------------

  5 of the 9 functions Qt declares: 2 not a gap; 2 Qt's library has no name
  for it, and its code in Qt's source does not compile apart from its file; 1
  leans on 'QtBluezPeripheralService.

  What to expect
  --------------

  - The C++ QtBluezPeripheralService is created at the first use, not by
    'QtBluezPeripheralService(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtBluezPeripheralService.
  - Qt tells when it has removed the C++ QtBluezPeripheralService. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QtBluezPeripheralService that has no cute function yet,
    '__init__', 'addIncludedService', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtBluezPeripheralService'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtBluezPeripheralService, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_isPrimary = Field()
  m_adaptor = Field()
  m_includedServices = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_isPrimary.GET
  def _getM_isPrimary(self) -> bool:
    """
    Reads Qt's data member 'bool QtBluezPeripheralService::m_isPrimary'.
    """
    #  reads the data member const bool QtBluezPeripheralService::m_isPrimary
    return self.uglySide.call(
        'ritual_get_24QtBluezPeripheralService11m_isPrimary',
    )

  @m_adaptor.GET
  def _getM_adaptor(
      self,
  ) -> Optional[QtBluetoothPrivate.OrgBluezGattService1Adaptor]:
    """
    Reads Qt's data member 'QtBluetoothPrivate::OrgBluezGattService1Adaptor *
    QtBluezPeripheralService::m_adaptor'.
    """
    #  reads the data member QtBluetoothPrivate::OrgBluezGattService1Adaptor
    #      * QtBluezPeripheralService::m_adaptor
    address = self.uglySide.call(
        'ritual_get_24QtBluezPeripheralService9m_adaptor',
    )
    return QtBluetoothPrivate.OrgBluezGattService1Adaptor._cuteAt(address)

  @m_includedServices.GET
  def _getM_includedServices(self) -> QList[QDBusObjectPath]:
    """
    Reads Qt's data member 'QList<QDBusObjectPath>
    QtBluezPeripheralService::m_includedServices' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QtBluezPeripheralService. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QDBusObjectPath>
    #      QtBluezPeripheralService::m_includedServices
    address = self.uglySide.call(
        'ritual_get_24QtBluezPeripheralService18m_includedServices',
    )
    from ..QtDBus import QDBusObjectPath
    return QList[QDBusObjectPath]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QtBluezPeripheralService::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheralservice.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QtBluezPeripheralService::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK24QtBluezPeripheralService10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_adaptor.SET
  def _setM_adaptor(
      self,
      value: QtBluetoothPrivate.OrgBluezGattService1Adaptor,
  ) -> None:
    """
    Writes Qt's data member 'QtBluetoothPrivate::OrgBluezGattService1Adaptor
    * QtBluezPeripheralService::m_adaptor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtBluetoothPrivate.OrgBluezGattService1Adaptor, NoneType)):
      raise TypeException(
          'm_adaptor', value, QtBluetoothPrivate.OrgBluezGattService1Adaptor, NoneType)
    #  writes the data member QtBluetoothPrivate::OrgBluezGattService1Adaptor
    #      * QtBluezPeripheralService::m_adaptor
    self.uglySide.call(
        'ritual_set_24QtBluezPeripheralService9m_adaptor',
        self._addressOf(value),
    )

  @m_includedServices.SET
  def _setM_includedServices(self, value: QList[QDBusObjectPath]) -> None:
    """
    Writes Qt's data member 'QList<QDBusObjectPath>
    QtBluezPeripheralService::m_includedServices'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtDBus import QDBusObjectPath
    if isinstance(value, (list, tuple)):
      value = QList[QDBusObjectPath](value)
    if not isinstance(value, QList[QDBusObjectPath]):
      raise TypeException(
          'm_includedServices', value, QList[QDBusObjectPath])
    #  writes the data member QList<QDBusObjectPath>
    #      QtBluezPeripheralService::m_includedServices
    self.uglySide.call(
        'ritual_set_24QtBluezPeripheralService18m_includedServices',
        self._valueOf(value),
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
    Qt's 'QtBluezPeripheralService::QtBluezPeripheralService(const
    QLowEnergyServiceData &serviceData, const QString &applicationPath,
    quint16 ordinal, QLowEnergyHandle handle, QObject *parent)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: unknown type name 'OrgBluezGattService1Adaptor'; did you
    mean 'QtBluetoothPrivate::OrgBluezGattService1Adaptor'?.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralService.__init__' has no cute function yet. Qt's "
        "'QtBluezPeripheralService::QtBluezPeripheralService(const "
        "QLowEnergyServiceData &serviceData, const QString "
        "&applicationPath, quint16 ordinal, QLowEnergyHandle handle, "
        "QObject *parent)': Qt's library has no name for it, and its code "
        "in Qt's source does not compile apart from its file: unknown type "
        "name 'OrgBluezGattService1Adaptor'; did you mean "
        "'QtBluetoothPrivate::OrgBluezGattService1Adaptor'?.")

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
  def addIncludedService(*__, **_) -> Never:
    """
    Qt's 'void QtBluezPeripheralService::addIncludedService(const QString
    &objectPath)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralService.addIncludedService' has no cute function "
        "yet. Qt's 'void QtBluezPeripheralService::addIncludedService(const "
        "QString &objectPath)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'QT_BT_BLUEZ'.")


#  Qt's 'QMap<QLowEnergyHandle, QtBluezPeripheralService *>', which
#  'QMap['quint16', QtBluezPeripheralService]' gives. It is completed here,
#  in the file of the class whose rituals it has.
QMap.createSpecialization(
    'quint16', QtBluezPeripheralService, 'address',
    make='ritual_map_make_QMap_quint16_QtBluezPeripheralService_ptr',
    put='ritual_map_put_QMap_quint16_QtBluezPeripheralService_ptr',
    size='ritual_map_size_QMap_quint16_QtBluezPeripheralService_ptr',
    key='ritual_map_key_QMap_quint16_QtBluezPeripheralService_ptr',
    value='ritual_map_value_QMap_quint16_QtBluezPeripheralService_ptr',
    has='ritual_map_has_QMap_quint16_QtBluezPeripheralService_ptr',
    get='ritual_map_get_QMap_quint16_QtBluezPeripheralService_ptr',
    drop='ritual_map_drop_QMap_quint16_QtBluezPeripheralService_ptr',
)
