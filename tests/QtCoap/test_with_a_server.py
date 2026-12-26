"""
TestWithAServer has a QCoapClient ask a small server in the same program: it
reads, writes and removes, watches a thing that changes, asks what there is,
and hears of what goes wrong. By hand: a client alone gets no answer.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, Dict, List
from unittest import SkipTest

from cutienator.QtCore import QBuffer, QByteArray, QCoreApplication
from cutienator.QtCore import QIODevice, QUrl
from cutienator.occult import Rituals

from tests.kept_test import KeptTest

if 'QtCoap' not in Rituals.getInstalledParts():
  raise SkipTest('QtCoap is not installed here')

from cutienator import QtCoap
from cutienator.QtCoap import QCoapClient, QCoapMessage, QCoapOption
from cutienator.QtCoap import QCoapReply, QCoapRequest
from tests.coap_server import CON, CoapServer, FORMAT, NON, OBSERVE, code

CONTENT, CREATED, CHANGED = code(2, 5), code(2, 1), code(2, 4)
DELETED, MISSING = code(2, 2), code(4, 4)
LINKS = (b'</light>;title="A lamp";rt="lamp";if="on-off";obs,'
         b'</big>;sz=2048;ct=42')


class TestWithAServer(KeptTest):
  """QCoapClient, QCoapReply and QCoapResourceDiscoveryReply at work."""

  @classmethod
  def setUpClass(cls) -> None:
    """Both ends work in its loop."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication(sys.argv[:1])

  def setUp(self) -> None:
    """A server that has a lamp."""
    super().setUp()
    self.lamp = b'off'
    self.server = CoapServer(self.answer)
    self.client, self.told = QCoapClient(), []  # type: Any
    self.client.finished.connect(
        lambda reply: self.told.append(('finished', reply)))
    self.client.error.connect(
        lambda reply, fault: self.told.append(('error', reply, fault)))

  def answer(self, asked: Dict[str, Any]) -> Any:
    """What it says."""
    if asked['path'] == 'silent':
      return None
    if asked['path'] == '.well-known/core':
      return CONTENT, [(FORMAT, b'\x28')], LINKS
    if asked['path'] != 'lamp':
      return MISSING, [], b'no such thing'
    if asked['method'] == 'GET':
      options = [(FORMAT, b'')]
      if any(name == OBSERVE for name, _ in asked['options']):
        options.append((OBSERVE, b'\x01'))
      return CONTENT, options, self.lamp
    if asked['method'] == 'DELETE':
      return DELETED, [], b''
    self.lamp = asked['data']
    return (CREATED if asked['method'] == 'POST' else CHANGED), [], b''

  def done(self, reply: Any) -> Any:
    """Waits for the end of it."""
    self.assertIsInstance(reply, QCoapReply)
    self.until(reply.isFinished)
    return reply

  def test_reads(self) -> None:
    """An answer, and all that is said of it."""
    path, heard = QUrl(self.server.url('lamp')), []  # type: Any
    reply = self.client.get(path)
    reply.finished.connect(heard.append)
    self.assertFalse(reply.isFinished())
    self.done(reply)
    self.assertEqual(bytes(reply.readAll()), b'off')
    self.assertTrue(reply.isSuccessful())
    self.assertFalse(reply.isRunning() or reply.isAborted())
    self.assertEqual(reply.responseCode(), QtCoap.ResponseCode.Content)
    self.assertEqual(reply.errorReceived(), QtCoap.Error.Ok)
    self.assertEqual(reply.method(), QtCoap.Method.Get)
    self.assertEqual(reply.url(), path)
    self.assertEqual(reply.request().url(), path)
    message, asked = reply.message(), self.server.seen[0]
    self.assertEqual(bytes(message.payload()), b'off')
    self.assertEqual(message.type(), QCoapMessage.Type.NonConfirmable)
    self.assertEqual(bytes(message.token()), asked['token'])
    self.assertTrue(message.hasOption(QCoapOption.OptionName.ContentFormat))
    self.assertEqual((asked['method'], asked['path']), ('GET', 'lamp'))
    self.until(lambda: self.told)
    self.assertEqual((heard, self.told), ([reply], [('finished', reply)]))

  def test_writes(self) -> None:
    """What is sent, out of bytes and out of a device."""
    path = QUrl(self.server.url('lamp'))
    codes = QtCoap.ResponseCode
    device = QBuffer()
    device.setData(QByteArray(b'blue'))
    device.open(QIODevice.OpenModeFlag.ReadOnly)
    for method, send, data, wanted in (
        ('PUT', lambda: self.client.put(path, QByteArray(b'on')), b'on',
         codes.Changed),
        ('POST', lambda: self.client.post(path, QByteArray(b'red')), b'red',
         codes.Created),
        ('PUT', lambda: self.client.put(QCoapRequest(path), device), b'blue',
         codes.Changed),
        ('DELETE', lambda: self.client.deleteResource(path), b'',
         codes.Deleted)):
      with self.subTest(method=method, data=data):
        reply = self.done(send())
        asked = self.server.seen[-1]
        self.assertEqual((asked['method'], asked['data']), (method, data))
        self.assertEqual(reply.responseCode(), wanted)
        self.assertTrue(reply.isSuccessful())

  def test_nothing_there(self) -> None:
    """The server knows no such thing."""
    faults = []  # type: List[Any]
    reply = self.client.get(QUrl(self.server.url('nowhere')))
    reply.error.connect(lambda *args: faults.append(args))
    self.done(reply)
    self.assertFalse(reply.isSuccessful())
    self.assertEqual(reply.responseCode(), QtCoap.ResponseCode.NotFound)
    self.assertEqual(reply.errorReceived(), QtCoap.Error.NotFound)
    self.assertEqual(faults, [(reply, QtCoap.Error.NotFound)])
    self.until(lambda: len(self.told) == 2)
    self.assertIn(('error', reply, QtCoap.Error.NotFound), self.told)

  def test_nobody_answers(self) -> None:
    """The client gives up: at once, or after it asked again where the
    request is one that has to be confirmed."""
    self.client.setAckTimeout(100)
    self.client.setAckRandomFactor(1.)
    self.client.setMaximumRetransmitCount(1)
    path = QUrl(self.server.url('silent'))
    for type_, wanted in (
        (QCoapMessage.Type.NonConfirmable, [NON]),
        (QCoapMessage.Type.Confirmable, [CON, CON])):
      with self.subTest(type=type_.name):
        del self.server.seen[:]
        reply = self.done(self.client.get(QCoapRequest(path, type_)))
        self.assertEqual(reply.errorReceived(), QtCoap.Error.TimeOut)
        self.assertEqual(
            [each['type'] for each in self.server.seen], wanted)
        #  Asked again with the same number.
        self.assertEqual(len({each['id'] for each in self.server.seen}), 1)

  def test_given_up(self) -> None:
    """The program does not want it any more."""
    gone = []  # type: List[bytes]
    reply = self.client.get(QUrl(self.server.url('silent')))
    reply.aborted.connect(lambda token: gone.append(bytes(token)))
    self.until(lambda: self.server.seen)
    reply.abortRequest()
    self.assertTrue(reply.isAborted() and reply.isFinished())
    self.assertEqual(gone, [self.server.seen[0]['token']])

  def test_watched(self) -> None:
    """Each change is told until nobody wants to know."""
    path, news = QUrl(self.server.url('lamp')), []  # type: Any
    reply = self.client.observe(path)
    self.assertTrue(reply.request().isObserve())
    reply.notified.connect(
        lambda one, message: news.append(bytes(message.payload())))
    self.until(lambda: news)
    asked = self.server.seen[0]
    self.assertIn(OBSERVE, [name for name, _ in asked['options']])
    for count, word in enumerate((b'on', b'dim'), 2):
      self.server.send(
          asked, CONTENT, [(OBSERVE, bytes([count]))], word, isLater=True)
      self.until(lambda: news[-1] == word)
    self.assertEqual(news, [b'off', b'on', b'dim'])
    self.assertFalse(reply.isFinished())
    self.client.cancelObserve(reply)
    self.until(reply.isFinished)

  def test_what_there_is(self) -> None:
    """The list a server has of its things."""
    lists = []  # type: List[Any]
    reply = self.client.discover(QUrl(self.server.url('')))
    reply.discovered.connect(lambda one, things: lists.append([*things]))
    self.done(reply)
    lamp, big = reply.resources()
    self.assertEqual(
        (lamp.path(), lamp.title(), lamp.resourceType(), lamp.interface(),
         lamp.observable()), ('/light', 'A lamp', 'lamp', 'on-off', True))
    self.assertEqual(
        (big.path(), big.maximumSize(), big.contentFormat(),
         big.observable()), ('/big', 2048, 42, False))
    self.assertTrue(lamp.host().toString().endswith('127.0.0.1'))
    self.assertEqual([len(each) for each in lists], [2])
