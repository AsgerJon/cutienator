"""
TestThingsNobodyNames puts a thing of a program into a layout. For as long as
the program keeps it, it is asked and gets its place, as in C++. One that
nobody keeps is let go of, where C++ leaves it to the layout, and Qt's next
question to it raises a RuntimeError that says so (the ledger's P189). By
hand: Charon makes no class of a program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any

from cutienator.QtCore import QRect, QRectF, QSize, QSizeF, Qt
from cutienator.QtWidgets import QApplication, QGraphicsLayoutItem
from cutienator.QtWidgets import QGraphicsLinearLayout, QGraphicsWidget
from cutienator.QtWidgets import QLayoutItem, QVBoxLayout, QWidget

from tests.kept_test import KeptTest


class Gap(QLayoutItem):
  """Room between widgets."""

  def __init__(self) -> None:
    """It is nowhere yet."""
    super().__init__()
    self.box = QRect()

  def sizeHint(self) -> QSize:
    """What it wants."""
    return QSize(30, 40)

  def minimumSize(self) -> QSize:
    """What it needs."""
    return QSize(30, 40)

  def maximumSize(self) -> QSize:
    """What it takes at most."""
    return QSize(300, 400)

  def expandingDirections(self) -> Any:
    """It takes no more than it wants."""
    return Qt.Orientation(0)

  def setGeometry(self, box: QRect) -> None:
    """Goes there."""
    self.box = QRect(box)

  def geometry(self) -> QRect:
    """Where it is."""
    return self.box

  def isEmpty(self) -> bool:
    """It never is."""
    return False


class Piece(QGraphicsLayoutItem):
  """Room in a layout of a scene."""

  def sizeHint(self, which: Any, wanted: Any = None) -> QSizeF:
    """What it wants."""
    return QSizeF(30.0, 40.0)

  def setGeometry(self, box: QRectF) -> None:
    """Goes there."""
    super().setGeometry(box)


class TestThingsNobodyNames(KeptTest):
  """QLayoutItem and QGraphicsLayoutItem of a program."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def test_among_widgets(self) -> None:
    """The layout of a window has it."""
    window, gap = QWidget(), Gap()
    layout = QVBoxLayout(window)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.addItem(gap)
    self.assertEqual(layout.sizeHint(), QSize(30, 40))
    window.show()
    self.app.processEvents()
    self.assertIs(layout.itemAt(0), gap)
    self.assertEqual(gap.geometry().height(), window.height())

  def test_in_a_scene(self) -> None:
    """The layout of a thing of a scene has it."""
    window, piece = QGraphicsWidget(), Piece()
    layout = QGraphicsLinearLayout(window)
    layout.setContentsMargins(0.0, 0.0, 0.0, 0.0)
    layout.addItem(piece)
    self.assertEqual(layout.effectiveSizeHint(
        Qt.SizeHint.PreferredSize), QSizeF(30.0, 40.0))
    self.app.processEvents()
    self.assertIs(layout.itemAt(0), piece)
    self.assertEqual(piece.geometry().height(), 40.0)

  def test_kept_by_nobody(self) -> None:
    """What Qt's question to it raises, and that it names the thing."""
    window, other = QWidget(), QGraphicsWidget()
    layout, row = QVBoxLayout(window), QGraphicsLinearLayout(other)
    layout.addItem(Gap())
    row.addItem(Piece())
    for name, ask in (
        ('Gap', layout.sizeHint),
        ('Piece', lambda: row.effectiveSizeHint(
            Qt.SizeHint.PreferredSize))):
      with self.subTest(name=name):
        with self.assertRaises(RuntimeError) as caught:
          ask()
        said = str(caught.exception)
        self.assertIn("of a '%s' that Python has let go of" % name, said)
        self.assertIn('Keep the object', said)

  def test_gone_with_the_window(self) -> None:
    """The window goes first and the things after it, twice: nothing is asked
    of them once it has gone."""

    def make() -> Any:
      """Makes one of each, and gives what is to be kept a while."""
      window, gap, piece = QWidget(), Gap(), Piece()
      layout = QVBoxLayout(window)
      layout.addItem(gap)
      window.show()
      other = QGraphicsWidget()
      row = QGraphicsLinearLayout(other)
      row.addItem(piece)
      return gap, piece

    for _ in range(2):
      kept = make()
      self.app.processEvents()
      del kept
      self.app.processEvents()
