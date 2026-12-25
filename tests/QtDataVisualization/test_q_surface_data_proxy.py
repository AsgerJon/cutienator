"""
TestQSurfaceDataProxy asks each function of QSurfaceDataProxy what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtDataVisualization import QSurface3DSeries
from cutienator.QtDataVisualization import QSurfaceDataProxy
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQSurfaceDataProxy(CharonTest):
  """The functions of QSurfaceDataProxy."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSurfaceDataProxy()
    self.other = QSurfaceDataProxy()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSurfaceDataProxy::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSurfaceDataProxy.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QSurfaceDataProxy.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSurfaceDataProxy.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSurfaceDataProxy.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QSurfaceDataProxy::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_series(self) -> None:
    """What 'series' answers."""
    one, other = self.one, self.other
    #  QSurface3DSeries *QSurfaceDataProxy::series() const
    self.assertIsNone(one.series())
    self.assertIsNone(other.series())

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QSurfaceDataProxy::rowCount() const
    self.assertAnswer(one.rowCount(), 0)
    self.assertAnswer(other.rowCount(), 0)

  def test_column_count(self) -> None:
    """What 'columnCount' answers."""
    one, other = self.one, self.other
    #  int QSurfaceDataProxy::columnCount() const
    self.assertAnswer(one.columnCount(), 0)
    self.assertAnswer(other.columnCount(), 0)

  def test_array(self) -> None:
    """What 'array' answers."""
    one, other = self.one, self.other
    #  const QSurfaceDataArray *QSurfaceDataProxy::array() const
    self.assertIsNotNone(one.array())
    self.assertIsNotNone(other.array())

  def test_made(self) -> None:
    """What a new QSurfaceDataProxy answers."""
    #  QSurfaceDataProxy::QSurfaceDataProxy(QObject *parent)
    parent = QObject()
    made = QSurfaceDataProxy(parent)
    parent2 = QObject()
    made = QSurfaceDataProxy(parent2)
    made = QSurfaceDataProxy()

  def test_remove_rows(self) -> None:
    """What 'removeRows' answers."""
    one, other = self.one, self.other
    #  void QSurfaceDataProxy::removeRows(int rowIndex, int removeCount)
    one.removeRows(2, 3)
    other.removeRows(3, 5)

  def test_array_reset(self) -> None:
    """What 'arrayReset' answers."""
    one, other = self.one, self.other
    #  void QSurfaceDataProxy::arrayReset()
    self.assertEmits(one.arrayReset, (), ())
    self.assertEmits(other.arrayReset, (), ())

  def test_rows_added(self) -> None:
    """What 'rowsAdded' answers."""
    one, other = self.one, self.other
    #  void QSurfaceDataProxy::rowsAdded(int startIndex, int count)
    self.assertEmits(one.rowsAdded, (2, 3), (2, 3))
    self.assertEmits(other.rowsAdded, (3, 5), (3, 5))

  def test_rows_changed(self) -> None:
    """What 'rowsChanged' answers."""
    one, other = self.one, self.other
    #  void QSurfaceDataProxy::rowsChanged(int startIndex, int count)
    self.assertEmits(one.rowsChanged, (2, 3), (2, 3))
    self.assertEmits(other.rowsChanged, (3, 5), (3, 5))

  def test_rows_removed(self) -> None:
    """What 'rowsRemoved' answers."""
    one, other = self.one, self.other
    #  void QSurfaceDataProxy::rowsRemoved(int startIndex, int count)
    self.assertEmits(one.rowsRemoved, (2, 3), (2, 3))
    self.assertEmits(other.rowsRemoved, (3, 5), (3, 5))

  def test_rows_inserted(self) -> None:
    """What 'rowsInserted' answers."""
    one, other = self.one, self.other
    #  void QSurfaceDataProxy::rowsInserted(int startIndex, int count)
    self.assertEmits(one.rowsInserted, (2, 3), (2, 3))
    self.assertEmits(other.rowsInserted, (3, 5), (3, 5))

  def test_item_changed(self) -> None:
    """What 'itemChanged' answers."""
    one, other = self.one, self.other
    #  void QSurfaceDataProxy::itemChanged(int rowIndex, int columnIndex)
    self.assertEmits(one.itemChanged, (2, 3), (2, 3))
    self.assertEmits(other.itemChanged, (3, 5), (3, 5))

  def test_row_count_changed(self) -> None:
    """What 'rowCountChanged' answers."""
    one, other = self.one, self.other
    #  void QSurfaceDataProxy::rowCountChanged(int count)
    self.assertEmits(one.rowCountChanged, (2,), (2,))
    self.assertEmits(other.rowCountChanged, (3,), (3,))

  def test_column_count_changed(self) -> None:
    """What 'columnCountChanged' answers."""
    one, other = self.one, self.other
    #  void QSurfaceDataProxy::columnCountChanged(int count)
    self.assertEmits(one.columnCountChanged, (2,), (2,))
    self.assertEmits(other.columnCountChanged, (3,), (3,))

  def test_series_changed(self) -> None:
    """What 'seriesChanged' answers."""
    one, other = self.one, self.other
    #  void QSurfaceDataProxy::seriesChanged(QSurface3DSeries *series)
    series = QSurface3DSeries()
    self.assertEmits(one.seriesChanged, (series,), (series,))
    series2 = QSurface3DSeries()
    self.assertEmits(other.seriesChanged, (series2,), (series2,))
