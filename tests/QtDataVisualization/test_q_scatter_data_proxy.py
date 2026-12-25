"""
TestQScatterDataProxy asks each function of QScatterDataProxy what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QObject
from cutienator.QtDataVisualization import QScatter3DSeries, QScatterDataItem
from cutienator.QtDataVisualization import QScatterDataProxy
from cutienator.QtGui import QGuiApplication, QQuaternion, QVector3D

from tests.charon_test import CharonTest


class TestQScatterDataProxy(CharonTest):
  """The functions of QScatterDataProxy."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QScatterDataProxy()
    self.other = QScatterDataProxy()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QScatterDataProxy::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QScatterDataProxy.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QScatterDataProxy.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QScatterDataProxy.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QScatterDataProxy.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QScatterDataProxy::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_series(self) -> None:
    """What 'series' answers."""
    one, other = self.one, self.other
    #  QScatter3DSeries *QScatterDataProxy::series() const
    self.assertIsNone(one.series())
    self.assertIsNone(other.series())

  def test_item_count(self) -> None:
    """What 'itemCount' answers."""
    one, other = self.one, self.other
    #  int QScatterDataProxy::itemCount() const
    self.assertAnswer(one.itemCount(), 0)
    self.assertAnswer(other.itemCount(), 0)

  def test_array(self) -> None:
    """What 'array' answers."""
    one, other = self.one, self.other
    #  const QScatterDataArray *QScatterDataProxy::array() const
    self.assertIsNotNone(one.array())
    self.assertIsNotNone(other.array())

  def test_made(self) -> None:
    """What a new QScatterDataProxy answers."""
    #  QScatterDataProxy::QScatterDataProxy(QObject *parent)
    parent = QObject()
    made = QScatterDataProxy(parent)
    parent2 = QObject()
    made = QScatterDataProxy(parent2)
    made = QScatterDataProxy()

  def test_add_item(self) -> None:
    """What 'addItem' answers."""
    one, other = self.one, self.other
    #  int QScatterDataProxy::addItem(const QScatterDataItem &item)
    self.assertAnswer(
        one.addItem(
            QScatterDataItem(
                QVector3D(1.5, -2.0, 0.5),
                QQuaternion(0.5, 0.5, -0.5, 0.5))),
        0)
    self.assertAnswer(one.itemCount(), 1)
    self.assertAnswer(other.addItem(QScatterDataItem()), 0)
    self.assertAnswer(other.itemCount(), 1)

  def test_add_items(self) -> None:
    """What 'addItems' answers."""
    one, other = self.one, self.other
    #  int QScatterDataProxy::addItems(const QScatterDataArray &items)
    self.assertAnswer(
        one.addItems(
            QList[QScatterDataItem](
                [
                    QScatterDataItem(
                        QVector3D(1.5, -2.0, 0.5),
                        QQuaternion(0.5, 0.5, -0.5, 0.5)),
                    QScatterDataItem(),
                    QScatterDataItem(
                        QVector3D(1.5, -2.0, 0.5),
                        QQuaternion(0.5, 0.5, -0.5, 0.5))])),
        0)
    self.assertAnswer(one.itemCount(), 3)
    self.assertAnswer(
        other.addItems(
            QList[QScatterDataItem](
                [
                    QScatterDataItem(),
                    QScatterDataItem(
                        QVector3D(1.5, -2.0, 0.5),
                        QQuaternion(0.5, 0.5, -0.5, 0.5)),
                    QScatterDataItem()])),
        0)
    self.assertAnswer(other.itemCount(), 3)

  def test_remove_items(self) -> None:
    """What 'removeItems' answers."""
    one, other = self.one, self.other
    #  void QScatterDataProxy::removeItems(int index, int removeCount)
    one.removeItems(2, 3)
    other.removeItems(3, 5)

  def test_array_reset(self) -> None:
    """What 'arrayReset' answers."""
    one, other = self.one, self.other
    #  void QScatterDataProxy::arrayReset()
    self.assertEmits(one.arrayReset, (), ())
    self.assertEmits(other.arrayReset, (), ())

  def test_items_added(self) -> None:
    """What 'itemsAdded' answers."""
    one, other = self.one, self.other
    #  void QScatterDataProxy::itemsAdded(int startIndex, int count)
    self.assertEmits(one.itemsAdded, (2, 3), (2, 3))
    self.assertEmits(other.itemsAdded, (3, 5), (3, 5))

  def test_items_changed(self) -> None:
    """What 'itemsChanged' answers."""
    one, other = self.one, self.other
    #  void QScatterDataProxy::itemsChanged(int startIndex, int count)
    self.assertEmits(one.itemsChanged, (2, 3), (2, 3))
    self.assertEmits(other.itemsChanged, (3, 5), (3, 5))

  def test_items_removed(self) -> None:
    """What 'itemsRemoved' answers."""
    one, other = self.one, self.other
    #  void QScatterDataProxy::itemsRemoved(int startIndex, int count)
    self.assertEmits(one.itemsRemoved, (2, 3), (2, 3))
    self.assertEmits(other.itemsRemoved, (3, 5), (3, 5))

  def test_items_inserted(self) -> None:
    """What 'itemsInserted' answers."""
    one, other = self.one, self.other
    #  void QScatterDataProxy::itemsInserted(int startIndex, int count)
    self.assertEmits(one.itemsInserted, (2, 3), (2, 3))
    self.assertEmits(other.itemsInserted, (3, 5), (3, 5))

  def test_item_count_changed(self) -> None:
    """What 'itemCountChanged' answers."""
    one, other = self.one, self.other
    #  void QScatterDataProxy::itemCountChanged(int count)
    self.assertEmits(one.itemCountChanged, (2,), (2,))
    self.assertEmits(other.itemCountChanged, (3,), (3,))

  def test_series_changed(self) -> None:
    """What 'seriesChanged' answers."""
    one, other = self.one, self.other
    #  void QScatterDataProxy::seriesChanged(QScatter3DSeries *series)
    series = QScatter3DSeries()
    self.assertEmits(one.seriesChanged, (series,), (series,))
    series2 = QScatter3DSeries()
    self.assertEmits(other.seriesChanged, (series2,), (series2,))
