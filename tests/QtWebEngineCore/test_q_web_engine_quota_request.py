"""
TestQWebEngineQuotaRequest asks each function of QWebEngineQuotaRequest what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtWebEngineCore import QWebEngineQuotaRequest

from tests.charon_test import CharonTest


class TestQWebEngineQuotaRequest(CharonTest):
  """The functions of QWebEngineQuotaRequest."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebEngineQuotaRequest()
    self.other = QWebEngineQuotaRequest()

  def test_origin(self) -> None:
    """What 'origin' answers."""
    one, other = self.one, self.other
    #  QUrl QWebEngineQuotaRequest::origin() const
    self.assertAnswer(one.origin(), QUrl())
    self.assertAnswer(other.origin(), QUrl())

  def test_requested_size(self) -> None:
    """What 'requestedSize' answers."""
    one, other = self.one, self.other
    #  qint64 QWebEngineQuotaRequest::requestedSize() const
    self.assertAnswer(one.requestedSize(), 0)
    self.assertAnswer(other.requestedSize(), 0)

  def test_made(self) -> None:
    """What a new QWebEngineQuotaRequest answers."""
    one, other = self.one, self.other
    #  QWebEngineQuotaRequest::QWebEngineQuotaRequest()
    made = QWebEngineQuotaRequest()
    #  QWebEngineQuotaRequest::QWebEngineQuotaRequest(const
    #      QWebEngineQuotaRequest &other)
    made = QWebEngineQuotaRequest(other)
    made = QWebEngineQuotaRequest(one)

  def test_accept(self) -> None:
    """What 'accept' answers."""
    one, other = self.one, self.other
    #  void QWebEngineQuotaRequest::accept()
    one.accept()
    other.accept()

  def test_reject(self) -> None:
    """What 'reject' answers."""
    one, other = self.one, self.other
    #  void QWebEngineQuotaRequest::reject()
    one.reject()
    other.reject()
