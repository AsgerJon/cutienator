"""
TestQCanvasPath asks each function of QCanvasPath what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCanvasPainter import QCanvasPainter, QCanvasPath
from cutienator.QtCore import QPointF, QRectF
from cutienator.QtGui import QPainterPath, QTransform
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQCanvasPath(CharonTest):
  """The functions of QCanvasPath."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCanvasPath(2, 3)
    self.other = QCanvasPath()

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QCanvasPath::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_commands_size(self) -> None:
    """What 'commandsSize' answers."""
    one, other = self.one, self.other
    #  qsizetype QCanvasPath::commandsSize() const
    self.assertAnswer(one.commandsSize(), 0)
    self.assertAnswer(other.commandsSize(), 0)

  def test_commands_data_size(self) -> None:
    """What 'commandsDataSize' answers."""
    one, other = self.one, self.other
    #  qsizetype QCanvasPath::commandsDataSize() const
    self.assertAnswer(one.commandsDataSize(), 0)
    self.assertAnswer(other.commandsDataSize(), 0)

  def test_commands_capacity(self) -> None:
    """What 'commandsCapacity' answers."""
    one, other = self.one, self.other
    #  qsizetype QCanvasPath::commandsCapacity() const
    self.assertAnswer(one.commandsCapacity(), 2)
    self.assertAnswer(other.commandsCapacity(), 0)

  def test_commands_data_capacity(self) -> None:
    """What 'commandsDataCapacity' answers."""
    one, other = self.one, self.other
    #  qsizetype QCanvasPath::commandsDataCapacity() const
    self.assertAnswer(one.commandsDataCapacity(), 3)
    self.assertAnswer(other.commandsDataCapacity(), 0)

  def test_current_position(self) -> None:
    """What 'currentPosition' answers."""
    one, other = self.one, self.other
    #  QPointF QCanvasPath::currentPosition() const
    self.assertAnswer(one.currentPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(other.currentPosition(), QPointF(0.0, 0.0))

  def test_position_at(self) -> None:
    """What 'positionAt' answers."""
    one, other = self.one, self.other
    #  QPointF QCanvasPath::positionAt(qsizetype index) const
    self.assertAnswer(one.positionAt(2), QPointF(0.0, 0.0))
    self.assertAnswer(other.positionAt(3), QPointF(0.0, 0.0))

  def test_sliced(self) -> None:
    """What 'sliced' answers."""
    one, other = self.one, self.other
    #  QCanvasPath QCanvasPath::sliced(qsizetype start, qsizetype count,
    #      const QTransform &transform) const
    given = one.sliced(
        2, 3, QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))
    self.assertIs(type(given), QCanvasPath)
    given = other.sliced(
        3, 5, QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))
    self.assertIs(type(given), QCanvasPath)
    given = one.sliced(2, 3)
    self.assertIs(type(given), QCanvasPath)

  def test_set_path_winding(self) -> None:
    """What 'setPathWinding' answers."""
    one, other = self.one, self.other
    #  void QCanvasPath::setPathWinding(QCanvasPainter::PathWinding winding)
    one.setPathWinding(QCanvasPainter.PathWinding.ClockWise)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.commandsSize(), 1)
    other.setPathWinding(QCanvasPainter.PathWinding.ClockWise)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.commandsSize(), 1)
    self.assertAnswer(other.commandsCapacity(), 64)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QCanvasPath &lhs, const QCanvasPath &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QCanvasPath(2, 3), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QCanvasPath &lhs, const QCanvasPath &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QCanvasPath(2, 3), False)

  def test_made(self) -> None:
    """What a new QCanvasPath answers."""
    one, other = self.one, self.other
    #  QCanvasPath::QCanvasPath()
    made = QCanvasPath()
    self.assertAnswer(made.commandsCapacity(), 0)
    self.assertAnswer(made.commandsDataCapacity(), 0)
    #  QCanvasPath::QCanvasPath(qsizetype commandsSize, qsizetype
    #      commandsDataSize)
    made = QCanvasPath(2, 3)
    made = QCanvasPath(3, 5)
    self.assertAnswer(made.commandsCapacity(), 3)
    self.assertAnswer(made.commandsDataCapacity(), 5)
    made = QCanvasPath(2)
    self.assertAnswer(made.commandsDataCapacity(), 4)
    #  QCanvasPath::QCanvasPath(const QCanvasPath &path)
    made = QCanvasPath(other)
    self.assertAnswer(made.commandsCapacity(), 0)
    self.assertAnswer(made.commandsDataCapacity(), 0)
    made = QCanvasPath(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCanvasPath::swap(QCanvasPath &other)
    one.swap(other)
    self.assertAnswer(one.commandsCapacity(), 0)
    self.assertAnswer(one.commandsDataCapacity(), 0)
    other.swap(one)

  def test_close_path(self) -> None:
    """What 'closePath' answers."""
    one, other = self.one, self.other
    #  void QCanvasPath::closePath()
    one.closePath()
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.commandsSize(), 1)
    other.closePath()
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.commandsSize(), 1)
    self.assertAnswer(other.commandsCapacity(), 64)

  def test_move_to(self) -> None:
    """What 'moveTo' answers."""
    one, other = self.one, self.other
    #  void QCanvasPath::moveTo(qreal x, qreal y)
    one.moveTo(1.5, 0.25)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.commandsSize(), 1)
    self.assertAnswer(one.commandsDataSize(), 2)
    self.assertAnswer(one.currentPosition(), QPointF(1.5, 0.25))
    other.moveTo(0.25, 3.0)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.commandsSize(), 1)
    self.assertAnswer(other.commandsDataSize(), 2)
    self.assertAnswer(other.commandsCapacity(), 64)
    self.assertAnswer(other.commandsDataCapacity(), 128)
    self.assertAnswer(other.currentPosition(), QPointF(0.25, 3.0))
    #  void QCanvasPath::moveTo(QPointF point)
    one.moveTo(QPointF(1.5, -2.0))
    self.assertAnswer(one.commandsSize(), 2)
    self.assertAnswer(one.commandsDataSize(), 4)
    self.assertAnswer(one.commandsDataCapacity(), 128)
    self.assertAnswer(one.currentPosition(), QPointF(1.5, -2.0))
    other.moveTo(QPointF(-0.75, 3.25))
    self.assertAnswer(other.commandsSize(), 2)
    self.assertAnswer(other.commandsDataSize(), 4)
    self.assertAnswer(other.currentPosition(), QPointF(-0.75, 3.25))

  def test_line_to(self) -> None:
    """What 'lineTo' answers."""
    one, other = self.one, self.other
    #  void QCanvasPath::lineTo(qreal x, qreal y)
    one.lineTo(1.5, 0.25)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.commandsSize(), 1)
    self.assertAnswer(one.commandsDataSize(), 2)
    self.assertAnswer(one.currentPosition(), QPointF(1.5, 0.25))
    other.lineTo(0.25, 3.0)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.commandsSize(), 1)
    self.assertAnswer(other.commandsDataSize(), 2)
    self.assertAnswer(other.commandsCapacity(), 64)
    self.assertAnswer(other.commandsDataCapacity(), 128)
    self.assertAnswer(other.currentPosition(), QPointF(0.25, 3.0))
    #  void QCanvasPath::lineTo(QPointF point)
    one.lineTo(QPointF(1.5, -2.0))
    self.assertAnswer(one.commandsSize(), 2)
    self.assertAnswer(one.commandsDataSize(), 4)
    self.assertAnswer(one.commandsDataCapacity(), 128)
    self.assertAnswer(one.currentPosition(), QPointF(1.5, -2.0))
    other.lineTo(QPointF(-0.75, 3.25))
    self.assertAnswer(other.commandsSize(), 2)
    self.assertAnswer(other.commandsDataSize(), 4)
    self.assertAnswer(other.currentPosition(), QPointF(-0.75, 3.25))

  def test_bezier_curve_to(self) -> None:
    """What 'bezierCurveTo' answers."""
    one, other = self.one, self.other
    #  void QCanvasPath::bezierCurveTo(qreal c1x, qreal c1y, qreal c2x, qreal
    #      c2y, qreal x, qreal y)
    one.bezierCurveTo(1.5, 0.25, 3.0, -2.5, 1.5, 0.25)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.commandsSize(), 1)
    self.assertAnswer(one.commandsDataSize(), 6)
    self.assertAnswer(one.commandsDataCapacity(), 128)
    self.assertAnswer(one.currentPosition(), QPointF(1.5, 0.25))
    other.bezierCurveTo(0.25, 3.0, -2.5, 1.5, 0.25, 3.0)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.commandsSize(), 1)
    self.assertAnswer(other.commandsDataSize(), 6)
    self.assertAnswer(other.commandsCapacity(), 64)
    self.assertAnswer(other.commandsDataCapacity(), 128)
    self.assertAnswer(other.currentPosition(), QPointF(0.25, 3.0))
    #  void QCanvasPath::bezierCurveTo(QPointF controlPoint1, QPointF
    #      controlPoint2, QPointF endPoint)
    one.bezierCurveTo(
        QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5))
    self.assertAnswer(one.commandsSize(), 2)
    self.assertAnswer(one.commandsDataSize(), 12)
    self.assertAnswer(one.currentPosition(), QPointF(4.0, 0.5))
    other.bezierCurveTo(
        QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.5, -2.0))
    self.assertAnswer(other.commandsSize(), 2)
    self.assertAnswer(other.commandsDataSize(), 12)
    self.assertAnswer(other.currentPosition(), QPointF(1.5, -2.0))

  def test_quadratic_curve_to(self) -> None:
    """What 'quadraticCurveTo' answers."""
    one, other = self.one, self.other
    #  void QCanvasPath::quadraticCurveTo(qreal cx, qreal cy, qreal x, qreal
    #      y)
    one.quadraticCurveTo(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.commandsSize(), 1)
    self.assertAnswer(one.commandsDataSize(), 6)
    self.assertAnswer(one.commandsDataCapacity(), 128)
    self.assertAnswer(one.currentPosition(), QPointF(3.0, -2.5))
    other.quadraticCurveTo(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.commandsSize(), 1)
    self.assertAnswer(other.commandsDataSize(), 6)
    self.assertAnswer(other.commandsCapacity(), 64)
    self.assertAnswer(other.commandsDataCapacity(), 128)
    self.assertAnswer(other.currentPosition(), QPointF(-2.5, 1.5))
    #  void QCanvasPath::quadraticCurveTo(QPointF controlPoint, QPointF
    #      endPoint)
    one.quadraticCurveTo(QPointF(1.5, -2.0), QPointF(-0.75, 3.25))
    self.assertAnswer(one.commandsSize(), 2)
    self.assertAnswer(one.commandsDataSize(), 12)
    self.assertAnswer(one.currentPosition(), QPointF(-0.75, 3.25))
    other.quadraticCurveTo(QPointF(-0.75, 3.25), QPointF(4.0, 0.5))
    self.assertAnswer(other.commandsSize(), 2)
    self.assertAnswer(other.commandsDataSize(), 12)
    self.assertAnswer(other.currentPosition(), QPointF(4.0, 0.5))

  def test_arc_to(self) -> None:
    """What 'arcTo' answers."""
    one, other = self.one, self.other
    #  void QCanvasPath::arcTo(qreal c1x, qreal c1y, qreal c2x, qreal c2y,
    #      qreal radius)
    one.arcTo(1.5, 0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.commandsSize(), 2)
    self.assertAnswer(one.commandsDataSize(), 8)
    self.assertAnswer(one.commandsDataCapacity(), 128)
    self.assertAnswer(
        one.currentPosition(),
        QPointF(2.0109431743621826, -0.6867291331291199))
    other.arcTo(0.25, 3.0, -2.5, 1.5, 0.25)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.commandsSize(), 2)
    self.assertAnswer(other.commandsDataSize(), 8)
    self.assertAnswer(other.commandsCapacity(), 64)
    self.assertAnswer(other.commandsDataCapacity(), 128)
    self.assertAnswer(
        other.currentPosition(),
        QPointF(-0.1573866456747055, 2.7777891159057617))
    #  void QCanvasPath::arcTo(QPointF controlPoint1, QPointF controlPoint2,
    #      qreal radius)
    one.arcTo(QPointF(1.5, -2.0), QPointF(-0.75, 3.25), 1.5)
    self.assertAnswer(one.commandsSize(), 5)
    self.assertAnswer(one.commandsDataSize(), 22)
    self.assertAnswer(one.commandsCapacity(), 64)
    self.assertAnswer(
        one.currentPosition(),
        QPointF(0.05417647585272789, 1.3735886812210083))
    other.arcTo(QPointF(-0.75, 3.25), QPointF(4.0, 0.5), 0.25)
    self.assertAnswer(other.commandsSize(), 5)
    self.assertAnswer(other.commandsDataSize(), 22)
    self.assertAnswer(
        other.currentPosition(),
        QPointF(2.168245315551758, 1.5604884624481201))

  def test_arc(self) -> None:
    """What 'arc' answers."""
    one, other = self.one, self.other
    #  void QCanvasPath::arc(qreal centerX, qreal centerY, qreal radius,
    #      qreal a0, qreal a1, QCanvasPainter::PathWinding direction,
    #      QCanvasPainter::PathConnection connection)
    one.arc(
        1.5,
        0.25,
        3.0,
        -2.5,
        1.5,
        QCanvasPainter.PathWinding.ClockWise,
        QCanvasPainter.PathConnection.Connected)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.commandsSize(), 4)
    self.assertAnswer(one.commandsDataSize(), 20)
    self.assertAnswer(one.commandsCapacity(), 64)
    self.assertAnswer(one.commandsDataCapacity(), 128)
    self.assertAnswer(
        one.currentPosition(),
        QPointF(1.7122116088867188, 3.2424850463867188))
    other.arc(
        0.25,
        3.0,
        -2.5,
        1.5,
        0.25,
        QCanvasPainter.PathWinding.ClockWise,
        QCanvasPainter.PathConnection.Connected)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.commandsSize(), 4)
    self.assertAnswer(other.commandsDataSize(), 20)
    self.assertAnswer(other.commandsCapacity(), 64)
    self.assertAnswer(other.commandsDataCapacity(), 128)
    self.assertAnswer(
        other.currentPosition(),
        QPointF(-2.17228102684021, 2.3814899921417236))
    one.arc(1.5, 0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(one.commandsSize(), 8)
    self.assertAnswer(one.commandsDataSize(), 40)
    one.arc(1.5, 0.25, 3.0, -2.5, 1.5, QCanvasPainter.PathWinding.ClockWise)
    self.assertAnswer(one.commandsSize(), 12)
    self.assertAnswer(one.commandsDataSize(), 60)
    #  void QCanvasPath::arc(QPointF centerPoint, qreal radius, qreal a0,
    #      qreal a1, QCanvasPainter::PathWinding direction,
    #      QCanvasPainter::PathConnection connection)
    one.arc(
        QPointF(1.5, -2.0),
        1.5,
        0.25,
        3.0,
        QCanvasPainter.PathWinding.ClockWise,
        QCanvasPainter.PathConnection.Connected)
    self.assertAnswer(one.commandsSize(), 15)
    self.assertAnswer(one.commandsDataSize(), 74)
    self.assertAnswer(
        one.currentPosition(),
        QPointF(0.015011254698038101, -1.7883199453353882))
    other.arc(
        QPointF(-0.75, 3.25),
        0.25,
        3.0,
        -2.5,
        QCanvasPainter.PathWinding.ClockWise,
        QCanvasPainter.PathConnection.Connected)
    self.assertAnswer(other.commandsSize(), 6)
    self.assertAnswer(other.commandsDataSize(), 28)
    self.assertAnswer(
        other.currentPosition(),
        QPointF(-0.9502859115600586, 3.100381851196289))
    one.arc(QPointF(1.5, -2.0), 1.5, 0.25, 3.0)
    self.assertAnswer(one.commandsSize(), 18)
    self.assertAnswer(one.commandsDataSize(), 88)
    one.arc(
        QPointF(1.5, -2.0),
        1.5,
        0.25,
        3.0,
        QCanvasPainter.PathWinding.ClockWise)
    self.assertAnswer(one.commandsSize(), 21)
    self.assertAnswer(one.commandsDataSize(), 102)

  def test_rect(self) -> None:
    """What 'rect' answers."""
    one, other = self.one, self.other
    #  void QCanvasPath::rect(qreal x, qreal y, qreal width, qreal height)
    one.rect(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.commandsSize(), 5)
    self.assertAnswer(one.commandsDataSize(), 8)
    self.assertAnswer(one.commandsCapacity(), 64)
    self.assertAnswer(one.commandsDataCapacity(), 128)
    self.assertAnswer(one.currentPosition(), QPointF(4.5, 0.25))
    other.rect(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.commandsSize(), 5)
    self.assertAnswer(other.commandsDataSize(), 8)
    self.assertAnswer(other.commandsCapacity(), 64)
    self.assertAnswer(other.commandsDataCapacity(), 128)
    self.assertAnswer(other.currentPosition(), QPointF(-2.25, 3.0))
    #  void QCanvasPath::rect(const QRectF &rect)
    one.rect(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.commandsSize(), 10)
    self.assertAnswer(one.commandsDataSize(), 16)
    self.assertAnswer(one.currentPosition(), QPointF(41.5, 2.0))
    other.rect(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.commandsSize(), 10)
    self.assertAnswer(other.commandsDataSize(), 16)
    self.assertAnswer(other.currentPosition(), QPointF(19.75, 10.0))

  def test_round_rect(self) -> None:
    """What 'roundRect' answers."""
    one, other = self.one, self.other
    #  void QCanvasPath::roundRect(qreal x, qreal y, qreal width, qreal
    #      height, qreal radius)
    one.roundRect(1.5, 0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.commandsSize(), 10)
    self.assertAnswer(one.commandsDataSize(), 34)
    self.assertAnswer(one.commandsCapacity(), 64)
    self.assertAnswer(one.commandsDataCapacity(), 128)
    self.assertAnswer(
        one.currentPosition(), QPointF(1.5, -0.999750018119812))
    other.roundRect(0.25, 3.0, -2.5, 1.5, 0.25)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.commandsSize(), 10)
    self.assertAnswer(other.commandsDataSize(), 34)
    self.assertAnswer(other.commandsCapacity(), 64)
    self.assertAnswer(other.commandsDataCapacity(), 128)
    self.assertAnswer(other.currentPosition(), QPointF(0.25, 3.25))
    #  void QCanvasPath::roundRect(const QRectF &rect, qreal radius)
    one.roundRect(QRectF(1.5, 2.0, 40.0, 30.5), 1.5)
    self.assertAnswer(one.commandsSize(), 20)
    self.assertAnswer(one.commandsDataSize(), 68)
    self.assertAnswer(one.currentPosition(), QPointF(1.5, 3.5))
    other.roundRect(QRectF(-5.25, 10.0, 25.0, 15.0), 0.25)
    self.assertAnswer(other.commandsSize(), 20)
    self.assertAnswer(other.commandsDataSize(), 68)
    self.assertAnswer(other.currentPosition(), QPointF(-5.25, 10.25))
    #  void QCanvasPath::roundRect(qreal x, qreal y, qreal width, qreal
    #      height, qreal radiusTopLeft, qreal radiusTopRight, qreal
    #      radiusBottomRight, qreal radiusBottomLeft)
    one.roundRect(1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one.commandsSize(), 30)
    self.assertAnswer(one.commandsDataSize(), 102)
    self.assertAnswer(
        one.currentPosition(), QPointF(1.5, -0.9038461446762085))
    other.roundRect(0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other.commandsSize(), 30)
    self.assertAnswer(other.commandsDataSize(), 102)
    self.assertAnswer(
        other.currentPosition(), QPointF(0.25, 3.192307710647583))
    #  void QCanvasPath::roundRect(const QRectF &rect, qreal radiusTopLeft,
    #      qreal radiusTopRight, qreal radiusBottomRight, qreal
    #      radiusBottomLeft)
    one.roundRect(QRectF(1.5, 2.0, 40.0, 30.5), 1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one.commandsSize(), 40)
    self.assertAnswer(one.commandsDataSize(), 136)
    self.assertAnswer(one.commandsDataCapacity(), 161)
    self.assertAnswer(one.currentPosition(), QPointF(1.5, 3.5))
    other.roundRect(QRectF(-5.25, 10.0, 25.0, 15.0), 0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other.commandsSize(), 40)
    self.assertAnswer(other.commandsDataSize(), 136)
    self.assertAnswer(other.commandsDataCapacity(), 161)
    self.assertAnswer(other.currentPosition(), QPointF(-5.25, 10.25))

  def test_ellipse(self) -> None:
    """What 'ellipse' answers."""
    one, other = self.one, self.other
    #  void QCanvasPath::ellipse(qreal x, qreal y, qreal radiusX, qreal
    #      radiusY)
    one.ellipse(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.commandsSize(), 5)
    self.assertAnswer(one.commandsDataSize(), 26)
    self.assertAnswer(one.commandsCapacity(), 64)
    self.assertAnswer(one.commandsDataCapacity(), 128)
    self.assertAnswer(one.currentPosition(), QPointF(-1.5, 0.25))
    other.ellipse(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.commandsSize(), 5)
    self.assertAnswer(other.commandsDataSize(), 26)
    self.assertAnswer(other.commandsCapacity(), 64)
    self.assertAnswer(other.commandsDataCapacity(), 128)
    self.assertAnswer(other.currentPosition(), QPointF(2.75, 3.0))
    #  void QCanvasPath::ellipse(const QRectF &rect)
    one.ellipse(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.commandsSize(), 10)
    self.assertAnswer(one.commandsDataSize(), 52)
    self.assertAnswer(one.currentPosition(), QPointF(1.5, 17.25))
    other.ellipse(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.commandsSize(), 10)
    self.assertAnswer(other.commandsDataSize(), 52)
    self.assertAnswer(other.currentPosition(), QPointF(-5.25, 17.5))

  def test_circle(self) -> None:
    """What 'circle' answers."""
    one, other = self.one, self.other
    #  void QCanvasPath::circle(qreal x, qreal y, qreal radius)
    one.circle(1.5, 0.25, 3.0)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.commandsSize(), 5)
    self.assertAnswer(one.commandsDataSize(), 26)
    self.assertAnswer(one.commandsCapacity(), 64)
    self.assertAnswer(one.commandsDataCapacity(), 128)
    self.assertAnswer(one.currentPosition(), QPointF(-1.5, 0.25))
    other.circle(0.25, 3.0, -2.5)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.commandsSize(), 5)
    self.assertAnswer(other.commandsDataSize(), 26)
    self.assertAnswer(other.commandsCapacity(), 64)
    self.assertAnswer(other.commandsDataCapacity(), 128)
    self.assertAnswer(other.currentPosition(), QPointF(2.75, 3.0))
    #  void QCanvasPath::circle(QPointF centerPoint, qreal radius)
    one.circle(QPointF(1.5, -2.0), 1.5)
    self.assertAnswer(one.commandsSize(), 10)
    self.assertAnswer(one.commandsDataSize(), 52)
    self.assertAnswer(one.currentPosition(), QPointF(0.0, -2.0))
    other.circle(QPointF(-0.75, 3.25), 0.25)
    self.assertAnswer(other.commandsSize(), 10)
    self.assertAnswer(other.commandsDataSize(), 52)
    self.assertAnswer(other.currentPosition(), QPointF(-1.0, 3.25))

  def test_begin_solid_sub_path(self) -> None:
    """What 'beginSolidSubPath' answers."""
    one, other = self.one, self.other
    #  void QCanvasPath::beginSolidSubPath()
    one.beginSolidSubPath()
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.commandsSize(), 1)
    other.beginSolidSubPath()
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.commandsSize(), 1)
    self.assertAnswer(other.commandsCapacity(), 64)

  def test_begin_hole_sub_path(self) -> None:
    """What 'beginHoleSubPath' answers."""
    one, other = self.one, self.other
    #  void QCanvasPath::beginHoleSubPath()
    one.beginHoleSubPath()
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.commandsSize(), 1)
    other.beginHoleSubPath()
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.commandsSize(), 1)
    self.assertAnswer(other.commandsCapacity(), 64)

  def test_add_path(self) -> None:
    """What 'addPath' answers."""
    one, other = self.one, self.other
    #  void QCanvasPath::addPath(const QCanvasPath &path, const QTransform
    #      &transform)
    one.addPath(
        other, QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))
    other.addPath(
        one, QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))
    one.addPath(other)
    #  void QCanvasPath::addPath(const QCanvasPath &path, qsizetype start,
    #      qsizetype count, const QTransform &transform)
    one.addPath(
        other,
        2,
        3,
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))
    other.addPath(
        one, 3, 5, QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))
    one.addPath(other, 2, 3)
    #  void QCanvasPath::addPath(QStringView svgPath, const QTransform
    #      &transform)
    one.addPath(
        'Hello World',
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))
    other.addPath(
        'abcdefgh',
        QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))
    one.addPath('Hello World')
    #  void QCanvasPath::addPath(const QPainterPath &path)
    one.addPath(QPainterPath(QPointF(1.5, -2.0)))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.commandsSize(), 1)
    self.assertAnswer(one.commandsDataSize(), 2)
    self.assertAnswer(one.currentPosition(), QPointF(1.5, -2.0))
    other.addPath(QPainterPath(QPointF(4.0, 0.5)))
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.commandsSize(), 1)
    self.assertAnswer(other.commandsDataSize(), 2)
    self.assertAnswer(other.commandsCapacity(), 64)
    self.assertAnswer(other.commandsDataCapacity(), 128)
    self.assertAnswer(other.currentPosition(), QPointF(4.0, 0.5))

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QCanvasPath::clear()
    one.clear()
    other.clear()

  def test_squeeze(self) -> None:
    """What 'squeeze' answers."""
    one, other = self.one, self.other
    #  void QCanvasPath::squeeze()
    one.squeeze()
    other.squeeze()

  def test_reserve(self) -> None:
    """What 'reserve' answers."""
    one, other = self.one, self.other
    #  void QCanvasPath::reserve(qsizetype commandsSize, qsizetype
    #      commandsDataSize)
    one.reserve(2, 3)
    other.reserve(3, 5)
    self.assertAnswer(other.commandsCapacity(), 3)
    self.assertAnswer(other.commandsDataCapacity(), 5)
    one.reserve(2)
    self.assertAnswer(one.commandsDataCapacity(), 4)
