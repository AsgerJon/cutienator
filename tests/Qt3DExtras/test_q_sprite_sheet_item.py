"""
TestQSpriteSheetItem asks each function of QSpriteSheetItem what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DExtras import QSpriteSheetItem
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQSpriteSheetItem(CharonTest):
  """The functions of QSpriteSheetItem."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSpriteSheetItem()
    self.other = QSpriteSheetItem()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QSpriteSheetItem::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QSpriteSheetItem.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QSpriteSheetItem.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSpriteSheetItem.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSpriteSheetItem.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QSpriteSheetItem::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other = self.one, self.other
    #  int Qt3DExtras::QSpriteSheetItem::x() const
    self.assertAnswer(one.x(), 0)
    self.assertAnswer(other.x(), 0)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other = self.one, self.other
    #  int Qt3DExtras::QSpriteSheetItem::y() const
    self.assertAnswer(one.y(), 0)
    self.assertAnswer(other.y(), 0)

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  int Qt3DExtras::QSpriteSheetItem::width() const
    self.assertAnswer(one.width(), 0)
    self.assertAnswer(other.width(), 0)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other = self.one, self.other
    #  int Qt3DExtras::QSpriteSheetItem::height() const
    self.assertAnswer(one.height(), 0)
    self.assertAnswer(other.height(), 0)

  def test_set_x(self) -> None:
    """What 'setX' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSpriteSheetItem::setX(int x)
    one.setX(2)
    self.assertAnswer(one.x(), 2)
    other.setX(3)
    self.assertAnswer(other.x(), 3)

  def test_set_y(self) -> None:
    """What 'setY' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSpriteSheetItem::setY(int y)
    one.setY(2)
    self.assertAnswer(one.y(), 2)
    other.setY(3)
    self.assertAnswer(other.y(), 3)

  def test_set_width(self) -> None:
    """What 'setWidth' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSpriteSheetItem::setWidth(int width)
    one.setWidth(2)
    self.assertAnswer(one.width(), 2)
    other.setWidth(3)
    self.assertAnswer(other.width(), 3)

  def test_set_height(self) -> None:
    """What 'setHeight' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSpriteSheetItem::setHeight(int height)
    one.setHeight(2)
    self.assertAnswer(one.height(), 2)
    other.setHeight(3)
    self.assertAnswer(other.height(), 3)

  def test_made(self) -> None:
    """What a new QSpriteSheetItem answers."""
    #  Qt3DExtras::QSpriteSheetItem::QSpriteSheetItem(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QSpriteSheetItem(parent)
    parent2 = QNode()
    made = QSpriteSheetItem(parent2)
    made = QSpriteSheetItem()

  def test_x_changed(self) -> None:
    """What 'xChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSpriteSheetItem::xChanged(int x)
    self.assertEmits(one.xChanged, (2,), (2,))
    self.assertEmits(other.xChanged, (3,), (3,))

  def test_y_changed(self) -> None:
    """What 'yChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSpriteSheetItem::yChanged(int y)
    self.assertEmits(one.yChanged, (2,), (2,))
    self.assertEmits(other.yChanged, (3,), (3,))

  def test_width_changed(self) -> None:
    """What 'widthChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSpriteSheetItem::widthChanged(int width)
    self.assertEmits(one.widthChanged, (2,), (2,))
    self.assertEmits(other.widthChanged, (3,), (3,))

  def test_height_changed(self) -> None:
    """What 'heightChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSpriteSheetItem::heightChanged(int height)
    self.assertEmits(one.heightChanged, (2,), (2,))
    self.assertEmits(other.heightChanged, (3,), (3,))
