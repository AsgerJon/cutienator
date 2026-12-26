"""
TestQ3DSurfaceWidgetItem asks each function of Q3DSurfaceWidgetItem what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QEvent, QObject
from cutienator.QtGraphs import QSurface3DSeries, QValue3DAxis
from cutienator.QtGraphsWidgets import Q3DSurfaceWidgetItem
from cutienator.QtGui import QImage
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQ3DSurfaceWidgetItem(CharonTest):
  """The functions of Q3DSurfaceWidgetItem."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = Q3DSurfaceWidgetItem()
    self.other = Q3DSurfaceWidgetItem()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Q3DSurfaceWidgetItem::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        Q3DSurfaceWidgetItem.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        Q3DSurfaceWidgetItem.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(Q3DSurfaceWidgetItem.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        Q3DSurfaceWidgetItem.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Q3DSurfaceWidgetItem::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new Q3DSurfaceWidgetItem answers."""
    #  Q3DSurfaceWidgetItem::Q3DSurfaceWidgetItem(QObject *parent)
    parent = QObject()
    made = Q3DSurfaceWidgetItem(parent)
    parent2 = QObject()
    made = Q3DSurfaceWidgetItem(parent2)
    made = Q3DSurfaceWidgetItem()

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool Q3DSurfaceWidgetItem::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)

  def test_axis_xchanged(self) -> None:
    """What 'axisXChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DSurfaceWidgetItem::axisXChanged(QValue3DAxis *axis)
    axis = QValue3DAxis()
    self.assertEmits(one.axisXChanged, (axis,), (axis,))
    axis2 = QValue3DAxis()
    self.assertEmits(other.axisXChanged, (axis2,), (axis2,))

  def test_axis_ychanged(self) -> None:
    """What 'axisYChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DSurfaceWidgetItem::axisYChanged(QValue3DAxis *axis)
    axis = QValue3DAxis()
    self.assertEmits(one.axisYChanged, (axis,), (axis,))
    axis2 = QValue3DAxis()
    self.assertEmits(other.axisYChanged, (axis2,), (axis2,))

  def test_axis_zchanged(self) -> None:
    """What 'axisZChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DSurfaceWidgetItem::axisZChanged(QValue3DAxis *axis)
    axis = QValue3DAxis()
    self.assertEmits(one.axisZChanged, (axis,), (axis,))
    axis2 = QValue3DAxis()
    self.assertEmits(other.axisZChanged, (axis2,), (axis2,))

  def test_selected_series_changed(self) -> None:
    """What 'selectedSeriesChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DSurfaceWidgetItem::selectedSeriesChanged(QSurface3DSeries
    #      *series)
    series = QSurface3DSeries()
    self.assertEmits(one.selectedSeriesChanged, (series,), (series,))
    series2 = QSurface3DSeries()
    self.assertEmits(other.selectedSeriesChanged, (series2,), (series2,))

  def test_flip_horizontal_grid_changed(self) -> None:
    """What 'flipHorizontalGridChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DSurfaceWidgetItem::flipHorizontalGridChanged(bool flip)
    self.assertEmits(one.flipHorizontalGridChanged, (True,), (True,))
    self.assertEmits(other.flipHorizontalGridChanged, (False,), (False,))

  def test_slice_image_changed(self) -> None:
    """What 'sliceImageChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DSurfaceWidgetItem::sliceImageChanged(const QImage &image)
    self.assertEmits(
        one.sliceImageChanged,
        (
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 1'
                    b'00 50 9 8 7 ')),),
        (
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 1'
                    b'00 50 9 8 7 ')),))
    self.assertEmits(
        other.sliceImageChanged,
        (
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),),
        (
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),))

class TestQ3DSurfaceWidgetItemOfQt(TestQ3DSurfaceWidgetItem):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
