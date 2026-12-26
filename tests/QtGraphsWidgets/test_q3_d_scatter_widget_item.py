"""
TestQ3DScatterWidgetItem asks each function of Q3DScatterWidgetItem what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject
from cutienator.QtGraphs import QScatter3DSeries, QValue3DAxis
from cutienator.QtGraphsWidgets import Q3DScatterWidgetItem
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQ3DScatterWidgetItem(CharonTest):
  """The functions of Q3DScatterWidgetItem."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = Q3DScatterWidgetItem()
    self.other = Q3DScatterWidgetItem()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Q3DScatterWidgetItem::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        Q3DScatterWidgetItem.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        Q3DScatterWidgetItem.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(Q3DScatterWidgetItem.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        Q3DScatterWidgetItem.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Q3DScatterWidgetItem::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new Q3DScatterWidgetItem answers."""
    #  Q3DScatterWidgetItem::Q3DScatterWidgetItem(QObject *parent)
    parent = QObject()
    made = Q3DScatterWidgetItem(parent)
    parent2 = QObject()
    made = Q3DScatterWidgetItem(parent2)
    made = Q3DScatterWidgetItem()

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool Q3DScatterWidgetItem::event(QEvent *event)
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
    #  void Q3DScatterWidgetItem::axisXChanged(QValue3DAxis *axis)
    axis = QValue3DAxis()
    self.assertEmits(one.axisXChanged, (axis,), (axis,))
    axis2 = QValue3DAxis()
    self.assertEmits(other.axisXChanged, (axis2,), (axis2,))

  def test_axis_ychanged(self) -> None:
    """What 'axisYChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DScatterWidgetItem::axisYChanged(QValue3DAxis *axis)
    axis = QValue3DAxis()
    self.assertEmits(one.axisYChanged, (axis,), (axis,))
    axis2 = QValue3DAxis()
    self.assertEmits(other.axisYChanged, (axis2,), (axis2,))

  def test_axis_zchanged(self) -> None:
    """What 'axisZChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DScatterWidgetItem::axisZChanged(QValue3DAxis *axis)
    axis = QValue3DAxis()
    self.assertEmits(one.axisZChanged, (axis,), (axis,))
    axis2 = QValue3DAxis()
    self.assertEmits(other.axisZChanged, (axis2,), (axis2,))

  def test_selected_series_changed(self) -> None:
    """What 'selectedSeriesChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DScatterWidgetItem::selectedSeriesChanged(QScatter3DSeries
    #      *series)
    series = QScatter3DSeries()
    self.assertEmits(one.selectedSeriesChanged, (series,), (series,))
    series2 = QScatter3DSeries()
    self.assertEmits(other.selectedSeriesChanged, (series2,), (series2,))

class TestQ3DScatterWidgetItemOfQt(TestQ3DScatterWidgetItem):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
