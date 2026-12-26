"""
TestKeysAndCertificates makes keys and certificates by QtOpcUa and reads them
with Qt's own QSslCertificate, puts filters together, and writes numbers into
the bytes OPC UA sends. By hand: a key is another one each time.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
from typing import Any, List
from unittest import SkipTest

from cutienator.QtCore import QByteArray, QCoreApplication, QVariant
from cutienator.occult import Rituals

from tests.kept_test import KeptTest

if 'QtOpcUa' not in Rituals.getInstalledParts():
  raise SkipTest('QtOpcUa is not installed here')

from cutienator.QtNetwork import QSsl, QSslCertificate, QSslSocket
from cutienator.QtOpcUa import QOpcUa, QOpcUaContentFilterElement
from cutienator.QtOpcUa import QOpcUaKeyPair, QOpcUaLiteralOperand
from cutienator.QtOpcUa import QOpcUaMonitoringParameters
from cutienator.QtOpcUa import QOpcUaSimpleAttributeOperand
from cutienator.QtOpcUa import QOpcUaX509CertificateSigningRequest
from cutienator.QtOpcUa import QOpcUaX509DistinguishedName
from cutienator.QtOpcUa import QOpcUaX509ExtensionBasicConstraints
from cutienator.QtOpcUa import QOpcUaX509ExtensionExtendedKeyUsage
from cutienator.QtOpcUa import QOpcUaX509ExtensionKeyUsage
from cutienator.QtOpcUa import QOpcUaX509ExtensionSubjectAlternativeName


class TestKeysAndCertificates(KeptTest):
  """What QtOpcUa has beside its client."""

  @classmethod
  def setUpClass(cls) -> None:
    """A key pair is an object that tells of itself."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])
    cls.key = QOpcUaKeyPair()
    cls.key.generateRsaKey(QOpcUaKeyPair.RsaKeyStrength.Bits2048)

  def subject(self) -> Any:
    """Who it is for."""
    names, one = QOpcUaX509DistinguishedName.Type, (
        QOpcUaX509DistinguishedName())
    one.setEntry(names.CommonName, 'hay')
    one.setEntry(names.OrganizationName, 'needle')
    one.setEntry(names.CountryName, 'DK')
    self.assertEqual(one.entry(names.CommonName), 'hay')
    return one

  def request(self) -> Any:
    """A request with every kind of extension."""
    one = QOpcUaX509CertificateSigningRequest()
    one.setSubject(self.subject())
    names = QOpcUaX509ExtensionSubjectAlternativeName()
    kinds = QOpcUaX509ExtensionSubjectAlternativeName.Type
    names.addEntry(kinds.DNS, 'hay.example')
    names.addEntry(kinds.URI, 'urn:hay')
    self.assertEqual([*names.entries()], [
        (kinds.DNS, 'hay.example'), (kinds.URI, 'urn:hay')])
    root = QOpcUaX509ExtensionBasicConstraints()
    root.setCa(False)
    root.setCritical(True)
    use = QOpcUaX509ExtensionKeyUsage()
    use.setCritical(True)
    use.setKeyUsage(
        QOpcUaX509ExtensionKeyUsage.KeyUsage.DigitalSignature)
    use.setKeyUsage(
        QOpcUaX509ExtensionKeyUsage.KeyUsage.CertificateSigning)
    more = QOpcUaX509ExtensionExtendedKeyUsage()
    more.setKeyUsage(
        QOpcUaX509ExtensionExtendedKeyUsage.KeyUsage
        .TlsWebServerAuthentication)
    self.parts = [names, root, use, more]
    for each in self.parts:
      one.addExtension(each)
    return one

  def test_key(self) -> None:
    """A pair of keys, written and read again, with a word before it."""
    one = self.key
    self.assertTrue(one.hasPrivateKey())
    self.assertEqual(one.type(), QOpcUaKeyPair.KeyType.Rsa)
    public = bytes(one.publicKeyToByteArray())
    self.assertTrue(public.startswith(b'-----BEGIN PUBLIC KEY-----'))
    ciphers = QOpcUaKeyPair.Cipher
    plain = one.privateKeyToByteArray(ciphers.Unencrypted, '')
    closed = one.privateKeyToByteArray(ciphers.Aes128Cbc, 'word')
    self.assertIn(b'ENCRYPTED', bytes(closed))
    self.assertNotIn(b'ENCRYPTED', bytes(plain))
    other = QOpcUaKeyPair()
    self.assertEqual(other.type(), QOpcUaKeyPair.KeyType.Empty)
    self.assertTrue(other.loadFromPemData(plain))
    self.assertEqual(bytes(other.publicKeyToByteArray()), public)
    asked = []  # type: List[Any]

    def tell(text: Any, length: int, isWriting: bool) -> None:
      """Puts the word into the text Qt lends."""
      asked.append((str(text), length > 0, isWriting))
      text.append('word')

    third = QOpcUaKeyPair()
    third.passphraseNeeded.connect(tell)
    self.assertTrue(third.loadFromPemData(closed))
    self.assertEqual(asked, [('', True, False)])
    self.assertEqual(bytes(third.publicKeyToByteArray()), public)
    self.assertFalse(QOpcUaKeyPair().loadFromPemData(QByteArray(b'x')))

  def test_certificate(self) -> None:
    """One signed by itself, read by Qt's own class; and a request."""
    one = self.request()
    data = one.createRequest(self.key)
    self.assertTrue(bytes(data).startswith(
        b'-----BEGIN CERTIFICATE REQUEST-----'))
    data = one.createSelfSignedCertificate(self.key, 30)
    self.assertTrue(
        bytes(data).startswith(b'-----BEGIN CERTIFICATE-----'))
    if not QSslSocket.supportsSsl():
      self.skipTest('Qt has nothing to read a certificate with here')
    read, = QSslCertificate.fromData(data, QSsl.EncodingFormat.Pem)
    info = QSslCertificate.SubjectInfo
    self.assertEqual(
        ([*read.subjectInfo(info.CommonName)],
         [*read.subjectInfo(info.Organization)],
         [*read.issuerInfo(info.CountryName)]),
        (['hay'], ['needle'], ['DK']))
    self.assertTrue(read.isSelfSigned())
    self.assertEqual(
        read.effectiveDate().daysTo(read.expiryDate()), 30)
    self.assertIn('hay.example', [
        name for each in read.subjectAlternativeNames().values()
        for name in (each if isinstance(each, (list, tuple)) else [each])])
    names = {each.name(): each.isCritical() for each in read.extensions()}
    self.assertIs(names['basicConstraints'], True)
    one.setEncoding(QOpcUaX509CertificateSigningRequest.Encoding.DER)
    self.assertEqual(bytes(one.createRequest(self.key))[:1], b'\x30')

  def test_what_a_request_refuses(self) -> None:
    """No copy, which C++ would remove twice, no extension that is none,
    and none that is in a request already (the ledger's P369)."""
    one = self.request()
    for copied in (lambda: QOpcUaX509CertificateSigningRequest(one),
                   lambda: copy.copy(one), lambda: copy.deepcopy(one),
                   lambda: one.addExtension(None)):
      with self.assertRaises(TypeError):
        copied()
    with self.assertRaises(ValueError):
      one.addExtension(self.parts[0])
    #  What it has lives as long as either is held.
    kept = self.parts[1]
    del one, self.parts
    self.assertTrue(kept.critical())
    self.assertFalse(kept.ca())

  def test_filter(self) -> None:
    """A filter of events, put together with '<<'."""
    kinds = QOpcUaContentFilterElement.FilterOperator
    operand = QOpcUaSimpleAttributeOperand('Severity')
    self.assertEqual(operand.typeId(), 'ns=0;i=2041')
    self.assertTrue(operand == QOpcUaSimpleAttributeOperand('Severity', 0))
    browseName = QOpcUa.NodeAttribute.BrowseName
    self.assertEqual(
        QOpcUaSimpleAttributeOperand(browseName).attributeId(), browseName)
    limit = QOpcUaLiteralOperand(QVariant(500), QOpcUa.Types.UInt16)
    element = QOpcUaContentFilterElement()
    element << kinds.GreaterThanOrEqual << operand << limit
    self.assertEqual(element.filterOperator(), kinds.GreaterThanOrEqual)
    first, second = element.filterOperands()
    self.assertEqual(
        [each.name() for each in first.value().browsePath()], ['Severity'])
    self.assertEqual(second.value().value().value(), 500)
    whole = QOpcUaMonitoringParameters.EventFilter()
    message = QOpcUaSimpleAttributeOperand('Message')
    whole << message << operand << element
    self.assertEqual(len(whole.selectClauses()), 2)
    self.assertEqual(len(whole.whereClause()), 1)
    about = QOpcUaMonitoringParameters(100.)
    about.setFilter(whole)
    self.assertTrue(about.filter().value() == whole)
