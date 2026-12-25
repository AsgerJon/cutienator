"""
TestQWebEngineWebAuthPinRequest asks each function of
QWebEngineWebAuthPinRequest what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtWebEngineCore import QWebEngineWebAuthPinRequest

from tests.charon_test import CharonTest


class TestQWebEngineWebAuthPinRequest(CharonTest):
  """The functions of QWebEngineWebAuthPinRequest."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebEngineWebAuthPinRequest()
    self.other = QWebEngineWebAuthPinRequest()

  def test_made(self) -> None:
    """What a new QWebEngineWebAuthPinRequest answers."""
    one, other = self.one, self.other
    #  QWebEngineWebAuthPinRequest::QWebEngineWebAuthPinRequest()
    made = QWebEngineWebAuthPinRequest()
    #  QWebEngineWebAuthPinRequest::QWebEngineWebAuthPinRequest(const
    #      QWebEngineWebAuthPinRequest &other)
    made = QWebEngineWebAuthPinRequest(other)
    made = QWebEngineWebAuthPinRequest(one)
