"""
TestCuteHalves tests the forms of a class of a program built on two classes
of Qt where a function stands on an object, or a class in between writes a
name with no forms. The everyday use is in 'test_ledger_p199_two_halves'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from unittest import SkipTest

from worktoy.dispatch import overload
from worktoy.work_test import BaseTest

from cutienator.QtCore import QObject, QPointF, QRect, QRectF
from cutienator.occult import Rituals


class TestCuteHalves(BaseTest):
  """Tests of 'CuteHalves'."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    if 'QtWidgets' not in Rituals.getInstalledParts():
      raise SkipTest('QtWidgets is not installed here')
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise SkipTest('another test made another application')

  def test_function_put_on_an_object_before(self) -> None:
    """A function put on an object of a class of Qt stays the one called
    after a class with two halves was built on that class."""
    from cutienator.QtWidgets import QGraphicsEllipseItem
    item, heard = QGraphicsEllipseItem(), []
    item.setRect = lambda *args: heard.append(args)
    item.setRect(1, 2, 3, 4)
    self.assertEqual(heard, [(1, 2, 3, 4)])

    class Both(QObject, QGraphicsEllipseItem):
      """An object with two halves."""

    item.setRect(5, 6, 7, 8)
    self.assertEqual(heard, [(1, 2, 3, 4), (5, 6, 7, 8)])
    self.assertEqual(item.rect(), QRectF())
    both = Both()
    both.setRect(1.0, 2.0, 3.0, 4.0)
    self.assertEqual(both.rect(), QRectF(1.0, 2.0, 3.0, 4.0))
    del item.setRect
    item.setRect(5, 6, 7, 8)
    self.assertEqual(item.rect(), QRectF(5.0, 6.0, 7.0, 8.0))

  def test_name_that_needs_no_object_there(self) -> None:
    """'setPos' and 'pos' of a QCursor are functions of the class, those of
    an item are of the object: an object of both moves as the item."""
    from cutienator.QtGui import QCursor
    from cutienator.QtWidgets import QGraphicsRectItem

    class Both(QGraphicsRectItem, QCursor):
      """An item with a cursor of its own."""

    both = Both()
    both.setPos(3, 4)
    self.assertEqual(both.pos(), QPointF(3, 4))
    both.setPos(QPointF(5, 6))
    self.assertEqual(both.pos(), QPointF(5, 6))

  def test_name_of_three_halves(self) -> None:
    """'setPath' of an item, of an address and of the settings, which need no
    object for it: what the first does not take goes to the second, and the
    third is not asked."""
    from cutienator.QtCore import QSettings, QUrl
    from cutienator.QtGui import QPainterPath
    from cutienator.QtWidgets import QGraphicsPathItem

    class Three(QGraphicsPathItem, QUrl, QSettings):
      """An item with an address and settings."""

    three, path = Three(), QPainterPath()
    path.addRect(0, 0, 5, 5)
    three.setPath(path)
    self.assertEqual(QGraphicsPathItem.path(three), path)
    three.setPath('/a/b')
    self.assertEqual(QUrl.path(three), '/a/b')
    self.assertEqual(QGraphicsPathItem.path(three), path)
    with self.assertRaises(TypeError):
      three.setPath(5)

  def test_name_with_no_forms_in_between(self) -> None:
    """Where a class of the program between the second half and Qt writes a
    name with no forms, the first half has the name, and its refusal is the
    last word."""
    from cutienator.QtWidgets import QGraphicsRectItem

    class Middle(QRect):
      """A rectangle that writes 'setRect' anew."""

      def setRect(self, *args: int) -> None:
        """Raises, as it is never called through the item."""
        raise AssertionError('called')

    class Box(QGraphicsRectItem, Middle):
      """An item first, and a rectangle."""

    box = Box()
    box.setRect(1, 2, 3, 4)
    self.assertEqual(box.rect(), QRectF(1.0, 2.0, 3.0, 4.0))
    with self.assertRaises(TypeError):
      box.setRect('no', 'rectangle')
    with self.assertRaises(AssertionError):
      Middle().setRect(1, 2, 3, 4)

  def test_second_half_is_asked(self) -> None:
    """A form the first half has not is taken by the second, and one neither
    has is refused with the forms of both."""
    from cutienator.QtWidgets import QGraphicsRectItem

    class First(QGraphicsRectItem):
      """An item with a form of its own."""

      @overload(str)
      def told(self, text: str) -> str:
        """Takes a text."""
        return 'first %s' % text

    class Second(QObject):
      """A QObject with another."""

      @overload(QPointF)
      def told(self, point: QPointF) -> str:
        """Takes a point."""
        return 'second %d' % point.x()

    class Both(First, Second):
      """Has both."""

    both = Both()
    self.assertEqual(both.told('a'), 'first a')
    self.assertEqual(both.told(QPointF(3.0, 4.0)), 'second 3')
    with self.assertRaises(TypeError) as caught:
      both.told(None)
    self.assertIn('told', str(caught.exception))
