"""
TestWithABroker has a QMqttClient talk to a small broker in the same program:
it logs in, listens, sends and is told what came of it, by MQTT 3.1.1 and by
MQTT 5. By hand: without another end a client says nothing.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any
from unittest import SkipTest

from cutienator.QtCore import QByteArray, QCoreApplication
from cutienator.occult import Rituals

from tests.kept_test import KeptTest

if 'QtMqtt' not in Rituals.getInstalledParts():
  raise SkipTest('QtMqtt is not installed here')

from cutienator.QtMqtt import QMqtt, QMqttAuthenticationProperties
from cutienator.QtMqtt import QMqttClient, QMqttConnectionProperties
from cutienator.QtMqtt import QMqttLastWillProperties, QMqttMessage
from cutienator.QtMqtt import QMqttPublishProperties, QMqttStringPair
from cutienator.QtMqtt import QMqttSubscription
from cutienator.QtMqtt import QMqttSubscriptionProperties
from cutienator.QtMqtt import QMqttTopicFilter, QMqttTopicName
from cutienator.QtMqtt import QMqttUnsubscriptionProperties
from cutienator.QtMqtt import QMqttUserProperties
from cutienator.QtNetwork import QHostAddress, QTcpSocket
from tests.mqtt_broker import Broker, text

STATE, FAULT = QMqttClient.ClientState, QMqttClient.ClientError
WANTED = QMqttSubscription.SubscriptionState
VERSION = QMqttClient.ProtocolVersion


class TestWithABroker(KeptTest):
  """QMqttClient, QMqttSubscription and QMqttMessage at work."""

  @classmethod
  def setUpClass(cls) -> None:
    """Both ends work in its loop."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication(sys.argv[:1])

  def setUp(self) -> None:
    """The other end."""
    super().setUp()
    self.broker = Broker()

  def make(self, version: Any = VERSION.MQTT_3_1_1) -> Any:
    """A client that knows where to go."""
    one = QMqttClient()
    one.setHostname('127.0.0.1')
    one.setPort(self.broker.port)
    one.setClientId('hay')
    one.setProtocolVersion(version)
    return one

  def join(self, version: Any = VERSION.MQTT_3_1_1) -> Any:
    """One that is logged in."""
    one = self.make(version)
    one.connectToHost()
    self.until(lambda: one.state() == STATE.Connected)
    return one

  def leave(self, one: Any) -> None:
    """Has it go, and the broker see that."""
    one.disconnectFromHost()
    self.until(lambda: one.state() == STATE.Disconnected)
    self.until(lambda: self.broker.named('leave'))

  @staticmethod
  def filled(names: Any) -> Any:
    """Words of the user's own: each name with itself doubled."""
    held = QMqttUserProperties()
    for name in names:
      held.append(QMqttStringPair(name, 2 * name))
    return held

  def test_logs_in(self) -> None:
    """What the client says of itself, and that it is told it is in."""
    one, told = self.make(), []
    one.setUsername('me')
    one.setPassword('secret')
    one.setKeepAlive(77)
    one.setCleanSession(False)
    one.setWillTopic('gone')
    one.setWillMessage(QByteArray(b'bye'))
    one.setWillQoS(1)
    one.setWillRetain(True)
    one.connected.connect(lambda: told.append('in'))
    one.disconnected.connect(lambda: told.append('out'))
    one.stateChanged.connect(told.append)
    one.connectToHost()
    self.assertEqual(one.state(), STATE.Connecting)
    self.until(lambda: one.state() == STATE.Connected)
    hello, = self.broker.named('connect')
    self.assertEqual(
        [hello[name] for name in (
            'protocol', 'level', 'clean', 'alive', 'id', 'user', 'word',
            'will')],
        [b'MQTT', 4, False, 77, b'hay', b'me', b'secret',
         (b'gone', b'bye', 1, True)])
    self.assertIsNotNone(one.transport())
    self.leave(one)
    self.assertEqual(told, [
        STATE.Connecting, STATE.Connected, 'in', STATE.Disconnected, 'out'])

  def test_sends_and_hears(self) -> None:
    """A message goes to the broker and comes back to who wants it."""
    one = self.join()
    sent, known, heard, came = [], [], [], []
    one.messageSent.connect(sent.append)
    one.messageStatusChanged.connect(lambda *args: known.append(args[:2]))
    one.messageReceived.connect(lambda *args: heard.append(
        (bytes(args[0]), args[1].name())))
    line = one.subscribe(QMqttTopicFilter('a/+'), 1)
    self.assertEqual(line.state(), WANTED.SubscriptionPending)
    self.until(lambda: line.state() == WANTED.Subscribed)
    self.assertEqual(
        (line.topic(), line.qos()), (QMqttTopicFilter('a/+'), 1))
    self.assertFalse(line.isSharedSubscription())
    self.assertEqual(
        (line.sharedSubscriptionName(), line.reason()), ('', ''))
    self.assertEqual(
        line.reasonCode(), QMqtt.ReasonCode.SubscriptionQoSLevel1)
    self.assertEqual(len(line.userProperties()), 0)
    asked, = self.broker.named('subscribe')
    self.assertEqual((asked['topic'], asked['wanted']), (b'a/+', 1))
    line.messageReceived.connect(came.append)
    #  At most once: nobody says that it came.
    self.assertEqual(one.publish(QMqttTopicName('a/b'), QByteArray(b'x')), 0)
    identity = one.publish(
        QMqttTopicName('a/c'), QByteArray(b'y'), 1, True)
    self.assertGreater(identity, 0)
    twice = one.publish(QMqttTopicName('a/d'), QByteArray(b'z'), 2)
    self.assertGreater(twice, identity)
    self.until(lambda: len(heard) == 3 and len(sent) == 2)
    self.assertEqual(heard, [(b'x', 'a/b'), (b'y', 'a/c'), (b'z', 'a/d')])
    self.assertEqual(sent, [identity, twice])
    status = QMqtt.MessageStatus
    self.assertIn((identity, status.Acknowledged), known)
    self.assertIn((twice, status.Received), known)
    self.assertIn((twice, status.Completed), known)
    first, second, third = self.broker.named('publish')
    self.assertEqual((first['flags'], second['flags'], third['flags']),
                     (0, 3, 4))
    self.assertEqual([each['id'] for each in self.broker.named('release')],
                     [twice])
    message = came[0]
    self.assertIsInstance(message, QMqttMessage)
    self.assertEqual(
        (bytes(message.payload()), message.topic().name(), message.qos(),
         message.id(), message.duplicate(), message.retain()),
        (b'x', 'a/b', 0, 0, False, False))
    self.assertTrue(message == QMqttMessage(message))
    self.assertTrue(message != came[1])
    #  Two are the same where one is a copy of the other.
    self.assertTrue(QMqttMessage() != QMqttMessage())
    #  One the broker marks: sent before, kept by it, and with a number.
    self.broker.spread(b'a/e', b'', b'w', flags=0b1011, identity=9)
    self.until(lambda: len(came) == 4)
    self.assertEqual(
        (came[3].qos(), came[3].id(), came[3].duplicate(),
         came[3].retain()), (1, 9, True, True))
    self.leave(one)

  def test_lets_go_of_a_topic(self) -> None:
    """No more of it comes once nobody wants it."""
    one = self.join()
    lines = [one.subscribe(QMqttTopicFilter(name)) for name in 'ab']
    self.until(lambda: all(
        line.state() == WANTED.Subscribed for line in lines))
    told = []
    lines[0].stateChanged.connect(told.append)
    lines[0].unsubscribe()
    self.assertEqual(lines[0].state(), WANTED.UnsubscriptionPending)
    self.until(lambda: lines[0].state() == WANTED.Unsubscribed)
    self.assertEqual(
        told, [WANTED.UnsubscriptionPending, WANTED.Unsubscribed])
    one.unsubscribe(QMqttTopicFilter('b'))
    self.until(lambda: lines[1].state() == WANTED.Unsubscribed)
    self.assertEqual(
        [each['topic'] for each in self.broker.named('unsubscribe')],
        [b'a', b'b'])
    self.leave(one)

  def test_asks_whether_it_is_there(self) -> None:
    """A ping, and its answer."""
    one, told = self.make(), []
    one.setAutoKeepAlive(False)
    one.pingResponseReceived.connect(lambda: told.append(1))
    self.assertFalse(one.requestPing())
    one.connectToHost()
    self.until(lambda: one.state() == STATE.Connected)
    self.assertTrue(one.requestPing())
    self.until(lambda: told)
    self.assertEqual(len(self.broker.named('ping')), 1)
    self.leave(one)

  def test_turned_away(self) -> None:
    """The broker does not take it."""
    self.broker.code = 5
    one, told = self.make(), []
    one.errorChanged.connect(told.append)
    one.connectToHost()
    self.until(lambda: told)
    self.assertEqual(told, [FAULT.NotAuthorized])
    self.assertEqual(one.error(), FAULT.NotAuthorized)
    self.until(lambda: one.state() == STATE.Disconnected)

  def test_over_a_socket_of_the_program(self) -> None:
    """The program opens the way itself."""
    link = QTcpSocket()
    link.connectToHost(QHostAddress('127.0.0.1'), self.broker.port)
    self.assertTrue(link.waitForConnected(5000))
    one = QMqttClient()
    one.setTransport(link, QMqttClient.TransportType.AbstractSocket)
    self.assertIs(one.transport(), link)
    one.connectToHost()
    self.until(lambda: one.state() == STATE.Connected)
    self.leave(one)

  def test_version_five(self) -> None:
    """What MQTT 5 says beside: each end of itself, and with a message."""
    #  An id for the client, at most once more, half a minute, a reason,
    #  words for an answer, and another broker.
    self.broker.given = b''.join((
        b'\x12', text('given'), b'\x24\x01', b'\x13\x00\x1e',
        b'\x1f', text('all well'), b'\x1a', text('answers'),
        b'\x1c', text('other'), b'\x25\x00', b'\x28\x00', b'\x29\x00',
        b'\x2a\x00'))
    one = self.make(VERSION.MQTT_5_0)
    one.setClientId('')
    about = QMqttConnectionProperties()
    about.setSessionExpiryInterval(60)
    about.setUserProperties(self.filled('p'))
    one.setConnectionProperties(about)
    one.setWillTopic('gone')
    one.setWillMessage(QByteArray(b'bye'))
    last = QMqttLastWillProperties()
    last.setContentType('words')
    one.setLastWillProperties(last)
    one.connectToHost()
    self.until(lambda: one.state() == STATE.Connected)
    hello, = self.broker.named('connect')
    self.assertEqual((hello['level'], hello['id']), (5, b''))
    self.assertIn(b'\x11\x00\x00\x00\x3c', hello['properties'])
    self.assertIn(b'\x26' + text('p') + text('pp'), hello['properties'])
    self.assertIn(b'\x03' + text('words'), hello['willProperties'])
    given = one.serverConnectionProperties()
    self.assertTrue(given.isValid())
    self.assertTrue(given.clientIdAssigned())
    self.assertEqual(one.clientId(), 'given')
    self.assertEqual(
        (given.maximumQoS(), given.reason(), given.responseInformation(),
         given.serverReference()), (1, 'all well', 'answers', 'other'))
    #  What the broker wants here Qt 6.12 only notes that it was said:
    #  a client that is on its way takes no other.
    self.assertTrue(
        given.availableProperties() & given.ServerPropertyDetail.
        ServerKeepAlive)
    self.assertFalse(
        given.retainAvailable() or given.wildcardSupported() or (
            given.subscriptionIdentifierSupported()) or (
                given.sharedSubscriptionSupported()))
    came = []
    wish = QMqttSubscriptionProperties()
    wish.setUserProperties(self.filled('q'))
    line = one.subscribe(QMqttTopicFilter('a'), wish, 1)
    self.until(lambda: line.state() == WANTED.Subscribed)
    self.assertIn(b'\x26' + text('q') + text('qq'),
                  self.broker.named('subscribe')[0]['properties'])
    line.messageReceived.connect(came.append)
    with_ = QMqttPublishProperties()
    with_.setContentType('text')
    with_.setResponseTopic('back')
    with_.setUserProperties(self.filled('rs'))
    identity = one.publish(
        QMqttTopicName('a'), with_, QByteArray(b'data'), 1)
    self.assertGreater(identity, 0)
    self.until(lambda: came)
    beside = came[0].publishProperties()
    self.assertEqual(
        (beside.contentType(), beside.responseTopic()), ('text', 'back'))
    self.assertEqual(
        [(each.name(), each.value()) for each in beside.userProperties()],
        [('r', 'rr'), ('s', 'ss')])
    end = QMqttUnsubscriptionProperties()
    end.setUserProperties(self.filled('t'))
    one.unsubscribe(QMqttTopicFilter('a'), end)
    self.until(lambda: line.state() == WANTED.Unsubscribed)
    self.assertIn(b'\x26' + text('t') + text('tt'),
                  self.broker.named('unsubscribe')[0]['properties'])
    proof = QMqttAuthenticationProperties()
    proof.setAuthenticationMethod('word')
    one.authenticate(proof)
    self.leave(one)
