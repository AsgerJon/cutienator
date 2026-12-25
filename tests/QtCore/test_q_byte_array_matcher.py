"""
TestQByteArrayMatcher asks each function of QByteArrayMatcher what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QByteArrayMatcher, QByteArrayView

from tests.charon_test import CharonTest


class TestQByteArrayMatcher(CharonTest):
  """The functions of QByteArrayMatcher."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QByteArrayMatcher()
    self.other = QByteArrayMatcher()

  def test_index_in(self) -> None:
    """What 'indexIn' answers."""
    one, other = self.one, self.other
    #  qsizetype QByteArrayMatcher::indexIn(QByteArrayView data, qsizetype
    #      from) const
    self.assertAnswer(one.indexIn(QByteArrayView(b'Hello World'), 2), 2)
    self.assertAnswer(other.indexIn(QByteArrayView(b'abcdefgh'), 3), 3)
    self.assertAnswer(one.indexIn(QByteArrayView(b'Hello World')), 0)

  def test_pattern(self) -> None:
    """What 'pattern' answers."""
    one, other = self.one, self.other
    #  QByteArray QByteArrayMatcher::pattern() const
    self.assertAnswer(one.pattern(), QByteArray(b''))
    self.assertAnswer(other.pattern(), QByteArray(b''))

  def test_set_pattern(self) -> None:
    """What 'setPattern' answers."""
    one, other = self.one, self.other
    #  void QByteArrayMatcher::setPattern(const QByteArray &pattern)
    one.setPattern(QByteArray(b'Hello World'))
    self.assertAnswer(one.pattern(), QByteArray(b'Hello World'))
    other.setPattern(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.pattern(), QByteArray(b'abcdefgh'))

  def test_made(self) -> None:
    """What a new QByteArrayMatcher answers."""
    one, other = self.one, self.other
    #  QByteArrayMatcher::QByteArrayMatcher()
    made = QByteArrayMatcher()
    #  QByteArrayMatcher::QByteArrayMatcher(const QByteArray &pattern)
    made = QByteArrayMatcher(QByteArray(b'Hello World'))
    self.assertAnswer(made.pattern(), QByteArray(b'Hello World'))
    made = QByteArrayMatcher(QByteArray(b'abcdefgh'))
    self.assertAnswer(made.pattern(), QByteArray(b'abcdefgh'))
    #  QByteArrayMatcher::QByteArrayMatcher(QByteArrayView pattern)
    made = QByteArrayMatcher(QByteArrayView(b'Hello World'))
    self.assertAnswer(made.pattern(), QByteArray(b'Hello World'))
    made = QByteArrayMatcher(QByteArrayView(b'abcdefgh'))
    self.assertAnswer(made.pattern(), QByteArray(b'abcdefgh'))
    #  QByteArrayMatcher::QByteArrayMatcher(const QByteArrayMatcher &other)
    made = QByteArrayMatcher(other)
    made = QByteArrayMatcher(one)
