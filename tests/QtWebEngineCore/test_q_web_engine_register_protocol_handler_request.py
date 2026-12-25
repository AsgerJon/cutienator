"""
TestQWebEngineRegisterProtocolHandlerRequest asks each function of
QWebEngineRegisterProtocolHandlerRequest what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication

from cutienator.QtWebEngineCore import (
    QWebEngineRegisterProtocolHandlerRequest,
)

from tests.charon_test import CharonTest


class TestQWebEngineRegisterProtocolHandlerRequest(CharonTest):
  """The functions of QWebEngineRegisterProtocolHandlerRequest."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebEngineRegisterProtocolHandlerRequest()
    self.other = QWebEngineRegisterProtocolHandlerRequest()

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineRegisterProtocolHandlerRequest::operator==(const
    #      QWebEngineRegisterProtocolHandlerRequest &that) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QWebEngineRegisterProtocolHandlerRequest(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineRegisterProtocolHandlerRequest::operator!=(const
    #      QWebEngineRegisterProtocolHandlerRequest &that) const
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QWebEngineRegisterProtocolHandlerRequest(), False)

  def test_made(self) -> None:
    """What a new QWebEngineRegisterProtocolHandlerRequest answers."""
    one, other = self.one, self.other
    #  QWebEngineRegisterProtocolHandlerRequest::QWebEngineRegisterProtocolHa
    #      ndlerRequest()
    made = QWebEngineRegisterProtocolHandlerRequest()
    #  QWebEngineRegisterProtocolHandlerRequest::QWebEngineRegisterProtocolHa
    #      ndlerRequest(const QWebEngineRegisterProtocolHandlerRequest
    #      &other)
    made = QWebEngineRegisterProtocolHandlerRequest(other)
    made = QWebEngineRegisterProtocolHandlerRequest(one)
