"""
TestQGoochMaterial asks each function of QGoochMaterial what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DExtras import QGoochMaterial
from cutienator.QtGui import QColor, QGuiApplication

from tests.charon_test import CharonTest


class TestQGoochMaterial(CharonTest):
  """The functions of QGoochMaterial."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGoochMaterial()
    self.other = QGoochMaterial()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QGoochMaterial::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QGoochMaterial.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QGoochMaterial.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGoochMaterial.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGoochMaterial.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QGoochMaterial::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_diffuse(self) -> None:
    """What 'diffuse' answers."""
    one, other = self.one, self.other
    #  QColor Qt3DExtras::QGoochMaterial::diffuse() const
    self.assertAnswer(one.diffuse(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.diffuse(), QColor(0, 0, 0, 255))

  def test_specular(self) -> None:
    """What 'specular' answers."""
    one, other = self.one, self.other
    #  QColor Qt3DExtras::QGoochMaterial::specular() const
    self.assertAnswer(one.specular(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.specular(), QColor(0, 0, 0, 255))

  def test_cool(self) -> None:
    """What 'cool' answers."""
    one, other = self.one, self.other
    #  QColor Qt3DExtras::QGoochMaterial::cool() const
    self.assertAnswer(one.cool(), QColor(0, 0, 102, 255))
    self.assertAnswer(other.cool(), QColor(0, 0, 102, 255))

  def test_warm(self) -> None:
    """What 'warm' answers."""
    one, other = self.one, self.other
    #  QColor Qt3DExtras::QGoochMaterial::warm() const
    self.assertAnswer(one.warm(), QColor(102, 102, 0, 255))
    self.assertAnswer(other.warm(), QColor(102, 102, 0, 255))

  def test_alpha(self) -> None:
    """What 'alpha' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QGoochMaterial::alpha() const
    self.assertAnswer(one.alpha(), 0.25)
    self.assertAnswer(other.alpha(), 0.25)

  def test_beta(self) -> None:
    """What 'beta' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QGoochMaterial::beta() const
    self.assertAnswer(one.beta(), 0.5)
    self.assertAnswer(other.beta(), 0.5)

  def test_shininess(self) -> None:
    """What 'shininess' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QGoochMaterial::shininess() const
    self.assertAnswer(one.shininess(), 100.0)
    self.assertAnswer(other.shininess(), 100.0)

  def test_set_diffuse(self) -> None:
    """What 'setDiffuse' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QGoochMaterial::setDiffuse(const QColor &diffuse)
    one.setDiffuse(QColor(12, 34, 56))
    self.assertAnswer(one.diffuse(), QColor(12, 34, 56, 255))
    other.setDiffuse(QColor(200, 100, 50, 128))
    self.assertAnswer(other.diffuse(), QColor(200, 100, 50, 128))

  def test_set_specular(self) -> None:
    """What 'setSpecular' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QGoochMaterial::setSpecular(const QColor &specular)
    one.setSpecular(QColor(12, 34, 56))
    self.assertAnswer(one.specular(), QColor(12, 34, 56, 255))
    other.setSpecular(QColor(200, 100, 50, 128))
    self.assertAnswer(other.specular(), QColor(200, 100, 50, 128))

  def test_set_cool(self) -> None:
    """What 'setCool' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QGoochMaterial::setCool(const QColor &cool)
    one.setCool(QColor(12, 34, 56))
    self.assertAnswer(one.cool(), QColor(12, 34, 56, 255))
    other.setCool(QColor(200, 100, 50, 128))
    self.assertAnswer(other.cool(), QColor(200, 100, 50, 128))

  def test_set_warm(self) -> None:
    """What 'setWarm' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QGoochMaterial::setWarm(const QColor &warm)
    one.setWarm(QColor(12, 34, 56))
    self.assertAnswer(one.warm(), QColor(12, 34, 56, 255))
    other.setWarm(QColor(200, 100, 50, 128))
    self.assertAnswer(other.warm(), QColor(200, 100, 50, 128))

  def test_set_alpha(self) -> None:
    """What 'setAlpha' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QGoochMaterial::setAlpha(float alpha)
    one.setAlpha(1.5)
    self.assertAnswer(one.alpha(), 1.5)
    other.setAlpha(0.25)

  def test_set_beta(self) -> None:
    """What 'setBeta' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QGoochMaterial::setBeta(float beta)
    one.setBeta(1.5)
    self.assertAnswer(one.beta(), 1.5)
    other.setBeta(0.25)
    self.assertAnswer(other.beta(), 0.25)

  def test_set_shininess(self) -> None:
    """What 'setShininess' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QGoochMaterial::setShininess(float shininess)
    one.setShininess(1.5)
    self.assertAnswer(one.shininess(), 1.5)
    other.setShininess(0.25)
    self.assertAnswer(other.shininess(), 0.25)

  def test_made(self) -> None:
    """What a new QGoochMaterial answers."""
    #  Qt3DExtras::QGoochMaterial::QGoochMaterial(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QGoochMaterial(parent)
    parent2 = QNode()
    made = QGoochMaterial(parent2)
    made = QGoochMaterial()

  def test_diffuse_changed(self) -> None:
    """What 'diffuseChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QGoochMaterial::diffuseChanged(const QColor &diffuse)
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
    #  void Qt3DExtras::QGoochMaterial::specularChanged(const QColor
    #      &specular)
    self.assertEmits(
        one.specularChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.specularChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_cool_changed(self) -> None:
    """What 'coolChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QGoochMaterial::coolChanged(const QColor &cool)
    self.assertEmits(
        one.coolChanged, (QColor(12, 34, 56),), (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.coolChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_warm_changed(self) -> None:
    """What 'warmChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QGoochMaterial::warmChanged(const QColor &warm)
    self.assertEmits(
        one.warmChanged, (QColor(12, 34, 56),), (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.warmChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_alpha_changed(self) -> None:
    """What 'alphaChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QGoochMaterial::alphaChanged(float alpha)
    self.assertEmits(one.alphaChanged, (1.5,), (1.5,))
    self.assertEmits(other.alphaChanged, (0.25,), (0.25,))

  def test_beta_changed(self) -> None:
    """What 'betaChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QGoochMaterial::betaChanged(float beta)
    self.assertEmits(one.betaChanged, (1.5,), (1.5,))
    self.assertEmits(other.betaChanged, (0.25,), (0.25,))

  def test_shininess_changed(self) -> None:
    """What 'shininessChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QGoochMaterial::shininessChanged(float shininess)
    self.assertEmits(one.shininessChanged, (1.5,), (1.5,))
    self.assertEmits(other.shininessChanged, (0.25,), (0.25,))
