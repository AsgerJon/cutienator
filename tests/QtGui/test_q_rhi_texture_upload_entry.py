"""
TestQRhiTextureUploadEntry asks each function of QRhiTextureUploadEntry what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtGui import QRhiTextureSubresourceUploadDescription
from cutienator.QtGui import QRhiTextureUploadEntry

from tests.charon_test import CharonTest


class TestQRhiTextureUploadEntry(CharonTest):
  """The functions of QRhiTextureUploadEntry."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRhiTextureUploadEntry()
    self.other = QRhiTextureUploadEntry()

  def test_layer(self) -> None:
    """What 'layer' answers."""
    one, other = self.one, self.other
    #  int QRhiTextureUploadEntry::layer() const
    self.assertAnswer(one.layer(), 0)
    self.assertAnswer(other.layer(), 0)

  def test_level(self) -> None:
    """What 'level' answers."""
    one, other = self.one, self.other
    #  int QRhiTextureUploadEntry::level() const
    self.assertAnswer(one.level(), 0)
    self.assertAnswer(other.level(), 0)

  def test_description(self) -> None:
    """What 'description' answers."""
    one, other = self.one, self.other
    #  QRhiTextureSubresourceUploadDescription
    #      QRhiTextureUploadEntry::description() const
    given = one.description()
    self.assertIs(type(given), QRhiTextureSubresourceUploadDescription)
    given = other.description()
    self.assertIs(type(given), QRhiTextureSubresourceUploadDescription)

  def test_set_layer(self) -> None:
    """What 'setLayer' answers."""
    one, other = self.one, self.other
    #  void QRhiTextureUploadEntry::setLayer(int layer)
    one.setLayer(2)
    self.assertAnswer(one.layer(), 2)
    other.setLayer(3)
    self.assertAnswer(other.layer(), 3)

  def test_set_level(self) -> None:
    """What 'setLevel' answers."""
    one, other = self.one, self.other
    #  void QRhiTextureUploadEntry::setLevel(int level)
    one.setLevel(2)
    self.assertAnswer(one.level(), 2)
    other.setLevel(3)
    self.assertAnswer(other.level(), 3)

  def test_made(self) -> None:
    """What a new QRhiTextureUploadEntry answers."""
    one, other = self.one, self.other
    #  QRhiTextureUploadEntry::QRhiTextureUploadEntry()
    made = QRhiTextureUploadEntry()
    #  QRhiTextureUploadEntry::QRhiTextureUploadEntry(const
    #      QRhiTextureUploadEntry &other)
    made = QRhiTextureUploadEntry(other)
    made = QRhiTextureUploadEntry(one)
