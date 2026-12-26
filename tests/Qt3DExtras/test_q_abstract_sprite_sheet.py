"""
TestQAbstractSpriteSheet asks each function of QAbstractSpriteSheet what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DExtras import QAbstractSpriteSheet, QSpriteGrid
from cutienator.Qt3DRender import QAbstractTexture
from cutienator.QtGui import QGuiApplication, QMatrix3x3

from tests.charon_test import CharonTest


class TestQAbstractSpriteSheet(CharonTest):
  """The functions of QAbstractSpriteSheet."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSpriteGrid()
    self.other = QSpriteGrid()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QAbstractSpriteSheet::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QAbstractSpriteSheet.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractSpriteSheet.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractSpriteSheet.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractSpriteSheet.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QAbstractSpriteSheet::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_texture(self) -> None:
    """What 'texture' answers."""
    one, other = self.one, self.other
    #  Qt3DRender::QAbstractTexture
    #      *Qt3DExtras::QAbstractSpriteSheet::texture() const
    self.assertIsNone(one.texture())
    self.assertIsNone(other.texture())

  def test_current_index(self) -> None:
    """What 'currentIndex' answers."""
    one, other = self.one, self.other
    #  int Qt3DExtras::QAbstractSpriteSheet::currentIndex() const
    self.assertAnswer(one.currentIndex(), -1)
    self.assertAnswer(other.currentIndex(), -1)

  def test_set_texture(self) -> None:
    """What 'setTexture' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QAbstractSpriteSheet::setTexture(Qt3DRender::QAbstrac
    #      tTexture *texture)
    texture = QAbstractTexture()
    one.setTexture(texture)
    self.assertAnswer(one.currentIndex(), 0)
    texture2 = QAbstractTexture()
    other.setTexture(texture2)
    self.assertAnswer(other.currentIndex(), 0)

  def test_set_current_index(self) -> None:
    """What 'setCurrentIndex' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QAbstractSpriteSheet::setCurrentIndex(int
    #      currentIndex)
    one.setCurrentIndex(2)
    self.assertAnswer(one.currentIndex(), 0)
    other.setCurrentIndex(3)
    self.assertAnswer(other.currentIndex(), 0)

  def test_texture_changed(self) -> None:
    """What 'textureChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QAbstractSpriteSheet::textureChanged(Qt3DRender::QAbs
    #      tractTexture *texture)
    texture = QAbstractTexture()
    self.assertEmits(one.textureChanged, (texture,), (texture,))
    texture2 = QAbstractTexture()
    self.assertEmits(other.textureChanged, (texture2,), (texture2,))

  def test_current_index_changed(self) -> None:
    """What 'currentIndexChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QAbstractSpriteSheet::currentIndexChanged(int
    #      currentIndex)
    self.assertEmits(one.currentIndexChanged, (2,), (2,))
    self.assertEmits(other.currentIndexChanged, (3,), (3,))

  def test_texture_transform(self) -> None:
    """What 'textureTransform' answers."""
    one, other = self.one, self.other
    #  QMatrix3x3 Qt3DExtras::QAbstractSpriteSheet::textureTransform() const
    given = one.textureTransform()
    self.assertIs(type(given), QMatrix3x3)
    given = other.textureTransform()
    self.assertIs(type(given), QMatrix3x3)
