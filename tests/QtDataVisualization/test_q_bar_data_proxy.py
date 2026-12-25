"""
TestQBarDataProxy asks each function of QBarDataProxy what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QStringList
from cutienator.QtDataVisualization import QBar3DSeries, QBarDataProxy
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
    #  int QBarDataProxy::rowCount() const
    self.assertAnswer(one.rowCount(), 0)
    self.assertAnswer(other.rowCount(), 0)

  def test_row_labels(self) -> None:
    """What 'rowLabels' answers."""
    one, other = self.one, self.other
    #  QStringList QBarDataProxy::rowLabels() const
    self.assertAnswer(one.rowLabels(), QStringList([]))
    self.assertAnswer(other.rowLabels(), QStringList([]))

  def test_column_labels(self) -> None:
    """What 'columnLabels' answers."""
    one, other = self.one, self.other
    #  QStringList QBarDataProxy::columnLabels() const
    self.assertAnswer(one.columnLabels(), QStringList([]))
    self.assertAnswer(other.columnLabels(), QStringList([]))

  def test_array(self) -> None:
    """What 'array' answers."""
    one, other = self.one, self.other
    #  const QBarDataArray *QBarDataProxy::array() const
    self.assertIsNotNone(one.array())
    self.assertIsNotNone(other.array())

  def test_set_row_labels(self) -> None:
    """What 'setRowLabels' answers."""
    one, other = self.one, self.other
    #  void QBarDataProxy::setRowLabels(const QStringList &labels)
    one.setRowLabels(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.rowLabels(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setRowLabels(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.rowLabels(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_column_labels(self) -> None:
    """What 'setColumnLabels' answers."""
    one, other = self.one, self.other
    #  void QBarDataProxy::setColumnLabels(const QStringList &labels)
    one.setColumnLabels(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.columnLabels(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setColumnLabels(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.columnLabels(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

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
    #  void QBarDataProxy::resetArray()
    one.resetArray()
    other.resetArray()

  def test_remove_rows(self) -> None:
    """What 'removeRows' answers."""
    one, other = self.one, self.other
    #  void QBarDataProxy::removeRows(int rowIndex, int removeCount, bool
    #      removeLabels)
    one.removeRows(2, 3, True)
    other.removeRows(3, 5, False)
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
    #  void QBarDataProxy::rowsAdded(int startIndex, int count)
    self.assertEmits(one.rowsAdded, (2, 3), (2, 3))
    self.assertEmits(other.rowsAdded, (3, 5), (3, 5))

  def test_rows_changed(self) -> None:
    """What 'rowsChanged' answers."""
    one, other = self.one, self.other
    #  void QBarDataProxy::rowsChanged(int startIndex, int count)
    self.assertEmits(one.rowsChanged, (2, 3), (2, 3))
    self.assertEmits(other.rowsChanged, (3, 5), (3, 5))

  def test_rows_removed(self) -> None:
    """What 'rowsRemoved' answers."""
    one, other = self.one, self.other
    #  void QBarDataProxy::rowsRemoved(int startIndex, int count)
    self.assertEmits(one.rowsRemoved, (2, 3), (2, 3))
    self.assertEmits(other.rowsRemoved, (3, 5), (3, 5))

  def test_rows_inserted(self) -> None:
    """What 'rowsInserted' answers."""
    one, other = self.one, self.other
    #  void QBarDataProxy::rowsInserted(int startIndex, int count)
    self.assertEmits(one.rowsInserted, (2, 3), (2, 3))
    self.assertEmits(other.rowsInserted, (3, 5), (3, 5))

  def test_item_changed(self) -> None:
    """What 'itemChanged' answers."""
    one, other = self.one, self.other
    #  void QBarDataProxy::itemChanged(int rowIndex, int columnIndex)
    self.assertEmits(one.itemChanged, (2, 3), (2, 3))
    self.assertEmits(other.itemChanged, (3, 5), (3, 5))

  def test_row_count_changed(self) -> None:
    """What 'rowCountChanged' answers."""
    one, other = self.one, self.other
    #  void QBarDataProxy::rowCountChanged(int count)
    self.assertEmits(one.rowCountChanged, (2,), (2,))
    self.assertEmits(other.rowCountChanged, (3,), (3,))

  def test_row_labels_changed(self) -> None:
    """What 'rowLabelsChanged' answers."""
    one, other = self.one, self.other
    #  void QBarDataProxy::rowLabelsChanged()
    self.assertEmits(one.rowLabelsChanged, (), ())
    self.assertEmits(other.rowLabelsChanged, (), ())

  def test_column_labels_changed(self) -> None:
    """What 'columnLabelsChanged' answers."""
    one, other = self.one, self.other
    #  void QBarDataProxy::columnLabelsChanged()
    self.assertEmits(one.columnLabelsChanged, (), ())
    self.assertEmits(other.columnLabelsChanged, (), ())

  def test_series_changed(self) -> None:
    """What 'seriesChanged' answers."""
    one, other = self.one, self.other
    #  void QBarDataProxy::seriesChanged(QBar3DSeries *series)
    series = QBar3DSeries()
    self.assertEmits(one.seriesChanged, (series,), (series,))
    series2 = QBar3DSeries()
    self.assertEmits(other.seriesChanged, (series2,), (series2,))
