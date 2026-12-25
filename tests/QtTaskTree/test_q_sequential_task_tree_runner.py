"""
TestQSequentialTaskTreeRunner asks each function of QSequentialTaskTreeRunner
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtTaskTree import QSequentialTaskTreeRunner

from tests.charon_test import CharonTest


class TestQSequentialTaskTreeRunner(CharonTest):
  """The functions of QSequentialTaskTreeRunner."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSequentialTaskTreeRunner()
    self.other = QSequentialTaskTreeRunner()

  def test_is_running(self) -> None:
    """What 'isRunning' answers."""
    one, other = self.one, self.other
    #  bool QtTaskTree::QSequentialTaskTreeRunner::isRunning() const
    self.assertAnswer(one.isRunning(), False)
    self.assertAnswer(other.isRunning(), False)

  def test_made(self) -> None:
    """What a new QSequentialTaskTreeRunner answers."""
    #  QtTaskTree::QSequentialTaskTreeRunner::QSequentialTaskTreeRunner()
    made = QSequentialTaskTreeRunner()

  def test_cancel(self) -> None:
    """What 'cancel' answers."""
    one, other = self.one, self.other
    #  void QtTaskTree::QSequentialTaskTreeRunner::cancel()
    one.cancel()
    other.cancel()

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  void QtTaskTree::QSequentialTaskTreeRunner::reset()
    one.reset()
    other.reset()

  def test_cancel_current(self) -> None:
    """What 'cancelCurrent' answers."""
    one, other = self.one, self.other
    #  void QtTaskTree::QSequentialTaskTreeRunner::cancelCurrent()
    one.cancelCurrent()
    other.cancelCurrent()

  def test_reset_current(self) -> None:
    """What 'resetCurrent' answers."""
    one, other = self.one, self.other
    #  void QtTaskTree::QSequentialTaskTreeRunner::resetCurrent()
    one.resetCurrent()
    other.resetCurrent()
