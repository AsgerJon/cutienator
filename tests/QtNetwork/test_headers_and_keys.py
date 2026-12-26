"""
TestHeadersAndKeys changes headers by their place, writes the small values of
a request for who looks for a fault, and sets what all sealed talks begin
with. By hand: a header has no place before there is one, and Charon leaves
what a whole program shares to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from typing import Any, List

from cutienator.QtCore import QBuffer, QByteArray, QCryptographicHash
from cutienator.QtCore import QDataStream, QDate, QDateTime, QDebug
from cutienator.QtCore import QIODevice, QMultiHash, QMultiMap, QTime
from cutienator.QtCore import QTimeZone, QUrl
from cutienator.QtNetwork import QDtls, QDtlsClientVerifier, QHostAddress
from cutienator.QtNetwork import QHttpHeaderRangeSet, QHttpHeaderRangeSpec
from cutienator.QtNetwork import QHttpHeaders, QHttpPart, QNetworkProxy
from cutienator.QtNetwork import QNetworkProxyFactory, QNetworkProxyQuery
from cutienator.QtNetwork import QNetworkReply, QNetworkRequest
from cutienator.QtNetwork import QNetworkRequestFactory, QRestReply
from cutienator.QtNetwork import QSslCipher, QSslConfiguration
from cutienator.QtNetwork import QSslDiffieHellmanParameters
from cutienator.QtNetwork import QSslKeyingMaterial
from cutienator.QtNetwork import QSslPreSharedKeyAuthenticator, QSslSocket

from tests.QtNetwork.test_own_reply import Answer
from tests.noted_test import NotedTest
from tests.sealed_test import SealedTest

KNOWN = QHttpHeaders.WellKnownHeader


def listed(one: QHttpHeaders) -> List[Any]:
  """Gives the headers, each with its word, in their order."""
  return [(bytes(name).decode(), bytes(word).decode())
          for name, word in one.toListOfPairs()]


def said(one: Any, isBySelf: bool) -> str:
  """Gives what a value writes for who looks for a fault: the line asks the
  value, or the value writes itself."""
  data = QBuffer()
  data.open(QIODevice.OpenModeFlag.WriteOnly)
  line = QDebug(data)
  if isBySelf:
    one.__rlshift__(line)
  else:
    line << one
  del line
  return bytes(data.data()).decode()


class TestHeadersAndKeys(SealedTest, NotedTest):
  """QHttpHeaders, QSslConfiguration and the small values."""

  def headers(self) -> QHttpHeaders:
    """Gives three headers."""
    out = QHttpHeaders()
    for name, word in (('x-a', '1'), ('x-b', '2'), ('x-c', '3')):
      self.assertTrue(out.append(name, word))
    return out

  def test_by_their_place(self) -> None:
    """One comes in between, one takes the place of another, one goes."""
    one = self.headers()
    self.assertTrue(one.insert(1, KNOWN.ContentLength, '77'))
    self.assertEqual(listed(one), [
        ('x-a', '1'), ('content-length', '77'), ('x-b', '2'), ('x-c', '3')])
    self.assertEqual((one.intValueAt(1), one.intValueAt(3)), (77, 3))
    self.assertTrue(one.replace(0, 'X-New', 'hay'))
    self.assertIsNone(one.intValueAt(0))
    self.assertTrue(one.replace(2, KNOWN.Date,
                                'Sun, 09 Sep 2001 01:46:40 GMT'))
    self.assertEqual(listed(one), [
        ('x-new', 'hay'), ('content-length', '77'),
        ('date', 'Sun, 09 Sep 2001 01:46:40 GMT'), ('x-c', '3')])
    self.assertEqual(one.dateTimeValueAt(2), QDateTime(
        QDate(2001, 9, 9), QTime(1, 46, 40), QTimeZone.utc()))
    self.assertIsNone(one.dateTimeValueAt(0))
    one.removeAt(1)
    self.assertEqual([name for name, _ in listed(one)],
                     ['x-new', 'date', 'x-c'])
    #  A name with a space in it is none.
    self.assertFalse(one.replace(0, 'x y', '1'))
    self.assertEqual(listed(one)[0], ('x-new', 'hay'))
    for call in (one.removeAt, one.intValueAt, one.dateTimeValueAt):
      with self.assertRaises(IndexError):
        call(3)

  def test_as_maps(self) -> None:
    """Several words of one name, taken over and given."""
    pairs = [(QByteArray(b'x-a'), QByteArray(b'1')),
             (QByteArray(b'x-a'), QByteArray(b'2')),
             (QByteArray(b'x-b'), QByteArray(b'3'))]
    wanted = [('x-a', '1'), ('x-a', '2'), ('x-b', '3')]
    for make, kind, give in (
        (QHttpHeaders.fromMultiMap, QMultiMap, 'toMultiMap'),
        (QHttpHeaders.fromMultiHash, QMultiHash, 'toMultiHash')):
      with self.subTest(kind=kind.__name__):
        one = make(kind[QByteArray, QByteArray](pairs))
        self.assertEqual(sorted(listed(one)), wanted)
        found = getattr(one, give)()
        self.assertEqual(found.size(), 3)
        self.assertEqual(
            sorted(bytes(each) for each in found.values(
                QByteArray(b'x-a'))), [b'1', b'2'])
        self.assertEqual(sorted(listed(make(found))), wanted)

  def test_written_into_bytes(self) -> None:
    """Headers go into a stream one after another, name and word."""
    both = []
    for isBySelf in (True, False):
      data, one = QByteArray(), self.headers()
      stream = QDataStream(data, QIODevice.OpenModeFlag.WriteOnly)
      if isBySelf:
        one.__rlshift__(stream)
      else:
        stream << one
      both.append(bytes(data))
    places = [both[0].index(each) for each in (b'x-a', b'x-b', b'x-c')]
    self.assertEqual(places, sorted(places))
    self.assertEqual(both[0], both[1])

  def test_said(self) -> None:
    """What is written for who looks for a fault names what it is."""
    whole = QHttpHeaderRangeSpec(2, 5)
    part = QHttpPart()
    part.setRawHeader(QByteArray(b'x-a'), QByteArray(b'hay'))
    maker = QNetworkRequestFactory(QUrl('hay:/stack'))
    for one, words in (
        (self.headers(), ('x-a', '1', 'x-c', '3')), (whole, ('2', '5')),
        (QHttpHeaderRangeSet([whole]), ('2', '5')),
        (part, ('QHttpPart', 'x-a')), (maker, ('hay:/stack',)),
        (QSslDiffieHellmanParameters.defaultParameters(),
         ('QSslDiffieHellmanParameters',)),
        (QSslKeyingMaterial(QByteArray(b'label'), 32), ('label', '32'))):
      with self.subTest(one=type(one).__name__):
        text = said(one, True)
        for word in words:
          self.assertIn(word, text)
        self.assertEqual(said(one, False), text)

  def test_handles(self) -> None:
    """The library beneath has a thing of its own for each."""
    self.assertTrue(self.certificate.handle())
    self.assertTrue(self.key.handle())
    self.assertNotEqual(self.certificate.handle(), self.key.handle())

  def test_ciphers_by_name(self) -> None:
    """The one of a name is the one on the list of all there are."""
    for each in [*QSslConfiguration.supportedCiphers()][:5]:
      one = QSslCipher(each.name())
      self.assertFalse(one.isNull())
      self.assertEqual((one.name(), one.supportedBits()),
                       (each.name(), each.supportedBits()))
    self.assertTrue(QSslCipher('no such one').isNull())

  def test_what_all_begin_with(self) -> None:
    """A socket made after it is set begins with it."""
    for give, set_ in (
        (QSslConfiguration.defaultConfiguration,
         QSslConfiguration.setDefaultConfiguration),
        (QSslConfiguration.defaultDtlsConfiguration,
         QSslConfiguration.setDefaultDtlsConfiguration)):
      with self.subTest(give=give.__name__):
        before = give()
        self.addCleanup(set_, before)
        changed = QSslConfiguration(before)
        changed.setPeerVerifyDepth(before.peerVerifyDepth() + 7)
        set_(changed)
        self.assertEqual(
            give().peerVerifyDepth(), before.peerVerifyDepth() + 7)
        if set_ is QSslConfiguration.setDefaultConfiguration:
          self.assertEqual(QSslSocket().peerVerifyDepth(),
                           before.peerVerifyDepth() + 7)
        set_(before)
        self.assertEqual(
            give().peerVerifyDepth(), before.peerVerifyDepth())
    for each in [*QSslConfiguration.systemCaCertificates()][:20]:
      self.assertFalse(each.isNull())

  def test_keys_known_before(self) -> None:
    """Who asks for a key both ends know tells it."""
    mode = QSslSocket.SslMode.SslClientMode
    self.assertTold(
        QDtls(mode), 'pskRequired', QSslPreSharedKeyAuthenticator())

  def test_cookies(self) -> None:
    """What the cookies of a server are made of."""
    make = QDtlsClientVerifier.GeneratorParameters
    sha, one = QCryptographicHash.Algorithm.Sha256, QDtlsClientVerifier()
    given = make(sha, QByteArray(b'secret'))
    copy = make(given)
    self.assertEqual((copy.hash, copy.secret), (sha, b'secret'))
    self.assertEqual(make().secret, b'')
    #  One with no secret at all is refused.
    self.assertFalse(one.setCookieGeneratorParameters(make()))
    self.assertTrue(one.setCookieGeneratorParameters(copy))
    found = one.cookieGeneratorParameters()
    self.assertEqual((found.hash, found.secret), (sha, b'secret'))

  def test_addresses_of_bytes(self) -> None:
    """An address of 16 bytes, made of them and of another one."""
    data = bytes.fromhex('20010db8000000000000000000000005')
    whole = QHostAddress('2001:db8::5')
    one = QHostAddress(whole.toIPv6Address())
    self.assertEqual(one, whole)
    for given in (whole.toIPv6Address(), data):
      one = QHostAddress('10.0.0.5')
      one.setAddress(given)
      self.assertEqual(one, whole)
    with self.assertRaises(ValueError):
      one.setAddress(data[:15])

  def test_way_out_of_the_machine(self) -> None:
    """The machine says which way to go, on Linux by a word of the
    surroundings."""
    query = QNetworkProxyQuery(QUrl('http://charon.test/a'))
    for name in ('http_proxy', 'no_proxy'):
      before = os.environ.pop(name, None)
      if before is not None:
        self.addCleanup(os.environ.__setitem__, name, before)
    self.assertGreater(
        len(QNetworkProxyFactory.systemProxyForQuery(query)), 0)
    if sys.platform.startswith('linux'):
      os.environ['http_proxy'] = 'http://127.0.0.1:9'
      try:
        found = QNetworkProxyFactory.systemProxyForQuery(query)
      finally:
        del os.environ['http_proxy']
      self.assertEqual((found[0].hostName(), found[0].port()),
                       ('127.0.0.1', 9))
      self.assertEqual(
          found[0].type(), QNetworkProxy.ProxyType.HttpProxy)

  def test_words_for_a_reply(self) -> None:
    """Two that change places, and what went wrong with one."""
    good, bad = [Answer(QNetworkRequest(QUrl('hay:' + word)), b'needle')
                 for word in 'ab']
    #  An answer has come: only that the other one left is an error then.
    one, two = QRestReply(good), QRestReply(bad)
    bad.setError(QNetworkReply.NetworkError.ContentAccessDenied, 'not you')
    self.assertEqual(two.errorString(), '')
    bad.setError(QNetworkReply.NetworkError.RemoteHostClosedError, 'gone')
    self.assertEqual(two.errorString(), 'gone')
    one.swap(two)
    self.assertIs(one.networkReply(), bad)
    self.assertIs(two.networkReply(), good)
    self.assertEqual(one.errorString(), 'gone')
    self.assertTrue(one.hasError())
    self.assertFalse(two.hasError())
    self.assertEqual(two.errorString(), '')
