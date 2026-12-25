"""
TestQWebEngineFullScreenRequest asks each function of
QWebEngineFullScreenRequest what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtWebEngineCore import QWebEngineFullScreenRequest

from tests.charon_test import CharonTest


class TestQWebEngineFullScreenRequest(CharonTest):
  """The functions of QWebEngineFullScreenRequest."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebEngineFullScreenRequest()
    self.other = QWebEngineFullScreenRequest()

  def test_toggle_on(self) -> None:
    """What 'toggleOn' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineFullScreenRequest::toggleOn() const
    self.assertAnswer(one.toggleOn(), False)
    self.assertAnswer(other.toggleOn(), False)

  def test_origin(self) -> None:
    """What 'origin' answers."""
    one, other = self.one, self.other
    #  QUrl QWebEngineFullScreenRequest::origin() const
    self.assertAnswer(one.origin(), QUrl())
    self.assertAnswer(other.origin(), QUrl())

  def test_made(self) -> None:
    """What a new QWebEngineFullScreenRequest answers."""
    one, other = self.one, self.other
    #  QWebEngineFullScreenRequest::QWebEngineFullScreenRequest()
    made = QWebEngineFullScreenRequest()
    #  QWebEngineFullScreenRequest::QWebEngineFullScreenRequest(const
    #      QWebEngineFullScreenRequest &other)
    made = QWebEngineFullScreenRequest(other)
    made = QWebEngineFullScreenRequest(one)
