"""
TestQCustomSeries asks each function of QCustomSeries what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QMap, QObject, QVariant
from cutienator.QtGraphs import QAbstractSeries, QCustomSeries
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQCustomSeries(CharonTest):
  """The functions of QCustomSeries."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCustomSeries()
    self.other = QCustomSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QCustomSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QCustomSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QCustomSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCustomSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCustomSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QCustomSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QAbstractSeries::SeriesType QCustomSeries::type() const
    self.assertAnswer(one.type(), QAbstractSeries.SeriesType.Custom)
    self.assertAnswer(other.type(), QAbstractSeries.SeriesType.Custom)

  def test_data_items(self) -> None:
    """What 'dataItems' answers."""
    one, other = self.one, self.other
    #  QList<QCustomSeriesData *> QCustomSeries::dataItems() const
    self.assertEqual(len(one.dataItems()), 0)
    self.assertEqual(len(other.dataItems()), 0)

  def test_delegate(self) -> None:
    """What 'delegate' answers."""
    one, other = self.one, self.other
    #  QQmlComponent *QCustomSeries::delegate() const
    self.assertIsNone(one.delegate())
    self.assertIsNone(other.delegate())

  def test_made(self) -> None:
    """What a new QCustomSeries answers."""
    #  QCustomSeries::QCustomSeries(QObject *parent)
    parent = QObject()
    made = QCustomSeries(parent)
    parent2 = QObject()
    made = QCustomSeries(parent2)
    made = QCustomSeries()

  def test_map_x(self) -> None:
    """What 'mapX' answers."""
    one, other = self.one, self.other
    #  qreal QCustomSeries::mapX(qreal x)
    self.assertAnswer(one.mapX(1.5), 1.5)
    self.assertAnswer(other.mapX(0.25), 0.25)

  def test_map_y(self) -> None:
    """What 'mapY' answers."""
    one, other = self.one, self.other
    #  qreal QCustomSeries::mapY(qreal y)
    self.assertAnswer(one.mapY(1.5), 1.5)
    self.assertAnswer(other.mapY(0.25), 0.25)

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  void QCustomSeries::append(const QVariantMap &data)
    one.append(
        QMap[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))
    self.assertEqual(len(one.dataItems()), 1)
    self.assertEqual(len(one.children()), 1)
    other.append(
        QMap[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}))
    self.assertEqual(len(other.dataItems()), 1)
    self.assertEqual(len(other.children()), 1)
    #  void QCustomSeries::append()
    one.append()
    self.assertEqual(len(one.dataItems()), 2)
    self.assertEqual(len(one.children()), 2)
    other.append()
    self.assertEqual(len(other.dataItems()), 2)
    self.assertEqual(len(other.children()), 2)

  def test_insert(self) -> None:
    """What 'insert' answers."""
    one, other = self.one, self.other
    #  void QCustomSeries::insert(qsizetype index, const QVariantMap &data)
    one.insert(
        2,
        QMap[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))
    other.insert(
        3,
        QMap[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}))
    #  void QCustomSeries::insert(qsizetype index)
    one.insert(2)
    other.insert(3)

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  void QCustomSeries::remove(qsizetype index)
    one.remove(2)
    other.remove(3)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QCustomSeries::clear()
    one.clear()
    other.clear()

  def test_delegate_changed(self) -> None:
    """What 'delegateChanged' answers."""
    one, other = self.one, self.other
    #  void QCustomSeries::delegateChanged()
    self.assertEmits(one.delegateChanged, (), ())
    self.assertEmits(other.delegateChanged, (), ())

  def test_component_complete(self) -> None:
    """What 'componentComplete' answers."""
    one, other = self.one, self.other
    #  void QCustomSeries::componentComplete()
    one.componentComplete()
    self.assertAnswer(one.hasLoaded(), True)
    other.componentComplete()
    self.assertAnswer(other.hasLoaded(), True)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QCustomSeries::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)

class TestQCustomSeriesOfQt(TestQCustomSeries):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
