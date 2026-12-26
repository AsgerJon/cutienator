"""
TestNamesAndCards asks a server of names in this program for what is rarely
asked, looks at the cards of the machine as the system shows them, and at
what the machine knows of its way out. By hand: Charon leaves what works on
the network, and what tells of the machine, to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import socket
import struct
import threading
from typing import Any, List, Tuple
from unittest import SkipTest

from cutienator.QtCore import QCoreApplication, QEvent
from cutienator.QtNetwork import QDnsLookup, QDnsTlsAssociationRecord
from cutienator.QtNetwork import QHostAddress, QHostInfo
from cutienator.QtNetwork import QNetworkInformation, QNetworkInterface
from cutienator.QtNetwork import QSslSocket

from tests.QtNetwork.test_names import name
from tests.noted_test import NotedTest

HERE = QHostAddress(QHostAddress.SpecialAddress.LocalHost)
KIND, WRONG = QDnsLookup.Type, QDnsLookup.Error
CARDS = '/sys/class/net'

#  What the server knows, by the number of the kind of record: who the server
#  of a name is, whose number it is, and which certificate belongs to it.
KNOWN = {
    2: [name('ns.test')], 12: [name('host.test')],
    52: [bytes((3, 1, 2)) + b'word']}


class TestNamesAndCards(NotedTest):
  """QDnsLookup, QHostInfo, QNetworkInterface, QNetworkInformation."""

  @classmethod
  def setUpClass(cls) -> None:
    """The server, in a thread of its own."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])
    cls.server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    cls.server.bind(('127.0.0.1', 0))
    cls.port = cls.server.getsockname()[1]
    cls.kept = []  # type: List[Tuple[bytes, Any]]
    cls.thread = threading.Thread(target=cls.serve, daemon=True)
    cls.thread.start()

  @classmethod
  def tearDownClass(cls) -> None:
    """An empty letter ends the server."""
    cls.tell(b'')
    cls.thread.join(30)
    super().tearDownClass()

  @classmethod
  def serve(cls) -> None:
    """Answers each question, and says that it has made sure of what it
    knows. What it says of 'silent.test' it keeps back until it is told to
    go on."""
    while True:
      data, where = cls.server.recvfrom(4096)
      if data == b'go on':
        while cls.kept:
          cls.server.sendto(*cls.kept.pop())
        continue
      if not data:
        cls.server.close()
        return
      end = data.index(b'\0', 12) + 5
      asked = data[12:end]
      kind = struct.unpack('>H', asked[-4:-2])[0]
      found = KNOWN.get(kind, [])
      out = data[:2] + struct.pack(
          '>HHHHH', 0x81a0 if found else 0x8180, 1, len(found), 0, 0) + asked
      for each in found:
        out += b'\xc0\x0c' + struct.pack(
            '>HHIH', kind, 1, 300, len(each)) + each
      if asked.startswith(name('silent.test')):
        cls.kept.append((out, where))
      else:
        cls.server.sendto(out, where)

  @classmethod
  def tell(cls, words: bytes) -> None:
    """Tells the server something that is no question."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as one:
      one.sendto(words, ('127.0.0.1', cls.port))

  def ask(self, kind: QDnsLookup.Type) -> QDnsLookup:
    """Asks the server, and waits for the answer."""
    one = QDnsLookup(kind, 'a.test', HERE, self.port)
    one.lookup()
    self.until(one.isFinished)
    if one.error() == WRONG.ResolverError:
      raise SkipTest(one.errorString())
    self.assertEqual(one.error(), WRONG.NoError, one.errorString())
    return one

  def test_records(self) -> None:
    """Whose name, whose number, and whose certificate it is."""
    one = self.ask(KIND.NS)
    self.assertEqual([each.value() for each in one.nameServerRecords()],
                     ['ns.test'])
    self.assertEqual([*one.pointerRecords()], [])
    one = self.ask(KIND.PTR)
    self.assertEqual([each.value() for each in one.pointerRecords()],
                     ['host.test'])
    self.assertEqual([*one.nameServerRecords()], [])
    found = [*self.ask(KIND.TLSA).tlsAssociationRecords()]
    self.assertEqual(len(found), 1)
    kinds = QDnsTlsAssociationRecord
    self.assertEqual(
        (found[0].usage(), found[0].selector(), found[0].matchType(),
         bytes(found[0].value())),
        (kinds.CertificateUsage.DomainIssuedCertificate,
         kinds.Selector.SubjectPublicKeyInfo, kinds.MatchingType.Sha512,
         b'word'))

  def test_made_sure_of(self) -> None:
    """The server says whether it has made sure of an answer, and Qt tells
    it of a server the program has named."""
    self.assertFalse(QDnsLookup().isAuthenticData())
    if os.name == 'posix':
      self.assertTrue(self.ask(KIND.NS).isAuthenticData())
      self.assertFalse(self.ask(KIND.TXT).isAuthenticData())

  def test_given_up(self) -> None:
    """A question is given up before anybody has answered."""
    one, told = QDnsLookup(KIND.A, 'silent.test', HERE, self.port), []
    one.finished.connect(lambda: told.append(1))
    one.lookup()
    self.assertFalse(one.isFinished())
    self.until(lambda: self.kept)
    one.abort()
    self.assertEqual((told, one.error()),
                     ([1], WRONG.OperationCancelledError))
    self.assertTrue(one.isFinished())
    #  The library of the machine waits on. A program that has not removed
    #  the question by its end never ends, in C++ neither.
    self.tell(b'go on')
    one.destroyed.connect(lambda: told.append(2))
    one.deleteLater()
    QCoreApplication.sendPostedEvents(
        one, QEvent.Type.DeferredDelete.value)
    self.assertEqual(told, [1, 2])

  def test_ways_to_ask(self) -> None:
    """Each has a port of its own."""
    ways = QDnsLookup.Protocol
    self.assertTrue(QDnsLookup.isProtocolSupported(ways.Standard))
    self.assertEqual(
        [QDnsLookup.defaultPortForProtocol(each)
         for each in (ways.Standard, ways.DnsOverTls)], [53, 853])
    self.assertIs(QDnsLookup.isProtocolSupported(ways.DnsOverTls),
                  QSslSocket.supportsSsl())

  def test_cards(self) -> None:
    """How large a piece may be, and the number each card has."""
    for one in QNetworkInterface.allInterfaces():
      with self.subTest(name=one.name()):
        copy = QNetworkInterface(one)
        self.assertEqual(copy.index(), one.index())
        other = QNetworkInterface()
        other.swap(copy)
        self.assertEqual((other.index(), copy.isValid()),
                         (one.index(), False))
        place = os.path.join(CARDS, one.name())
        if not os.path.isdir(place):
          continue
        self.assertEqual(one.humanReadableName(), one.name())
        with open(place + '/mtu') as file:
          self.assertEqual(
              one.maximumTransmissionUnit(), int(file.read()))
        with open(place + '/address') as file:
          self.assertEqual(one.hardwareAddress().lower(),
                           file.read().strip().lower())

  def test_addresses_of_the_cards(self) -> None:
    """Those of the card of this machine alone, and those of all."""
    loops = [each for each in QNetworkInterface.allInterfaces()
             if each.flags() & QNetworkInterface.InterfaceFlag.IsLoopBack]
    found = [each for one in loops for each in one.addressEntries()
             if each.ip() == HERE]
    self.assertEqual(len(found), 1)
    self.assertEqual(found[0].prefixLength(), 8)
    self.assertEqual(found[0].netmask(), QHostAddress('255.0.0.0'))
    whole = {each.toString() for each in QNetworkInterface.allAddresses()}
    self.assertIn('127.0.0.1', whole)
    held = {each.ip().toString()
            for one in QNetworkInterface.allInterfaces()
            if one.flags() & QNetworkInterface.InterfaceFlag.IsUp
            for each in one.addressEntries()}
    self.assertEqual(whole, held)

  def test_names_of_the_machine(self) -> None:
    """A number is an answer of itself, and the name is the system's."""
    self.assertEqual(QHostInfo.localHostName(), socket.gethostname())
    one = QHostInfo.fromName('127.0.0.1')
    self.assertEqual(one.error(), QHostInfo.HostInfoError.NoError)
    self.assertEqual([*one.addresses()], [HERE])

  def test_name_given_up(self) -> None:
    """Of a question that was given up nothing is heard."""
    heard, more = [], []
    QHostInfo.clearCache()
    number = QHostInfo.lookupHost('localhost', heard.append)
    QHostInfo.abortHostLookup(number)
    other = QHostInfo.lookupHost('localhost', more.append)
    self.assertNotEqual(number, other)
    self.until(lambda: more)
    self.assertEqual(more[0].lookupId(), other)
    self.assertEqual(heard, [])

  def test_way_out(self) -> None:
    """What tells of the way out is one for the whole program, and is
    there from when it was found on."""
    kind = QNetworkInformation
    names, features = [*kind.availableBackends()], kind.Feature
    self.assertFalse(kind.loadBackendByName('no such one'))
    self.assertFalse(kind.load('no such one'))
    #  Where nothing else is there Qt takes the one that knows nothing.
    self.assertTrue(kind.loadDefaultBackend())
    one = kind.instance()
    self.assertIsNotNone(one)
    self.assertIn(one.backendName(), names)
    #  There is one already, and it is the one that is asked for or not.
    self.assertTrue(kind.loadBackendByName(one.backendName()))
    self.assertTrue(kind.load(one.backendName()))
    can = one.supportedFeatures()
    self.assertTrue(one.supports(can))
    self.assertTrue(kind.loadBackendByFeatures(can))
    self.assertTrue(kind.load(can))
    self.assertIs(kind.instance(), one)
    for each in (features.Reachability, features.CaptivePortal,
                 features.TransportMedium, features.Metered):
      self.assertIs(one.supports(each), bool(can & each))
      #  Another one is not loaded any more, whatever it could tell.
      self.assertIs(kind.load(each), bool(can & each))
      self.assertIs(kind.loadBackendByFeatures(each), bool(can & each))
    self.assertKnown(one, can)

  def assertKnown(self, one: QNetworkInformation, can: Any) -> None:
    """Asserts that what it cannot tell is not known, and that who listens
    hears of a change."""
    kind = QNetworkInformation
    features, reach = kind.Feature, kind.Reachability
    self.assertIsInstance(one.reachability(), reach)
    self.assertIsInstance(one.transportMedium(), kind.TransportMedium)
    if not can & features.Reachability:
      self.assertEqual(one.reachability(), reach.Unknown)
    if not can & features.TransportMedium:
      self.assertEqual(one.transportMedium(), kind.TransportMedium.Unknown)
    for feature, answer in (
        (features.CaptivePortal, one.isBehindCaptivePortal()),
        (features.Metered, one.isMetered())):
      self.assertIsInstance(answer, bool)
      if not can & feature:
        self.assertIs(answer, False)
    for name_, args in (
        ('reachabilityChanged', (reach.Local,)),
        ('isBehindCaptivePortalChanged', (True,)),
        ('transportMediumChanged', (kind.TransportMedium.WiFi,)),
        ('isMeteredChanged', (True,))):
      self.assertTold(one, name_, *args)
