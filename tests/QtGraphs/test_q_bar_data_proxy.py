"""
TestQBarDataProxy asks each function of QBarDataProxy what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QObject, QStringList
from cutienator.QtGraphs import QBar3DSeries, QBarDataItem, QBarDataProxy
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQBarDataProxy(CharonTest):
  """The functions of QBarDataProxy."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBarDataProxy()
    self.other = QBarDataProxy()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QBarDataProxy::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QBarDataProxy.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QBarDataProxy.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QBarDataProxy.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QBarDataProxy.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QBarDataProxy::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_series(self) -> None:
    """What 'series' answers."""
    one, other = self.one, self.other
    #  QBar3DSeries *QBarDataProxy::series() const
    self.assertIsNone(one.series())
    self.assertIsNone(other.series())

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  qsizetype QBarDataProxy::rowCount() const
    self.assertAnswer(one.rowCount(), 0)
    self.assertAnswer(other.rowCount(), 0)

  def test_col_count(self) -> None:
    """What 'colCount' answers."""
    one, other = self.one, self.other
    #  qsizetype QBarDataProxy::colCount() const
    self.assertAnswer(one.colCount(), 0)
    self.assertAnswer(other.colCount(), 0)

  def test_made(self) -> None:
    """What a new QBarDataProxy answers."""
    #  QBarDataProxy::QBarDataProxy(QObject *parent)
    parent = QObject()
    made = QBarDataProxy(parent)
    parent2 = QObject()
    made = QBarDataProxy(parent2)
    made = QBarDataProxy()

  def test_reset_array(self) -> None:
    """What 'resetArray' answers."""
    one, other = self.one, self.other
    #  void QBarDataProxy::resetArray(QBarDataArray newArray)
    one.resetArray(
        QList[QList[QBarDataItem]](
            [
                QList[QBarDataItem](
                    [
                        QBarDataItem(1.5, 0.25),
                        QBarDataItem(),
                        QBarDataItem(1.5, 0.25)]),
                QList[QBarDataItem](
                    [
                        QBarDataItem(),
                        QBarDataItem(1.5, 0.25),
                        QBarDataItem()]),
                QList[QBarDataItem](
                    [
                        QBarDataItem(1.5, 0.25),
                        QBarDataItem(),
                        QBarDataItem(1.5, 0.25)])]))
    other.resetArray(
        QList[QList[QBarDataItem]](
            [
                QList[QBarDataItem](
                    [
                        QBarDataItem(),
                        QBarDataItem(1.5, 0.25),
                        QBarDataItem()]),
                QList[QBarDataItem](
                    [
                        QBarDataItem(1.5, 0.25),
                        QBarDataItem(),
                        QBarDataItem(1.5, 0.25)]),
                QList[QBarDataItem](
                    [
                        QBarDataItem(),
                        QBarDataItem(1.5, 0.25),
                        QBarDataItem()])]))
    #  void QBarDataProxy::resetArray(QBarDataArray newArray, QStringList
    #      rowLabels, QStringList columnLabels)
    one.resetArray(
        QList[QList[QBarDataItem]](
            [
                QList[QBarDataItem](
                    [
                        QBarDataItem(1.5, 0.25),
                        QBarDataItem(),
                        QBarDataItem(1.5, 0.25)]),
                QList[QBarDataItem](
                    [
                        QBarDataItem(),
                        QBarDataItem(1.5, 0.25),
                        QBarDataItem()]),
                QList[QBarDataItem](
                    [
                        QBarDataItem(1.5, 0.25),
                        QBarDataItem(),
                        QBarDataItem(1.5, 0.25)])]),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    other.resetArray(
        QList[QList[QBarDataItem]](
            [
                QList[QBarDataItem](
                    [
                        QBarDataItem(),
                        QBarDataItem(1.5, 0.25),
                        QBarDataItem()]),
                QList[QBarDataItem](
                    [
                        QBarDataItem(1.5, 0.25),
                        QBarDataItem(),
                        QBarDataItem(1.5, 0.25)]),
                QList[QBarDataItem](
                    [
                        QBarDataItem(),
                        QBarDataItem(1.5, 0.25),
                        QBarDataItem()])]),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),
        QStringList(['p', 'q', 'r', 's', 't', 'u', 'v', 'w']))

  def test_remove_rows(self) -> None:
    """What 'removeRows' answers."""
    one, other = self.one, self.other
    #  void QBarDataProxy::removeRows(qsizetype rowIndex, qsizetype
    #      removeCount, RemoveLabels removeLabels)
    one.removeRows(2, 3, QBarDataProxy.RemoveLabels.Yes)
    other.removeRows(3, 5, QBarDataProxy.RemoveLabels.Yes)
    one.removeRows(2, 3)

  def test_array_reset(self) -> None:
    """What 'arrayReset' answers."""
    one, other = self.one, self.other
    #  void QBarDataProxy::arrayReset()
    self.assertEmits(one.arrayReset, (), ())
    self.assertEmits(other.arrayReset, (), ())

  def test_rows_added(self) -> None:
    """What 'rowsAdded' answers."""
    one, other = self.one, self.other
    #  void QBarDataProxy::rowsAdded(qsizetype startIndex, qsizetype count)
    self.assertEmits(one.rowsAdded, (2, 3), (2, 3))
    self.assertEmits(other.rowsAdded, (3, 5), (3, 5))

  def test_rows_changed(self) -> None:
    """What 'rowsChanged' answers."""
    one, other = self.one, self.other
    #  void QBarDataProxy::rowsChanged(qsizetype startIndex, qsizetype count)
    self.assertEmits(one.rowsChanged, (2, 3), (2, 3))
    self.assertEmits(other.rowsChanged, (3, 5), (3, 5))

  def test_rows_removed(self) -> None:
    """What 'rowsRemoved' answers."""
    one, other = self.one, self.other
    #  void QBarDataProxy::rowsRemoved(qsizetype startIndex, qsizetype count)
    self.assertEmits(one.rowsRemoved, (2, 3), (2, 3))
    self.assertEmits(other.rowsRemoved, (3, 5), (3, 5))

  def test_rows_inserted(self) -> None:
    """What 'rowsInserted' answers."""
    one, other = self.one, self.other
    #  void QBarDataProxy::rowsInserted(qsizetype startIndex, qsizetype
    #      count)
    self.assertEmits(one.rowsInserted, (2, 3), (2, 3))
    self.assertEmits(other.rowsInserted, (3, 5), (3, 5))

  def test_item_changed(self) -> None:
    """What 'itemChanged' answers."""
    one, other = self.one, self.other
    #  void QBarDataProxy::itemChanged(qsizetype rowIndex, qsizetype
    #      columnIndex)
    self.assertEmits(one.itemChanged, (2, 3), (2, 3))
    self.assertEmits(other.itemChanged, (3, 5), (3, 5))

  def test_row_count_changed(self) -> None:
    """What 'rowCountChanged' answers."""
    one, other = self.one, self.other
    #  void QBarDataProxy::rowCountChanged(qsizetype count)
    self.assertEmits(one.rowCountChanged, (2,), (2,))
    self.assertEmits(other.rowCountChanged, (3,), (3,))

  def test_col_count_changed(self) -> None:
    """What 'colCountChanged' answers."""
    one, other = self.one, self.other
    #  void QBarDataProxy::colCountChanged(qsizetype count)
    self.assertEmits(one.colCountChanged, (2,), (2,))
    self.assertEmits(other.colCountChanged, (3,), (3,))

  def test_series_changed(self) -> None:
    """What 'seriesChanged' answers."""
    one, other = self.one, self.other
    #  void QBarDataProxy::seriesChanged(QBar3DSeries *series)
    series = QBar3DSeries()
    self.assertEmits(one.seriesChanged, (series,), (series,))
    series2 = QBar3DSeries()
    self.assertEmits(other.seriesChanged, (series2,), (series2,))
