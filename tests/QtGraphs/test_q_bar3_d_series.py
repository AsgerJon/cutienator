"""
TestQBar3DSeries asks each function of QBar3DSeries what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QObject, QPoint, QStringList
from cutienator.QtGraphs import QBar3DSeries, QBarDataItem, QBarDataProxy
from cutienator.QtGraphs import QCategory3DAxis, QValue3DAxis
from cutienator.QtGui import QColor, QGuiApplication, QQuaternion

from tests.charon_test import CharonTest


class TestQBar3DSeries(CharonTest):
  """The functions of QBar3DSeries."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBar3DSeries()
    self.other = QBar3DSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QBar3DSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QBar3DSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QBar3DSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QBar3DSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QBar3DSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_invalid_selection_position(self) -> None:
    """What 'invalidSelectionPosition' answers."""
    #  QPoint QBar3DSeries::invalidSelectionPosition()
    self.assertAnswer(
        QBar3DSeries.invalidSelectionPosition(), QPoint(-1, -1))

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QBar3DSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_data_proxy(self) -> None:
    """What 'dataProxy' answers."""
    one, other = self.one, self.other
    #  QBarDataProxy *QBar3DSeries::dataProxy() const
    self.assertIs(type(one.dataProxy()), QBarDataProxy)
    self.assertIs(type(other.dataProxy()), QBarDataProxy)

  def test_selected_bar(self) -> None:
    """What 'selectedBar' answers."""
    one, other = self.one, self.other
    #  QPoint QBar3DSeries::selectedBar() const
    self.assertAnswer(one.selectedBar(), QPoint(-1, -1))
    self.assertAnswer(other.selectedBar(), QPoint(-1, -1))

  def test_mesh_angle(self) -> None:
    """What 'meshAngle' answers."""
    one, other = self.one, self.other
    #  float QBar3DSeries::meshAngle() const
    self.assertAnswer(one.meshAngle(), 0.0)
    self.assertAnswer(other.meshAngle(), 0.0)

  def test_row_colors(self) -> None:
    """What 'rowColors' answers."""
    one, other = self.one, self.other
    #  QList<QColor> QBar3DSeries::rowColors() const
    self.assertAnswer(one.rowColors(), QList[QColor]([]))
    self.assertAnswer(other.rowColors(), QList[QColor]([]))

  def test_is_value_coloring_enabled(self) -> None:
    """What 'isValueColoringEnabled' answers."""
    one, other = self.one, self.other
    #  bool QBar3DSeries::isValueColoringEnabled() const
    self.assertAnswer(one.isValueColoringEnabled(), False)
    self.assertAnswer(other.isValueColoringEnabled(), False)

  def test_data_array(self) -> None:
    """What 'dataArray' answers."""
    one, other = self.one, self.other
    #  const QBarDataArray &QBar3DSeries::dataArray() const
    self.assertAnswer(one.dataArray(), QList[QList[QBarDataItem]]([]))
    self.assertAnswer(other.dataArray(), QList[QList[QBarDataItem]]([]))

  def test_row_labels(self) -> None:
    """What 'rowLabels' answers."""
    one, other = self.one, self.other
    #  QStringList QBar3DSeries::rowLabels() const
    self.assertAnswer(one.rowLabels(), QStringList([]))
    self.assertAnswer(other.rowLabels(), QStringList([]))

  def test_column_labels(self) -> None:
    """What 'columnLabels' answers."""
    one, other = self.one, self.other
    #  QStringList QBar3DSeries::columnLabels() const
    self.assertAnswer(one.columnLabels(), QStringList([]))
    self.assertAnswer(other.columnLabels(), QStringList([]))

  def test_custom_row_labels(self) -> None:
    """What 'customRowLabels' answers."""
    one, other = self.one, self.other
    #  QStringList QBar3DSeries::customRowLabels() const
    self.assertAnswer(one.customRowLabels(), QStringList([]))
    self.assertAnswer(other.customRowLabels(), QStringList([]))

  def test_custom_column_labels(self) -> None:
    """What 'customColumnLabels' answers."""
    one, other = self.one, self.other
    #  QStringList QBar3DSeries::customColumnLabels() const
    self.assertAnswer(one.customColumnLabels(), QStringList([]))
    self.assertAnswer(other.customColumnLabels(), QStringList([]))

  def test_row_axis(self) -> None:
    """What 'rowAxis' answers."""
    one, other = self.one, self.other
    #  QCategory3DAxis *QBar3DSeries::rowAxis() const
    self.assertIsNone(one.rowAxis())
    self.assertIsNone(other.rowAxis())

  def test_value_axis(self) -> None:
    """What 'valueAxis' answers."""
    one, other = self.one, self.other
    #  QValue3DAxis *QBar3DSeries::valueAxis() const
    self.assertIsNone(one.valueAxis())
    self.assertIsNone(other.valueAxis())

  def test_column_axis(self) -> None:
    """What 'columnAxis' answers."""
    one, other = self.one, self.other
    #  QCategory3DAxis *QBar3DSeries::columnAxis() const
    self.assertIsNone(one.columnAxis())
    self.assertIsNone(other.columnAxis())

  def test_set_data_proxy(self) -> None:
    """What 'setDataProxy' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::setDataProxy(QBarDataProxy *proxy)
    proxy = QBarDataProxy()
    one.setDataProxy(proxy)
    proxy2 = QBarDataProxy()
    other.setDataProxy(proxy2)

  def test_set_selected_bar(self) -> None:
    """What 'setSelectedBar' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::setSelectedBar(QPoint position)
    one.setSelectedBar(QPoint(3, -4))
    self.assertAnswer(one.selectedBar(), QPoint(3, -4))
    other.setSelectedBar(QPoint(-7, 5))
    self.assertAnswer(other.selectedBar(), QPoint(-7, 5))

  def test_set_mesh_angle(self) -> None:
    """What 'setMeshAngle' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::setMeshAngle(float angle)
    one.setMeshAngle(1.5)
    self.assertAnswer(one.meshAngle(), 1.4998201131820679)
    self.assertAnswer(
        one.meshRotation(), QQuaternion(0.99991435, 0.0, 0.013089596, 0.0))
    other.setMeshAngle(0.25)
    self.assertAnswer(other.meshAngle(), 0.2502290904521942)
    self.assertAnswer(
        other.meshRotation(), QQuaternion(0.9999976, 0.0, 0.00218166, 0.0))

  def test_set_row_colors(self) -> None:
    """What 'setRowColors' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::setRowColors(const QList<QColor> &colors)
    one.setRowColors(
        QList[QColor](
            [
                QColor(12, 34, 56),
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127)]))
    self.assertAnswer(
        one.rowColors(),
        QList[QColor](
            [
                QColor(12, 34, 56, 255),
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127, 255)]))
    other.setRowColors(
        QList[QColor](
            [
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127),
                QColor(12, 34, 56)]))
    self.assertAnswer(
        other.rowColors(),
        QList[QColor](
            [
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127, 255),
                QColor(12, 34, 56, 255)]))

  def test_set_value_coloring_enabled(self) -> None:
    """What 'setValueColoringEnabled' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::setValueColoringEnabled(bool enabled)
    one.setValueColoringEnabled(True)
    self.assertAnswer(one.isValueColoringEnabled(), True)
    other.setValueColoringEnabled(False)

  def test_set_data_array(self) -> None:
    """What 'setDataArray' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::setDataArray(const QBarDataArray &newDataArray)
    one.setDataArray(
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
    other.setDataArray(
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

  def test_set_row_labels(self) -> None:
    """What 'setRowLabels' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::setRowLabels(const QStringList &labels)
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
    #  void QBar3DSeries::setColumnLabels(const QStringList &labels)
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

  def test_set_custom_row_labels(self) -> None:
    """What 'setCustomRowLabels' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::setCustomRowLabels(const QStringList &labels)
    one.setCustomRowLabels(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.customRowLabels(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setCustomRowLabels(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.customRowLabels(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_custom_column_labels(self) -> None:
    """What 'setCustomColumnLabels' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::setCustomColumnLabels(const QStringList &labels)
    one.setCustomColumnLabels(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.customColumnLabels(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setCustomColumnLabels(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.customColumnLabels(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_row_axis(self) -> None:
    """What 'setRowAxis' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::setRowAxis(QCategory3DAxis *axis)
    axis = QCategory3DAxis()
    one.setRowAxis(axis)
    axis2 = QCategory3DAxis()
    other.setRowAxis(axis2)

  def test_set_value_axis(self) -> None:
    """What 'setValueAxis' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::setValueAxis(QValue3DAxis *axis)
    axis = QValue3DAxis()
    one.setValueAxis(axis)
    axis2 = QValue3DAxis()
    other.setValueAxis(axis2)

  def test_set_column_axis(self) -> None:
    """What 'setColumnAxis' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::setColumnAxis(QCategory3DAxis *axis)
    axis = QCategory3DAxis()
    one.setColumnAxis(axis)
    axis2 = QCategory3DAxis()
    other.setColumnAxis(axis2)

  def test_made(self) -> None:
    """What a new QBar3DSeries answers."""
    #  QBar3DSeries::QBar3DSeries(QBarDataProxy *dataProxy, QObject *parent)
    dataProxy3 = QBarDataProxy()
    parent = QObject()
    made = QBar3DSeries(dataProxy3, parent)
    dataProxy4 = QBarDataProxy()
    parent2 = QObject()
    made = QBar3DSeries(dataProxy4, parent2)
    dataProxy5 = QBarDataProxy()
    made = QBar3DSeries(dataProxy5)
    #  QBar3DSeries::QBar3DSeries(QObject *parent)
    parent3 = QObject()
    made = QBar3DSeries(parent3)
    parent4 = QObject()
    made = QBar3DSeries(parent4)
    made = QBar3DSeries()

  def test_clear_array(self) -> None:
    """What 'clearArray' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::clearArray()
    one.clearArray()
    other.clearArray()

  def test_reset_row_axis(self) -> None:
    """What 'resetRowAxis' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::resetRowAxis()
    one.resetRowAxis()
    other.resetRowAxis()

  def test_reset_value_axis(self) -> None:
    """What 'resetValueAxis' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::resetValueAxis()
    one.resetValueAxis()
    other.resetValueAxis()

  def test_reset_column_axis(self) -> None:
    """What 'resetColumnAxis' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::resetColumnAxis()
    one.resetColumnAxis()
    other.resetColumnAxis()

  def test_data_proxy_changed(self) -> None:
    """What 'dataProxyChanged' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::dataProxyChanged(QBarDataProxy *proxy)
    proxy = QBarDataProxy()
    self.assertEmits(one.dataProxyChanged, (proxy,), (proxy,))
    proxy2 = QBarDataProxy()
    self.assertEmits(other.dataProxyChanged, (proxy2,), (proxy2,))

  def test_selected_bar_changed(self) -> None:
    """What 'selectedBarChanged' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::selectedBarChanged(QPoint position)
    self.assertEmits(
        one.selectedBarChanged, (QPoint(3, -4),), (QPoint(3, -4),))
    self.assertEmits(
        other.selectedBarChanged, (QPoint(-7, 5),), (QPoint(-7, 5),))

  def test_mesh_angle_changed(self) -> None:
    """What 'meshAngleChanged' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::meshAngleChanged(float angle)
    self.assertEmits(one.meshAngleChanged, (1.5,), (1.5,))
    self.assertEmits(other.meshAngleChanged, (0.25,), (0.25,))

  def test_row_colors_changed(self) -> None:
    """What 'rowColorsChanged' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::rowColorsChanged(const QList<QColor> &rowcolors)
    self.assertEmits(
        one.rowColorsChanged,
        (
            QList[QColor](
                [
                    QColor(12, 34, 56),
                    QColor(200, 100, 50, 128),
                    QColor(0, 255, 127)]),),
        (
            QList[QColor](
                [
                    QColor(12, 34, 56, 255),
                    QColor(200, 100, 50, 128),
                    QColor(0, 255, 127, 255)]),))
    self.assertEmits(
        other.rowColorsChanged,
        (
            QList[QColor](
                [
                    QColor(200, 100, 50, 128),
                    QColor(0, 255, 127),
                    QColor(12, 34, 56)]),),
        (
            QList[QColor](
                [
                    QColor(200, 100, 50, 128),
                    QColor(0, 255, 127, 255),
                    QColor(12, 34, 56, 255)]),))

  def test_row_labels_changed(self) -> None:
    """What 'rowLabelsChanged' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::rowLabelsChanged()
    self.assertEmits(one.rowLabelsChanged, (), ())
    self.assertEmits(other.rowLabelsChanged, (), ())

  def test_column_labels_changed(self) -> None:
    """What 'columnLabelsChanged' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::columnLabelsChanged()
    self.assertEmits(one.columnLabelsChanged, (), ())
    self.assertEmits(other.columnLabelsChanged, (), ())

  def test_value_coloring_enabled_changed(self) -> None:
    """What 'valueColoringEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::valueColoringEnabledChanged(bool enabled)
    self.assertEmits(one.valueColoringEnabledChanged, (True,), (True,))
    self.assertEmits(other.valueColoringEnabledChanged, (False,), (False,))

  def test_custom_row_labels_changed(self) -> None:
    """What 'customRowLabelsChanged' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::customRowLabelsChanged(const QStringList
    #      &newCustomRowLabels)
    self.assertEmits(
        one.customRowLabelsChanged,
        (QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),),
        (QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),))
    self.assertEmits(
        other.customRowLabelsChanged,
        (QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),),
        (QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),))

  def test_custom_column_labels_changed(self) -> None:
    """What 'customColumnLabelsChanged' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::customColumnLabelsChanged(const QStringList
    #      &newCustomColumnLabels)
    self.assertEmits(
        one.customColumnLabelsChanged,
        (QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),),
        (QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),))
    self.assertEmits(
        other.customColumnLabelsChanged,
        (QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),),
        (QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),))

  def test_row_axis_changed(self) -> None:
    """What 'rowAxisChanged' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::rowAxisChanged(QCategory3DAxis *axis)
    axis = QCategory3DAxis()
    self.assertEmits(one.rowAxisChanged, (axis,), (axis,))
    axis2 = QCategory3DAxis()
    self.assertEmits(other.rowAxisChanged, (axis2,), (axis2,))

  def test_value_axis_changed(self) -> None:
    """What 'valueAxisChanged' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::valueAxisChanged(QValue3DAxis *axis)
    axis = QValue3DAxis()
    self.assertEmits(one.valueAxisChanged, (axis,), (axis,))
    axis2 = QValue3DAxis()
    self.assertEmits(other.valueAxisChanged, (axis2,), (axis2,))

  def test_column_axis_changed(self) -> None:
    """What 'columnAxisChanged' answers."""
    one, other = self.one, self.other
    #  void QBar3DSeries::columnAxisChanged(QCategory3DAxis *axis)
    axis = QCategory3DAxis()
    self.assertEmits(one.columnAxisChanged, (axis,), (axis,))
    axis2 = QCategory3DAxis()
    self.assertEmits(other.columnAxisChanged, (axis2,), (axis2,))
