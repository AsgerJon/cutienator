"""
TestQCandlestickModelMapper asks each function of QCandlestickModelMapper
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QCandlestickModelMapper, QCandlestickSeries
from cutienator.QtCharts import QHCandlestickModelMapper
from cutienator.QtCore import QStringList, QStringListModel, Qt
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQCandlestickModelMapper(CharonTest):
  """The functions of QCandlestickModelMapper."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHCandlestickModelMapper()
    self.other = QHCandlestickModelMapper()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QCandlestickModelMapper::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QCandlestickModelMapper.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QCandlestickModelMapper.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QCandlestickModelMapper.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCandlestickModelMapper.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QCandlestickModelMapper::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  QAbstractItemModel *QCandlestickModelMapper::model() const
    self.assertIsNone(one.model())
    self.assertIsNone(other.model())

  def test_series(self) -> None:
    """What 'series' answers."""
    one, other = self.one, self.other
    #  QCandlestickSeries *QCandlestickModelMapper::series() const
    self.assertIsNone(one.series())
    self.assertIsNone(other.series())

  def test_orientation(self) -> None:
    """What 'orientation' answers."""
    one, other = self.one, self.other
    #  Qt::Orientation QCandlestickModelMapper::orientation() const
    self.assertAnswer(one.orientation(), Qt.Orientation.Horizontal)
    self.assertAnswer(other.orientation(), Qt.Orientation.Horizontal)

  def test_timestamp(self) -> None:
    """What 'timestamp' answers."""
    one, other = self.one, self.other
    #  int QCandlestickModelMapper::timestamp() const
    self.assertAnswer(one.timestamp(), -1)
    self.assertAnswer(other.timestamp(), -1)

  def test_open(self) -> None:
    """What 'open' answers."""
    one, other = self.one, self.other
    #  int QCandlestickModelMapper::open() const
    self.assertAnswer(one.open(), -1)
    self.assertAnswer(other.open(), -1)

  def test_high(self) -> None:
    """What 'high' answers."""
    one, other = self.one, self.other
    #  int QCandlestickModelMapper::high() const
    self.assertAnswer(one.high(), -1)
    self.assertAnswer(other.high(), -1)

  def test_low(self) -> None:
    """What 'low' answers."""
    one, other = self.one, self.other
    #  int QCandlestickModelMapper::low() const
    self.assertAnswer(one.low(), -1)
    self.assertAnswer(other.low(), -1)

  def test_close(self) -> None:
    """What 'close' answers."""
    one, other = self.one, self.other
    #  int QCandlestickModelMapper::close() const
    self.assertAnswer(one.close(), -1)
    self.assertAnswer(other.close(), -1)

  def test_first_set_section(self) -> None:
    """What 'firstSetSection' answers."""
    one, other = self.one, self.other
    #  int QCandlestickModelMapper::firstSetSection() const
    self.assertAnswer(one.firstSetSection(), -1)
    self.assertAnswer(other.firstSetSection(), -1)

  def test_last_set_section(self) -> None:
    """What 'lastSetSection' answers."""
    one, other = self.one, self.other
    #  int QCandlestickModelMapper::lastSetSection() const
    self.assertAnswer(one.lastSetSection(), -1)
    self.assertAnswer(other.lastSetSection(), -1)

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QCandlestickModelMapper::setModel(QAbstractItemModel *model)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModel(model)
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModel(model2)

  def test_set_series(self) -> None:
    """What 'setSeries' answers."""
    one, other = self.one, self.other
    #  void QCandlestickModelMapper::setSeries(QCandlestickSeries *series)
    series = QCandlestickSeries()
    one.setSeries(series)
    series2 = QCandlestickSeries()
    other.setSeries(series2)

  def test_set_timestamp(self) -> None:
    """What 'setTimestamp' answers."""
    one, other = self.one, self.other
    #  void QCandlestickModelMapper::setTimestamp(int timestamp)
    one.setTimestamp(2)
    self.assertAnswer(one.timestamp(), 2)
    other.setTimestamp(3)
    self.assertAnswer(other.timestamp(), 3)

  def test_set_open(self) -> None:
    """What 'setOpen' answers."""
    one, other = self.one, self.other
    #  void QCandlestickModelMapper::setOpen(int open)
    one.setOpen(2)
    self.assertAnswer(one.open(), 2)
    other.setOpen(3)
    self.assertAnswer(other.open(), 3)

  def test_set_high(self) -> None:
    """What 'setHigh' answers."""
    one, other = self.one, self.other
    #  void QCandlestickModelMapper::setHigh(int high)
    one.setHigh(2)
    self.assertAnswer(one.high(), 2)
    other.setHigh(3)
    self.assertAnswer(other.high(), 3)

  def test_set_low(self) -> None:
    """What 'setLow' answers."""
    one, other = self.one, self.other
    #  void QCandlestickModelMapper::setLow(int low)
    one.setLow(2)
    self.assertAnswer(one.low(), 2)
    other.setLow(3)
    self.assertAnswer(other.low(), 3)

  def test_set_close(self) -> None:
    """What 'setClose' answers."""
    one, other = self.one, self.other
    #  void QCandlestickModelMapper::setClose(int close)
    one.setClose(2)
    self.assertAnswer(one.close(), 2)
    other.setClose(3)
    self.assertAnswer(other.close(), 3)

  def test_set_first_set_section(self) -> None:
    """What 'setFirstSetSection' answers."""
    one, other = self.one, self.other
    #  void QCandlestickModelMapper::setFirstSetSection(int firstSetSection)
    one.setFirstSetSection(2)
    self.assertAnswer(one.firstSetSection(), 2)
    other.setFirstSetSection(3)
    self.assertAnswer(other.firstSetSection(), 3)

  def test_set_last_set_section(self) -> None:
    """What 'setLastSetSection' answers."""
    one, other = self.one, self.other
    #  void QCandlestickModelMapper::setLastSetSection(int lastSetSection)
    one.setLastSetSection(2)
    self.assertAnswer(one.lastSetSection(), 2)
    other.setLastSetSection(3)
    self.assertAnswer(other.lastSetSection(), 3)

  def test_model_replaced(self) -> None:
    """What 'modelReplaced' answers."""
    one, other = self.one, self.other
    #  void QCandlestickModelMapper::modelReplaced()
    self.assertEmits(one.modelReplaced, (), ())
    self.assertEmits(other.modelReplaced, (), ())

  def test_series_replaced(self) -> None:
    """What 'seriesReplaced' answers."""
    one, other = self.one, self.other
    #  void QCandlestickModelMapper::seriesReplaced()
    self.assertEmits(one.seriesReplaced, (), ())
    self.assertEmits(other.seriesReplaced, (), ())

class TestQCandlestickModelMapperOfQt(TestQCandlestickModelMapper):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
