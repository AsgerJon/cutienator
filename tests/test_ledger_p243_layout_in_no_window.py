"""
Ledger P243: a layout that is in no window yet, and a widget in it goes. The
window tells its layout of that, and one in no window was told by nobody: it
read freed memory as it was asked for its size, or put in a window.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import Any, List
from unittest import TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QCoreApplication, QEvent, QRect  # NOQA
from cutienator.QtWidgets import QApplication, QFormLayout  # NOQA
from cutienator.QtWidgets import QGridLayout, QHBoxLayout  # NOQA
from cutienator.QtWidgets import QLabel, QLayout, QMenuBar  # NOQA
from cutienator.QtWidgets import QStackedLayout, QVBoxLayout  # NOQA
from cutienator.QtWidgets import QWidget, QWidgetItem  # NOQA

KINDS = (QHBoxLayout, QVBoxLayout, QGridLayout, QFormLayout, QStackedLayout)


class TestLayoutInNoWindow(TestCase):
  """What a layout has once a widget of it is gone."""

  @classmethod
  def setUpClass(cls) -> None:
    """There is one application."""
    cls.app = QApplication.instance() or QApplication([])

  def setUp(self) -> None:
    """Holds what fills freed memory again."""
    self.kept = []  # type: List[Any]

  def _remove(self, *objects: Any) -> None:
    """Has Qt remove some objects, and their memory filled again."""
    for each in objects:
      each.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    self.kept.append([bytes(range(200)) + bytes([i]) for i in range(200)])

  @staticmethod
  def _put(layout: QLayout, *widgets: QWidget) -> None:
    """Puts widgets into a layout of any kind."""
    for widget in widgets:
      if isinstance(layout, QGridLayout):
        layout.addWidget(widget, layout.count(), 0)
      elif isinstance(layout, QFormLayout):
        layout.addRow(widget)
      else:
        layout.addWidget(widget)

  def _widgetsOf(self, layout: QLayout) -> List[Any]:
    """The widgets of a layout, after all it says of its size."""
    layout.sizeHint()
    layout.minimumSize()
    layout.maximumSize()
    layout.expandingDirections()
    layout.setGeometry(QRect(0, 0, 100, 100))
    return [layout.itemAt(place).widget()
            for place in range(layout.count())]

  def test_each_kind(self) -> None:
    """The one that is there stays, and goes to a window with the layout."""
    for kind in KINDS:
      layout, one, two = kind(), QLabel('one'), QLabel('two')
      self._put(layout, one, two)
      self._remove(one)
      self.assertEqual(self._widgetsOf(layout), [two])
      window = QWidget()
      window.setLayout(layout)
      window.show()
      self.app.processEvents()
      window.grab()
      self.assertIs(two.parent(), window)
      self._remove(two)
      self.assertEqual(self._widgetsOf(layout), [])

  def test_a_layout_inside_of_another(self) -> None:
    """And a widget taken out and put in again."""
    for kind in KINDS:
      outer, layout = QVBoxLayout(), kind()
      one, two = QLabel('one'), QLabel('two')
      outer.addLayout(layout)
      self._put(layout, one, two)
      layout.removeWidget(one)
      self._put(layout, one)
      self._remove(one)
      self.assertEqual(self._widgetsOf(layout), [two])
      outer.sizeHint()

  def test_widgets_that_have_a_parent(self) -> None:
    """The window is handed over as the parent, and gets the layout later."""
    for kind in KINDS:
      window = QWidget()
      layout, one, two = kind(), QLabel('one', window), QLabel('two', window)
      self._put(layout, one, two)
      self._remove(one)
      self.assertEqual(self._widgetsOf(layout), [two])
      window.setLayout(layout)
      window.show()
      window.grab()

  def test_a_slot_of_the_program(self) -> None:
    """A layout that hears of its widgets itself goes on hearing."""
    gone = []  # type: List[int]

    class Rows(QVBoxLayout):
      """A layout of a program."""

      def rowGone(self) -> None:
        """Called as a widget goes."""
        gone.append(self.count())

    layout, one = Rows(), QLabel('one')
    one.destroyed.connect(layout.rowGone)
    layout.addWidget(one)
    layout.addWidget(QLabel('two'))
    self._remove(one)
    self.assertEqual(len(gone), 1)
    self.assertEqual(layout.count(), 1)

  def test_an_item_a_program_made(self) -> None:
    """'addItem(QWidgetItem(widget))'."""
    for kind in KINDS:
      layout, one = kind(), QLabel('one')
      item = QWidgetItem(one)
      if kind is QGridLayout:
        layout.addItem(item, 0, 0)
      else:
        layout.addItem(item)
      self._remove(one)
      self.assertEqual(self._widgetsOf(layout), [])

  def test_the_menu_bar(self) -> None:
    """The one a layout shows above its widgets."""
    for kind in KINDS:
      layout, bar, one = kind(), QMenuBar(), QLabel('one')
      layout.setMenuBar(bar)
      self._put(layout, one)
      self._remove(bar)
      self.assertIsNone(layout.menuBar())
      self.assertEqual(self._widgetsOf(layout), [one])

  def test_the_label_qt_made(self) -> None:
    """A QFormLayout makes one of a text."""
    layout, field = QFormLayout(), QLabel('field')
    layout.addRow('text', field)
    self._remove(layout.labelForField(field))
    self.assertEqual(self._widgetsOf(layout), [field])
