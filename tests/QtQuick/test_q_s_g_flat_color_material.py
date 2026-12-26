"""
TestQSGFlatColorMaterial asks each function of QSGFlatColorMaterial what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QColor, QGuiApplication
from cutienator.QtQuick import QSGFlatColorMaterial, QSGMaterial
from cutienator.QtQuick import QSGRendererInterface

from tests.charon_test import CharonTest


class TestQSGFlatColorMaterial(CharonTest):
  """The functions of QSGFlatColorMaterial."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSGFlatColorMaterial()
    self.other = QSGFlatColorMaterial()

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QSGMaterialType *QSGFlatColorMaterial::type() const
    self.assertIsNotNone(one.type())
    self.assertIsNotNone(other.type())

  def test_create_shader(self) -> None:
    """What 'createShader' answers."""
    one, other = self.one, self.other
    #  QSGMaterialShader
    #      *QSGFlatColorMaterial::createShader(QSGRendererInterface::RenderMo
    #      de renderMode) const
    self.assertIsNotNone(
        one.createShader(
            QSGRendererInterface.RenderMode.RenderMode2DNoDepthBuffer))
    self.assertIsNotNone(
        other.createShader(QSGRendererInterface.RenderMode.RenderMode3D))

  def test_color(self) -> None:
    """What 'color' answers."""
    one, other = self.one, self.other
    #  const QColor &QSGFlatColorMaterial::color() const
    self.assertAnswer(one.color(), QColor(255, 255, 255, 255))
    self.assertAnswer(other.color(), QColor(255, 255, 255, 255))

  def test_set_color(self) -> None:
    """What 'setColor' answers."""
    one, other = self.one, self.other
    #  void QSGFlatColorMaterial::setColor(const QColor &color)
    one.setColor(QColor(12, 34, 56))
    self.assertAnswer(one.color(), QColor(12, 34, 56, 255))
    other.setColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.color(), QColor(200, 100, 50, 128))
    self.assertAnswer(other.flags(), QSGMaterial.Flags.Blending)

  def test_made(self) -> None:
    """What a new QSGFlatColorMaterial answers."""
    #  QSGFlatColorMaterial::QSGFlatColorMaterial()
    made = QSGFlatColorMaterial()

class TestQSGFlatColorMaterialOfQt(TestQSGFlatColorMaterial):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
