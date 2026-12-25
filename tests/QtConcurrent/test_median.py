"""
TestMedian asks each function of Median what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtConcurrent import Median

from tests.charon_test import CharonTest


class TestMedian(CharonTest):
  """The functions of Median."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = Median()
    self.other = Median()

  def test_is_median_valid(self) -> None:
    """What 'isMedianValid' answers."""
    one, other = self.one, self.other
    #  bool QtConcurrent::Median::isMedianValid() const
    self.assertAnswer(one.isMedianValid(), False)
    self.assertAnswer(other.isMedianValid(), False)

  def test_made(self) -> None:
    """What a new Median answers."""
    one, other = self.one, self.other
    #  QtConcurrent::Median::Median()
    made = Median()
    #  QtConcurrent::Median::Median(const QtConcurrent::Median &other)
    made = Median(other)
    made = Median(one)

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  void QtConcurrent::Median::reset()
    one.reset()
    other.reset()

  def test_add_value(self) -> None:
    """What 'addValue' answers."""
    one, other = self.one, self.other
    #  void QtConcurrent::Median::addValue(double value)
    one.addValue(1.5)
    other.addValue(0.25)

  def test_median(self) -> None:
    """What 'median' answers."""
    one, other = self.one, self.other
    #  double QtConcurrent::Median::median()
    self.assertAnswer(one.median(), 0.0)
    self.assertAnswer(other.median(), 0.0)
