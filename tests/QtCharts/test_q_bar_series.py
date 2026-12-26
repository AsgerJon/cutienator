"""
TestQBarSeries asks each function of QBarSeries what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QAbstractSeries, QBarSeries
from cutienator.QtCore import QObject
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQBarSeries(CharonTest):
  """The functions of QBarSeries."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBarSeries()
    self.other = QBarSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QBarSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QBarSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QBarSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QBarSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QBarSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QBarSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QAbstractSeries::SeriesType QBarSeries::type() const
    self.assertAnswer(one.type(), QAbstractSeries.SeriesType.SeriesTypeBar)
    self.assertAnswer(other.type(), QAbstractSeries.SeriesType.SeriesTypeBar)

  def test_made(self) -> None:
    """What a new QBarSeries answers."""
    #  QBarSeries::QBarSeries(QObject *parent)
    parent = QObject()
    made = QBarSeries(parent)
    parent2 = QObject()
    made = QBarSeries(parent2)
    made = QBarSeries()

class TestQBarSeriesOfQt(TestQBarSeries):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
