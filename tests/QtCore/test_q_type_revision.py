"""
TestQTypeRevision asks each function of QTypeRevision what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QTypeRevision

from tests.charon_test import CharonTest


class TestQTypeRevision(CharonTest):
  """The functions of QTypeRevision."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTypeRevision()
    self.other = QTypeRevision()

  def test_zero(self) -> None:
    """What 'zero' answers."""
    #  QTypeRevision QTypeRevision::zero()
    given = QTypeRevision.zero()
    self.assertIs(type(given), QTypeRevision)
    self.assertAnswer(given.hasMajorVersion(), True)
    self.assertAnswer(given.majorVersion(), 0)
    self.assertAnswer(given.hasMinorVersion(), True)
    self.assertAnswer(given.minorVersion(), 0)
    self.assertAnswer(given.isValid(), True)

  def test_has_major_version(self) -> None:
    """What 'hasMajorVersion' answers."""
    one, other = self.one, self.other
    #  bool QTypeRevision::hasMajorVersion() const
    self.assertAnswer(one.hasMajorVersion(), False)
    self.assertAnswer(other.hasMajorVersion(), False)

  def test_major_version(self) -> None:
    """What 'majorVersion' answers."""
    one, other = self.one, self.other
    #  quint8 QTypeRevision::majorVersion() const
    self.assertAnswer(one.majorVersion(), 255)
    self.assertAnswer(other.majorVersion(), 255)

  def test_has_minor_version(self) -> None:
    """What 'hasMinorVersion' answers."""
    one, other = self.one, self.other
    #  bool QTypeRevision::hasMinorVersion() const
    self.assertAnswer(one.hasMinorVersion(), False)
    self.assertAnswer(other.hasMinorVersion(), False)

  def test_minor_version(self) -> None:
    """What 'minorVersion' answers."""
    one, other = self.one, self.other
    #  quint8 QTypeRevision::minorVersion() const
    self.assertAnswer(one.minorVersion(), 255)
    self.assertAnswer(other.minorVersion(), 255)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QTypeRevision::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QTypeRevision &lhs, const QTypeRevision &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QTypeRevision(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QTypeRevision &lhs, const QTypeRevision &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QTypeRevision(), False)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QTypeRevision &lhs, const QTypeRevision &rhs)
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QTypeRevision(), False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const QTypeRevision &lhs, const QTypeRevision &rhs)
    self.assertAnswer(one > other, False)
    self.assertAnswer(other > one, False)
    self.assertAnswer(one > one, False)
    self.assertAnswer(other > QTypeRevision(), False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const QTypeRevision &lhs, const QTypeRevision &rhs)
    self.assertAnswer(one <= other, True)
    self.assertAnswer(other <= one, True)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(other <= QTypeRevision(), True)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const QTypeRevision &lhs, const QTypeRevision &rhs)
    self.assertAnswer(one >= other, True)
    self.assertAnswer(other >= one, True)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(other >= QTypeRevision(), True)

  def test_made(self) -> None:
    """What a new QTypeRevision answers."""
    one, other = self.one, self.other
    #  QTypeRevision::QTypeRevision()
    made = QTypeRevision()
    #  QTypeRevision::QTypeRevision(const QTypeRevision &other)
    made = QTypeRevision(other)
    made = QTypeRevision(one)
