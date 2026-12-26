"""
TestQFontVariableAxis asks each function of QFontVariableAxis what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QFontVariableAxis, QGuiApplication

from tests.charon_test import CharonTest


class TestQFontVariableAxis(CharonTest):
  """The functions of QFontVariableAxis."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFontVariableAxis()
    self.other = QFontVariableAxis()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QFontVariableAxis::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_minimum_value(self) -> None:
    """What 'minimumValue' answers."""
    one, other = self.one, self.other
    #  qreal QFontVariableAxis::minimumValue() const
    self.assertAnswer(one.minimumValue(), 0.0)
    self.assertAnswer(other.minimumValue(), 0.0)

  def test_maximum_value(self) -> None:
    """What 'maximumValue' answers."""
    one, other = self.one, self.other
    #  qreal QFontVariableAxis::maximumValue() const
    self.assertAnswer(one.maximumValue(), 0.0)
    self.assertAnswer(other.maximumValue(), 0.0)

  def test_default_value(self) -> None:
    """What 'defaultValue' answers."""
    one, other = self.one, self.other
    #  qreal QFontVariableAxis::defaultValue() const
    self.assertAnswer(one.defaultValue(), 0.0)
    self.assertAnswer(other.defaultValue(), 0.0)

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QFontVariableAxis::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_set_minimum_value(self) -> None:
    """What 'setMinimumValue' answers."""
    one, other = self.one, self.other
    #  void QFontVariableAxis::setMinimumValue(qreal minimumValue)
    one.setMinimumValue(1.5)
    self.assertAnswer(one.minimumValue(), 1.5)
    other.setMinimumValue(0.25)
    self.assertAnswer(other.minimumValue(), 0.25)

  def test_set_maximum_value(self) -> None:
    """What 'setMaximumValue' answers."""
    one, other = self.one, self.other
    #  void QFontVariableAxis::setMaximumValue(qreal maximumValue)
    one.setMaximumValue(1.5)
    self.assertAnswer(one.maximumValue(), 1.5)
    other.setMaximumValue(0.25)
    self.assertAnswer(other.maximumValue(), 0.25)

  def test_set_default_value(self) -> None:
    """What 'setDefaultValue' answers."""
    one, other = self.one, self.other
    #  void QFontVariableAxis::setDefaultValue(qreal defaultValue)
    one.setDefaultValue(1.5)
    self.assertAnswer(one.defaultValue(), 1.5)
    other.setDefaultValue(0.25)
    self.assertAnswer(other.defaultValue(), 0.25)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug debug, const QFontVariableAxis &axis)
    self.assertAnswer(
        self.debugged(one), '\x00\x00\x00\x00[0...0; default=0] ')
    self.assertAnswer(
        self.debugged(other), '\x00\x00\x00\x00[0...0; default=0] ')

  def test_made(self) -> None:
    """What a new QFontVariableAxis answers."""
    one, other = self.one, self.other
    #  QFontVariableAxis::QFontVariableAxis()
    made = QFontVariableAxis()
    #  QFontVariableAxis::QFontVariableAxis(const QFontVariableAxis &axis)
    made = QFontVariableAxis(other)
    made = QFontVariableAxis(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QFontVariableAxis::swap(QFontVariableAxis &other)
    one.swap(other)
    other.swap(one)
