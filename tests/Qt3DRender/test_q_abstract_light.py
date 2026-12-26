"""
TestQAbstractLight asks each function of QAbstractLight what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QAbstractLight, QDirectionalLight
from cutienator.QtGui import QColor, QGuiApplication

from tests.charon_test import CharonTest


class TestQAbstractLight(CharonTest):
  """The functions of QAbstractLight."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDirectionalLight()
    self.other = QDirectionalLight()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QAbstractLight::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QAbstractLight.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractLight.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractLight.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractLight.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QAbstractLight::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  Type Qt3DRender::QAbstractLight::type() const
    self.assertAnswer(one.type(), QAbstractLight.Type.DirectionalLight)
    self.assertAnswer(other.type(), QAbstractLight.Type.DirectionalLight)

  def test_color(self) -> None:
    """What 'color' answers."""
    one, other = self.one, self.other
    #  QColor Qt3DRender::QAbstractLight::color() const
    self.assertAnswer(one.color(), QColor(255, 255, 255, 255))
    self.assertAnswer(other.color(), QColor(255, 255, 255, 255))

  def test_intensity(self) -> None:
    """What 'intensity' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QAbstractLight::intensity() const
    self.assertAnswer(one.intensity(), 0.5)
    self.assertAnswer(other.intensity(), 0.5)

  def test_set_color(self) -> None:
    """What 'setColor' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractLight::setColor(const QColor &color)
    one.setColor(QColor(12, 34, 56))
    self.assertAnswer(one.color(), QColor(12, 34, 56, 255))
    other.setColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.color(), QColor(200, 100, 50, 128))

  def test_set_intensity(self) -> None:
    """What 'setIntensity' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractLight::setIntensity(float intensity)
    one.setIntensity(1.5)
    self.assertAnswer(one.intensity(), 1.5)
    other.setIntensity(0.25)
    self.assertAnswer(other.intensity(), 0.25)

  def test_color_changed(self) -> None:
    """What 'colorChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractLight::colorChanged(const QColor &color)
    self.assertEmits(
        one.colorChanged, (QColor(12, 34, 56),), (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.colorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_intensity_changed(self) -> None:
    """What 'intensityChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractLight::intensityChanged(float intensity)
    self.assertEmits(one.intensityChanged, (1.5,), (1.5,))
    self.assertEmits(other.intensityChanged, (0.25,), (0.25,))
