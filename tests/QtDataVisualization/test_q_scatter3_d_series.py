"""
TestQScatter3DSeries asks each function of QScatter3DSeries what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtDataVisualization import QScatter3DSeries
from cutienator.QtDataVisualization import QScatterDataProxy
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQScatter3DSeries(CharonTest):
  """The functions of QScatter3DSeries."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QScatter3DSeries()
    self.other = QScatter3DSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QScatter3DSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QScatter3DSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QScatter3DSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QScatter3DSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QScatter3DSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_invalid_selection_index(self) -> None:
    """What 'invalidSelectionIndex' answers."""
    #  int QScatter3DSeries::invalidSelectionIndex()
    self.assertAnswer(QScatter3DSeries.invalidSelectionIndex(), -1)

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QScatter3DSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_data_proxy(self) -> None:
    """What 'dataProxy' answers."""
    one, other = self.one, self.other
    #  QScatterDataProxy *QScatter3DSeries::dataProxy() const
    self.assertIs(type(one.dataProxy()), QScatterDataProxy)
    self.assertIs(type(other.dataProxy()), QScatterDataProxy)

  def test_selected_item(self) -> None:
    """What 'selectedItem' answers."""
    one, other = self.one, self.other
    #  int QScatter3DSeries::selectedItem() const
    self.assertAnswer(one.selectedItem(), -1)
    self.assertAnswer(other.selectedItem(), -1)

  def test_item_size(self) -> None:
    """What 'itemSize' answers."""
    one, other = self.one, self.other
    #  float QScatter3DSeries::itemSize() const
    self.assertAnswer(one.itemSize(), 0.0)
    self.assertAnswer(other.itemSize(), 0.0)

  def test_set_data_proxy(self) -> None:
    """What 'setDataProxy' answers."""
    one, other = self.one, self.other
    #  void QScatter3DSeries::setDataProxy(QScatterDataProxy *proxy)
    proxy = QScatterDataProxy()
    one.setDataProxy(proxy)
    proxy2 = QScatterDataProxy()
    other.setDataProxy(proxy2)

  def test_set_selected_item(self) -> None:
    """What 'setSelectedItem' answers."""
    one, other = self.one, self.other
    #  void QScatter3DSeries::setSelectedItem(int index)
    one.setSelectedItem(2)
    self.assertAnswer(one.selectedItem(), 2)
    other.setSelectedItem(3)
    self.assertAnswer(other.selectedItem(), 3)

  def test_set_item_size(self) -> None:
    """What 'setItemSize' answers."""
    one, other = self.one, self.other
    #  void QScatter3DSeries::setItemSize(float size)
    one.setItemSize(1.5)
    other.setItemSize(0.25)
    self.assertAnswer(other.itemSize(), 0.25)

  def test_made(self) -> None:
    """What a new QScatter3DSeries answers."""
    #  QScatter3DSeries::QScatter3DSeries(QScatterDataProxy *dataProxy,
    #      QObject *parent)
    dataProxy3 = QScatterDataProxy()
    parent = QObject()
    made = QScatter3DSeries(dataProxy3, parent)
    dataProxy4 = QScatterDataProxy()
    parent2 = QObject()
    made = QScatter3DSeries(dataProxy4, parent2)
    dataProxy5 = QScatterDataProxy()
    made = QScatter3DSeries(dataProxy5)
    #  QScatter3DSeries::QScatter3DSeries(QObject *parent)
    parent3 = QObject()
    made = QScatter3DSeries(parent3)
    parent4 = QObject()
    made = QScatter3DSeries(parent4)
    made = QScatter3DSeries()

  def test_data_proxy_changed(self) -> None:
    """What 'dataProxyChanged' answers."""
    one, other = self.one, self.other
    #  void QScatter3DSeries::dataProxyChanged(QScatterDataProxy *proxy)
    proxy = QScatterDataProxy()
    self.assertEmits(one.dataProxyChanged, (proxy,), (proxy,))
    proxy2 = QScatterDataProxy()
    self.assertEmits(other.dataProxyChanged, (proxy2,), (proxy2,))

  def test_selected_item_changed(self) -> None:
    """What 'selectedItemChanged' answers."""
    one, other = self.one, self.other
    #  void QScatter3DSeries::selectedItemChanged(int index)
    self.assertEmits(one.selectedItemChanged, (2,), (2,))
    self.assertEmits(other.selectedItemChanged, (3,), (3,))

  def test_item_size_changed(self) -> None:
    """What 'itemSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QScatter3DSeries::itemSizeChanged(float size)
    self.assertEmits(one.itemSizeChanged, (1.5,), (1.5,))
    self.assertEmits(other.itemSizeChanged, (0.25,), (0.25,))
