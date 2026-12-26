"""
TestQHttpServerRequest asks each function of QHttpServerRequest what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtHttpServer import QHttpServerRequest

from tests.charon_test import CharonTest


class TestQHttpServerRequest(CharonTest):
  """The functions of QHttpServerRequest."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHttpServerRequest()
    self.other = QHttpServerRequest()

  def test_made(self) -> None:
    """What a new QHttpServerRequest answers."""
    one, other = self.one, self.other
    #  QHttpServerRequest::QHttpServerRequest()
    made = QHttpServerRequest()
    #  QHttpServerRequest::QHttpServerRequest(const QHttpServerRequest
    #      &other)
    made = QHttpServerRequest(other)
    made = QHttpServerRequest(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QHttpServerRequest::swap(QHttpServerRequest &other)
    one.swap(other)
    other.swap(one)
