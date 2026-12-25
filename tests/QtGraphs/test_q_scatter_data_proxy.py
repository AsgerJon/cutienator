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
from cutienator.QtGraphs import QScatter3DSeries, QScatterDataItem
from cutienator.QtGraphs import QScatterDataProxy
from cutienator.QtGui import QGuiApplication, QVector3D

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
    #  qsizetype QScatterDataProxy::itemCount() const
    self.assertAnswer(one.itemCount(), 0)
    self.assertAnswer(other.itemCount(), 0)

  def test_made(self) -> None:
    """What a new QScatterDataProxy answers."""
    #  QScatterDataProxy::QScatterDataProxy(QObject *parent)
    parent = QObject()
    made = QScatterDataProxy(parent)
    parent2 = QObject()
    made = QScatterDataProxy(parent2)
    made = QScatterDataProxy()

  def test_reset_array(self) -> None:
    """What 'resetArray' answers."""
    one, other = self.one, self.other
    #  void QScatterDataProxy::resetArray(QScatterDataArray newArray)
    one.resetArray(
        QList[QScatterDataItem](
            [
                QScatterDataItem(1.5, 0.25, 3.0),
                QScatterDataItem(),
                QScatterDataItem(1.5, 0.25, 3.0)]))
    other.resetArray(
        QList[QScatterDataItem](
            [
                QScatterDataItem(),
                QScatterDataItem(1.5, 0.25, 3.0),
                QScatterDataItem()]))

  def test_reset_scale_array(self) -> None:
    """What 'resetScaleArray' answers."""
    one, other = self.one, self.other
    #  void QScatterDataProxy::resetScaleArray(QList<QVector3D> newArray)
    one.resetScaleArray(
        QList[QVector3D](
            [
                QVector3D(1.5, -2.0, 0.5),
                QVector3D(0.25, 3.0, 1.0),
                QVector3D(4.0, 0.5, -1.5)]))
    other.resetScaleArray(
        QList[QVector3D](
            [
                QVector3D(0.25, 3.0, 1.0),
                QVector3D(4.0, 0.5, -1.5),
                QVector3D(1.5, -2.0, 0.5)]))

  def test_array_reset(self) -> None:
    """What 'arrayReset' answers."""
    one, other = self.one, self.other
    #  void QScatterDataProxy::arrayReset()
    self.assertEmits(one.arrayReset, (), ())
    self.assertEmits(other.arrayReset, (), ())

  def test_scale_array_reset(self) -> None:
    """What 'scaleArrayReset' answers."""
    one, other = self.one, self.other
    #  void QScatterDataProxy::scaleArrayReset()
    self.assertEmits(one.scaleArrayReset, (), ())
    self.assertEmits(other.scaleArrayReset, (), ())

  def test_items_added(self) -> None:
    """What 'itemsAdded' answers."""
    one, other = self.one, self.other
    #  void QScatterDataProxy::itemsAdded(qsizetype startIndex, qsizetype
    #      count)
    self.assertEmits(one.itemsAdded, (2, 3), (2, 3))
    self.assertEmits(other.itemsAdded, (3, 5), (3, 5))

  def test_items_changed(self) -> None:
    """What 'itemsChanged' answers."""
    one, other = self.one, self.other
    #  void QScatterDataProxy::itemsChanged(qsizetype startIndex, qsizetype
    #      count)
    self.assertEmits(one.itemsChanged, (2, 3), (2, 3))
    self.assertEmits(other.itemsChanged, (3, 5), (3, 5))

  def test_items_removed(self) -> None:
    """What 'itemsRemoved' answers."""
    one, other = self.one, self.other
    #  void QScatterDataProxy::itemsRemoved(qsizetype startIndex, qsizetype
    #      count)
    self.assertEmits(one.itemsRemoved, (2, 3), (2, 3))
    self.assertEmits(other.itemsRemoved, (3, 5), (3, 5))

  def test_items_inserted(self) -> None:
    """What 'itemsInserted' answers."""
    one, other = self.one, self.other
    #  void QScatterDataProxy::itemsInserted(qsizetype startIndex, qsizetype
    #      count)
    self.assertEmits(one.itemsInserted, (2, 3), (2, 3))
    self.assertEmits(other.itemsInserted, (3, 5), (3, 5))

  def test_item_count_changed(self) -> None:
    """What 'itemCountChanged' answers."""
    one, other = self.one, self.other
    #  void QScatterDataProxy::itemCountChanged(qsizetype count)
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
