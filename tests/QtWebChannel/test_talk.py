"""
TestTalk has a page and a program talk through a QWebChannel, over a way the
program writes itself. By hand: Charon makes no class of a program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, Dict, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QJsonDocument, QTimer
from cutienator.QtWebChannel import QWebChannel
from cutienator.QtWebChannel import QWebChannelAbstractTransport

from tests.kept_test import KeptTest

#  The kinds of messages, as Qt numbers them (qwebchannel.js).
INIT, INVOKE, ANSWER = 3, 6, 10


class Way(QWebChannelAbstractTransport):
  """The end of the program: keeps what is sent to the page."""

  def __init__(self) -> None:
    """Nothing is sent yet."""
    super().__init__()
    self.sent = []  # type: List[Dict[str, Any]]

  def sendMessage(self, message: Any) -> None:
    """Keeps it."""
    self.sent.append(message)

  def say(self, **words: Any) -> None:
    """Says something as the page would."""
    import json
    text = json.dumps(words).encode()
    self.messageReceived.emit(QJsonDocument.fromJson(text).object(), self)


class TestTalk(KeptTest):
  """QWebChannel and QWebChannelAbstractTransport."""

  @classmethod
  def setUpClass(cls) -> None:
    """A signal needs an application."""
    super().setUpClass()
    if 'QtWebChannel' not in Rituals.getInstalledParts():
      raise SkipTest('QtWebChannel is not installed here')
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  @staticmethod
  def read(message: Any) -> Dict[str, Any]:
    """Gives what a message says, in Python's words."""
    import json
    return json.loads(bytes(QJsonDocument(message).toJson()))

  def test_talk(self) -> None:
    """The page asks what there is, and has something done."""
    channel, way, clock = QWebChannel(), Way(), QTimer()
    clock.setObjectName('hay')
    clock.setInterval(5000)
    channel.registerObject('clock', clock)
    channel.connectTo(way)
    way.say(type=INIT, id=1)
    self.assertEqual(len(way.sent), 1)
    said = self.read(way.sent[0])
    self.assertEqual((said['type'], said['id']), (ANSWER, 1))
    about = said['data']['clock']
    names = {one[0]: one[1] for one in about['methods']}
    self.assertIn('start(int)', names)
    values = {one[1]: one[3] for one in about['properties']}
    self.assertEqual((values['objectName'], values['interval']),
                     ('hay', 5000))
    way.say(type=INVOKE, id=2, object='clock', method=names['start(int)'],
            args=[7000])
    self.assertTrue(clock.isActive())
    self.assertEqual(clock.interval(), 7000)
    self.assertEqual(self.read(way.sent[1])['id'], 2)
    clock.stop()

  def test_over(self) -> None:
    """Once the way is taken off nothing is heard over it."""
    channel, way, other = QWebChannel(), Way(), Way()
    channel.connectTo(way)
    channel.connectTo(other)
    channel.disconnectFrom(way)
    for number, one in enumerate((way, other)):
      one.say(type=INIT, id=number)
    self.assertEqual(way.sent, [])
    self.assertEqual(len(other.sent), 1)
