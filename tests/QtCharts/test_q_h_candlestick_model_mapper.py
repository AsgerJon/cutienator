"""
TestQHCandlestickModelMapper asks each function of QHCandlestickModelMapper
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QHCandlestickModelMapper
from cutienator.QtCore import QObject, Qt
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQHCandlestickModelMapper(CharonTest):
  """The functions of QHCandlestickModelMapper."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHCandlestickModelMapper()
    self.other = QHCandlestickModelMapper()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QHCandlestickModelMapper::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QHCandlestickModelMapper.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QHCandlestickModelMapper.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QHCandlestickModelMapper.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QHCandlestickModelMapper.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QHCandlestickModelMapper::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_orientation(self) -> None:
    """What 'orientation' answers."""
    one, other = self.one, self.other
    #  Qt::Orientation QHCandlestickModelMapper::orientation() const
    self.assertAnswer(one.orientation(), Qt.Orientation.Horizontal)
    self.assertAnswer(other.orientation(), Qt.Orientation.Horizontal)

  def test_timestamp_column(self) -> None:
    """What 'timestampColumn' answers."""
    one, other = self.one, self.other
    #  int QHCandlestickModelMapper::timestampColumn() const
    self.assertAnswer(one.timestampColumn(), -1)
    self.assertAnswer(other.timestampColumn(), -1)

  def test_open_column(self) -> None:
    """What 'openColumn' answers."""
    one, other = self.one, self.other
    #  int QHCandlestickModelMapper::openColumn() const
    self.assertAnswer(one.openColumn(), -1)
    self.assertAnswer(other.openColumn(), -1)

  def test_high_column(self) -> None:
    """What 'highColumn' answers."""
    one, other = self.one, self.other
    #  int QHCandlestickModelMapper::highColumn() const
    self.assertAnswer(one.highColumn(), -1)
    self.assertAnswer(other.highColumn(), -1)

  def test_low_column(self) -> None:
    """What 'lowColumn' answers."""
    one, other = self.one, self.other
    #  int QHCandlestickModelMapper::lowColumn() const
    self.assertAnswer(one.lowColumn(), -1)
    self.assertAnswer(other.lowColumn(), -1)

  def test_close_column(self) -> None:
    """What 'closeColumn' answers."""
    one, other = self.one, self.other
    #  int QHCandlestickModelMapper::closeColumn() const
    self.assertAnswer(one.closeColumn(), -1)
    self.assertAnswer(other.closeColumn(), -1)

  def test_first_set_row(self) -> None:
    """What 'firstSetRow' answers."""
    one, other = self.one, self.other
    #  int QHCandlestickModelMapper::firstSetRow() const
    self.assertAnswer(one.firstSetRow(), -1)
    self.assertAnswer(other.firstSetRow(), -1)

  def test_last_set_row(self) -> None:
    """What 'lastSetRow' answers."""
    one, other = self.one, self.other
    #  int QHCandlestickModelMapper::lastSetRow() const
    self.assertAnswer(one.lastSetRow(), -1)
    self.assertAnswer(other.lastSetRow(), -1)

  def test_set_timestamp_column(self) -> None:
    """What 'setTimestampColumn' answers."""
    one, other = self.one, self.other
    #  void QHCandlestickModelMapper::setTimestampColumn(int timestampColumn)
    one.setTimestampColumn(2)
    self.assertAnswer(one.timestampColumn(), 2)
    self.assertAnswer(one.timestamp(), 2)
    other.setTimestampColumn(3)
    self.assertAnswer(other.timestampColumn(), 3)
    self.assertAnswer(other.timestamp(), 3)

  def test_set_open_column(self) -> None:
    """What 'setOpenColumn' answers."""
    one, other = self.one, self.other
    #  void QHCandlestickModelMapper::setOpenColumn(int openColumn)
    one.setOpenColumn(2)
    self.assertAnswer(one.openColumn(), 2)
    self.assertAnswer(one.open(), 2)
    other.setOpenColumn(3)
    self.assertAnswer(other.openColumn(), 3)
    self.assertAnswer(other.open(), 3)

  def test_set_high_column(self) -> None:
    """What 'setHighColumn' answers."""
    one, other = self.one, self.other
    #  void QHCandlestickModelMapper::setHighColumn(int highColumn)
    one.setHighColumn(2)
    self.assertAnswer(one.highColumn(), 2)
    self.assertAnswer(one.high(), 2)
    other.setHighColumn(3)
    self.assertAnswer(other.highColumn(), 3)
    self.assertAnswer(other.high(), 3)

  def test_set_low_column(self) -> None:
    """What 'setLowColumn' answers."""
    one, other = self.one, self.other
    #  void QHCandlestickModelMapper::setLowColumn(int lowColumn)
    one.setLowColumn(2)
    self.assertAnswer(one.lowColumn(), 2)
    self.assertAnswer(one.low(), 2)
    other.setLowColumn(3)
    self.assertAnswer(other.lowColumn(), 3)
    self.assertAnswer(other.low(), 3)

  def test_set_close_column(self) -> None:
    """What 'setCloseColumn' answers."""
    one, other = self.one, self.other
    #  void QHCandlestickModelMapper::setCloseColumn(int closeColumn)
    one.setCloseColumn(2)
    self.assertAnswer(one.closeColumn(), 2)
    self.assertAnswer(one.close(), 2)
    other.setCloseColumn(3)
    self.assertAnswer(other.closeColumn(), 3)
    self.assertAnswer(other.close(), 3)

  def test_set_first_set_row(self) -> None:
    """What 'setFirstSetRow' answers."""
    one, other = self.one, self.other
    #  void QHCandlestickModelMapper::setFirstSetRow(int firstSetRow)
    one.setFirstSetRow(2)
    self.assertAnswer(one.firstSetRow(), 2)
    self.assertAnswer(one.firstSetSection(), 2)
    other.setFirstSetRow(3)
    self.assertAnswer(other.firstSetRow(), 3)
    self.assertAnswer(other.firstSetSection(), 3)

  def test_set_last_set_row(self) -> None:
    """What 'setLastSetRow' answers."""
    one, other = self.one, self.other
    #  void QHCandlestickModelMapper::setLastSetRow(int lastSetRow)
    one.setLastSetRow(2)
    self.assertAnswer(one.lastSetRow(), 2)
    self.assertAnswer(one.lastSetSection(), 2)
    other.setLastSetRow(3)
    self.assertAnswer(other.lastSetRow(), 3)
    self.assertAnswer(other.lastSetSection(), 3)

  def test_made(self) -> None:
    """What a new QHCandlestickModelMapper answers."""
    #  QHCandlestickModelMapper::QHCandlestickModelMapper(QObject *parent)
    parent = QObject()
    made = QHCandlestickModelMapper(parent)
    parent2 = QObject()
    made = QHCandlestickModelMapper(parent2)
    made = QHCandlestickModelMapper()

  def test_timestamp_column_changed(self) -> None:
    """What 'timestampColumnChanged' answers."""
    one, other = self.one, self.other
    #  void QHCandlestickModelMapper::timestampColumnChanged()
    self.assertEmits(one.timestampColumnChanged, (), ())
    self.assertEmits(other.timestampColumnChanged, (), ())

  def test_open_column_changed(self) -> None:
    """What 'openColumnChanged' answers."""
    one, other = self.one, self.other
    #  void QHCandlestickModelMapper::openColumnChanged()
    self.assertEmits(one.openColumnChanged, (), ())
    self.assertEmits(other.openColumnChanged, (), ())

  def test_high_column_changed(self) -> None:
    """What 'highColumnChanged' answers."""
    one, other = self.one, self.other
    #  void QHCandlestickModelMapper::highColumnChanged()
    self.assertEmits(one.highColumnChanged, (), ())
    self.assertEmits(other.highColumnChanged, (), ())

  def test_low_column_changed(self) -> None:
    """What 'lowColumnChanged' answers."""
    one, other = self.one, self.other
    #  void QHCandlestickModelMapper::lowColumnChanged()
    self.assertEmits(one.lowColumnChanged, (), ())
    self.assertEmits(other.lowColumnChanged, (), ())

  def test_close_column_changed(self) -> None:
    """What 'closeColumnChanged' answers."""
    one, other = self.one, self.other
    #  void QHCandlestickModelMapper::closeColumnChanged()
    self.assertEmits(one.closeColumnChanged, (), ())
    self.assertEmits(other.closeColumnChanged, (), ())

  def test_first_set_row_changed(self) -> None:
    """What 'firstSetRowChanged' answers."""
    one, other = self.one, self.other
    #  void QHCandlestickModelMapper::firstSetRowChanged()
    self.assertEmits(one.firstSetRowChanged, (), ())
    self.assertEmits(other.firstSetRowChanged, (), ())

  def test_last_set_row_changed(self) -> None:
    """What 'lastSetRowChanged' answers."""
    one, other = self.one, self.other
    #  void QHCandlestickModelMapper::lastSetRowChanged()
    self.assertEmits(one.lastSetRowChanged, (), ())
    self.assertEmits(other.lastSetRowChanged, (), ())

class TestQHCandlestickModelMapperOfQt(TestQHCandlestickModelMapper):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
