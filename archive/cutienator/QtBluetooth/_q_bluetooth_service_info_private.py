"""
QBluetoothServiceInfoPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/qbluetoothserviceinfo_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QBluetoothServiceInfoPrivate to be private: it declares the class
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
from . import QBluetoothServiceInfo, QBluetoothUuid

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBluetoothServiceInfoPrivate(QObject):
  """
  The cute side of Qt's QBluetoothServiceInfoPrivate: a plain Python object
  standing in front of one C++ QBluetoothServiceInfoPrivate.

  It is built on the cute 'QObject', as Qt's QBluetoothServiceInfoPrivate is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QBluetoothServiceInfoPrivate that has a ritual and
  that Python can call so far, 3 names in all: 'metaObject',
  'protocolDescriptor', 'serverChannel'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QBluetoothServiceInfoPrivate that Python can read are
  attributes, 7 in all: 'deviceInfo', 'attributes', 'service',
  'serviceRecord', 'currentLocalAdapter', 'profilePath', 'registered'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QBluetoothServiceInfoPrivate::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QBluetoothServiceInfoPrivate::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  8 of the 13 functions Qt declares: 5 cannot be called and cannot be called
  through the meta-object and cannot be copied; 2 not a gap; 1 leans on
  'QBluetoothServiceInfoPrivate.

  What to expect
  --------------

  - The C++ QBluetoothServiceInfoPrivate is created at the first use, not by
    'QBluetoothServiceInfoPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QBluetoothServiceInfoPrivate.
  - Qt tells when it has removed the C++ QBluetoothServiceInfoPrivate. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QBluetoothServiceInfoPrivate that has no cute function
    yet, '__init__', 'isRegistered', 'registerService', 'unregisterService',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBluetoothServiceInfoPrivate'

  #  A C++ QBluetoothServiceInfoPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QBluetoothServiceInfoPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBluetoothServiceInfoPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  deviceInfo = Field()
  attributes = Field()
  service = Field()
  serviceRecord = Field()
  currentLocalAdapter = Field()
  profilePath = Field()
  registered = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @deviceInfo.GET
  def _getDeviceInfo(self) -> QBluetoothDeviceInfo:
    """
    Reads Qt's data member 'QBluetoothDeviceInfo
    QBluetoothServiceInfoPrivate::deviceInfo' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QBluetoothServiceInfoPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QBluetoothDeviceInfo
    #      QBluetoothServiceInfoPrivate::deviceInfo
    address = self.uglySide.call(
        'ritual_get_28QBluetoothServiceInfoPrivate10deviceInfo',
    )
    from . import QBluetoothDeviceInfo
    return QBluetoothDeviceInfo._cuteInside(address, self)

  @attributes.GET
  def _getAttributes(self) -> QMap['quint16', QVariant]:
    """
    Reads Qt's data member 'QMap<quint16, QVariant>
    QBluetoothServiceInfoPrivate::attributes' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QBluetoothServiceInfoPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMap<quint16, QVariant>
    #      QBluetoothServiceInfoPrivate::attributes
    address = self.uglySide.call(
        'ritual_get_28QBluetoothServiceInfoPrivate10attributes',
    )
    from ..QtCore import QVariant
    return QMap['quint16', QVariant]._cuteInside(address, self)

  @service.GET
  def _getService(
      self,
  ) -> Optional[QtBluetoothPrivate.OrgBluezProfileManager1Interface]:
    """
    Reads Qt's data member
    'QtBluetoothPrivate::OrgBluezProfileManager1Interface *
    QBluetoothServiceInfoPrivate::service'.
    """
    #  reads the data member
    #      QtBluetoothPrivate::OrgBluezProfileManager1Interface *
    #      QBluetoothServiceInfoPrivate::service
    address = self.uglySide.call(
        'ritual_get_28QBluetoothServiceInfoPrivate7service',
    )
    return QtBluetoothPrivate.OrgBluezProfileManager1Interface._cuteAt(address)

  @serviceRecord.GET
  def _getServiceRecord(self) -> int:
    """
    Reads Qt's data member 'quint32
    QBluetoothServiceInfoPrivate::serviceRecord'.
    """
    #  reads the data member quint32
    #      QBluetoothServiceInfoPrivate::serviceRecord
    return self.uglySide.call(
        'ritual_get_28QBluetoothServiceInfoPrivate13serviceRecord',
    )

  @currentLocalAdapter.GET
  def _getCurrentLocalAdapter(self) -> QBluetoothAddress:
    """
    Reads Qt's data member 'QBluetoothAddress
    QBluetoothServiceInfoPrivate::currentLocalAdapter' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QBluetoothServiceInfoPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QBluetoothAddress
    #      QBluetoothServiceInfoPrivate::currentLocalAdapter
    address = self.uglySide.call(
        'ritual_get_28QBluetoothServiceInfoPrivate19currentLocalAdapter',
    )
    from . import QBluetoothAddress
    return QBluetoothAddress._cuteInside(address, self)

  @profilePath.GET
  def _getProfilePath(self) -> str:
    """
    Reads Qt's data member 'QString
    QBluetoothServiceInfoPrivate::profilePath'.
    """
    #  reads the data member QString
    #      QBluetoothServiceInfoPrivate::profilePath
    return self.uglySide.call(
        'ritual_get_28QBluetoothServiceInfoPrivate11profilePath',
    )

  @registered.GET
  def _getRegistered(self) -> bool:
    """
    Reads Qt's data member 'bool QBluetoothServiceInfoPrivate::registered'.
    """
    #  reads the data member bool QBluetoothServiceInfoPrivate::registered
    return self.uglySide.call(
        'ritual_get_28QBluetoothServiceInfoPrivate10registered',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QBluetoothServiceInfoPrivate::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothserviceinfoprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QBluetoothServiceInfoPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK28QBluetoothServiceInfoPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QBluetoothUuid.ProtocolUuid)
  def protocolDescriptor(
      self,
      protocol: QBluetoothUuid.ProtocolUuid,
  ) -> QBluetoothServiceInfo.Sequence:
    """
    Calls Qt's 'QBluetoothServiceInfo::Sequence
    QBluetoothServiceInfoPrivate::protocolDescriptor(QBluetoothUuid::
    ProtocolUuid protocol) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothserviceinfoprivate.html

    Parameters
    ----------

    protocol : QBluetoothUuid.ProtocolUuid
      Passed on as its number.

    Returns
    -------

    QBluetoothServiceInfo.Sequence
      A new cute QBluetoothServiceInfo::Sequence around the copy Qt gave
      back. Python owns it.
    """
    #  QBluetoothServiceInfo::Sequence
    #      QBluetoothServiceInfoPrivate::protocolDescriptor(QBluetoothUuid::
    #      ProtocolUuid protocol) const
    address = self.uglySide.call(
        'ritual_ZNK28QBluetoothServiceInfoPrivate18protocolDescriptorEN14QB'
        'luetoothUuid12ProtocolUuidE',
        protocol.value,
    )
    return QBluetoothServiceInfo.Sequence._cuteOwning(address)

  def serverChannel(self) -> int:
    """
    Calls Qt's 'int QBluetoothServiceInfoPrivate::serverChannel() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothserviceinfoprivate.html#serverChannel
    """
    #  int QBluetoothServiceInfoPrivate::serverChannel() const
    return self.uglySide.call(
        'ritual_ZNK28QBluetoothServiceInfoPrivate13serverChannelEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @deviceInfo.SET
  def _setDeviceInfo(self, value: QBluetoothDeviceInfo) -> None:
    """
    Writes Qt's data member 'QBluetoothDeviceInfo
    QBluetoothServiceInfoPrivate::deviceInfo'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QBluetoothDeviceInfo
    if not isinstance(value, QBluetoothDeviceInfo):
      raise TypeException('deviceInfo', value, QBluetoothDeviceInfo)
    #  writes the data member QBluetoothDeviceInfo
    #      QBluetoothServiceInfoPrivate::deviceInfo
    self.uglySide.call(
        'ritual_set_28QBluetoothServiceInfoPrivate10deviceInfo',
        self._valueOf(value),
    )

  @attributes.SET
  def _setAttributes(self, value: QMap['quint16', QVariant]) -> None:
    """
    Writes Qt's data member 'QMap<quint16, QVariant>
    QBluetoothServiceInfoPrivate::attributes'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QMap['quint16', QVariant](value)
    if not isinstance(value, QMap['quint16', QVariant]):
      raise TypeException('attributes', value, QMap['quint16', QVariant])
    #  writes the data member QMap<quint16, QVariant>
    #      QBluetoothServiceInfoPrivate::attributes
    self.uglySide.call(
        'ritual_set_28QBluetoothServiceInfoPrivate10attributes',
        self._valueOf(value),
    )

  @service.SET
  def _setService(
      self,
      value: QtBluetoothPrivate.OrgBluezProfileManager1Interface,
  ) -> None:
    """
    Writes Qt's data member
    'QtBluetoothPrivate::OrgBluezProfileManager1Interface *
    QBluetoothServiceInfoPrivate::service'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtBluetoothPrivate.OrgBluezProfileManager1Interface, NoneType)):
      raise TypeException(
          'service', value, QtBluetoothPrivate.OrgBluezProfileManager1Interface, NoneType)
    #  writes the data member
    #      QtBluetoothPrivate::OrgBluezProfileManager1Interface *
    #      QBluetoothServiceInfoPrivate::service
    self.uglySide.call(
        'ritual_set_28QBluetoothServiceInfoPrivate7service',
        self._addressOf(value),
    )

  @serviceRecord.SET
  def _setServiceRecord(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QBluetoothServiceInfoPrivate::serviceRecord'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('serviceRecord', value, int)
    #  writes the data member quint32
    #      QBluetoothServiceInfoPrivate::serviceRecord
    self.uglySide.call(
        'ritual_set_28QBluetoothServiceInfoPrivate13serviceRecord', value,
    )

  @currentLocalAdapter.SET
  def _setCurrentLocalAdapter(self, value: QBluetoothAddress) -> None:
    """
    Writes Qt's data member 'QBluetoothAddress
    QBluetoothServiceInfoPrivate::currentLocalAdapter'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QBluetoothAddress
    if not isinstance(value, QBluetoothAddress):
      raise TypeException('currentLocalAdapter', value, QBluetoothAddress)
    #  writes the data member QBluetoothAddress
    #      QBluetoothServiceInfoPrivate::currentLocalAdapter
    self.uglySide.call(
        'ritual_set_28QBluetoothServiceInfoPrivate19currentLocalAdapter',
        self._valueOf(value),
    )

  @profilePath.SET
  def _setProfilePath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QBluetoothServiceInfoPrivate::profilePath'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('profilePath', value, str)
    #  writes the data member QString
    #      QBluetoothServiceInfoPrivate::profilePath
    self.uglySide.call(
        'ritual_set_28QBluetoothServiceInfoPrivate11profilePath', value,
    )

  @registered.SET
  def _setRegistered(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QBluetoothServiceInfoPrivate::registered'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('registered', value, bool)
    #  writes the data member bool QBluetoothServiceInfoPrivate::registered
    self.uglySide.call(
        'ritual_set_28QBluetoothServiceInfoPrivate10registered', value,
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
    Qt's 'QBluetoothServiceInfoPrivate::QBluetoothServiceInfoPrivate()':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QBluetoothServiceInfoPrivate.__init__' has no cute function yet. "
        "Qt's "
        "'QBluetoothServiceInfoPrivate::QBluetoothServiceInfoPrivate()': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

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
  def isRegistered(*__, **_) -> Never:
    """
    Qt's 'bool QBluetoothServiceInfoPrivate::isRegistered() const': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QBluetoothServiceInfoPrivate.isRegistered' has no cute function "
        "yet. Qt's 'bool QBluetoothServiceInfoPrivate::isRegistered() "
        "const': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def registerService(*__, **_) -> Never:
    """
    Qt's 'bool QBluetoothServiceInfoPrivate::registerService(const
    QBluetoothAddress &localAdapter)': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QBluetoothServiceInfoPrivate.registerService' has no cute "
        "function yet. Qt's 'bool "
        "QBluetoothServiceInfoPrivate::registerService(const "
        "QBluetoothAddress &localAdapter)': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def unregisterService(*__, **_) -> Never:
    """
    Qt's 'bool QBluetoothServiceInfoPrivate::unregisterService()': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QBluetoothServiceInfoPrivate.unregisterService' has no cute "
        "function yet. Qt's 'bool "
        "QBluetoothServiceInfoPrivate::unregisterService()': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")
