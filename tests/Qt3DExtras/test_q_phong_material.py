"""
TestQPhongMaterial asks each function of QPhongMaterial what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DExtras import QPhongMaterial
from cutienator.QtGui import QColor, QGuiApplication

from tests.charon_test import CharonTest


class TestQPhongMaterial(CharonTest):
  """The functions of QPhongMaterial."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPhongMaterial()
    self.other = QPhongMaterial()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QPhongMaterial::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QPhongMaterial.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPhongMaterial.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPhongMaterial.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPhongMaterial.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QPhongMaterial::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_ambient(self) -> None:
    """What 'ambient' answers."""
    one, other = self.one, self.other
    #  QColor Qt3DExtras::QPhongMaterial::ambient() const
    self.assertAnswer(
        one.ambient(), QColor.fromRgba64(3277, 3277, 3277, 65535))
    self.assertAnswer(
        other.ambient(), QColor.fromRgba64(3277, 3277, 3277, 65535))

  def test_diffuse(self) -> None:
    """What 'diffuse' answers."""
    one, other = self.one, self.other
    #  QColor Qt3DExtras::QPhongMaterial::diffuse() const
    self.assertAnswer(
        one.diffuse(), QColor.fromRgba64(45875, 45875, 45875, 65535))
    self.assertAnswer(
        other.diffuse(), QColor.fromRgba64(45875, 45875, 45875, 65535))

  def test_specular(self) -> None:
    """What 'specular' answers."""
    one, other = self.one, self.other
    #  QColor Qt3DExtras::QPhongMaterial::specular() const
    self.assertAnswer(
        one.specular(), QColor.fromRgba64(655, 655, 655, 65535))
    self.assertAnswer(
        other.specular(), QColor.fromRgba64(655, 655, 655, 65535))

  def test_shininess(self) -> None:
    """What 'shininess' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QPhongMaterial::shininess() const
    self.assertAnswer(one.shininess(), 150.0)
    self.assertAnswer(other.shininess(), 150.0)

  def test_set_ambient(self) -> None:
    """What 'setAmbient' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPhongMaterial::setAmbient(const QColor &ambient)
    one.setAmbient(QColor(12, 34, 56))
    self.assertAnswer(one.ambient(), QColor(12, 34, 56, 255))
    other.setAmbient(QColor(200, 100, 50, 128))
    self.assertAnswer(other.ambient(), QColor(200, 100, 50, 128))

  def test_set_diffuse(self) -> None:
    """What 'setDiffuse' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPhongMaterial::setDiffuse(const QColor &diffuse)
    one.setDiffuse(QColor(12, 34, 56))
    self.assertAnswer(one.diffuse(), QColor(12, 34, 56, 255))
    other.setDiffuse(QColor(200, 100, 50, 128))
    self.assertAnswer(other.diffuse(), QColor(200, 100, 50, 128))

  def test_set_specular(self) -> None:
    """What 'setSpecular' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPhongMaterial::setSpecular(const QColor &specular)
    one.setSpecular(QColor(12, 34, 56))
    self.assertAnswer(one.specular(), QColor(12, 34, 56, 255))
    other.setSpecular(QColor(200, 100, 50, 128))
    self.assertAnswer(other.specular(), QColor(200, 100, 50, 128))

  def test_set_shininess(self) -> None:
    """What 'setShininess' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPhongMaterial::setShininess(float shininess)
    one.setShininess(1.5)
    self.assertAnswer(one.shininess(), 1.5)
    other.setShininess(0.25)
    self.assertAnswer(other.shininess(), 0.25)

  def test_made(self) -> None:
    """What a new QPhongMaterial answers."""
    #  Qt3DExtras::QPhongMaterial::QPhongMaterial(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QPhongMaterial(parent)
    parent2 = QNode()
    made = QPhongMaterial(parent2)
    made = QPhongMaterial()

  def test_ambient_changed(self) -> None:
    """What 'ambientChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPhongMaterial::ambientChanged(const QColor &ambient)
    self.assertEmits(
        one.ambientChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.ambientChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_diffuse_changed(self) -> None:
    """What 'diffuseChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPhongMaterial::diffuseChanged(const QColor &diffuse)
    self.assertEmits(
        one.diffuseChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.diffuseChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_specular_changed(self) -> None:
    """What 'specularChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPhongMaterial::specularChanged(const QColor
    #      &specular)
    self.assertEmits(
        one.specularChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.specularChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_shininess_changed(self) -> None:
    """What 'shininessChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPhongMaterial::shininessChanged(float shininess)
    self.assertEmits(one.shininessChanged, (1.5,), (1.5,))
    self.assertEmits(other.shininessChanged, (0.25,), (0.25,))
