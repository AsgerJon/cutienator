"""
Ledger P234: a function that makes a scene, a view and items of a class of
its own ends, and all of them go: what Qt still asks of the items before it
removes them raises nothing. Where the scene stays, the item was let go of by
mistake, and the program is told so.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
from typing import Any, Callable
from unittest import TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.occult import Ugly  # NOQA
from cutienator.QtCore import QCoreApplication, QEvent, QObject  # NOQA
from cutienator.QtCore import QRectF, QSize, QSizeF  # NOQA
from cutienator.QtCore import QSortFilterProxyModel, Qt  # NOQA
from cutienator.QtGui import QImage, QPainter, QStandardItem  # NOQA
from cutienator.QtGui import QStandardItemModel  # NOQA
from cutienator.QtWidgets import QApplication, QGraphicsItem  # NOQA
from cutienator.QtWidgets import QGraphicsLayout  # NOQA
from cutienator.QtWidgets import QGraphicsLinearLayout  # NOQA
from cutienator.QtWidgets import QGraphicsRectItem, QGraphicsScene  # NOQA
from cutienator.QtWidgets import QGraphicsView, QGraphicsWidget  # NOQA
from cutienator.QtWidgets import QListView, QListWidget  # NOQA
from cutienator.QtWidgets import QListWidgetItem, QMainWindow  # NOQA
from cutienator.QtWidgets import QMessageBox, QSpacerItem  # NOQA
from cutienator.QtWidgets import QTableWidget, QTableWidgetItem  # NOQA
from cutienator.QtWidgets import QTreeWidget, QTreeWidgetItem  # NOQA
from cutienator.QtWidgets import QVBoxLayout, QWidget  # NOQA


class Item(QGraphicsItem):
  """An item that says where it is."""

  def boundingRect(self) -> QRectF:
    """Asked by Qt."""
    return QRectF(0, 0, 10, 10)

  def paint(self, painter: Any, option: Any, widget: Any = None) -> None:
    """Asked by Qt."""
    painter.drawRect(self.boundingRect())


class Both(QObject, QGraphicsItem):
  """The same of two classes of Qt."""

  def __init__(self) -> None:
    QObject.__init__(self)
    QGraphicsItem.__init__(self)

  boundingRect = Item.boundingRect
  paint = Item.paint


class TreeRow(QTreeWidgetItem):
  """A row with its own 'data'."""

  def data(self, column: int, role: int) -> Any:
    """Asked by Qt."""
    return QTreeWidgetItem.data(self, column, role)


class ListRow(QListWidgetItem):
  """A row with its own 'data'."""

  def data(self, role: int) -> Any:
    """Asked by Qt."""
    return QListWidgetItem.data(self, role)


class Cell(QTableWidgetItem):
  """A cell with its own 'data'."""

  def data(self, role: int) -> Any:
    """Asked by Qt."""
    return QTableWidgetItem.data(self, role)


class ModelRow(QStandardItem):
  """A row of a model with its own 'data'."""

  def data(self, role: int = Qt.ItemDataRole.UserRole + 1) -> Any:
    """Asked by Qt."""
    return QStandardItem.data(self, role)


class Flow(QGraphicsLayout):
  """A layout of a scene, with nothing in it."""

  def count(self) -> int:
    """Asked by Qt."""
    return 0

  def itemAt(self, index: int) -> None:
    """Asked by Qt."""

  def removeAt(self, index: int) -> None:
    """Asked by Qt."""

  def sizeHint(self, which: Any, constraint: Any = QSizeF()) -> QSizeF:
    """Asked by Qt."""
    return QSizeF(30, 30)


class Spacer(QSpacerItem):
  """A spacer with its own size."""

  def sizeHint(self) -> QSize:
    """Asked by Qt."""
    return QSize(20, 20)


class TestGoesAlong(TestCase):
  """What goes with a scene, a tree, a model or a window let go of."""

  @classmethod
  def setUpClass(cls) -> None:
    """Makes the application."""
    cls.app = QApplication.instance() or QApplication([])

  def tearDown(self) -> None:
    """Has Qt remove what is left, past what a kept one raises."""
    self.held = None
    for _ in range(4):
      gc.collect()
      try:
        QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
        self.app.processEvents()
      except RuntimeError:
        pass

  def _runs(self, make: Callable) -> None:
    """Calls a function that makes a window and lets go of it, and has Qt's
    loop run after it."""
    self.held = make()
    gc.collect()
    self.app.processEvents()
    self.app.processEvents()

  def _raises(self, make: Callable, name: str) -> None:
    """The same with one that gives what it keeps: 'name' is asked of an item
    that is lost."""
    with self.assertRaises(RuntimeError) as caught:
      self._runs(make)
    self.assertIn("Qt called '%s'" % name, str(caught.exception))

  @staticmethod
  def _scene(cls: type = Item, shown: bool = True, keeps: str = '') -> Any:
    """Makes a scene, a view and an item, and gives the one to be kept."""
    scene = QGraphicsScene()
    view = QGraphicsView(scene) if shown else None
    item = cls()
    scene.addItem(item)
    if shown:
      view.show()
    return {'scene': scene, 'view': view}.get(keeps, None)

  def test_items_of_a_scene(self) -> None:
    """With a view and without, of one class of Qt and of two."""
    for cls in (Item, Both):
      for shown in (True, False):
        with self.subTest(cls=cls.__name__, shown=shown):
          self._runs(lambda: self._scene(cls, shown))

  def test_an_item_in_an_item(self) -> None:
    """The item Qt asks is a child of another."""

    def make() -> None:
      scene = QGraphicsScene()
      outer = QGraphicsRectItem(0, 0, 10, 10)
      inner = Item(outer)
      scene.addItem(outer)
      self.assertIs(inner.scene(), scene)

    self._runs(make)

  def test_a_scene_that_stays(self) -> None:
    """The scene or its view is kept, and the item is lost. Where the view
    goes, Qt's loop asks for nothing more until another shows the scene."""
    kept = {'shown': False, 'keeps': 'scene'}
    self._raises(lambda: self._scene(**kept), 'boundingRect')
    self.tearDown()
    self._raises(lambda: self._scene(keeps='view'), 'boundingRect')
    self.tearDown()
    self._runs(lambda: self._scene(keeps='scene'))
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    scene = self.held

    def another() -> Any:
      view = QGraphicsView(scene)
      view.show()
      return view

    self._raises(another, 'boundingRect')

  def test_one_view_of_two(self) -> None:
    """One view is kept, and with it the scene; or neither is."""

    def make(keeps: bool) -> Any:
      scene = QGraphicsScene()
      one, two = QGraphicsView(scene), QGraphicsView(scene)
      item = Item()
      scene.addItem(item)
      one.show()
      two.show()
      return two if keeps else None

    self._runs(lambda: make(False))
    self._raises(lambda: make(True), 'boundingRect')

  def test_deleted_by_the_program(self) -> None:
    """'deleteLater' of a scene the program holds still."""

    def make() -> Any:
      scene = QGraphicsScene()
      item = Item()
      scene.addItem(item)
      scene.deleteLater()
      return scene

    self._runs(make)

  def test_rows_and_cells(self) -> None:
    """Trees, lists, tables and models, let go of and kept."""

    def tree() -> Any:
      view = QTreeWidget()
      row = TreeRow(view, ['a'])
      return view, row

    def rows() -> Any:
      view, row = QListWidget(), ListRow('a')
      view.addItem(row)
      return view, row

    def table() -> Any:
      view, cell = QTableWidget(1, 1), Cell('a')
      view.setItem(0, 0, cell)
      return view, cell

    def model() -> Any:
      view, held, row = QListView(), QStandardItemModel(), ModelRow('a')
      held.appendRow(row)
      view.setModel(held)
      return view, row

    def proxy() -> Any:
      view, held, row = QListView(), QStandardItemModel(), ModelRow('a')
      held.appendRow(row)
      between = QSortFilterProxyModel()
      between.setSourceModel(held)
      view.setModel(between)
      return view, row

    def show(make: Callable, inside: bool, keeps: bool) -> Any:
      """Shows the view, alone or in a window."""
      view, item = make()
      shown = view
      if inside:
        shown = QWidget()
        box = QVBoxLayout(shown)
        box.addWidget(view)
      shown.show()
      self.assertIsNotNone(item)
      return shown if keeps else None

    for make in (tree, rows, table, model, proxy):
      for inside in (False, True):
        with self.subTest(make=make.__name__, inside=inside):
          self._runs(lambda: show(make, inside, False))
          self._raises(lambda: show(make, inside, True), 'data')
          self.tearDown()

  def test_layouts_of_a_scene(self) -> None:
    """A layout a program wrote, alone and in one of Qt."""

    def make(nested: bool, keeps: bool) -> Any:
      scene, widget, layout = QGraphicsScene(), QGraphicsWidget(), Flow()
      if nested:
        outer = QGraphicsLinearLayout(widget)
        outer.addItem(layout)
      else:
        widget.setLayout(layout)
      scene.addItem(widget)
      view = QGraphicsView(scene)
      view.show()
      layout.invalidate()
      return view if keeps else None

    for nested in (False, True):
      with self.subTest(nested=nested):
        self._runs(lambda: make(nested, False))
    self._raises(lambda: make(False, True), 'count')

  def test_a_spacer(self) -> None:
    """An item of a layout, which Qt does not say the layout of."""

    def make(nested: bool, keeps: bool) -> Any:
      window = QWidget()
      box = place = QVBoxLayout(window)
      if nested:
        place = QVBoxLayout()
        box.addLayout(place)
      window.show()
      self.app.processEvents()
      item = Spacer(10, 10)
      place.addItem(item)
      place.invalidate()
      return window if keeps else None

    for nested in (False, True):
      with self.subTest(nested=nested):
        self._runs(lambda: make(nested, False))
        self._raises(lambda: make(nested, True), 'sizeHint')
        self.tearDown()
    self.assertEqual(Ugly.__laid_items__, {})

  def test_the_program_draws_a_scene_it_holds(self) -> None:
    """The view goes, the scene is held, and the program calls it before
    Qt's loop runs: it is told of the item it lost."""

    def make() -> Any:
      scene = self._scene(keeps='scene')
      image = QImage(20, 20, QImage.Format.Format_RGB32)
      painter = QPainter(image)
      try:
        scene.render(painter)
      finally:
        painter.end()

    self._raises(make, 'boundingRect')

  def test_a_view_qt_lets_go_of(self) -> None:
    """A window whose view is replaced: Qt itself removes the one before."""

    class Window(QMainWindow):
      """Shows one scene after another."""

      def load(self) -> None:
        """Lets go of the items first, as a program may."""
        self.items = []
        scene = QGraphicsScene()
        items = [Item() for _ in range(3)]
        for item in items:
          scene.addItem(item)
        self.items = items
        self.setCentralWidget(QGraphicsView(scene))

    def make() -> Any:
      window = Window()
      window.show()
      for _ in range(4):
        window.load()
        self.app.processEvents()
      return window

    self._runs(make)
    self.assertEqual(len(self.held.centralWidget().scene().items()), 3)

  def test_a_spacer_in_a_layout_of_qt(self) -> None:
    """The layout of a QMessageBox, which no program made."""

    def make() -> None:
      box = QMessageBox()
      box.setText('a')
      spacer = Spacer(300, 0)
      box.layout().addItem(spacer)
      box.show()

    self._runs(make)

  def test_what_goes(self) -> None:
    """An object that waits for its removal, and what is inside of it."""
    window, other = QObject(), QObject()
    child = QObject(window)
    inner = QObject(child)
    for each in (window, child, inner, other):
      self.assertFalse(Ugly.isGoingAt(each.uglySide.getAddress()))
    child.deleteLater()
    for each, goes in (
        (window, False), (child, True), (inner, True), (other, False)):
      self.assertIs(Ugly.isGoingAt(each.uglySide.getAddress()), goes)
