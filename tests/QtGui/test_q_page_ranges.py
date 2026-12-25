"""
TestQPageRanges asks each function of QPageRanges what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QPageRanges

from tests.charon_test import CharonTest


class TestQPageRanges(CharonTest):
  """The functions of QPageRanges."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPageRanges.fromString('1-3,5')
    self.other = QPageRanges.fromString('2,7-9')
    self.empty = QPageRanges()

  def test_from_string(self) -> None:
    """What 'fromString' answers."""
    #  QPageRanges QPageRanges::fromString(const QString &ranges)
    self.assertAnswer(QPageRanges.fromString('Hello World'), QPageRanges())
    self.assertAnswer(QPageRanges.fromString('abcdefgh'), QPageRanges())

  def test_to_range_list(self) -> None:
    """What 'toRangeList' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QList<Range> QPageRanges::toRangeList() const
    self.assertEqual(len(one.toRangeList()), 2)
    self.assertEqual(len(other.toRangeList()), 2)
    self.assertEqual(len(empty.toRangeList()), 0)

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QString QPageRanges::toString() const
    self.assertAnswer(one.toString(), '1-3,5')
    self.assertAnswer(other.toString(), '2,7-9')
    self.assertAnswer(empty.toString(), '')

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QPageRanges::contains(int pageNumber) const
    self.assertAnswer(one.contains(2), True)
    self.assertAnswer(other.contains(3), False)
    self.assertAnswer(one.contains(5), True)
    self.assertAnswer(other.contains(7), True)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QPageRanges::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(empty.isEmpty(), True)

  def test_first_page(self) -> None:
    """What 'firstPage' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QPageRanges::firstPage() const
    self.assertAnswer(one.firstPage(), 1)
    self.assertAnswer(other.firstPage(), 2)
    self.assertAnswer(empty.firstPage(), 0)

  def test_last_page(self) -> None:
    """What 'lastPage' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QPageRanges::lastPage() const
    self.assertAnswer(one.lastPage(), 5)
    self.assertAnswer(other.lastPage(), 9)
    self.assertAnswer(empty.lastPage(), 0)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QPageRanges &lhs, const QPageRanges &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QPageRanges.fromString('1-3,5'), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QPageRanges &lhs, const QPageRanges &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QPageRanges.fromString('1-3,5'), True)

  def test_made(self) -> None:
    """What a new QPageRanges answers."""
    #  QPageRanges::QPageRanges()
    self.assertAnswer(QPageRanges(), QPageRanges())
    #  QPageRanges::QPageRanges(const QPageRanges &other)
    self.assertAnswer(
        QPageRanges(QPageRanges.fromString('2,7-9')),
        QPageRanges.fromString('2,7-9'))
    self.assertAnswer(
        QPageRanges(QPageRanges.fromString('1-3,5')),
        QPageRanges.fromString('1-3,5'))

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QPageRanges::swap(QPageRanges &other)
    given = QPageRanges.fromString('1-3,5')
    one.swap(given)
    self.assertAnswer(one, QPageRanges.fromString('1-3,5'))
    self.assertAnswer(given, QPageRanges.fromString('1-3,5'))
    given = QPageRanges.fromString('2,7-9')
    other.swap(given)
    self.assertAnswer(other, QPageRanges.fromString('2,7-9'))
    self.assertAnswer(given, QPageRanges.fromString('2,7-9'))

  def test_add_page(self) -> None:
    """What 'addPage' answers."""
    one, other = self.one, self.other
    #  void QPageRanges::addPage(int pageNumber)
    one.addPage(2)
    self.assertAnswer(one, QPageRanges.fromString('1-3,5'))
    other.addPage(3)
    self.assertAnswer(other, QPageRanges.fromString('2-3,7-9'))

  def test_add_range(self) -> None:
    """What 'addRange' answers."""
    one, other = self.one, self.other
    #  void QPageRanges::addRange(int from, int to)
    one.addRange(2, 3)
    self.assertAnswer(one, QPageRanges.fromString('1-3,5'))
    other.addRange(3, 5)
    self.assertAnswer(other, QPageRanges.fromString('2-5,7-9'))

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QPageRanges::clear()
    one.clear()
    self.assertAnswer(one, QPageRanges())
    other.clear()
    self.assertAnswer(other, QPageRanges())
    empty.clear()
    self.assertAnswer(empty, QPageRanges())

  def test_detach(self) -> None:
    """What 'detach' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QPageRanges::detach()
    one.detach()
    self.assertAnswer(one, QPageRanges.fromString('1-3,5'))
    other.detach()
    self.assertAnswer(other, QPageRanges.fromString('2,7-9'))
    empty.detach()
