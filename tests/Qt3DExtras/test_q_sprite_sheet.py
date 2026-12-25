"""
TestQSpriteSheet asks each function of QSpriteSheet what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DExtras import QSpriteSheet, QSpriteSheetItem
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQSpriteSheet(CharonTest):
  """The functions of QSpriteSheet."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSpriteSheet()
    self.other = QSpriteSheet()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QSpriteSheet::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QSpriteSheet.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QSpriteSheet.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSpriteSheet.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSpriteSheet.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QSpriteSheet::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_sprites(self) -> None:
    """What 'sprites' answers."""
    one, other = self.one, self.other
    #  QList<QSpriteSheetItem *> Qt3DExtras::QSpriteSheet::sprites() const
    self.assertEqual(len(one.sprites()), 0)
    self.assertEqual(len(other.sprites()), 0)

  def test_made(self) -> None:
    """What a new QSpriteSheet answers."""
    #  Qt3DExtras::QSpriteSheet::QSpriteSheet(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QSpriteSheet(parent)
    parent2 = QNode()
    made = QSpriteSheet(parent2)
    made = QSpriteSheet()

  def test_add_sprite(self) -> None:
    """What 'addSprite' answers."""
    one, other = self.one, self.other
    #  QSpriteSheetItem *Qt3DExtras::QSpriteSheet::addSprite(int x, int y,
    #      int width, int height)
    self.assertIs(type(one.addSprite(2, 3, 5, 7)), QSpriteSheetItem)
    self.assertEqual(len(one.sprites()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    self.assertIs(type(other.addSprite(3, 5, 7, 2)), QSpriteSheetItem)
    self.assertEqual(len(other.sprites()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)
    #  void Qt3DExtras::QSpriteSheet::addSprite(QSpriteSheetItem *sprite)
    sprite = QSpriteSheetItem()
    one.addSprite(sprite)
    self.assertEqual(len(one.sprites()), 2)
    self.assertEqual(len(one.childNodes()), 2)
    self.assertEqual(len(one.children()), 2)
    sprite2 = QSpriteSheetItem()
    other.addSprite(sprite2)
    self.assertEqual(len(other.sprites()), 2)
    self.assertEqual(len(other.childNodes()), 2)
    self.assertEqual(len(other.children()), 2)

  def test_remove_sprite(self) -> None:
    """What 'removeSprite' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSpriteSheet::removeSprite(QSpriteSheetItem *sprite)
    sprite = QSpriteSheetItem()
    one.removeSprite(sprite)
    sprite2 = QSpriteSheetItem()
    other.removeSprite(sprite2)
