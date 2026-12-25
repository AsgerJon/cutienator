"""
TestQAnyStringView asks each function of QAnyStringView what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QAnyStringView, QByteArray, QChar
from cutienator.QtCore import QLatin1String, Qt

from tests.charon_test import CharonTest


class TestQAnyStringView(CharonTest):
  """The functions of QAnyStringView."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAnyStringView('Hello World')
    self.other = QAnyStringView('abcdefgh')

  def test_compare(self) -> None:
    """What 'compare' answers."""
    one, other = self.one, self.other
    #  int QAnyStringView::compare(QAnyStringView lhs, QAnyStringView rhs,
    #      Qt::CaseSensitivity cs)
    self.assertAnswer(
        self.sign(
            QAnyStringView.compare(
                other, other, Qt.CaseSensitivity.CaseSensitive)),
        0)
    self.assertAnswer(
        self.sign(
            QAnyStringView.compare(
                one, one, Qt.CaseSensitivity.CaseSensitive)),
        0)
    self.assertAnswer(self.sign(QAnyStringView.compare(other, other)), 0)

  def test_equal(self) -> None:
    """What 'equal' answers."""
    one, other = self.one, self.other
    #  bool QAnyStringView::equal(QAnyStringView lhs, QAnyStringView rhs)
    self.assertAnswer(QAnyStringView.equal(other, other), True)
    self.assertAnswer(QAnyStringView.equal(one, one), True)
    self.assertAnswer(QAnyStringView.equal(one, one), True)
    self.assertAnswer(QAnyStringView.equal('abcdefgh', 'x=1; y=2'), False)

  def test_mid(self) -> None:
    """What 'mid' answers."""
    one, other = self.one, self.other
    #  QAnyStringView QAnyStringView::mid(qsizetype pos, qsizetype n) const
    self.assertAnswer(one.mid(2, 3), 'llo')
    self.assertAnswer(other.mid(3, 5), 'defgh')
    self.assertAnswer(one.mid(2), 'llo World')

  def test_left(self) -> None:
    """What 'left' answers."""
    one, other = self.one, self.other
    #  QAnyStringView QAnyStringView::left(qsizetype n) const
    self.assertAnswer(one.left(2), 'He')
    self.assertAnswer(other.left(3), 'abc')

  def test_right(self) -> None:
    """What 'right' answers."""
    one, other = self.one, self.other
    #  QAnyStringView QAnyStringView::right(qsizetype n) const
    self.assertAnswer(one.right(2), 'ld')
    self.assertAnswer(other.right(3), 'fgh')

  def test_sliced(self) -> None:
    """What 'sliced' answers."""
    one, other = self.one, self.other
    #  QAnyStringView QAnyStringView::sliced(qsizetype pos) const
    self.assertAnswer(one.sliced(2), 'llo World')
    self.assertAnswer(other.sliced(3), 'defgh')
    #  QAnyStringView QAnyStringView::sliced(qsizetype pos, qsizetype n)
    #      const
    self.assertAnswer(one.sliced(2, 3), 'llo')
    self.assertAnswer(other.sliced(3, 5), 'defgh')

  def test_first(self) -> None:
    """What 'first' answers."""
    one, other = self.one, self.other
    #  QAnyStringView QAnyStringView::first(qsizetype n) const
    self.assertAnswer(one.first(2), 'He')
    self.assertAnswer(other.first(3), 'abc')

  def test_last(self) -> None:
    """What 'last' answers."""
    one, other = self.one, self.other
    #  QAnyStringView QAnyStringView::last(qsizetype n) const
    self.assertAnswer(one.last(2), 'ld')
    self.assertAnswer(other.last(3), 'fgh')

  def test_chopped(self) -> None:
    """What 'chopped' answers."""
    one, other = self.one, self.other
    #  QAnyStringView QAnyStringView::chopped(qsizetype n) const
    self.assertAnswer(one.chopped(2), 'Hello Wor')
    self.assertAnswer(other.chopped(3), 'abcde')

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QAnyStringView::toString() const
    self.assertAnswer(one.toString(), 'Hello World')
    self.assertAnswer(other.toString(), 'abcdefgh')

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  qsizetype QAnyStringView::size() const
    self.assertAnswer(one.size(), 11)
    self.assertAnswer(other.size(), 8)

  def test_front(self) -> None:
    """What 'front' answers."""
    one, other = self.one, self.other
    #  QChar QAnyStringView::front() const
    self.assertAnswer(one.front(), QChar('H'))
    self.assertAnswer(other.front(), QChar('a'))

  def test_back(self) -> None:
    """What 'back' answers."""
    one, other = self.one, self.other
    #  QChar QAnyStringView::back() const
    self.assertAnswer(one.back(), QChar('d'))
    self.assertAnswer(other.back(), QChar('h'))

  def test_empty(self) -> None:
    """What 'empty' answers."""
    one, other = self.one, self.other
    #  bool QAnyStringView::empty() const
    self.assertAnswer(one.empty(), False)
    self.assertAnswer(other.empty(), False)

  def test_size_bytes(self) -> None:
    """What 'size_bytes' answers."""
    one, other = self.one, self.other
    #  qsizetype QAnyStringView::size_bytes() const
    self.assertAnswer(one.size_bytes(), 22)
    self.assertAnswer(other.size_bytes(), 16)

  def test_max_size(self) -> None:
    """What 'max_size' answers."""
    one, other = self.one, self.other
    #  qsizetype QAnyStringView::max_size() const
    self.assertAnswer(one.max_size(), 4611686018427387902)
    self.assertAnswer(other.max_size(), 4611686018427387902)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QAnyStringView::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QAnyStringView::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), False)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  qsizetype QAnyStringView::length() const
    self.assertAnswer(one.length(), 11)
    self.assertAnswer(other.length(), 8)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QAnyStringView &lhs, const QAnyStringView &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == 'abcdefgh', True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QAnyStringView &lhs, const QAnyStringView &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != 'abcdefgh', False)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QAnyStringView &lhs, const QAnyStringView &rhs)
    self.assertAnswer(one < other, True)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < 'abcdefgh', False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const QAnyStringView &lhs, const QAnyStringView &rhs)
    self.assertAnswer(one > other, False)
    self.assertAnswer(other > one, True)
    self.assertAnswer(one > one, False)
    self.assertAnswer(other > 'abcdefgh', False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const QAnyStringView &lhs, const QAnyStringView &rhs)
    self.assertAnswer(one <= other, True)
    self.assertAnswer(other <= one, False)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(other <= 'abcdefgh', True)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const QAnyStringView &lhs, const QAnyStringView &rhs)
    self.assertAnswer(one >= other, False)
    self.assertAnswer(other >= one, True)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(other >= 'abcdefgh', True)

  def test_made(self) -> None:
    """What a new QAnyStringView answers."""
    #  QAnyStringView::QAnyStringView()
    made = QAnyStringView()
    self.assertAnswer(made.toString(), '')
    self.assertAnswer(made.size(), 0)
    self.assertAnswer(made.empty(), True)
    self.assertAnswer(made.size_bytes(), 0)
    self.assertAnswer(made.max_size(), 9223372036854775806)
    self.assertAnswer(made.isNull(), True)
    self.assertAnswer(made.isEmpty(), True)
    self.assertAnswer(made.length(), 0)
    #  QAnyStringView::QAnyStringView(const QByteArray &str)
    made = QAnyStringView(QByteArray(b'Hello World'))
    self.assertAnswer(made.size_bytes(), 11)
    self.assertAnswer(made.max_size(), 9223372036854775806)
    made = QAnyStringView(QByteArray(b'abcdefgh'))
    self.assertAnswer(made.toString(), 'abcdefgh')
    self.assertAnswer(made.size(), 8)
    self.assertAnswer(made.front(), QChar('a'))
    self.assertAnswer(made.back(), QChar('h'))
    self.assertAnswer(made.size_bytes(), 8)
    self.assertAnswer(made.max_size(), 9223372036854775806)
    self.assertAnswer(made.length(), 8)
    #  QAnyStringView::QAnyStringView(QLatin1StringView str)
    made = QAnyStringView(QLatin1String('Hello World'))
    self.assertAnswer(made.size_bytes(), 11)
    self.assertAnswer(made.max_size(), 9223372036854775806)
    made = QAnyStringView(QLatin1String('abcdefgh'))
    self.assertAnswer(made.toString(), 'abcdefgh')
    self.assertAnswer(made.size(), 8)
    self.assertAnswer(made.front(), QChar('a'))
    self.assertAnswer(made.back(), QChar('h'))
    self.assertAnswer(made.size_bytes(), 8)
    self.assertAnswer(made.max_size(), 9223372036854775806)
    self.assertAnswer(made.length(), 8)

  def test_slice(self) -> None:
    """What 'slice' answers."""
    one, other = self.one, self.other
    #  QAnyStringView &QAnyStringView::slice(qsizetype pos)
    self.assertAnswer(one.slice(2), QAnyStringView('llo World'))
    self.assertAnswer(one.toString(), 'llo World')
    self.assertAnswer(one.size(), 9)
    self.assertAnswer(one.front(), QChar('l'))
    self.assertAnswer(one.size_bytes(), 18)
    self.assertAnswer(one.length(), 9)
    self.assertAnswer(other.slice(3), QAnyStringView('defgh'))
    self.assertAnswer(other.toString(), 'defgh')
    self.assertAnswer(other.size(), 5)
    self.assertAnswer(other.front(), QChar('d'))
    self.assertAnswer(other.size_bytes(), 10)
    self.assertAnswer(other.length(), 5)
    #  QAnyStringView &QAnyStringView::slice(qsizetype pos, qsizetype n)
    self.assertAnswer(one.slice(2, 3), QAnyStringView('o W'))
    self.assertAnswer(one.toString(), 'o W')
    self.assertAnswer(one.size(), 3)
    self.assertAnswer(one.front(), QChar('o'))
    self.assertAnswer(one.back(), QChar('W'))
    self.assertAnswer(one.size_bytes(), 6)
    self.assertAnswer(one.length(), 3)

  def test_truncate(self) -> None:
    """What 'truncate' answers."""
    one, other = self.one, self.other
    #  void QAnyStringView::truncate(qsizetype n)
    one.truncate(2)
    self.assertAnswer(one.toString(), 'He')
    self.assertAnswer(one.size(), 2)
    self.assertAnswer(one.back(), QChar('e'))
    self.assertAnswer(one.size_bytes(), 4)
    self.assertAnswer(one.length(), 2)
    other.truncate(3)
    self.assertAnswer(other.toString(), 'abc')
    self.assertAnswer(other.size(), 3)
    self.assertAnswer(other.back(), QChar('c'))
    self.assertAnswer(other.size_bytes(), 6)
    self.assertAnswer(other.length(), 3)

  def test_chop(self) -> None:
    """What 'chop' answers."""
    one, other = self.one, self.other
    #  void QAnyStringView::chop(qsizetype n)
    one.chop(2)
    self.assertAnswer(one.toString(), 'Hello Wor')
    self.assertAnswer(one.size(), 9)
    self.assertAnswer(one.back(), QChar('r'))
    self.assertAnswer(one.size_bytes(), 18)
    self.assertAnswer(one.length(), 9)
    other.chop(3)
    self.assertAnswer(other.toString(), 'abcde')
    self.assertAnswer(other.size(), 5)
    self.assertAnswer(other.back(), QChar('e'))
    self.assertAnswer(other.size_bytes(), 10)
    self.assertAnswer(other.length(), 5)
