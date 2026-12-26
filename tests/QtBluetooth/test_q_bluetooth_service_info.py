"""
TestQBluetoothServiceInfo asks each function of QBluetoothServiceInfo what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtBluetooth import QBluetoothAddress, QBluetoothDeviceInfo
from cutienator.QtBluetooth import QBluetoothServiceInfo, QBluetoothUuid
from cutienator.QtCore import QList, QUuid, QVariant

from tests.charon_test import CharonTest


class TestQBluetoothServiceInfo(CharonTest):
  """The functions of QBluetoothServiceInfo."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBluetoothServiceInfo()
    self.other = QBluetoothServiceInfo()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QBluetoothServiceInfo::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_is_complete(self) -> None:
    """What 'isComplete' answers."""
    one, other = self.one, self.other
    #  bool QBluetoothServiceInfo::isComplete() const
    self.assertAnswer(one.isComplete(), False)
    self.assertAnswer(other.isComplete(), False)

  def test_device(self) -> None:
    """What 'device' answers."""
    one, other = self.one, self.other
    #  QBluetoothDeviceInfo QBluetoothServiceInfo::device() const
    given = one.device()
    self.assertIs(type(given), QBluetoothDeviceInfo)
    given = other.device()
    self.assertIs(type(given), QBluetoothDeviceInfo)

  def test_attribute(self) -> None:
    """What 'attribute' answers."""
    one, other = self.one, self.other
    #  QVariant QBluetoothServiceInfo::attribute(quint16 attributeId) const
    self.assertAnswer(one.attribute(2), QVariant())
    self.assertAnswer(other.attribute(3), QVariant())

  def test_attributes(self) -> None:
    """What 'attributes' answers."""
    one, other = self.one, self.other
    #  QList<quint16> QBluetoothServiceInfo::attributes() const
    self.assertAnswer(one.attributes(), QList['quint16']([]))
    self.assertAnswer(other.attributes(), QList['quint16']([]))

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QBluetoothServiceInfo::contains(quint16 attributeId) const
    self.assertAnswer(one.contains(2), False)
    self.assertAnswer(other.contains(3), False)
    self.assertAnswer(one.contains(5), False)
    self.assertAnswer(other.contains(7), False)

  def test_service_name(self) -> None:
    """What 'serviceName' answers."""
    one, other = self.one, self.other
    #  QString QBluetoothServiceInfo::serviceName() const
    self.assertAnswer(one.serviceName(), '')
    self.assertAnswer(other.serviceName(), '')

  def test_service_description(self) -> None:
    """What 'serviceDescription' answers."""
    one, other = self.one, self.other
    #  QString QBluetoothServiceInfo::serviceDescription() const
    self.assertAnswer(one.serviceDescription(), '')
    self.assertAnswer(other.serviceDescription(), '')

  def test_service_provider(self) -> None:
    """What 'serviceProvider' answers."""
    one, other = self.one, self.other
    #  QString QBluetoothServiceInfo::serviceProvider() const
    self.assertAnswer(one.serviceProvider(), '')
    self.assertAnswer(other.serviceProvider(), '')

  def test_socket_protocol(self) -> None:
    """What 'socketProtocol' answers."""
    one, other = self.one, self.other
    #  QBluetoothServiceInfo::Protocol
    #      QBluetoothServiceInfo::socketProtocol() const
    self.assertAnswer(
        one.socketProtocol(), QBluetoothServiceInfo.Protocol.UnknownProtocol)
    self.assertAnswer(
        other.socketProtocol(),
        QBluetoothServiceInfo.Protocol.UnknownProtocol)

  def test_protocol_service_multiplexer(self) -> None:
    """What 'protocolServiceMultiplexer' answers."""
    one, other = self.one, self.other
    #  int QBluetoothServiceInfo::protocolServiceMultiplexer() const
    self.assertAnswer(one.protocolServiceMultiplexer(), -1)
    self.assertAnswer(other.protocolServiceMultiplexer(), -1)

  def test_server_channel(self) -> None:
    """What 'serverChannel' answers."""
    one, other = self.one, self.other
    #  int QBluetoothServiceInfo::serverChannel() const
    self.assertAnswer(one.serverChannel(), -1)
    self.assertAnswer(other.serverChannel(), -1)

  def test_service_availability(self) -> None:
    """What 'serviceAvailability' answers."""
    one, other = self.one, self.other
    #  quint8 QBluetoothServiceInfo::serviceAvailability() const
    self.assertAnswer(one.serviceAvailability(), 0)
    self.assertAnswer(other.serviceAvailability(), 0)

  def test_service_uuid(self) -> None:
    """What 'serviceUuid' answers."""
    one, other = self.one, self.other
    #  QBluetoothUuid QBluetoothServiceInfo::serviceUuid() const
    self.assertAnswer(one.serviceUuid(), QBluetoothUuid())
    self.assertAnswer(other.serviceUuid(), QBluetoothUuid())

  def test_service_class_uuids(self) -> None:
    """What 'serviceClassUuids' answers."""
    one, other = self.one, self.other
    #  QList<QBluetoothUuid> QBluetoothServiceInfo::serviceClassUuids() const
    self.assertAnswer(one.serviceClassUuids(), QList[QBluetoothUuid]([]))
    self.assertAnswer(other.serviceClassUuids(), QList[QBluetoothUuid]([]))

  def test_is_registered(self) -> None:
    """What 'isRegistered' answers."""
    one, other = self.one, self.other
    #  bool QBluetoothServiceInfo::isRegistered() const
    self.assertAnswer(one.isRegistered(), False)
    self.assertAnswer(other.isRegistered(), False)

  def test_set_device(self) -> None:
    """What 'setDevice' answers."""
    one, other = self.one, self.other
    #  void QBluetoothServiceInfo::setDevice(const QBluetoothDeviceInfo
    #      &info)
    one.setDevice(QBluetoothDeviceInfo())
    other.setDevice(QBluetoothDeviceInfo())

  def test_set_attribute(self) -> None:
    """What 'setAttribute' answers."""
    one, other = self.one, self.other
    #  void QBluetoothServiceInfo::setAttribute(quint16 attributeId, const
    #      QVariant &value)
    one.setAttribute(2, QVariant(5))
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(one.attributes(), QList['quint16']([2]))
    other.setAttribute(3, QVariant('12'))
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.attributes(), QList['quint16']([3]))
    #  void QBluetoothServiceInfo::setAttribute(quint16 attributeId, const
    #      QBluetoothUuid &value)
    one.setAttribute(2, QBluetoothUuid(QBluetoothUuid.ProtocolUuid.Sdp))
    other.setAttribute(3, QBluetoothUuid())

  def test_set_service_name(self) -> None:
    """What 'setServiceName' answers."""
    one, other = self.one, self.other
    #  void QBluetoothServiceInfo::setServiceName(const QString &name)
    one.setServiceName('Hello World')
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(one.attributes(), QList['quint16']([256]))
    self.assertAnswer(one.serviceName(), 'Hello World')
    other.setServiceName('abcdefgh')
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.attributes(), QList['quint16']([256]))
    self.assertAnswer(other.serviceName(), 'abcdefgh')

  def test_set_service_description(self) -> None:
    """What 'setServiceDescription' answers."""
    one, other = self.one, self.other
    #  void QBluetoothServiceInfo::setServiceDescription(const QString
    #      &description)
    one.setServiceDescription('Hello World')
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(one.attributes(), QList['quint16']([257]))
    self.assertAnswer(one.serviceDescription(), 'Hello World')
    other.setServiceDescription('abcdefgh')
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.attributes(), QList['quint16']([257]))
    self.assertAnswer(other.serviceDescription(), 'abcdefgh')

  def test_set_service_provider(self) -> None:
    """What 'setServiceProvider' answers."""
    one, other = self.one, self.other
    #  void QBluetoothServiceInfo::setServiceProvider(const QString
    #      &provider)
    one.setServiceProvider('Hello World')
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(one.attributes(), QList['quint16']([258]))
    self.assertAnswer(one.serviceProvider(), 'Hello World')
    other.setServiceProvider('abcdefgh')
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.attributes(), QList['quint16']([258]))
    self.assertAnswer(other.serviceProvider(), 'abcdefgh')

  def test_set_service_availability(self) -> None:
    """What 'setServiceAvailability' answers."""
    one, other = self.one, self.other
    #  void QBluetoothServiceInfo::setServiceAvailability(quint8
    #      availability)
    one.setServiceAvailability(2)
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(one.attributes(), QList['quint16']([8]))
    self.assertAnswer(one.serviceAvailability(), 2)
    other.setServiceAvailability(3)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.attributes(), QList['quint16']([8]))
    self.assertAnswer(other.serviceAvailability(), 3)

  def test_set_service_uuid(self) -> None:
    """What 'setServiceUuid' answers."""
    one, other = self.one, self.other
    #  void QBluetoothServiceInfo::setServiceUuid(const QBluetoothUuid &uuid)
    one.setServiceUuid(QBluetoothUuid(QBluetoothUuid.ProtocolUuid.Sdp))
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(one.attributes(), QList['quint16']([3]))
    self.assertAnswer(
        one.serviceUuid(),
        QBluetoothUuid(QUuid('{00000001-0000-1000-8000-00805f9b34fb}')))
    other.setServiceUuid(QBluetoothUuid())
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.attributes(), QList['quint16']([3]))

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug d, const QBluetoothServiceInfo &i)
    self.assertAnswer(self.debugged(one), '\n ')
    self.assertAnswer(self.debugged(other), '\n ')

  def test_made(self) -> None:
    """What a new QBluetoothServiceInfo answers."""
    one, other = self.one, self.other
    #  QBluetoothServiceInfo::QBluetoothServiceInfo()
    made = QBluetoothServiceInfo()
    #  QBluetoothServiceInfo::QBluetoothServiceInfo(const
    #      QBluetoothServiceInfo &other)
    made = QBluetoothServiceInfo(other)
    made = QBluetoothServiceInfo(one)

  def test_remove_attribute(self) -> None:
    """What 'removeAttribute' answers."""
    one, other = self.one, self.other
    #  void QBluetoothServiceInfo::removeAttribute(quint16 attributeId)
    one.removeAttribute(2)
    other.removeAttribute(3)

  def test_register_service(self) -> None:
    """What 'registerService' answers."""
    one, other = self.one, self.other
    #  bool QBluetoothServiceInfo::registerService(const QBluetoothAddress
    #      &localAdapter)
    self.assertAnswer(one.registerService(QBluetoothAddress(2)), False)
    self.assertAnswer(other.registerService(QBluetoothAddress()), False)
    self.assertAnswer(one.registerService(QBluetoothAddress(2)), False)
    self.assertAnswer(other.registerService(QBluetoothAddress()), False)
    self.assertAnswer(one.registerService(), False)
