"""
TestQShaderVersion asks each function of QShaderVersion what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QShaderVersion

from tests.charon_test import CharonTest


class TestQShaderVersion(CharonTest):
  """The functions of QShaderVersion."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QShaderVersion(2, QShaderVersion.Flags.GlslEs)
    self.other = QShaderVersion()

  def test_version(self) -> None:
    """What 'version' answers."""
    one, other = self.one, self.other
    #  int QShaderVersion::version() const
    self.assertAnswer(one.version(), 2)
    self.assertAnswer(other.version(), 100)

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Flags QShaderVersion::flags() const
    self.assertAnswer(one.flags(), QShaderVersion.Flags.GlslEs)
    self.assertAnswer(other.flags(), QShaderVersion.Flags(0))

  def test_set_version(self) -> None:
    """What 'setVersion' answers."""
    one, other = self.one, self.other
    #  void QShaderVersion::setVersion(int v)
    one.setVersion(2)
    other.setVersion(3)
    self.assertAnswer(other.version(), 3)

  def test_set_flags(self) -> None:
    """What 'setFlags' answers."""
    one, other = self.one, self.other
    #  void QShaderVersion::setFlags(Flags f)
    one.setFlags(QShaderVersion.Flags.GlslEs)
    other.setFlags(QShaderVersion.Flags.GlslEs)
    self.assertAnswer(other.flags(), QShaderVersion.Flags.GlslEs)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QShaderVersion &lhs, const QShaderVersion &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QShaderVersion(2, QShaderVersion.Flags.GlslEs), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QShaderVersion &lhs, const QShaderVersion &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QShaderVersion(2, QShaderVersion.Flags.GlslEs), True)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QShaderVersion &lhs, const QShaderVersion &rhs)
    self.assertAnswer(one < other, True)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(
        other < QShaderVersion(2, QShaderVersion.Flags.GlslEs), False)

  def test_made(self) -> None:
    """What a new QShaderVersion answers."""
    one, other = self.one, self.other
    #  QShaderVersion::QShaderVersion()
    made = QShaderVersion()
    self.assertAnswer(made.version(), 100)
    self.assertAnswer(made.flags(), QShaderVersion.Flags(0))
    #  QShaderVersion::QShaderVersion(int v, Flags f)
    made = QShaderVersion(2, QShaderVersion.Flags.GlslEs)
    made = QShaderVersion(3, QShaderVersion.Flags.GlslEs)
    self.assertAnswer(made.version(), 3)
    made = QShaderVersion(2)
    self.assertAnswer(made.flags(), QShaderVersion.Flags(0))
    #  QShaderVersion::QShaderVersion(const QShaderVersion &other)
    made = QShaderVersion(other)
    self.assertAnswer(made.version(), 100)
    self.assertAnswer(made.flags(), QShaderVersion.Flags(0))
    made = QShaderVersion(one)
