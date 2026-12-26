"""
TestQSGTextureMaterial asks each function of QSGTextureMaterial what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick import QSGRendererInterface, QSGTextureMaterial

from tests.charon_test import CharonTest


class TestQSGTextureMaterial(CharonTest):
  """The functions of QSGTextureMaterial."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSGTextureMaterial()
    self.other = QSGTextureMaterial()

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QSGMaterialType *QSGTextureMaterial::type() const
    self.assertIsNotNone(one.type())
    self.assertIsNotNone(other.type())

  def test_create_shader(self) -> None:
    """What 'createShader' answers."""
    one, other = self.one, self.other
    #  QSGMaterialShader
    #      *QSGTextureMaterial::createShader(QSGRendererInterface::RenderMode
    #      renderMode) const
    self.assertIsNotNone(
        one.createShader(
            QSGRendererInterface.RenderMode.RenderMode2DNoDepthBuffer))
    self.assertIsNotNone(
        other.createShader(QSGRendererInterface.RenderMode.RenderMode3D))

  def test_made(self) -> None:
    """What a new QSGTextureMaterial answers."""
    #  QSGTextureMaterial::QSGTextureMaterial()
    made = QSGTextureMaterial()

class TestQSGTextureMaterialOfQt(TestQSGTextureMaterial):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
