"""
TestQTextureDataUpdate asks each function of QTextureDataUpdate what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QTextureDataUpdate
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQTextureDataUpdate(CharonTest):
  """The functions of QTextureDataUpdate."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextureDataUpdate()
    self.other = QTextureDataUpdate()

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QTextureDataUpdate::x() const
    self.assertAnswer(one.x(), 0)
    self.assertAnswer(other.x(), 0)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QTextureDataUpdate::y() const
    self.assertAnswer(one.y(), 0)
    self.assertAnswer(other.y(), 0)

  def test_z(self) -> None:
    """What 'z' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QTextureDataUpdate::z() const
    self.assertAnswer(one.z(), 0)
    self.assertAnswer(other.z(), 0)

  def test_layer(self) -> None:
    """What 'layer' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QTextureDataUpdate::layer() const
    self.assertAnswer(one.layer(), 0)
    self.assertAnswer(other.layer(), 0)

  def test_mip_level(self) -> None:
    """What 'mipLevel' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QTextureDataUpdate::mipLevel() const
    self.assertAnswer(one.mipLevel(), 0)
    self.assertAnswer(other.mipLevel(), 0)

  def test_set_x(self) -> None:
    """What 'setX' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureDataUpdate::setX(int x)
    one.setX(2)
    self.assertAnswer(one.x(), 2)
    other.setX(3)
    self.assertAnswer(other.x(), 3)

  def test_set_y(self) -> None:
    """What 'setY' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureDataUpdate::setY(int y)
    one.setY(2)
    self.assertAnswer(one.y(), 2)
    other.setY(3)
    self.assertAnswer(other.y(), 3)

  def test_set_z(self) -> None:
    """What 'setZ' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureDataUpdate::setZ(int z)
    one.setZ(2)
    self.assertAnswer(one.z(), 2)
    other.setZ(3)
    self.assertAnswer(other.z(), 3)

  def test_set_layer(self) -> None:
    """What 'setLayer' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureDataUpdate::setLayer(int layer)
    one.setLayer(2)
    self.assertAnswer(one.layer(), 2)
    other.setLayer(3)
    self.assertAnswer(other.layer(), 3)

  def test_set_mip_level(self) -> None:
    """What 'setMipLevel' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureDataUpdate::setMipLevel(int mipLevel)
    one.setMipLevel(2)
    self.assertAnswer(one.mipLevel(), 2)
    other.setMipLevel(3)
    self.assertAnswer(other.mipLevel(), 3)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QTextureDataUpdate &lhs, const
    #      QTextureDataUpdate &rhs)
    self.assertAnswer(one == QTextureDataUpdate(), True)
    self.assertAnswer(other == QTextureDataUpdate(), True)
    self.assertAnswer(one == QTextureDataUpdate(), True)
    self.assertAnswer(other == QTextureDataUpdate(), True)

  def test_made(self) -> None:
    """What a new QTextureDataUpdate answers."""
    #  Qt3DRender::QTextureDataUpdate::QTextureDataUpdate()
    made = QTextureDataUpdate()
    #  Qt3DRender::QTextureDataUpdate::QTextureDataUpdate(const
    #      QTextureDataUpdate &other)
    made = QTextureDataUpdate(QTextureDataUpdate())
    made = QTextureDataUpdate(QTextureDataUpdate())
