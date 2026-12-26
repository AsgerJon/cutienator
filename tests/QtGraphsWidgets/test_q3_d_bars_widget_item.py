"""
TestQ3DBarsWidgetItem asks each function of Q3DBarsWidgetItem what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QEvent, QObject, QSizeF
from cutienator.QtGraphs import QBar3DSeries, QCategory3DAxis, QValue3DAxis
from cutienator.QtGraphsWidgets import Q3DBarsWidgetItem
from cutienator.QtGui import QImage
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQ3DBarsWidgetItem(CharonTest):
  """The functions of Q3DBarsWidgetItem."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = Q3DBarsWidgetItem()
    self.other = Q3DBarsWidgetItem()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Q3DBarsWidgetItem::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        Q3DBarsWidgetItem.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        Q3DBarsWidgetItem.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(Q3DBarsWidgetItem.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        Q3DBarsWidgetItem.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Q3DBarsWidgetItem::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new Q3DBarsWidgetItem answers."""
    #  Q3DBarsWidgetItem::Q3DBarsWidgetItem(QObject *parent)
    parent = QObject()
    made = Q3DBarsWidgetItem(parent)
    parent2 = QObject()
    made = Q3DBarsWidgetItem(parent2)
    made = Q3DBarsWidgetItem()

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool Q3DBarsWidgetItem::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)

  def test_multi_series_uniform_changed(self) -> None:
    """What 'multiSeriesUniformChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DBarsWidgetItem::multiSeriesUniformChanged(bool uniform)
    self.assertEmits(one.multiSeriesUniformChanged, (True,), (True,))
    self.assertEmits(other.multiSeriesUniformChanged, (False,), (False,))

  def test_bar_thickness_changed(self) -> None:
    """What 'barThicknessChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DBarsWidgetItem::barThicknessChanged(float thicknessRatio)
    self.assertEmits(one.barThicknessChanged, (1.5,), (1.5,))
    self.assertEmits(other.barThicknessChanged, (0.25,), (0.25,))

  def test_bar_spacing_changed(self) -> None:
    """What 'barSpacingChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DBarsWidgetItem::barSpacingChanged(QSizeF spacing)
    self.assertEmits(
        one.barSpacingChanged, (QSizeF(2.5, 4.0),), (QSizeF(2.5, 4.0),))
    self.assertEmits(
        other.barSpacingChanged, (QSizeF(6.25, 1.5),), (QSizeF(6.25, 1.5),))

  def test_bar_spacing_relative_changed(self) -> None:
    """What 'barSpacingRelativeChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DBarsWidgetItem::barSpacingRelativeChanged(bool relative)
    self.assertEmits(one.barSpacingRelativeChanged, (True,), (True,))
    self.assertEmits(other.barSpacingRelativeChanged, (False,), (False,))

  def test_bar_series_margin_changed(self) -> None:
    """What 'barSeriesMarginChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DBarsWidgetItem::barSeriesMarginChanged(QSizeF margin)
    self.assertEmits(
        one.barSeriesMarginChanged, (QSizeF(2.5, 4.0),), (QSizeF(2.5, 4.0),))
    self.assertEmits(
        other.barSeriesMarginChanged,
        (QSizeF(6.25, 1.5),),
        (QSizeF(6.25, 1.5),))

  def test_row_axis_changed(self) -> None:
    """What 'rowAxisChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DBarsWidgetItem::rowAxisChanged(QCategory3DAxis *axis)
    axis = QCategory3DAxis()
    self.assertEmits(one.rowAxisChanged, (axis,), (axis,))
    axis2 = QCategory3DAxis()
    self.assertEmits(other.rowAxisChanged, (axis2,), (axis2,))

  def test_column_axis_changed(self) -> None:
    """What 'columnAxisChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DBarsWidgetItem::columnAxisChanged(QCategory3DAxis *axis)
    axis = QCategory3DAxis()
    self.assertEmits(one.columnAxisChanged, (axis,), (axis,))
    axis2 = QCategory3DAxis()
    self.assertEmits(other.columnAxisChanged, (axis2,), (axis2,))

  def test_value_axis_changed(self) -> None:
    """What 'valueAxisChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DBarsWidgetItem::valueAxisChanged(QValue3DAxis *axis)
    axis = QValue3DAxis()
    self.assertEmits(one.valueAxisChanged, (axis,), (axis,))
    axis2 = QValue3DAxis()
    self.assertEmits(other.valueAxisChanged, (axis2,), (axis2,))

  def test_primary_series_changed(self) -> None:
    """What 'primarySeriesChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DBarsWidgetItem::primarySeriesChanged(QBar3DSeries *series)
    series = QBar3DSeries()
    self.assertEmits(one.primarySeriesChanged, (series,), (series,))
    series2 = QBar3DSeries()
    self.assertEmits(other.primarySeriesChanged, (series2,), (series2,))

  def test_selected_series_changed(self) -> None:
    """What 'selectedSeriesChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DBarsWidgetItem::selectedSeriesChanged(QBar3DSeries *series)
    series = QBar3DSeries()
    self.assertEmits(one.selectedSeriesChanged, (series,), (series,))
    series2 = QBar3DSeries()
    self.assertEmits(other.selectedSeriesChanged, (series2,), (series2,))

  def test_floor_level_changed(self) -> None:
    """What 'floorLevelChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DBarsWidgetItem::floorLevelChanged(float level)
    self.assertEmits(one.floorLevelChanged, (1.5,), (1.5,))
    self.assertEmits(other.floorLevelChanged, (0.25,), (0.25,))

  def test_slice_image_changed(self) -> None:
    """What 'sliceImageChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DBarsWidgetItem::sliceImageChanged(const QImage &image)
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

class TestQ3DBarsWidgetItemOfQt(TestQ3DBarsWidgetItem):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
