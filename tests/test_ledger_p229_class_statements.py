"""
The ledger's P229: a class of a program has a dispatcher of its own only at
the names it writes forms of, and finds the others where Python finds any
function, in the class it is built on.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import unittest
from typing import Any, List

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.core.sentinels import THIS  # NOQA
from worktoy.dispatch import Dispatcher, overload  # NOQA

from cutienator.cute import Signal  # NOQA
from cutienator.QtCore import QObject, QPoint, QPointF, QRect  # NOQA
from cutienator.QtCore import QRunnable, QSize, Qt  # NOQA
from cutienator.QtGui import QCursor  # NOQA
from cutienator.QtWidgets import QAbstractButton, QApplication  # NOQA
from cutienator.QtWidgets import QGraphicsRectItem, QLabel  # NOQA
from cutienator.QtWidgets import QPushButton, QWidget  # NOQA


def dispatchersOf(cls: type) -> List[str]:
  """Gives the names a class has a dispatcher of its own at."""
  return sorted(name for name, held in vars(cls).items()
                if isinstance(held, Dispatcher))


class TestClassStatements(unittest.TestCase):
  """What a class has itself, and what it finds in its bases."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    cls.app = QApplication.instance() or QApplication(['p229'])

  def test_no_dispatcher_of_its_own(self) -> None:
    """For a class that writes no forms, of one base and of two deep, with
    classes of Python around."""
    class Named:
      """Of Python, before the class of Qt."""

    class Panel(QWidget):
      """Writes a plain function."""

      def sizeHint(self) -> QSize:
        """No form of a name with overloads."""
        return QSize(7, 8)

    class Side(Named, Panel):
      """Built on it."""

    for cls in (Panel, Side):
      self.assertEqual(dispatchersOf(cls), [], cls.__name__)
    side = Side()
    side.move(QPoint(3, 4))
    side.resize(20, 30)
    self.assertEqual(side.geometry(), QRect(3, 4, 20, 30))
    self.assertEqual(side.sizeHint(), QSize(7, 8))
    self.assertIs(Side.move, Panel.move)

  def test_forms_added_to_those_of_qt(self) -> None:
    """A class that writes a form has that name alone, with all the forms,
    and a class built on it finds them."""
    got = []  # type: List[Any]

    class Panel(QWidget):
      """Moves by a name as well."""

      @overload(str)
      def move(self, where: str) -> None:
        """By a word."""
        got.append(where)
        self.move(1, 2)

    class Side(Panel):
      """Writes nothing."""

    self.assertEqual(dispatchersOf(Panel), ['move'])
    self.assertEqual(dispatchersOf(Side), [])
    side = Side()
    side.move('home')
    self.assertEqual((got, side.pos()), (['home'], QPoint(1, 2)))
    side.move(QPoint(5, 6))
    self.assertEqual(side.pos(), QPoint(5, 6))
    with self.assertRaises(TypeError):
      side.move(None, 'x', 3)

  def test_the_class_itself_in_a_form(self) -> None:
    """'THIS' of a form of the base goes on standing for the base."""
    class Value(QPoint):
      """Writes nothing."""

    class Pair(QObject):
      """Takes one of its own kind."""

      @overload(THIS)
      def join(self, other: Any) -> str:
        """One of the class."""
        return 'pair'

      @overload(int)
      def join(self, other: int) -> str:
        """A number."""
        return 'number'

    class Half(Pair):
      """Writes nothing."""

    self.assertEqual(Value(QPoint(1, 2)), QPoint(1, 2))
    self.assertEqual(Half().join(Pair()), 'pair')
    self.assertEqual(Pair().join(Half()), 'pair')
    self.assertEqual(Half().join(3), 'number')

  def test_what_the_door_converts(self) -> None:
    """A call no form takes as it is, on a class that writes nothing: also
    where the form waits for a class nobody named yet."""
    class Panel(QWidget):
      """Writes nothing."""

    panel = Panel()
    panel.setCursor(Qt.CursorShape.WaitCursor)
    self.assertEqual(panel.cursor().shape(), Qt.CursorShape.WaitCursor)
    panel.setCursor(QCursor(Qt.CursorShape.ArrowCursor))
    self.assertEqual(panel.cursor().shape(), Qt.CursorShape.ArrowCursor)
    with self.assertRaises(TypeError):
      panel.setCursor(QSize(1, 2))

  def test_static_beside_bound(self) -> None:
    """'QObject.tr' and a name static in Qt, through class and object."""
    class Pointer(QCursor):
      """Writes nothing."""

    Pointer.setPos(QPoint(3, 4))
    self.assertEqual(Pointer.pos(), QCursor.pos())
    self.assertEqual(QObject.tr('word'), 'word')

  def test_signals_of_qt(self) -> None:
    """Of a class built on one of Qt's: connected and emitted."""
    class Button(QPushButton):
      """Has one of its own."""
      told = Signal(int)

    got = []  # type: List[Any]
    button = Button('x')
    button.clicked.connect(got.append)
    button.told.connect(got.append)
    button.click()
    button.told.emit(5)
    self.assertEqual(got, [False, 5])
    self.assertIn('clicked', vars(QAbstractButton))

  def test_two_halves(self) -> None:
    """The names both have forms of are put together for the class."""
    class Box(QGraphicsRectItem, QObject):
      """An item with signals."""

    class Job(QObject, QRunnable):
      """A runnable with signals."""

      def run(self) -> None:
        """Does nothing."""

    class Late(Job):
      """Built on it."""

    box = Box(0, 0, 5, 6)
    box.setPos(QPointF(1, 2))
    box.setObjectName('b')
    self.assertEqual((box.pos(), box.objectName()), (QPointF(1, 2), 'b'))
    for made in (Job, Late):
      job = made()
      job.setAutoDelete(False)
      job.setObjectName('j')
      self.assertEqual((job.autoDelete(), job.objectName()), (False, 'j'))

  def test_a_form_put_on_the_base_later(self) -> None:
    """A function put on a class after the class statement is found in the
    classes built on it, as Python has it."""
    class Panel(QLabel):
      """Writes nothing yet."""

    class Side(Panel):
      """Built on it."""

    Panel.move = lambda self, *args: 'mine'
    self.assertEqual(Side().move(1, 2), 'mine')


if __name__ == '__main__':
  unittest.main()
