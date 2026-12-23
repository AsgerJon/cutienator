"""
Ledger P247: functions a class has from the classes above it, which ended the
program on an object of that class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import Any
from unittest import TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QAbstractAnimation, QEvent  # NOQA
from cutienator.QtCore import QIdentityProxyModel, QModelIndex  # NOQA
from cutienator.QtCore import QObject, QPauseAnimation, QRangeModel  # NOQA
from cutienator.QtCore import QSequentialAnimationGroup, Qt  # NOQA
from cutienator.QtGui import QEventPoint, QPainter  # NOQA
from cutienator.QtGui import QStandardItem, QStandardItemModel  # NOQA
from cutienator.QtGui import QTouchEvent  # NOQA
from cutienator.QtWidgets import QAbstractItemView, QApplication  # NOQA
from cutienator.QtWidgets import QColumnView, QFrame  # NOQA
from cutienator.QtWidgets import QGraphicsLinearLayout  # NOQA
from cutienator.QtWidgets import QGraphicsWidget, QLCDNumber  # NOQA
from cutienator.QtWidgets import QLineEdit, QPlainTextEdit  # NOQA
from cutienator.QtWidgets import QStyledItemDelegate, QTextEdit  # NOQA
from cutienator.QtWidgets import QTreeView, QVBoxLayout, QWidget  # NOQA
from cutienator.occult import Rituals  # NOQA


class TestInherited(TestCase):
  """What each says now, or does."""

  @classmethod
  def setUpClass(cls) -> None:
    """There is one application."""
    cls.app = QApplication.instance() or QApplication([])

  def _draw(self, widget: Any) -> None:
    """Has a widget drawn."""
    widget.resize(200, 200)
    widget.show()
    self.app.processEvents()
    widget.grab()

  def test_viewport_of_a_text(self) -> None:
    """The document was laid out for the viewport that went."""
    for kind in (QTextEdit, QPlainTextEdit):
      with self.subTest(kind=kind.__name__):
        edit, other = kind(), QWidget()
        edit.setPlainText('one\ntwo')
        self._draw(edit)
        edit.setViewport(other)
        self.assertIs(edit.viewport(), other)
        self._draw(edit)
        edit.setPlainText('three')
        self._draw(edit)
        other.deleteLater()
        del other
        self._draw(edit)
        edit.setViewport(None)
        self._draw(edit)
        self.assertEqual(edit.toPlainText(), 'three')

  def test_viewport_of_columns(self) -> None:
    """The columns lie in the viewport there is."""
    view, model = QColumnView(), QStandardItemModel(2, 1)
    view.setViewport(QWidget())
    view.setModel(model)
    self._draw(view)
    with self.assertRaises(RuntimeError):
      view.setViewport(None)
    self._draw(view)

  def test_a_tree_that_moves(self) -> None:
    """A tree is moving as it opens a branch, and only then."""
    states, view = QAbstractItemView.State, QTreeView()
    model = QStandardItemModel(2, 1)
    model.setItem(0, 0, QStandardItem('a'))
    model.item(0).appendRow(QStandardItem('b'))
    view.setModel(model)
    self._draw(view)
    with self.assertRaises(ValueError):
      view.setState(states.AnimatingState)
    view.setState(states.EditingState)
    self.assertEqual(view.state(), states.EditingState)
    view.setState(states.NoState)
    view.setAnimated(True)
    view.expand(model.index(0, 0))
    self._draw(view)

  def test_layouts(self) -> None:
    """None in a layout, and a widget in place of one."""
    layout, flat = QVBoxLayout(), QGraphicsLinearLayout()
    for call in (layout.adoptLayout, layout.addChildLayout,
                 layout.addChildWidget, flat.addChildLayoutItem):
      with self.assertRaises(TypeError):
        call(None)
    first, second = QGraphicsWidget(), QGraphicsWidget()
    with self.assertRaises(ValueError):
      first.setParentLayoutItem(second)
    first.setParentLayoutItem(None)
    flat.addItem(first)
    self.assertIs(first.parentLayoutItem(), flat)

  def test_layout_of_a_chart(self) -> None:
    """A chart and its legend go on using the layout they have."""
    if 'QtCharts' not in Rituals.getInstalledParts():
      self.skipTest('QtCharts is not here')
    from cutienator.QtCharts import QChart, QChartView
    chart = QChart()
    view = QChartView(chart)
    for each in (chart, chart.legend()):
      for layout in (None, QGraphicsLinearLayout()):
        with self.assertRaises(RuntimeError):
          each.setLayout(layout)
    chart.layout().setContentsMargins(0, 0, 0, 0)
    self._draw(view)

  def test_nothing_drawn(self) -> None:
    """No frame is drawn by a painter that paints nothing."""
    for frame in (QFrame(), QLCDNumber()):
      frame.setFrameShape(QFrame.Shape.WinPanel)
      self.assertRaises(RuntimeError, frame.drawFrame, QPainter())

  def test_none_refused(self) -> None:
    """An editor, an animation and data that are not there."""
    delegate, editor = QStyledItemDelegate(), QLineEdit()
    with self.assertRaises(TypeError):
      delegate.destroyEditor(None, QModelIndex())
    delegate.destroyEditor(editor, QModelIndex())
    group = QSequentialAnimationGroup()
    with self.assertRaises(TypeError):
      group.addAnimation(None)
    with self.assertRaises(TypeError):
      group.insertAnimation(0, None)
    group.addAnimation(QPauseAnimation(10))
    self.assertEqual(group.animationCount(), 1)
    self.assertIsInstance(group.animationAt(0), QAbstractAnimation)
    proxy = QIdentityProxyModel()
    proxy.setSourceModel(QStandardItemModel(2, 2))
    with self.assertRaises(TypeError):
      proxy.canDropMimeData(
          None, Qt.DropAction.CopyAction, 0, 0, QModelIndex())

  def test_an_event_of_no_device(self) -> None:
    """Nobody grabs its points, and nobody can."""
    event, point = QTouchEvent(QEvent.Type.TouchBegin), QEventPoint()
    self.assertIsNone(event.exclusiveGrabber(point))
    self.assertEqual(len(event.passiveGrabbers(point)), 0)
    self.assertTrue(event.allPointsGrabbed())
    for call in (
        lambda: event.setExclusiveGrabber(point, QObject()),
        lambda: event.addPassiveGrabber(point, QObject()),
        lambda: event.removePassiveGrabber(point, QObject()),
        lambda: event.clearPassiveGrabbers(point)):
      with self.assertRaises(RuntimeError):
        call()

  def test_one_row_of_a_range(self) -> None:
    """One row, as many rows, goes where there is a place for it."""
    model = QRangeModel(['a', 'b'])
    for row in (-300, -1, 3, 300):
      self.assertFalse(model.insertRow(row))
    self.assertTrue(model.insertRow(2))
    self.assertTrue(model.insertRow(0, QModelIndex()))
    self.assertEqual(model.rowCount(), 4)
