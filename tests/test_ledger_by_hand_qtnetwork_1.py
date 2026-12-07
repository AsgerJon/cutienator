"""
TestLedgerByHandQtNetwork1 tests the functions of QtNetwork written by
hand on 2026-12-07 in the place of their stubs: the lists of the enums of
the namespace QSsl that QSslSocket.supportedProtocols, implementedClasses
and supportedFeatures give, the map QSslCertificate.subjectAlternativeNames
gives, and the lists of pairs of QNetworkCacheMetaData.rawHeaders,
setRawHeaders and QNetworkReply.rawHeaderPairs. They run against the real
target files. Where a check stands on a ritual written by hand on
2026-12-07, which the target files here do not have yet, it is skipped,
saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import time
from typing import TYPE_CHECKING

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable

#  Qt's own test certificate 'cert-ss-san.pem' (qtbase, tests/auto/network/
#  ssl/qsslcertificate/certificates), whose other names are
#  'email:arne@foobar.org', 'DNS:www.foobar.org', 'email:bjarne@foobar.org'.
SAN_PEM = b"""-----BEGIN CERTIFICATE-----
MIIB9zCCAWCgAwIBAgIJAIyyZjJFdeyIMA0GCSqGSIb3DQEBBQUAMBwxGjAYBgNV
BAMTEUpvaG5ueSBHdWl0YXJDPU5PMB4XDTA3MDQyMDEwMzIzOVoXDTA3MDUyMDEw
MzIzOVowHDEaMBgGA1UEAxMRSm9obm55IEd1aXRhckM9Tk8wgZ8wDQYJKoZIhvcN
AQEBBQADgY0AMIGJAoGBANPgV/8gMg5Gh4vhfcoUTHXTqhcEuCh5VE/h57Ea7uj4
1/bQtUNUvRZO21KtAmLHkFLoNQqeYbFJ4ZP7u/R/WDNk76EQtYNcMmJgSu/QRlxj
bEFFBOPPflQH7nYdneMegszzijRQ25oZhnjbyI0xZgqpNZwipBkC5lPgsrmlOckd
AgMBAAGjQTA/MD0GA1UdEQQ2MDSBD2FybmVAZm9vYmFyLm9yZ4IOd3d3LmZvb2Jh
ci5vcmeBEWJqYXJuZUBmb29iYXIub3JnMA0GCSqGSIb3DQEBBQUAA4GBAFVqCnFr
5EevQiVtAbDlTSbTJ3XWJSzjU0yf+tNYvPEIEqoDVh25YhSNWqRCMYFiUomj55WY
Rf7C4JM/eRlo99xnR4OtJzfLi+q1eKhl53cuwooajRjVOxQsdHpke51L9UzibKGw
0o8D/FNBw+D4GwIC1sdKw2UWAeaMhNzSEWKA
-----END CERTIFICATE-----
"""


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


def _pairsOf(pairs: list) -> list:
  """Gives the pairs of cute QByteArray objects as pairs of bytes."""
  return [(bytes(name), bytes(value)) for name, value in pairs]


class TestLedgerByHandQtNetwork1(BaseTest):
  """The items of group qtnetwork-1 of the ledger, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QNetworkAccessManager wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  #  QSslSocket: lists of the enums of QSsl

  def test_ssl_enum_lists_named(self) -> None:
    """The three lists are classes as soon as QSslSocket is brought in."""
    from cutienator.QtCore import QList
    from cutienator.QtNetwork import QSsl, QSslSocket
    for enum in (QSsl.SslProtocol, QSsl.ImplementedClass,
                 QSsl.SupportedFeature):
      kind = QList[enum]
      self.assertIs(kind.__element_class__, enum)
      self.assertEqual(kind.__element_crossing__, 'enum')
    self.assertIsNotNone(QSslSocket)

  def test_supported_protocols(self) -> None:
    """Each protocol given is one Qt says it supports."""
    from cutienator.QtCore import QList
    from cutienator.QtNetwork import QSsl, QSslSocket
    for backend in ['', *QSslSocket.availableBackends()]:
      found = QSslSocket.supportedProtocols(backend)
      self.assertIsInstance(found, QList[QSsl.SslProtocol])
      for protocol in self._orSkip(lambda: list(found)):
        self.assertIsInstance(protocol, QSsl.SslProtocol)
        self.assertTrue(QSslSocket.isProtocolSupported(protocol, backend))
    left = QSslSocket.supportedProtocols()
    self.assertEqual(list(left), list(QSslSocket.supportedProtocols('')))
    self.assertEqual(len(QSslSocket.supportedProtocols('no backend')), 0)

  def test_implemented_classes(self) -> None:
    """Each class given is one Qt says the backend implements."""
    from cutienator.QtCore import QList
    from cutienator.QtNetwork import QSsl, QSslSocket
    for backend in ['', *QSslSocket.availableBackends()]:
      found = QSslSocket.implementedClasses(backend)
      self.assertIsInstance(found, QList[QSsl.ImplementedClass])
      for implemented in self._orSkip(lambda: list(found)):
        self.assertIsInstance(implemented, QSsl.ImplementedClass)
        self.assertTrue(
            QSslSocket.isClassImplemented(implemented, backend))
    if 'cert-only' in QSslSocket.availableBackends():
      self.assertEqual(list(QSslSocket.implementedClasses('cert-only')),
                       [QSsl.ImplementedClass.Certificate])
    self.assertEqual(len(QSslSocket.implementedClasses('no backend')), 0)

  def test_supported_features(self) -> None:
    """Each feature given is one Qt says the backend has."""
    from cutienator.QtCore import QList
    from cutienator.QtNetwork import QSsl, QSslSocket
    for backend in ['', *QSslSocket.availableBackends()]:
      found = QSslSocket.supportedFeatures(backend)
      self.assertIsInstance(found, QList[QSsl.SupportedFeature])
      for feature in self._orSkip(lambda: list(found)):
        self.assertIsInstance(feature, QSsl.SupportedFeature)
        self.assertTrue(QSslSocket.isFeatureSupported(feature, backend))
    self.assertEqual(len(QSslSocket.supportedFeatures('no backend')), 0)

  def test_ssl_enum_list_made_in_python(self) -> None:
    """A list of an enum of QSsl is made of its members and nothing
    else; a negative member keeps its number."""
    from cutienator.QtCore import QList
    from cutienator.QtNetwork import QSsl, QSslSocket
    self.assertIsNotNone(QSslSocket)
    members = [QSsl.SslProtocol.TlsV1_2, QSsl.SslProtocol.UnknownProtocol]
    made = self._orSkip(lambda: len(QList[QSsl.SslProtocol](members)))
    self.assertEqual(made, 2)
    self.assertEqual(list(QList[QSsl.SslProtocol](members)), members)
    features = QList[QSsl.SupportedFeature]([QSsl.SupportedFeature.Psk])
    self.assertEqual(features[0], QSsl.SupportedFeature.Psk)
    classes = QList[QSsl.ImplementedClass]([QSsl.ImplementedClass.Dtls])
    self.assertEqual(classes[0], QSsl.ImplementedClass.Dtls)
    with self.assertRaises(TypeError):
      QList[QSsl.SslProtocol]([QSsl.SupportedFeature.Psk])

  def test_ssl_enum_lists_refuse(self) -> None:
    """A backend name is text: a number is refused before C++."""
    from cutienator.QtNetwork import QSslSocket
    for function in (QSslSocket.supportedProtocols,
                     QSslSocket.implementedClasses,
                     QSslSocket.supportedFeatures):
      with self.assertRaises(DispatchException):
        function(3)
      with self.assertRaises(DispatchException):
        function('openssl', 'cert-only')

  #  QSslCertificate.subjectAlternativeNames

  def test_subject_alternative_names(self) -> None:
    """The other names of Qt's test certificate, each under its type."""
    from cutienator.QtCore import QByteArray, QMultiMap
    from cutienator.QtNetwork import QSsl, QSslCertificate, QSslSocket
    if not QSslSocket.supportsSsl():
      self.skipTest('no backend of Qt reads certificates here')
    certificate = QSslCertificate(QByteArray(SAN_PEM),
                                  QSsl.EncodingFormat.Pem)
    self.assertFalse(certificate.isNull())
    names = certificate.subjectAlternativeNames()
    self.assertIsInstance(
        names, QMultiMap[QSsl.AlternativeNameEntryType, str])
    email = QSsl.AlternativeNameEntryType.EmailEntry
    dns = QSsl.AlternativeNameEntryType.DnsEntry
    self.assertEqual(self._orSkip(lambda: names.items()), [
        (email, 'bjarne@foobar.org'), (email, 'arne@foobar.org'),
        (dns, 'www.foobar.org')])
    self.assertEqual(len(names), 3)
    self.assertIn(dns, names)
    self.assertNotIn(QSsl.AlternativeNameEntryType.IpAddressEntry, names)
    self.assertEqual(names[email], 'bjarne@foobar.org')
    self.assertEqual(names.value(dns), 'www.foobar.org')

  def test_subject_alternative_names_none(self) -> None:
    """A certificate made from nothing has no other names."""
    from cutienator.QtNetwork import QSslCertificate
    names = QSslCertificate().subjectAlternativeNames()
    self.assertEqual(self._orSkip(lambda: len(names)), 0)
    self.assertEqual(names.items(), [])

  def test_alternative_name_map_made_in_python(self) -> None:
    """The map is made of members and text, a key holding more than one
    value, the last one put first."""
    from cutienator.QtCore import QMultiMap
    from cutienator.QtNetwork import QSsl, QSslCertificate
    self.assertIsNotNone(QSslCertificate)
    dns = QSsl.AlternativeNameEntryType.DnsEntry
    kind = QMultiMap[QSsl.AlternativeNameEntryType, str]
    made = self._orSkip(lambda: kind({dns: 'a.org'}))
    self._orSkip(lambda: len(made))
    made.insert(dns, 'b.org')
    self.assertEqual(made.items(), [(dns, 'b.org'), (dns, 'a.org')])
    self.assertEqual(made.value(dns), 'b.org')
    with self.assertRaises(TypeError):
      kind({dns: 3})
    with self.assertRaises(TypeError):
      kind({1: 'a.org'})

  #  QNetworkCacheMetaData.rawHeaders and setRawHeaders

  def test_cache_meta_data_raw_headers(self) -> None:
    """The pairs set come back as Qt keeps them: names in lower case,
    the values of a name given twice joined."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtNetwork import QNetworkCacheMetaData
    metaData = QNetworkCacheMetaData()
    self._orSkip(lambda: metaData.setRawHeaders([
        (b'Content-Type', b'text/plain'),
        (QByteArray(b'X-Two'), bytearray(b'2')),
        [b'X-Two', b'3'],
    ]))
    found = self._orSkip(lambda: metaData.rawHeaders())
    self.assertIsInstance(found, list)
    for pair in found:
      self.assertIsInstance(pair, tuple)
      self.assertIsInstance(pair[0], QByteArray)
      self.assertIsInstance(pair[1], QByteArray)
    self.assertEqual(_pairsOf(found), [
        (b'content-type', b'text/plain'), (b'x-two', b'2, 3')])
    self.assertEqual(_pairsOf(metaData.headers().toListOfPairs()), [
        (b'content-type', b'text/plain'), (b'x-two', b'2'),
        (b'x-two', b'3')])

  def test_cache_meta_data_raw_headers_empty(self) -> None:
    """No pairs set, none given; a generator of pairs is taken; a name Qt
    refuses is left out by Qt."""
    from cutienator.QtNetwork import QNetworkCacheMetaData
    metaData = QNetworkCacheMetaData()
    self.assertEqual(self._orSkip(lambda: metaData.rawHeaders()), [])
    self._orSkip(lambda: metaData.setRawHeaders(
        (name, b'1') for name in (b'a', b'b')))
    self.assertEqual(_pairsOf(metaData.rawHeaders()),
                     [(b'a', b'1'), (b'b', b'1')])
    metaData.setRawHeaders([(b'bad name', b'x'), (b'ok', b'y')])
    self.assertEqual(_pairsOf(metaData.rawHeaders()), [(b'ok', b'y')])
    metaData.setRawHeaders([])
    self.assertEqual(metaData.rawHeaders(), [])

  def test_cache_meta_data_set_raw_headers_refuses(self) -> None:
    """What is no list of pairs of byte arrays is refused before C++."""
    from cutienator.QtNetwork import QNetworkCacheMetaData
    metaData = QNetworkCacheMetaData()
    with self.assertRaises(TypeError):
      metaData.setRawHeaders(3)
    with self.assertRaises(TypeError):
      metaData.setRawHeaders([b'ab'])
    with self.assertRaises(TypeError):
      metaData.setRawHeaders(['ab'])
    with self.assertRaises(TypeError):
      metaData.setRawHeaders([(b'a', b'b', b'c')])
    with self.assertRaises(TypeError):
      metaData.setRawHeaders([('Content-Type', b'text/plain')])
    with self.assertRaises(TypeError):
      metaData.setRawHeaders([(b'Content-Type', 1)])

  #  QNetworkReply.rawHeaderPairs

  def test_reply_raw_header_pairs(self) -> None:
    """The headers of a reply to a data URL, as pairs, in Qt's order."""
    from cutienator.QtCore import QByteArray, QCoreApplication, QUrl
    from cutienator.QtNetwork import QNetworkAccessManager, QNetworkRequest
    manager = QNetworkAccessManager()
    reply = manager.get(QNetworkRequest(QUrl('data:text/plain,hello')))
    started = time.time()
    while not reply.isFinished() and time.time() - started < 10:
      QCoreApplication.processEvents()
    self.assertTrue(reply.isFinished())
    found = self._orSkip(lambda: reply.rawHeaderPairs())
    self.assertIsInstance(found, list)
    for pair in found:
      self.assertIsInstance(pair, tuple)
      self.assertIsInstance(pair[0], QByteArray)
    self.assertEqual(_pairsOf(found), [
        (b'content-type', b'text/plain'), (b'content-length', b'5')])
    self.assertEqual([name for name, _ in _pairsOf(found)],
                     [bytes(name) for name in reply.rawHeaderList()])
    #  A copy: a header the reply takes later is not in pairs given
    #  before, and is in those given after.
    reply.setRawHeader(QByteArray(b'X-Later'), QByteArray(b'1'))
    self.assertEqual(len(found), 2)
    self.assertEqual(_pairsOf(reply.rawHeaderPairs())[-1],
                     (b'x-later', b'1'))
