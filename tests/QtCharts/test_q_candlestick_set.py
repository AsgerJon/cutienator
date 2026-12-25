"""
TestQCandlestickSet asks each function of QCandlestickSet what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QCandlestickSet
from cutienator.QtCore import QObject, Qt
from cutienator.QtGui import QBrush, QColor, QPen
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQCandlestickSet(CharonTest):
  """The functions of QCandlestickSet."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCandlestickSet()
    self.other = QCandlestickSet()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QCandlestickSet::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QCandlestickSet.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QCandlestickSet.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCandlestickSet.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCandlestickSet.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QCandlestickSet::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_timestamp(self) -> None:
    """What 'timestamp' answers."""
    one, other = self.one, self.other
    #  qreal QCandlestickSet::timestamp() const
    self.assertAnswer(one.timestamp(), 0.0)
    self.assertAnswer(other.timestamp(), 0.0)

  def test_open(self) -> None:
    """What 'open' answers."""
    one, other = self.one, self.other
    #  qreal QCandlestickSet::open() const
    self.assertAnswer(one.open(), 0.0)
    self.assertAnswer(other.open(), 0.0)

  def test_high(self) -> None:
    """What 'high' answers."""
    one, other = self.one, self.other
    #  qreal QCandlestickSet::high() const
    self.assertAnswer(one.high(), 0.0)
    self.assertAnswer(other.high(), 0.0)

  def test_low(self) -> None:
    """What 'low' answers."""
    one, other = self.one, self.other
    #  qreal QCandlestickSet::low() const
    self.assertAnswer(one.low(), 0.0)
    self.assertAnswer(other.low(), 0.0)

  def test_close(self) -> None:
    """What 'close' answers."""
    one, other = self.one, self.other
    #  qreal QCandlestickSet::close() const
    self.assertAnswer(one.close(), 0.0)
    self.assertAnswer(other.close(), 0.0)

  def test_brush(self) -> None:
    """What 'brush' answers."""
    one, other = self.one, self.other
    #  QBrush QCandlestickSet::brush() const
    self.assertAnswer(
        one.brush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.brush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_pen(self) -> None:
    """What 'pen' answers."""
    one, other = self.one, self.other
    #  QPen QCandlestickSet::pen() const
    self.assertAnswer(
        one.pen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(0),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        other.pen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(0),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_set_timestamp(self) -> None:
    """What 'setTimestamp' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSet::setTimestamp(qreal timestamp)
    one.setTimestamp(1.5)
    self.assertAnswer(one.timestamp(), 2.0)
    other.setTimestamp(0.25)

  def test_set_open(self) -> None:
    """What 'setOpen' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSet::setOpen(qreal open)
    one.setOpen(1.5)
    self.assertAnswer(one.open(), 1.5)
    other.setOpen(0.25)
    self.assertAnswer(other.open(), 0.25)

  def test_set_high(self) -> None:
    """What 'setHigh' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSet::setHigh(qreal high)
    one.setHigh(1.5)
    self.assertAnswer(one.high(), 1.5)
    other.setHigh(0.25)
    self.assertAnswer(other.high(), 0.25)

  def test_set_low(self) -> None:
    """What 'setLow' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSet::setLow(qreal low)
    one.setLow(1.5)
    self.assertAnswer(one.low(), 1.5)
    other.setLow(0.25)
    self.assertAnswer(other.low(), 0.25)

  def test_set_close(self) -> None:
    """What 'setClose' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSet::setClose(qreal close)
    one.setClose(1.5)
    self.assertAnswer(one.close(), 1.5)
    other.setClose(0.25)
    self.assertAnswer(other.close(), 0.25)

  def test_set_brush(self) -> None:
    """What 'setBrush' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSet::setBrush(const QBrush &brush)
    one.setBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.brush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setBrush(QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.brush(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_set_pen(self) -> None:
    """What 'setPen' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSet::setPen(const QPen &pen)
    one.setPen(QPen(QBrush(QColor(12, 34, 56)), 2.5))
    self.assertAnswer(
        one.pen(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    other.setPen(
        QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine))
    self.assertAnswer(
        other.pen(),
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_made(self) -> None:
    """What a new QCandlestickSet answers."""
    #  QCandlestickSet::QCandlestickSet(qreal timestamp, QObject *parent)
    parent = QObject()
    made = QCandlestickSet(1.5, parent)
    self.assertAnswer(made.timestamp(), 2.0)
    parent2 = QObject()
    made = QCandlestickSet(0.25, parent2)
    made = QCandlestickSet()
    made = QCandlestickSet(1.5)
    self.assertAnswer(made.timestamp(), 2.0)
    #  QCandlestickSet::QCandlestickSet(qreal open, qreal high, qreal low,
    #      qreal close, qreal timestamp, QObject *parent)
    parent3 = QObject()
    made = QCandlestickSet(1.5, 0.25, 3.0, -2.5, 1.5, parent3)
    self.assertAnswer(made.timestamp(), 2.0)
    self.assertAnswer(made.open(), 1.5)
    self.assertAnswer(made.high(), 0.25)
    self.assertAnswer(made.low(), 3.0)
    self.assertAnswer(made.close(), -2.5)
    parent4 = QObject()
    made = QCandlestickSet(0.25, 3.0, -2.5, 1.5, 0.25, parent4)
    self.assertAnswer(made.open(), 0.25)
    self.assertAnswer(made.high(), 3.0)
    self.assertAnswer(made.low(), -2.5)
    self.assertAnswer(made.close(), 1.5)
    made = QCandlestickSet(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(made.open(), 1.5)
    self.assertAnswer(made.high(), 0.25)
    self.assertAnswer(made.low(), 3.0)
    self.assertAnswer(made.close(), -2.5)
    made = QCandlestickSet(1.5, 0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(made.timestamp(), 2.0)
    self.assertAnswer(made.open(), 1.5)
    self.assertAnswer(made.high(), 0.25)
    self.assertAnswer(made.low(), 3.0)
    self.assertAnswer(made.close(), -2.5)

  def test_clicked(self) -> None:
    """What 'clicked' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSet::clicked()
    self.assertEmits(one.clicked, (), ())
    self.assertEmits(other.clicked, (), ())

  def test_hovered(self) -> None:
    """What 'hovered' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSet::hovered(bool status)
    self.assertEmits(one.hovered, (True,), (True,))
    self.assertEmits(other.hovered, (False,), (False,))

  def test_pressed(self) -> None:
    """What 'pressed' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSet::pressed()
    self.assertEmits(one.pressed, (), ())
    self.assertEmits(other.pressed, (), ())

  def test_released(self) -> None:
    """What 'released' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSet::released()
    self.assertEmits(one.released, (), ())
    self.assertEmits(other.released, (), ())

  def test_double_clicked(self) -> None:
    """What 'doubleClicked' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSet::doubleClicked()
    self.assertEmits(one.doubleClicked, (), ())
    self.assertEmits(other.doubleClicked, (), ())

  def test_timestamp_changed(self) -> None:
    """What 'timestampChanged' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSet::timestampChanged()
    self.assertEmits(one.timestampChanged, (), ())
    self.assertEmits(other.timestampChanged, (), ())

  def test_open_changed(self) -> None:
    """What 'openChanged' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSet::openChanged()
    self.assertEmits(one.openChanged, (), ())
    self.assertEmits(other.openChanged, (), ())

  def test_high_changed(self) -> None:
    """What 'highChanged' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSet::highChanged()
    self.assertEmits(one.highChanged, (), ())
    self.assertEmits(other.highChanged, (), ())

  def test_low_changed(self) -> None:
    """What 'lowChanged' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSet::lowChanged()
    self.assertEmits(one.lowChanged, (), ())
    self.assertEmits(other.lowChanged, (), ())

  def test_close_changed(self) -> None:
    """What 'closeChanged' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSet::closeChanged()
    self.assertEmits(one.closeChanged, (), ())
    self.assertEmits(other.closeChanged, (), ())

  def test_brush_changed(self) -> None:
    """What 'brushChanged' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSet::brushChanged()
    self.assertEmits(one.brushChanged, (), ())
    self.assertEmits(other.brushChanged, (), ())

  def test_pen_changed(self) -> None:
    """What 'penChanged' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSet::penChanged()
    self.assertEmits(one.penChanged, (), ())
    self.assertEmits(other.penChanged, (), ())
