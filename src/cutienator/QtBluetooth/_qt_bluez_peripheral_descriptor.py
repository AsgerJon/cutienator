"""
QtBluezPeripheralDescriptor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/bluezperipheralobjects_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QtBluezPeripheralDescriptor to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QMap, QStringList
from . import QtBluezPeripheralGattObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QtBluezPeripheralDescriptor(QtBluezPeripheralGattObject):
  """
  The cute side of Qt's QtBluezPeripheralDescriptor: a plain Python object
  standing in front of one C++ QtBluezPeripheralDescriptor.

  It is built on the cute 'QtBluezPeripheralGattObject', as Qt's
  QtBluezPeripheralDescriptor is built on Qt's QtBluezPeripheralGattObject,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QtBluezPeripheralDescriptor that has a ritual and
  that Python can call so far, 2 names in all: 'metaObject',
  'valueUpdatedByRemote'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QtBluezPeripheralDescriptor that Python can read are attributes, 5 in all:
  'm_adaptor', 'm_characteristicPath', 'm_value', 'm_flags',
  'm_characteristicHandle'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QtBluezPeripheralDescriptor::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QtBluezPeripheralDescriptor::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'InterfaceList QtBluezPeripheralDescriptor::properties() const':
    gives a type Python has no way to take yet.

  What has no ritual
  ------------------

  8 of the 13 functions Qt declares: 5 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 2 not a gap;
  1 leans on 'QtBluezPeripheralDescriptor.

  What to expect
  --------------

  - The C++ QtBluezPeripheralDescriptor is created at the first use, not by
    'QtBluezPeripheralDescriptor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtBluezPeripheralDescriptor.
  - Qt tells when it has removed the C++ QtBluezPeripheralDescriptor. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QtBluezPeripheralDescriptor that has no cute function
    yet, 'ReadValue', 'WriteValue', '__init__', 'initializeFlags',
    'localValueUpdate', holds a function that raises 'NotImplementedError',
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
  __qt_class__ = 'QtBluezPeripheralDescriptor'
  #  The signals Qt declares in QtBluezPeripheralDescriptor, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('valueUpdatedByRemote',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtBluezPeripheralDescriptor, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_adaptor = Field()
  m_characteristicPath = Field()
  m_value = Field()
  m_flags = Field()
  m_characteristicHandle = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_adaptor.GET
  def _getM_adaptor(
      self,
  ) -> Optional[QtBluetoothPrivate.OrgBluezGattDescriptor1Adaptor]:
    """
    Reads Qt's data member
    'QtBluetoothPrivate::OrgBluezGattDescriptor1Adaptor *
    QtBluezPeripheralDescriptor::m_adaptor'.
    """
    #  reads the data member
    #      QtBluetoothPrivate::OrgBluezGattDescriptor1Adaptor *
    #      QtBluezPeripheralDescriptor::m_adaptor
    address = self.uglySide.call(
        'ritual_get_27QtBluezPeripheralDescriptor9m_adaptor',
    )
    return QtBluetoothPrivate.OrgBluezGattDescriptor1Adaptor._cuteAt(address)

  @m_characteristicPath.GET
  def _getM_characteristicPath(self) -> str:
    """
    Reads Qt's data member 'QString
    QtBluezPeripheralDescriptor::m_characteristicPath'.
    """
    #  reads the data member QString
    #      QtBluezPeripheralDescriptor::m_characteristicPath
    return self.uglySide.call(
        'ritual_get_27QtBluezPeripheralDescriptor20m_characteristicPath',
    )

  @m_value.GET
  def _getM_value(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QtBluezPeripheralDescriptor::m_value'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QtBluezPeripheralDescriptor. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QtBluezPeripheralDescriptor::m_value
    address = self.uglySide.call(
        'ritual_get_27QtBluezPeripheralDescriptor7m_value',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_flags.GET
  def _getM_flags(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QtBluezPeripheralDescriptor::m_flags'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QtBluezPeripheralDescriptor. It keeps this object
    alive while it is held.
    """
    #  reads the data member QStringList QtBluezPeripheralDescriptor::m_flags
    address = self.uglySide.call(
        'ritual_get_27QtBluezPeripheralDescriptor7m_flags',
    )
    return QStringList._cuteInside(address, self)

  @m_characteristicHandle.GET
  def _getM_characteristicHandle(self) -> int:
    """
    Reads Qt's data member 'QLowEnergyHandle
    QtBluezPeripheralDescriptor::m_characteristicHandle'.
    """
    #  reads the data member QLowEnergyHandle
    #      QtBluezPeripheralDescriptor::m_characteristicHandle
    return self.uglySide.call(
        'ritual_get_27QtBluezPeripheralDescriptor22m_characteristicHandle',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QtBluezPeripheralDescriptor::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheraldescriptor.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QtBluezPeripheralDescriptor::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK27QtBluezPeripheralDescriptor10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_adaptor.SET
  def _setM_adaptor(
      self,
      value: QtBluetoothPrivate.OrgBluezGattDescriptor1Adaptor,
  ) -> None:
    """
    Writes Qt's data member
    'QtBluetoothPrivate::OrgBluezGattDescriptor1Adaptor *
    QtBluezPeripheralDescriptor::m_adaptor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtBluetoothPrivate.OrgBluezGattDescriptor1Adaptor, NoneType)):
      raise TypeException(
          'm_adaptor', value, QtBluetoothPrivate.OrgBluezGattDescriptor1Adaptor, NoneType)
    #  writes the data member
    #      QtBluetoothPrivate::OrgBluezGattDescriptor1Adaptor *
    #      QtBluezPeripheralDescriptor::m_adaptor
    self.uglySide.call(
        'ritual_set_27QtBluezPeripheralDescriptor9m_adaptor',
        self._addressOf(value),
    )

  @m_characteristicPath.SET
  def _setM_characteristicPath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QtBluezPeripheralDescriptor::m_characteristicPath'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_characteristicPath', value, str)
    #  writes the data member QString
    #      QtBluezPeripheralDescriptor::m_characteristicPath
    self.uglySide.call(
        'ritual_set_27QtBluezPeripheralDescriptor20m_characteristicPath',
        value,
    )

  @m_value.SET
  def _setM_value(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QtBluezPeripheralDescriptor::m_value'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_value', value, QByteArray)
    #  writes the data member QByteArray QtBluezPeripheralDescriptor::m_value
    self.uglySide.call(
        'ritual_set_27QtBluezPeripheralDescriptor7m_value',
        self._valueOf(value),
    )

  @m_flags.SET
  def _setM_flags(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QtBluezPeripheralDescriptor::m_flags'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_flags', value, QStringList)
    #  writes the data member QStringList
    #      QtBluezPeripheralDescriptor::m_flags
    self.uglySide.call(
        'ritual_set_27QtBluezPeripheralDescriptor7m_flags',
        self._valueOf(value),
    )

  @m_characteristicHandle.SET
  def _setM_characteristicHandle(self, value: int) -> None:
    """
    Writes Qt's data member 'QLowEnergyHandle
    QtBluezPeripheralDescriptor::m_characteristicHandle'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_characteristicHandle', value, int)
    #  writes the data member QLowEnergyHandle
    #      QtBluezPeripheralDescriptor::m_characteristicHandle
    self.uglySide.call(
        'ritual_set_27QtBluezPeripheralDescriptor22m_characteristicHandle',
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
    Qt's 'QtBluezPeripheralDescriptor::QtBluezPeripheralDescriptor(const
    QLowEnergyDescriptorData &descriptorData, const QString
    &characteristicPath, quint16 ordinal, QLowEnergyHandle handle,
    QLowEnergyHandle characteristicHandle, QObject *parent)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: unknown type name 'OrgBluezGattDescriptor1Adaptor'; did
    you mean 'QtBluetoothPrivate::OrgBluezGattDescriptor1Adaptor'?.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralDescriptor.__init__' has no cute function yet. "
        "Qt's "
        "'QtBluezPeripheralDescriptor::QtBluezPeripheralDescriptor(const "
        "QLowEnergyDescriptorData &descriptorData, const QString "
        "&characteristicPath, quint16 ordinal, QLowEnergyHandle handle, "
        "QLowEnergyHandle characteristicHandle, QObject *parent)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: unknown type name "
        "'OrgBluezGattDescriptor1Adaptor'; did you mean "
        "'QtBluetoothPrivate::OrgBluezGattDescriptor1Adaptor'?.")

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

  @overload(int, int, QByteArray)
  def valueUpdatedByRemote(
      self,
      characteristicHandle: int,
      descriptorHandle: int,
      value: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void
    QtBluezPeripheralDescriptor::valueUpdatedByRemote(QLowEnergyHandle
    characteristicHandle, QLowEnergyHandle descriptorHandle, const QByteArray
    &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheraldescriptor.html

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
    #  void
    #      QtBluezPeripheralDescriptor::valueUpdatedByRemote(QLowEnergyHandle
    #      characteristicHandle, QLowEnergyHandle descriptorHandle, const
    #      QByteArray &value)
    self.uglySide.call(
        'ritual_ZN27QtBluezPeripheralDescriptor20valueUpdatedByRemoteEttRK1'
        '0QByteArray',
        characteristicHandle, descriptorHandle, self._valueOf(value),
    )

  @staticmethod
  def ReadValue(*__, **_) -> Never:
    """
    Qt's 'QByteArray QtBluezPeripheralDescriptor::ReadValue(const QVariantMap
    &options, QString &error)': Qt's library has no name for it, and its code
    in Qt's source does not compile apart from its file: use of undeclared
    identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralDescriptor.ReadValue' has no cute function yet. "
        "Qt's 'QByteArray QtBluezPeripheralDescriptor::ReadValue(const "
        "QVariantMap &options, QString &error)': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def WriteValue(*__, **_) -> Never:
    """
    Qt's 'QString QtBluezPeripheralDescriptor::WriteValue(const QByteArray
    &value, const QVariantMap &options)': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralDescriptor.WriteValue' has no cute function yet. "
        "Qt's 'QString QtBluezPeripheralDescriptor::WriteValue(const "
        "QByteArray &value, const QVariantMap &options)': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def initializeFlags(*__, **_) -> Never:
    """
    Qt's 'void QtBluezPeripheralDescriptor::initializeFlags(const
    QLowEnergyDescriptorData &data)': Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralDescriptor.initializeFlags' has no cute function "
        "yet. Qt's 'void QtBluezPeripheralDescriptor::initializeFlags(const "
        "QLowEnergyDescriptorData &data)': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "use of undeclared identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def localValueUpdate(*__, **_) -> Never:
    """
    Qt's 'bool QtBluezPeripheralDescriptor::localValueUpdate(const QByteArray
    &value)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralDescriptor.localValueUpdate' has no cute "
        "function yet. Qt's 'bool "
        "QtBluezPeripheralDescriptor::localValueUpdate(const QByteArray "
        "&value)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'QT_BT_BLUEZ'.")


#  Qt's 'QMap<QLowEnergyHandle, QtBluezPeripheralDescriptor *>', which
#  'QMap['quint16', QtBluezPeripheralDescriptor]' gives. It is completed
#  here, in the file of the class whose rituals it has.
QMap.createSpecialization(
    'quint16', QtBluezPeripheralDescriptor, 'address',
    make='ritual_map_make_QMap_quint16_QtBluezPeripheralDescriptor_ptr',
    put='ritual_map_put_QMap_quint16_QtBluezPeripheralDescriptor_ptr',
    size='ritual_map_size_QMap_quint16_QtBluezPeripheralDescriptor_ptr',
    key='ritual_map_key_QMap_quint16_QtBluezPeripheralDescriptor_ptr',
    value='ritual_map_value_QMap_quint16_QtBluezPeripheralDescriptor_ptr',
    has='ritual_map_has_QMap_quint16_QtBluezPeripheralDescriptor_ptr',
    get='ritual_map_get_QMap_quint16_QtBluezPeripheralDescriptor_ptr',
    drop='ritual_map_drop_QMap_quint16_QtBluezPeripheralDescriptor_ptr',
)
