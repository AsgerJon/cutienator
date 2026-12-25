"""
TestQUntypedPropertyBinding asks each function of QUntypedPropertyBinding
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMetaType, QPropertyBindingError
from cutienator.QtCore import QUntypedPropertyBinding

from tests.charon_test import CharonTest


class TestQUntypedPropertyBinding(CharonTest):
  """The functions of QUntypedPropertyBinding."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QUntypedPropertyBinding()
    self.other = QUntypedPropertyBinding()

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QUntypedPropertyBinding::isNull() const
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(other.isNull(), True)

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  QPropertyBindingError QUntypedPropertyBinding::error() const
    given = one.error()
    self.assertIs(type(given), QPropertyBindingError)
    given = other.error()
    self.assertIs(type(given), QPropertyBindingError)

  def test_value_meta_type(self) -> None:
    """What 'valueMetaType' answers."""
    one, other = self.one, self.other
    #  QMetaType QUntypedPropertyBinding::valueMetaType() const
    self.assertAnswer(one.valueMetaType(), QMetaType())
    self.assertAnswer(other.valueMetaType(), QMetaType())

  def test_made(self) -> None:
    """What a new QUntypedPropertyBinding answers."""
    one, other = self.one, self.other
    #  QUntypedPropertyBinding::QUntypedPropertyBinding()
    made = QUntypedPropertyBinding()
    #  QUntypedPropertyBinding::QUntypedPropertyBinding(const
    #      QUntypedPropertyBinding &other)
    made = QUntypedPropertyBinding(other)
    made = QUntypedPropertyBinding(one)
