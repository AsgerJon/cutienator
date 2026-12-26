"""
TestEverybodyAsked has a QCoapClient ask every server of a network at once
what it has, on the network this machine has with itself alone, and asks
what else 'test_with_a_server.py' leaves out: bytes read at the lowest
level, options by their place, keys, and signals a program emits. By hand:
a client alone gets no answer.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, Dict
from unittest import SkipTest

from cutienator.QtCore import QByteArray, QCoreApplication, QUrl
from cutienator.QtNetwork import QHostAddress, QNetworkInterface, QSsl
from cutienator.QtNetwork import QUdpSocket
from cutienator.occult import Rituals

from tests.kept_test import KeptTest

if 'QtCoap' not in Rituals.getInstalledParts():
  raise SkipTest('QtCoap is not installed here')

from cutienator import QtCoap
from cutienator.QtCoap import QCoapClient, QCoapMessage, QCoapOption
from cutienator.QtCoap import QCoapPrivateKey, QCoapRequest
from cutienator.QtCoap import QCoapResource
from tests.coap_server import CoapServer, FORMAT, NON, code

CONTENT = code(2, 5)
EVERYBODY = QHostAddress('224.0.1.187')


class TestEverybodyAsked(KeptTest):
  """What is less common of QtCoap."""

  @classmethod
  def setUpClass(cls) -> None:
    """Both ends work in its loop."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication(sys.argv[:1])

  def setUp(self) -> None:
    """A server, and a client."""
    super().setUp()
    self.server, self.client = CoapServer(self.answer), QCoapClient()

  @staticmethod
  def answer(asked: Dict[str, Any]) -> Any:
    """What the server says to everything."""
    #  By the way a client listens on that asks everybody.
    asked['from'] = QHostAddress('127.0.0.1'), asked['from'][1]
    if asked['path'] == '.well-known/core':
      return CONTENT, [(FORMAT, b'\x28')], b'</light>;title="A lamp"'
    return CONTENT, [], b'needle'

  def inward(self) -> Any:
    """The way from this machine to itself."""
    flags = QNetworkInterface.InterfaceFlag
    for each in QNetworkInterface.allInterfaces():
      if each.flags() & flags.IsLoopBack and each.flags() & flags.IsUp:
        return each
    raise SkipTest('this machine has no way to itself')

  def test_everybody_asked(self) -> None:
    """One question, and an answer of each who heard it."""
    way, heard, lists = self.inward(), [], []  # type: Any
    self.client.bindInterfaceChanged.connect(
        lambda each: heard.append(each.name()))
    self.client.setBindInterface(way)
    self.client.setBindInterface(way)
    self.assertEqual(heard, [way.name()])
    self.assertEqual(self.client.bindInterface().index(), way.index())
    link = QUdpSocket()
    if not link.bind(QHostAddress(
        QHostAddress.SpecialAddress.AnyIPv4), 0) or (
            not link.joinMulticastGroup(EVERYBODY, way)):
      self.skipTest(link.errorString())
    self.server.link = link
    link.readyRead.connect(self.server.hear)
    came = []  # type: Any
    self.client.responseToMulticastReceived.connect(
        lambda reply, message, who: came.append(
            (reply, bytes(message.payload()), who.isNull())))
    reply = self.client.discover(
        QtCoap.MulticastGroup.AllCoapNodesIPv4, link.localPort())
    reply.discovered.connect(
        lambda _, things: lists.append([each.path() for each in things]))
    self.assertEqual(reply.url().host(), EVERYBODY.toString())
    self.until(lambda: came)
    self.assertEqual(
        came, [(reply, b'</light>;title="A lamp"', False)])
    self.until(lambda: lists)
    self.assertEqual(lists, [['/light']])
    asked, = self.server.seen
    self.assertEqual((asked['type'], asked['method'], asked['path']),
                     (NON, 'GET', '.well-known/core'))

  def test_bytes_at_the_lowest_level(self) -> None:
    """What QIODevice reads with; nobody writes into an answer."""
    reply = self.client.get(QUrl(self.server.url('hay')))
    self.until(reply.isFinished)
    room = bytearray(9)
    self.assertEqual(reply.readData(room, 4), 4)
    self.assertEqual(bytes(room), b'need' + 5 * b'\0')
    self.assertEqual(reply.writeData(b'x'), -1)
    self.assertEqual(bytes(reply.readAll()), b'needle')

  def test_options_by_their_place(self) -> None:
    """The first, the last, and none behind it."""
    one, names = QCoapMessage(), QCoapOption.OptionName
    one.addOption(names.UriPath, QByteArray(b'hay'))
    one.addOption(names.Size1, QByteArray(b'\x07'))
    self.assertEqual(one.optionCount(), 2)
    self.assertEqual(
        [(one.optionAt(place).name(), bytes(one.optionAt(place)
                                            .opaqueValue()))
         for place in range(2)],
        [(names.UriPath, b'hay'), (names.Size1, b'\x07')])
    for place in (-1, 2):
      with self.subTest(place=place), self.assertRaises(IndexError):
        one.optionAt(place)

  def test_what_a_request_does(self) -> None:
    """None of itself, and that of the function it was sent by."""
    path = QUrl(self.server.url('hay'))
    self.assertEqual(QCoapRequest(path).method(), QtCoap.Method.Invalid)
    for send, wanted in ((self.client.get, QtCoap.Method.Get),
                         (self.client.deleteResource, QtCoap.Method.Delete)):
      with self.subTest(wanted=wanted.name):
        reply = send(QCoapRequest(path))
        self.assertEqual(reply.request().method(), wanted)
        self.until(reply.isFinished)

  def test_keys(self) -> None:
    """How a key was given; and none has a handle of its own."""
    kinds, ways = QSsl.KeyAlgorithm, QSsl.EncodingFormat
    for way in (ways.Pem, ways.Der):
      with self.subTest(way=way.name):
        one = QCoapPrivateKey(QByteArray(b'hay'), kinds.Rsa, way)
        self.assertEqual(one.encodingFormat(), way)
        self.assertIsNone(one.handle())

  def test_signals(self) -> None:
    """Each hands on what the program emits it with."""
    path, heard = QUrl(self.server.url('hay')), []  # type: Any
    client, reply = self.client, self.client.get(path)
    self.until(reply.isFinished)
    found = self.client.discover(QUrl(self.server.url('')))
    self.until(found.isFinished)
    message, thing = QCoapMessage(), QCoapResource()
    message.setPayload(QByteArray(b'word'))
    thing.setPath('/cow')
    fault, way = QtCoap.Error.Forbidden, self.inward()
    here = QHostAddress('127.0.0.1')

    def note(*args: Any) -> None:
      """Keeps what came, in plain words."""
      heard.append(tuple(
          bytes(each.payload()) if isinstance(each, QCoapMessage) else
          each.name() if isinstance(each, QNetworkInterface) else
          [one.path() for one in each]
          if type(each).__name__.startswith('QList') else each
          for each in args))

    for signal, handed, wanted in (
        (client.finished, (reply,), (reply,)),
        (client.responseToMulticastReceived, (reply, message, here),
         (reply, b'word', here)),
        (client.error, (reply, fault), (reply, fault)),
        (client.bindInterfaceChanged, (way,), (way.name(),)),
        (reply.finished, (reply,), (reply,)),
        (reply.notified, (reply, message), (reply, b'word')),
        (reply.error, (reply, fault), (reply, fault)),
        (reply.aborted, (QByteArray(b'id'),), (b'id',)),
        (found.discovered, (found, [thing, thing]),
         (found, ['/cow', '/cow']))):
      del heard[:]
      signal.connect(note)
      signal.emit(*handed)
      signal.disconnect(note)
      self.assertEqual(heard, [wanted])
