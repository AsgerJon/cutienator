"""
TestQSGMaterial asks each function of QSGMaterial what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick import QSGFlatColorMaterial, QSGMaterial
from cutienator.QtQuick import QSGRendererInterface

from tests.charon_test import CharonTest


class TestQSGMaterial(CharonTest):
  """The functions of QSGMaterial."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSGFlatColorMaterial()
    self.other = QSGFlatColorMaterial()

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QSGMaterialType *QSGMaterial::type() const
    self.assertIsNotNone(one.type())
    self.assertIsNotNone(other.type())

  def test_create_shader(self) -> None:
    """What 'createShader' answers."""
    one, other = self.one, self.other
    #  QSGMaterialShader
    #      *QSGMaterial::createShader(QSGRendererInterface::RenderMode
    #      renderMode) const
    self.assertIsNotNone(
        one.createShader(
            QSGRendererInterface.RenderMode.RenderMode2DNoDepthBuffer))
    self.assertIsNotNone(
        other.createShader(QSGRendererInterface.RenderMode.RenderMode3D))

  def test_compare(self) -> None:
    """What 'compare' answers."""
    one, other = self.one, self.other
    #  int QSGMaterial::compare(const QSGMaterial *other) const
    self.assertAnswer(self.sign(one.compare(other)), 0)
    self.assertAnswer(self.sign(other.compare(one)), 0)

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  QSGMaterial::Flags QSGMaterial::flags() const
    self.assertAnswer(one.flags(), QSGMaterial.Flags(0))
    self.assertAnswer(other.flags(), QSGMaterial.Flags(0))

  def test_view_count(self) -> None:
    """What 'viewCount' answers."""
    one, other = self.one, self.other
    #  int QSGMaterial::viewCount() const
    self.assertAnswer(one.viewCount(), 1)
    self.assertAnswer(other.viewCount(), 1)

  def test_set_flag(self) -> None:
    """What 'setFlag' answers."""
    one, other = self.one, self.other
    #  void QSGMaterial::setFlag(Flags flags, bool on)
    one.setFlag(QSGMaterial.Flags.Blending, True)
    self.assertAnswer(one.flags(), QSGMaterial.Flags.Blending)
    other.setFlag(QSGMaterial.Flags.MultiView4, False)
    one.setFlag(QSGMaterial.Flags.Blending)

class TestQSGMaterialOfQt(TestQSGMaterial):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
