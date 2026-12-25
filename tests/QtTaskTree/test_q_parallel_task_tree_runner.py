"""
TestQParallelTaskTreeRunner asks each function of QParallelTaskTreeRunner
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtTaskTree import QParallelTaskTreeRunner

from tests.charon_test import CharonTest


class TestQParallelTaskTreeRunner(CharonTest):
  """The functions of QParallelTaskTreeRunner."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QParallelTaskTreeRunner()
    self.other = QParallelTaskTreeRunner()

  def test_is_running(self) -> None:
    """What 'isRunning' answers."""
    one, other = self.one, self.other
    #  bool QtTaskTree::QParallelTaskTreeRunner::isRunning() const
    self.assertAnswer(one.isRunning(), False)
    self.assertAnswer(other.isRunning(), False)

  def test_made(self) -> None:
    """What a new QParallelTaskTreeRunner answers."""
    #  QtTaskTree::QParallelTaskTreeRunner::QParallelTaskTreeRunner()
    made = QParallelTaskTreeRunner()

  def test_cancel(self) -> None:
    """What 'cancel' answers."""
    one, other = self.one, self.other
    #  void QtTaskTree::QParallelTaskTreeRunner::cancel()
    one.cancel()
    other.cancel()

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  void QtTaskTree::QParallelTaskTreeRunner::reset()
    one.reset()
    other.reset()
