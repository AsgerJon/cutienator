"""
TestAskedAsQtDoes has a channel's way out called as Qt calls it: Python asks
C++, and C++ asks the class of the program. By hand: Charon has none.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from unittest import SkipTest

from cutienator.QtCore import QCoreApplication, QJsonObject, QJsonValue
from cutienator.occult import Rituals

from tests.asked_through_cpp import AskedThroughCpp

if 'QtWebChannel' not in Rituals.getInstalledParts():
  raise SkipTest('QtWebChannel is not installed here')

from cutienator.QtWebChannel import QWebChannelAbstractTransport


class TestAskedAsQtDoes(AskedThroughCpp):
  """QWebChannelAbstractTransport."""

  @classmethod
  def setUpClass(cls) -> None:
    """Signals need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def test_sent(self) -> None:
    """The message goes through as it is, and one that comes is told."""
    message = QJsonObject()
    message.insert('hay', QJsonValue(7))
    one = self.asked(QWebChannelAbstractTransport, 'sendMessage', message)
    told = []
    one.messageReceived.connect(lambda said, by: told.append((said, by)))
    one.messageReceived.emit(message, one)
    self.assertEqual(told, [(message, one)])
