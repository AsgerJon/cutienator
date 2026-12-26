"""
TestQCanvasCustomBrush asks each function of QCanvasCustomBrush what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCanvasPainter import QCanvasCustomBrush
from cutienator.QtCore import QByteArray
from cutienator.QtGui import QVector4D
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQCanvasCustomBrush(CharonTest):
  """The functions of QCanvasCustomBrush."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCanvasCustomBrush()
    self.other = QCanvasCustomBrush()

  def test_is_animation_running(self) -> None:
    """What 'isAnimationRunning' answers."""
    one, other = self.one, self.other
    #  bool QCanvasCustomBrush::isAnimationRunning() const
    self.assertAnswer(one.isAnimationRunning(), False)
    self.assertAnswer(other.isAnimationRunning(), False)

  def test_set_fragment_shader(self) -> None:
    """What 'setFragmentShader' answers."""
    one, other = self.one, self.other
    #  void QCanvasCustomBrush::setFragmentShader(const QString
    #      &fragmentShader)
    one.setFragmentShader('Hello World')
    other.setFragmentShader('abcdefgh')

  def test_set_vertex_shader(self) -> None:
    """What 'setVertexShader' answers."""
    one, other = self.one, self.other
    #  void QCanvasCustomBrush::setVertexShader(const QString &vertexShader)
    one.setVertexShader('Hello World')
    other.setVertexShader('abcdefgh')

  def test_set_animation_running(self) -> None:
    """What 'setAnimationRunning' answers."""
    one, other = self.one, self.other
    #  void QCanvasCustomBrush::setAnimationRunning(bool running)
    one.setAnimationRunning(True)
    self.assertAnswer(one.isAnimationRunning(), True)
    other.setAnimationRunning(False)

  def test_set_data1(self) -> None:
    """What 'setData1' answers."""
    one, other = self.one, self.other
    #  void QCanvasCustomBrush::setData1(const QVector4D &data)
    one.setData1(QVector4D(1.5, -2.0, 0.5, 2.0))
    other.setData1(QVector4D(0.25, 3.0, 1.0, 0.75))

  def test_set_data2(self) -> None:
    """What 'setData2' answers."""
    one, other = self.one, self.other
    #  void QCanvasCustomBrush::setData2(const QVector4D &data)
    one.setData2(QVector4D(1.5, -2.0, 0.5, 2.0))
    other.setData2(QVector4D(0.25, 3.0, 1.0, 0.75))

  def test_set_data3(self) -> None:
    """What 'setData3' answers."""
    one, other = self.one, self.other
    #  void QCanvasCustomBrush::setData3(const QVector4D &data)
    one.setData3(QVector4D(1.5, -2.0, 0.5, 2.0))
    other.setData3(QVector4D(0.25, 3.0, 1.0, 0.75))

  def test_set_data4(self) -> None:
    """What 'setData4' answers."""
    one, other = self.one, self.other
    #  void QCanvasCustomBrush::setData4(const QVector4D &data)
    one.setData4(QVector4D(1.5, -2.0, 0.5, 2.0))
    other.setData4(QVector4D(0.25, 3.0, 1.0, 0.75))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QCanvasCustomBrush &lhs, const
    #      QCanvasCustomBrush &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QCanvasCustomBrush(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QCanvasCustomBrush &lhs, const
    #      QCanvasCustomBrush &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QCanvasCustomBrush(), False)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, const QCanvasCustomBrush &a1)
    self.assertAnswer(
        self.written(one),
        QByteArray(
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00'))
    self.assertAnswer(
        self.written(other),
        QByteArray(
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00'))
    #  QDebug operator<<(QDebug a0, const QCanvasCustomBrush &a1)
    self.assertAnswer(self.debugged(one), 'QCanvasCustomBrush() ')
    self.assertAnswer(self.debugged(other), 'QCanvasCustomBrush() ')

  def test_made(self) -> None:
    """What a new QCanvasCustomBrush answers."""
    one, other = self.one, self.other
    #  QCanvasCustomBrush::QCanvasCustomBrush()
    made = QCanvasCustomBrush()
    #  QCanvasCustomBrush::QCanvasCustomBrush(const QCanvasCustomBrush &a0)
    made = QCanvasCustomBrush(other)
    made = QCanvasCustomBrush(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCanvasCustomBrush::swap(QCanvasCustomBrush &other)
    one.swap(other)
    other.swap(one)
