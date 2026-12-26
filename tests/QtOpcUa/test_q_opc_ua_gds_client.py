"""
TestQOpcUaGdsClient asks each function of QOpcUaGdsClient what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QStringList
from cutienator.QtOpcUa import QOpcUaApplicationIdentity
from cutienator.QtOpcUa import QOpcUaApplicationRecordDataType
from cutienator.QtOpcUa import QOpcUaEndpointDescription, QOpcUaGdsClient
from cutienator.QtOpcUa import QOpcUaPkiConfiguration
from cutienator.QtOpcUa import QOpcUaX509DistinguishedName

from tests.charon_test import CharonTest


class TestQOpcUaGdsClient(CharonTest):
  """The functions of QOpcUaGdsClient."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaGdsClient()
    self.other = QOpcUaGdsClient()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QOpcUaGdsClient::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QOpcUaGdsClient.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QOpcUaGdsClient.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QOpcUaGdsClient.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QOpcUaGdsClient.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QOpcUaGdsClient::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_backend(self) -> None:
    """What 'backend' answers."""
    one, other = self.one, self.other
    #  const QString &QOpcUaGdsClient::backend() const
    self.assertAnswer(one.backend(), '')
    self.assertAnswer(other.backend(), '')

  def test_endpoint(self) -> None:
    """What 'endpoint' answers."""
    one, other = self.one, self.other
    #  const QOpcUaEndpointDescription &QOpcUaGdsClient::endpoint() const
    given = one.endpoint()
    self.assertIs(type(given), QOpcUaEndpointDescription)
    given = other.endpoint()
    self.assertIs(type(given), QOpcUaEndpointDescription)

  def test_pki_configuration(self) -> None:
    """What 'pkiConfiguration' answers."""
    one, other = self.one, self.other
    #  const QOpcUaPkiConfiguration &QOpcUaGdsClient::pkiConfiguration()
    #      const
    given = one.pkiConfiguration()
    self.assertIs(type(given), QOpcUaPkiConfiguration)
    given = other.pkiConfiguration()
    self.assertIs(type(given), QOpcUaPkiConfiguration)

  def test_application_identity(self) -> None:
    """What 'applicationIdentity' answers."""
    one, other = self.one, self.other
    #  const QOpcUaApplicationIdentity
    #      &QOpcUaGdsClient::applicationIdentity() const
    given = one.applicationIdentity()
    self.assertIs(type(given), QOpcUaApplicationIdentity)
    given = other.applicationIdentity()
    self.assertIs(type(given), QOpcUaApplicationIdentity)

  def test_application_record(self) -> None:
    """What 'applicationRecord' answers."""
    one, other = self.one, self.other
    #  const QOpcUaApplicationRecordDataType
    #      &QOpcUaGdsClient::applicationRecord() const
    given = one.applicationRecord()
    self.assertIs(type(given), QOpcUaApplicationRecordDataType)
    given = other.applicationRecord()
    self.assertIs(type(given), QOpcUaApplicationRecordDataType)

  def test_application_id(self) -> None:
    """What 'applicationId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaGdsClient::applicationId() const
    self.assertAnswer(one.applicationId(), 'ns=0;i=0')
    self.assertAnswer(other.applicationId(), 'ns=0;i=0')

  def test_distinguished_name_certificate_signing_request_preset(
      self) -> None:
    """What 'distinguishedNameCertificateSigningRequestPreset' answers."""
    one, other = self.one, self.other
    #  const QOpcUaX509DistinguishedName
    #      &QOpcUaGdsClient::distinguishedNameCertificateSigningRequestPreset
    #      () const
    given = one.distinguishedNameCertificateSigningRequestPreset()
    self.assertIs(type(given), QOpcUaX509DistinguishedName)
    given = other.distinguishedNameCertificateSigningRequestPreset()
    self.assertIs(type(given), QOpcUaX509DistinguishedName)

  def test_dns_certificate_signing_request_preset(self) -> None:
    """What 'dnsCertificateSigningRequestPreset' answers."""
    one, other = self.one, self.other
    #  const QString &QOpcUaGdsClient::dnsCertificateSigningRequestPreset()
    #      const
    self.assertAnswer(one.dnsCertificateSigningRequestPreset(), '')
    self.assertAnswer(other.dnsCertificateSigningRequestPreset(), '')

  def test_certificate_check_interval(self) -> None:
    """What 'certificateCheckInterval' answers."""
    one, other = self.one, self.other
    #  int QOpcUaGdsClient::certificateCheckInterval() const
    self.assertAnswer(one.certificateCheckInterval(), 3600000)
    self.assertAnswer(other.certificateCheckInterval(), 3600000)

  def test_trust_list_update_interval(self) -> None:
    """What 'trustListUpdateInterval' answers."""
    one, other = self.one, self.other
    #  int QOpcUaGdsClient::trustListUpdateInterval() const
    self.assertAnswer(one.trustListUpdateInterval(), 3600000)
    self.assertAnswer(other.trustListUpdateInterval(), 3600000)

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  Error QOpcUaGdsClient::error() const
    self.assertAnswer(one.error(), QOpcUaGdsClient.Error.NoError)
    self.assertAnswer(other.error(), QOpcUaGdsClient.Error.NoError)

  def test_state(self) -> None:
    """What 'state' answers."""
    one, other = self.one, self.other
    #  State QOpcUaGdsClient::state() const
    self.assertAnswer(one.state(), QOpcUaGdsClient.State.Idle)
    self.assertAnswer(other.state(), QOpcUaGdsClient.State.Idle)

  def test_set_backend(self) -> None:
    """What 'setBackend' answers."""
    one, other = self.one, self.other
    #  void QOpcUaGdsClient::setBackend(const QString &backend)
    one.setBackend('Hello World')
    self.assertAnswer(one.backend(), 'Hello World')
    other.setBackend('abcdefgh')
    self.assertAnswer(other.backend(), 'abcdefgh')

  def test_set_endpoint(self) -> None:
    """What 'setEndpoint' answers."""
    one, other = self.one, self.other
    #  void QOpcUaGdsClient::setEndpoint(const QOpcUaEndpointDescription
    #      &endpoint)
    one.setEndpoint(QOpcUaEndpointDescription())
    other.setEndpoint(QOpcUaEndpointDescription())

  def test_set_pki_configuration(self) -> None:
    """What 'setPkiConfiguration' answers."""
    one, other = self.one, self.other
    #  void QOpcUaGdsClient::setPkiConfiguration(const QOpcUaPkiConfiguration
    #      &pkiConfig)
    one.setPkiConfiguration(QOpcUaPkiConfiguration())
    other.setPkiConfiguration(QOpcUaPkiConfiguration())

  def test_set_application_identity(self) -> None:
    """What 'setApplicationIdentity' answers."""
    one, other = self.one, self.other
    #  void QOpcUaGdsClient::setApplicationIdentity(const
    #      QOpcUaApplicationIdentity &appIdentity)
    one.setApplicationIdentity(QOpcUaApplicationIdentity())
    other.setApplicationIdentity(QOpcUaApplicationIdentity())

  def test_set_application_record(self) -> None:
    """What 'setApplicationRecord' answers."""
    one, other = self.one, self.other
    #  void QOpcUaGdsClient::setApplicationRecord(const
    #      QOpcUaApplicationRecordDataType &appRecord)
    one.setApplicationRecord(QOpcUaApplicationRecordDataType())
    other.setApplicationRecord(QOpcUaApplicationRecordDataType())

  def test_set_certificate_signing_request_presets(self) -> None:
    """What 'setCertificateSigningRequestPresets' answers."""
    one, other = self.one, self.other
    #  void QOpcUaGdsClient::setCertificateSigningRequestPresets(const
    #      QOpcUaX509DistinguishedName &dn, const QString &dns)
    one.setCertificateSigningRequestPresets(
        QOpcUaX509DistinguishedName(), 'Hello World')
    self.assertAnswer(
        one.dnsCertificateSigningRequestPreset(), 'Hello World')
    other.setCertificateSigningRequestPresets(
        QOpcUaX509DistinguishedName(), 'abcdefgh')
    self.assertAnswer(other.dnsCertificateSigningRequestPreset(), 'abcdefgh')

  def test_set_certificate_check_interval(self) -> None:
    """What 'setCertificateCheckInterval' answers."""
    one, other = self.one, self.other
    #  void QOpcUaGdsClient::setCertificateCheckInterval(int interval)
    one.setCertificateCheckInterval(2)
    self.assertAnswer(one.certificateCheckInterval(), 2)
    other.setCertificateCheckInterval(3)
    self.assertAnswer(other.certificateCheckInterval(), 3)

  def test_set_trust_list_update_interval(self) -> None:
    """What 'setTrustListUpdateInterval' answers."""
    one, other = self.one, self.other
    #  void QOpcUaGdsClient::setTrustListUpdateInterval(int interval)
    one.setTrustListUpdateInterval(2)
    self.assertAnswer(one.trustListUpdateInterval(), 2)
    other.setTrustListUpdateInterval(3)
    self.assertAnswer(other.trustListUpdateInterval(), 3)

  def test_made(self) -> None:
    """What a new QOpcUaGdsClient answers."""
    #  QOpcUaGdsClient::QOpcUaGdsClient(QObject *parent)
    parent = QObject()
    made = QOpcUaGdsClient(parent)
    parent2 = QObject()
    made = QOpcUaGdsClient(parent2)
    made = QOpcUaGdsClient()

  def test_start(self) -> None:
    """What 'start' answers."""
    one, other = self.one, self.other
    #  void QOpcUaGdsClient::start()
    one.start()
    self.assertAnswer(one.error(), QOpcUaGdsClient.Error.InvalidBackend)
    self.assertAnswer(one.state(), QOpcUaGdsClient.State.Error)
    other.start()
    self.assertAnswer(other.error(), QOpcUaGdsClient.Error.InvalidBackend)
    self.assertAnswer(other.state(), QOpcUaGdsClient.State.Error)

  def test_unregister_application(self) -> None:
    """What 'unregisterApplication' answers."""
    one, other = self.one, self.other
    #  void QOpcUaGdsClient::unregisterApplication()
    one.unregisterApplication()
    other.unregisterApplication()

  def test_state_changed(self) -> None:
    """What 'stateChanged' answers."""
    one, other = self.one, self.other
    #  void QOpcUaGdsClient::stateChanged(State state)
    self.assertEmits(
        one.stateChanged,
        (QOpcUaGdsClient.State.BackendInstantiated,),
        (QOpcUaGdsClient.State.BackendInstantiated,))
    self.assertEmits(
        other.stateChanged,
        (QOpcUaGdsClient.State.Error,),
        (QOpcUaGdsClient.State.Error,))

  def test_error_changed(self) -> None:
    """What 'errorChanged' answers."""
    one, other = self.one, self.other
    #  void QOpcUaGdsClient::errorChanged(Error error)
    self.assertEmits(
        one.errorChanged,
        (QOpcUaGdsClient.Error.InvalidBackend,),
        (QOpcUaGdsClient.Error.InvalidBackend,))
    self.assertEmits(
        other.errorChanged,
        (QOpcUaGdsClient.Error.FailedToGetCertificate,),
        (QOpcUaGdsClient.Error.FailedToGetCertificate,))

  def test_application_registered(self) -> None:
    """What 'applicationRegistered' answers."""
    one, other = self.one, self.other
    #  void QOpcUaGdsClient::applicationRegistered()
    self.assertEmits(one.applicationRegistered, (), ())
    self.assertEmits(other.applicationRegistered, (), ())

  def test_certificate_groups_received(self) -> None:
    """What 'certificateGroupsReceived' answers."""
    one, other = self.one, self.other
    #  void QOpcUaGdsClient::certificateGroupsReceived(QStringList
    #      certificateGroups)
    self.assertEmits(
        one.certificateGroupsReceived,
        (QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),),
        (QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),))
    self.assertEmits(
        other.certificateGroupsReceived,
        (QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),),
        (QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),))

  def test_certificate_update_required(self) -> None:
    """What 'certificateUpdateRequired' answers."""
    one, other = self.one, self.other
    #  void QOpcUaGdsClient::certificateUpdateRequired()
    self.assertEmits(one.certificateUpdateRequired, (), ())
    self.assertEmits(other.certificateUpdateRequired, (), ())

  def test_certificate_updated(self) -> None:
    """What 'certificateUpdated' answers."""
    one, other = self.one, self.other
    #  void QOpcUaGdsClient::certificateUpdated()
    self.assertEmits(one.certificateUpdated, (), ())
    self.assertEmits(other.certificateUpdated, (), ())

  def test_unregistered(self) -> None:
    """What 'unregistered' answers."""
    one, other = self.one, self.other
    #  void QOpcUaGdsClient::unregistered()
    self.assertEmits(one.unregistered, (), ())
    self.assertEmits(other.unregistered, (), ())

  def test_trust_list_updated(self) -> None:
    """What 'trustListUpdated' answers."""
    one, other = self.one, self.other
    #  void QOpcUaGdsClient::trustListUpdated()
    self.assertEmits(one.trustListUpdated, (), ())
    self.assertEmits(other.trustListUpdated, (), ())
