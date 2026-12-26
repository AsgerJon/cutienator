"""
TestQPlaceRatings asks each function of QPlaceRatings what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QPlaceRatings

from tests.charon_test import CharonTest


class TestQPlaceRatings(CharonTest):
  """The functions of QPlaceRatings."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaceRatings()
    self.other = QPlaceRatings()

  def test_average(self) -> None:
    """What 'average' answers."""
    one, other = self.one, self.other
    #  qreal QPlaceRatings::average() const
    self.assertAnswer(one.average(), 0.0)
    self.assertAnswer(other.average(), 0.0)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QPlaceRatings::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_maximum(self) -> None:
    """What 'maximum' answers."""
    one, other = self.one, self.other
    #  qreal QPlaceRatings::maximum() const
    self.assertAnswer(one.maximum(), 0.0)
    self.assertAnswer(other.maximum(), 0.0)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QPlaceRatings::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_set_average(self) -> None:
    """What 'setAverage' answers."""
    one, other = self.one, self.other
    #  void QPlaceRatings::setAverage(qreal average)
    one.setAverage(1.5)
    self.assertAnswer(one.average(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    other.setAverage(0.25)
    self.assertAnswer(other.average(), 0.25)
    self.assertAnswer(other.isEmpty(), False)

  def test_set_count(self) -> None:
    """What 'setCount' answers."""
    one, other = self.one, self.other
    #  void QPlaceRatings::setCount(int count)
    one.setCount(2)
    self.assertAnswer(one.count(), 2)
    self.assertAnswer(one.isEmpty(), False)
    other.setCount(3)
    self.assertAnswer(other.count(), 3)
    self.assertAnswer(other.isEmpty(), False)

  def test_set_maximum(self) -> None:
    """What 'setMaximum' answers."""
    one, other = self.one, self.other
    #  void QPlaceRatings::setMaximum(qreal max)
    one.setMaximum(1.5)
    self.assertAnswer(one.maximum(), 1.5)
    self.assertAnswer(one.isEmpty(), False)
    other.setMaximum(0.25)
    self.assertAnswer(other.maximum(), 0.25)
    self.assertAnswer(other.isEmpty(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QPlaceRatings &lhs, const QPlaceRatings &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QPlaceRatings(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QPlaceRatings &lhs, const QPlaceRatings &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QPlaceRatings(), False)

  def test_made(self) -> None:
    """What a new QPlaceRatings answers."""
    one, other = self.one, self.other
    #  QPlaceRatings::QPlaceRatings()
    made = QPlaceRatings()
    #  QPlaceRatings::QPlaceRatings(const QPlaceRatings &other)
    made = QPlaceRatings(other)
    made = QPlaceRatings(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QPlaceRatings::swap(QPlaceRatings &other)
    one.swap(other)
    other.swap(one)
