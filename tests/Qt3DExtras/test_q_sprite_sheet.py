"""
TestQSpriteSheet asks each function of QSpriteSheet what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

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

  def test_add_sprite(self) -> None:
    """What 'addSprite' answers."""
    one, other = self.one, self.other
    #  QSpriteSheetItem *Qt3DExtras::QSpriteSheet::addSprite(int x, int y,
    #      int width, int height)
    self.assertIs(type(one.addSprite(2, 3, 5, 7)), QSpriteSheetItem)
    self.assertIs(type(other.addSprite(3, 5, 7, 2)), QSpriteSheetItem)
