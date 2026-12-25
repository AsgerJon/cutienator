"""
TestQPlaceMatchRequest asks each function of QPlaceMatchRequest what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMap, QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QPlaceMatchRequest

from tests.charon_test import CharonTest


class TestQPlaceMatchRequest(CharonTest):
  """The functions of QPlaceMatchRequest."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaceMatchRequest()
    self.other = QPlaceMatchRequest()

  def test_parameters(self) -> None:
    """What 'parameters' answers."""
    one, other = self.one, self.other
    #  QVariantMap QPlaceMatchRequest::parameters() const
    self.assertAnswer(one.parameters(), QMap[str, QVariant]({}))
    self.assertAnswer(other.parameters(), QMap[str, QVariant]({}))

  def test_made(self) -> None:
    """What a new QPlaceMatchRequest answers."""
    one, other = self.one, self.other
    #  QPlaceMatchRequest::QPlaceMatchRequest()
    made = QPlaceMatchRequest()
    #  QPlaceMatchRequest::QPlaceMatchRequest(const QPlaceMatchRequest
    #      &other)
    made = QPlaceMatchRequest(other)
    made = QPlaceMatchRequest(one)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QPlaceMatchRequest::clear()
    one.clear()
    other.clear()
