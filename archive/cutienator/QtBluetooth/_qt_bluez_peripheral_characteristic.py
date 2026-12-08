"""
QtBluezPeripheralCharacteristic binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/bluezperipheralobjects_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QtBluezPeripheralCharacteristic to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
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


class QtBluezPeripheralCharacteristic(QtBluezPeripheralGattObject):
  """
  The cute side of Qt's QtBluezPeripheralCharacteristic: a plain Python
  object standing in front of one C++ QtBluezPeripheralCharacteristic.

  It is built on the cute 'QtBluezPeripheralGattObject', as Qt's
  QtBluezPeripheralCharacteristic is built on Qt's
  QtBluezPeripheralGattObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QtBluezPeripheralCharacteristic that has a ritual
  and that Python can call so far, 4 names in all: 'metaObject',
  'StartNotify', 'StopNotify', 'valueUpdatedByRemote'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QtBluezPeripheralCharacteristic that Python can
  read are attributes, 7 in all: 'm_adaptor', 'm_servicePath', 'm_notifying',
  'm_value', 'm_flags', 'm_minimumValueLength', 'm_maximumValueLength'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QtBluezPeripheralCharacteristic::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int QtBluezPeripheralCharacteristic::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'InterfaceList QtBluezPeripheralCharacteristic::properties() const':
    gives a type Python has no way to take yet.

  What has no ritual
  ------------------

  9 of the 16 functions Qt declares: 6 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 2 not a gap;
  1 leans on 'QtBluezPeripheralCharacteristic.

  What to expect
  --------------

  - The C++ QtBluezPeripheralCharacteristic is created at the first use, not
    by 'QtBluezPeripheralCharacteristic(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtBluezPeripheralCharacteristic.
  - Qt tells when it has removed the C++ QtBluezPeripheralCharacteristic.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QtBluezPeripheralCharacteristic that has no cute
    function yet, 'ReadValue', 'WriteValue', '__init__', 'initializeFlags',
    'initializeValue', 'localValueUpdate', holds a function that raises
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
  __qt_class__ = 'QtBluezPeripheralCharacteristic'
  #  The signals Qt declares in QtBluezPeripheralCharacteristic, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('valueUpdatedByRemote',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtBluezPeripheralCharacteristic, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_adaptor = Field()
  m_servicePath = Field()
  m_notifying = Field()
  m_value = Field()
  m_flags = Field()
  m_minimumValueLength = Field()
  m_maximumValueLength = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_adaptor.GET
  def _getM_adaptor(
      self,
  ) -> Optional[QtBluetoothPrivate.OrgBluezGattCharacteristic1Adaptor]:
    """
    Reads Qt's data member
    'QtBluetoothPrivate::OrgBluezGattCharacteristic1Adaptor *
    QtBluezPeripheralCharacteristic::m_adaptor'.
    """
    #  reads the data member
    #      QtBluetoothPrivate::OrgBluezGattCharacteristic1Adaptor *
    #      QtBluezPeripheralCharacteristic::m_adaptor
    address = self.uglySide.call(
        'ritual_get_31QtBluezPeripheralCharacteristic9m_adaptor',
    )
    return QtBluetoothPrivate.OrgBluezGattCharacteristic1Adaptor._cuteAt(address)

  @m_servicePath.GET
  def _getM_servicePath(self) -> str:
    """
    Reads Qt's data member 'QString
    QtBluezPeripheralCharacteristic::m_servicePath'.
    """
    #  reads the data member QString
    #      QtBluezPeripheralCharacteristic::m_servicePath
    return self.uglySide.call(
        'ritual_get_31QtBluezPeripheralCharacteristic13m_servicePath',
    )

  @m_notifying.GET
  def _getM_notifying(self) -> bool:
    """
    Reads Qt's data member 'bool
    QtBluezPeripheralCharacteristic::m_notifying'.
    """
    #  reads the data member bool
    #      QtBluezPeripheralCharacteristic::m_notifying
    return self.uglySide.call(
        'ritual_get_31QtBluezPeripheralCharacteristic11m_notifying',
    )

  @m_value.GET
  def _getM_value(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QtBluezPeripheralCharacteristic::m_value' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QtBluezPeripheralCharacteristic. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray
    #      QtBluezPeripheralCharacteristic::m_value
    address = self.uglySide.call(
        'ritual_get_31QtBluezPeripheralCharacteristic7m_value',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_flags.GET
  def _getM_flags(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QtBluezPeripheralCharacteristic::m_flags' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QtBluezPeripheralCharacteristic. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStringList
    #      QtBluezPeripheralCharacteristic::m_flags
    address = self.uglySide.call(
        'ritual_get_31QtBluezPeripheralCharacteristic7m_flags',
    )
    return QStringList._cuteInside(address, self)

  @m_minimumValueLength.GET
  def _getM_minimumValueLength(self) -> int:
    """
    Reads Qt's data member 'int
    QtBluezPeripheralCharacteristic::m_minimumValueLength'.
    """
    #  reads the data member int
    #      QtBluezPeripheralCharacteristic::m_minimumValueLength
    return self.uglySide.call(
        'ritual_get_31QtBluezPeripheralCharacteristic20m_minimumValueLength',
    )

  @m_maximumValueLength.GET
  def _getM_maximumValueLength(self) -> int:
    """
    Reads Qt's data member 'int
    QtBluezPeripheralCharacteristic::m_maximumValueLength'.
    """
    #  reads the data member int
    #      QtBluezPeripheralCharacteristic::m_maximumValueLength
    return self.uglySide.call(
        'ritual_get_31QtBluezPeripheralCharacteristic20m_maximumValueLength',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QtBluezPeripheralCharacteristic::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheralcharacteristic.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QtBluezPeripheralCharacteristic::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK31QtBluezPeripheralCharacteristic10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_adaptor.SET
  def _setM_adaptor(
      self,
      value: QtBluetoothPrivate.OrgBluezGattCharacteristic1Adaptor,
  ) -> None:
    """
    Writes Qt's data member
    'QtBluetoothPrivate::OrgBluezGattCharacteristic1Adaptor *
    QtBluezPeripheralCharacteristic::m_adaptor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtBluetoothPrivate.OrgBluezGattCharacteristic1Adaptor, NoneType)):
      raise TypeException(
          'm_adaptor', value, QtBluetoothPrivate.OrgBluezGattCharacteristic1Adaptor, NoneType)
    #  writes the data member
    #      QtBluetoothPrivate::OrgBluezGattCharacteristic1Adaptor *
    #      QtBluezPeripheralCharacteristic::m_adaptor
    self.uglySide.call(
        'ritual_set_31QtBluezPeripheralCharacteristic9m_adaptor',
        self._addressOf(value),
    )

  @m_servicePath.SET
  def _setM_servicePath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QtBluezPeripheralCharacteristic::m_servicePath'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_servicePath', value, str)
    #  writes the data member QString
    #      QtBluezPeripheralCharacteristic::m_servicePath
    self.uglySide.call(
        'ritual_set_31QtBluezPeripheralCharacteristic13m_servicePath', value,
    )

  @m_notifying.SET
  def _setM_notifying(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QtBluezPeripheralCharacteristic::m_notifying'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_notifying', value, bool)
    #  writes the data member bool
    #      QtBluezPeripheralCharacteristic::m_notifying
    self.uglySide.call(
        'ritual_set_31QtBluezPeripheralCharacteristic11m_notifying', value,
    )

  @m_value.SET
  def _setM_value(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QtBluezPeripheralCharacteristic::m_value'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_value', value, QByteArray)
    #  writes the data member QByteArray
    #      QtBluezPeripheralCharacteristic::m_value
    self.uglySide.call(
        'ritual_set_31QtBluezPeripheralCharacteristic7m_value',
        self._valueOf(value),
    )

  @m_flags.SET
  def _setM_flags(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QtBluezPeripheralCharacteristic::m_flags'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_flags', value, QStringList)
    #  writes the data member QStringList
    #      QtBluezPeripheralCharacteristic::m_flags
    self.uglySide.call(
        'ritual_set_31QtBluezPeripheralCharacteristic7m_flags',
        self._valueOf(value),
    )

  @m_minimumValueLength.SET
  def _setM_minimumValueLength(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QtBluezPeripheralCharacteristic::m_minimumValueLength'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_minimumValueLength', value, int)
    #  writes the data member int
    #      QtBluezPeripheralCharacteristic::m_minimumValueLength
    self.uglySide.call(
        'ritual_set_31QtBluezPeripheralCharacteristic20m_minimumValueLength',
        value,
    )

  @m_maximumValueLength.SET
  def _setM_maximumValueLength(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QtBluezPeripheralCharacteristic::m_maximumValueLength'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maximumValueLength', value, int)
    #  writes the data member int
    #      QtBluezPeripheralCharacteristic::m_maximumValueLength
    self.uglySide.call(
        'ritual_set_31QtBluezPeripheralCharacteristic20m_maximumValueLength',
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
    Qt's
    'QtBluezPeripheralCharacteristic::QtBluezPeripheralCharacteristic(const
    QLowEnergyCharacteristicData &characteristicData, const QString
    &servicePath, quint16 ordinal, QLowEnergyHandle handle, QObject
    *parent)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: unknown type name
    'OrgBluezGattCharacteristic1Adaptor'; did you mean
    'QtBluetoothPrivate::OrgBluezGattCharacteristic1Adaptor'?.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralCharacteristic.__init__' has no cute function "
        "yet. Qt's "
        "'QtBluezPeripheralCharacteristic::QtBluezPeripheralCharacteristic(c"
        "onst QLowEnergyCharacteristicData &characteristicData, const "
        "QString &servicePath, quint16 ordinal, QLowEnergyHandle handle, "
        "QObject *parent)': Qt's library has no name for it, and its code "
        "in Qt's source does not compile apart from its file: unknown type "
        "name 'OrgBluezGattCharacteristic1Adaptor'; did you mean "
        "'QtBluetoothPrivate::OrgBluezGattCharacteristic1Adaptor'?.")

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

  def StartNotify(self) -> None:
    """
    Calls Qt's 'void QtBluezPeripheralCharacteristic::StartNotify()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheralcharacteristic.html#StartNotify
    """
    #  void QtBluezPeripheralCharacteristic::StartNotify()
    self.uglySide.call(
        'ritual_ZN31QtBluezPeripheralCharacteristic11StartNotifyEv',
    )

  def StopNotify(self) -> None:
    """
    Calls Qt's 'void QtBluezPeripheralCharacteristic::StopNotify()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheralcharacteristic.html#StopNotify
    """
    #  void QtBluezPeripheralCharacteristic::StopNotify()
    self.uglySide.call(
        'ritual_ZN31QtBluezPeripheralCharacteristic10StopNotifyEv',
    )

  @overload(int, QByteArray)
  def valueUpdatedByRemote(self, handle: int, value: QByteArray) -> None:
    """
    Calls Qt's 'void
    QtBluezPeripheralCharacteristic::valueUpdatedByRemote(QLowEnergyHandle
    handle, const QByteArray &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtbluezperipheralcharacteristic.html

    Parameters
    ----------

    handle : int
      Passed on as it is.

    value : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QtBluezPeripheralCharacteristic::valueUpdatedByRemote(
    #      QLowEnergyHandle handle, const QByteArray &value)
    self.uglySide.call(
        'ritual_ZN31QtBluezPeripheralCharacteristic20valueUpdatedByRemoteEt'
        'RK10QByteArray',
        handle, self._valueOf(value),
    )

  @staticmethod
  def ReadValue(*__, **_) -> Never:
    """
    Qt's 'QByteArray QtBluezPeripheralCharacteristic::ReadValue(const
    QVariantMap &options, QString &error)': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralCharacteristic.ReadValue' has no cute function "
        "yet. Qt's 'QByteArray "
        "QtBluezPeripheralCharacteristic::ReadValue(const QVariantMap "
        "&options, QString &error)': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def WriteValue(*__, **_) -> Never:
    """
    Qt's 'QString QtBluezPeripheralCharacteristic::WriteValue(const
    QByteArray &value, const QVariantMap &options)': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralCharacteristic.WriteValue' has no cute function "
        "yet. Qt's 'QString "
        "QtBluezPeripheralCharacteristic::WriteValue(const QByteArray "
        "&value, const QVariantMap &options)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: use of undeclared identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def initializeFlags(*__, **_) -> Never:
    """
    Qt's 'void QtBluezPeripheralCharacteristic::initializeFlags(const
    QLowEnergyCharacteristicData &data)': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralCharacteristic.initializeFlags' has no cute "
        "function yet. Qt's 'void "
        "QtBluezPeripheralCharacteristic::initializeFlags(const "
        "QLowEnergyCharacteristicData &data)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: use of undeclared identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def initializeValue(*__, **_) -> Never:
    """
    Qt's 'void QtBluezPeripheralCharacteristic::initializeValue(const
    QByteArray &value)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: use of undeclared
    identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralCharacteristic.initializeValue' has no cute "
        "function yet. Qt's 'void "
        "QtBluezPeripheralCharacteristic::initializeValue(const QByteArray "
        "&value)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def localValueUpdate(*__, **_) -> Never:
    """
    Qt's 'bool QtBluezPeripheralCharacteristic::localValueUpdate(const
    QByteArray &value)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: use of undeclared
    identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QtBluezPeripheralCharacteristic.localValueUpdate' has no cute "
        "function yet. Qt's 'bool "
        "QtBluezPeripheralCharacteristic::localValueUpdate(const QByteArray "
        "&value)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'QT_BT_BLUEZ'.")


#  Qt's 'QMap<QLowEnergyHandle, QtBluezPeripheralCharacteristic *>', which
#  'QMap['quint16', QtBluezPeripheralCharacteristic]' gives. It is completed
#  here, in the file of the class whose rituals it has.
QMap.createSpecialization(
    'quint16', QtBluezPeripheralCharacteristic, 'address',
    make='ritual_map_make_QMap_quint16_QtBluezPeripheralCharacteristic_ptr',
    put='ritual_map_put_QMap_quint16_QtBluezPeripheralCharacteristic_ptr',
    size='ritual_map_size_QMap_quint16_QtBluezPeripheralCharacteristic_ptr',
    key='ritual_map_key_QMap_quint16_QtBluezPeripheralCharacteristic_ptr',
    value='ritual_map_value_QMap_quint16_QtBluezPeripheralCharacteristic_ptr',
    has='ritual_map_has_QMap_quint16_QtBluezPeripheralCharacteristic_ptr',
    get='ritual_map_get_QMap_quint16_QtBluezPeripheralCharacteristic_ptr',
    drop='ritual_map_drop_QMap_quint16_QtBluezPeripheralCharacteristic_ptr',
)
