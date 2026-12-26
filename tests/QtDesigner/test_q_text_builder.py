"""
TestQTextBuilder asks each function of QTextBuilder what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QVariant
from cutienator.QtDesigner import QTextBuilder
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQTextBuilder(CharonTest):
  """The functions of QTextBuilder."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextBuilder()
    self.other = QTextBuilder()

  def test_to_native_value(self) -> None:
    """What 'toNativeValue' answers."""
    one, other = self.one, self.other
    #  QVariant QTextBuilder::toNativeValue(const QVariant &value) const
    self.assertAnswer(one.toNativeValue(QVariant(5)), QVariant(5))
    self.assertAnswer(other.toNativeValue(QVariant('12')), QVariant('12'))

  def test_save_text(self) -> None:
    """What 'saveText' answers."""
    one, other = self.one, self.other
    #  DomProperty *QTextBuilder::saveText(const QVariant &value) const
    self.assertIsNone(one.saveText(QVariant(5)))
    self.assertIsNone(other.saveText(QVariant('12')))

  def test_made(self) -> None:
    """What a new QTextBuilder answers."""
    one, other = self.one, self.other
    #  QTextBuilder::QTextBuilder()
    made = QTextBuilder()
    #  QTextBuilder::QTextBuilder(const QTextBuilder &other)
    made = QTextBuilder(other)
    made = QTextBuilder(one)

class TestQTextBuilderOfQt(TestQTextBuilder):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
