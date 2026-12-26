"""
TestByAWebSocket has a QMqttClient talk to the broker of the tests through a
web socket the program opened itself, plain and sealed, prove who it is as
MQTT 5 has it, and hand on each signal. By hand: without another end a client
says nothing.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List
from unittest import SkipTest

from cutienator.QtCore import QByteArray, QUrl
from cutienator.QtNetwork import QHostAddress
from cutienator.occult import Rituals

from tests.sealed_test import SealedTest

for each in ('QtMqtt', 'QtWebSockets'):
  if each not in Rituals.getInstalledParts():
    raise SkipTest('%s is not installed here' % each)

from cutienator.QtMqtt import QMqtt, QMqttAuthenticationProperties
from cutienator.QtMqtt import QMqttClient, QMqttMessageStatusProperties
from cutienator.QtMqtt import QMqttSubscription, QMqttTopicFilter
from cutienator.QtMqtt import QMqttTopicName
from cutienator.QtWebSockets import QWebSocket, QWebSocketHandshakeOptions
from cutienator.QtWebSockets import QWebSocketServer

from tests.mqtt_broker import Broker, packet, text

STATE = QMqttClient.ClientState
SSL = QWebSocketServer.SslMode
WANTED = QMqttSubscription.SubscriptionState
#  What a packet that asks for a proof begins with, and the reasons in it.
PROOF, FINE, GO_ON = 0xf0, 0x00, 0x18


class TestByAWebSocket(SealedTest):
  """QMqttClient over QWebSocket."""

  def setUp(self) -> None:
    """The broker, and the door to it."""
    super().setUp()
    self.broker = Broker()

  def door(self, mode: Any) -> QWebSocketServer:
    """Lets web sockets in to the broker."""
    one = QWebSocketServer('hay', mode)
    if mode == SSL.SecureMode:
      one.setSslConfiguration(self.shown())
    one.setSupportedSubprotocols(['mqtt'])
    self.assertTrue(one.listen(QHostAddress('127.0.0.1')))

    def welcome() -> None:
      """Hands the broker who came."""
      link = one.nextPendingConnection()
      self.broker.adopt(
          link, link.binaryMessageReceived, lambda: b'',
          lambda data: link.sendBinaryMessage(QByteArray(data)))

    one.newConnection.connect(welcome)
    self.addCleanup(one.close)
    return one

  def way(self, door: QWebSocketServer) -> QWebSocket:
    """A web socket of the program, on its way."""
    one, about = QWebSocket(), QWebSocketHandshakeOptions()
    about.setSubprotocols(['mqtt'])
    isSealed = door.secureMode() == SSL.SecureMode
    if isSealed:
      one.setSslConfiguration(self.trusting())
      #  The certificate names another place than the number of this one.
      one.sslErrors.connect(lambda _: one.ignoreSslErrors())
    one.open(QUrl('%s://127.0.0.1:%d' % (
        'wss' if isSealed else 'ws', door.serverPort())), about)
    return one

  def test_plain_and_sealed(self) -> None:
    """A message goes there and back, whoever opened the way."""
    for mode, name in ((SSL.NonSecureMode, 'connectToHostWebSocket'),
                       (SSL.SecureMode, 'connectToHostWebSocketEncrypted')):
      with self.subTest(name=name):
        del self.broker.seen[:]
        door = self.door(mode)
        link, client = self.way(door), QMqttClient()
        client.setClientId('hay')
        #  Where it would go by itself is of no matter then.
        client.setHostname('no.such.place')
        client.setPort(9)
        came = []  # type: List[Any]
        client.messageReceived.connect(lambda data, topic: came.append(
            (bytes(data), topic.name())))
        getattr(client, name)(link)
        self.until(lambda: client.state() == STATE.Connected)
        self.assertEqual(self.broker.named('connect')[0]['id'], b'hay')
        line = client.subscribe(QMqttTopicFilter('a'))
        self.until(lambda: line.state() == WANTED.Subscribed)
        client.publish(QMqttTopicName('a'), QByteArray(b'needle'))
        self.until(lambda: came)
        self.assertEqual(came, [(b'needle', 'a')])
        client.disconnectFromHost()
        self.until(lambda: client.state() == STATE.Disconnected)
        self.until(lambda: self.broker.named('leave'))

  def test_proves_who_it_is(self) -> None:
    """The broker asks for more, and says when it is content."""
    client, heard = QMqttClient(), []  # type: Any
    client.setHostname('127.0.0.1')
    client.setPort(self.broker.port)
    client.setProtocolVersion(QMqttClient.ProtocolVersion.MQTT_5_0)
    client.connectToHost()
    self.until(lambda: client.state() == STATE.Connected)

    def answer(asked: Any) -> None:
      """Gives the word that was asked for."""
      heard.append(('asked', asked.authenticationMethod(),
                    bytes(asked.authenticationData())))
      given = QMqttAuthenticationProperties()
      given.setAuthenticationMethod(asked.authenticationMethod())
      given.setAuthenticationData(QByteArray(b'needle'))
      client.authenticate(given)

    client.authenticationRequested.connect(answer)
    client.authenticationFinished.connect(
        lambda each: heard.append(('fine', each.authenticationMethod())))
    write = self.broker.links[0]['write']
    method = b'\x15' + text('word')
    about = method + b'\x16' + text(b'who?')
    write(packet(PROOF, bytes([GO_ON, len(about)]) + about))
    self.until(lambda: self.broker.named('prove'))
    self.assertEqual(heard, [('asked', 'word', b'who?')])
    given, = self.broker.named('prove')
    self.assertIn(method, given['properties'])
    self.assertIn(b'\x16' + text(b'needle'), given['properties'])
    write(packet(PROOF, bytes([FINE, len(method)]) + method))
    self.until(lambda: len(heard) == 2)
    self.assertEqual(heard[1], ('fine', 'word'))
    client.disconnectFromHost()
    self.until(lambda: client.state() == STATE.Disconnected)

  def test_signals(self) -> None:
    """Each hands on what the program emits it with."""
    one, heard = QMqttClient(), []  # type: Any
    proof = QMqttAuthenticationProperties()
    proof.setAuthenticationMethod('hay')
    status = QMqtt.MessageStatus.Published
    for signal, handed, say in (
        (one.messageReceived, (QByteArray(b'x'), QMqttTopicName('a/b')),
         lambda data, topic: (bytes(data), topic.name())),
        (one.messageStatusChanged,
         (7, status, QMqttMessageStatusProperties()),
         lambda number, which, about: (number, which, about.reason())),
        (one.authenticationRequested, (proof,),
         lambda each: each.authenticationMethod()),
        (one.authenticationFinished, (proof,),
         lambda each: each.authenticationMethod())):
      signal.connect(lambda *args, say=say: heard.append(say(*args)))
      signal.emit(*handed)
    self.assertEqual(
        heard, [(b'x', 'a/b'), (7, status, ''), 'hay', 'hay'])

  def test_signals_of_a_subscription(self) -> None:
    """What the broker lets it have, and what comes."""
    client, heard = QMqttClient(), []  # type: Any
    client.setHostname('127.0.0.1')
    client.setPort(self.broker.port)
    client.connectToHost()
    self.until(lambda: client.state() == STATE.Connected)
    line, came = client.subscribe(QMqttTopicFilter('a')), []  # type: Any
    self.until(lambda: line.state() == WANTED.Subscribed)
    line.messageReceived.connect(came.append)
    self.broker.spread(b'a', b'', b'data')
    self.until(lambda: came)
    line.stateChanged.connect(heard.append)
    line.qosChanged.connect(heard.append)
    line.messageReceived.connect(
        lambda each: heard.append(bytes(each.payload())))
    line.stateChanged.emit(WANTED.Error)
    line.qosChanged.emit(2)
    line.messageReceived.emit(came[0])
    self.assertEqual(heard, [WANTED.Error, 2, b'data'])
    client.disconnectFromHost()
    self.until(lambda: client.state() == STATE.Disconnected)
