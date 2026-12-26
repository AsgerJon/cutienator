"""
TestQVCandlestickModelMapper asks each function of QVCandlestickModelMapper
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QVCandlestickModelMapper
from cutienator.QtCore import QObject, Qt
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQVCandlestickModelMapper(CharonTest):
  """The functions of QVCandlestickModelMapper."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVCandlestickModelMapper()
    self.other = QVCandlestickModelMapper()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QVCandlestickModelMapper::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QVCandlestickModelMapper.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QVCandlestickModelMapper.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QVCandlestickModelMapper.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QVCandlestickModelMapper.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QVCandlestickModelMapper::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_orientation(self) -> None:
    """What 'orientation' answers."""
    one, other = self.one, self.other
    #  Qt::Orientation QVCandlestickModelMapper::orientation() const
    self.assertAnswer(one.orientation(), Qt.Orientation.Vertical)
    self.assertAnswer(other.orientation(), Qt.Orientation.Vertical)

  def test_timestamp_row(self) -> None:
    """What 'timestampRow' answers."""
    one, other = self.one, self.other
    #  int QVCandlestickModelMapper::timestampRow() const
    self.assertAnswer(one.timestampRow(), -1)
    self.assertAnswer(other.timestampRow(), -1)

  def test_open_row(self) -> None:
    """What 'openRow' answers."""
    one, other = self.one, self.other
    #  int QVCandlestickModelMapper::openRow() const
    self.assertAnswer(one.openRow(), -1)
    self.assertAnswer(other.openRow(), -1)

  def test_high_row(self) -> None:
    """What 'highRow' answers."""
    one, other = self.one, self.other
    #  int QVCandlestickModelMapper::highRow() const
    self.assertAnswer(one.highRow(), -1)
    self.assertAnswer(other.highRow(), -1)

  def test_low_row(self) -> None:
    """What 'lowRow' answers."""
    one, other = self.one, self.other
    #  int QVCandlestickModelMapper::lowRow() const
    self.assertAnswer(one.lowRow(), -1)
    self.assertAnswer(other.lowRow(), -1)

  def test_close_row(self) -> None:
    """What 'closeRow' answers."""
    one, other = self.one, self.other
    #  int QVCandlestickModelMapper::closeRow() const
    self.assertAnswer(one.closeRow(), -1)
    self.assertAnswer(other.closeRow(), -1)

  def test_first_set_column(self) -> None:
    """What 'firstSetColumn' answers."""
    one, other = self.one, self.other
    #  int QVCandlestickModelMapper::firstSetColumn() const
    self.assertAnswer(one.firstSetColumn(), -1)
    self.assertAnswer(other.firstSetColumn(), -1)

  def test_last_set_column(self) -> None:
    """What 'lastSetColumn' answers."""
    one, other = self.one, self.other
    #  int QVCandlestickModelMapper::lastSetColumn() const
    self.assertAnswer(one.lastSetColumn(), -1)
    self.assertAnswer(other.lastSetColumn(), -1)

  def test_set_timestamp_row(self) -> None:
    """What 'setTimestampRow' answers."""
    one, other = self.one, self.other
    #  void QVCandlestickModelMapper::setTimestampRow(int timestampRow)
    one.setTimestampRow(2)
    self.assertAnswer(one.timestampRow(), 2)
    self.assertAnswer(one.timestamp(), 2)
    other.setTimestampRow(3)
    self.assertAnswer(other.timestampRow(), 3)
    self.assertAnswer(other.timestamp(), 3)

  def test_set_open_row(self) -> None:
    """What 'setOpenRow' answers."""
    one, other = self.one, self.other
    #  void QVCandlestickModelMapper::setOpenRow(int openRow)
    one.setOpenRow(2)
    self.assertAnswer(one.openRow(), 2)
    self.assertAnswer(one.open(), 2)
    other.setOpenRow(3)
    self.assertAnswer(other.openRow(), 3)
    self.assertAnswer(other.open(), 3)

  def test_set_high_row(self) -> None:
    """What 'setHighRow' answers."""
    one, other = self.one, self.other
    #  void QVCandlestickModelMapper::setHighRow(int highRow)
    one.setHighRow(2)
    self.assertAnswer(one.highRow(), 2)
    self.assertAnswer(one.high(), 2)
    other.setHighRow(3)
    self.assertAnswer(other.highRow(), 3)
    self.assertAnswer(other.high(), 3)

  def test_set_low_row(self) -> None:
    """What 'setLowRow' answers."""
    one, other = self.one, self.other
    #  void QVCandlestickModelMapper::setLowRow(int lowRow)
    one.setLowRow(2)
    self.assertAnswer(one.lowRow(), 2)
    self.assertAnswer(one.low(), 2)
    other.setLowRow(3)
    self.assertAnswer(other.lowRow(), 3)
    self.assertAnswer(other.low(), 3)

  def test_set_close_row(self) -> None:
    """What 'setCloseRow' answers."""
    one, other = self.one, self.other
    #  void QVCandlestickModelMapper::setCloseRow(int closeRow)
    one.setCloseRow(2)
    self.assertAnswer(one.closeRow(), 2)
    self.assertAnswer(one.close(), 2)
    other.setCloseRow(3)
    self.assertAnswer(other.closeRow(), 3)
    self.assertAnswer(other.close(), 3)

  def test_set_first_set_column(self) -> None:
    """What 'setFirstSetColumn' answers."""
    one, other = self.one, self.other
    #  void QVCandlestickModelMapper::setFirstSetColumn(int firstSetColumn)
    one.setFirstSetColumn(2)
    self.assertAnswer(one.firstSetColumn(), 2)
    self.assertAnswer(one.firstSetSection(), 2)
    other.setFirstSetColumn(3)
    self.assertAnswer(other.firstSetColumn(), 3)
    self.assertAnswer(other.firstSetSection(), 3)

  def test_set_last_set_column(self) -> None:
    """What 'setLastSetColumn' answers."""
    one, other = self.one, self.other
    #  void QVCandlestickModelMapper::setLastSetColumn(int lastSetColumn)
    one.setLastSetColumn(2)
    self.assertAnswer(one.lastSetColumn(), 2)
    self.assertAnswer(one.lastSetSection(), 2)
    other.setLastSetColumn(3)
    self.assertAnswer(other.lastSetColumn(), 3)
    self.assertAnswer(other.lastSetSection(), 3)

  def test_made(self) -> None:
    """What a new QVCandlestickModelMapper answers."""
    #  QVCandlestickModelMapper::QVCandlestickModelMapper(QObject *parent)
    parent = QObject()
    made = QVCandlestickModelMapper(parent)
    parent2 = QObject()
    made = QVCandlestickModelMapper(parent2)
    made = QVCandlestickModelMapper()

  def test_timestamp_row_changed(self) -> None:
    """What 'timestampRowChanged' answers."""
    one, other = self.one, self.other
    #  void QVCandlestickModelMapper::timestampRowChanged()
    self.assertEmits(one.timestampRowChanged, (), ())
    self.assertEmits(other.timestampRowChanged, (), ())

  def test_open_row_changed(self) -> None:
    """What 'openRowChanged' answers."""
    one, other = self.one, self.other
    #  void QVCandlestickModelMapper::openRowChanged()
    self.assertEmits(one.openRowChanged, (), ())
    self.assertEmits(other.openRowChanged, (), ())

  def test_high_row_changed(self) -> None:
    """What 'highRowChanged' answers."""
    one, other = self.one, self.other
    #  void QVCandlestickModelMapper::highRowChanged()
    self.assertEmits(one.highRowChanged, (), ())
    self.assertEmits(other.highRowChanged, (), ())

  def test_low_row_changed(self) -> None:
    """What 'lowRowChanged' answers."""
    one, other = self.one, self.other
    #  void QVCandlestickModelMapper::lowRowChanged()
    self.assertEmits(one.lowRowChanged, (), ())
    self.assertEmits(other.lowRowChanged, (), ())

  def test_close_row_changed(self) -> None:
    """What 'closeRowChanged' answers."""
    one, other = self.one, self.other
    #  void QVCandlestickModelMapper::closeRowChanged()
    self.assertEmits(one.closeRowChanged, (), ())
    self.assertEmits(other.closeRowChanged, (), ())

  def test_first_set_column_changed(self) -> None:
    """What 'firstSetColumnChanged' answers."""
    one, other = self.one, self.other
    #  void QVCandlestickModelMapper::firstSetColumnChanged()
    self.assertEmits(one.firstSetColumnChanged, (), ())
    self.assertEmits(other.firstSetColumnChanged, (), ())

  def test_last_set_column_changed(self) -> None:
    """What 'lastSetColumnChanged' answers."""
    one, other = self.one, self.other
    #  void QVCandlestickModelMapper::lastSetColumnChanged()
    self.assertEmits(one.lastSetColumnChanged, (), ())
    self.assertEmits(other.lastSetColumnChanged, (), ())

class TestQVCandlestickModelMapperOfQt(TestQVCandlestickModelMapper):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
