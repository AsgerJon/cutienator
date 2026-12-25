"""
TestQTextInlineObject asks each function of QTextInlineObject what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QTextInlineObject

from tests.charon_test import CharonTest


class TestQTextInlineObject(CharonTest):
  """The functions of QTextInlineObject."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextInlineObject()
    self.other = QTextInlineObject()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QTextInlineObject::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_made(self) -> None:
    """What a new QTextInlineObject answers."""
    one, other = self.one, self.other
    #  QTextInlineObject::QTextInlineObject()
    made = QTextInlineObject()
    #  QTextInlineObject::QTextInlineObject(const QTextInlineObject &other)
    made = QTextInlineObject(other)
    made = QTextInlineObject(one)
