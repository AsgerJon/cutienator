"""
TestAskedAsQtDoes calls what Qt calls of a widget and of an item painted
with QCanvasPainter, the way it goes for those Qt made itself: Python asks
C++, and C++ asks the object. By hand: Qt hands out a painter only while it
draws, and Charon draws nothing.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, Callable
from unittest import SkipTest

from cutienator.QtCore import QEvent, QSizeF
from cutienator.QtWidgets import QApplication, QWidget
from cutienator.occult import Rituals

from tests.asked_through_cpp import AskedThroughCpp
from tests.called_by_name import asQts, written
from tests.quick_scene import QuickScene

if 'QtCanvasPainter' not in Rituals.getInstalledParts():
  raise SkipTest('QtCanvasPainter is not installed here')

from cutienator.QtCanvasPainter import QCanvasPainterItem
from cutienator.QtCanvasPainter import QCanvasPainterItemRenderer
from cutienator.QtCanvasPainter import QCanvasPainterWidget

KIND = QEvent.Type
#  What both a widget and the renderer of an item are handed a painter for.
PAINTED = ('initializeResources', 'prePaint', 'paint')


class TestAskedAsQtDoes(QuickScene, AskedThroughCpp):
  """QCanvasPainterWidget, QCanvasPainterItem and its renderer."""

  @classmethod
  def setUpClass(cls) -> None:
    """A widget needs more of an application than an item."""
    if QApplication.instance() is None:
      cls.first = QApplication([])
    super().setUpClass()
    if not isinstance(cls.app, QApplication):
      raise SkipTest('another test made another application')

  def painting(self, use: Callable[[Any], None]) -> Any:
    """Has a function use the painter Qt gives while a frame is drawn, and
    gives the item."""
    failed, done = [], []  # type: Any

    class Renderer(QCanvasPainterItemRenderer):
      """Hands on its painter."""

      def paint(self, painter: Any) -> None:
        """Once."""
        done.append(painter)
        try:
          use(painter)
        except BaseException as exception:
          failed.append(exception)

    renderer = Renderer()

    class Item(QCanvasPainterItem):
      """Has the renderer."""

      def createItemRenderer(self) -> Any:
        """Gives it."""
        return renderer

    item = Item()
    item.setSize(QSizeF(20., 10.))
    item.setParentItem(self.scene().contentItem())
    self.held = [renderer, item]
    self.frame()
    for each in failed:
      raise each
    self.assertEqual(len(done), 1)
    return item

  def test_painted(self) -> None:
    """The painter goes through C++ to a widget and to a renderer."""
    def ask(painter: Any) -> None:
      """Hands it to each of them."""
      for base in (QCanvasPainterWidget, QCanvasPainterItemRenderer):
        for name in PAINTED:
          self.asked(base, name, painter)

    self.painting(ask)

  def test_painted_by_nobody(self) -> None:
    """What a program leaves out, Qt does nothing for."""
    def ask(painter: Any) -> None:
      """Hands the painter to each of them."""
      for base in (QCanvasPainterWidget, QCanvasPainterItemRenderer):
        with asQts(written(base)()) as one:
          for name in PAINTED:
            with self.subTest(base=base.__name__, name=name):
              self.assertIsNone(getattr(base, name)(one, painter))

    self.painting(ask)

  def test_widget(self) -> None:
    """What was made for the card is gone, or is to go."""
    base = QCanvasPainterWidget
    self.asked(base, 'graphicsResourcesInvalidated')
    self.asked(base, 'event', QEvent(KIND.Show), answer=True)
    with asQts(written(base)()) as one:
      self.assertIs(base.event(one, QEvent(KIND.User)), True)
      self.assertIs(
          base.event(one, QEvent(KIND.HideToParent)), False)
      #  Nobody else has it let go of what it draws with.
      with self.assertRaises(RuntimeError):
        base.releaseResources(one)

  def test_widget_that_moves(self) -> None:
    """It lets go as it moves to another window: once for Qt, and once
    more through C++."""
    if self.app.platformName() == 'offscreen':
      self.skipTest('there is no screen to draw on')
    told = []  # type: Any

    class Own(QCanvasPainterWidget):
      """Notes what it is asked."""

      def paint(self, painter: Any) -> None:
        """It is there."""
        told.append('paint')

      def releaseResources(self) -> None:
        """Goes through C++ the first time."""
        told.append('go')
        if told.count('go') == 1:
          with asQts(self):
            QCanvasPainterWidget.releaseResources(self)
          told.append('back')
          super().releaseResources()

    one, other = Own(), QWidget()
    one.resize(40, 30)
    other.resize(60, 50)
    one.show()
    self.until(lambda: told)
    other.show()
    self.assertNotIn('go', told)
    one.setParent(other)
    one.show()
    self.until(lambda: 'go' in told)
    at = told.index('go')
    self.assertEqual(told[at:at + 3], ['go', 'go', 'back'])
    other.close()

  def test_item(self) -> None:
    """An item gives its renderer, which reads the item."""
    renderer = written(QCanvasPainterItemRenderer)()
    base = QCanvasPainterItem
    self.asked(base, 'createItemRenderer', answer=renderer)
    self.asked(base, 'event', QEvent(KIND.Show), answer=True)
    with asQts(written(base)()) as one:
      self.assertIs(base.event(one, QEvent(KIND.User)), True)
      self.assertIs(
          base.event(one, QEvent(KIND.EnterWhatsThisMode)), False)
    item = written(base)()
    renderer = QCanvasPainterItemRenderer
    self.asked(renderer, 'synchronizeData', item)
    #  Outside of a frame there is nothing to draw by.
    with asQts(written(renderer)()) as one:
      with self.assertRaises(RuntimeError):
        renderer.synchronize(one, item)

  def test_item_read(self) -> None:
    """Within a frame the renderer reads the item, through C++."""
    told = []  # type: Any

    class Reader(QCanvasPainterItemRenderer):
      """Reads it twice in the second frame."""

      def synchronize(self, item: Any) -> None:
        """Goes through C++ once it has something to draw by."""
        told.append(item)
        if len(told) == 2:
          with asQts(self):
            QCanvasPainterItemRenderer.synchronize(self, item)
          told.append('back')
        elif len(told) != 3:
          super().synchronize(item)

    reader = Reader()
    item = written(QCanvasPainterItem, createItemRenderer=reader)()
    item.setSize(QSizeF(20., 10.))
    item.setParentItem(self.scene().contentItem())
    self.held = [reader, item]
    self.frame()
    item.setSize(QSizeF(30., 10.))
    self.frame()
    self.assertEqual(told, [item, item, item, 'back'])
