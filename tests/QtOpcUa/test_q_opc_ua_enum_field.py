"""
TestQOpcUaEnumField asks each function of QOpcUaEnumField what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaEnumField, QOpcUaLocalizedText

from tests.charon_test import CharonTest


class TestQOpcUaEnumField(CharonTest):
  """The functions of QOpcUaEnumField."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaEnumField()
    self.other = QOpcUaEnumField()

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  qint64 QOpcUaEnumField::value() const
    self.assertAnswer(one.value(), 0)
    self.assertAnswer(other.value(), 0)

  def test_display_name(self) -> None:
    """What 'displayName' answers."""
    one, other = self.one, self.other
    #  QOpcUaLocalizedText QOpcUaEnumField::displayName() const
    given = one.displayName()
    self.assertIs(type(given), QOpcUaLocalizedText)
    given = other.displayName()
    self.assertIs(type(given), QOpcUaLocalizedText)

  def test_description(self) -> None:
    """What 'description' answers."""
    one, other = self.one, self.other
    #  QOpcUaLocalizedText QOpcUaEnumField::description() const
    given = one.description()
    self.assertIs(type(given), QOpcUaLocalizedText)
    given = other.description()
    self.assertIs(type(given), QOpcUaLocalizedText)

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaEnumField::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QOpcUaEnumField::setValue(qint64 value)
    one.setValue(2)
    self.assertAnswer(one.value(), 2)
    other.setValue(3)
    self.assertAnswer(other.value(), 3)

  def test_set_display_name(self) -> None:
    """What 'setDisplayName' answers."""
    one, other = self.one, self.other
    #  void QOpcUaEnumField::setDisplayName(const QOpcUaLocalizedText
    #      &displayName)
    one.setDisplayName(QOpcUaLocalizedText('Hello World', 'abcdefgh'))
    other.setDisplayName(QOpcUaLocalizedText())

  def test_set_description(self) -> None:
    """What 'setDescription' answers."""
    one, other = self.one, self.other
    #  void QOpcUaEnumField::setDescription(const QOpcUaLocalizedText
    #      &description)
    one.setDescription(QOpcUaLocalizedText('Hello World', 'abcdefgh'))
    other.setDescription(QOpcUaLocalizedText())

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QOpcUaEnumField::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QOpcUaEnumField &lhs, const QOpcUaEnumField
    #      &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaEnumField(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QOpcUaEnumField &lhs, const QOpcUaEnumField
    #      &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QOpcUaEnumField(), False)

  def test_made(self) -> None:
    """What a new QOpcUaEnumField answers."""
    one, other = self.one, self.other
    #  QOpcUaEnumField::QOpcUaEnumField()
    made = QOpcUaEnumField()
    #  QOpcUaEnumField::QOpcUaEnumField(const QOpcUaEnumField &other)
    made = QOpcUaEnumField(other)
    made = QOpcUaEnumField(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QOpcUaEnumField::swap(QOpcUaEnumField &other)
    one.swap(other)
    other.swap(one)
