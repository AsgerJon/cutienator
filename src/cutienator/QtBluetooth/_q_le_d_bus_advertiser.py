"""
QLeDBusAdvertiser binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/qleadvertiser_bluezdbus_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QLeDBusAdvertiser to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject


class QLeDBusAdvertiser(QObject):
  """
  The cute side of Qt's QLeDBusAdvertiser: a plain Python object standing in
  front of one C++ QLeDBusAdvertiser.

  It is built on the cute 'QObject', as Qt's QLeDBusAdvertiser is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QLeDBusAdvertiser that has a ritual and that Python
  can call so far, 3 names in all: 'metaObject', 'Release', 'errorOccurred'.
  None can be made from Python: one comes out of a function of another class
  that gives one back. The data members of Qt's QLeDBusAdvertiser that Python
  can read are attributes, 6 in all: 'm_advParams', 'm_advData',
  'm_advObjectPath', 'm_advDataDBus', 'm_advManager', 'm_advertising'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QLeDBusAdvertiser::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QLeDBusAdvertiser::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QLeDBusAdvertiser::~QLeDBusAdvertiser()': the destructor: Python
    never removes a C++ QLeDBusAdvertiser.

  What has no ritual
  ------------------

  9 of the 15 functions Qt declares: 5 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 2 not a gap;
  2 leans on 'QLeDBusAdvertiser.

  What to expect
  --------------

  - The C++ QLeDBusAdvertiser is created at the first use, not by
    'QLeDBusAdvertiser(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QLeDBusAdvertiser.
  - Qt tells when it has removed the C++ QLeDBusAdvertiser. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QLeDBusAdvertiser that has no cute function yet,
    '__init__', 'setAdvertisementDataForDBus', 'setAdvertisingParamsForDBus',
    'setDataForDBus', 'startAdvertising', 'stopAdvertising', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLeDBusAdvertiser'
  #  The signals Qt declares in QLeDBusAdvertiser, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('errorOccurred',)

  #  A C++ QLeDBusAdvertiser Python makes is of a C++ class of ours, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QLeDBusAdvertiser'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLeDBusAdvertiser, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_advParams = Field()
  m_advData = Field()
  m_advObjectPath = Field()
  m_advDataDBus = Field()
  m_advManager = Field()
  m_advertising = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_advParams.GET
  def _getM_advParams(self) -> QLowEnergyAdvertisingParameters:
    """
    Reads Qt's data member 'QLowEnergyAdvertisingParameters
    QLeDBusAdvertiser::m_advParams'.
    """
    #  reads the data member const QLowEnergyAdvertisingParameters
    #      QLeDBusAdvertiser::m_advParams
    address = self.uglySide.call(
        'ritual_get_17QLeDBusAdvertiser11m_advParams',
    )
    from . import QLowEnergyAdvertisingParameters
    return QLowEnergyAdvertisingParameters._cuteOwning(address)

  @m_advData.GET
  def _getM_advData(self) -> QLowEnergyAdvertisingData:
    """
    Reads Qt's data member 'QLowEnergyAdvertisingData
    QLeDBusAdvertiser::m_advData' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QLeDBusAdvertiser. It keeps this object alive while it is held.
    """
    #  reads the data member QLowEnergyAdvertisingData
    #      QLeDBusAdvertiser::m_advData
    address = self.uglySide.call('ritual_get_17QLeDBusAdvertiser9m_advData')
    from . import QLowEnergyAdvertisingData
    return QLowEnergyAdvertisingData._cuteInside(address, self)

  @m_advObjectPath.GET
  def _getM_advObjectPath(self) -> str:
    """
    Reads Qt's data member 'QString QLeDBusAdvertiser::m_advObjectPath'.
    """
    #  reads the data member const QString QLeDBusAdvertiser::m_advObjectPath
    return self.uglySide.call(
        'ritual_get_17QLeDBusAdvertiser15m_advObjectPath',
    )

  @m_advDataDBus.GET
  def _getM_advDataDBus(
      self,
  ) -> Optional[QtBluetoothPrivate.OrgBluezLEAdvertisement1Adaptor]:
    """
    Reads Qt's data member
    'QtBluetoothPrivate::OrgBluezLEAdvertisement1Adaptor *
    QLeDBusAdvertiser::m_advDataDBus'.
    """
    #  reads the data member
    #      QtBluetoothPrivate::OrgBluezLEAdvertisement1Adaptor *const
    #      QLeDBusAdvertiser::m_advDataDBus
    address = self.uglySide.call(
        'ritual_get_17QLeDBusAdvertiser13m_advDataDBus',
    )
    return QtBluetoothPrivate.OrgBluezLEAdvertisement1Adaptor._cuteAt(address)

  @m_advManager.GET
  def _getM_advManager(
      self,
  ) -> Optional[QtBluetoothPrivate.OrgBluezLEAdvertisingManager1Interface]:
    """
    Reads Qt's data member
    'QtBluetoothPrivate::OrgBluezLEAdvertisingManager1Interface *
    QLeDBusAdvertiser::m_advManager'.
    """
    #  reads the data member
    #      QtBluetoothPrivate::OrgBluezLEAdvertisingManager1Interface *const
    #      QLeDBusAdvertiser::m_advManager
    address = self.uglySide.call(
        'ritual_get_17QLeDBusAdvertiser12m_advManager',
    )
    return QtBluetoothPrivate.OrgBluezLEAdvertisingManager1Interface._cuteAt(address)

  @m_advertising.GET
  def _getM_advertising(self) -> bool:
    """
    Reads Qt's data member 'bool QLeDBusAdvertiser::m_advertising'.
    """
    #  reads the data member bool QLeDBusAdvertiser::m_advertising
    return self.uglySide.call(
        'ritual_get_17QLeDBusAdvertiser13m_advertising',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QLeDBusAdvertiser::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qledbusadvertiser.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QLeDBusAdvertiser::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK17QLeDBusAdvertiser10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_advData.SET
  def _setM_advData(self, value: QLowEnergyAdvertisingData) -> None:
    """
    Writes Qt's data member 'QLowEnergyAdvertisingData
    QLeDBusAdvertiser::m_advData'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QLowEnergyAdvertisingData
    if not isinstance(value, QLowEnergyAdvertisingData):
      raise TypeException('m_advData', value, QLowEnergyAdvertisingData)
    #  writes the data member QLowEnergyAdvertisingData
    #      QLeDBusAdvertiser::m_advData
    self.uglySide.call(
        'ritual_set_17QLeDBusAdvertiser9m_advData', self._valueOf(value),
    )

  @m_advertising.SET
  def _setM_advertising(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLeDBusAdvertiser::m_advertising'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_advertising', value, bool)
    #  writes the data member bool QLeDBusAdvertiser::m_advertising
    self.uglySide.call(
        'ritual_set_17QLeDBusAdvertiser13m_advertising', value,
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
    Qt's 'QLeDBusAdvertiser::QLeDBusAdvertiser(const
    QLowEnergyAdvertisingParameters &params, const QLowEnergyAdvertisingData
    &advertisingData, const QLowEnergyAdvertisingData &scanResponseData,
    const QString &hostAdapterPath, QObject *parent)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'sanitizeNameForDBus'.
    """
    raise NotImplementedError(
        "'QLeDBusAdvertiser.__init__' has no cute function yet. Qt's "
        "'QLeDBusAdvertiser::QLeDBusAdvertiser(const "
        "QLowEnergyAdvertisingParameters &params, const "
        "QLowEnergyAdvertisingData &advertisingData, const "
        "QLowEnergyAdvertisingData &scanResponseData, const QString "
        "&hostAdapterPath, QObject *parent)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: use of undeclared identifier 'sanitizeNameForDBus'.")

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

  def Release(self) -> None:
    """
    Calls Qt's 'void QLeDBusAdvertiser::Release()'.

    Qt's own words: https://doc.qt.io/qt-6/qledbusadvertiser.html#Release
    """
    #  void QLeDBusAdvertiser::Release()
    self.uglySide.call('ritual_ZN17QLeDBusAdvertiser7ReleaseEv')

  def errorOccurred(self) -> None:
    """
    Calls Qt's 'void QLeDBusAdvertiser::errorOccurred()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qledbusadvertiser.html#errorOccurred
    """
    #  void QLeDBusAdvertiser::errorOccurred()
    self.uglySide.call('ritual_ZN17QLeDBusAdvertiser13errorOccurredEv')

  @staticmethod
  def setAdvertisementDataForDBus(*__, **_) -> Never:
    """
    Qt's 'void QLeDBusAdvertiser::setAdvertisementDataForDBus()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QLeDBusAdvertiser.setAdvertisementDataForDBus' has no cute "
        "function yet. Qt's 'void "
        "QLeDBusAdvertiser::setAdvertisementDataForDBus()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def setAdvertisingParamsForDBus(*__, **_) -> Never:
    """
    Qt's 'void QLeDBusAdvertiser::setAdvertisingParamsForDBus()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QLeDBusAdvertiser.setAdvertisingParamsForDBus' has no cute "
        "function yet. Qt's 'void "
        "QLeDBusAdvertiser::setAdvertisingParamsForDBus()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def setDataForDBus(*__, **_) -> Never:
    """
    Qt's 'void QLeDBusAdvertiser::setDataForDBus()': leans on
    'QLeDBusAdvertiser::setAdvertisementDataForDBus()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QLeDBusAdvertiser.setDataForDBus' has no cute function yet. Qt's "
        "'void QLeDBusAdvertiser::setDataForDBus()': leans on "
        "'QLeDBusAdvertiser::setAdvertisementDataForDBus()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def startAdvertising(*__, **_) -> Never:
    """
    Qt's 'void QLeDBusAdvertiser::startAdvertising()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QLeDBusAdvertiser.startAdvertising' has no cute function yet. "
        "Qt's 'void QLeDBusAdvertiser::startAdvertising()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def stopAdvertising(*__, **_) -> Never:
    """
    Qt's 'void QLeDBusAdvertiser::stopAdvertising()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QLeDBusAdvertiser.stopAdvertising' has no cute function yet. Qt's "
        "'void QLeDBusAdvertiser::stopAdvertising()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'QT_BT_BLUEZ'.")
