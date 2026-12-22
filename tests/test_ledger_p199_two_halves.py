"""
The ledger's P199: a class of a program built on two classes of Qt of which
neither is built on the other has one C++ object, that of the first, so its
class statement is refused.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import unittest

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QObject, QRectF, QRunnable  # NOQA
from cutienator.QtCore import QThreadPool  # NOQA
from cutienator.QtWidgets import QApplication, QGraphicsItem  # NOQA
from cutienator.QtWidgets import QGraphicsObject, QGraphicsScene  # NOQA
from cutienator.QtWidgets import QWidget  # NOQA


class Named:
  """A plain class of Python."""

  def getName(self) -> str:
    """The name."""
    return 'named'


class TestTwoHalves(unittest.TestCase):
  """
  Which classes a class of a program may be built on together.
  """

  @classmethod
  def setUpClass(cls) -> None:
    """A widget needs an application."""
    cls.app = QApplication.instance() or QApplication(['p199'])

  def test_two_unrelated_classes_are_refused(self) -> None:
    """Either order is refused at the class statement, which names both:
    'QThreadPool.start' did nothing with the one, and the other ended the
    program."""
    for bases in ((QObject, QRunnable), (QRunnable, QObject),
                  (QObject, QGraphicsItem), (QGraphicsItem, QObject),
                  (QWidget, QRunnable)):
      with self.subTest(bases=bases):
        with self.assertRaises(TypeError) as raised:
          type(QObject)('Both', bases, dict())
        for base in bases:
          self.assertIn(base.__name__, str(raised.exception))

  def test_one_built_on_the_other_is_taken(self) -> None:
    """A QWidget is a QObject, so naming both is one C++ object."""

    class Panel(QWidget, QObject):
      """A widget that names QObject too."""

    self.assertFalse(Panel().isVisible())

  def test_classes_of_python_are_taken(self) -> None:
    """Classes of Python stand on either side of one of Qt."""

    class First(Named, QWidget):
      """A plain class first."""

    class Last(QGraphicsObject, Named):
      """A plain class last."""

      def boundingRect(self) -> QRectF:
        """Where it is."""
        return QRectF(0, 0, 1, 1)

      def paint(self, *args: object) -> None:
        """Draws nothing."""

    self.assertEqual(First().getName(), 'named')
    scene, item = QGraphicsScene(), Last()
    scene.addItem(item)
    self.assertEqual(item.getName(), 'named')

  def test_what_to_write_instead(self) -> None:
    """The error says to keep the other as an attribute, and that works: a
    QRunnable that tells through a QObject of its own."""
    from cutienator.cute import Signal

    class Teller(QObject):
      """What the work tells through."""
      done = Signal(int)

    class Work(QRunnable):
      """The work."""

      def __init__(self) -> None:
        super().__init__()
        self.teller = Teller()

      def run(self) -> None:
        """Does it."""
        self.teller.done.emit(7)

    pool, work, heard = QThreadPool(), Work(), []
    work.setAutoDelete(False)
    work.teller.done.connect(heard.append)
    pool.start(work)
    self.assertTrue(pool.waitForDone(5000))
    self.app.processEvents()
    self.assertEqual(heard, [7])


if __name__ == '__main__':
  unittest.main()
