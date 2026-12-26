"""
TestQTextLength asks each function of QTextLength what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtGui import QGuiApplication, QTextLength

from tests.charon_test import CharonTest


class TestQTextLength(CharonTest):
  """The functions of QTextLength."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextLength(QTextLength.Type.FixedLength, 2.5)
    self.other = QTextLength(QTextLength.Type.PercentageLength, 40.0)
    self.empty = QTextLength()

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  Type QTextLength::type() const
    self.assertAnswer(one.type(), QTextLength.Type.FixedLength)
    self.assertAnswer(other.type(), QTextLength.Type.PercentageLength)
    self.assertAnswer(empty.type(), QTextLength.Type.VariableLength)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  qreal QTextLength::value(qreal maximumLength) const
    self.assertAnswer(one.value(1.5), 2.5)
    self.assertAnswer(other.value(0.25), 0.1)

  def test_raw_value(self) -> None:
    """What 'rawValue' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QTextLength::rawValue() const
    self.assertAnswer(one.rawValue(), 2.5)
    self.assertAnswer(other.rawValue(), 40.0)
    self.assertAnswer(empty.rawValue(), 0.0)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QTextLength::operator==(const QTextLength &other) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QTextLength(QTextLength.Type.FixedLength, 2.5), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QTextLength::operator!=(const QTextLength &other) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QTextLength(QTextLength.Type.FixedLength, 2.5), True)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, const QTextLength &a1)
    self.assertAnswer(
        self.written(one),
        QByteArray(b'\x00\x00\x00\x01@\x04\x00\x00\x00\x00\x00\x00'))
    self.assertAnswer(
        self.written(other),
        QByteArray(b'\x00\x00\x00\x02@D\x00\x00\x00\x00\x00\x00'))

  def test_made(self) -> None:
    """What a new QTextLength answers."""
    #  QTextLength::QTextLength()
    self.assertAnswer(QTextLength(), QTextLength(QTextLength.Type(0), 0.0))
    #  QTextLength::QTextLength(Type type, qreal value)
    self.assertAnswer(
        QTextLength(QTextLength.Type.FixedLength, 1.5),
        QTextLength(QTextLength.Type(1), 1.5))
    self.assertAnswer(
        QTextLength(QTextLength.Type.PercentageLength, 0.25),
        QTextLength(QTextLength.Type(2), 0.25))
    #  QTextLength::QTextLength(const QTextLength &other)
    self.assertAnswer(
        QTextLength(QTextLength(QTextLength.Type.PercentageLength, 40.0)),
        QTextLength(QTextLength.Type(2), 40.0))
    self.assertAnswer(
        QTextLength(QTextLength(QTextLength.Type.FixedLength, 2.5)),
        QTextLength(QTextLength.Type(1), 2.5))
