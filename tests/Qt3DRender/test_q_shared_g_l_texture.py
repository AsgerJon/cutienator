"""
TestQSharedGLTexture asks each function of QSharedGLTexture what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QSharedGLTexture
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQSharedGLTexture(CharonTest):
  """The functions of QSharedGLTexture."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSharedGLTexture()
    self.other = QSharedGLTexture()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QSharedGLTexture::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QSharedGLTexture.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QSharedGLTexture.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSharedGLTexture.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSharedGLTexture.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QSharedGLTexture::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_texture_id(self) -> None:
    """What 'textureId' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QSharedGLTexture::textureId() const
    self.assertAnswer(one.textureId(), -1)
    self.assertAnswer(other.textureId(), -1)

  def test_set_texture_id(self) -> None:
    """What 'setTextureId' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QSharedGLTexture::setTextureId(int id)
    one.setTextureId(2)
    self.assertAnswer(one.textureId(), 2)
    other.setTextureId(3)
    self.assertAnswer(other.textureId(), 3)

  def test_made(self) -> None:
    """What a new QSharedGLTexture answers."""
    #  Qt3DRender::QSharedGLTexture::QSharedGLTexture(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QSharedGLTexture(parent)
    parent2 = QNode()
    made = QSharedGLTexture(parent2)
    made = QSharedGLTexture()

  def test_texture_id_changed(self) -> None:
    """What 'textureIdChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QSharedGLTexture::textureIdChanged(int textureId)
    self.assertEmits(one.textureIdChanged, (2,), (2,))
    self.assertEmits(other.textureIdChanged, (3,), (3,))
