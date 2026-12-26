"""
TestQRhiReadbackDescription asks each function of QRhiReadbackDescription
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRect
from cutienator.QtGui import QGuiApplication, QRhiReadbackDescription

from tests.charon_test import CharonTest


class TestQRhiReadbackDescription(CharonTest):
  """The functions of QRhiReadbackDescription."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRhiReadbackDescription()
    self.other = QRhiReadbackDescription()

  def test_texture(self) -> None:
    """What 'texture' answers."""
    one, other = self.one, self.other
    #  QRhiTexture *QRhiReadbackDescription::texture() const
    self.assertIsNone(one.texture())
    self.assertIsNone(other.texture())

  def test_layer(self) -> None:
    """What 'layer' answers."""
    one, other = self.one, self.other
    #  int QRhiReadbackDescription::layer() const
    self.assertAnswer(one.layer(), 0)
    self.assertAnswer(other.layer(), 0)

  def test_level(self) -> None:
    """What 'level' answers."""
    one, other = self.one, self.other
    #  int QRhiReadbackDescription::level() const
    self.assertAnswer(one.level(), 0)
    self.assertAnswer(other.level(), 0)

  def test_rect(self) -> None:
    """What 'rect' answers."""
    one, other = self.one, self.other
    #  QRect QRhiReadbackDescription::rect() const
    self.assertAnswer(one.rect(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.rect(), QRect(0, 0, 0, 0))

  def test_set_layer(self) -> None:
    """What 'setLayer' answers."""
    one, other = self.one, self.other
    #  void QRhiReadbackDescription::setLayer(int layer)
    one.setLayer(2)
    self.assertAnswer(one.layer(), 2)
    other.setLayer(3)
    self.assertAnswer(other.layer(), 3)

  def test_set_level(self) -> None:
    """What 'setLevel' answers."""
    one, other = self.one, self.other
    #  void QRhiReadbackDescription::setLevel(int level)
    one.setLevel(2)
    self.assertAnswer(one.level(), 2)
    other.setLevel(3)
    self.assertAnswer(other.level(), 3)

  def test_set_rect(self) -> None:
    """What 'setRect' answers."""
    one, other = self.one, self.other
    #  void QRhiReadbackDescription::setRect(const QRect &rectangle)
    one.setRect(QRect(2, 3, 40, 30))
    self.assertAnswer(one.rect(), QRect(2, 3, 40, 30))
    other.setRect(QRect(-5, 10, 25, 15))
    self.assertAnswer(other.rect(), QRect(-5, 10, 25, 15))

  def test_made(self) -> None:
    """What a new QRhiReadbackDescription answers."""
    one, other = self.one, self.other
    #  QRhiReadbackDescription::QRhiReadbackDescription()
    made = QRhiReadbackDescription()
    #  QRhiReadbackDescription::QRhiReadbackDescription(const
    #      QRhiReadbackDescription &other)
    made = QRhiReadbackDescription(other)
    made = QRhiReadbackDescription(one)
