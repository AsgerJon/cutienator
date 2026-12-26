"""
TestQCanvasBrush asks each function of QCanvasBrush what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCanvasPainter import QCanvasBrush
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQCanvasBrush(CharonTest):
  """The functions of QCanvasBrush."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCanvasBrush()
    self.other = QCanvasBrush()

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  BrushType QCanvasBrush::type() const
    self.assertAnswer(one.type(), QCanvasBrush.BrushType.Invalid)
    self.assertAnswer(other.type(), QCanvasBrush.BrushType.Invalid)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QCanvasBrush &lhs, const QCanvasBrush &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QCanvasBrush(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QCanvasBrush &lhs, const QCanvasBrush &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QCanvasBrush(), False)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug a0, const QCanvasBrush &a1)
    self.assertAnswer(
        self.debugged(one),
        'QCanvasBrush(QCanvasBrush::BrushType::Invalid) ')
    self.assertAnswer(
        self.debugged(other),
        'QCanvasBrush(QCanvasBrush::BrushType::Invalid) ')

  def test_made(self) -> None:
    """What a new QCanvasBrush answers."""
    one, other = self.one, self.other
    #  QCanvasBrush::QCanvasBrush()
    made = QCanvasBrush()
    #  QCanvasBrush::QCanvasBrush(const QCanvasBrush &brush)
    made = QCanvasBrush(other)
    made = QCanvasBrush(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCanvasBrush::swap(QCanvasBrush &other)
    one.swap(other)
    other.swap(one)
