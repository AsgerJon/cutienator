"""
TestQVersionNumber asks each function of QVersionNumber what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QVersionNumber

from tests.charon_test import CharonTest


class TestQVersionNumber(CharonTest):
  """The functions of QVersionNumber."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVersionNumber(6, 12, 1)
    self.other = QVersionNumber(6, 2)
    self.empty = QVersionNumber()

  def test_compare(self) -> None:
    """What 'compare' answers."""
    #  int QVersionNumber::compare(const QVersionNumber &v1, const
    #      QVersionNumber &v2)
    self.assertAnswer(
        self.sign(
            QVersionNumber.compare(
                QVersionNumber(6, 2), QVersionNumber(7, 0, 3))),
        -1)
    self.assertAnswer(
        self.sign(
            QVersionNumber.compare(
                QVersionNumber(7, 0, 3), QVersionNumber(6, 12, 1))),
        1)

  def test_common_prefix(self) -> None:
    """What 'commonPrefix' answers."""
    #  QVersionNumber QVersionNumber::commonPrefix(const QVersionNumber &v1,
    #      const QVersionNumber &v2)
    self.assertAnswer(
        QVersionNumber.commonPrefix(
            QVersionNumber(6, 2), QVersionNumber(7, 0, 3)),
        QVersionNumber())
    self.assertAnswer(
        QVersionNumber.commonPrefix(
            QVersionNumber(7, 0, 3), QVersionNumber(6, 12, 1)),
        QVersionNumber())

  def test_from_string(self) -> None:
    """What 'fromString' answers."""
    #  QVersionNumber QVersionNumber::fromString(QAnyStringView string,
    #      qsizetype *suffixIndex)
    self.assertAnswer(
        QVersionNumber.fromString('Hello World'), (QVersionNumber(), 0))
    self.assertAnswer(
        QVersionNumber.fromString('abcdefgh'), (QVersionNumber(), 0))

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QVersionNumber::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_is_normalized(self) -> None:
    """What 'isNormalized' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QVersionNumber::isNormalized() const
    self.assertAnswer(one.isNormalized(), True)
    self.assertAnswer(other.isNormalized(), True)
    self.assertAnswer(empty.isNormalized(), True)

  def test_major_version(self) -> None:
    """What 'majorVersion' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QVersionNumber::majorVersion() const
    self.assertAnswer(one.majorVersion(), 6)
    self.assertAnswer(other.majorVersion(), 6)
    self.assertAnswer(empty.majorVersion(), 0)

  def test_minor_version(self) -> None:
    """What 'minorVersion' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QVersionNumber::minorVersion() const
    self.assertAnswer(one.minorVersion(), 12)
    self.assertAnswer(other.minorVersion(), 2)
    self.assertAnswer(empty.minorVersion(), 0)

  def test_micro_version(self) -> None:
    """What 'microVersion' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QVersionNumber::microVersion() const
    self.assertAnswer(one.microVersion(), 1)
    self.assertAnswer(other.microVersion(), 0)
    self.assertAnswer(empty.microVersion(), 0)

  def test_normalized(self) -> None:
    """What 'normalized' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QVersionNumber QVersionNumber::normalized() const
    self.assertAnswer(one.normalized(), QVersionNumber([6, 12, 1]))
    self.assertAnswer(other.normalized(), QVersionNumber([6, 2]))
    self.assertAnswer(empty.normalized(), QVersionNumber())

  def test_segments(self) -> None:
    """What 'segments' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QList<int> QVersionNumber::segments() const
    self.assertAnswer(one.segments(), QList[int]([6, 12, 1]))
    self.assertAnswer(other.segments(), QList[int]([6, 2]))
    self.assertAnswer(empty.segments(), QList[int]([]))

  def test_segment_at(self) -> None:
    """What 'segmentAt' answers."""
    one, other = self.one, self.other
    #  int QVersionNumber::segmentAt(qsizetype index) const
    self.assertAnswer(one.segmentAt(2), 1)
    self.assertAnswer(other.segmentAt(3), 0)

  def test_segment_count(self) -> None:
    """What 'segmentCount' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QVersionNumber::segmentCount() const
    self.assertAnswer(one.segmentCount(), 3)
    self.assertAnswer(other.segmentCount(), 2)
    self.assertAnswer(empty.segmentCount(), 0)

  def test_is_prefix_of(self) -> None:
    """What 'isPrefixOf' answers."""
    one, other = self.one, self.other
    #  bool QVersionNumber::isPrefixOf(const QVersionNumber &other) const
    self.assertAnswer(one.isPrefixOf(other), False)
    self.assertAnswer(other.isPrefixOf(one), False)
    self.assertAnswer(one.isPrefixOf(one), True)
    self.assertAnswer(other.isPrefixOf(QVersionNumber(6, 2)), True)

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QString QVersionNumber::toString() const
    self.assertAnswer(one.toString(), '6.12.1')
    self.assertAnswer(other.toString(), '6.2')
    self.assertAnswer(empty.toString(), '')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QVersionNumber &lhs, const QVersionNumber &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QVersionNumber(6, 2), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QVersionNumber &lhs, const QVersionNumber &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QVersionNumber(6, 2), False)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QVersionNumber &lhs, const QVersionNumber &rhs)
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, True)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QVersionNumber(6, 2), False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const QVersionNumber &lhs, const QVersionNumber &rhs)
    self.assertAnswer(one > other, True)
    self.assertAnswer(other > one, False)
    self.assertAnswer(one > one, False)
    self.assertAnswer(other > QVersionNumber(6, 2), False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const QVersionNumber &lhs, const QVersionNumber &rhs)
    self.assertAnswer(one <= other, False)
    self.assertAnswer(other <= one, True)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(other <= QVersionNumber(6, 2), True)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const QVersionNumber &lhs, const QVersionNumber &rhs)
    self.assertAnswer(one >= other, True)
    self.assertAnswer(other >= one, False)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(other >= QVersionNumber(6, 2), True)

  def test_made(self) -> None:
    """What a new QVersionNumber answers."""
    #  QVersionNumber::QVersionNumber()
    self.assertAnswer(QVersionNumber(), QVersionNumber())
    #  QVersionNumber::QVersionNumber(int maj)
    self.assertAnswer(QVersionNumber(2), QVersionNumber([2]))
    self.assertAnswer(QVersionNumber(3), QVersionNumber([3]))
    #  QVersionNumber::QVersionNumber(int maj, int min)
    self.assertAnswer(QVersionNumber(2, 3), QVersionNumber([2, 3]))
    self.assertAnswer(QVersionNumber(3, 5), QVersionNumber([3, 5]))
    #  QVersionNumber::QVersionNumber(int maj, int min, int mic)
    self.assertAnswer(QVersionNumber(2, 3, 5), QVersionNumber([2, 3, 5]))
    self.assertAnswer(QVersionNumber(3, 5, 7), QVersionNumber([3, 5, 7]))
    #  QVersionNumber::QVersionNumber(const QVersionNumber &other)
    self.assertAnswer(
        QVersionNumber(QVersionNumber(6, 2)), QVersionNumber([6, 2]))
    self.assertAnswer(
        QVersionNumber(QVersionNumber(7, 0, 3)), QVersionNumber([7, 0, 3]))
    #  QVersionNumber::QVersionNumber(const QList<int> &seg)
    self.assertAnswer(
        QVersionNumber(QList[int]([2, 3, 5, 7, 2, 3, 5, 7])),
        QVersionNumber([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(
        QVersionNumber(QList[int]([3, 5, 7, 2, 3, 5, 7, 2])),
        QVersionNumber([3, 5, 7, 2, 3, 5, 7, 2]))
