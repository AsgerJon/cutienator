"""
TestQCanvasGradientStop asks each function of QCanvasGradientStop what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCanvasPainter import QCanvasGradientStop
from cutienator.QtCore import QByteArray
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQCanvasGradientStop(CharonTest):
  """The functions of QCanvasGradientStop."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCanvasGradientStop()
    self.other = QCanvasGradientStop()

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QCanvasGradientStop &lhs, const
    #      QCanvasGradientStop &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QCanvasGradientStop(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QCanvasGradientStop &lhs, const
    #      QCanvasGradientStop &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QCanvasGradientStop(), False)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug dbg, const QCanvasGradientStop &stop)
    self.assertAnswer(
        self.debugged(one), 'QCanvasGradientStop(0, QColor(Invalid)) ')
    self.assertAnswer(
        self.debugged(other), 'QCanvasGradientStop(0, QColor(Invalid)) ')
    #  QDataStream &operator<<(QDataStream &a0, const QCanvasGradientStop
    #      &a1)
    self.assertAnswer(
        self.written(one),
        QByteArray(
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\xff\xff\x00\x00\x00\x00'
            b'\x00\x00\x00\x00'))
    self.assertAnswer(
        self.written(other),
        QByteArray(
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\xff\xff\x00\x00\x00\x00'
            b'\x00\x00\x00\x00'))

  def test_made(self) -> None:
    """What a new QCanvasGradientStop answers."""
    one, other = self.one, self.other
    #  QCanvasGradientStop::QCanvasGradientStop()
    made = QCanvasGradientStop()
    #  QCanvasGradientStop::QCanvasGradientStop(const QCanvasGradientStop
    #      &other)
    made = QCanvasGradientStop(other)
    made = QCanvasGradientStop(one)
