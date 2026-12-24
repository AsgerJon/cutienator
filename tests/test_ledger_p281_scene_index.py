"""
TestSceneIndex tests that a scene names no item that has left it, though its
rectangle changed without a word.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import subprocess
import sys
import textwrap
import time
import unittest
from typing import TYPE_CHECKING

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.work_test import BaseTest  # NOQA

from cutienator.occult import Rituals  # NOQA
from cutienator.QtCore import QCoreApplication, QEvent, QRectF  # NOQA
from cutienator.QtWidgets import QApplication, QGraphicsItem  # NOQA
from cutienator.QtWidgets import QGraphicsBlurEffect  # NOQA
from cutienator.QtWidgets import QGraphicsDropShadowEffect  # NOQA
from cutienator.QtWidgets import QGraphicsObject  # NOQA
from cutienator.QtWidgets import QGraphicsOpacityEffect  # NOQA
from cutienator.QtWidgets import QGraphicsRectItem, QGraphicsScene  # NOQA
from cutienator.QtWidgets import QGraphicsTextItem, QGraphicsView  # NOQA
from cutienator.QtWidgets import QGraphicsWidget  # NOQA

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable

TREE = QGraphicsScene.ItemIndexMethod.BspTreeIndex
NONE = QGraphicsScene.ItemIndexMethod.NoIndex
ALL = QRectF(-500, -500, 1000, 1000)


def boxOf(base: type) -> type:
  """Gives a class of items whose size the program keeps itself."""

  class Box(base):
    """As large as it says."""

    size = 300

    def boundingRect(self) -> QRectF:
      """Asked by Qt."""
      return QRectF(0, 0, self.size, self.size)

    def paint(self, painter: Any, option: Any, widget: Any = None) -> None:
      """Draws its frame."""
      painter.drawRect(self.boundingRect())

  return Box


class TestSceneIndex(BaseTest):
  """The ledger's P281."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def setUp(self) -> None:
    """A scene on the screen, with a hundred small items."""
    self.scene = QGraphicsScene(ALL)
    self.view = QGraphicsView(self.scene)
    self.view.resize(200, 200)
    self.view.show()
    self.addCleanup(self.view.hide)
    self.others = [
        self.scene.addRect(QRectF(k * 7 % 400 - 200, k * 13 % 400, 5, 5))
        for k in range(100)]
    self._turns()

  def _turns(self) -> None:
    """Lets the events turn, with every removal asked for."""
    for _ in range(4):
      self.app.processEvents()
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
      time.sleep(0.002)

  def _added(self, make: Callable, count: int = 6) -> list:
    """Puts some items into the scene, and has it find them once."""
    items = []
    for k in range(count):
      item = make()
      if isinstance(item, QGraphicsRectItem) and item.rect().isNull():
        item.setRect(0, 0, 10, 10)
      item.setPos(k * 40 - 160, k * 40 - 160)
      self.scene.addItem(item)
      items.append(item)
    self._turns()
    self.assertEqual(self.scene.items(ALL).size(), 100 + count)
    return items

  def _leave(self, items: list) -> None:
    """Takes them out, lets go of them, and has the scene look and paint."""
    while items:
      self.scene.removeItem(items.pop())
    gc.collect()
    self.assertEqual(self.scene.items(ALL).size(), 100)
    self.view.viewport().repaint()
    self._turns()
    self.assertEqual(self.scene.items(ALL).size(), 100)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WITHOUT A WORD # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_an_item_that_shrinks(self) -> None:
    """Of each class, removed at once or a turn later. The scene has a tree
    all the while, for whoever asks."""
    for base in (QGraphicsItem, QGraphicsObject, QGraphicsRectItem,
                 QGraphicsWidget):
      for waits in (False, True):
        with self.subTest(base=base.__name__, waits=waits):
          self.scene.setItemIndexMethod(TREE)
          items = self._added(boxOf(base))
          for item in items:
            item.size = 5
            item.update()
          del item
          if waits:
            self._turns()
          self._leave(items)
          self.assertIs(self.scene.itemIndexMethod(), TREE)

  def test_items_of_other_parts(self) -> None:
    """A scene does without its tree for as long as one with a rectangle of
    the program is in it."""
    import importlib
    seen = 0
    for part, name in (
        ('QtSvgWidgets', 'QGraphicsSvgItem'), ('QtCharts', 'QChart'),
        ('QtCharts', 'QPolarChart'),
        ('QtMultimediaWidgets', 'QGraphicsVideoItem')):
      if part not in Rituals.getInstalledParts():
        continue
      seen += 1
      base = getattr(importlib.import_module('cutienator.' + part), name)
      with self.subTest(name=name):
        self.scene.setItemIndexMethod(TREE)
        items = []
        for k in range(6):
          item = boxOf(base)()
          item.setPos(k * 40 - 160, k * 40 - 160)
          self.scene.addItem(item)
          items.append(item)
        self._turns()
        self.scene.items(ALL)
        for item in items:
          item.size = 5
        del item
        while items:
          self.scene.removeItem(items.pop())
        gc.collect()
        self.view.viewport().repaint()
        self._turns()
        self.assertEqual(self.scene.items(ALL).size(), 100)
    if not seen:
      self.skipTest('none of these parts is here')

  def test_the_shadow_of_a_chart(self) -> None:
    """Given before the chart is in the scene, and taken off there."""
    if 'QtCharts' not in Rituals.getInstalledParts():
      self.skipTest('QtCharts is not here')
    from cutienator.QtCharts import QChart, QPolarChart
    for make in (QChart, QPolarChart):
      with self.subTest(make=make.__name__):
        self.scene.setItemIndexMethod(TREE)
        for _ in range(3):
          chart = make()
          chart.setDropShadowEnabled(True)
          self.scene.addItem(chart)
          chart.setGeometry(QRectF(-100, -100, 200, 200))
          self._turns()
          self.scene.items(ALL)
          chart.setDropShadowEnabled(False)
          self.scene.removeItem(chart)
          chart.deleteLater()
          del chart
          self._turns()
          self.view.viewport().repaint()
        self.assertEqual(self.scene.items(ALL).size(), 100)

  def test_an_item_that_shrinks_and_moves(self) -> None:
    """Qt takes it out and puts it in again as it moves."""
    items = self._added(boxOf(QGraphicsItem))
    for item in items:
      item.size = 5
      item.setPos(-item.pos().x(), 100)
    del item
    self._leave(items)

  def test_said_too_late(self) -> None:
    """The word after the change, as Qt's own effects say it."""
    items = self._added(boxOf(QGraphicsItem))
    for item in items:
      item.size = 5
      item.prepareGeometryChange()
    del item
    self._leave(items)

  def test_what_is_told_in_that_turn(self) -> None:
    """The new rectangle, by Python and by C++."""
    item, = self._added(boxOf(QGraphicsItem), 1)
    self.assertEqual(item.sceneBoundingRect().width(), 300)
    item.size = 5
    item.setPos(0, 0)
    self.assertEqual(item.sceneBoundingRect(), QRectF(0, 0, 5, 5))

  def test_what_the_program_says_of_the_tree(self) -> None:
    """One that wants none has none, and the depth it wants stays."""
    self.scene.setBspTreeDepth(4)
    self._leave(self._shrunk())
    self.assertEqual(self.scene.bspTreeDepth(), 4)
    self.assertIs(self.scene.itemIndexMethod(), TREE)
    items = self._shrunk()
    self.scene.removeItem(items.pop())
    self.scene.setItemIndexMethod(NONE)
    self._turns()
    self.assertIs(self.scene.itemIndexMethod(), NONE)
    while items:
      self.scene.removeItem(items.pop())
    self._turns()
    self.assertIs(self.scene.itemIndexMethod(), NONE)

  def _shrunk(self) -> list:
    """Gives items that are smaller now, and have not said so."""
    items = self._added(boxOf(QGraphicsItem))
    for item in items:
      item.size = 5
    return items

  def test_a_scene_that_goes(self) -> None:
    """In the turn in which such an item left it."""
    items = self._shrunk()
    self.scene.removeItem(items.pop())
    items.clear()
    self.view.setScene(None)
    self.scene.deleteLater()
    self._turns()
    self.assertTrue(self.scene.uglySide.isGone())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WITH A WORD  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_program_that_says_it(self) -> None:
    """The scene keeps its tree, which finds the items of a place at once."""
    items = self._added(boxOf(QGraphicsItem))
    for size in (5, 80, 20):
      for item in items:
        item.prepareGeometryChange()
        item.size = size
      self._turns()
    del item
    self.assertIs(self.scene.itemIndexMethod(), TREE)
    self._leave(items)
    self.assertIs(self.scene.itemIndexMethod(), TREE)

  def test_what_qt_says_itself(self) -> None:
    """An item a bit larger than Qt's own keeps it too, as its text or its
    rectangle changes."""

    class Wide(QGraphicsRectItem):
      """With a margin."""

      def boundingRect(self) -> QRectF:
        """Asked by Qt."""
        return super().boundingRect().adjusted(-5, -5, 5, 5)

    class Label(QGraphicsTextItem):
      """With a margin."""

      def boundingRect(self) -> QRectF:
        """Asked by Qt."""
        return super().boundingRect().adjusted(-5, -5, 5, 5)

    items = self._added(Wide, 3)
    for item in items:
      item.setRect(0, 0, 200, 200)
      self._turns()
      item.setRect(0, 0, 4, 4)
      self._turns()
    label = Label('a')
    self.scene.addItem(label)
    for text in ('a long text of many words', 'b', ''):
      label.setPlainText(text)
      self._turns()
    self.scene.removeItem(label)
    del item, label
    self.assertIs(self.scene.itemIndexMethod(), TREE)
    self._leave(items)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  EFFECTS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _shaded(shadow: bool) -> Callable:
    """Gives what makes an item with a large effect."""

    def makes() -> QGraphicsRectItem:
      """One of them."""
      item = QGraphicsRectItem(0, 0, 10, 10)
      effect = (QGraphicsDropShadowEffect if shadow
                else QGraphicsBlurEffect)()
      effect.setBlurRadius(120)
      item.setGraphicsEffect(effect)
      return item

    return makes

  def test_effects(self) -> None:
    """One that shrinks, is switched off, replaced or removed."""

    def shrinks(item: Any) -> None:
      """The radius goes down."""
      item.graphicsEffect().setBlurRadius(1)

    def goesOff(item: Any) -> None:
      """It is switched off."""
      item.graphicsEffect().setEnabled(False)

    def isReplaced(item: Any) -> None:
      """Another one takes its place."""
      item.setGraphicsEffect(QGraphicsOpacityEffect())

    def isTaken(item: Any) -> None:
      """There is none any more."""
      item.setGraphicsEffect(None)

    def goes(item: Any) -> None:
      """The program removes it."""
      item.graphicsEffect().deleteLater()

    for shadow in (False, True):
      for change in (shrinks, goesOff, isReplaced, isTaken, goes):
        with self.subTest(shadow=shadow, change=change.__name__):
          self.scene.setItemIndexMethod(TREE)
          items = self._added(self._shaded(shadow))
          for item in items:
            change(item)
          del item
          self._turns()
          self._leave(items)

  def test_an_effect_given_later(self) -> None:
    """To an item that is in the scene, or in one that comes into it."""
    items = self._added(lambda: QGraphicsRectItem(0, 0, 10, 10))
    effect = QGraphicsBlurEffect()
    items[0].setGraphicsEffect(effect)
    effect.setBlurRadius(150)
    del effect
    self._turns()
    self.scene.items(ALL)
    items[0].graphicsEffect().setBlurRadius(1)
    self._leave(items)
    self.scene.setItemIndexMethod(TREE)
    parent = QGraphicsRectItem(0, 0, 10, 10)
    self._shaded(True)().setParentItem(parent)
    self.scene.addItem(parent)
    child, = parent.childItems()
    self.scene.items(ALL)
    child.graphicsEffect().setBlurRadius(1)
    del child
    self._leave([parent])

  def test_an_effect_and_the_zoom_of_a_view(self) -> None:
    """A shadow is as wide as so many pixels of the view: it is another
    rectangle of the scene with every zoom, and nothing says so."""
    for shadow in (False, True):
      with self.subTest(shadow=shadow):
        self.view.resetTransform()
        self.view.scale(0.2, 0.2)
        items = self._added(self._shaded(shadow))
        self.view.resetTransform()
        self.view.scale(5, 5)
        self._leave(items)

  def test_what_is_in_an_item_with_an_effect(self) -> None:
    """It is as wide as that has it, and leaves alone."""
    parents = self._added(self._shaded(True))
    children = []
    for parent in parents:
      children.append(QGraphicsRectItem(0, 0, 4, 4, parent))
    del parent
    self._turns()
    self.assertEqual(self.scene.items(ALL).size(), 112)
    for one in parents:
      one.graphicsEffect().setBlurRadius(1)
    del one
    while children:
      self.scene.removeItem(children.pop())
    gc.collect()
    self._leave(parents)

  def test_an_effect_of_no_size(self) -> None:
    """A scene of items that fade keeps its tree."""

    def fades() -> QGraphicsRectItem:
      """One that does."""
      item = QGraphicsRectItem(0, 0, 10, 10)
      item.setGraphicsEffect(QGraphicsOpacityEffect())
      return item

    items = self._added(fades)
    self.assertIs(self.scene.itemIndexMethod(), TREE)
    self._leave(items)

  def test_with_freed_memory_overwritten(self) -> None:
    """The same in a program of its own, where whoever reads what is gone
    ends at once."""
    if not sys.platform.startswith('linux'):
      self.skipTest('MALLOC_PERTURB_ is of the C library of Linux')
    code = textwrap.dedent('''
        import sys
        import unittest
        sys.argv = ['x', *sys.argv[1:]]
        unittest.main(module='%s')
        ''' % type(self).__module__)
    names = ['%s.%s' % (type(self).__name__, name) for name in (
        'test_an_item_that_shrinks', 'test_effects', 'test_said_too_late',
        'test_an_item_that_shrinks_and_moves')]
    ran = subprocess.run(
        [sys.executable, '-c', code, *names], capture_output=True, text=True,
        timeout=100, env=dict(
            os.environ, MALLOC_PERTURB_='165',
            PYTHONPATH=os.pathsep.join(each or '.' for each in sys.path)))
    self.assertEqual(ran.returncode, 0, ran.stderr[-900:])


if __name__ == '__main__':
  unittest.main()
