"""
TestLentForACall tests what Qt hands a function of the program for the length
of one call, and the program keeps.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import time
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from cutienator.QtCore import QRect
from cutienator.QtGui import QImage, QPainter, QPalette
from cutienator.QtWidgets import QApplication, QGraphicsRectItem
from cutienator.QtWidgets import QGraphicsScene, QGraphicsTransform
from cutienator.QtWidgets import QGraphicsWidget, QListWidget, QProxyStyle
from cutienator.QtWidgets import QPushButton, QStyledItemDelegate
from cutienator.QtWidgets import QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class TestLentForACall(BaseTest):
  """The ledger's P268."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def _shows(self, widget: QWidget) -> None:
    """Has a widget painted."""
    widget.resize(120, 80)
    widget.show()
    end = time.time() + 0.05
    while time.time() < end:
      self.app.processEvents()
    widget.grab()
    widget.hide()

  def _over(self, painter: QPainter) -> None:
    """Every use of a painter is refused, with words that say why."""
    for use in (painter.isActive, painter.pen, painter.save, painter.end,
                lambda: painter.drawLine(0, 0, 5, 5)):
      with self.assertRaises(RuntimeError) as context:
        use()
      self.assertIn('lent it to', str(context.exception))

  def test_a_delegate(self) -> None:
    """The painter is over; the option and the index are the program's."""
    kept = []

    class Delegate(QStyledItemDelegate):
      """Keeps what it paints with."""

      def paint(self, painter: Any, option: Any, index: Any) -> None:
        """Paints as Qt does."""
        self.helper(painter)
        kept.append((painter, option, index))
        QStyledItemDelegate.paint(self, painter, option, index)

      @staticmethod
      def helper(painter: Any) -> None:
        """Uses it while the call lasts."""
        assert painter.isActive()

    view, delegate = QListWidget(), Delegate()
    view.addItems(['abc', 'def'])
    view.setItemDelegate(delegate)
    self._shows(view)
    self.assertGreaterEqual(len(kept), 2)
    for painter, option, index in kept:
      self._over(painter)
      self.assertGreater(option.rect.width(), 0)
      self.assertIn(index.row(), (0, 1))

  def test_a_painter_of_the_program(self) -> None:
    """One the program made goes through Qt and back, and stays its own."""
    kept = []

    class Item(QGraphicsRectItem):
      """Keeps its painter."""

      def paint(self, painter: Any, option: Any, widget: Any = None) -> None:
        """Paints as Qt does."""
        kept.append(painter)
        QGraphicsRectItem.paint(self, painter, option, widget)

    scene, item = QGraphicsScene(), Item(0., 0., 20., 20.)
    scene.addItem(item)
    image = QImage(30, 30, QImage.Format.Format_ARGB32)
    painter = QPainter(image)
    scene.render(painter)
    self.assertTrue(all(one is painter for one in kept) and kept)
    self.assertTrue(painter.isActive())
    painter.end()

  def test_an_option(self) -> None:
    """One 'initStyleOption' was handed is a copy of the program's own."""
    kept = []

    class Button(QPushButton):
      """Keeps its option."""

      def initStyleOption(self, option: Any) -> None:
        """Fills it as Qt does."""
        QPushButton.initStyleOption(self, option)
        kept.append(option)

    self._shows(Button('abc'))
    self.assertEqual(kept[0].text, 'abc')
    kept[0].text = 'def'
    kept[0].rect = QRect(1, 2, 3, 4)
    self.assertEqual((kept[0].text, kept[0].rect.width()), ('def', 3))
    self.assertEqual(kept[-1].text, 'abc' if len(kept) > 1 else 'def')

  def test_a_matrix(self) -> None:
    """What is written into it reaches Qt during the call, and not after."""
    kept = []

    class Moves(QGraphicsTransform):
      """Moves by three."""

      def applyTo(self, matrix: Any) -> None:
        """Writes into Qt's matrix."""
        matrix.translate(3., 0.)
        kept.append(matrix)

    scene, widget, moves = QGraphicsScene(), QGraphicsWidget(), Moves()
    widget.setTransformations([moves])
    scene.addItem(widget)
    self.assertEqual(widget.sceneTransform().dx(), 3.)
    kept[0].translate(100., 0.)
    self.assertEqual(kept[0][0, 3], 103.)
    self.assertEqual(widget.sceneTransform().dx(), 3.)

  def test_a_style(self) -> None:
    """The painter of a style is over, its option and palette stay."""
    kept, palettes = [], []

    class Style(QProxyStyle):
      """Keeps what it is handed."""

      def drawControl(
          self, element: Any, option: Any, painter: Any, widget: Any = None,
      ) -> None:
        """Draws as Qt does, which asks this style again."""
        assert painter.isActive()
        QProxyStyle.drawControl(self, element, option, painter, widget)
        assert painter.isActive()
        kept.append((option, painter))

      def polish(self, what: Any) -> Any:
        """Keeps a palette."""
        if isinstance(what, QPalette):
          palettes.append(what)
        return QProxyStyle.polish(self, what)

    style, button = Style(), QPushButton('abc')
    button.setStyle(style)
    self._shows(button)
    self.assertTrue(kept)
    for option, painter in kept:
      self._over(painter)
      self.assertGreater(option.rect.width(), 0)
    palette = QPalette()
    style.polish(palette)
    self.assertIs(palettes[-1], palette)
    palette.color(QPalette.ColorRole.Window)
    button.setStyle(self.app.style())


if __name__ == '__main__':
  unittest.main()
