"""
TestQWebEngineDesktopMediaRequest asks each function of
QWebEngineDesktopMediaRequest what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtWebEngineCore import QWebEngineDesktopMediaRequest

from tests.charon_test import CharonTest


class TestQWebEngineDesktopMediaRequest(CharonTest):
  """The functions of QWebEngineDesktopMediaRequest."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebEngineDesktopMediaRequest()
    self.other = QWebEngineDesktopMediaRequest()

  def test_made(self) -> None:
    """What a new QWebEngineDesktopMediaRequest answers."""
    one, other = self.one, self.other
    #  QWebEngineDesktopMediaRequest::QWebEngineDesktopMediaRequest()
    made = QWebEngineDesktopMediaRequest()
    #  QWebEngineDesktopMediaRequest::QWebEngineDesktopMediaRequest(const
    #      QWebEngineDesktopMediaRequest &other)
    made = QWebEngineDesktopMediaRequest(other)
    made = QWebEngineDesktopMediaRequest(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QWebEngineDesktopMediaRequest::swap(QWebEngineDesktopMediaRequest
    #      &other)
    one.swap(other)
    other.swap(one)
