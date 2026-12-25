"""
TestQSingleTaskTreeRunner asks each function of QSingleTaskTreeRunner what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtTaskTree import QSingleTaskTreeRunner

from tests.charon_test import CharonTest


class TestQSingleTaskTreeRunner(CharonTest):
  """The functions of QSingleTaskTreeRunner."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSingleTaskTreeRunner()
    self.other = QSingleTaskTreeRunner()

  def test_is_running(self) -> None:
    """What 'isRunning' answers."""
    one, other = self.one, self.other
    #  bool QtTaskTree::QSingleTaskTreeRunner::isRunning() const
    self.assertAnswer(one.isRunning(), False)
    self.assertAnswer(other.isRunning(), False)

  def test_made(self) -> None:
    """What a new QSingleTaskTreeRunner answers."""
    #  QtTaskTree::QSingleTaskTreeRunner::QSingleTaskTreeRunner()
    made = QSingleTaskTreeRunner()

  def test_cancel(self) -> None:
    """What 'cancel' answers."""
    one, other = self.one, self.other
    #  void QtTaskTree::QSingleTaskTreeRunner::cancel()
    one.cancel()
    other.cancel()

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  void QtTaskTree::QSingleTaskTreeRunner::reset()
    one.reset()
    other.reset()
