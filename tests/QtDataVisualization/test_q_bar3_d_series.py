"""
TestQBar3DSeries asks each function of QBar3DSeries what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QObject, QPoint
from cutienator.QtDataVisualization import QBar3DSeries, QBarDataProxy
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
    #  void QBar3DSeries::setSelectedBar(const QPoint &position)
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
    #  void QBar3DSeries::selectedBarChanged(const QPoint &position)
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
