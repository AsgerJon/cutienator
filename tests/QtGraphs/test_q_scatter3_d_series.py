"""
TestQScatter3DSeries asks each function of QScatter3DSeries what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QObject
from cutienator.QtGraphs import QScatter3DSeries, QScatterDataItem
from cutienator.QtGraphs import QScatterDataProxy, QValue3DAxis
from cutienator.QtGui import QGuiApplication, QVector3D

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
    #  qsizetype QScatter3DSeries::invalidSelectionIndex()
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
    #  qsizetype QScatter3DSeries::selectedItem() const
    self.assertAnswer(one.selectedItem(), -1)
    self.assertAnswer(other.selectedItem(), -1)

  def test_item_size(self) -> None:
    """What 'itemSize' answers."""
    one, other = self.one, self.other
    #  float QScatter3DSeries::itemSize() const
    self.assertAnswer(one.itemSize(), 0.0)
    self.assertAnswer(other.itemSize(), 0.0)

  def test_data_array(self) -> None:
    """What 'dataArray' answers."""
    one, other = self.one, self.other
    #  const QScatterDataArray &QScatter3DSeries::dataArray() const
    self.assertEqual(len(one.dataArray()), 0)
    self.assertEqual(len(other.dataArray()), 0)

  def test_scale_array(self) -> None:
    """What 'scaleArray' answers."""
    one, other = self.one, self.other
    #  const QList<QVector3D> &QScatter3DSeries::scaleArray() const
    self.assertAnswer(one.scaleArray(), QList[QVector3D]([]))
    self.assertAnswer(other.scaleArray(), QList[QVector3D]([]))

  def test_axis_x(self) -> None:
    """What 'axisX' answers."""
    one, other = self.one, self.other
    #  QValue3DAxis *QScatter3DSeries::axisX() const
    self.assertIsNone(one.axisX())
    self.assertIsNone(other.axisX())

  def test_axis_y(self) -> None:
    """What 'axisY' answers."""
    one, other = self.one, self.other
    #  QValue3DAxis *QScatter3DSeries::axisY() const
    self.assertIsNone(one.axisY())
    self.assertIsNone(other.axisY())

  def test_axis_z(self) -> None:
    """What 'axisZ' answers."""
    one, other = self.one, self.other
    #  QValue3DAxis *QScatter3DSeries::axisZ() const
    self.assertIsNone(one.axisZ())
    self.assertIsNone(other.axisZ())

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
    #  void QScatter3DSeries::setSelectedItem(qsizetype index)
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

  def test_set_data_array(self) -> None:
    """What 'setDataArray' answers."""
    one, other = self.one, self.other
    #  void QScatter3DSeries::setDataArray(const QScatterDataArray
    #      &newDataArray)
    one.setDataArray(
        QList[QScatterDataItem](
            [
                QScatterDataItem(1.5, 0.25, 3.0),
                QScatterDataItem(),
                QScatterDataItem(1.5, 0.25, 3.0)]))
    self.assertEqual(len(one.dataArray()), 3)
    other.setDataArray(
        QList[QScatterDataItem](
            [
                QScatterDataItem(),
                QScatterDataItem(1.5, 0.25, 3.0),
                QScatterDataItem()]))
    self.assertEqual(len(other.dataArray()), 3)

  def test_set_scale_array(self) -> None:
    """What 'setScaleArray' answers."""
    one, other = self.one, self.other
    #  void QScatter3DSeries::setScaleArray(const QList<QVector3D>
    #      &newScaleArray)
    one.setScaleArray(
        QList[QVector3D](
            [
                QVector3D(1.5, -2.0, 0.5),
                QVector3D(0.25, 3.0, 1.0),
                QVector3D(4.0, 0.5, -1.5)]))
    self.assertAnswer(
        one.scaleArray(),
        QList[QVector3D](
            [
                QVector3D(1.5, -2.0, 0.5),
                QVector3D(0.25, 3.0, 1.0),
                QVector3D(4.0, 0.5, -1.5)]))
    other.setScaleArray(
        QList[QVector3D](
            [
                QVector3D(0.25, 3.0, 1.0),
                QVector3D(4.0, 0.5, -1.5),
                QVector3D(1.5, -2.0, 0.5)]))
    self.assertAnswer(
        other.scaleArray(),
        QList[QVector3D](
            [
                QVector3D(0.25, 3.0, 1.0),
                QVector3D(4.0, 0.5, -1.5),
                QVector3D(1.5, -2.0, 0.5)]))

  def test_set_axis_x(self) -> None:
    """What 'setAxisX' answers."""
    one, other = self.one, self.other
    #  void QScatter3DSeries::setAxisX(QValue3DAxis *axis)
    axis = QValue3DAxis()
    one.setAxisX(axis)
    axis2 = QValue3DAxis()
    other.setAxisX(axis2)

  def test_set_axis_y(self) -> None:
    """What 'setAxisY' answers."""
    one, other = self.one, self.other
    #  void QScatter3DSeries::setAxisY(QValue3DAxis *axis)
    axis = QValue3DAxis()
    one.setAxisY(axis)
    axis2 = QValue3DAxis()
    other.setAxisY(axis2)

  def test_set_axis_z(self) -> None:
    """What 'setAxisZ' answers."""
    one, other = self.one, self.other
    #  void QScatter3DSeries::setAxisZ(QValue3DAxis *axis)
    axis = QValue3DAxis()
    one.setAxisZ(axis)
    axis2 = QValue3DAxis()
    other.setAxisZ(axis2)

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

  def test_clear_array(self) -> None:
    """What 'clearArray' answers."""
    one, other = self.one, self.other
    #  void QScatter3DSeries::clearArray()
    one.clearArray()
    other.clearArray()

  def test_clear_scale_array(self) -> None:
    """What 'clearScaleArray' answers."""
    one, other = self.one, self.other
    #  void QScatter3DSeries::clearScaleArray()
    one.clearScaleArray()
    other.clearScaleArray()

  def test_reset_axis_x(self) -> None:
    """What 'resetAxisX' answers."""
    one, other = self.one, self.other
    #  void QScatter3DSeries::resetAxisX()
    one.resetAxisX()
    other.resetAxisX()

  def test_reset_axis_y(self) -> None:
    """What 'resetAxisY' answers."""
    one, other = self.one, self.other
    #  void QScatter3DSeries::resetAxisY()
    one.resetAxisY()
    other.resetAxisY()

  def test_reset_axis_z(self) -> None:
    """What 'resetAxisZ' answers."""
    one, other = self.one, self.other
    #  void QScatter3DSeries::resetAxisZ()
    one.resetAxisZ()
    other.resetAxisZ()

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
    #  void QScatter3DSeries::selectedItemChanged(qsizetype index)
    self.assertEmits(one.selectedItemChanged, (2,), (2,))
    self.assertEmits(other.selectedItemChanged, (3,), (3,))

  def test_item_size_changed(self) -> None:
    """What 'itemSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QScatter3DSeries::itemSizeChanged(float size)
    self.assertEmits(one.itemSizeChanged, (1.5,), (1.5,))
    self.assertEmits(other.itemSizeChanged, (0.25,), (0.25,))

  def test_scale_array_changed(self) -> None:
    """What 'scaleArrayChanged' answers."""
    one, other = self.one, self.other
    #  void QScatter3DSeries::scaleArrayChanged(const QList<QVector3D>
    #      &scaleArray)
    self.assertEmits(
        one.scaleArrayChanged,
        (
            QList[QVector3D](
                [
                    QVector3D(1.5, -2.0, 0.5),
                    QVector3D(0.25, 3.0, 1.0),
                    QVector3D(4.0, 0.5, -1.5)]),),
        (
            QList[QVector3D](
                [
                    QVector3D(1.5, -2.0, 0.5),
                    QVector3D(0.25, 3.0, 1.0),
                    QVector3D(4.0, 0.5, -1.5)]),))
    self.assertEmits(
        other.scaleArrayChanged,
        (
            QList[QVector3D](
                [
                    QVector3D(0.25, 3.0, 1.0),
                    QVector3D(4.0, 0.5, -1.5),
                    QVector3D(1.5, -2.0, 0.5)]),),
        (
            QList[QVector3D](
                [
                    QVector3D(0.25, 3.0, 1.0),
                    QVector3D(4.0, 0.5, -1.5),
                    QVector3D(1.5, -2.0, 0.5)]),))

  def test_axis_xchanged(self) -> None:
    """What 'axisXChanged' answers."""
    one, other = self.one, self.other
    #  void QScatter3DSeries::axisXChanged(QValue3DAxis *axis)
    axis = QValue3DAxis()
    self.assertEmits(one.axisXChanged, (axis,), (axis,))
    axis2 = QValue3DAxis()
    self.assertEmits(other.axisXChanged, (axis2,), (axis2,))

  def test_axis_ychanged(self) -> None:
    """What 'axisYChanged' answers."""
    one, other = self.one, self.other
    #  void QScatter3DSeries::axisYChanged(QValue3DAxis *axis)
    axis = QValue3DAxis()
    self.assertEmits(one.axisYChanged, (axis,), (axis,))
    axis2 = QValue3DAxis()
    self.assertEmits(other.axisYChanged, (axis2,), (axis2,))

  def test_axis_zchanged(self) -> None:
    """What 'axisZChanged' answers."""
    one, other = self.one, self.other
    #  void QScatter3DSeries::axisZChanged(QValue3DAxis *axis)
    axis = QValue3DAxis()
    self.assertEmits(one.axisZChanged, (axis,), (axis,))
    axis2 = QValue3DAxis()
    self.assertEmits(other.axisZChanged, (axis2,), (axis2,))
