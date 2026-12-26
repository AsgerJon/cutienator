"""
TestQScatterSeries asks each function of QScatterSeries what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGraphs import QAbstractSeries, QScatterSeries
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQScatterSeries(CharonTest):
  """The functions of QScatterSeries."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QScatterSeries()
    self.other = QScatterSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QScatterSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QScatterSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QScatterSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QScatterSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QScatterSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QScatterSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QAbstractSeries::SeriesType QScatterSeries::type() const
    self.assertAnswer(one.type(), QAbstractSeries.SeriesType.Scatter)
    self.assertAnswer(other.type(), QAbstractSeries.SeriesType.Scatter)

  def test_made(self) -> None:
    """What a new QScatterSeries answers."""
    #  QScatterSeries::QScatterSeries(QObject *parent)
    parent = QObject()
    made = QScatterSeries(parent)
    parent2 = QObject()
    made = QScatterSeries(parent2)
    made = QScatterSeries()

  def test_component_complete(self) -> None:
    """What 'componentComplete' answers."""
    one, other = self.one, self.other
    #  void QScatterSeries::componentComplete()
    one.componentComplete()
    self.assertAnswer(one.hasLoaded(), True)
    other.componentComplete()
    self.assertAnswer(other.hasLoaded(), True)

class TestQScatterSeriesOfQt(TestQScatterSeries):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
