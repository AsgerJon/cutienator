"""
TestQPropertyBindingError asks each function of QPropertyBindingError what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPropertyBindingError

from tests.charon_test import CharonTest


class TestQPropertyBindingError(CharonTest):
  """The functions of QPropertyBindingError."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPropertyBindingError(
        QPropertyBindingError.Type.BindingLoop, 'Hello World')
    self.other = QPropertyBindingError()

  def test_has_error(self) -> None:
    """What 'hasError' answers."""
    one, other = self.one, self.other
    #  bool QPropertyBindingError::hasError() const
    self.assertAnswer(one.hasError(), True)
    self.assertAnswer(other.hasError(), False)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  Type QPropertyBindingError::type() const
    self.assertAnswer(one.type(), QPropertyBindingError.Type.BindingLoop)
    self.assertAnswer(other.type(), QPropertyBindingError.Type.NoError)

  def test_description(self) -> None:
    """What 'description' answers."""
    one, other = self.one, self.other
    #  QString QPropertyBindingError::description() const
    self.assertAnswer(one.description(), 'Hello World')
    self.assertAnswer(other.description(), '')

  def test_made(self) -> None:
    """What a new QPropertyBindingError answers."""
    one, other = self.one, self.other
    #  QPropertyBindingError::QPropertyBindingError()
    made = QPropertyBindingError()
    self.assertAnswer(made.hasError(), False)
    self.assertAnswer(made.type(), QPropertyBindingError.Type.NoError)
    self.assertAnswer(made.description(), '')
    #  QPropertyBindingError::QPropertyBindingError(Type type, const QString
    #      &description)
    made = QPropertyBindingError(
        QPropertyBindingError.Type.BindingLoop, 'Hello World')
    made = QPropertyBindingError(
        QPropertyBindingError.Type.UnknownError, 'abcdefgh')
    self.assertAnswer(made.type(), QPropertyBindingError.Type.UnknownError)
    self.assertAnswer(made.description(), 'abcdefgh')
    made = QPropertyBindingError(QPropertyBindingError.Type.BindingLoop)
    self.assertAnswer(made.description(), '')
    #  QPropertyBindingError::QPropertyBindingError(const
    #      QPropertyBindingError &other)
    made = QPropertyBindingError(other)
    self.assertAnswer(made.hasError(), False)
    self.assertAnswer(made.type(), QPropertyBindingError.Type.NoError)
    self.assertAnswer(made.description(), '')
    made = QPropertyBindingError(one)
