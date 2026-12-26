"""
TestQTextureMaterial asks each function of QTextureMaterial what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DExtras import QTextureMaterial
from cutienator.Qt3DRender import QAbstractTexture, QTexture2D
from cutienator.QtCore import Qt
from cutienator.QtGui import QGuiApplication, QMatrix3x3, QVector2D

from tests.charon_test import CharonTest


class TestQTextureMaterial(CharonTest):
  """The functions of QTextureMaterial."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextureMaterial()
    self.other = QTextureMaterial()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QTextureMaterial::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QTextureMaterial.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QTextureMaterial.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTextureMaterial.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTextureMaterial.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QTextureMaterial::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_texture(self) -> None:
    """What 'texture' answers."""
    one, other = self.one, self.other
    #  Qt3DRender::QAbstractTexture *Qt3DExtras::QTextureMaterial::texture()
    #      const
    self.assertIs(type(one.texture()), QTexture2D)
    self.assertIs(type(other.texture()), QTexture2D)

  def test_texture_offset(self) -> None:
    """What 'textureOffset' answers."""
    one, other = self.one, self.other
    #  QVector2D Qt3DExtras::QTextureMaterial::textureOffset() const
    self.assertAnswer(one.textureOffset(), QVector2D(0.0, 0.0))
    self.assertAnswer(other.textureOffset(), QVector2D(0.0, 0.0))

  def test_is_alpha_blending_enabled(self) -> None:
    """What 'isAlphaBlendingEnabled' answers."""
    one, other = self.one, self.other
    #  bool Qt3DExtras::QTextureMaterial::isAlphaBlendingEnabled() const
    self.assertAnswer(one.isAlphaBlendingEnabled(), False)
    self.assertAnswer(other.isAlphaBlendingEnabled(), False)

  def test_set_texture(self) -> None:
    """What 'setTexture' answers."""
    one, other = self.one, self.other
    #  void
    #      Qt3DExtras::QTextureMaterial::setTexture(Qt3DRender::QAbstractText
    #      ure *texture)
    texture = QAbstractTexture()
    one.setTexture(texture)
    texture2 = QAbstractTexture()
    other.setTexture(texture2)

  def test_set_texture_offset(self) -> None:
    """What 'setTextureOffset' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTextureMaterial::setTextureOffset(QVector2D
    #      textureOffset)
    one.setTextureOffset(QVector2D(1.5, -2.0))
    self.assertAnswer(one.textureOffset(), QVector2D(1.5, -2.0))
    other.setTextureOffset(QVector2D(0.25, 3.0))
    self.assertAnswer(other.textureOffset(), QVector2D(0.25, 3.0))

  def test_set_alpha_blending_enabled(self) -> None:
    """What 'setAlphaBlendingEnabled' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTextureMaterial::setAlphaBlendingEnabled(bool
    #      enabled)
    one.setAlphaBlendingEnabled(True)
    self.assertAnswer(one.isAlphaBlendingEnabled(), True)
    other.setAlphaBlendingEnabled(False)

  def test_made(self) -> None:
    """What a new QTextureMaterial answers."""
    #  Qt3DExtras::QTextureMaterial::QTextureMaterial(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QTextureMaterial(parent)
    parent2 = QNode()
    made = QTextureMaterial(parent2)
    made = QTextureMaterial()

  def test_texture_changed(self) -> None:
    """What 'textureChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTextureMaterial::textureChanged(Qt3DRender::QAbstrac
    #      tTexture *texture)
    texture = QAbstractTexture()
    self.assertEmits(one.textureChanged, (texture,), (texture,))
    texture2 = QAbstractTexture()
    self.assertEmits(other.textureChanged, (texture2,), (texture2,))

  def test_texture_offset_changed(self) -> None:
    """What 'textureOffsetChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTextureMaterial::textureOffsetChanged(QVector2D
    #      textureOffset)
    self.assertEmits(
        one.textureOffsetChanged,
        (QVector2D(1.5, -2.0),),
        (QVector2D(1.5, -2.0),))
    self.assertEmits(
        other.textureOffsetChanged,
        (QVector2D(0.25, 3.0),),
        (QVector2D(0.25, 3.0),))

  def test_alpha_blending_enabled_changed(self) -> None:
    """What 'alphaBlendingEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTextureMaterial::alphaBlendingEnabledChanged(bool
    #      enabled)
    self.assertEmits(one.alphaBlendingEnabledChanged, (True,), (True,))
    self.assertEmits(other.alphaBlendingEnabledChanged, (False,), (False,))

  def test_set_texture_transform(self) -> None:
    """What 'setTextureTransform' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTextureMaterial::setTextureTransform(const
    #      QMatrix3x3 &matrix)
    one.setTextureTransform(QMatrix3x3(Qt.Initialization(3)))
    other.setTextureTransform(QMatrix3x3())

  def test_texture_transform(self) -> None:
    """What 'textureTransform' answers."""
    one, other = self.one, self.other
    #  QMatrix3x3 Qt3DExtras::QTextureMaterial::textureTransform() const
    given = one.textureTransform()
    self.assertIs(type(given), QMatrix3x3)
    given = other.textureTransform()
    self.assertIs(type(given), QMatrix3x3)
