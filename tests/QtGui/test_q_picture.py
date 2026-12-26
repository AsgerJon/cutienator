"""
TestQPicture asks each function of QPicture what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRect
from cutienator.QtGui import QGuiApplication, QPicture

from tests.charon_test import CharonTest


class TestQPicture(CharonTest):
  """The functions of QPicture."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPicture()
    self.other = QPicture()

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  const char *QPicture::data() const
    self.assertAnswer(one.data(), b'')
    self.assertAnswer(other.data(), b'')

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other = self.one, self.other
    #  QRect QPicture::boundingRect() const
    self.assertAnswer(one.boundingRect(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.boundingRect(), QRect(0, 0, 0, 0))

  def test_set_bounding_rect(self) -> None:
    """What 'setBoundingRect' answers."""
    one, other = self.one, self.other
    #  void QPicture::setBoundingRect(const QRect &r)
    one.setBoundingRect(QRect(2, 3, 40, 30))
    self.assertAnswer(one.boundingRect(), QRect(2, 3, 40, 30))
    other.setBoundingRect(QRect(-5, 10, 25, 15))
    self.assertAnswer(other.boundingRect(), QRect(-5, 10, 25, 15))

  def test_made(self) -> None:
    """What a new QPicture answers."""
    one, other = self.one, self.other
    #  QPicture::QPicture(int formatVersion)
    made = QPicture(2)
    made = QPicture(3)
    made = QPicture()
    #  QPicture::QPicture(const QPicture &a0)
    made = QPicture(other)
    made = QPicture(one)

class TestQPictureOfQt(TestQPicture):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
