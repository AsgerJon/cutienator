"""
TestQQmlScriptString asks each function of QQmlScriptString what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication
from cutienator.QtQml import QQmlScriptString

from tests.charon_test import CharonTest


class TestQQmlScriptString(CharonTest):
  """The functions of QQmlScriptString."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQmlScriptString()
    self.other = QQmlScriptString()

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QQmlScriptString::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_is_undefined_literal(self) -> None:
    """What 'isUndefinedLiteral' answers."""
    one, other = self.one, self.other
    #  bool QQmlScriptString::isUndefinedLiteral() const
    self.assertAnswer(one.isUndefinedLiteral(), False)
    self.assertAnswer(other.isUndefinedLiteral(), False)

  def test_is_null_literal(self) -> None:
    """What 'isNullLiteral' answers."""
    one, other = self.one, self.other
    #  bool QQmlScriptString::isNullLiteral() const
    self.assertAnswer(one.isNullLiteral(), False)
    self.assertAnswer(other.isNullLiteral(), False)

  def test_string_literal(self) -> None:
    """What 'stringLiteral' answers."""
    one, other = self.one, self.other
    #  QString QQmlScriptString::stringLiteral() const
    self.assertAnswer(one.stringLiteral(), '')
    self.assertAnswer(other.stringLiteral(), '')

  def test_number_literal(self) -> None:
    """What 'numberLiteral' answers."""
    one, other = self.one, self.other
    #  qreal QQmlScriptString::numberLiteral(bool *ok) const
    self.assertAnswer(one.numberLiteral(), (0.0, False))
    self.assertAnswer(other.numberLiteral(), (0.0, False))

  def test_boolean_literal(self) -> None:
    """What 'booleanLiteral' answers."""
    one, other = self.one, self.other
    #  bool QQmlScriptString::booleanLiteral(bool *ok) const
    self.assertAnswer(one.booleanLiteral(), (False, False))
    self.assertAnswer(other.booleanLiteral(), (False, False))
    self.assertAnswer(one.booleanLiteral(), (False, False))
    self.assertAnswer(other.booleanLiteral(), (False, False))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QQmlScriptString::operator==(const QQmlScriptString &a0) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QQmlScriptString(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QQmlScriptString::operator!=(const QQmlScriptString &a0) const
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QQmlScriptString(), False)

  def test_made(self) -> None:
    """What a new QQmlScriptString answers."""
    one, other = self.one, self.other
    #  QQmlScriptString::QQmlScriptString()
    made = QQmlScriptString()
    #  QQmlScriptString::QQmlScriptString(const QQmlScriptString &a0)
    made = QQmlScriptString(other)
    made = QQmlScriptString(one)
